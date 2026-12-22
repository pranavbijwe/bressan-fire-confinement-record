#!/usr/bin/env python3
"""Sound 5D interval B&B for the V28 clamped-target flat roof on [m0,Mg]x[1,Ug].

Uses the FIXED region origin in the affine target (no sub-box target reset) and
asserts exact four-corner agreement with the clamped target
    C0 + G1*(min(m,Mb) - m0) + G2*(min(V,Ub) - 1).
Runs at both 200-bit and 256-bit Arb by default.
"""
import math, sys, time
from fractions import Fraction
assert sys.flags.optimize == 0
from flint import arb as R, ctx
from params import *

def r_frac(f):
    return R(f.numerator) / R(f.denominator)

def propose_circ_angle(area, half_chord):
    if half_chord <= 0:
        return math.pi - 1e-4
    if area <= 0:
        return 1e-4
    lo, hi = 1e-6, math.pi - 1e-6
    q2 = half_chord * half_chord
    for _ in range(26):
        z = 0.5 * (lo + hi)
        s = math.sin(z); c = math.cos(z)
        if area * s * s > q2 * (z - s * c):
            lo = z
        else:
            hi = z
    return 0.5 * (lo + hi)

def propose_ceil_angles(area, q, H):
    if q <= 0:
        return math.pi - 1e-4, 0.0
    lo = 2.0 * math.atan2(max(H, 1e-9), q)
    lo = max(1e-5, min(lo, math.pi - 1e-4))
    hi = math.pi - 1e-5
    for _ in range(26):
        z = 0.5 * (lo + hi)
        r = H / max(1.0 - math.cos(z), 1e-12)
        flat = 2.0 * q - 2.0 * r * math.sin(z)
        if r * r * (z - math.sin(z) * math.cos(z)) + flat * H < area:
            lo = z
        else:
            hi = z
    z = 0.5 * (lo + hi)
    r = H / max(1.0 - math.cos(z), 1e-12)
    flat = 2.0 * q - 2.0 * r * math.sin(z)
    xi = flat / r if r > 0 else 0.0
    if xi + 2.0 * z > 2.0 * math.pi - 1e-9:
        blo, bhi = 1e-4, math.pi - 1e-4
        eps = 1e-9
        def obj(b):
            f = 2.0 * math.pi - 2.0 * b - eps
            R0 = 2.0 * q / (2.0 * math.sin(b) + f)
            return R0 * R0 * (math.sin(b) * math.cos(b) + 0.5 * f) - f * R0 * H
        for _ in range(36):
            m1 = (2.0 * blo + bhi) / 3.0
            m2 = (blo + 2.0 * bhi) / 3.0
            if obj(m1) < obj(m2):
                blo = m1
            else:
                bhi = m2
        b = 0.5 * (blo + bhi)
        return b, max(0.0, 2.0 * math.pi - 2.0 * b - eps)
    return z, max(0.0, min(xi, 2.0 * math.pi - 2.0 * z - 1e-9))

def make_circ_coeffs(zf):
    PI = R.pi(); z = R(zf)
    assert z > 0 and z < PI
    s = z.sin(); c = z.cos()
    assert s > 0
    return 4 * z, 4 * z * c / s

def make_ceil_coeffs(bf, xi_f):
    PI = R.pi(); beta = R(bf); xi = R(xi_f)
    j = 2 * beta + xi
    assert beta > 0 and beta < PI and xi >= 0 and j <= 2 * PI
    s = beta.sin(); c = beta.cos(); den = 2 * s + xi
    assert den > 0
    uR = R(2) / den
    c0 = 2 * j
    c1 = 2 * j * uR * uR * (s * c + xi / 2)
    c2 = 2 * j * xi * uR
    return c0, c1, c2

def cert_box(box_frac, m_reg_lo, v_reg_lo, gm_f, gv_f, base_f):
    (ml, mr), (vl, vr), (ql, qr), (sl, sr), (hl, hr) = box_frac
    if sl > mr or ql * hl > sr:
        return None
    alp = r_frac(alp_f); A = r_frac(A_f); d = r_frac(d_f)
    gmR = r_frac(gm_f); gvR = r_frac(gv_f); baseR = r_frac(base_f)
    m_org = r_frac(m_reg_lo); v_org = r_frac(v_reg_lo)

    def target_true(mv, vv):
        return baseR + gmR * (mv - m_org) + gvR * (vv - v_org)

    mid_f = [(lo + hi) / 2 for lo, hi in box_frac]
    mc, vc, qc, sc, hc = [float(x) for x in mid_f]
    zw0, zw1 = make_circ_coeffs(propose_circ_angle(mc - sc, qc))
    zx0, zx1 = make_circ_coeffs(propose_circ_angle(sc, qc))
    zb0, zb1 = make_circ_coeffs(propose_circ_angle(2 * (sc - qc * hc), math.hypot(qc, hc)))
    zy0, zy1 = make_circ_coeffs(propose_circ_angle(vc - mc + sc, qc))
    ec0, ec1, ec2 = make_ceil_coeffs(*propose_ceil_angles(vc - mc + sc, qc, hc + float(d_f)))
    B_arb = [r_frac(lo).union(r_frac(hi)) for lo, hi in box_frac]
    mid_arb = [r_frac(x) for x in mid_f]

    def eval_polys(pt):
        m, v, q, s, h = pt
        return [
            (zw0 * (m - s) + zw1 * q * q, [zw0, R(0), 2 * zw1 * q, -zw0, R(0)]),
            (zx0 * s + zx1 * q * q, [R(0), R(0), 2 * zx1 * q, zx0, R(0)]),
            (2 * zb0 * (s - q * h) + zb1 * (q * q + h * h),
             [R(0), R(0), 2 * zb1 * q - 2 * zb0 * h, 2 * zb0, 2 * zb1 * h - 2 * zb0 * q]),
            (zy0 * (v - m + s) + zy1 * q * q, [-zy0, zy0, 2 * zy1 * q, zy0, R(0)]),
            (ec0 * (v - m + s) + ec1 * q * q - ec2 * q * (h + d),
             [-ec0, ec0, 2 * ec1 * q - ec2 * (h + d), ec0, -ec2 * q]),
            (4 * q * q, [R(0), R(0), 8 * q, R(0), R(0)]),
            (4 * (q * q + h * h), [R(0), R(0), 8 * q, R(0), 8 * h]),
        ]

    Z = eval_polys(B_arb)
    groups = ([0, 5], [1, 2, 6], [3, 4, 5])
    best_direct = [max(g, key=lambda idx: float(Z[idx][0].lower())) for g in groups]
    lw, lx, ly = [Z[idx][0].lower().max(R(0)).sqrt() for idx in best_direct]
    direct_gap = alp * lw + A * lx + ly - target_true(r_frac(mr), r_frac(vr))
    if direct_gap > 0:
        return direct_gap.lower()

    T_mid = eval_polys(mid_arb)
    best_mid = [max(g, key=lambda idx: float(T_mid[idx][0])) for g in groups]
    if all(Z[idx][0] > 0 for idx in best_mid):
        iW, iX, iY = best_mid
        val_mid = (alp * T_mid[iW][0].sqrt() + A * T_mid[iX][0].sqrt()
                   + T_mid[iY][0].sqrt() - target_true(mid_arb[0], mid_arb[1]))
        weights = (alp, A, R(1))
        gap = val_mid
        for axis in range(5):
            deriv = R(0)
            for wt, idx in zip(weights, best_mid):
                deriv = deriv + wt * Z[idx][1][axis] / (2 * Z[idx][0].sqrt())
            if axis == 0:
                deriv = deriv - gmR
            elif axis == 1:
                deriv = deriv - gvR
            gap = gap + deriv * (B_arb[axis] - mid_arb[axis])
        if gap > 0:
            return gap.lower()
    return False

def run_region(label, m_lo, m_hi, v_lo, v_hi, gm_f, gv_f, base_f, max_depth=60):
    t0 = time.time()
    # Exact four-corner agreement with the clamped target.
    for m_c in (m_lo, m_hi):
        for v_c in (v_lo, v_hi):
            lhs = base_f + gm_f * (m_c - m_lo) + gv_f * (v_c - v_lo)
            rhs = C0_f + GM_f * (min(m_c, Mb_f) - m0_f) + GV_f * (min(v_c, Ub_f) - 1)
            assert lhs == rhs, (label, m_c, v_c, lhs, rhs)
    init_box = [(m_lo, m_hi), (v_lo, v_hi), (Fraction(0), qmax_f),
                (Fraction(0), m_hi), (Fraction(0), hmax_f)]
    stack = [(init_box, 0)]
    proved = 0; empty = 0; depth_max = 0; min_margin = R(100)
    axis_weights = [3.0, 1.0, 2.0, 4.0, 1.0]
    while stack:
        box, depth = stack.pop()
        if depth > depth_max:
            depth_max = depth
        if depth >= max_depth:
            raise RuntimeError(f"{label}: hit max_depth on {box}")
        res = cert_box(box, m_lo, v_lo, gm_f, gv_f, base_f)
        if res is None:
            empty += 1
        elif res is False:
            axis = max(range(5), key=lambda i: float(box[i][1] - box[i][0]) * axis_weights[i])
            lo, hi = box[axis]; mid = (lo + hi) / 2
            left = box[:axis] + [(lo, mid)] + box[axis + 1:]
            right = box[:axis] + [(mid, hi)] + box[axis + 1:]
            stack.append((left, depth + 1)); stack.append((right, depth + 1))
        else:
            assert res > 0
            proved += 1
            min_margin = min_margin.min(res)
    return proved, empty, depth_max, min_margin, time.time() - t0

def run_precision(prec):
    ctx.prec = prec
    def tg(m, v):
        return C0_f + GM_f * (min(m, Mb_f) - m0_f) + GV_f * (min(v, Ub_f) - 1)
    regions = [
        ("R1_[m0,Mb]x[1,Ub]", m0_f, Mb_f, Fraction(1), Ub_f, GM_f, GV_f, tg(m0_f, Fraction(1))),
        ("R2_[Mb,Mg]x[1,Ub]", Mb_f, Mg_f, Fraction(1), Ub_f, Fraction(0), GV_f, tg(Mb_f, Fraction(1))),
        ("R3_[m0,Mb]x[Ub,Ug]", m0_f, Mb_f, Ub_f, Ug_f, GM_f, Fraction(0), tg(m0_f, Ub_f)),
        ("R4_[Mb,Mg]x[Ub,Ug]", Mb_f, Mg_f, Ub_f, Ug_f, Fraction(0), Fraction(0), tg(Mb_f, Ub_f)),
    ]
    tot = 0
    for label, mlo, mhi, vlo, vhi, gm, gv, base in regions:
        proved, empty, dmax, mm, dt = run_region(label, mlo, mhi, vlo, vhi, gm, gv, base)
        tot += proved
        print(f"[PASS] {prec}-bit {label}: proved={proved} empty={empty} depth={dmax} "
              f"min_margin={mm.str(14)} time={dt:.2f}s", flush=True)
        assert mm > 0
    print(f"BOXES_V28 PASS {prec}-bit total_proved={tot}")

def main():
    precs = [200, 256] if len(sys.argv) == 1 else [int(sys.argv[1])]
    for prec in precs:
        run_precision(prec)

if __name__ == '__main__':
    main()
