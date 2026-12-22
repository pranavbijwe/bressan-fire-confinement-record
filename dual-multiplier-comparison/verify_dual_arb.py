#!/usr/bin/env python3
"""256-bit Arb verifier for the V28 two-time dual weight and integral."""
import sys, json
from fractions import Fraction as F
from pathlib import Path
assert sys.flags.optimize == 0
from flint import arb as R, ctx
from params import *
ctx.prec = 256

def r_frac(f):
    return R(f.numerator) / R(f.denominator)

def pair(x):
    return F(int(x[0]), int(x[1]))

def main():
    d = json.load(open(Path(__file__).with_name("weights_v28.json")))
    n = int(d["n"]); Nw = int(d["Nw"]); jl = int(d["jl"])
    assert n == 32 and Nw == 2 * n and jl == n
    assert F(d["k"]) == k_f and F(d["t"]) == t_f
    assert [F(x) for x in d["G"]] == [GM_f, GV_f]
    LM = [pair(v) for v in d["LM"]]; RP = [pair(v) for v in d["RP"]]
    assert len(LM) == Nw + 1 and len(RP) == Nw + 1
    assert LM[0] == 0 and RP[0] == 0 and LM[Nw] == 1 and RP[Nw] == 0
    assert all(v >= 0 for v in LM) and all(v >= 0 for v in RP)
    assert RP[jl] - LM[jl] == A_f / k_f
    Ng = 3 * n
    wL = [F(0)] * (Ng + 1); wR = [F(0)] * (Ng + 1)
    for j in range(Ng + 1):
        l = j - n
        if 0 <= l <= Nw:
            wL[j] = LM[l]; wR[j] = RP[l]
    jumps = 0
    for j in range(1, Ng):
        pL = wL[j] + (A_f / k_f) * (wL[j + n] if j + n <= Ng else F(0))
        pR = wR[j] + (A_f / k_f) * (wR[j + n] if j + n <= Ng else F(0))
        assert pR >= pL, f"downward jump at {j}"
        if pR != pL:
            jumps += 1
    slopes = [n * (wL[j + 1] - wR[j]) for j in range(Ng)]
    Delta_arb = (r_frac(F(1)) / r_frac(k_f)).log()
    min_slack_arb = None
    for c in range(Ng):
        S = slopes[c] + (A_f / k_f) * (slopes[c + n] if c + n < Ng else F(0))
        for side in (0, 1):
            if side == 0:
                v1 = wR[c]; v2 = wR[c + n] if c + n <= Ng else F(0)
            else:
                v1 = wL[c + 1]; v2 = wL[c + n + 1] if c + n + 1 <= Ng else F(0)
            Rv = (GV_f / t_f) * v1 + (GM_f / t_f) * v2
            slack_arb = r_frac(S) + Delta_arb * r_frac(Rv)
            assert slack_arb > 0, f"Arb cell constraint fail c={c} side={side}"
            if min_slack_arb is None or slack_arb < min_slack_arb:
                min_slack_arb = slack_arb
    integral = R(0)
    for l in range(Nw):
        xl = F(-2) + F(l, n); xr = F(-2) + F(l + 1, n)
        c0 = r_frac(RP[l]); c1 = r_frac(n * (LM[l + 1] - RP[l]))
        xlR = r_frac(xl); xrR = r_frac(xr)
        a = Delta_arb
        def anti(xx):
            return (2 * a * xx).exp() * ((c0 + c1 * (xx - xlR)) / (2 * a) - c1 / (4 * a * a))
        integral += a * (anti(xrR) - anti(xlR))
    assert integral > 0
    prod = r_frac(eta_f) * integral
    assert prod > 0 and eta_f > 0
    print(f"[ARB PASS] V28 dual 256-bit: n={n} cells={Ng} jumps={jumps} upward; "
          f"min_slack={min_slack_arb.str(18)}; integral={integral.str(18)}; "
          f"eta*integral={prod.str(14)}")
    print("VERIFY_DUAL_ARB PASS")

if __name__ == '__main__':
    main()
