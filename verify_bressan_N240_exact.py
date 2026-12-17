"""
Independent Zero-Float-Slip, Exact-Rational Interval-Arithmetic Verifier for
the N=240 Non-Decreasing Marginal Certificate (w = [0, 1, ..., 1], 228 rectangles).

Verifies ALL four pillars in a single self-contained script using mpmath.iv (40 dps):
  1. Exact half-integral marginal feasibility:
       marg[0] = 0, marg[k] = 1 for k = 1..239 (zero slack, zero violation),
     giving exact W2 = int_0^1 2*u*w(u) du = 1 - 1/240^2 = 57599/57600.
  2. Exact monotonicity on all 228 rectangles:
       theta(q_hi) > 0 AND 2*alpha*sqrt(pi) - g_alpha(q_hi) > 0 in mpmath.iv.
  3. Exact-rational (ZERO float64 casts inside intervals) singularity-free D2
     autodiff bounds on g''(u) and rigorous midpoint integration bounds for:
       - Worker's 2D rectangle measure (proving Lambda >= 1.629822638 > 1.629819796),
       - 1D diagonal measure on the same 228 edges (proving Lambda >= 1.629832863).
  4. Exact verification of worker's target (lam=1.62981, t=0.82762558) margin > 0.
"""
import json, time
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
import mpmath as mp
from mpmath import iv

mp.mp.dps = 40
iv.dps = 40

EDGE_FILE = Path(__file__).resolve().parent / "free_valid_edges_N240_round01.json"

class D2:
    __slots__ = ("v", "d", "dd")
    def __init__(self, v, d, dd):
        self.v, self.d, self.dd = v, d, dd
    def __add__(self, o):
        if not isinstance(o, D2):
            return D2(self.v + o, self.d, self.dd)
        return D2(self.v + o.v, self.d + o.d, self.dd + o.dd)
    def __neg__(self):
        return D2(-self.v, -self.d, -self.dd)
    def __sub__(self, o):
        if not isinstance(o, D2):
            return D2(self.v - o, self.d, self.dd)
        return D2(self.v - o.v, self.d - o.d, self.dd - o.dd)
    def __mul__(self, o):
        if not isinstance(o, D2):
            return D2(self.v * o, self.d * o, self.dd * o)
        return D2(self.v * o.v,
                  self.d * o.v + self.v * o.d,
                  self.dd * o.v + 2 * self.d * o.d + self.v * o.dd)
    def inv(self):
        v = self.v
        return D2(1 / v, -self.d / (v * v), (2 * self.d * self.d) / (v**3) - self.dd / (v * v))
    def __truediv__(self, o):
        if not isinstance(o, D2):
            return self * (iv.mpf(1) / o)
        return self * o.inv()
    def sqrt(self):
        v = self.v; s = iv.sqrt(v)
        return D2(s, self.d / (2 * s), self.dd / (2 * s) - (self.d * self.d) / (4 * s * v))

def d2_const(x): return D2(x, iv.mpf(0), iv.mpf(0))
def d2_sin(x): return D2(iv.sin(x.v), iv.cos(x.v) * x.d, -iv.sin(x.v) * x.d * x.d + iv.cos(x.v) * x.dd)
def d2_cos(x): return D2(iv.cos(x.v), -iv.sin(x.v) * x.d, -iv.cos(x.v) * x.d * x.d - iv.sin(x.v) * x.dd)

def iv_acos(x_iv):
    assert x_iv.a > 0 and x_iv.b < 1
    return iv.atan2(iv.sqrt(1 - x_iv**2), x_iv)

def eval_phi_D2(phi_iv, alpha_iv, gamma0_iv):
    assert phi_iv.a > 0 and phi_iv.b < (iv.pi - gamma0_iv).a
    phi = D2(phi_iv, iv.mpf(1), iv.mpf(0))
    sphi = d2_sin(phi); cphi = d2_cos(phi)
    w = phi + (gamma0_iv / 2)
    sw = d2_sin(w); cw = d2_cos(w)
    A1_raw = (w - sw * cw) / (sw * sw)

    th = d2_const(iv.pi - gamma0_iv) - phi
    st = d2_sin(th); ct = d2_cos(th)
    A12_raw = (th - st * ct) / (st * st)
    L12_raw = (th * iv.mpf(2)) / st

    N2 = d2_const(iv.pi) - phi + sphi * cphi
    As = (sphi * sphi) * A1_raw + N2
    o1_raw = A1_raw + A12_raw
    assert o1_raw.v.a > 0 and As.v.a > 0

    Js = sphi * L12_raw + (d2_const(iv.pi) - phi) * iv.mpf(2) + (sphi * ((w * iv.mpf(2)) / sw)) * alpha_iv
    U = sphi * (o1_raw / As).sqrt()
    G = Js / As.sqrt()
    return U, G

def find_phi_float(u_f, g0_f):
    def u_diff(phi):
        w = phi + g0_f / 2.0
        th = np.pi - g0_f - phi
        A1_raw = (w - np.sin(w) * np.cos(w)) / (np.sin(w)**2)
        A12_raw = (th - np.sin(th) * np.cos(th)) / (np.sin(th)**2)
        N2 = np.pi - phi + np.sin(phi) * np.cos(phi)
        As = (np.sin(phi)**2) * A1_raw + N2
        return np.sin(phi) * np.sqrt((A1_raw + A12_raw) / As) - u_f
    return brentq(u_diff, 1e-12, np.pi - g0_f - 1e-11, xtol=1e-14)

def bracket_phi_iv(u_lo_iv, u_hi_iv, a_iv, g0_f, g0_iv):
    p_lo_approx = find_phi_float(float(u_lo_iv.a), g0_f)
    p_hi_approx = find_phi_float(float(u_hi_iv.b), g0_f)
    eps = mp.mpf("1e-11")
    p_lo = max(mp.mpf("1e-13"), mp.mpf(p_lo_approx) - eps)
    p_hi = min(mp.mpf((iv.pi - g0_iv).a) - mp.mpf("1e-12"), mp.mpf(p_hi_approx) + eps)

    U_lo, _ = eval_phi_D2(iv.mpf(p_lo), a_iv, g0_iv)
    U_hi, _ = eval_phi_D2(iv.mpf(p_hi), a_iv, g0_iv)
    assert U_lo.v.b < u_lo_iv.a
    assert U_hi.v.a > u_hi_iv.b
    return p_lo, p_hi

def main():
    t0 = time.time()
    d = json.load(open(EDGE_FILE))
    N = d["N"]
    edges = d["edges"]
    h_frac = Fraction(1, N)
    h_iv = iv.mpf(1) / N

    # 1. Exact rational marginal feasibility check
    marg2 = [0] * N
    c_list = []
    for idx, e in enumerate(edges):
        i, j = e["i"], e["j"]
        assert isinstance(i, int) and isinstance(j, int) and 1 <= i < j < N
        c = round(2 * float(Fraction(str(e["mass"])) / h_frac))
        assert c in (1, 2) and abs(float(Fraction(str(e["mass"])) - Fraction(c, 2) * h_frac)) < 1e-12
        c_list.append(c)
        marg2[i] += c
        marg2[j] += c
    assert marg2[0] == 0 and all(m == 2 for m in marg2[1:])
    print(f"[PASS] 1. Exact marginals: N={N}, {len(edges)} edges, marg[0]=0, marg[1..{N-1}]=1 (exact, zero violation).")

    # 2 & 3. Exact monotonicity + zero-float-slip exact-rational midpoint integration
    min_mono_gap = mp.mpf("1e9")
    K_2d_lo = iv.mpf(0); K_2d_hi = iv.mpf(0)
    K_1d_lo = iv.mpf(0); K_1d_hi = iv.mpf(0)
    L_exact = Fraction(0)
    nsub = 2
    sub_h = h_iv / nsub

    for idx, (e, c) in enumerate(zip(edges, c_list)):
        i, j = e["i"], e["j"]
        a_int = round(e["alpha"] * 100)
        assert abs(e["alpha"] - a_int / 100.0) < 1e-12
        a_frac = Fraction(a_int, 100)
        a_iv = iv.mpf(a_frac.numerator) / iv.mpf(a_frac.denominator)
        assert a_iv.a > 1 and a_iv.b < 2
        a_f = float(a_frac)
        g0_f = 2.0 * np.arccos(a_f / 2.0)
        g0_iv = 2 * iv_acos(a_iv / 2)

        si = Fraction(2 * i + 1, 2 * N); sj = Fraction(2 * j + 1, 2 * N)
        L_exact += Fraction(c, 2) * h_frac * (sj + (a_frac - 1) * si)

        # Monotonicity at u_hi = (i+1)/j (since theta > 0 <=> phi < pi - gamma0, checked inside eval_phi_D2)
        u_hi_iv = iv.mpf(i + 1) / j
        ph_lo, ph_hi = bracket_phi_iv(u_hi_iv, u_hi_iv, a_iv, g0_f, g0_iv)
        _, G_hi = eval_phi_D2(iv.mpf([ph_lo, ph_hi]), a_iv, g0_iv)
        mono_gap = 2 * a_iv * iv.sqrt(iv.pi) - G_hi.v
        assert mono_gap.a > 0
        min_mono_gap = min(min_mono_gap, mp.mpf(mono_gap.a))

        # Exact rational cell box [i/N, (i+1)/N] / [j/N, (j+1)/N]
        S_iv = iv.mpf([i, i + 1]) / N
        R_iv = iv.mpf([j, j + 1]) / N
        u_box = S_iv / R_iv
        p_lo, p_hi = bracket_phi_iv(iv.mpf(u_box.a), iv.mpf(u_box.b), a_iv, g0_f, g0_iv)

        m_sub = 4
        M_gpp = mp.mpf(0)
        for k in range(m_sub):
            pa = p_lo + (p_hi - p_lo) * k / m_sub
            pb = p_lo + (p_hi - p_lo) * (k + 1) / m_sub
            U, G = eval_phi_D2(iv.mpf([pa, pb]), a_iv, g0_iv)
            assert U.d.a > 0
            gpp = G.dd / (U.d * U.d) - (G.d * U.dd) / (U.d**3)
            M_gpp = max(M_gpp, abs(mp.mpf(gpp.a)), abs(mp.mpf(gpp.b)))

        r_min = iv.mpf(j) / N
        u_max = iv.mpf(i + 1) / j
        rem_2d = (iv.mpf(M_gpp) / r_min) * (sub_h**2) * (iv.mpf(1) / 24 + u_max / 16 + (u_max**2) / 24)
        delta_iv = iv.mpf(j - i) / N
        rem_1d = (sub_h**2 / 24) * (delta_iv**2 / (r_min**3)) * iv.mpf(M_gpp)

        cell_2d_lo = iv.mpf(0); cell_2d_hi = iv.mpf(0)
        cell_1d_lo = iv.mpf(0); cell_1d_hi = iv.mpf(0)
        for a_sub in range(nsub):
            sm_iv = iv.mpf(2 * (i * nsub + a_sub) + 1) / (2 * N * nsub)
            for b_sub in range(nsub):
                rm_iv = iv.mpf(2 * (j * nsub + b_sub) + 1) / (2 * N * nsub)
                um_iv = sm_iv / rm_iv
                pm_lo, pm_hi = bracket_phi_iv(um_iv, um_iv, a_iv, g0_f, g0_iv)
                _, Gm = eval_phi_D2(iv.mpf([pm_lo, pm_hi]), a_iv, g0_iv)
                D_mid = rm_iv * Gm.v
                cell_2d_lo += (D_mid - rem_2d) / (nsub * nsub)
                cell_2d_hi += (D_mid + rem_2d) / (nsub * nsub)
                if a_sub == b_sub:
                    cell_1d_lo += (D_mid - rem_1d) / nsub
                    cell_1d_hi += (D_mid + rem_1d) / nsub

        weight_edge = (iv.mpf(c) / 2) * h_iv
        K_2d_lo += weight_edge * cell_2d_lo
        K_2d_hi += weight_edge * cell_2d_hi
        K_1d_lo += weight_edge * cell_1d_lo
        K_1d_hi += weight_edge * cell_1d_hi

    W2 = Fraction(1) - h_frac * h_frac
    L_iv = iv.mpf(L_exact.numerator) / iv.mpf(L_exact.denominator)
    W2_iv = iv.mpf(W2.numerator) / iv.mpf(W2.denominator)
    Lam_2d_lo = (K_2d_lo**2) / (4 * W2_iv * L_iv)
    Lam_2d_hi = (K_2d_hi**2) / (4 * W2_iv * L_iv)
    Lam_1d_lo = (K_1d_lo**2) / (4 * W2_iv * L_iv)
    Lam_1d_hi = (K_1d_hi**2) / (4 * W2_iv * L_iv)

    # Check worker's claimed (lam=1.62981, t=0.82762558)
    t_w = iv.mpf("0.82762558")
    lam_w = iv.mpf("1.62981")
    margin_2d = t_w * K_2d_lo - lam_w * L_iv - t_w * t_w * W2_iv
    margin_1d = t_w * K_1d_lo - lam_w * L_iv - t_w * t_w * W2_iv
    assert margin_2d.a > 0 and margin_1d.a > 0
    assert Lam_2d_lo.a > mp.mpf("1.629822")
    assert Lam_1d_lo.a > mp.mpf("1.629832")

    print(f"[PASS] 2. Monotonicity on all 228 cells: theta(q_hi)>0 & min(2*alpha*sqrt(pi)-g(q_hi)) >= {mp.nstr(min_mono_gap, 12)} > 0.")
    print(f"[PASS] 3. Exact L = {L_exact} = {float(L_exact):.15f}, Exact W2 = {W2} = {float(W2):.15f}")
    print(f"[PASS] 4. ZERO-FLOAT-SLIP 2D: K in [{mp.nstr(K_2d_lo.a, 20)}, {mp.nstr(K_2d_hi.b, 20)}], Lambda >= {mp.nstr(Lam_2d_lo.a, 18)} (<= {mp.nstr(Lam_2d_hi.b, 18)})")
    print(f"[PASS] 5. ZERO-FLOAT-SLIP 1D: K in [{mp.nstr(K_1d_lo.a, 20)}, {mp.nstr(K_1d_hi.b, 20)}], Lambda >= {mp.nstr(Lam_1d_lo.a, 18)} (<= {mp.nstr(Lam_1d_hi.b, 18)})")
    print(f"[PASS] 6. Benchmark (lam=1.62981, t=0.82762558) margin: 2D >= +{mp.nstr(margin_2d.a, 12)}, 1D >= +{mp.nstr(margin_1d.a, 12)} ({time.time()-t0:.2f}s)")

if __name__ == "__main__":
    main()
