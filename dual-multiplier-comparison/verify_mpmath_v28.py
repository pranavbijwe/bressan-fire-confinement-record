#!/usr/bin/env python3
"""Independent true 256-bit mpmath.iv verifier for V28 scalars, bubbles, pockets, dual."""
import json, sys, math
from fractions import Fraction as F
from itertools import product
from pathlib import Path
assert sys.flags.optimize == 0
import mpmath as mp
from params import *

mp.mp.dps = 80
mp.iv.prec = 256
IV = mp.iv

def ivf(f):
    return IV.mpf(f.numerator) / IV.mpf(f.denominator)

CHECK = 0
def pos(name, val):
    global CHECK
    ok = val.a > 0
    print(f"[{'PASS' if ok else 'FAIL'}] {name:58s} {mp.nstr(val.a, 18)}")
    assert ok, (name, val)
    CHECK += 1

def main():
    lam = ivf(lam_f); alp = ivf(alp_f); A = ivf(A_f); k = ivf(k_f); t = ivf(t_f)
    G1 = ivf(GM_f); G2 = ivf(GV_f); C0 = ivf(C0_f); m0 = ivf(m0_f); c = ivf(c_f)
    Mb = ivf(Mb_f); Ub = ivf(Ub_f); cap = ivf(cap_f)
    Mg = ivf(Mg_f); Ug = ivf(Ug_f); Delta = ivf(Delta_f); cpress = ivf(cpress_f)
    f0 = ivf(f0_f); CY = ivf(CY_f)
    pi = IV.pi; spi = IV.sqrt(pi)

    # 1. Exact rational dual certificate (96 cells, piecewise-linear weight)
    data = json.load(open(Path(__file__).with_name("weights_v28.json")))
    n = int(data["n"]); Nw = int(data["Nw"]); jl = int(data["jl"])
    assert n == 32 and Nw == 2 * n and jl == n
    assert F(data["k"]) == k_f and F(data["t"]) == t_f
    assert [F(x) for x in data["G"]] == [GM_f, GV_f]
    LM = [F(int(p[0]), int(p[1])) for p in data["LM"]]
    RP = [F(int(p[0]), int(p[1])) for p in data["RP"]]
    assert LM[0] == 0 and RP[0] == 0 and LM[Nw] == 1 and RP[Nw] == 0
    assert all(v >= 0 for v in LM) and all(v >= 0 for v in RP)
    assert RP[jl] - LM[jl] == A_f / k_f
    Ng = 3 * n
    wL = [F(0)] * (Ng + 1); wR = [F(0)] * (Ng + 1)
    for j in range(Ng + 1):
        l = j - n
        if 0 <= l <= Nw:
            wL[j] = LM[l]; wR[j] = RP[l]
    for j in range(1, Ng):
        pL = wL[j] + (A_f / k_f) * (wL[j + n] if j + n <= Ng else F(0))
        pR = wR[j] + (A_f / k_f) * (wR[j + n] if j + n <= Ng else F(0))
        assert pR >= pL, f"downward jump at {j}"
    Delta_iv = IV.log(IV.mpf(1) / k)
    min_sl = None
    for cc in range(Ng):
        p_s = wR[cc] + (A_f / k_f) * (wR[cc + n] if cc + n <= Ng else F(0))
        p_e = wL[cc + 1] + (A_f / k_f) * (wL[cc + n + 1] if cc + n + 1 <= Ng else F(0))
        S_c = n * (p_e - p_s)
        for v1, v2 in [
            (wR[cc], wR[cc + n] if cc + n <= Ng else F(0)),
            (wL[cc + 1], wL[cc + n + 1] if cc + n + 1 <= Ng else F(0)),
        ]:
            Rv = (GV_f / t_f) * v1 + (GM_f / t_f) * v2
            sl = ivf(S_c) + Delta_iv * ivf(Rv)
            assert sl.a > 0
            if min_sl is None or sl.a < min_sl.a:
                min_sl = sl
    pos("dual eta > 0", ivf(eta_f))
    pos("dual min cell slack (256-bit mpmath.iv)", min_sl)

    # 2. Envelopes, overflow floor
    pos("2*lam - pi", 2 * lam - pi)
    u = spi / 2; jj = IV.sqrt(lam / 2 - pi / 4)
    def I_env(x):
        z = (x - u) / jj
        return IV.log(1 + z * z) / 2 + (u / jj) * IV.atan2(z, IV.mpf(1))
    pos("envelope k^2 with b2", I_env(t * IV.sqrt(1 + ivf(b2_f))) - I_env(t) - IV.log(1 / (k * k)))
    pos("envelope k^3 with b3", I_env(t * IV.sqrt(1 + ivf(b3_f))) - I_env(t) - IV.log(1 / (k ** 3)))
    w1 = ivf((alp_f + A_f - 1) / 2); w2 = ivf((alp_f + 1 - A_f) / 2); w3 = ivf((A_f + 1 - alp_f) / 2)
    pos("Lemma A3 floor at Mg minus cap", 2 * spi * (w1 * IV.sqrt(Mg) + w2 + w3 * IV.sqrt(1 - Mb)) - cap)

    # 3. Lawlor bubble solver with dual-formula overlap
    cos_phi = (alp * alp + A * A - 1) / (2 * A * alp)
    cos_chi = (alp * alp - A * A - 1) / (2 * A)
    phi = IV.atan2(IV.sqrt(1 - cos_phi * cos_phi), cos_phi)
    chi = IV.atan2(IV.sqrt(1 - cos_chi * cos_chi), cos_chi)
    def S_fn(z):
        s = IV.sin(z); return (z - s * IV.cos(z)) / (s * s)
    def bubble_eval(th):
        ua = pi - phi - th; ya = th + chi
        assert ua.a > 0 and ua.b < pi.a and ya.a > 0 and ya.b < pi.a
        H = S_fn(ua) + S_fn(ya); N = S_fn(ua) + S_fn(th)
        xi = N / H
        J1 = 2 * (alp * (ua / IV.sin(ua)) + ya / IV.sin(ya) + A * (th / IV.sin(th)))
        J2 = 2 * (A * IV.sin(th) * N + IV.sin(ya) * H)
        assert not (J1.b < J2.a or J2.b < J1.a), "J1/J2 disjoint"
        g = J1 / IV.sqrt(H)
        gp = A * IV.sin(th) * IV.sqrt(H)
        P = IV.sin(ya) * IV.sqrt(H)
        return xi, g, gp, P

    def solve_xi(xif, tag):
        targ = ivf(xif)
        lo = ivf(F(1, 100)); hi = ivf(F(5, 4))
        assert (bubble_eval(lo)[0] > targ) == True, tag
        assert (bubble_eval(hi)[0] < targ) == True, tag
        for _ in range(180):
            mid = IV.mpf([(lo.a + hi.b) / 2, (lo.a + hi.b) / 2])
            xm = bubble_eval(mid)[0]
            if (xm > targ) == True:
                lo = mid
            elif (xm < targ) == True:
                hi = mid
            else:
                break
        assert (bubble_eval(lo)[0] > targ) == True, f"post lo {tag}"
        assert (bubble_eval(hi)[0] < targ) == True, f"post hi {tag}"
        br = IV.mpf([lo.a, hi.b])
        xi_b, g_b, gp_b, P_b = bubble_eval(br)
        assert xi_b.a <= targ.b and targ.a <= xi_b.b, f"xi overlap {tag}"
        return br, g_b, gp_b, P_b

    xi_max = Mg_f / (F(3, 4) + Mg_f / 4)
    _, _, gp_max, P_max = solve_xi(xi_max, "xi_max")
    pos("g'(xi_max) = A*sin(theta)*sqrt(H) > 0", gp_max)
    _, g_m0, _, _ = solve_xi(m0_f, "m0")
    pos("direct cap at Ug", g_m0 + 2 * spi * (IV.sqrt(Ug) - 1) - cap)
    vstar = (F(3) + m0_f) / 4
    pos("cpress*sqrt(v*) - P*(xi_max)", cpress * IV.sqrt(ivf(vstar)) - P_max)

    # Delta corner checks (using exact clamped affine values)
    for lab, mf, vf in [("m0,1", m0_f, F(1)), ("Mb,1", Mb_f, F(1)),
                        ("m0,Ub", m0_f, Ub_f), ("Mb,Ub", Mb_f, Ub_f)]:
        _, g_b, _, _ = solve_xi(mf / vf, lab)
        G_val = g_b * IV.sqrt(ivf(vf))
        T_aff = C0 + G1 * (ivf(mf) - m0) + G2 * (ivf(vf) - 1)
        pos(f"Delta corner {lab}", Delta - (T_aff - G_val))

    lowA = 1 - Mb_f; highN = Ug_f - m0_f
    for fvf in [f0_f, F(1, 4)]:
        fv = ivf(fvf)
        for Nv, nlab in [(lowA, "lowA"), (highN, "highN")]:
            rv = fv * ivf(Nv)
            pos(f"Region A f={float(fvf):.3f} {nlab}",
                (1 - c) * IV.sqrt(2 * pi * rv) - cpress * rv - Delta)

    for fvf in [f0_f, F(1, 4)]:
        fv = ivf(fvf)
        for Vvf, vlab in [(F(1), "1"), (Ub_f, "Ub"), (Ug_f, "Ug")]:
            Vpf = (1 - fvf) * Vvf + fvf * Mb_f
            Vp = ivf(Vpf)
            _, g_b, _, _ = solve_xi(Mb_f / Vpf, f"B{float(fvf):.2f}{vlab}")
            G_val = g_b * IV.sqrt(Vp)
            Vcl_f = min(Vvf, Ub_f)
            Tcl = C0 + G1 * (Mb - m0) + G2 * (ivf(Vcl_f) - 1)
            cred = (1 - c) * IV.sqrt(2 * pi * fv * (ivf(Vvf) - Mg))
            pos(f"Region B f={float(fvf):.3f} V={vlab}", cred + G_val - Tcl)

    # Detached / enclosing / B4 corners
    ms = [m0_f, Mb_f, Mg_f]; Vs = [F(1), Ub_f, Ug_f]
    for mvf in ms:
        for Vvf in Vs:
            mv = ivf(mvf); Vv = ivf(Vvf)
            mcl_f = min(mvf, Mb_f); vcl_f = min(Vvf, Ub_f)
            Tcl = C0 + G1 * (ivf(mcl_f) - m0) + G2 * (ivf(vcl_f) - 1)
            Nv = Vv - mv
            pos(f"detached m={float(mvf):.4f} V={float(Vvf):.3f}",
                2 * spi * (alp * IV.sqrt(mv) + IV.sqrt((1 - f0) * Nv)) - Tcl)
            pos(f"enclosing m={float(mvf):.4f} V={float(Vvf):.3f}",
                2 * spi * (A * IV.sqrt(mv) + IV.sqrt((1 - f0) * Vv + f0 * mv)) - Tcl)
            for fvf in [F(1, 4), F(1, 2)]:
                fv = ivf(fvf); nv = (1 - fv) * Nv; rv = fv * Nv
                lhs = spi * ((2 * A - 1) * IV.sqrt(mv) + IV.sqrt(nv)
                             + IV.sqrt(mv + nv) + IV.sqrt(2 * rv))
                pos(f"B4 m={float(mvf):.4f} V={float(Vvf):.3f} f={float(fvf):.2f}", lhs - Tcl)

    pos("Y_* direct", 2 * CY * IV.sqrt(2 * pi * (1 - f0) * (1 - Mg)) - 4 * pi)
    pos("Y_* credit", 2 * pi * (1 - c) ** 2 - CY ** 2 * f0 * ivf(highN))
    pos("qcut", 2 * ivf(qmax_f) * (alp + A + 1) - cap)
    pos("hcut", 2 * ivf(hmax_f) * A - cap)
    print(f"MPMATH_V28 PASS checks={CHECK}")

if __name__ == '__main__':
    main()
