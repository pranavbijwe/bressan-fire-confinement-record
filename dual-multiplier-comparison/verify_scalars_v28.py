#!/usr/bin/env python3
"""256-bit Arb scalar, bubble, envelope, overflow and pocket verifier for V28."""
import sys, math
from fractions import Fraction as F
from itertools import product
assert sys.flags.optimize == 0
from flint import arb as R, ctx
from params import *
ctx.prec = 256

def r_frac(f):
    return R(f.numerator) / R(f.denominator)

CHECK = 0
def pos(name, val):
    global CHECK
    ok = bool(val > 0)
    print(f"[{'PASS' if ok else 'FAIL'}] {name:58s} {val.str(18)}")
    assert ok, name
    CHECK += 1
    return val

def main():
    pi = R.pi(); spi = pi.sqrt()
    lam = r_frac(lam_f); alp = r_frac(alp_f); A = r_frac(A_f)
    k = r_frac(k_f); t = r_frac(t_f)
    G1 = r_frac(GM_f); G2 = r_frac(GV_f); C0 = r_frac(C0_f)
    m0 = r_frac(m0_f); c = r_frac(c_f); d = r_frac(d_f)
    Mb = r_frac(Mb_f); Ub = r_frac(Ub_f); L = r_frac(L_f); cap = r_frac(cap_f)
    Mg = r_frac(Mg_f); Ug = r_frac(Ug_f); Delta = r_frac(Delta_f)
    cpress = r_frac(cpress_f); f0 = r_frac(f0_f)
    print("=== 1. structural / eta / envelope ===")
    assert 0 < k_f < 1 and 0 < t_f < 1 and 1 < A_f < alp_f < A_f + 1
    assert m0_f < Mb_f < Mg_f < 1 < Ub_f < Ug_f
    pos("eta exact rational > 0", r_frac(eta_f))
    assert r_frac(C0req_f) < C0
    pos("C0 - C0req", C0 - r_frac(C0req_f))
    pos("2*lam - pi", 2 * lam - pi)
    u = spi / 2; j = (lam / 2 - pi / 4).sqrt()
    pos("j^2 = lam/2 - pi/4 > 0", j)
    def I(x):
        z = (x - u) / j
        return (1 + z * z).log() / 2 + (u / j) * z.atan()
    for zf, bf, name in [(k_f * k_f, b2_f, "k^2"), (k_f ** 3, b3_f, "k^3"), (k_f, b2_f, "k")]:
        z = r_frac(zf); b = r_frac(bf)
        margin = I(t * (1 + b).sqrt()) - I(t) - (1 / z).log()
        pos(f"envelope I(t sqrt(1+b))-I(t)-log(1/{name})", margin)
    print("=== 2. overflow closure (Lemma A3 + direct cap) ===")
    w1 = (alp + A - 1) / 2; w2 = (alp + 1 - A) / 2; w3 = (A + 1 - alp) / 2
    assert w1 > 0 and w2 > 0 and w3 > 0
    fl_m = 2 * spi * (w1 * Mg.sqrt() + w2 + w3 * (1 - Mb).sqrt())
    pos("Lemma A3 floor at m=Mg,V>=1 minus cap", fl_m - cap)
    cos_phi = (alp * alp + A * A - 1) / (2 * A * alp)
    cos_chi = (alp * alp - A * A - 1) / (2 * A)
    assert -1 < cos_phi < 1 and -1 < cos_chi < 1
    phi = cos_phi.acos(); chi = cos_chi.acos()
    assert 0 < phi < chi < pi
    def eval_prof(theta):
        ua = pi - phi - theta; ya = theta + chi
        assert ua > 0 and ua < pi and ya > 0 and ya < pi
        su = ua.sin(); sy = ya.sin(); st = theta.sin()
        S = lambda z, s: (z - s * z.cos()) / (s * s)
        H = S(ua, su) + S(ya, sy); N = S(ua, su) + S(theta, st)
        xi = N / H
        lu = ua / su; ly = ya / sy; lt = theta / st
        J1 = 2 * (alp * lu + ly + A * lt)
        J2 = 2 * (A * st * N + sy * H)
        assert J1.overlaps(J2), "two Lawlor formulas disjoint"
        g = J1 / H.sqrt()
        gp = A * st * H.sqrt()
        P = sy * H.sqrt()
        return xi, g, gp, P
    lo0 = r_frac(F(1, 100)); hi0 = r_frac(F(5, 4))
    assert -phi < lo0 and hi0 < pi - chi
    def solve_bubble(xi_f, label):
        target = r_frac(xi_f)
        lo = lo0; hi = hi0
        xlo = eval_prof(lo)[0]; xhi = eval_prof(hi)[0]
        assert xlo > target, f"bad left bracket {label}: {xlo} vs {target}"
        assert target > xhi, f"bad right bracket {label}: {xhi} vs {target}"
        for _ in range(150):
            mid = (lo + hi) / 2
            xm = eval_prof(mid)[0]
            if xm > target:
                lo = mid
            elif xm < target:
                hi = mid
            else:
                lo = mid; hi = mid; break
        assert eval_prof(lo)[0] > target, f"post left bracket {label}"
        assert target > eval_prof(hi)[0], f"post right bracket {label}"
        br = lo.union(hi)
        x, g, gp, P = eval_prof(br)
        print(f"       bubble {label:14s}: theta={br.str(12)} g_lo={g.lower().str(12)} P={P.str(12)}")
        return g.lower(), gp, P
    xi_vals = {
        'Dstar': m0_f,
        'GMb1': Mb_f,
        'Gm0Ub': m0_f / Ub_f,
        'GMbUb': Mb_f / Ub_f,
    }
    Gs = {}; Ps = {}
    for name, xif in xi_vals.items():
        glo, _, Piv = solve_bubble(xif, name)
        if name in ('Gm0Ub', 'GMbUb'):
            glo = glo * Ub.sqrt()
        Gs[name] = glo; Ps[name] = Piv
    xi_max = Mg_f / (F(3, 4) + Mg_f / 4)
    _, gp_max, Pmax = solve_bubble(xi_max, "xi_max")
    pos("g'(xi_max) = A*sin(theta)*sqrt(H) > 0", gp_max)
    pos("direct cap D*+2sqrt(pi)(sqrt(Ug)-1)-cap",
        Gs['Dstar'] + 2 * spi * (Ug.sqrt() - 1) - cap)
    print("=== 3. pocket Delta_raw corners & Region A/B ===")
    corners = [('m0,1', m0_f, F(1), Gs['Dstar']),
               ('Mb,1', Mb_f, F(1), Gs['GMb1']),
               ('m0,Ub', m0_f, Ub_f, Gs['Gm0Ub']),
               ('Mb,Ub', Mb_f, Ub_f, Gs['GMbUb'])]
    for lab, mvf, vvf, glo in corners:
        Taff = C0 + G1 * (r_frac(mvf) - m0) + G2 * (r_frac(vvf) - r_frac(F(1)))
        pos(f"Delta corner {lab}: Delta - (Taff-G_lo)", Delta - (Taff - glo))
    lowA = 1 - Mb_f; highN = Ug_f - m0_f
    print("       lowA=%.6f highN=%.6f" % (float(lowA), float(highN)))
    for fvf in [f0_f, F(1, 4)]:
        fv = r_frac(fvf)
        for Nv, nlab in [(lowA, 'lowA'), (highN, 'highN')]:
            marg = (1 - c) * (2 * pi * fv * r_frac(Nv)).sqrt() - cpress * fv * r_frac(Nv) - Delta
            pos(f"Region A pocket f={float(fvf):.3f} N={nlab}", marg)
    for fvf in [f0_f, F(1, 4)]:
        fv = r_frac(fvf)
        for Vvf, vlab in [(F(1), '1'), (Ub_f, 'Ub'), (Ug_f, 'Ug')]:
            Vv = r_frac(Vvf)
            Vpf = (1 - fvf) * Vvf + fvf * Mb_f
            Vp = r_frac(Vpf)
            xif = Mb_f / Vpf
            Glo, _, _ = solve_bubble(xif, f"B_{float(fvf):.2f}_{vlab}")
            Glo = Glo * Vp.sqrt()
            Tclb = C0 + G1 * (Mb - m0) + G2 * (Vv.min(Ub) - r_frac(F(1)))
            cred = (1 - c) * (2 * pi * fv * (Vv - Mg)).sqrt()
            pos(f"Region B pocket f={float(fvf):.3f} V={vlab}", cred + Glo - Tclb)
    vstar = (3 + m0) / 4
    pos("cpress bound: cpress*sqrt(v*) - P*_upper", cpress * vstar.sqrt() - Pmax.upper())
    print("=== 4. detached / enclosing / B4 corners (clamped affine rectangles) ===")
    ms = [m0, Mb, Mg]; Vs = [r_frac(F(1)), Ub, Ug]
    for mv, Vv in product(ms, Vs):
        Tcl = C0 + G1 * (mv.min(Mb) - m0) + G2 * (Vv.min(Ub) - r_frac(F(1)))
        Nv = Vv - mv
        Ldet = 2 * spi * (alp * mv.sqrt() + ((1 - f0) * Nv).sqrt())
        Lenc = 2 * spi * (A * mv.sqrt() + ((1 - f0) * Vv + f0 * mv).sqrt())
        pos(f"detached corner m={float(mv):.4f} V={float(Vv):.3f}", Ldet - Tcl)
        pos(f"enclosing corner m={float(mv):.4f} V={float(Vv):.3f}", Lenc - Tcl)
    pos("Y_* direct: 2*CY*y_min - 4*pi",
        (2 * r_frac(CY_f) * (2 * pi * (1 - f0) * (1 - Mg)).sqrt()) - 4 * pi)
    pos("Y_* credit: 2*pi*(1-c)^2 - CY^2*f0*highN",
        2 * pi * (1 - c) ** 2 - r_frac(CY_f) ** 2 * f0 * r_frac(highN))
    for mv, Vv in product(ms, Vs):
        for fvf in [F(1, 4), F(1, 2)]:
            fv = r_frac(fvf)
            Tcl = C0 + G1 * (mv.min(Mb) - m0) + G2 * (Vv.min(Ub) - r_frac(F(1)))
            Nv = Vv - mv; nv = (1 - fv) * Nv; rv = fv * Nv
            lhs = spi * ((2 * A - 1) * mv.sqrt() + nv.sqrt() + (mv + nv).sqrt() + (2 * rv).sqrt())
            pos(f"B4 corner m={float(mv):.4f} V={float(Vv):.3f} f={float(fvf):.2f}", lhs - Tcl)
    print("=== 5. compactness cutoffs ===")
    pos("q cutoff 2*qmax*(alp+A+1)-cap", 2 * r_frac(qmax_f) * (alp + A + 1) - cap)
    pos("h cutoff 6*A-cap", 2 * r_frac(hmax_f) * A - cap)
    print(f"SCALARS_V28 PASS checks={CHECK}")

if __name__ == '__main__':
    main()
