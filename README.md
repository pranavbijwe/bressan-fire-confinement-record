# Bressan fire confinement

**Pranav Bijwe · 21 December 2026**

[![Lean 4.37.0](https://img.shields.io/badge/Lean-4.37.0-blue)](reweighted-comparison/Audit.lean)
[![Arb interval arithmetic](https://img.shields.io/badge/Arb-python--flint%200.9.0-brightgreen)](reweighted-comparison/boxes.py)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**Proposed lower bound for the critical construction speed: 1.6605.** The argument rules out confinement at every speed up to and including 1.6605, even when the builder can switch freely between disconnected pieces of wall. The [prize problem](https://bpb-us-e1.wpmucdn.com/sites.psu.edu/dist/c/168431/files/2023/07/prize2.pdf) asks whether the threshold is exactly **2**. That question remains open.

[Read the proof](reweighted-comparison/PROOF.md) · [Reproduce 1.6605](#reproduce-16605) · [Compare the bounds](#progression-of-bounds) · [Earlier certificates](#earlier-certificates) · [Methodology](#research-methodology-and-credits)

## What the bound means

A fire starts from a set containing an open disk and spreads at unit speed in the plane. By time $b$ the builder may have placed a rectifiable barrier $\gamma(b)$ of total length at most $\lambda b$. Built walls remain in place. The budget limits cumulative length and places no limit on the number of components. Fire paths are absolutely continuous, travel at speed at most one almost everywhere, and avoid the wall present at each time, including the endpoints.

The [manuscript](reweighted-comparison/PROOF.md) gives a quantitative claim. For $\lambda\le 1.6605$ and **every** $b>0$, the reachable set contains a measurable subset of area greater than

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
| 21 December | **1.6605** | Reduce the earlier perimeter weight and verify a new pair of geometric estimates | [Reweighted comparison](reweighted-comparison/PROOF.md) |

The new bound adds **0.0003** to 1.6602. Lowering the earlier perimeter weight from 1.001 to 1.0001 reduces the growth required in the final comparison. It also changes the cost of a boundary arc, so the geometric estimates have to be checked again. The area coefficient stays at 0.765625. The two 17 December rows are alternative evaluations of one certificate. The table tracks the arguments documented here and their starting point. It makes no claim of priority. The [18 December README](EARLIER.md) preserves the earlier presentation.

## How the joint comparison works

**1. Count shared wall once.** Compare the fire at times $a=kb$ and $b$, where $k=0.405$. Part of the boundary can be blocked by the same wall at both times. Accounting for that overlap gives an upper bound on a weighted boundary cost in terms of fire growth and the construction budget. The proof uses the area $F(b)$ of points with arrival time strictly below $b$, which lets it handle jumps in area.

**2. Use the speed limit in the geometry.** A point reached by time $b$ can be at most $b-a$ from the earlier fire's convex hull. After rescaling lengths by $tb$ with $t=0.875$, this distance is at most $0.68$. The proof passes to nested polygons, applies Lawlor's weighted double-bubble theorem, and estimates the exterior pieces and arc lengths. This gives a lower bound on the same boundary cost.

**3. Combine the two excess areas.** Let $m$ and $V$ denote the earlier and later areas divided by $(tb)^2$. At a hypothetical first crossing of the quadratic area bound, the reference values are $m_0=k^2=0.164025$ and $1$. The target for the normalized boundary cost is

$$
\mathcal T(m,V)=4.64246+\min\{2.1610(m-0.164025)+0.8752(V-1),\ 0.1217\}.
$$

The gain from either area can make up for a smaller gain from the other. The proof only needs the sum up to a single cap, giving a constant target of **4.76416** once the cap is reached.

**4. Rule out a first crossing.** Suppose the area first falls to the proposed quadratic floor at time $T$. Write $B(z)=F(zT)/T^2-t^2z^2$ for the excess. The fourth-power integrating factor from the earlier proof bounds $B(k)$ from above. The new argument combines the two excesses into $W(r)=A B(kr)/k+B(r)$, with $A=1.0001$. It compares $W$ backwards from its terminal left limit against $H(r)=W(1^-)r^C$. The differential inequality forces $W(k^+)<H(k)$, while the area bounds and nonnegative jumps imply $H(k)\le W(k^+)$. The contradiction excludes the crossing.

For the full argument, read [sections 1–2](reweighted-comparison/PROOF.md#1-area-and-the-cost-of-two-boundaries) for the reduction and comparison, [sections 3–7](reweighted-comparison/PROOF.md#3-reduction-to-nested-polygons) for the geometry, and [section 8](reweighted-comparison/PROOF.md#8-arithmetic-verification) for the finite checks.

## Reproduce 1.6605

Run from the repository root with **Python 3.15.2**, **python-flint 0.9.0**, Bash and **Lean 4.37.0**. The [replay script](reweighted-comparison/replay.sh) checks the exact versions. With elan installed, it selects the pinned Lean toolchain automatically.

```bash
cd reweighted-comparison
python3 --version  # Python 3.15.2
python3 -m venv .venv
.venv/bin/python -m pip install python-flint==0.9.0
PYTHON=.venv/bin/python bash replay.sh
```

For a standalone Lean installation, replace the final command with

```bash
LEAN=/absolute/path/to/lean LEAN_TOOLCHAIN='' PYTHON=.venv/bin/python bash replay.sh
```

Once dependencies are installed, the replay works offline. It checks SHA-256 hashes of five verification files, enables Python assertions, runs three Python programs and two Lean files, and checks their logs. Look for **`REPLAY PASS`** at the end. Logs go to `reweighted-comparison/replay_logs/` by default.

### What the checks establish

| Check | Evidence | What to inspect |
|---|---|---|
| Scalar inequalities | [verify.py](reweighted-comparison/verify.py) and [referee.py](reweighted-comparison/referee.py) | Arb enclosures for the geometric constants, forcing term and comparison margins |
| Continuous parameter region | [boxes.py](reweighted-comparison/boxes.py) | Subdivision into boxes, with interval bounds on each feasible box |
| Rational and algebraic steps | [Audit.lean](reweighted-comparison/Audit.lean) and [Check.lean](reweighted-comparison/Check.lean) | Seven selected implications and identities, including the secant estimate, antiderivative and coverage checks |

The forcing term is $\eta=0.000013304375$. The logarithmic margin exceeds $0.00002136$, and the margin ensuring the comparison function stays within the cap exceeds $0.0001221$. These signs enter the contradiction in section 2.

The two subdivision runs cover $1\le V\le1.065$ and share the endpoint $m=0.2204$. Each run proves one branch of the target, which suffices for the minimum. The [verification guide](reweighted-comparison/README.md) explains the counts.

| Earlier mass $m$ | Target checked | Certified leaves | Infeasible leaves |
|---|---|---:|---:|
| 0.164025 to 0.2204 | Affine | 11,867 | 90 |
| 0.2204 to 0.2400 | Constant | 2,565 | 39 |

**Scope.** The written proof supplies the geometric and measure-theoretic arguments, including the reduction to this finite region. The interval conclusions depend on the verifier programs and Arb's outward enclosures. Lean checks selected steps under their stated hypotheses. The full argument has not been formalized in Lean or externally peer reviewed.

## Earlier certificates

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
