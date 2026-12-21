#!/usr/bin/env python3
"""
Standalone 256-bit Arb verification for the V23 Bressan lower bound
Lambda = 1.6616 (alpha = 1.34, A = 1.0001, k = 0.405, t = 0.875,
GM = 2.161, GV = 1.44, L = 0.060, C0 = 4.619295, M = 0.24,
U = 1.065, bmax = 0.1081).

Checks every parameter range, Lawlor double-bubble profile (both formulas),
V23 exact envelope integral, V23 small-b/main-b finite ODE certificate with
exact rational cells and bins, every Section 4/5/7 scalar estimate including
all detached/enclosing/Y* and cutoff checks, and the Lawlor bisection bracket.
Fail-closed: any failed guard or assertion exits nonzero.
"""

import sys
from fractions import Fraction
from itertools import product

assert sys.flags.optimize == 0, "run Python with assertions enabled (no -O)"

from flint import arb as R, fmpq as Q, ctx

ctx.prec = 256

CHECK_COUNT = 0


def q_of(s: str) -> Q:
    f = Fraction(s)
    return Q(f.numerator, f.denominator)


def r_of(s: str) -> R:
    return R(q_of(s))


def r_frac(f: Fraction) -> R:
    return R(Q(f.numerator, f.denominator))


def check_pos(name: str, val: R, min_expected=None):
    global CHECK_COUNT
    ok = bool(val > 0)
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {name:54s} = {val.str(18)}")
    if not ok:
        raise AssertionError(f"FAILED strict positivity: {name} = {val}")
    if min_expected is not None:
        assert val > R(min_expected), f"{name} = {val} not > {min_expected}"
    CHECK_COUNT += 1


def terminal_certificate(lam_f, k_f, t_f, C_f, D_f, L_f, A_f, bmin_f, bmax_f,
                         eta_f, N: int, bins: int):
    # Fail-closed finite-certificate guards.
    assert isinstance(N, int) and N > 0, "N must be a positive integer"
    assert isinstance(bins, int) and bins > 0, "bins must be a positive integer"
    assert 0 < bmin_f < bmax_f, "require 0 < bmin < bmax"
    assert eta_f > 0, "require eta > 0"

    k = r_frac(k_f)
    t = r_frac(t_f)
    C = r_frac(C_f)
    D = r_frac(D_f)
    L = r_frac(L_f)
    A = r_frac(A_f)
    bmin = r_frac(bmin_f)
    bmax = r_frac(bmax_f)
    pi = R.pi()
    spi = pi.sqrt()

    delta = t * t - spi * t + r_frac(lam_f) / 2
    check_pos("delta (>0)", delta)
    a_coef = 2 * spi / (t * (1 + (1 + bmax).sqrt()))
    check_pos("a_coef (>0)", a_coef)

    e_f = (1 - k_f) / N
    e = r_frac(e_f)
    cells = []
    for i in range(N):
        ri_f = k_f + i * e_f
        si_f = k_f + (i + 1) * e_f
        assert i < N - 1 or si_f == Fraction(1)
        ri = r_frac(ri_f)
        si = r_frac(si_f)
        z_step = 2 * delta * si * e / (t * t * k * k)
        cells.append((ri, si, z_step))

    worst = None
    for b_idx in range(bins):
        lo_f = bmin_f + (bmax_f - bmin_f) * b_idx / bins
        hi_f = bmin_f + (bmax_f - bmin_f) * (b_idx + 1) / bins
        assert b_idx < bins - 1 or hi_f == bmax_f
        lo = r_frac(lo_f)
        hi = r_frac(hi_f)
        assert lo > 0 and hi >= lo

        F_val = R(1)
        H_val = R(1)
        for ri, si, z_step in cells:
            # Sound lower bound on m = max(0, F - 2*delta*s*e/(t^2*k^2*lo)).
            m_val = (F_val - z_step / lo).max(R(0))
            F_val = m_val * (1 + a_coef * e / si)
            slope1 = (C * H_val + (D - C) * m_val) / si
            slope2 = L * ri / (t * k * k * hi)
            H_val = H_val + e * slope1.min(slope2)

        margin_bin = H_val - A / k
        worst = margin_bin if worst is None else worst.min(margin_bin)

    check_pos(f"V23 terminal (N={N}, bins={bins})", worst)
    return worst


def main():
    global CHECK_COUNT
    CHECK_COUNT = 0

    # Exact decimal parameters as exact Fractions.
    lam_f  = Fraction("1.6616")
    alp_f  = Fraction("1.34")
    A_f    = Fraction("1.0001")
    k_f    = Fraction("0.405")
    t_f    = Fraction("0.875")
    GM_f   = Fraction("2.161")
    GV_f   = Fraction("1.44")
    L_f    = Fraction("0.060")
    C0_f   = Fraction("4.619295")
    M_f    = Fraction("0.24")
    U_f    = Fraction("1.065")
    bmax_f = Fraction("0.1081")
    f0_f   = Fraction("0.002")
    qmax_f = Fraction("0.76")
    hmax_f = Fraction("3")

    m0_f    = k_f * k_f
    c_f     = alp_f - A_f
    d_f     = (1 - k_f) / t_f
    cap_f   = C0_f + L_f
    split_f = m0_f + L_f / GM_f
    C_f     = k_f * GM_f / (A_f * t_f)
    D_f     = GV_f / t_f
    bmin_f  = L_f / (C_f * t_f)  # = A*L/(k*GM), exact rational
    vstar_f = (3 + m0_f) / 4
    eta_f   = t_f * C0_f - lam_f * (1 + (alp_f - 1) * k_f) - 2 * t_f * t_f * (1 + A_f * k_f)

    print("=== EXACT RATIONAL IDENTITIES ===")
    print(f"m0    = {m0_f} = {float(m0_f):.12f}")
    print(f"c     = {c_f} = {float(c_f):.12f}")
    print(f"d     = {d_f} = {float(d_f):.12f}")
    print(f"cap   = {cap_f} = {float(cap_f):.12f}")
    print(f"split = {split_f} = {float(split_f):.15f}")
    print(f"C     = {C_f} = {float(C_f):.15f}")
    print(f"D     = {D_f} = {float(D_f):.15f}")
    print(f"bmin  = {bmin_f} = {float(bmin_f):.15f}")
    print(f"vstar = {vstar_f} = {float(vstar_f):.12f}")
    print(f"eta   = {eta_f} = {float(eta_f):.15e}")

    lam  = r_frac(lam_f)
    alp  = r_frac(alp_f)
    A    = r_frac(A_f)
    k    = r_frac(k_f)
    t    = r_frac(t_f)
    GM   = r_frac(GM_f)
    GV   = r_frac(GV_f)
    L    = r_frac(L_f)
    C0   = r_frac(C0_f)
    M    = r_frac(M_f)
    U    = r_frac(U_f)
    bmax = r_frac(bmax_f)
    f0   = r_frac(f0_f)
    qmax = r_frac(qmax_f)
    hmax = r_frac(hmax_f)

    m0    = r_frac(m0_f)
    c     = r_frac(c_f)
    cap   = r_frac(cap_f)
    split = r_frac(split_f)
    C     = r_frac(C_f)
    D     = r_frac(D_f)
    bmin  = r_frac(bmin_f)
    vstar = r_frac(vstar_f)
    eta   = r_frac(eta_f)

    pi = R.pi()
    spi = pi.sqrt()

    print("\n=== 1. PARAMETER RANGE & BASIC STRUCTURAL GUARDS ===")
    assert 0 < k_f < 1
    assert t_f > 0 and GM_f > 0 and GV_f > 0 and L_f > 0 and bmax_f > 0
    assert 1 < A_f < alp_f < A_f + 1
    assert 0 < c_f < 1
    assert 0 < C_f < 2 and D_f >= C_f
    assert m0_f < split_f < M_f < 1 < U_f
    assert 0 < bmin_f < bmax_f
    assert eta_f > 0
    print("[PASS] All exact rational structural inequalities hold.")
    CHECK_COUNT += 1

    check_pos("eta (exact rational > 0)", eta)
    check_pos("2*lam - pi (>0 so j>0)", 2 * lam - pi)
    delta = t * t - spi * t + lam / 2
    check_pos("delta (>0)", delta)
    check_pos("2*t < sqrt(pi) (bonus)", spi - 2 * t)
    check_pos("loggap = C*log(1/k)-log(A/k)", C * (1 / k).log() - (A / k).log())

    print("\n=== 2. V23 EXACT ENVELOPE INTEGRAL ===")
    u = spi / 2
    j = (lam / 2 - pi / 4).sqrt()

    def I_env(x: R) -> R:
        z = (x - u) / j
        return (1 + z * z).log() / 2 + (u / j) * z.atan()

    env_margin = I_env(t * (1 + bmax).sqrt()) - I_env(t) - (1 / k).log()
    check_pos("V23 envelope I(t*sqrt(1+bmax))-I(t)-log(1/k)", env_margin)

    print("\n=== 3. V23 TERMINAL ODE FINITE CERTIFICATE (EXACT RATIONAL PARTITIONS) ===")
    terminal_certificate(lam_f, k_f, t_f, C_f, D_f, L_f, A_f, bmin_f, bmax_f, eta_f, 384, 48)
    terminal_certificate(lam_f, k_f, t_f, C_f, D_f, L_f, A_f, bmin_f, bmax_f, eta_f, 768, 96)

    print("\n=== 4. LAWLOR WEIGHTED DOUBLE BUBBLE PROFILE (BOTH FORMULAS) ===")
    cos_phi = (alp * alp + A * A - 1) / (2 * A * alp)
    cos_chi = (alp * alp - A * A - 1) / (2 * A)
    assert abs(cos_phi) < 1 and abs(cos_chi) < 1
    phi = cos_phi.acos()
    chi = cos_chi.acos()
    assert 0 < phi < chi < pi
    print(f"phi = {phi.str(18)}, chi = {chi.str(18)}, pi - chi = {(pi - chi).str(18)}")

    def S_seg(z: R) -> R:
        return (z - z.sin() * z.cos()) / (z.sin() ** 2)

    def l_arc(z: R) -> R:
        return z / z.sin()

    def eval_profile(theta: R):
        u_ang = pi - phi - theta
        y_ang = theta + chi
        assert u_ang > 0 and u_ang < pi
        assert y_ang > 0 and y_ang < pi
        H_val = S_seg(u_ang) + S_seg(y_ang)
        N_val = S_seg(u_ang) + S_seg(theta)
        xi_val = N_val / H_val
        J_val = 2 * (alp * l_arc(u_ang) + l_arc(y_ang) + A * l_arc(theta))
        g_direct = J_val / H_val.sqrt()
        g_ident = 2 * H_val.sqrt() * (A * xi_val * theta.sin() + y_ang.sin())
        P_star = y_ang.sin() * H_val.sqrt()
        return xi_val, g_direct, g_ident, P_star

    def solve_bubble(xi_target: R, label: str):
        # pi - chi ~= 1.468327 for alpha=1.34, so hi=1.4 is strictly inside the domain.
        lo_f = Fraction(1, 1000)
        hi_f = Fraction(7, 5)  # 1.4
        lo = r_frac(lo_f)
        hi = r_frac(hi_f)
        assert -phi < lo < hi < pi - chi, f"Bracket outside (-phi, pi-chi): {label}"
        xi_lo = eval_profile(lo)[0]
        xi_hi = eval_profile(hi)[0]
        assert xi_lo > xi_target and xi_hi < xi_target, (
            f"Bad opposite-sign bracket for {label}: {xi_lo}, {xi_hi}, {xi_target}"
        )
        for _ in range(140):
            mid = (lo + hi) / 2
            xi_mid = eval_profile(mid)[0]
            if xi_mid > xi_target:
                lo = mid
            elif xi_mid < xi_target:
                hi = mid
            else:
                raise ArithmeticError(f"Bisection indeterminate at {label}")
        bracket = lo.union(hi)
        xi_b, g1, g2, P_b = eval_profile(bracket)
        assert g1.overlaps(g2), f"Energy formula mismatch at {label}: {g1} vs {g2}"
        print(f"bubble({label:5s}): theta in {bracket.str(16)}, g1={g1.str(16)}, P*={P_b.str(16)}")
        return g1, g2, P_b

    D_star, D_star2, _ = solve_bubble(m0, "m0")
    g_M, g_M2, _ = solve_bubble(M, "M")
    _, _, P_star_Mv = solve_bubble(M / vstar, "M/v*")

    Delta = C0 - D_star
    print(f"Delta = C0 - D* = {Delta.str(18)}")

    print("\n=== 5. SECTION 4 MASS RESTRICTION CHECKS (V23) ===")
    chord = (g_M - D_star) / (M - m0)
    check_pos("chord - GM", chord - GM)
    check_pos("E-cap = g(M) - (C0+L)", g_M - cap)
    check_pos("disk = 2*alpha*sqrt(pi) - (C0+L)", 2 * alp * spi - cap)
    check_pos("V23 directU = D*+2*sqrt(pi)*(sqrt(U)-1)-(C0+L)",
              D_star + 2 * spi * (U.sqrt() - 1) - cap)
    check_pos("V23 derivU = sqrt(pi)/sqrt(U) - GV", spi / U.sqrt() - GV)

    print("\n=== 6. SECTION 5 EXTERIOR DECOMPOSITION CHECKS ===")
    low_N = 1 - M
    high_N = U - m0
    print(f"N range = [{low_N.str(10)}, {high_N.str(10)}]")

    check_pos("pressure slack = 2.2 - P*(M/v*)/sqrt(v*)",
              r_of("2.2") - P_star_Mv / vstar.sqrt())

    for fname, fval in [("B1a (f=0.002)", f0), ("B1b (f=0.25)", R(1) / 4)]:
        b1 = (1 - c) * (2 * pi * low_N * fval).sqrt() - r_of("2.2") * high_N * fval - Delta
        check_pos(fname, b1)

    b4_aff_min = None
    b4_cap_min = None
    for m_val, V_val, f_val in product([m0, M], [R(1), U], [R(1) / 4, R(1) / 2]):
        N_val = V_val - m_val
        n_val = (1 - f_val) * N_val
        r_val = f_val * N_val
        lhs = spi * ((2 * A - 1) * m_val.sqrt() + n_val.sqrt()
                     + (m_val + n_val).sqrt() + (2 * r_val).sqrt())
        m_aff = lhs - (C0 + GM * (m_val - m0) + GV * (V_val - 1))
        m_cap = lhs - cap
        b4_aff_min = m_aff if b4_aff_min is None else b4_aff_min.min(m_aff)
        b4_cap_min = m_cap if b4_cap_min is None else b4_cap_min.min(m_cap)
    check_pos("B4 affine min (8 corners)", b4_aff_min)
    check_pos("B4 cap min (8 corners)", b4_cap_min)

    n_min = low_N * (1 - f0)
    check_pos("detached (f<0.002)", 2 * spi * (alp * m0.sqrt() + n_min.sqrt()) - cap)
    check_pos("enclosing exact (f<0.002)",
              2 * spi * (A * m0.sqrt() + (1 - f0 * high_N).sqrt()) - cap)
    check_pos("enclosing weaker (1-f0)",
              2 * spi * (A * m0.sqrt() + (1 - f0).sqrt()) - cap)
    check_pos("Y* length: y_min > 2.1", (2 * pi * n_min).sqrt() - r_of("2.1"))
    check_pos("Y* length: 6*2.1 > 4*pi", r_of("12.6") - 4 * pi)
    check_pos("Y* length: 6*y_min > 4*pi", 6 * (2 * pi * n_min).sqrt() - 4 * pi)
    check_pos("Y* credit: 2*pi*(1-c)^2 - 9*f0*high_N",
              2 * pi * (1 - c) ** 2 - 9 * f0 * high_N)

    print("\n=== 7. SECTION 7 COMPACTNESS CUTOFFS ===")
    check_pos("q <= 0.76 cutoff", 2 * qmax * (alp + A + 1) - cap)
    check_pos("h <= 3 cutoff", 2 * hmax * A - cap)

    assert CHECK_COUNT >= 28, f"expected at least 28 scalar checks, got {CHECK_COUNT}"
    print(f"\nSCALARS_TERMINAL PASS CHECKS={CHECK_COUNT}")


if __name__ == "__main__":
    main()
