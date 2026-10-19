import numpy as np
exec(open('freeze_grid.py').read().split("T=20\ndists")[0])
def evalpol(T,a,dist,cdist,policy):
    """policy: 'opt' or float threshold on c (static rule: sell iff c>=thr). Returns county value, P(adopt), E[#sold], sign stats of c*-a."""
    cu = u if cdist is None else cdist.ppf(u)
    V,Qn=term(T,a,dist); N=np.zeros(T+2); above=below=0
    for t in range(T,0,-1):
        Vt=np.zeros(T+2);Qt=np.zeros(T+2);Nt=np.zeros(T+2)
        for n in range(t):
            r=cu*Qn[n+1]
            if policy=='opt':
                opp=V[n+1]-V[n]; acc=r>=opp
                if Qn[n+1]>1e-6 and t<=T-2:
                    cs=opp/Qn[n+1]; above+= cs>a+1e-9; below+= cs<a-1e-9
            else: acc=cu>=policy
            Vt[n]=np.mean(np.where(acc,r+V[n],V[n+1])); Qt[n]=np.mean(np.where(acc,Qn[n],Qn[n+1])); Nt[n]=np.mean(np.where(acc,1+N[n],N[n+1]))
        V,Qn,N=Vt,Qt,Nt
    return V[0],Qn[0],N[0],above,below
T=20
cases=[('U[0,10]',unif(0,10)),('U[0,4]',unif(0,4)),('Exp3',expo(3)),('LogN',logn(1,.5)),('N(5,1)',tnorm(5,1)),('N(3,2)',tnorm(3,2))]
cds=[('U',None),('B25',B(2,5)),('B52',B(5,2))]
print("case | c | a | V_opt V_pigou V_sellall V_never | Padopt opt/pigou | Esold opt/pigou | #(c*>a) #(c*<a) for t<=T-2")
for cn,d in cases:
  for dn,c in cds:
    for a in [0.3,0.5,1.0]:
      vo,qo,no,ab,be=evalpol(T,a,d,c,'opt'); vp,qp,np_,_,_=evalpol(T,a,d,c,a)
      vs,_,_,_,_=evalpol(T,a,d,c,-1.0); vn,_,_,_,_=evalpol(T,a,d,c,2.0)
      print(f"{cn:7s}|{dn:3s}|{a:.1f}| {vo:6.3f} {vp:6.3f} {vs:6.3f} {vn:6.3f} | {qo:.2f}/{qp:.2f} | {no:5.2f}/{np_:5.2f} | {ab} {be}")
