# Verification record and reproducibility

All checks run offline from this directory with assertions enabled. `replay.sh` verifies `SHA256SUMS` first, auto-detects the Python/flint/mpmath/Lean toolchain, runs every verifier, and enforces the post-run counts, margins, and axiom lines.

## 1. Engines and observed results

### `verify_scalars_v28.py` (256-bit Arb, 65/65 PASS)

- Structural: `0 < k < 1`, `0 < t < 1`, `1 < A < alpha < A+1`, `m0 < Mb < Mg < 1 < Ub < Ug`.
- Exact rational: `eta = 16447/3200000000 = 5.1396875e-6 > 0`; `C0 - C0req = 16447/2785600000 = 5.9042935e-6 > 0`; `2*lam - pi = 0.1904073464...`; `j^2 = lam/2 - pi/4 > 0`.
- Envelopes: `I(t sqrt(1+b))-I(t)-log(1/z)` is `+3.7273677288e-13` at `z=k^2, b=b2`; `+4.3158183165e-12` at `z=k^3, b=b3`; `+0.8977143463` at `z=k, b=b2`.
- Overflow/pressure: Lemma A3 floor at `m=Mg, V>=1` minus `cap` is `+0.0041750245`; `g'(xi_max) = A*sin(theta)*sqrt(H) = +0.2963419162 > 0`; `cpress*sqrt(v*) - P*_upper = +0.0180452819 > 0`.
- Direct cap: `D* + 2*sqrt(pi)*(sqrt(Ug)-1) - cap = +0.0017296345 > 0`.
- Lawlor bubble solver: strict opposite-sign initial brackets `(-phi, pi-chi)`, 150 bisection steps, strict opposite-sign post-loop brackets, and `J1.overlaps(J2)` at every evaluation (two-formula overlap).
- Four $\Delta$ corners: `+0.010662588` (`m0,1`), `+0.038653230` (`Mb,1`), `+5.6783756198e-7` (`m0,Ub`), `+0.036544584` (`Mb,Ub`).
- Region A (4 checks): minimum `+0.0040206602`; Region B (6 checks): minimum `+0.0242962817`.
- Detached/enclosing corners (18 checks): minimum `+0.4005656792`; B4 corners (18 checks): minimum `+0.3244688813`.
- `Y_*` direct: `+0.9466017986`; `Y_*` credit: `+4.6083896532`; `q` cutoff: `+0.0578618392`; `h` cutoff: `+1.6602618392`.

### `verify_mpmath_v28.py` (true 256-bit `mpmath.iv`, 63/63 PASS)

Uses `mp.iv.prec = 256`, exact `Fraction` arguments converted by `ivf`, strict post-bisection assertions `ev(lo)[0] > target` and `ev(hi)[0] < target`, `J1/J2` overlap, and exact `Fraction` minimum `min(mf, Mb)`/`min(vf, Ub)` computed **before** `ivf`. Independent dual cell check uses the same `weights_v28.json`. Observed values agree with 256-bit Arb to at least 16 significant digits, e.g.:

| Quantity | 256-bit Arb | 256-bit `mpmath.iv` |
|---|---|---|
| envelope $k^2$ | `3.72736772879862707e-13` | `3.7273677287986270652e-13` |
| envelope $k^3$ | `4.31581831654471979e-12` | `4.3158183165447197917e-12` |
| $g'(\xi_{\max})$ | `0.296341916164145309` | `0.2963419161641453089` |
| direct cap | `0.00172963448261836950` | `0.0017296344826183694997` |
| $\Delta$ corner $(m_0,U_b)$ | `5.67837561976452910e-7` | `5.6783756197645291044e-7` |
| dual min cell slack | `0.16923447477264959` | `0.1692344747726495912` |
| `Y_*` direct | `0.946601798577198430` | `0.9466017985771984297` |

### `verify_dual_exact.py` (pure `Fraction`, zero floats)

Reads `weights_v28.json` (`name=v28_k4075_t8705_P2_n32`, `n=32`, `Nw=64`, `jl=32`, `M=4`). Verifies nonnegativity, boundary values, jump `RP[jl]-LM[jl] = A/k`, upward-only jumps of the composite $\Phi$ on the 96-cell global mesh (one upward jump), all 96 cells / 192 endpoint inequalities using a rational atanh lower bound for $\Delta=\log(1/k)$, minimum cell slack `1.6923447477264958e-1 > 0`, and `eta>0`.

### `verify_dual_arb.py` (256-bit Arb)

The `min_slack_arb` initialization bug is fixed. Reports one upward jump, minimum cell slack `0.1692344747726496`, integral `1.06495513040466433`, and `eta*integral = 5.4735365718e-6 > 0`.

### `verify_boxes_v28.py` (200-bit and 256-bit Arb, all 4 regions)

The affine target uses the **fixed region origin** `(m_reg_lo, v_reg_lo)`:
`target_true(mv,vv) = baseR + gmR*(mv - r_frac(m_reg_lo)) + gvR*(vv - r_frac(v_reg_lo))`, and the script asserts exact four-corner equality with `C0 + G1*(min(m,Mb)-m0) + G2*(min(V,Ub)-1)` before splitting.

| Precision | Region | Proved leaves | Empty leaves | Depth | Minimum margin |
|---|---|---:|---:|---:|---|
| 200-bit | `R1_[m0,Mb]x[1,Ub]` | 16158 | 201 | 51 | `7.6111249977346e-9` |
| 200-bit | `R2_[Mb,Mg]x[1,Ub]` | 7230 | 144 | 37 | `7.8788242163644e-8` |
| 200-bit | `R3_[m0,Mb]x[Ub,Ug]` | 1389 | 33 | 20 | `1.9526509525611e-5` |
| 200-bit | `R4_[Mb,Mg]x[Ub,Ug]` | 1519 | 63 | 21 | `7.6941331207696e-5` |
| 256-bit | `R1_[m0,Mb]x[1,Ub]` | 16158 | 201 | 51 | `7.6111249977346e-9` |
| 256-bit | `R2_[Mb,Mg]x[1,Ub]` | 7230 | 144 | 37 | `7.8555411519990e-8` |
| 256-bit | `R3_[m0,Mb]x[Ub,Ug]` | 1389 | 33 | 20 | `1.9526683773419e-5` |
| 256-bit | `R4_[Mb,Mg]x[Ub,Ug]` | 1519 | 63 | 21 | `7.6940399885121e-5` |

Total: **26,296** proved leaves at each precision, 0 failures.

### `falsify_v28.py` (12,819 valid geometric shapes, 8 families, 0 violations)

Families: wrapped `E_wrap`-style caps (319), non-convex annuli (2500), eccentric crescents (2000), non-convex deep-bay rectangles (2000), detached disks (1500), enclosing offset ellipses (1500), multi-pocket disks (1500), extreme aspect ratio caps (1500). Tightest gap `+0.078710`. The script asserts `violations == 0` and `total >= 12000`.

### `AuditV28.lean` (Lean 4.37.0, 20 theorems)

Every theorem is followed by `#print axioms`; all 20 lines are exactly
`depends on axioms: [propext, Classical.choice, Quot.sound]`. Zero `sorry`, zero `native_decide`.

The six referee-required theorem groups:

1. `v28_rational_bounds` (`decide +kernel`): exact parameter ordering, `dm1`/`L`/`cap` identities, `eta`, `C0-C0req`, `qcut`, `hcut`, `2*lam>pi`, rational `sqrt(pi)` enclosure, Lemma A3 rational floor.
2. `v28_lemma_a3_identity` and `v28_A3_monotone`: exact weight identity $\alpha L_{10}+A L_{12}+L_{20}=w_1(L_{10}+L_{12})+w_2(L_{10}+L_{20})+w_3(L_{12}+L_{20})$, volume-excess bound $1-M_b\le V-m$ under $1\le V$, $m\le M_b$, and monotonicity of the three-isoperimetric floor.
3. `v28_clamped_target_monotone_and_cover`: monotonicity of $\mathcal T_{\mathrm{cl}}$, four-region tiling, four fixed-origin affine identities, and clamp inactivity on $[m_0,M_b]\times[1,U_b]$.
4. `v28_envelope_algebra`: quadratic completion $(x-u)^2+j^2=x^2-2ux+\lambda/2$ under $u^2+j^2=\lambda/2$.
5. `v28_dual_weight_algebra_and_bv_contradiction` plus helpers `v28_log_coeff_identity`, `v28_dual_jump_identity`, `abel_sum`, `v28_singular_helps`, `v28_pointwise_dual_sum`, `v28_upward_jump_atom_nonpositive`, `v28_downward_jump_atom_positive`: exact two-time log coefficients, discrete Abel summation, jump cancellation/upward jump from $w(-\Delta^+)-w(-\Delta^-)=A/k$, and the five-line BV contradiction.
6. `v28_direct_cap_and_b4_weights`: direct-cap sufficiency for $\mathcal T_{\mathrm{cl}}$, B4 perimeter-weight identity, and $Y_*=y+4r$ expansion/bound.

**Limits of Lean.** The Lean file is a kernel-checked arithmetic/algebra supplement. It does not model real $\log$, $\arctan$, or interval arithmetic, the 5D branch-and-bound tree, the BV chain/product rules for $F$, or the geometric reductions of Sections 4–7 of [PROOF.md](PROOF.md). It must not be read as full formalization of the theorem.

## 2. Replay output contract

A successful `bash replay.sh` exits 0, writes logs under `replay_logs/`, and asserts:

- `SCALARS_V28 PASS checks=65` with 65 `[PASS]` lines and no `[FAIL]`;
- `MPMATH_V28 PASS checks=63` with 63 `[PASS]` lines and no `[FAIL]`;
- `VERIFY_DUAL_EXACT PASS` and `VERIFY_DUAL_ARB PASS`, with the expected minimum slack and 96 cells;
- `BOXES_V28 PASS 200-bit total_proved=26296` and `BOXES_V28 PASS 256-bit total_proved=26296`, all four regions with positive margins;
- `TOTAL VALID TESTS = 12819, VIOLATIONS = 0`;
- Lean log contains 20 axioms lines, all equal to the standard axiom list, no errors;
- source files contain no `sorry` and no `native_decide`.

## 3. Cleanliness

Before hashing, `__pycache__` is removed; no precompiled binaries are included. A recursive grep for absolute user-directory paths must return no matches (outside any transient `__pycache__`, which is deleted before hashing).
