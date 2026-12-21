# Bressan fire confinement

**Pranav Bijwe · 21 December 2026**

[![Lean 4.37.0](https://img.shields.io/badge/Lean-4.37.0-blue)](envelope-comparison/AuditV23.lean)
[![Arb interval arithmetic](https://img.shields.io/badge/Arb-python--flint%200.9.0-brightgreen)](envelope-comparison/verify_boxes_5d.py)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**Proposed lower bound for the critical construction speed: 1.6616.** The argument rules out confinement at every speed up to and including 1.6616, even when the builder can switch freely between disconnected pieces of wall. The [prize problem](https://bpb-us-e1.wpmucdn.com/sites.psu.edu/dist/c/168431/files/2023/07/prize2.pdf) asks whether the threshold is exactly **2**. That question remains open.

[Read the proof](envelope-comparison/PROOF.md) · [Reproduce 1.6616](#reproduce-16616) · [Compare the bounds](#progression-of-bounds) · [Earlier certificates](#earlier-certificates) · [Methodology](#research-methodology-and-credits)

## What the bound means

A fire starts from a set containing an open disk and spreads at unit speed in the plane. By time $b$ the builder may have placed a rectifiable barrier $\gamma(b)$ of total length at most $\lambda b$. Built walls remain in place. The budget limits cumulative length and places no limit on the number of components. Fire paths are absolutely continuous, travel at speed at most one almost everywhere, and avoid the wall present at each time, including the endpoints.

The [manuscript](envelope-comparison/PROOF.md) gives a quantitative claim. For $\lambda\le 1.6616$ and **every** $b>0$, the reachable set contains a measurable subset of area greater than

$$
(0.875 b)^2 = 0.765625 b^2.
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
| 21 December | **1.6616** | Exact-envelope excess cap ($I'(x)=x/Q(x)$), direct large-$V$ cap, and finite terminal ODE induction | [Envelope comparison](envelope-comparison/PROOF.md) · [Replay](envelope-comparison/README.md) |

The new bound adds **0.0011** to 1.6605 (and **+0.03539** over `arXiv:2610.36919`). Replacing the earlier crude excess cap with the exact one-time differential envelope $I(x(z^\pm)) - I(t) \le \log(1/z)$ (bounding $B(z^\pm)/(tz)^2 < 0.1081$) and tightening the geometric slope $G_V = 1.44$ with a direct large-$V$ cap at $U = 1.065$ pushes the verified speed to **1.6616** at $\alpha = 1.34$, $A = 1.0001$, $k = 0.405$, $t = 0.875$. The area coefficient stays at 0.765625. The table tracks the arguments documented here and their starting point. It makes no claim of priority. The [18 December README](EARLIER.md) preserves the earlier presentation.

## How the joint comparison works

**1. Count shared wall once.** Compare the fire at times $a=kb$ and $b$, where $k=0.405$. Part of the boundary can be blocked by the same wall at both times. Accounting for that overlap gives an upper bound on a weighted boundary cost in terms of fire growth and the construction budget. The proof uses the area $F(b)$ of points with arrival time strictly below $b$, which lets it handle jumps in area.

**2. Use the speed limit in the geometry.** A point reached by time $b$ can be at most $b-a$ from the earlier fire's convex hull. After rescaling lengths by $tb$ with $t=0.875$, this distance is at most $0.68$. The proof passes to nested polygons, applies Lawlor's weighted double-bubble theorem, and estimates the exterior pieces and arc lengths. This gives a lower bound on the same boundary cost.

**3. Combine the two excess areas.** Let $m$ and $V$ denote the earlier and later areas divided by $(tb)^2$. At a hypothetical first crossing of the quadratic area bound, the reference values are $m_0=k^2=0.164025$ and $1$. The target for the normalized boundary cost (at $\alpha=1.34$, $A=1.0001$) is

$$
\mathcal T(m,V)=4.619295+\min\{2.161(m-0.164025)+1.44(V-1),\ 0.060\}.
$$

The gain from either area can make up for a smaller gain from the other. The proof only needs the sum up to a single cap, giving a constant target of **4.679295** once the cap is reached (including a direct large-$V$ cap check at $V \ge U = 1.065$).

**4. Rule out a first crossing.** Suppose the area first falls to the proposed quadratic floor at time $T$. Write $B(z)=F(zT)/T^2-t^2z^2$ for the excess. The exact one-time differential envelope $I'(x) = x/Q(x)$ proves $B(z^\pm)/(tz)^2 < b_{\max} = 0.1081$ on $[k,1)$. Combining both excesses into $W(r)=A B(kr)/k+B(r)$ with $A=1.0001$, small-$b$ ($b \le L/(Ct)$) contradicts $W(k^+) < H(k) \le W(k^+)$ via the logarithmic gap, while main-$b$ ($b \in [b_{\min}, b_{\max}]$) closes by exact rational cell induction on $f=B/E$ and $h=W/E$ (terminal margin $+0.006045$ at $384\times 48$ and $+0.012549$ at $768\times 96$).

For the full argument, read [envelope-comparison/PROOF.md](envelope-comparison/PROOF.md).

## Reproduce 1.6616

Run from the repository root with **Python 3.15.2**, **python-flint 0.9.0**, **mpmath 1.3.0**, Bash and **Lean 4.37.0**. The [replay script](envelope-comparison/replay.sh) verifies all 8 SHA-256 checksums, runs 256-bit Arb scalars/terminal + 200-bit & 256-bit Arb 5D box subdivisions + 200-bit `mpmath.iv` cross-check + 10 Lean 4.37.0 theorems.

```bash
cd envelope-comparison
python3 -m venv .venv
.venv/bin/python -m pip install python-flint==0.9.0 mpmath==1.3.0
PYTHON=.venv/bin/python bash replay.sh
```

For a standalone Lean installation, pass `LEAN=/absolute/path/to/lean LEAN_TOOLCHAIN=''`. Look for **`REPLAY PASS`** at the end (~23 seconds total).

### What the checks establish

| Check | Evidence | What to inspect |
|---|---|---|
| Scalar & V23 terminal ODE | [verify_scalars_terminal.py](envelope-comparison/verify_scalars_terminal.py) & [verify_mpmath.py](envelope-comparison/verify_mpmath.py) | 256-bit Arb (32 checks) + independent 200-bit `mpmath.iv` cross-check (29 checks): exact $\eta = 20063/1600000000$, `loggap`, V23 envelope & terminal margins, large-$V$ direct cap, B1/B4, and §5/§7 bounds |
| Continuous 5D parameter region | [verify_boxes_5d.py](envelope-comparison/verify_boxes_5d.py) | 200-bit and 256-bit Arb 5D branch-and-bound on `[m0, split]` (9,824 proved / 64 empty, min margin `1.046e-8`) and `[split, M]` (3,449 proved / 44 empty, min margin `2.674e-7`) |
| Rational and algebraic steps | [AuditV23.lean](envelope-comparison/AuditV23.lean) | 10 Lean 4.37.0 theorems (`0 sorry`, `0 native_decide`, standard axioms `[propext, Classical.choice, Quot.sound]` only) |

**Scope.** The written proof supplies the geometric and measure-theoretic arguments, including the reduction to this finite region. The interval conclusions depend on the verifier programs and Arb/`mpmath.iv` outward enclosures. Lean checks 10 selected algebraic/order implications under their stated hypotheses. The full argument has not been formalized in Lean or externally peer reviewed.

## Earlier certificates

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
1. **General-$\alpha$ barrier-counting inequality ($\alpha \in [1, 2)$):** Using $2 - \alpha > 0$ drops the reverse boundary inclusion requirement and yields
   $$D_\alpha\bigl(A(a), A(b)-A(a)\bigr) \le F(a) + F(b) + \lambda\bigl(b + (\alpha - 1)a\bigr)$$
   for all good times $0 < a < b$, where $D_\alpha$ is the Lawlor (2014) weighted planar double-bubble energy with weights $(1, 1, \alpha)$ on $(\Gamma_{12}, \Gamma_{20}, \Gamma_{10})$.
2. **Complete analytical monotonicity for all $\alpha \in (1, 2)$:** Proved via Lagrange multipliers and junction equilibrium ($-\alpha\cos\theta_1 - \cos\theta_2 = \sin\theta$):
   $$\frac{\partial G_\alpha}{\partial v}(m, v) = \frac{\cos\theta_2(m/v)}{h} > 0, \qquad \frac{\partial G_\alpha}{\partial m}(m, v) = \frac{\sin\theta(m/v)}{h}.$$
3. **Continuity-free three-line step-marginal bound ($w = \mathbf{1}_{[h,1]}$, $h = 1/240$):**
   $$\frac{1}{T}\int_{hT}^T F(\tau)\,\mathrm{d}\tau \le cT - \frac{A(hT)}{T} < c(1 - h^2)T = c W_2 T, \qquad W_2 = \frac{57599}{57600},$$
   without requiring continuity of $A(t)$ at the first crossing time $T = \inf\{t > 0 : A(t) \le ct^2\}$.
4. **40-digit interval certification with exact rational inputs ($N = 240$, 228 cells, 46 exact rational weights $\alpha_e \in \frac{1}{100}\mathbb{Z}$):** Exact marginal sums $\mathrm{marg}_0 = 0$, $\mathrm{marg}_{1\dots 239} = 1$, exact barrier constant $L = \frac{9682849}{23040000}$, and exact `D2` second-derivative midpoint remainder bounds.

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
- G. R. Lawlor, [*Double bubbles for immiscible fluids in $\mathbb{R}^n$*](https://arxiv.org/abs/1212.4580), J. Geom. Anal. **24** (2014), 190–204.

[MIT License](LICENSE) · Copyright 2026 Pranav Bijwe
