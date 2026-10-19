import numpy as np, itertools, sys
sys.path.insert(0,'.')
from r2_moratorium import chain, solve
import r2_c4_diag as D
T=150
bad=[];cells=0
for rho,c,R,L in itertools.product([0.0,0.3,0.6],[0.5,1.0,1.5,2.0,2.5],[0.5,1,2,4,8,16],[3,9]):
    xs,P=chain(K=61,rho=rho); 
    sol=solve('agg',xs,P,T=T,L=L,c=c,tranches=((0,R),))
    D.L=L; D.T=T
    v,cn,rng=D.count(sol['pol'],xs); cells+=1
    if v: bad.append((rho,c,R,L,v,cn,rng))
print('cells',cells,'violating',len(bad))
for b in bad: print(b)
