"""Numerical checks for notes/v2_walkthrough_zh_2026-10-01.md, section 4.

Separate vs shared deposits when forfeiture is capped at beta times the
savings of the detected violations (proportionality constraint).
Two standards, per-year detection p_i, holding cost r per dollar-year.
Run: python notes/v2_proportionality_check.py
"""
import math

R = 0.1
NO_CAP = 1e9


def q(p, T):
    return 1 - (1 - p) ** T


def separate(D, p, beta, r=R, Tmax=60):
    """Least holding cost with one deposit per standard; returns (cost, [(T_i, e_i)])."""
    total, detail = 0.0, []
    for d, pi in zip(D, p):
        best = None
        for T in range(1, Tmax + 1):
            if beta * q(pi, T) >= 1 - 1e-12:  # IC feasible under the cap
                c = r * T * d / q(pi, T)
                if best is None or c < best[0]:
                    best = (c, T, d / q(pi, T))
        if best is None:
            return None
        total += best[0]
        detail.append((best[1], round(best[2], 3)))
    return total, detail


def shared_deposit(D, p, beta, T):
    """Least shared deposit at holding period T, or None if infeasible."""
    q1, q2 = q(p[0], T), q(p[1], T)
    D1, D2 = D
    if beta * q1 < 1 - 1e-12 or beta * q2 < 1 - 1e-12:
        return None

    def deters(e):
        only1 = q1 * min(e, beta * D1) >= D1 - 1e-12
        only2 = q2 * min(e, beta * D2) >= D2 - 1e-12
        both = (q1 * (1 - q2) * min(e, beta * D1)
                + (1 - q1) * q2 * min(e, beta * D2)
                + q1 * q2 * min(e, beta * (D1 + D2))) >= D1 + D2 - 1e-12
        return only1 and only2 and both

    lo, hi = 0.0, min(beta, 1e6) * (D1 + D2) + 1e-9
    if not deters(hi):
        return None
    for _ in range(100):
        mid = (lo + hi) / 2
        if deters(mid):
            hi = mid
        else:
            lo = mid
    return hi


def shared(D, p, beta, r=R, Tmax=60):
    """Least holding cost with one shared deposit; returns (cost, T, e)."""
    best = None
    for T in range(1, Tmax + 1):
        e = shared_deposit(D, p, beta, T)
        if e is not None and (best is None or r * T * e < best[0]):
            best = (r * T * e, T, round(e, 3))
    return best


def t_min(beta, p):
    if beta <= 1:
        return None  # no finite holding period deters when beta <= 1
    return max(1, math.ceil(math.log(1 - 1 / beta) / math.log(1 - p) - 1e-9))


if __name__ == "__main__":
    D, p = [1, 0.6], [0.5, 0.3]
    print("Paper example, T = 1: shared deposit by cap")
    for beta in [NO_CAP, 4, 1 / 0.3]:
        print(f"  beta={beta:.3g}: e_sh={shared_deposit(D, p, beta, 1):.3f}  (e_sep=4.000)")

    for D, p in [([1, 0.6], [0.5, 0.3]), ([1, 0.2], [0.9, 0.3]), ([1, 1], [0.5, 0.5])]:
        print(f"\nD={D}, p={p}: holding cost, T optimized")
        for beta in [NO_CAP, 3.34, 2, 1.6, 1.5, 1.25, 1.1]:
            s, h = separate(D, p, beta), shared(D, p, beta)
            if s is None or h is None:
                print(f"  beta={beta:.3g}: infeasible within Tmax")
                continue
            win = "separate" if s[0] < h[0] - 1e-9 else "shared"
            print(f"  beta={beta:.3g}: separate {s[0]:.3f} T,e={s[1]} | "
                  f"shared {h[0]:.3f} T={h[1]} e={h[2]} | {win}")

    D, p = [1, 0.6], [0.5, 0.3]
    prev = None
    for k in range(4000, 1000, -1):
        beta = k / 1000
        win = "separate" if separate(D, p, beta)[0] < shared(D, p, beta)[0] - 1e-12 else "shared"
        if prev and win != prev:
            print(f"\nPaper example: {win} becomes cheaper at beta = {beta} "
                  f"(T_min = {[t_min(beta, x) for x in p]})")
        prev = win
