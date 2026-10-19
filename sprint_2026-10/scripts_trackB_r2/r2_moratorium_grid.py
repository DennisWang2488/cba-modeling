import numpy as np, itertools, sys
sys.path.insert(0,'.')
from r2_moratorium import chain, solve, simulate
T=292; L=9
res=[]; viol_total=0; comps_total=0; examples=[]
for rho,c,scale,sched in itertools.product([0.9,0.97],[3.0,5.0],[0.5,2.0],['front','back']):
    xs,P=chain(K=81,rho=rho,sig=1.0)
    sd=1/np.sqrt(1-rho**2); cc=c*sd/3.2  # keep c in units comparable across rho
    tr=((0,5*scale),(36,25*scale),(72,10*scale)) if sched=='front' else ((0,1*scale),(144,4*scale),(250,35*scale))
    sol=solve('agg',xs,P,T=T,L=L,c=cc,tranches=tr)
    pol=sol['pol']; viol=0; comps=0
    for t in range(L+1,T):
        th=[xs[np.argmax(pol[t,A])] if pol[t,A].any() else np.inf for A in range(L+1)]
        for A in range(L):
            if np.isfinite(th[A]) or np.isfinite(th[A+1]):
                comps+=1
                if th[A+1] < th[A]-1e-12:
                    viol+=1
                    if len(examples)<5: examples.append((rho,c,scale,sched,t,A,th))
    viol_total+=viol; comps_total+=comps
    row=dict(rho=rho,c=c,scale=scale,sched=sched,viol=viol,comps=comps)
    for v in ['none','linear','agg','noref','spell'] if len(sys.argv)>1 else ['none','linear','agg','noref']:
        s=solve(v,xs,P,T=T,L=L,c=cc,tranches=tr)
        r=simulate(v,s,xs,P,T=T,L=L,c=cc,tranches=tr,n=1500)
        row[v]=(round(r['county'],1),round(r['dev'],1),round(r['days'],1),round(r['cross'],2))
    res.append(row); print(row, flush=True)
print('C4 violations',viol_total,'of',comps_total)
for e in examples: print(e)
