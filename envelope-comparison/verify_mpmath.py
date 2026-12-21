#!/usr/bin/env python3
"""
Secondary independent 200-bit interval-arithmetic cross-check using mpmath.iv
for the V23 Bressan lower bound Lambda = 1.6616.

Checks structural guards, scalar margins, Lawlor bubbles, V23 exact envelope,
direct-U cap, all Section 5/7 checks, and the exact rational terminal ODE
certificate at (384, 48) and (768, 96). Fail-closed.
"""

import sys
from fractions import Fraction
from itertools import product

assert sys.flags.optimize == 0, "run Python with assertions enabled (no -O)"

import mpmath
from mpmath import iv

iv.prec = 200

CK = 0


def iv_frac(f: Fraction):
    return iv.mpf(f.numerator) / iv.mpf(f.denominator)


def iv_pos(name: str, val):
    global CK
    ok = (val.a > 0)
    print(f"[{'PASS' if ok else 'FAIL'}] {name:48s} in [{float(val.a):.15e}, {float(val.b):.15e}]")
    assert ok, f"mpmath.iv FAILED: {name} = {val}"
    CK += 1


def iv_min(x, y):
    return iv.mpf([min(x.a, y.a), min(x.b, y.b)])


def iv_max(x, y):
    return iv.mpf([max(x.a, y.a), max(x.b, y.b)])


def main():
    global CK
    CK = 0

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
    bmin_f  = L_f / (C_f * t_f)
    vstar_f = (3 + m0_f) / 4
    eta_f   = t_f * C0_f - lam_f * (1 + (alp_f - 1) * k_f) - 2 * t_f * t_f * (1 + A_f * k_f)

    # Exact fail-closed rational guards.
    assert 0 < k_f < 1
    assert t_f > 0 and GM_f > 0 and GV_f > 0 and L_f > 0 and bmax_f > 0
    assert 1 < A_f < alp_f < A_f + 1 and 0 < c_f < 1
    assert 0 < C_f < 2 and D_f >= C_f
    assert m0_f < split_f < M_f < 1 < U_f
    assert 0 < bmin_f < bmax_f and eta_f > 0
    print("[PASS] All exact rational structural inequalities hold.")
    CK += 1

    lam  = iv_frac(lam_f)
    alp  = iv_frac(alp_f)
    A    = iv_frac(A_f)
    k    = iv_frac(k_f)
    t    = iv_frac(t_f)
    GM   = iv_frac(GM_f)
    GV   = iv_frac(GV_f)
    L    = iv_frac(L_f)
    C0   = iv_frac(C0_f)
    M    = iv_frac(M_f)
    U    = iv_frac(U_f)
    bmax = iv_frac(bmax_f)
    f0   = iv_frac(f0_f)
    qmax = iv_frac(qmax_f)
    hmax = iv_frac(hmax_f)
    m0   = iv_frac(m0_f)
    c    = iv_frac(c_f)
    cap  = iv_frac(cap_f)
    C    = iv_frac(C_f)
    D    = iv_frac(D_f)
    vstar = iv_frac(vstar_f)
    eta  = iv_frac(eta_f)

    pi = iv.pi
    spi = iv.sqrt(pi)
    delta = t * t - spi * t + lam / 2

    print("=== V23 MPMATH.IV 200-BIT SCALAR CROSS-CHECK ===")
    iv_pos("eta", eta)
    iv_pos("2*lam - pi", 2 * lam - pi)
    iv_pos("delta", delta)
    iv_pos("2*t < sqrt(pi)", spi - 2 * t)
    iv_pos("loggap", C * iv.log(1 / k) - iv.log(A / k))

    u = spi / 2
    j = iv.sqrt(lam / 2 - pi / 4)

    def I_env(x):
        z = (x - u) / j
        return iv.log(1 + z * z) / 2 + (u / j) * iv.atan2(z, iv.mpf(1))

    iv_pos("V23 envelope", I_env(t * iv.sqrt(1 + bmax)) - I_env(t) - iv.log(1 / k))

    # Terminal ODE certificate at two exact rational grids.
    a_coef = 2 * spi / (t * (1 + iv.sqrt(1 + bmax)))
    iv_pos("a_coef", a_coef)
    for N, bins in ((384, 48), (768, 96)):
        assert N > 0 and bins > 0
        e_f = (1 - k_f) / N
        e = iv_frac(e_f)
        cells = []
        for i in range(N):
            ri = iv_frac(k_f + i * e_f)
            si = iv_frac(k_f + (i + 1) * e_f)
            z_step = 2 * delta * si * e / (t * t * k * k)
            cells.append((ri, si, z_step))

        worst = None
        zero = iv.mpf(0)
        for b_idx in range(bins):
            lo = iv_frac(bmin_f + (bmax_f - bmin_f) * b_idx / bins)
            hi = iv_frac(bmin_f + (bmax_f - bmin_f) * (b_idx + 1) / bins)
            F_val = iv.mpf(1)
            H_val = iv.mpf(1)
            for ri, si, z_step in cells:
                m_val = iv_max(F_val - z_step / lo, zero)
                F_val = m_val * (1 + a_coef * e / si)
                s1 = (C * H_val + (D - C) * m_val) / si
                s2 = L * ri / (t * k * k * hi)
                H_val = H_val + e * iv_min(s1, s2)
            m_bin = H_val - A / k
            worst = m_bin if worst is None else iv_min(worst, m_bin)
        iv_pos(f"V23 terminal ({N}x{bins})", worst)

    # Lawlor double-bubble profile.
    cphi = (alp * alp + A * A - 1) / (2 * A * alp)
    cchi = (alp * alp - A * A - 1) / (2 * A)
    assert cphi.a > -1 and cphi.b < 1 and cchi.a > -1 and cchi.b < 1
    phi = iv.atan2(iv.sqrt(1 - cphi * cphi), cphi)
    chi = iv.atan2(iv.sqrt(1 - cchi * cchi), cchi)

    def S_seg(z):
        return (z - iv.sin(z) * iv.cos(z)) / (iv.sin(z) ** 2)

    def l_arc(z):
        return z / iv.sin(z)

    def prof(th):
        u_a = pi - phi - th
        y_a = th + chi
        H = S_seg(u_a) + S_seg(y_a)
        xi = (S_seg(u_a) + S_seg(th)) / H
        J = 2 * (alp * l_arc(u_a) + l_arc(y_a) + A * l_arc(th))
        return xi, J / iv.sqrt(H), iv.sin(y_a) * iv.sqrt(H)

    def solve(q):
        lo, hi = iv_frac(Fraction(1, 1000)), iv_frac(Fraction(14, 10))
        assert lo.a > (-phi).b and hi.b < (pi - chi).a
        xi_lo, xi_hi = prof(lo)[0], prof(hi)[0]
        assert xi_lo.a > q.b and xi_hi.b < q.a, (
            f"Bad mpmath bracket: {xi_lo}, {xi_hi}, {q}"
        )
        for _ in range(120):
            mid = (lo + hi) / 2
            val = prof(mid)[0]
            if val.a > q.b:
                lo = mid
            elif val.b < q.a:
                hi = mid
            else:
                raise RuntimeError("bisection overlap")
        br = iv.mpf([lo.a, hi.b])
        return prof(br)

    _, D_star, _ = solve(m0)
    _, g_M, _ = solve(M)
    _, _, P_Mv = solve(M / vstar)
    Delta = C0 - D_star

    iv_pos("chord - GM", (g_M - D_star) / (M - m0) - GM)
    iv_pos("E - cap", g_M - cap)
    iv_pos("disk", 2 * alp * spi - cap)
    iv_pos("directU", D_star + 2 * spi * (iv.sqrt(U) - 1) - cap)
    iv_pos("derivU", spi / iv.sqrt(U) - GV)
    iv_pos("pressure slack", iv_frac(Fraction(22, 10)) - P_Mv / iv.sqrt(vstar))

    low_N, high_N = 1 - M, U - m0
    iv_pos("B1a", (1 - c) * iv.sqrt(2 * pi * low_N * f0)
           - iv_frac(Fraction(22, 10)) * high_N * f0 - Delta)
    iv_pos("B1b", (1 - c) * iv.sqrt(iv_frac(Fraction(1, 2)) * pi * low_N)
           - iv_frac(Fraction(22, 10)) * high_N / 4 - Delta)

    b4_aff = None
    b4_cap = None
    for mv, Vv, fv in product([m0, M], [iv.mpf(1), U],
                              [iv_frac(Fraction(1, 4)), iv_frac(Fraction(1, 2))]):
        Nv = Vv - mv
        nv = (1 - fv) * Nv
        rv = fv * Nv
        lhs = spi * ((2 * A - 1) * iv.sqrt(mv) + iv.sqrt(nv)
                     + iv.sqrt(mv + nv) + iv.sqrt(2 * rv))
        diff_aff = lhs - (C0 + GM * (mv - m0) + GV * (Vv - 1))
        diff_cap = lhs - cap
        b4_aff = diff_aff if b4_aff is None else iv_min(b4_aff, diff_aff)
        b4_cap = diff_cap if b4_cap is None else iv_min(b4_cap, diff_cap)
    iv_pos("B4 affine min", b4_aff)
    iv_pos("B4 cap min", b4_cap)

    n_min = low_N * (1 - f0)
    iv_pos("detached", 2 * spi * (alp * iv.sqrt(m0) + iv.sqrt(n_min)) - cap)
    iv_pos("enclosing exact", 2 * spi * (A * iv.sqrt(m0) + iv.sqrt(1 - f0 * high_N)) - cap)
    iv_pos("enclosing weaker", 2 * spi * (A * iv.sqrt(m0) + iv.sqrt(1 - f0)) - cap)
    iv_pos("Y* length y_min > 2.1", iv.sqrt(2 * pi * n_min) - iv_frac(Fraction(21, 10)))
    iv_pos("Y* length 6*2.1 > 4*pi", iv_frac(Fraction(126, 10)) - 4 * pi)
    iv_pos("Y* length 6*y_min > 4*pi", 6 * iv.sqrt(2 * pi * n_min) - 4 * pi)
    iv_pos("Y* credit", 2 * pi * (1 - c) ** 2 - 9 * f0 * high_N)
    iv_pos("q cutoff", 2 * qmax * (alp + A + 1) - cap)
    iv_pos("h cutoff", 2 * hmax * A - cap)

    assert CK >= 29, f"expected at least 29 mpmath checks, got {CK}"
    print(f"\nMPMATH_CROSSCHECK PASS CHECKS={CK}")


if __name__ == "__main__":
    main()
