"""
Two-community noise-verification toy model (Lancaster CBA §3.1 / §5.2 / Art. 9).

Actors
  City   : designs verification rule m before signing.
  Owner  : chooses a stationary operating deviation vector d = (d_R, d_P) in {0,1}^2.
  Communities: R = residential (day + night limits), P = park (day limit only).

Timing (period = half year, T periods)
  1. Exposure at g:  e_g = own_g OR background_g
       own_g        = d_g and not cured_g        (owner-caused)
       background_g ~ Bernoulli(beta_g)          (traffic etc.; §3.1.1 exception -> no cure)
  2. Complaint from g ~ Bernoulli(lam_g[e_g]).
  3. Verification (campus-wide, reveals own_R, own_P exactly):
       mode 'complaint': fires if quota available AND some complaining g has sigma_g = 1
       mode 'scheduled': fires whenever quota available (i.e. every W periods)
     Quota: after a verification, none allowed for the next W-1 periods.
  4. Consequence (Art. 9): each own_g = 1 found -> cured_g = 1 forever, owner pays k. No fine.
  5. Flows: owner saves s_g per period for each live deviation; city harm w_g*h_g per period
     of owner-caused exposure; city pays c_v per verification.

Everything is computed exactly by forward propagation of the state distribution over
(quota_timer, cured_R, cured_P).
"""
from itertools import product
from dataclasses import dataclass, replace
import numpy as np

G = ("R", "P")


@dataclass
class Params:
    T: int = 40                       # 20 years of half-year periods
    s: dict = None                    # owner savings per period from deviating at g
    k: float = 30.0                   # owner cost per finding (engineering + legal, no fine)
    h: dict = None                    # city harm per exposed period at g
    w: dict = None                    # welfare weights
    lam1: dict = None                 # complaint prob if exposed
    lam0: dict = None                 # complaint prob if not exposed (nuisance complaints)
    beta: dict = None                 # background exceedance prob (not owner-caused)
    c_v: float = 2.0                  # city cost per verification (staff/consultant)

    def __post_init__(self):
        self.s = self.s or {"R": 4.0, "P": 3.0}
        self.h = self.h or {"R": 10.0, "P": 6.0}
        self.w = self.w or {"R": 1.0, "P": 1.0}
        self.lam1 = self.lam1 or {"R": 0.8, "P": 0.25}
        self.lam0 = self.lam0 or {"R": 0.20, "P": 0.03}
        self.beta = self.beta or {"R": 0.15, "P": 0.02}


@dataclass(frozen=True)
class Design:
    mode: str            # 'complaint' | 'scheduled' | 'none'
    W: int               # periods between allowed verifications (4 = once per 2 years)
    sigma: tuple         # (sigma_R, sigma_P): treat complaints from g as "reasonable"
    scope: str = "campus"  # 'campus' (draft §5.2.1: owner verifies whole campus) | 'point' (only complaining g)

    def label(self):
        cap = {1: "2/yr", 2: "1/yr", 4: "1/2yr", 8: "1/4yr"}.get(self.W, f"W={self.W}")
        if self.mode == "none":
            return "no verification"
        if self.mode == "scheduled":
            return f"scheduled {cap}"
        sc = "" if self.scope == "campus" else " point"
        return f"complaint {cap} s=({self.sigma[0]},{self.sigma[1]}){sc}"


def evaluate(p: Params, m: Design, d: tuple):
    """Exact expected outcomes for fixed owner deviation vector d=(d_R,d_P)."""
    # state: (timer, cured_R, cured_P); timer 0 = verification allowed
    dist = {(0, 0, 0): 1.0}
    owner = 0.0
    harm = {"R": 0.0, "P": 0.0}
    exposed = {"R": 0.0, "P": 0.0}
    n_ver = 0.0
    for t in range(p.T):
        new = {}
        for (timer, cR, cP), pr in dist.items():
            cured = {"R": cR, "P": cP}
            own = {g: int(d[i] and not cured[g]) for i, g in enumerate(G)}
            # flows this period
            owner += pr * sum(p.s[g] * own[g] for g in G)
            for g in G:
                harm[g] += pr * p.w[g] * p.h[g] * own[g]
                exposed[g] += pr * own[g]
            # enumerate background and complaints
            for bR, bP, qR, qP in product((0, 1), repeat=4):
                b = {"R": bR, "P": bP}
                q = {"R": qR, "P": qP}
                prob = pr
                for g in G:
                    e = int(own[g] or b[g])
                    prob *= p.beta[g] if b[g] else 1 - p.beta[g]
                    lam = p.lam1[g] if e else p.lam0[g]
                    prob *= lam if q[g] else 1 - lam
                if prob == 0:
                    continue
                verify = False
                revealed = set(G)
                if timer == 0:
                    if m.mode == "scheduled":
                        verify = True
                    elif m.mode == "complaint":
                        trig = [g for i, g in enumerate(G) if q[g] and m.sigma[i]]
                        verify = bool(trig)
                        if m.scope == "point":
                            revealed = set(trig)
                nc = dict(cured)
                if verify:
                    n_ver += prob
                    for g in revealed:
                        if own[g]:
                            nc[g] = 1
                            owner -= prob * p.k
                    nt = m.W - 1
                else:
                    nt = max(timer - 1, 0)
                key = (nt, nc["R"], nc["P"])
                new[key] = new.get(key, 0.0) + prob
        dist = new
    city_cost = sum(harm.values()) + p.c_v * n_ver
    return dict(owner=owner, harm=harm, exposed=exposed, n_ver=n_ver, city=city_cost)


def best_response(p: Params, m: Design):
    best, bestv = None, -np.inf
    for d in product((0, 1), repeat=2):
        v = evaluate(p, m, d)["owner"]
        if v > bestv + 1e-9:
            best, bestv = d, v
    return best


def design_space():
    ds = [Design("none", 4, (0, 0))]
    for W in (1, 2, 4, 8):
        ds.append(Design("scheduled", W, (1, 1)))
        for sig in ((1, 0), (0, 1), (1, 1)):
            for sc in ("campus", "point"):
                ds.append(Design("complaint", W, sig, sc))
    return ds


def solve(p: Params, floor_P=None, verbose=True):
    """Return draft, info-only, incentive-only, joint designs and their true outcomes."""
    space = design_space()
    draft = Design("complaint", 4, (1, 1))
    d_draft = best_response(p, draft)

    def true_outcome(m):
        d = best_response(p, m)
        r = evaluate(p, m, d)
        r["d"] = d
        return r

    def feasible(r):
        return floor_P is None or r["exposed"]["P"] <= floor_P + 1e-9

    # Info-only: owner behaviour treated as exogenous (d=(1,1)); pick m minimising city cost
    info = min(space, key=lambda m: evaluate(p, m, (1, 1))["city"])
    # Incentive-only: cheapest verification rule that induces full compliance
    compliant = [m for m in space if best_response(p, m) == (0, 0)]
    inc = min(compliant, key=lambda m: evaluate(p, m, (0, 0))["n_ver"]) if compliant else None
    # Joint: minimise true city cost under owner best response (with optional floor)
    cands = [m for m in space if feasible(true_outcome(m))]
    joint = min(cands, key=lambda m: true_outcome(m)["city"]) if cands else None

    rows = []
    for name, m in (("draft", draft), ("info-only", info), ("incentive-only", inc), ("joint", joint)):
        if m is None:
            rows.append((name, None, None))
            continue
        rows.append((name, m, true_outcome(m)))
    if verbose:
        print(f"{'design':15s} {'rule':34s} {'d*':8s} {'expR':>6s} {'expP':>6s} {'nVer':>6s} {'city':>8s} {'owner':>8s}")
        for name, m, r in rows:
            if m is None:
                print(f"{name:15s} (none feasible)")
                continue
            print(f"{name:15s} {m.label():34s} {str(r['d']):8s} {r['exposed']['R']:6.1f} {r['exposed']['P']:6.1f} "
                  f"{r['n_ver']:6.2f} {r['city']:8.1f} {r['owner']:8.1f}")
    return rows


if __name__ == "__main__":
    import itertools, sys
    base = Params()
    print("=== Baseline (k=30) ===")
    solve(base)

    print("\n=== Grid: where do the three designs differ? ===")
    grid = dict(k=(3, 6, 10, 30), c_v=(1, 5, 15), lam1_P=(0.05, 0.3), lam0_R=(0.05, 0.2))
    keys = list(grid)
    header = f"{'k':>3s} {'c_v':>4s} {'l1P':>4s} {'l0R':>4s} | {'incentive-only':32s} {'city':>6s} | {'joint':32s} {'city':>6s} {'d*':7s} | {'info-only':22s} {'city':>6s}"
    print(header)
    diffs = []
    for vals in itertools.product(*grid.values()):
        kw = dict(zip(keys, vals))
        p = Params(k=kw["k"], c_v=kw["c_v"],
                   lam1={"R": 0.8, "P": kw["lam1_P"]},
                   lam0={"R": kw["lam0_R"], "P": 0.03})
        rows = dict((n, (m, r)) for n, m, r in solve(p, verbose=False))
        inc_m, inc_r = rows["incentive-only"]; j_m, j_r = rows["joint"]; i_m, i_r = rows["info-only"]
        flag = "" if (inc_m == j_m) else "  <-- differ"
        print(f"{kw['k']:3d} {kw['c_v']:4d} {kw['lam1_P']:4.2f} {kw['lam0_R']:4.2f} | "
              f"{(inc_m.label() if inc_m else 'none'):32s} {(inc_r['city'] if inc_r else float('nan')):6.1f} | "
              f"{j_m.label():32s} {j_r['city']:6.1f} {str(j_r['d']):7s} | {i_m.label():22s} {i_r['city']:6.1f}{flag}")

    print("\n=== Scope experiment: campus-wide vs point verification, k=6, c_v=5 ===")
    p = Params(k=6, c_v=5, lam1={"R": 0.8, "P": 0.05}, lam0={"R": 0.2, "P": 0.03})
    for m in design_space():
        if m.mode != "complaint" or m.W != 4:
            continue
        d = best_response(p, m); r = evaluate(p, m, d)
        print(f"{m.label():34s} d*={d} expR={r['exposed']['R']:5.1f} expP={r['exposed']['P']:5.1f} nVer={r['n_ver']:5.2f} city={r['city']:7.1f} owner={r['owner']:6.1f}")

    print("\n=== Fairness floor on park exposure (<= 2 periods), k=6, c_v=5, lam1_P=0.05 ===")
    solve(p)
    print("-- with floor")
    solve(p, floor_P=2.0)
