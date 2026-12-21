#!/usr/bin/env python3
"""
Standalone 5D interval branch-and-bound verifier for the V23 Bressan lower
bound Lambda = 1.6616 at BOTH 200-bit and 256-bit Arb precision.

Regions:
  1) Affine box:      m in [m0, split], V in [1, U], q in [0, 0.76],
                      s in [0, split],  h in [0, 3]
  2) Constant cap:    m in [split, M], V in [1, U], q in [0, 0.76],
                      s in [0, M],      h in [0, 3]

Zero imports from other project directories. Fail-closed: any uncertified
box at max depth or failed guard exits nonzero.
"""

import math
import sys
import time
from fractions import Fraction

assert sys.flags.optimize == 0, "run Python with assertions enabled (no -O)"

from flint import arb as R, fmpq as Q, ctx

# Exact rational parameters for Lambda = 1.6616.
alp_f   = Fraction("1.34")
A_f     = Fraction("1.0001")
k_f     = Fraction("0.405")
t_f     = Fraction("0.875")
GM_f    = Fraction("2.161")
GV_f    = Fraction("1.44")
L_f     = Fraction("0.060")
C0_f    = Fraction("4.619295")
M_f     = Fraction("0.24")
U_f     = Fraction("1.065")
m0_f    = k_f * k_f
d_f     = (1 - k_f) / t_f
cap_f   = C0_f + L_f
split_f = m0_f + L_f / GM_f
qmax_f  = Fraction("0.76")
hmax_f  = Fraction("3")

assert 0 < k_f < 1 and 1 < A_f < alp_f < A_f + 1
assert m0_f < split_f < M_f < 1 < U_f
assert qmax_f > 0 and hmax_f > 0


def r_frac(f: Fraction) -> R:
    return R(Q(f.numerator, f.denominator))


# Heuristic floating-point angle proposals only; never trusted for soundness.
def propose_circ_angle(area: float, half_chord: float) -> float:
    if half_chord <= 0.0:
        return math.pi - 1e-4
    if area <= 0.0:
        return 1e-4
    lo, hi = 1e-6, math.pi - 1e-6
    q2 = half_chord * half_chord
    for _ in range(24):
        z = 0.5 * (lo + hi)
        s = math.sin(z)
        c = math.cos(z)
        if area * s * s > q2 * (z - s * c):
            lo = z
        else:
            hi = z
    return 0.5 * (lo + hi)


def propose_ceiling_angles(area: float, q: float, H: float):
    if q <= 0.0:
        return math.pi - 1e-4, 0.0
    lo = 2.0 * math.atan2(max(H, 1e-9), q)
    lo = max(1e-5, min(lo, math.pi - 1e-4))
    hi = math.pi - 1e-5
    for _ in range(24):
        z = 0.5 * (lo + hi)
        r = H / max(1.0 - math.cos(z), 1e-12)
        flat_len = 2.0 * q - 2.0 * r * math.sin(z)
        if r * r * (z - math.sin(z) * math.cos(z)) + flat_len * H < area:
            lo = z
        else:
            hi = z
    z = 0.5 * (lo + hi)
    r = H / max(1.0 - math.cos(z), 1e-12)
    flat_len = 2.0 * q - 2.0 * r * math.sin(z)
    xi = flat_len / r if r > 0 else 0.0
    if xi + 2.0 * z > 2.0 * math.pi - 1e-9:
        blo, bhi = 1e-4, math.pi - 1e-4
        eps = 1e-9

        def obj(b):
            f = 2.0 * math.pi - 2.0 * b - eps
            R0 = 2.0 * q / (2.0 * math.sin(b) + f)
            return R0 * R0 * (math.sin(b) * math.cos(b) + 0.5 * f) - f * R0 * H

        for _ in range(34):
            m1 = (2.0 * blo + bhi) / 3.0
            m2 = (blo + 2.0 * bhi) / 3.0
            if obj(m1) < obj(m2):
                blo = m1
            else:
                bhi = m2
        b = 0.5 * (blo + bhi)
        return b, max(0.0, 2.0 * math.pi - 2.0 * b - eps)
    return z, max(0.0, min(xi, 2.0 * math.pi - 2.0 * z - 1e-9))


def make_circ_coeffs(z_float: float):
    PI = R.pi()
    z = R(z_float)
    assert z > 0 and z < PI, f"Invalid circ angle {z}"
    s = z.sin()
    c = z.cos()
    assert s > 0
    return 4 * z, 4 * z * c / s


def make_ceil_coeffs(beta_float: float, xi_float: float):
    PI = R.pi()
    beta = R(beta_float)
    xi = R(xi_float)
    jstar = 2 * beta + xi
    assert beta > 0 and beta < PI, f"Invalid beta {beta}"
    assert xi >= 0, f"Invalid xi {xi}"
    assert jstar <= 2 * PI, f"Invalid jstar {jstar}"
    s = beta.sin()
    c = beta.cos()
    denom = 2 * s + xi
    assert denom > 0
    uR = R(2) / denom
    c0 = 2 * jstar
    c1 = 2 * jstar * uR * uR * (s * c + xi / 2)
    c2 = 2 * jstar * xi * uR
    return c0, c1, c2


def cert_box(box_frac, affine: bool):
    """
    Return None if box is provably infeasible, False if it must be subdivided,
    or a positive Arb lower bound on the certified margin over the box.
    """
    (ml, mr), (vl, vr), (ql, qr), (sl, sr), (hl, hr) = box_frac
    alp = r_frac(alp_f)
    A = r_frac(A_f)
    GM = r_frac(GM_f)
    GV = r_frac(GV_f)
    C0 = r_frac(C0_f)
    m0 = r_frac(m0_f)
    d = r_frac(d_f)
    cap = r_frac(cap_f)
    D_FLOAT = float(d_f)

    # Exact rational feasibility pruning: s >= q*h with nonnegative q,h, s <= m.
    if sl > mr or ql * hl > sr:
        return None

    mid_f = [(lo + hi) / 2 for lo, hi in box_frac]
    mc, vc, qc, sc, hc = [float(x) for x in mid_f]

    zw0, zw1 = make_circ_coeffs(propose_circ_angle(mc - sc, qc))
    zx0, zx1 = make_circ_coeffs(propose_circ_angle(sc, qc))
    zb0, zb1 = make_circ_coeffs(propose_circ_angle(2.0 * (sc - qc * hc), math.hypot(qc, hc)))
    zy0, zy1 = make_circ_coeffs(propose_circ_angle(vc - mc + sc, qc))
    ec0, ec1, ec2 = make_ceil_coeffs(*propose_ceiling_angles(vc - mc + sc, qc, hc + D_FLOAT))

    B_arb = [r_frac(lo).union(r_frac(hi)) for lo, hi in box_frac]
    mid_arb = [r_frac(x) for x in mid_f]

    def eval_polys(pt):
        m, v, q, s, h = pt
        return [
            # 0: W circular arc (8)
            (zw0 * (m - s) + zw1 * q * q,
             [zw0, R(0), 2 * zw1 * q, -zw0, R(0)]),
            # 1: X circular arc (8)
            (zx0 * s + zx1 * q * q,
             [R(0), R(0), 2 * zx1 * q, zx0, R(0)]),
            # 2: X inner height arc (9)
            (2 * zb0 * (s - q * h) + zb1 * (q * q + h * h),
             [R(0), R(0), 2 * zb1 * q - 2 * zb0 * h, 2 * zb0, 2 * zb1 * h - 2 * zb0 * q]),
            # 3: Y circular arc (8)
            (zy0 * (v - m + s) + zy1 * q * q,
             [-zy0, zy0, 2 * zy1 * q, zy0, R(0)]),
            # 4: Y outer ceiling (10)
            (ec0 * (v - m + s) + ec1 * q * q - ec2 * q * (h + d),
             [-ec0, ec0, 2 * ec1 * q - ec2 * (h + d), ec0, -ec2 * q]),
            # 5: W/Y straight chord 4*q^2
            (4 * q * q, [R(0), R(0), 8 * q, R(0), R(0)]),
            # 6: X straight bound 4*(q^2 + h^2)
            (4 * (q * q + h * h), [R(0), R(0), 8 * q, R(0), 8 * h]),
        ]

    Z = eval_polys(B_arb)
    groups = ([0, 5], [1, 2, 6], [3, 4, 5])

    def target(m_val: R, v_val: R) -> R:
        if affine:
            return C0 + GM * (m_val - m0) + GV * (v_val - 1)
        return cap

    # Method 1: direct lower bound using positive parts of polynomial lower bounds.
    best_direct = [max(g, key=lambda idx: float(Z[idx][0].lower())) for g in groups]
    lw, lx, ly = [Z[idx][0].lower().max(R(0)).sqrt() for idx in best_direct]
    direct_gap = alp * lw + A * lx + ly - target(r_frac(mr), r_frac(vr))
    if direct_gap > 0:
        return direct_gap.lower()

    # Method 2: centered mean-value form with polynomials positive on the whole box.
    T_mid = eval_polys(mid_arb)
    best_mid = [max(g, key=lambda idx: float(T_mid[idx][0])) for g in groups]
    if all(Z[idx][0] > 0 for idx in best_mid):
        iW, iX, iY = best_mid
        val_mid = (alp * T_mid[iW][0].sqrt() + A * T_mid[iX][0].sqrt()
                   + T_mid[iY][0].sqrt() - target(mid_arb[0], mid_arb[1]))
        weights = (alp, A, R(1))
        gap = val_mid
        for axis in range(5):
            deriv = R(0)
            for wt, idx in zip(weights, best_mid):
                deriv = deriv + wt * Z[idx][1][axis] / (2 * Z[idx][0].sqrt())
            if affine and axis == 0:
                deriv = deriv - GM
            elif affine and axis == 1:
                deriv = deriv - GV
            gap = gap + deriv * (B_arb[axis] - mid_arb[axis])
        if gap > 0:
            return gap.lower()

    return False


def run_region(label: str, m_lo: Fraction, m_hi: Fraction, affine: bool,
               s_hi: Fraction, max_depth: int = 60):
    t0 = time.time()
    init_box = [
        (m_lo, m_hi),
        (Fraction(1), U_f),
        (Fraction(0), qmax_f),
        (Fraction(0), s_hi),
        (Fraction(0), hmax_f),
    ]
    assert m_lo < m_hi and s_hi >= m_hi and max_depth > 0
    stack = [(init_box, 0)]
    proved = 0
    empty = 0
    depth_max = 0
    min_margin = R(100)
    axis_weights = [3.0, 1.0, 2.0, 4.0, 1.0]

    while stack:
        box, depth = stack.pop()
        if depth > depth_max:
            depth_max = depth
        if depth >= max_depth:
            raise RuntimeError(f"{label}: hit max_depth={max_depth} on box {box}")
        res = cert_box(box, affine)
        if res is None:
            empty += 1
        elif res is False:
            axis = max(range(5), key=lambda i: float(box[i][1] - box[i][0]) * axis_weights[i])
            lo, hi = box[axis]
            mid = (lo + hi) / 2
            left = box[:axis] + [(lo, mid)] + box[axis + 1:]
            right = box[:axis] + [(mid, hi)] + box[axis + 1:]
            stack.append((left, depth + 1))
            stack.append((right, depth + 1))
        else:
            assert res > 0
            proved += 1
            min_margin = min_margin.min(res)

    dt = time.time() - t0
    return proved, empty, depth_max, min_margin, dt


def run_precision(prec: int):
    ctx.prec = prec
    print(f"=== {prec}-bit Arb 5D box verification (split={split_f}) ===", flush=True)
    results = []
    for label, m_lo, m_hi, affine, s_hi, expected in [
        ("AFFINE", m0_f, split_f, True, split_f, (9824, 64, 40)),
        ("CONSTANT_CAP", split_f, M_f, False, M_f, (3449, 44, 41)),
    ]:
        proved, empty, depth_max, min_margin, dt = run_region(label, m_lo, m_hi, affine, s_hi)
        assert (proved, empty, depth_max) == expected, (
            f"{prec}-bit {label}: counts {(proved, empty, depth_max)} != {expected}"
        )
        assert min_margin > 0
        print(f"[PASS] {prec}-bit {label:12s} | proved={proved:6d} | empty={empty:4d} | "
              f"max_depth={depth_max:2d} | min_margin={min_margin.str(16)} | elapsed={dt:.2f}s",
              flush=True)
        results.append((label, proved, empty, depth_max, min_margin))
    return results


def main():
    for prec in (200, 256):
        assert prec >= 200
        run_precision(prec)
    print("BOXES_5D PASS 200-bit and 256-bit")


if __name__ == "__main__":
    main()
