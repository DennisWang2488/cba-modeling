import numpy as np, itertools, sys
sys.path.insert(0,'.')
from r2_moratorium import chain, solve
from r2_c5_unimodal import unimodal
for K in [81,161,321]:
    tot=0;bad=0;ex=None
    for rho,c,R in itertools.product([0.8,0.9],[2.0,3.0],[5,10,20]):
        xs,P=chain(K=K,rho=rho); sd=1/np.sqrt(1-rho**2); cc=c*sd/3.2
        sol=solve('agg',xs,P,T=292,L=9,c=cc,tranches=((0,R),))
        for t in range(10,292):
            th=[xs[np.argmax(sol['pol'][t,A])] if sol['pol'][t,A].any() else 1e9 for A in range(10)]
            tot+=1
            if not unimodal(th):
                bad+=1
                if ex is None: ex=(rho,c,R,t,[round(v,3) for v in th])
    print(K,tot,bad,ex,flush=True)
