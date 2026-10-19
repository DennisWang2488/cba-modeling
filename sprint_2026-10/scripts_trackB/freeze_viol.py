import numpy as np
exec(open('freeze_grid.py').read().split("T=20\ndists")[0])
def solveQ(T,a,dist,cdist=None):
    cu = u if cdist is None else cdist.ppf(u)
    V,Qn=term(T,a,dist); out={}
    for t in range(T,0,-1):
        Vt=np.zeros(T+2);Qt=np.zeros(T+2)
        for n in range(t):
            opp=V[n+1]-V[n]; r=cu*Qn[n+1]; acc=r>=opp
            out[(t,n)]=(opp/Qn[n+1] if Qn[n+1]>1e-12 else np.inf, Qn[n+1], acc.mean())
            Vt[n]=np.mean(np.where(acc,r+V[n],V[n+1])); Qt[n]=np.mean(np.where(acc,Qn[n],Qn[n+1]))
        V,Qn=Vt,Qt
    return out
T=20
for name,d,c,a in [('U[0,10],Beta(2,5),a=.5',unif(0,10),B(2,5),0.5),('U[0,10],U,a=.5',unif(0,10),None,0.5),('N(5,1),U,a=1',tnorm(5,1),None,1.0)]:
    o=solveQ(T,a,d,c); print('\n',name)
    for t in [5,10,15,19]:
        print(f' t={t}: c*:',' '.join(f"{o[(t,n)][0]:.2f}" for n in range(t)))
        print(f'      Q :',' '.join(f"{o[(t,n)][1]:.2f}" for n in range(t)))
        print(f'   Pacc :',' '.join(f"{o[(t,n)][2]:.2f}" for n in range(t)))
