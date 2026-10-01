# Least enforcement cost under proportional forfeiture (model v2, Section "Proportional forfeiture"): separate vs shared deposit by beta.
import math, itertools
D=(1.0,0.6); P=(0.5,0.3); r=0.1
def q(p,T): return 1-(1-p)**T
def sep(beta,Tmax=60):
    tot=0
    for d,p in zip(D,P):
        best=math.inf
        for T in range(1,Tmax):
            qq=q(p,T)
            if beta*qq<1-1e-12: continue
            best=min(best,r*T*d/qq)
        tot+=best
    return tot
def shared(beta,Tmax=60):
    best=math.inf
    for T in range(1,Tmax):
        q1,q2=q(P[0],T),q(P[1],T)
        def ok(e):
            cap=lambda S: beta*sum(D[i] for i in S)
            # violations S nonempty; detected subsets
            for S in [(0,),(1,),(0,1)]:
                exp=0
                for det in itertools.product([0,1],repeat=len(S)):
                    pr=1; Dset=[]
                    for i,dd in zip(S,det):
                        qi=q1 if i==0 else q2
                        pr*= qi if dd else 1-qi
                        if dd: Dset.append(i)
                    if Dset: exp+=pr*min(e,cap(Dset))
                if exp < sum(D[i] for i in S)-1e-9: return False
            return True
        lo,hi=0,100
        if not ok(hi): continue
        for _ in range(60):
            mid=(lo+hi)/2
            lo,hi=(lo,mid) if ok(mid) else (mid,hi)
        best=min(best,r*T*hi)
    return best
for b in [1e9,2,1.6,1.25,1.1]:
    print(b, round(sep(b),3), round(shared(b),3))
