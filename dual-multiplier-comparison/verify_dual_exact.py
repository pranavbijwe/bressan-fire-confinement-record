#!/usr/bin/env python3
"""Pure-stdlib exact rational verifier for the V28 two-time dual weight.

Exact Fraction arithmetic only (zero floats); 96 cells, 192 endpoint slacks.
"""
import sys, json
from fractions import Fraction as F
from pathlib import Path
assert sys.flags.optimize == 0
from params import *

def delta_bounds(k, N=90):
    v = (1 - k) / (1 + k); s = F(0)
    for j in range(N):
        s += v ** (2 * j + 1) / (2 * j + 1)
    lo = 2 * s
    tail = 2 * v ** (2 * N + 1) / ((2 * N + 1) * (1 - v * v))
    return lo, lo + tail

def pair(x):
    return F(int(x[0]), int(x[1]))

def verify(path=None):
    if path is None:
        path = Path(__file__).with_name("weights_v28.json")
    d = json.load(open(path))
    n = int(d["n"]); Nw = int(d["Nw"]); jl = int(d["jl"]); P = 2
    assert Nw == P * n and jl == (P - 1) * n
    assert F(d["k"]) == k_f and F(d["t"]) == t_f and int(d["M"]) == 4
    assert [F(x) for x in d["G"]] == [GM_f, GV_f]
    LM = [pair(v) for v in d["LM"]]; RP = [pair(v) for v in d["RP"]]
    assert len(LM) == Nw + 1 and len(RP) == Nw + 1
    assert LM[0] == 0 and RP[0] == 0 and LM[Nw] == 1 and RP[Nw] == 0
    assert all(v >= 0 for v in LM) and all(v >= 0 for v in RP)
    assert RP[jl] - LM[jl] == A_f / k_f
    Dlo, Dhi = delta_bounds(k_f, 90)
    Nglob = 3 * n
    wL = [F(0)] * (Nglob + 1); wR = [F(0)] * (Nglob + 1)
    for j in range(Nglob + 1):
        l = j - n
        if 0 <= l <= Nw:
            wL[j] = LM[l]; wR[j] = RP[l]
    jumps = 0
    for j in range(1, Nglob):
        pL = wL[j] + (A_f / k_f) * (wL[j + n] if j + n <= Nglob else F(0))
        pR = wR[j] + (A_f / k_f) * (wR[j + n] if j + n <= Nglob else F(0))
        J = pR - pL
        assert J >= 0, f"downward jump at global vertex {j}: {float(J)}"
        if J != 0:
            jumps += 1
    slopes = [n * (wL[j + 1] - wR[j]) for j in range(Nglob)]
    min_slack = None
    cells = 0
    for c in range(Nglob):
        S = slopes[c] + (A_f / k_f) * (slopes[c + n] if c + n < Nglob else F(0))
        ok_cell = True
        for side_idx in (0, 1):
            if side_idx == 0:
                v1 = wR[c]; v2 = wR[c + n] if c + n <= Nglob else F(0)
            else:
                v1 = wL[c + 1]; v2 = wL[c + n + 1] if c + n + 1 <= Nglob else F(0)
            Rv = (GV_f / t_f) * v1 + (GM_f / t_f) * v2
            slack = S + (Dlo * Rv if Rv >= 0 else Dhi * Rv)
            if min_slack is None or slack < min_slack:
                min_slack = slack
            assert slack > 0, f"cell constraint fail c={c} side={side_idx}: {float(slack)}"
        cells += 1
    assert eta_f > 0
    assert any(x > 0 for x in LM) and any(x > 0 for x in RP)
    print(f"[EXACT PASS] V28 dual: eta={eta_f.numerator}/{eta_f.denominator}="
          f"{float(eta_f):.9e}; cells={cells}/96; min cell slack={float(min_slack):.16e}>0; "
          f"jumps={jumps} upward; Delta in [{float(Dlo):.15f},{float(Dhi):.15f}]")
    return min_slack

if __name__ == '__main__':
    verify()
    print('VERIFY_DUAL_EXACT PASS')
