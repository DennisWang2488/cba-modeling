# Cedar QTS 6.10: $0.3M/yr per phase, up to 20 payments per phase, per-phase cap $6M, aggregate cap $18M.
import numpy as np
def pv(starts, r=0.08, cap=18.0):
    paid=0.0; v=0.0
    for y in range(0,200):
        due = sum(0.3 for s in starts if s<=y<s+20)
        pay = min(due, cap-paid); paid+=pay; v+=pay/(1+r)**y
        if paid>=cap-1e-12: break
    return v, paid
for gap in [1,2,4]:
    starts=[gap*k for k in range(7)]
    prev=0; out=[]
    for k in range(1,8):
        v,p=pv(starts[:k]); out.append((k,round(v,3),round(v-prev,3),round(p,2))); prev=v
    print('phase gap',gap,'yrs: (k, PV total $M, marginal PV of phase k, nominal paid)'); print(' ',out)
