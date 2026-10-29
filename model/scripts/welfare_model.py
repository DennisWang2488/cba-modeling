"""Trust model with resident welfare W_M and delivery probability p_kappa.

Exact rational enumeration. Extends the 28 Oct finite-action example by
(1) a delivery probability p_kappa for the compensation T, raised by security;
(2) resident welfare  W_M = -(harm) + T * 1{delivered};
(3) county objective  U_C = omega * E[W_M] + Phi - l_C * r  (replaces face-value B).
With p_none = p_sec = 1, omega = 1, Phi = 0 the 28 Oct model is recovered.

Usage: python3 welfare_model.py [p_none] [p_sec]
"""
import sys, json
from fractions import Fraction as F

# ---- parameters (synthetic) -------------------------------------------------
P0   = F(1, 2)                 # prior Pr{X = H}
T    = F(3, 2)                 # compensation
PI   = F(5, 2)                 # developer gross profit
R0, BETA, GAMMA = F(1, 2), F(1), F(1)
RBAR = F(1, 2)                 # acceptance threshold
G    = (F(0), F(1, 10), F(3, 10))          # trust gain: none / own / indep
CD   = (F(0), F(2, 25) + F(1, 50), F(13, 50) + F(1, 25))   # developer study cost incl. time
CC   = (F(0), F(1, 50), F(1, 25))          # county waiting cost
H_GAIN, C_SEC = F(1, 5), F(1, 5)           # security: trust gain, arrangement cost
LD, LC = F(1, 20), F(1)                    # opposition cost coefficients
OMEGA, PHI = F(1), F(0)                    # county weight on W_M, fiscal gain
HARM0, HARM_H = F(9, 10), F(1, 5)          # harm: baseline + extra if X = H

def frac(x):
    return F(x) if '/' in x else F(float(x)).limit_denominator(1000)

P_NONE = frac(sys.argv[1]) if len(sys.argv) > 1 else F(1)
P_SEC  = frac(sys.argv[2]) if len(sys.argv) > 2 else F(1)
if len(sys.argv) > 3: OMEGA = frac(sys.argv[3])
if len(sys.argv) > 4: PHI = frac(sys.argv[4])
P_K = (P_NONE, P_SEC)

# ---- one branch: given alpha0, study e, posterior p after signal, security k -----
def branch(a0, e, p, k, updates=True):
    alpha = min(F(1), a0 + (G[e] + H_GAIN * k if updates else F(0)))
    pm = (1 - alpha) * P0 + alpha * p
    r = max(F(0), R0 + BETA * pm - GAMMA * alpha * T)
    ewm = P_K[k] * T - HARM0 - HARM_H * p            # E[W_M | approve, signal]
    uc = OMEGA * ewm + PHI - LC * r
    approve = uc >= 0
    ud = (PI - P_K[k] * T - LD * r if approve else F(0)) - C_SEC * k
    return dict(k=k, alpha=alpha, r=r, accept=r <= RBAR, approve=approve,
                ud=ud, uc=uc if approve else F(0), wm=ewm if approve else F(0),
                wm_if_approved=ewm)

def study(a0, e, kfloor, updates=True):
    signals = ((F(1), P0),) if e == 0 else ((F(1, 2), F(0)), (F(1, 2), F(1)))
    out = []
    for prob, p in signals:
        cands = [branch(a0, e, p, k, updates) for k in range(kfloor, 2)]
        best = max(cands, key=lambda z: (z['ud'], -z['k']))
        out.append((prob, p, best))
    agg = lambda key: sum(pr * b[key] for pr, _, b in out)
    return dict(e=e, ud=agg('ud') - CD[e], uc=agg('uc') - CC[e], wm=agg('wm') - F(0),
                accept=agg('accept'), approve=agg('approve'),
                # residents would want approval but county stops:
                stopped_good=sum(pr for pr, _, b in out if (not b['approve']) and b['wm_if_approved'] > 0),
                lost_good=sum(pr * b['wm_if_approved'] for pr, _, b in out if (not b['approve']) and b['wm_if_approved'] > 0),
                approved_bad=sum(pr for pr, _, b in out if b['approve'] and b['wm_if_approved'] < 0),
                branches=out)

def developer(a0, efloor, kfloor, updates=True):
    cands = [study(a0, e, kfloor, updates) for e in range(efloor, 3)]
    best = max(cands, key=lambda z: (z['ud'], -z['e']))
    if best['ud'] < 0:
        return dict(e=-1, ud=F(0), uc=F(0), wm=F(0), accept=F(0), approve=F(0), stopped_good=F(0), lost_good=F(0), approved_bad=F(0), exit=True)
    best['exit'] = False
    return best

def county_rule(a0, updates=True):
    """County picks floors (e, k) maximizing its own expected payoff."""
    cands = [dict(m=(m, kf), **developer(a0, m, kf, updates)) for m in range(3) for kf in range(2)]
    return max(cands, key=lambda z: (z['uc'], -z['m'][0], -z['m'][1]))

def resident_rule(a0, updates=True):
    """Floors maximizing expected resident welfare, county approval behavior held fixed."""
    cands = [dict(m=(m, kf), **developer(a0, m, kf, updates)) for m in range(3) for kf in range(2)]
    return max(cands, key=lambda z: (z['wm'], -z['m'][0], -z['m'][1]))

# ---- scan ---------------------------------------------------------------------
N = 600
def scan(updates=True):
    rows = []
    for j in range(N + 1):
        a0 = F(j, N)
        c = county_rule(a0, updates); w = resident_rule(a0, updates)
        rows.append(dict(a0=a0, c_m=c['m'], c_e=c['e'], c_wm=c['wm'], c_uc=c['uc'],
                         c_acc=c['accept'], c_app=c['approve'], c_stop_good=c['stopped_good'],
                         c_lost=c['lost_good'], c_appbad=c['approved_bad'],
                         w_m=w['m'], w_e=w['e'], w_wm=w['wm'], diverge=(c['m'] != w['m']) or (c['wm'] != w['wm']),
                         gap=w['wm'] - c['wm']))
    return rows

def intervals(rows, key):
    out = []; start = rows[0]['a0']; cur = key(rows[0])
    for prev, row in zip(rows, rows[1:]):
        v = key(row)
        if v != cur:
            out.append((start, row['a0'], cur)); start = row['a0']; cur = v
    out.append((start, F(1), cur)); return out

def fmt(x):
    return f"{float(x):.3f}" if isinstance(x, F) else str(x)

if __name__ == '__main__':
    dyn = scan(True); frz = scan(False)
    print(f"p_none={P_NONE}, p_sec={P_SEC}, omega={OMEGA}, Phi={PHI}\n")
    print("== County-chosen floors (study floor, security floor) and realized study, dynamic trust ==")
    for a, b, v in intervals(dyn, lambda r: (r['c_m'], r['c_e'], r['c_acc'], r['c_app'])):
        print(f"  alpha0 in [{fmt(a)},{fmt(b)}): floors={v[0]} study={v[1]} accept={fmt(v[2])} approve={fmt(v[3])}")
    print("\n== Divergence: county floors vs resident-optimal floors (dynamic) ==")
    any_div = False
    for a, b, v in intervals(dyn, lambda r: (r['c_m'], r['w_m'], r['diverge'])):
        if v[2]:
            any_div = True
            seg = [r for r in dyn if a <= r['a0'] < b]
            gaps = [r['gap'] for r in seg]
            print(f"  alpha0 in [{fmt(a)},{fmt(b)}): county={v[0]} residents={v[1]}  welfare gap in [{fmt(min(gaps))},{fmt(max(gaps))}]")
    if not any_div: print("  none")
    print("\n== Approval divergence, dynamic: county stops a project residents would want / approves one they would not ==")
    for a, b, v in intervals(dyn, lambda r: (r['c_stop_good'], r['c_appbad'])):
        if v[0] > 0 or v[1] > 0:
            seg=[r for r in dyn if a <= r['a0'] < b]
            print(f"  alpha0 in [{fmt(a)},{fmt(b)}): P(stop good)={fmt(v[0])} welfare lost in [{fmt(min(r['c_lost'] for r in seg))},{fmt(max(r['c_lost'] for r in seg))}]  P(approve bad)={fmt(v[1])}")
    print("\n== Dynamic vs frozen trust (county rule): E[W_M] and U_C ==")
    for a, b, v in intervals(list(zip(dyn, frz)) and [dict(a0=d['a0'], v=(d['c_wm'] > f['c_wm'], d['c_uc'] > f['c_uc'], d['c_app'] - f['c_app'])) for d, f in zip(dyn, frz)], lambda r: r['v']):
        print(f"  alpha0 in [{fmt(a)},{fmt(b)}): W_M higher={v[0]} U_C higher={v[1]} approval diff={fmt(v[2])}")
    print("\n== Frozen-trust county floors ==")
    for a, b, v in intervals(frz, lambda r: (r['c_m'], r['c_e'], r['c_acc'], r['c_app'])):
        print(f"  alpha0 in [{fmt(a)},{fmt(b)}): floors={v[0]} study={v[1]} accept={fmt(v[2])} approve={fmt(v[3])}")
