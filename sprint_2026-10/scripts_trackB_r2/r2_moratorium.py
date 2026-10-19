"""R2-1 toy: county's moratorium policy under Frederick 9.4-type clause.
Units: one period = 10 days. Term T periods (8y ~ 292). Free budget L periods (90 days = 9).
State (t, x, A): pressure x (Markov chain), A = aggregate moratorium periods so far.
Contract time tau = t - A (tolling: payment clock stops during moratorium, 9.4 'suspended').
Moratorium flow gain to county g(x) = x - c.  Developer loses d per moratorium period.
Tranches f[k] paid at contract time tau_k (only while not in moratorium).
Crossing (A would exceed L): county refunds all paid tranches, contract ends,
county thereafter free (myopic), forgoes unpaid tranches.
Variants of the price of the county's override:
  'agg'    : Frederick 9.4 (aggregate counter, refund-all cliff)
  'noref'  : aggregate counter, crossing ends contract but no refund
  'spell'  : cliff triggered only by a single spell > L (consecutive counting)
  'linear' : make-whole, county pays d per moratorium period (DeSoto 3.2(b)-style)
  'none'   : no clause
"""
import numpy as np, itertools, sys

def chain(K=21, rho=0.95, sig=1.0, mu=0.0):
    # Tauchen discretisation of AR(1)
    from math import erf, sqrt
    sd = sig/np.sqrt(1-rho**2)
    xs = np.linspace(mu-3*sd, mu+3*sd, K); h = xs[1]-xs[0]
    Phi = lambda z: 0.5*(1+np.vectorize(erf)(z/np.sqrt(2)))
    P = np.zeros((K,K))
    for i,x in enumerate(xs):
        m = mu+rho*(x-mu)
        up = Phi((xs+h/2-m)/sig); lo = Phi((xs-h/2-m)/sig)
        up[-1]=1.0; lo[0]=0.0
        P[i]=up-lo
    return xs, P

def solve(variant, xs, P, T=292, L=9, c=2.0, d=1.0, beta=0.9997,
          tranches=((0,5.0),(36,25.0),(72,10.0)), x0=None, toll=True):
    K=len(xs); g = xs - c
    fdict = dict(tranches)
    Ftot = sum(f for _,f in tranches)
    # post-crossing / no-contract value: myopic
    W = np.zeros((T+1,K))
    for t in range(T-1,-1,-1):
        W[t] = np.maximum(g,0) + beta*P@W[t+1]
    def paid(tau):  # tranches already paid with contract time < = tau
        return sum(f for k,f in tranches if k<=tau)
    if variant=='none':
        return dict(V=W, W=W)
    if variant=='linear':
        U = np.zeros((T+1,K)); pol=np.zeros((T,K),bool)
        for t in range(T-1,-1,-1):
            a = g - d + beta*P@U[t+1]; b = beta*P@U[t+1]
            U[t]=np.maximum(a,b); pol[t]=a>b
        return dict(V=U, pol=pol)
    if variant in ('agg','noref'):
        V = np.zeros((T+1,L+1,K)); pol=np.zeros((T,L+1,K),bool)
        for t in range(T-1,-1,-1):
            for A in range(min(t,L)+1):
                tau=t-A if toll else t
                r = fdict.get(tau,0.0)
                stay = r + beta*P@V[t+1,A]
                rm = 0.0 if toll else r   # without tolling, tranches arrive on calendar dates
                if A<L:
                    mor = rm + g + beta*P@V[t+1,A+1]
                else:
                    refund = (paid(tau-1) if toll else paid(tau)) if variant=='agg' else 0.0
                    mor = rm + g - refund + beta*P@W[t+1]
                V[t,A]=np.maximum(stay,mor); pol[t,A]=mor>stay
        return dict(V=V,pol=pol,W=W)
    if variant=='spell':
        # state: tau (contract time), s = current spell length (0..L); unbounded aggregate
        V = {}; 
        # value indexed by (t, tau, s); tau<=t. use dict of arrays lazily -> arrays
        V = np.zeros((T+1,T+1,L+1,K)); pol=np.zeros((T,T+1,L+1,K),bool)
        for t in range(T-1,-1,-1):
            for tau in range(t+1):
                r=fdict.get(tau,0.0)
                for s in range(L+1):
                    stay = r + beta*P@V[t+1,tau+1,0]
                    if s<L:
                        mor = g + beta*P@V[t+1,tau,s+1]
                    else:
                        mor = g - paid(tau-1) + beta*P@W[t+1]
                    V[t,tau,s]=np.maximum(stay,mor); pol[t,tau,s]=mor>stay
        return dict(V=V,pol=pol,W=W)

def simulate(variant, sol, xs, P, T=292, L=9, c=2.0, d=1.0, beta=0.9997,
             tranches=((0,5.0),(36,25.0),(72,10.0)), n=4000, seed=1, i0=None):
    rng=np.random.default_rng(seed); K=len(xs); g=xs-c
    cum=np.cumsum(P,axis=1)
    fdict=dict(tranches)
    out=dict(county=0.0, dev=0.0, days=0.0, cross=0.0, early=0.0)
    i0 = K//2 if i0 is None else i0
    for _ in range(n):
        i=i0; A=0; tau=0; s=0; alive=True; cty=0.0; dev=0.0; days=0; crossed=False
        paid=0.0
        for t in range(T):
            disc=beta**t
            if variant=='none' or not alive:
                m = g[i]>0
            elif variant=='linear':
                m = sol['pol'][t,i]
            elif variant in('agg','noref'):
                m = sol['pol'][t,A,i]
            else:
                m = sol['pol'][t,tau,s,i]
            if variant!='none' and alive and not m:
                r=fdict.get(tau,0.0); cty+=disc*r; dev-=disc*r; paid+=r
            if m:
                cty+=disc*g[i]; dev-=disc*d; days+=1
                if variant=='linear': cty-=disc*d; dev+=disc*d
                if alive and variant in('agg','noref'):
                    if A==L:
                        if variant=='agg': cty-=disc*paid; dev+=disc*paid
                        alive=False; crossed=True
                    else: A+=1
                elif alive and variant=='spell':
                    if s==L: cty-=disc*paid; dev+=disc*paid; alive=False; crossed=True
                    else: s+=1
            else:
                if alive and variant!='none': tau+=1; s=0
            i=np.searchsorted(cum[i], rng.random())
            i=min(i,K-1)
        out['county']+=cty; out['dev']+=dev; out['days']+=days; out['cross']+=crossed
    return {k:v/n for k,v in out.items()}

def thresholds(pol_tA, xs):
    """first x index with moratorium; inf if none"""
    idx = np.argmax(pol_tA)
    return xs[idx] if pol_tA.any() else np.inf

if __name__=='__main__':
    mode = sys.argv[1] if len(sys.argv)>1 else 'base'
    xs,P = chain()
    if mode=='base':
        for v in ['none','linear','agg','noref','spell']:
            sol=solve(v,xs,P)
            print(v, simulate(v,sol,xs,P,n=2000))
        sol=solve('agg',xs,P)
        for t in [0,30,100,200,280]:
            print('t',t,[round(thresholds(sol['pol'][t,A],xs),2) for A in range(10)])
