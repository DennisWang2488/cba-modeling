# C5: for each t, threshold x*_t(A), A=0..L (A=L means crossing), is unimodal in A:
# non-decreasing up to some A', then non-increasing (a single peak).  Also record where the drop happens.
import numpy as np, itertools, sys
sys.path.insert(0,'.')
from r2_moratorium import chain, solve
def unimodal(th):
    th=[x for x in th]
    i=0
    while i+1<len(th) and th[i+1]>=th[i]-1e-12: i+=1
    while i+1<len(th) and th[i+1]<=th[i]+1e-12: i+=1
    return i==len(th)-1
def drops_only_at_cliff(th):
    # all decreases occur between A=L-1 and A=L
    return all(th[A+1]>=th[A]-1e-12 for A in range(len(th)-2))
def run(T,K,grid,tag):
    tot=0; nonuni=0; notcliff=0; ex=None; ex2=None
    for rho,c,R,L,sched in grid:
        xs,P=chain(K=K,rho=rho); sd=1/np.sqrt(1-rho**2) if rho>0 else 1.0
        cc=c*sd/3.2 if rho>=0.8 else c
        tr={'lump':((0,R),),'front':((0,R/8),(36,5*R/8),(72,R/4)),'flat':tuple((k,R/8) for k in range(0,288,36))}[sched]
        sol=solve('agg',xs,P,T=T,L=L,c=cc,tranches=tr,toll=True)
        for t in range(L+1,T):
            th=[xs[np.argmax(sol['pol'][t,A])] if sol['pol'][t,A].any() else 1e9 for A in range(L+1)]
            tot+=1
            if not unimodal(th):
                nonuni+=1
                if ex is None: ex=(rho,c,R,L,sched,t,[round(v,2) for v in th])
            if not drops_only_at_cliff(th):
                notcliff+=1
                if ex2 is None: ex2=(rho,c,R,L,sched,t,[round(v,2) for v in th])
    print(tag,'(t,cell) pairs',tot,'non-unimodal',nonuni,'drops before cliff',notcliff)
    print(' ex non-unimodal',ex); print(' ex early drop',ex2)
if __name__=="__main__":
    g1=list(itertools.product([0.0,0.3,0.6],[0.5,1.0,1.5,2.0],[0.5,1,2,4,8],[3,9],['lump']))
    run(150,61,g1,'iid/low-persistence, lump')
    g2=list(itertools.product([0.8,0.9,0.95,0.97],[2.0,3.0,4.0,5.0],[5,10,20,40,80],[9],['lump','front','flat']))
    run(292,81,g2,'persistent, schedules')
