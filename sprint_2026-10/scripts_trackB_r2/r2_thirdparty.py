"""R2-2 toy: a promise that depends on a third party's approval (DeSoto DWR, Frederick State RLA).
Developer: fund the Phase II scope now (cost k, sunk) before the approval is known, or wait one period
and fund only if approved (value discounted by delta).  Approval prob p = p0 + e; city effort e costs e^2/(2a).
Allocation regimes: 'contingent' (DeSoto 1743-1747: developer bears denial, D=0);
'guarantee' (Frederick 392-394: city pays D on denial).  Social welfare ignores transfer D.
"""
import numpy as np
v,k,delta,p0,a=10.0,6.0,0.85,0.4,0.04
def outcome(D):
    e=min(a*D,1-p0)                 # city's best effort given liability D: max -(1-p)D - e^2/2a
    p=p0+e
    early = p*v + (1-p)*D - k        # developer payoff from funding now
    wait  = delta*p*(v-k)            # fund only after approval
    invest_now = early>=wait
    W_now = p*v - k - e**2/(2*a)
    W_wait= delta*p*(v-k) - e**2/(2*a)
    W = W_now if invest_now else W_wait
    return dict(D=D,e=round(e,3),p=round(p,3),invest_now=invest_now,W=round(W,3),
                Wfb=round(max(W_now,W_wait),3))
for D in [0,1,2,3,4,6,8,10]:
    print(outcome(D))
# first best over (e, timing)
best=max(((max(pp*v-k, delta*pp*(v-k)) - (pp-p0)**2/(2*a)),pp) for pp in np.linspace(p0,1,601))
print('first best W, p:',round(best[0],3),round(best[1],3))
