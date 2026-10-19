import numpy as np
from math import erf
import math
class D:
    def __init__(s,cdf): s.cdf=cdf
Phi=np.vectorize(lambda z:0.5*(1+erf(z/math.sqrt(2))))
def unif(lo,hi): return D(lambda x:np.clip((np.asarray(x,float)-lo)/(hi-lo),0,1))
def expo(m): return D(lambda x:1-np.exp(-np.maximum(np.asarray(x,float),0)/m))
def logn(mu,sg): return D(lambda x:np.where(np.asarray(x,float)>0,Phi((np.log(np.maximum(np.asarray(x,float),1e-300))-mu)/sg),0.0))
def tnorm(m,sd):
    p0=0.5*(1+erf(-m/sd/math.sqrt(2)))
    return D(lambda x:np.clip((Phi((np.asarray(x,float)-m)/sd)-p0)/(1-p0),0,1))
class B:
    def __init__(s,a,b):
        z=np.sort(np.random.default_rng(1).beta(a,b,400000)); s.z=z
    def ppf(s,q): return np.quantile(s.z,q)
G=2001; u=(np.arange(G)+0.5)/G
def term(T,a,dist):
    n=np.arange(T+2); x=a*n
    # W(n)=E[(x-K)^+] = int_0^x F(k)dk ; Q=F(x)
    ks=np.linspace(0,x.max()+1e-9,20001); F=dist.cdf(ks); cumF=np.concatenate([[0],np.cumsum((F[1:]+F[:-1])/2*np.diff(ks))])
    W=np.interp(x,ks,cumF); Q=dist.cdf(x); return W,Q
def solve(T,a,dist,mode,cdist=None):
    cu = u if cdist is None else cdist.ppf(u)
    V,Qn=term(T,a,dist); thr={}
    for t in range(T,0,-1):
        Vt=np.zeros(T+2);Qt=np.zeros(T+2)
        for n in range(t):
            opp=V[n+1]-V[n]
            r = cu if mode=='exog' else cu*Qn[n+1]
            acc=r>=opp
            thr[(t,n)]=opp if mode=='exog' else (opp/Qn[n+1] if Qn[n+1]>1e-12 else np.inf)
            Vt[n]=np.mean(np.where(acc,r+V[n],V[n+1])); Qt[n]=np.mean(np.where(acc,Qn[n],Qn[n+1]))
        V,Qn=Vt,Qt
    return V[0],Qn[0],thr
def monosign(thr,T,tset):
    inc=dec=0
    for t in tset:
        row=np.array([thr[(t,n)] for n in range(t)]); row=row[np.isfinite(row)]
        d=np.diff(row); inc+=np.sum(d>1e-9); dec+=np.sum(d<-1e-9)
    return inc,dec
T=20
dists={'U[0,10]':unif(0,10),'U[0,4]':unif(0,4),'Exp(mean3)':expo(3),'LogN(1,0.5)':logn(1,0.5),'N(5,1)+':tnorm(5,1),'N(3,2)+':tnorm(3,2)}
cd={'c~U':None,'c~Beta(2,5)':B(2,5),'c~Beta(5,2)':B(5,2)}
print("dist | c-dist | a | mode | V0 | P(adopt) | (#inc,#dec) over t<=T-1 | (#inc,#dec) at t=T")
for dn,d in dists.items():
  for cn,c in cd.items():
    for a in [0.3,0.5,1.0]:
      for mode in ['exog','endog']:
        v,q,thr=solve(T,a,d,mode,c)
        print(f"{dn:12s}|{cn:11s}|{a:3.1f}|{mode:5s}|{v:7.3f}|{q:5.3f}|{monosign(thr,T,range(2,T))}|{monosign(thr,T,[T])}")
