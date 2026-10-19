import numpy as np, itertools, sys
sys.path.insert(0,'.')
from r2_moratorium import chain, solve
T=292; L=9
def count(pol,xs):
    v=0;c=0;cells=set()
    for t in range(L+1,T):
        th=[xs[np.argmax(pol[t,A])] if pol[t,A].any() else np.inf for A in range(L+1)]
        for A in range(L):
            if np.isfinite(th[A]) or np.isfinite(th[A+1]):
                c+=1
                if th[A+1]<th[A]-1e-12: v+=1; cells.add(t)
    return v,c,(min(cells),max(cells)) if cells else None
if __name__=="__main__":
    tot=0;totc=0;viol_cells=[]
    for rho,c,scale,sched,toll,Lv in itertools.product([0.8,0.9,0.95,0.97],[2.0,3.0,4.0,5.0],[0.25,0.5,1.0,2.0],['front','back','flat'],[True,False],[9]):
        xs,P=chain(K=81,rho=rho)
        sd=1/np.sqrt(1-rho**2); cc=c*sd/3.2
        tr={'front':((0,5*scale),(36,25*scale),(72,10*scale)),'back':((0,1*scale),(144,4*scale),(250,35*scale)),
            'flat':tuple((k,40*scale/8) for k in range(0,288,36))}[sched]
        sol=solve('agg',xs,P,T=T,L=Lv,c=cc,tranches=tr,toll=toll)
        v,cn,rng=count(sol['pol'],xs); tot+=v; totc+=cn
        if v: viol_cells.append((rho,c,scale,sched,toll,v,rng))
    print('cells',4*4*4*3*2,'cells with violations',len(viol_cells),'violations',tot,'of',totc)
    for r in viol_cells: print(r)
