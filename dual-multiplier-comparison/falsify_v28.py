#!/usr/bin/env python3
r"""
Independent 12,000+ randomized geometric falsification test for V28 1.6660 = 833/500
across 8 adversarial shape families (ZERO worker imports!).
"""
import math, random, time

LAM = 1.6660
ALP = 1.29
A   = 1.15
K   = 0.4075
T   = 0.8705
G1  = 1.95
G2  = 1.80
C0  = 4.696893
M0  = K * K
D_DIST = (1.0 - K) / T
B2  = 117090899541 / 500000000000
B3  = 374658100449 / 1000000000000
MB  = M0 + M0 * B3
UB  = 1.0 + B2
MG  = 0.545
W1  = (ALP + A - 1.0) / 2.0
W2  = (ALP + 1.0 - A) / 2.0
W3  = (A + 1.0 - ALP) / 2.0

def T_clamped(m, V):
    return C0 + G1 * min(max(m - M0, 0.0), MB - M0) + G2 * min(max(V - 1.0, 0.0), UB - 1.0)

def solve_z(area, q):
    if area <= 0: return 1e-12
    lo, hi = 1e-10, math.pi - 1e-10
    q2 = q * q
    for _ in range(48):
        z = 0.5 * (lo + hi); s = math.sin(z)
        if area * s * s > q2 * (z - s * math.cos(z)): lo = z
        else: hi = z
    return 0.5 * (lo + hi)

def run_falsification():
    rng = random.Random(20261223)
    t0 = time.time()
    counts = {}; min_gap = {}; violations = 0; total = 0

    def record(fam, Q, m_raw, V_raw, extra=""):
        nonlocal violations, total
        total += 1
        targ = T_clamped(m_raw, V_raw)
        gap = Q - targ
        counts[fam] = counts.get(fam, 0) + 1
        if fam not in min_gap or gap < min_gap[fam][0]:
            min_gap[fam] = (gap, Q, targ, m_raw, V_raw, extra)
        if gap <= 0:
            violations += 1
            print(f"[VIOLATION!] {fam}: Q={Q:.6f} targ={targ:.6f} gap={gap:.6f} m={m_raw:.5f} V={V_raw:.5f} {extra}")

    # Family 1: Near-extremal wrapped E_wrap-like caps on disk K
    for _ in range(4000):
        m = rng.uniform(M0, MB); r1 = math.sqrt(m / math.pi)
        rho = rng.uniform(0.3 * D_DIST, D_DIST); R_out = r1 + rho
        R_s = rng.uniform(0.55 * rho, min(r1 + 0.49 * rho, 0.99 * R_out))
        gamma = rng.uniform(0.01, math.pi - 0.1); d_c = R_out - R_s
        cos_delta = (r1*r1 + d_c*d_c - R_s*R_s) / (2 * r1 * d_c)
        cos_beta  = (R_s*R_s + d_c*d_c - r1*r1) / (2 * R_s * d_c)
        if abs(cos_delta) < 0.9999 and abs(cos_beta) < 0.9999:
            delta = math.acos(cos_delta); phi_1 = gamma + delta
            if phi_1 < math.pi - 0.02:
                beta = math.acos(cos_beta); arc_s = math.pi - beta
                tri = 0.5 * r1 * d_c * math.sin(delta)
                half_N = 0.5 * gamma * (R_out**2 - r1**2) + tri + 0.5 * R_s**2 * arc_s - 0.5 * r1**2 * delta
                V = m + 2.0 * half_N
                if 1.0 <= V <= UB:
                    Q = ALP * 2*(math.pi - phi_1)*r1 + A * 2*phi_1*r1 + 2*gamma*R_out + 2*arc_s*R_s
                    record("1_wrapped_Ewrap_cap", Q, m, V, f"rho={rho:.3f},gam={gamma:.3f}")

    # Family 2: Non-convex annuli (triggers m_K > Mg overflow!)
    n2 = 0
    while n2 < 2500:
        m = rng.uniform(M0, MB); V = rng.uniform(1.0, UB)
        r_in = rng.uniform(0.01, D_DIST)
        R_E = math.sqrt(r_in*r_in + m/math.pi); R_D = math.sqrt(V/math.pi)
        if R_D >= R_E and (R_D - R_E) <= D_DIST:
            Q = (ALP*2*math.pi*R_E + A*2*math.pi*r_in) if abs(R_D - R_E) < 1e-12 else (A*2*math.pi*(R_E + r_in) + 2*math.pi*R_D)
            m_K = math.pi * R_E * R_E
            if m_K >= MG:
                assert Q >= 2 * math.sqrt(math.pi) * (W1 * math.sqrt(MG) + W2 + W3 * math.sqrt(1 - MB)) - 1e-9
            record("2_nonconvex_annulus", Q, m, V, f"r_in={r_in:.3f},m_K={m_K:.3f}")
            n2 += 1

    # Family 3: Eccentric crescents
    n3 = 0
    while n3 < 2000:
        m = rng.uniform(M0, MB); V = rng.uniform(1.0, UB)
        r_in = rng.uniform(0.02, D_DIST)
        R_E = math.sqrt(r_in*r_in + m/math.pi); R_D = math.sqrt(V/math.pi)
        if R_D >= R_E and (R_D - R_E) <= D_DIST:
            Q = A * 2 * math.pi * (R_E + r_in) + 2 * math.pi * R_D
            record("3_eccentric_crescent", Q, m, V, f"r_in={r_in:.3f},m_K={math.pi*R_E**2:.3f}")
            n3 += 1

    # Family 4: Non-convex deep-bay rectangles
    n4 = 0
    while n4 < 2000:
        m = rng.uniform(M0, MB); V = rng.uniform(1.0, UB)
        m_K = rng.uniform(m + 0.01, min(V, 0.95)); bay = m_K - m
        ar = rng.uniform(0.3, 3.0); W = math.sqrt(m_K * ar); H = m_K / W
        bw_min = bay / (0.95 * H)
        if bw_min < 0.95 * W:
            bw = rng.uniform(bw_min, 0.95 * W); bh = bay / bw; h_ext = (V - m_K) / W
            if 0.0 <= h_ext <= D_DIST and min(0.5 * bw, bh) <= D_DIST:
                Q = ALP*(2*H + W - bw) + A*(W + bw + 2*bh) + (W + 2*h_ext + bw)
                record("4_nonconvex_bay_rect", Q, m, V, f"m_K={m_K:.3f}")
                n4 += 1

    # Family 5: Detached disks
    for _ in range(1500):
        m = rng.uniform(M0, MB); V = rng.uniform(1.0, UB)
        r1 = math.sqrt(m / math.pi)
        kd = max(1, int(math.ceil((V - m) / (math.pi * (D_DIST / 2.0)**2))))
        re = math.sqrt((V - m) / (kd * math.pi))
        record("5_detached_disks", ALP*2*math.pi*r1 + kd*2*math.pi*re, m, V, f"k={kd}")

    # Family 6: Enclosing offset ellipses
    for _ in range(1500):
        m = rng.uniform(M0, MB); V = rng.uniform(1.0, UB)
        ar = rng.uniform(1.0, 5.0); a = math.sqrt((m/math.pi)*ar); b = (m/math.pi)/a
        P_E = 0.0; Np = 128
        for i in range(Np):
            t1 = 2*math.pi*i/Np; t2 = 2*math.pi*(i+1)/Np
            P_E += math.hypot(a*(math.cos(t2)-math.cos(t1)), b*(math.sin(t2)-math.sin(t1)))
        rho = (-P_E + math.sqrt(P_E*P_E + 4*math.pi*(V-m))) / (2*math.pi)
        if rho <= D_DIST:
            record("6_enclosing_ellipse", A*P_E + (P_E + 2*math.pi*rho), m, V, f"ar={ar:.2f},rho={rho:.3f}")

    # Family 7: Multi-pocket disks
    n7 = 0
    while n7 < 1500:
        m = rng.uniform(M0, MB); V = rng.uniform(1.0, UB)
        rE = math.sqrt(m/math.pi); ak = rng.uniform(0.3, math.pi/2.0 - 0.05)
        q = rE * math.sin(ak); s_one = rE*rE*(ak - math.sin(ak)*math.cos(ak))
        f1 = rng.uniform(0.35, 0.75); f2 = rng.uniform(0.15, 1.0 - f1); f3 = max(0.0, 1.0 - f1 - f2)
        N_tot = V - m
        z1 = solve_z(f1*N_tot + s_one, q); z2 = solve_z(f2*N_tot + s_one, q)
        hK = rE*(1 - math.cos(ak)); h1 = q*math.tan(0.5*z1); h2 = q*math.tan(0.5*z2)
        rd = math.sqrt(f3*N_tot/math.pi)
        if max(h1 - hK, h2 - hK) <= D_DIST and 2*rd <= D_DIST:
            Q = ALP*rE*(2*math.pi - 4*ak) + A*rE*4*ak + 2*q*z1/math.sin(z1) + 2*q*z2/math.sin(z2) + 2*math.pi*rd
            record("7_multipocket_disk", Q, m, V, f"f1={f1:.2f},f2={f2:.2f}")
            n7 += 1

    # Family 8: Extreme aspect ratio needle/stadium caps
    n8 = 0
    while n8 < 1500:
        m = rng.uniform(M0, MB); V = rng.uniform(1.0, UB)
        q = rng.uniform(0.45, 2.5); h_E = m/(2*q); h_top = (V - m)/(2*q)
        if h_top <= D_DIST:
            Q = ALP*(2*q + 2*h_E) + A*(2*q) + (2*q + 2*h_top)
            record("8_extreme_aspect", Q, m, V, f"q={q:.3f}")
            n8 += 1

    print(f"=== FALSIFY_V28 (1.6660) GEOMETRIC FALSIFICATION ({total} valid shapes in {time.time()-t0:.2f}s) ===")
    for fam in sorted(counts):
        g, Q, targ, mv, vv, ex = min_gap[fam]
        print(f"  {fam:22s}: n={counts[fam]:4d} | min_gap={g:+.6f} (Q={Q:.5f}, T={targ:.5f}, m={mv:.4f}, V={vv:.4f}) {ex}")
    print(f"TOTAL VALID TESTS = {total}, VIOLATIONS = {violations}")
    assert violations == 0 and total >= 12000

if __name__ == "__main__":
    run_falsification()
