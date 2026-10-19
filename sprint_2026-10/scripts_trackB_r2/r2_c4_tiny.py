# Smallest hand-checkable counterexample to C4 (threshold monotone in budget used).
# iid pressure: g in {gl, gm, gh} with probs; beta=1; free budget L; refund R at crossing (lump).
from fractions import Fraction as Fr
import itertools
def solve(T,L,R,vals,probs):
    W={T:0}
    for t in range(T-1,-1,-1): W[t]=sum(p*max(g,0) for g,p in zip(vals,probs))+W[t+1]
    EV={(T,A):0 for A in range(L+1)}; pol={}
    for t in range(T-1,-1,-1):
        for A in range(L+1):
            tot=0
            for g,p in zip(vals,probs):
                stay=EV[(t+1,A)]
                mor = g+EV[(t+1,A+1)] if A<L else g-R+W[t+1]
                pol[(t,A,g)]=mor>stay; tot+=p*max(stay,mor)
            EV[(t,A)]=tot
    return EV,W,pol
found=None
for T in [2,3,4]:
  for L in [1,2]:
    for R in [Fr(k,2) for k in range(1,9)]:
      for gm in [Fr(k,4) for k in range(1,9)]:
        for ph in [Fr(1,4),Fr(1,2),Fr(3,4)]:
          vals=[Fr(0),gm,Fr(2)]; probs=[(1-ph)/2,(1-ph)/2,ph]
          EV,W,pol=solve(T,L,R,vals,probs)
          for t in range(T):
            for A in range(min(t,L)):
              for g in vals:
                if pol[(t,A+1,g)] and not pol[(t,A,g)] and g>0:
                  found=(T,L,R,gm,ph,t,A,g); break
              if found: break
            if found: break
          if found: break
        if found: break
      if found: break
    if found: break
  if found: break
print(found)
T,L,R,gm,ph,t,A,g=found
vals=[Fr(0),gm,Fr(2)]; probs=[(1-ph)/2,(1-ph)/2,ph]
EV,W,pol=solve(T,L,R,vals,probs)
for k,v in sorted(EV.items()): print('EV',k,v)
for k,v in sorted(W.items()): print('W',k,v)
for k,v in sorted(pol.items()): print('pol',k,v)
