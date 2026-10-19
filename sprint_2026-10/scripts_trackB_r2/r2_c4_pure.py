# Pure cliff: one lump payment at signing (refundable), no later tranches, tolling irrelevant.
import numpy as np, itertools, sys
sys.path.insert(0,'.')
from r2_moratorium import chain, solve
from r2_c4_diag import count
T=292
tot=0;cells=0;bad=[]
for rho,c,R,L in itertools.product([0.8,0.9,0.95,0.97],[2.0,3.0,4.0,5.0],[2.5,5,10,20,40,80],[3,9,18]):
    xs,P=chain(K=81,rho=rho); sd=1/np.sqrt(1-rho**2); cc=c*sd/3.2
    sol=solve('agg',xs,P,T=T,L=L,c=cc,tranches=((0,R),))
    import r2_c4_diag as D; D.L=L
    v,cn,rng=count(sol['pol'],xs); cells+=1; tot+=v
    if v: bad.append((rho,c,R,L,v,cn,rng))
print('pure-cliff cells',cells,'with violations',len(bad))
for b in bad[:40]: print(b)
