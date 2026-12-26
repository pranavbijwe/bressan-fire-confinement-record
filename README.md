# Bressan fire confinement

**Pranav Bijwe · 23 December 2026**

[![Lean 4.37.0](https://img.shields.io/badge/Lean-4.37.0-blue)](dual-multiplier-comparison/AuditV28.lean)
[![Arb interval arithmetic](https://img.shields.io/badge/Arb-python--flint%200.9.0-brightgreen)](dual-multiplier-comparison/verify_boxes_v28.py)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**Proposed lower bound for the critical construction speed: `833/500 = 1.6660`.** The argument rules out confinement at every speed up to and including `1.6660`, even when the builder can switch freely between disconnected pieces of wall. The [prize problem](https://bpb-us-e1.wpmucdn.com/sites.psu.edu/dist/c/168431/files/2023/07/prize2.pdf) asks whether the threshold is exactly **2**. That question remains open.

[Read the 1.6660 proof](dual-multiplier-comparison/PROOF.md) · [Statement check](dual-multiplier-comparison/STATEMENT_CHECK.md) · [Reproduce 1.6660](#reproduce-16660) · [Compare the bounds](#progression-of-bounds) · [Earlier certificates](#earlier-certificates) · [Methodology](#research-methodology-and-credits)

## What the bound means

A fire starts from a set containing an open disk and spreads at unit speed in the plane. By time $b$ the builder may have placed a rectifiable barrier $\gamma(b)$ of total length at most $\lambda b$. Built walls remain in place. The budget limits cumulative length and places no limit on the number of components. Fire paths are absolutely continuous, travel at speed at most one almost everywhere, and avoid the wall present at each time, including the endpoints.

The [manuscript](dual-multiplier-comparison/PROOF.md) gives a quantitative claim. For $\lambda\le 833/500 = 1.6660$ and **every** $b>0$, the reachable set contains a measurable subset of area greater than

$$
\left(\frac{1741}{2000}\,b\right)^2 = 0.75777025\,b^2.
$$

This area grows without bound, so no bounded region can contain the fire for all time. A larger lower bound rules out more construction speeds. It does not supply a strategy at any higher speed.

## Progression of bounds

| Date | Lower bound on speed | Main idea | Evidence |
|---|---:|---|---|
| October 2026 | 1.62621170228… | Bressan and Talamini compare the fire at two times | [Reference used in the original manuscript](https://arxiv.org/abs/2610.36919) |
| 17 December | 1.629822638971143500 | Average over rectangular cells of time pairs | [Original manuscript](paper_bressan_record.tex) |
| 17 December | 1.629832863824283123 | Translate along diagonals within the same cells | [Interval certificate](verify_bressan_N240_exact.py) |
| 18 December | 1.6398402111 | Weight the earlier perimeter separately and bound excess area on eight intervals | [Weighted comparison](weighted-comparison/PROOF.md) |
| 21 December | 1.6602 | Use the distance the fire can travel and cap the combined contribution of both excess areas | [Joint comparison](joint-comparison/PROOF.md) · [Replay](joint-comparison/README.md) |
| 21 December | 1.6605 | Reduce the earlier perimeter weight and verify a new pair of geometric estimates | [Reweighted comparison](reweighted-comparison/PROOF.md) |
| 21 December | 1.6616 | Exact-envelope excess cap ($`I'(x)=x/Q(x)`$), direct large-$`V`$ cap, and finite terminal ODE induction | [Envelope comparison](envelope-comparison/PROOF.md) · [Replay](envelope-comparison/README.md) |
| 23 December | **1.6660** (`833/500`) | Piecewise-constant BV dual multiplier with upward-only jump, three-isoperimetric overflow floor (Lemma A3), and 4-region clamped 5D box cover | [Dual-multiplier comparison](dual-multiplier-comparison/PROOF.md) · [Replay](dual-multiplier-comparison/README.md) · [Statement check](dual-multiplier-comparison/STATEMENT_CHECK.md) |

The new bound adds **+0.0044** to 1.6616 (and **+0.0397883** over `arXiv:2610.36919`). Replacing the terminal cell ODE with a direct 96-cell BV dual multiplier $w(u)$ supported on $[-2\Delta, 0]$ (one upward jump of $\Phi$, exact rational $\eta = 16447/3200000000 > 0$, minimum cell slack `0.169234 > 0`) and closing convexification overflow via the three-isoperimetric floor $Q_*(E,D) \ge 2\sqrt\pi(w_1\sqrt{m_K}+w_2\sqrt{V_D}+w_3\sqrt{V_D-m_E})$ pushes the verified speed to **833/500 = 1.6660** at $\alpha = 129/100$, $A = 23/20$, $k = 163/400$, $t = 1741/2000$, with **no `E_wrap` compactness or free-boundary regularity hypothesis**. The table tracks the arguments documented here and their starting point. It makes no claim of priority. The [18 December README](EARLIER.md) preserves the earlier presentation.

## How the 1.6660 dual-multiplier comparison works

**1. Count shared wall once.** Compare the fire at times $a=kb$ and $b$, where $k=163/400=0.4075$, with normalized boundary cost $Q_*(E,D) = \alpha L_{10} + A L_{12} + L_{20}$ ($\alpha=1.29$, $A=1.15$). Accounting for shared wall gives an upper bound in terms of fire growth and the construction budget using $F(b)$, the area of points with arrival time strictly below $b$.

**2. Close convexification overflow unconditionally (Lemma A3) & use the speed limit.** A point reached by time $b$ can be at most $b-a$ from the earlier fire's convex hull. Before passing to nested polygons, the exact three-isoperimetric floor ($w_1=18/25$, $w_2=57/100$, $w_3=43/100$) proves $Q_*(E,D) > \mathrm{cap}$ whenever $|\mathrm{conv}(E)| \ge M_g = 109/200$, and the direct cap + explicit Lawlor slope check $g'(\xi_{\max}) > 0$ closes $V \ge U_g = 687/500$. Inside $[m_0, M_g]\times[1, U_g]$, Lawlor's weighted double-bubble theorem, exterior-pocket estimates, and a 4-region 5D branch-and-bound (`26,296` leaves at 200-bit and 256-bit Arb) certify the clamped lower bound

$$
\mathcal T_{\mathrm{cl}}(m,V) = \frac{4696893}{1000000} + \frac{39}{20}\bigl(\min(m, M_b) - m_0\bigr) + \frac{9}{5}\bigl(\min(V, U_b) - 1\bigr).
$$

**3. Rule out a first crossing via a BV dual multiplier.** On the support $r = e^u \in (k^2, 1)$ of the explicit 96-cell piecewise-constant weight $w(u) \ge 0$, the exact one-time differential envelope $I(x(z^\pm)) \le I(t) + \log(1/z)$ certifies $m_{\mathrm{raw}} < M_b$ and $V_{\mathrm{raw}} < U_b$, so the clamps are strictly inactive. Integrating by parts in BV (where the singular part of $dB$ and the single upward jump of $\Phi$ both help) yields $\eta \int w(u) e^{2u}\,du \le 0$ with $\eta = 16447/3200000000 > 0$, a contradiction.

For the full argument, read [dual-multiplier-comparison/PROOF.md](dual-multiplier-comparison/PROOF.md).

## Reproduce 1.6660

Run from the repository root with **Python 3.15.2**, **python-flint 0.9.0**, **mpmath 1.3.0**, Bash and **Lean 4.37.0**. The [replay script](dual-multiplier-comparison/replay.sh) verifies all 16 SHA-256 checksums, runs exact `Fraction` + 256-bit Arb dual-ODE checks, 65/65 256-bit Arb scalar checks, 63/63 true 256-bit `mpmath.iv` cross-checks, 200-bit & 256-bit Arb 5D box subdivisions (`26,296` proved leaves), `12,819` adversarial geometric falsification tests (`0` violations), and `20` Lean 4.37.0 theorems.

```bash
cd dual-multiplier-comparison
python3 -m venv .venv
.venv/bin/python -m pip install python-flint==0.9.0 mpmath==1.3.0
PYTHON=.venv/bin/python bash replay.sh
```

For a standalone Lean installation, pass `LEAN=/absolute/path/to/lean LEAN_TOOLCHAIN=''`. Look for **`REPLAY PASS`** at the end (~13 seconds total).

### What the checks establish

| Check | Evidence | What to inspect |
|---|---|---|
| Exact BV dual multiplier (`96` cells) | [verify_dual_exact.py](dual-multiplier-comparison/verify_dual_exact.py) & [verify_dual_arb.py](dual-multiplier-comparison/verify_dual_arb.py) | Exact `Fraction` + 256-bit Arb: $\eta = 16447/3200000000 > 0$, `1` upward jump (`0` downward), minimum cell slack `0.16923447 > 0`, positive integral |
| Scalar, overflow & pocket bounds | [verify_scalars_v28.py](dual-multiplier-comparison/verify_scalars_v28.py) & [verify_mpmath_v28.py](dual-multiplier-comparison/verify_mpmath_v28.py) | 65/65 256-bit Arb + 63/63 independent true 256-bit `mpmath.iv` (`mp.iv.prec=256`): $k^2/k^3$ envelopes, Lemma A3 overflow (`+0.004175`), explicit $g'(\xi_{\max}) = +0.29634 > 0$, direct cap, Region A/B, detached/enclosing, B4, $Y_*$, cutoffs |
| Continuous 5D parameter region | [verify_boxes_v28.py](dual-multiplier-comparison/verify_boxes_v28.py) | Fixed-origin 200-bit & 256-bit Arb 5D branch-and-bound across all 4 clamped regions `R1..R4`: `26,296` proved leaves (`R1=16,158`, `R2=7,230`, `R3=1,389`, `R4=1,519`), `min_margin = 7.611e-9 > 0` |
| Adversarial geometric sanity suite | [falsify_v28.py](dual-multiplier-comparison/falsify_v28.py) | `12,819` randomized valid shapes across 8 adversarial families (wrapped caps, non-convex annuli, crescents, bays, detached/enclosing, multi-pocket, extreme aspect): `0` violations |
| Rational and algebraic steps | [AuditV28.lean](dual-multiplier-comparison/AuditV28.lean) | `20` Lean 4.37.0 theorems (`0 sorry`, `0 native_decide`, standard axioms `[propext, Classical.choice, Quot.sound]` only) covering rational bounds, Lemma A3, 4-region clamped cover, envelope algebra, BV dual-multiplier contradiction, and B4/$`Y_*`$ weights |

### Scope of Lean 4 Formalization

- **Formally kernel-checked in Lean 4 (zero Mathlib):**
  - For the current **1.6660** bound (`dual-multiplier-comparison/AuditV28.lean`, `Std` `Rat`, 20 theorems): proves the exact V28 rational parameter ordering, identities, and cutoffs (`v28_rational_bounds`, including $\eta = 16447/3200000000 > 0$, `qcut > 0`, `hcut > 0`, and Lemma A3 rational floor proxy), the Lemma A3 perimeter-weight identity and three-isoperimetric monotonicity (`v28_lemma_a3_identity`, `v28_A3_monotone`), monotonicity, 4-region tiling, fixed-origin affinity, and clamp inactivity of `targetCl` (`v28_clamped_target_monotone_and_cover`), envelope quadratic completion (`v28_envelope_algebra`), two-time log coefficients and dual jump algebra (`v28_log_coeff_identity`, `v28_dual_jump_identity`), discrete Stieltjes/Abel summation, singular-part and jump-atom sign lemmas, and the discrete BV contradiction (`abel_sum`, `v28_singular_helps`, `v28_pointwise_dual_sum`, `v28_upward_jump_atom_nonpositive`, `v28_downward_jump_atom_positive`, `v28_dual_weight_algebra_and_bv_contradiction`), and direct-cap, B4 perimeter-weight, and $Y_* = y + 4r$ inequalities (`v28_direct_cap_and_b4_weights`).
  - For earlier bounds: `envelope-comparison/AuditV23.lean` (10 public theorems for 1.6616), `BressanCore.lean` (pure Lean 4 core over custom `OrderedField` for 1.62983: `barrier_counting_general_alpha`, `step_marginal_bound`, `W2_step_N240_arithmetic`, `quadratic_contradiction`, `partial_v_G_alpha_pos`), and `joint-comparison/{Audit,Check}.lean` / `reweighted-comparison/{Audit,Check}.lean` (for 1.6602 and 1.6605) prove analogous rational bounds and algebraic/order implications.
- **Proved in prose / verified computationally outside Lean 4:** Lean 4 does **not** define planar fire-spread arrival-time sets, rectifiable barriers $\gamma(b)$, Hausdorff perimeter/area measures, nested polygons, Lawlor's weighted double-bubble theorem, continuous BV integration by parts on $[-2\Delta, 0]$, transcendental envelope integration, or the multi-thousand-cell 5D branch-and-bound enclosures. The geometric and measure-theoretic reductions are proved in [dual-multiplier-comparison/PROOF.md](dual-multiplier-comparison/PROOF.md) (and earlier proofs), while the 96-cell BV dual-multiplier verification, transcendental scalar/overflow bounds, 26,296-leaf 5D box subdivisions, and 12,819 adversarial shape tests are checked via exact `Fraction` and outward-rounded Arb / `mpmath.iv` interval arithmetic in `dual-multiplier-comparison/verify_*.py` and `falsify_v28.py` (and the earlier certificate scripts). The full argument has not been formalized in Lean or externally peer reviewed.

## Earlier certificates

### 21 December · Envelope comparison (1.6616)

The [envelope comparison](envelope-comparison/PROOF.md) certifies $\lambda \ge 1.6616$ (`envelope-comparison/replay.sh`, `13,273` 5D Arb leaves, `10` Lean 4.37.0 theorems).

### 21 December · Reweighted comparison (1.6605)

The [reweighted proof](reweighted-comparison/PROOF.md) certifies $\lambda \ge 1.6605$ (`reweighted-comparison/replay.sh`, 11,867 affine + 2,565 constant leaves). The earlier [joint comparison](joint-comparison/PROOF.md) certifies $\lambda \ge 1.6602$.

### 18 December · Weighted comparison

The [weighted proof](weighted-comparison/PROOF.md) uses $\alpha=1.54867$, $A=1.336053$, $k=0.321195$ and $t=0.82147717$. Weighting the earlier perimeter separately and integrating with $(1+z)^{-4}$ bounds the excess area on eight equal subintervals of $[k,1]$. Two independent Arb implementations use [180-bit arithmetic](weighted-comparison/referee32/arb32.py) and [160-bit arithmetic with direct arc energy](weighted-comparison/referee32b/verify.py). Exact rational and Lean checks accompany them.

From the repository root, with the environment created above and Lean 4.37.0 available, run

```bash
cd weighted-comparison
PYTHON="$PWD/../reweighted-comparison/.venv/bin/python" bash replay.sh
```

See the [reproduction instructions](weighted-comparison/README.md#reproduction), [saved logs](weighted-comparison/logs/) and [scope and limitations](weighted-comparison/README.md#scope-and-limitations).

### 17 December · Original time-pair certificate

The files at the repository root reproduce the first two calculations. In this section $A$ denotes area and $F$ denotes the length of the free fire front, following the [original manuscript](paper_bressan_record.tex). The weighted double-bubble integral $K$ gives the speed bound $\Lambda=K^2/(4W_2L)$, where $W_2$ is the marginal moment and $L$ is the barrier constant. The current proof uses different notation.

| Measure | Certified $K$ Lower Bound | Certified $\Lambda$ Lower Bound | Gain over Bressan–Talamini (Oct 2026) |
|---|---:|---:|---:|
| **1D diagonal translation measure** | $1.655229063356983426$ | **$\mathbf{1.629832863824283123}$** | **$+0.00362116\ldots$** |
| **2D rectangle cell measure** | $1.655223871259988337$ | **$\mathbf{1.629822638971143500}$** | **$+0.00361093\ldots$** |

#### Key Mathematical Ingredients
1. **General-$`\alpha`$ barrier-counting inequality ($`\alpha \in [1, 2)`$):** Using $2 - \alpha > 0$ drops the reverse boundary inclusion requirement and yields
   $$D_\alpha\bigl(A(a), A(b)-A(a)\bigr) \le F(a) + F(b) + \lambda\bigl(b + (\alpha - 1)a\bigr)$$
   for all good times $0 < a < b$, where $D_\alpha$ is the Lawlor (2014) weighted planar double-bubble energy with weights $(1, 1, \alpha)$ on $(\Gamma_{12}, \Gamma_{20}, \Gamma_{10})$.
2. **Complete analytical monotonicity for all $\alpha \in (1, 2)$:** Proved via Lagrange multipliers and junction equilibrium ($-\alpha\cos\theta_1 - \cos\theta_2 = \sin\theta$):
   $$\frac{\partial G_\alpha}{\partial v}(m, v) = \frac{\cos\theta_2(m/v)}{h} > 0, \qquad \frac{\partial G_\alpha}{\partial m}(m, v) = \frac{\sin\theta(m/v)}{h}.$$
3. **Continuity-free three-line step-marginal bound ($w = \mathbf{1}_{[h,1]}$, $h = 1/240$):**
   $$\frac{1}{T}\int_{hT}^T F(\tau)\,\mathrm{d}\tau \le cT - \frac{A(hT)}{T} < c(1 - h^2)T = c W_2 T, \qquad W_2 = \frac{57599}{57600},$$
   without requiring continuity of $A(t)$ at the first crossing time $T = \inf\{t > 0 : A(t) \le ct^2\}$.
4. **40-digit interval certification with exact rational inputs ($N = 240$, 228 cells, 46 exact rational weights $\alpha_e \in \frac{1}{100}\mathbb{Z}$):** Exact marginal sums $`\mathrm{marg}_0 = 0`$, $`\mathrm{marg}_{1\dots 239} = 1`$, exact barrier constant $L = \frac{9682849}{23040000}$, and exact `D2` second-derivative midpoint remainder bounds.

#### Repository Contents
- `paper_bressan_record.tex` — Original LaTeX manuscript.
- `verify_bressan_N240_exact.py` — Standalone 40-digit `mpmath.iv` interval-arithmetic verifier (`~4.5s` runtime).
- `free_valid_edges_N240_round01.json` — The 228-cell $N = 240$ certificate specification.
- `BressanCore.lean` — Self-contained Lean 4.37.0 formalization of the algebraic/order-theoretic logical core (no Mathlib, zero `sorry`, zero `native_decide`, zero custom axioms).

#### Independent Reproduction

##### 1. Interval-Arithmetic Certification (`~4.5 seconds`)
Requires Python 3 with `mpmath`, `numpy`, and `scipy`:
```bash
python3 -m pip install mpmath numpy scipy
python3 verify_bressan_N240_exact.py
```
Expected output:
```text
[PASS] 1. Exact marginals: N=240, 228 edges, marg[0]=0, marg[1..239]=1 (exact, zero violation).
[PASS] 2. Monotonicity on all 228 cells: theta(q_hi)>0 & min(2*alpha*sqrt(pi)-g(q_hi)) >= 0.011724615269 > 0.
[PASS] 3. Exact L = 9682849/23040000 = 0.420262543402778, Exact W2 = 57599/57600 = 0.999982638888889
[PASS] 4. ZERO-FLOAT-SLIP 2D: ... Lambda >= 1.629822638971143500...
[PASS] 5. ZERO-FLOAT-SLIP 1D: ... Lambda >= 1.629832863824283123...
```

##### 2. Lean 4.37.0 Formal Core Verification (`~1 second`)
```bash
lean BressanCore.lean
```
Verifies all 7 theorems with exit code 0 and prints standard axioms only (`propext`, `Classical.choice`, or no axioms).

## Research methodology and credits

We used numerical exploration to choose parameters, then separated the proof into a written reduction and a finite set of inequalities. Independent checks revisited the reduction, recomputed constants and tested whether the interval subdivision covered the required domain. A successful search supplied a candidate. To document a bound, we also required an argument for all admissible barriers and reproducible checks of the numerical steps.

- **Pranav Bijwe** conceived and directed the project, designed the research workflow, made the strategic decisions and takes scholarly responsibility for the work.
- **DeepSeek v4.1 Flash**, through OpenCode, explored linear programs and variational optimizations for variable-weight double bubbles, tested nondecreasing marginal profiles, searched for parameters, and drafted scripts and mathematical text.
- **Google Antigravity (Gemini / Neon)** coordinated the original work and independent audits, supplied the analytical monotonicity and step-marginal arguments, wrote the original 40-digit interval verifier and reviewed the Lean and LaTeX files.
- **Codex (Astra)** coordinated the later comparisons, refined the proof, organized independent reviews and assembled the reproducible interval and Lean checks.

The AI systems assisted with discovery, drafting and review. The proof, parameters, source files and replay instructions are public so readers can inspect the reasoning and rerun the checks independently.

### Related work on delaying walls

The [exterior-hull and wall-accounting notes by the solved-conjectures project](https://github.com/1337isnot1337/solved-conjectures/tree/363096c060d10c0f78378ddd6acdfcf04d0c292a/research/bounty-continuation-2026-11-21/bressan-fire) prompted us to revisit how the proof charges the earlier boundary. The 1.6605 argument keeps the original arrival-time sets and their closed convex hulls. It requires neither an estimate on how long a wall remains active nor an assumption that attached loops can be removed.

## References and license

- A. Bressan, [Fire confinement prize problem](https://bpb-us-e1.wpmucdn.com/sites.psu.edu/dist/c/168431/files/2023/07/prize2.pdf).
- A. Bressan and L. Talamini, [*On the minimum speed for a fire blocking problem*](https://arxiv.org/abs/2610.36919v1), arXiv:2610.36919v1 [math.OC], 28 October 2026.
- C. De Lellis and R. Robyr, [Definition 3 and Theorem 1 on the arrival-time formulation](https://www.math.ias.edu/delellis/sites/math.ias.edu.delellis/files/Obs_Ham.pdf#page=3).
- G. R. Lawlor, [*Double bubbles for immiscible fluids in ℝⁿ*](https://arxiv.org/abs/1212.4580), J. Geom. Anal. **24** (2014), 190–204.

[MIT License](LICENSE) · Copyright 2026 Pranav Bijwe
