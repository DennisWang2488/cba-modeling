"""Toy DP for Track B concept 1: a county sells rule freezes (exemptions) ahead of its own rule.
State at start of period t: n = number of arrived parks left UNFROZEN.
Park t: private envelope cost c ~ U[0,1] of being under the rule if adopted.
Terminal (t=T+1): county adopts iff a*n >= K (a = w*Delta = county's value per unfrozen park).
 W(n) = E[(a n - K)^+],  Q(n) = P(a n >= K).
Exogenous price: offer r ~ U[0,rbar] iid.  Endogenous price: r = c * Q_{t+1}(n+1) (developer WTP).
"""
import numpy as np, sys
G = 4001  # quadrature grid for U[0,1]
u = (np.arange(G)+0.5)/G

def terminal(T, a, K):
    n = np.arange(T+2)
    if K[0]=='U':
        Kb = K[1]; x = np.minimum(a*n, Kb)
        W = (a*n*x - x**2/2)/Kb; Q = x/Kb
    else:
        k = K[1]; W = np.maximum(a*n-k,0.0); Q = (a*n>=k-1e-12).astype(float)
    return W, Q

def solve(T, a, K, mode, rbar=1.0):
    W, Q = terminal(T, a, K)
    V, Qn = W.copy(), Q.copy()
    thr = {}   # thr[(t,n)] = acceptance threshold on c (endog) or on r (exog)
    for t in range(T, 0, -1):
        Vt = np.zeros(T+2); Qt = np.zeros(T+2)
        for n in range(0, t):           # n unfrozen among t-1 arrivals
            opp = V[n+1]-V[n]            # county's marginal value of keeping park unfrozen
            if mode=='exog':
                r = rbar*u; acc = r >= opp
                thr[(t,n)] = opp
            else:
                r = u*Qn[n+1]; acc = r >= opp
                thr[(t,n)] = opp/Qn[n+1] if Qn[n+1]>0 else np.inf
            Vt[n] = np.mean(np.where(acc, r+V[n], V[n+1]))
            Qt[n] = np.mean(np.where(acc, Qn[n], Qn[n+1]))
        V, Qn = Vt, Qt
    return V[0], Qn[0], thr

def sim(T,a,K,mode,thr,rbar=1.0,R=20000,seed=0):
    rng=np.random.default_rng(seed); W,Q=terminal(T,a,K)
    # need Q_{t+1}(n+1) for endogenous prices: recompute table
    _,_,_=None,None,None
    return None

if __name__=='__main__':
    T=20
    for K in [('U',10.0),('D',6.0)]:
        for a in [0.5]:
            for mode in ['exog','endog']:
                v,q,thr = solve(T,a,K,mode)
                print(f"\nK={K} a={a} mode={mode}: V0={v:.4f}  P(adopt)={q:.4f}")
                for t in [1,5,10,15,20]:
                    row=[thr[(t,n)] for n in range(t)]
                    print(f"  t={t:2d} thr(n=0..{t-1}):", ' '.join('inf' if np.isinf(x) else f'{x:.3f}' for x in row))
