"""
Numerical evaluation of the Lancaster §3.3 clean-energy menu under the screening model
(clean_energy_menu_screening_model_2026-09-15.md).

Type theta = procurement premium ($/MWh) for clean coverage, theta ~ U[lo, hi].
Cost   c(q, theta) = theta * E * g(q),  g(1)=1.
         linear: g(q)=q ;  convex: g(q)=(q+gamma q^2)/(1+gamma)
Benefit B(q) = b * q * E   (b = city's shadow value per covered MWh, $/MWh)
Fund multiplier lambda.  Outside option = comply 100% at cost c(1,theta)  (rho large).
IR binds at the lowest type (U(lo) = -c(1,lo)); see note §4 of the model page.
"""
import numpy as np

MWH_PER_MW_YEAR = 8760.0


def energy_MWh(mw, load_factor=0.8, years=10):
    return mw * MWH_PER_MW_YEAR * load_factor * years


def g(q, gamma):
    return (q + gamma * q ** 2) / (1 + gamma)


def draft_menu_outcome(E, tiers, lo, hi, b, lam, gamma, n=20001):
    """tiers: list of (q, P). Each type picks min theta*E*g(q)+P. Returns shares, coverage, payment, value."""
    th = np.linspace(lo, hi, n)
    costs = np.array([th * E * g(q, gamma) + P for q, P in tiers])   # tiers x n
    choice = costs.argmin(axis=0)
    q_of = np.array([tiers[i][0] for i in choice])
    P_of = np.array([tiers[i][1] for i in choice])
    shares = [(choice == i).mean() for i in range(len(tiers))]
    cov = q_of.mean()
    pay = P_of.mean()
    value = b * E * cov + lam * pay
    return dict(shares=shares, coverage=cov, payment=pay, value=value)


def optimal_menu(E, lo, hi, b, lam, gamma, qmin=0.6, n=4001, nq=401):
    """Pointwise maximisation of the virtual objective with IR binding at the bottom.
       objective per type: b q E + lam * [ (1-F)/f * c_theta(q,theta) - c(q,theta) ]  (+ const lam*c(1,lo))
       uniform: (1-F)/f = hi - theta.  c_theta = E g(q)."""
    th = np.linspace(lo, hi, n)
    qs = np.linspace(qmin, 1.0, nq)
    G = g(qs, gamma)
    best_q = np.empty(n)
    for i, t in enumerate(th):
        obj = b * qs * E + lam * ((hi - t) * E * G - t * E * G)
        best_q[i] = qs[obj.argmax()]
    # monotone check (should be nonincreasing); iron by pooling if violated
    if np.any(np.diff(best_q) > 1e-9):
        best_q = np.minimum.accumulate(best_q)
    # payments from envelope: P(theta) = c(1,lo) - c(q,theta) + int_lo^theta c_theta(q(s),s) ds
    cth = E * g(best_q, gamma)
    integ = np.concatenate([[0.0], np.cumsum(0.5 * (cth[1:] + cth[:-1]) * np.diff(th))])
    P = lo * E - th * E * g(best_q, gamma) + integ
    cov = best_q.mean()
    pay = P.mean()
    value = b * E * cov + lam * pay
    # summarise the schedule as tiers
    uniq = np.unique(np.round(best_q, 3))
    return dict(coverage=cov, payment=pay, value=value, q=best_q, P=P, th=th, n_tiers=len(uniq),
                thresholds=[float(th[np.argmax(best_q < 1 - 1e-9)])] if best_q.min() < 1 else [])


def fmt_m(x):
    return f"{x/1e6:6.2f}M"


def run(label, mw, tiers, lo, hi, gamma, b_list=(0, 2, 5, 10), lam=1.0):
    E = energy_MWh(mw)
    print(f"\n### {label}: {mw} MW, E={E/1e6:.2f} TWh over 10y, theta~U[{lo},{hi}] $/MWh, gamma={gamma}, lambda={lam}")
    print(f"{'b':>4s} | {'draft: share100/80/60':24s} {'cov':>5s} {'E[P]':>8s} {'V':>9s} | {'opt: tiers':>10s} {'thr':>6s} {'cov':>5s} {'E[P]':>8s} {'V':>9s} | {'loss%':>6s}")
    for b in b_list:
        d = draft_menu_outcome(E, tiers, lo, hi, b, lam, gamma)
        o = optimal_menu(E, lo, hi, b, lam, gamma)
        sh = "/".join(f"{s:4.2f}" for s in d["shares"])
        thr = f"{o['thresholds'][0]:6.2f}" if o["thresholds"] else "  none"
        loss = 100 * (o["value"] - d["value"]) / o["value"] if o["value"] > 0 else float("nan")
        print(f"{b:4.0f} | {sh:24s} {d['coverage']:5.3f} {fmt_m(d['payment']):>8s} {fmt_m(d['value']):>9s} | "
              f"{o['n_tiers']:10d} {thr} {o['coverage']:5.3f} {fmt_m(o['payment']):>8s} {fmt_m(o['value']):>9s} | {loss:6.1f}")
    return E


if __name__ == "__main__":
    LPW = [(1.0, 0.0), (0.8, 5e6), (0.6, 10e6)]
    LPE_campus = [(1.0, 0.0), (0.8, 2.5e6), (0.6, 5e6)]     # reading A: $ per campus
    LPE_bldg = [(1.0, 0.0), (0.8, 5e6), (0.6, 10e6)]        # reading B: $ per building x2

    print("=== A. REC-anywhere definition, linear cost ===")
    run("LPW", 100, LPW, 0, 10, 0.0)
    run("LPW (200 MW)", 200, LPW, 0, 10, 0.0)
    run("LPE reading A (per campus)", 105, LPE_campus, 0, 10, 0.0)
    run("LPE reading B (per building)", 105, LPE_bldg, 0, 10, 0.0)

    print("\n=== B. REC-anywhere, convex cost gamma=1 (middle tier can be used) ===")
    run("LPW", 100, LPW, 0, 10, 1.0)

    print("\n=== C. Regional-PPA definition: theta~U[5,30], linear cost ===")
    run("LPW", 100, LPW, 5, 30, 0.0)

    print("\n=== D. Fund multiplier lambda=1.5, REC-anywhere, linear ===")
    run("LPW", 100, LPW, 0, 10, 0.0, lam=1.5)

    print("\n=== E. Draft thresholds (indifference theta, $/MWh) ===")
    for name, mw, tiers in (("LPW", 100, LPW), ("LPE-A", 105, LPE_campus), ("LPE-B", 105, LPE_bldg)):
        E = energy_MWh(mw)
        t1 = tiers[1][1] / (0.2 * E); t2 = (tiers[2][1] - tiers[1][1]) / (0.2 * E)
        print(f"{name:6s} E={E/1e6:.2f} TWh  theta(100 vs 80)={t1:5.2f}  theta(80 vs 60)={t2:5.2f}  implied $/MWh of shortfall = {tiers[1][1]/(0.2*E):.2f}")
