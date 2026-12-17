# Bressan Fire Confinement — Certified World-Record Lower Bound ($\Lambda \ge 1.629832863824$)

[![Lean 4.37.0](https://img.shields.io/badge/Lean-4.37.0%20(0%20sorry)-blue)](BressanCore.lean)
[![Interval Arithmetic](https://img.shields.io/badge/mpmath.iv-40--digit%20exact-brightgreen)](verify_bressan_N240_exact.py)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**Author:** Pranav Bijwe  
**Date:** December 17, 2026

## Result

We establish a rigorous improved lower bound for the critical blocking speed $\lambda^*$ in Alberto Bressan's planar fire confinement problem, strictly improving the October 28, 2026 record of Bressan and Talamini (`arXiv:2610.36919v1`, $\Lambda_{\mathrm{BT}} = 1.62621170228\ldots$) by **$+0.003621\ldots$**:

| Measure | Certified $K$ Lower Bound | Certified $\Lambda$ Lower Bound | Gain over Bressan–Talamini (Oct 2026) |
|---|---:|---:|---:|
| **1D diagonal translation measure** | $1.655229063356983426$ | **$\mathbf{1.629832863824283123}$** | **$+0.00362116\ldots$** |
| **2D rectangle cell measure** | $1.655223871259988337$ | **$\mathbf{1.629822638971143500}$** | **$+0.00361093\ldots$** |

*(Scope note: Bressan's full conjecture $\lambda^* = 2$ remains open. This repository certifies a rigorous, independently verified improvement to the best known lower bound.)*

## Key Mathematical Ingredients
1. **General-$\alpha$ barrier-counting inequality ($\alpha \in [1, 2)$):** Using $2 - \alpha > 0$ drops the reverse boundary inclusion requirement and yields
   $$D_\alpha\bigl(A(a), A(b)-A(a)\bigr) \le F(a) + F(b) + \lambda\bigl(b + (\alpha - 1)a\bigr)$$
   for all good times $0 < a < b$, where $D_\alpha$ is the Lawlor (2014) weighted planar double-bubble energy with weights $(1, 1, \alpha)$ on $(\Gamma_{12}, \Gamma_{20}, \Gamma_{10})$.
2. **Complete analytical monotonicity for all $\alpha \in (1, 2)$:** Proved via Lagrange multipliers and junction equilibrium ($-\alpha\cos\theta_1 - \cos\theta_2 = \sin\theta$):
   $$\frac{\partial G_\alpha}{\partial v}(m, v) = \frac{\cos\theta_2(m/v)}{h} > 0, \qquad \frac{\partial G_\alpha}{\partial m}(m, v) = \frac{\sin\theta(m/v)}{h}.$$
3. **Continuity-free three-line step-marginal bound ($w = \mathbf{1}_{[h,1]}$, $h = 1/240$):**
   $$\frac{1}{T}\int_{hT}^T F(\tau)\,\mathrm{d}\tau \le cT - \frac{A(hT)}{T} < c(1 - h^2)T = c W_2 T, \qquad W_2 = \frac{57599}{57600},$$
   without requiring continuity of $A(t)$ at the first crossing time $T = \inf\{t > 0 : A(t) \le ct^2\}$.
4. **Zero-float-slip 40-digit exact-rational certification ($N = 240$, 228 cells, 46 exact rational weights $\alpha_e \in \frac{1}{100}\mathbb{Z}$):** Exact marginal sums $\mathrm{marg}_0 = 0$, $\mathrm{marg}_{1\dots 239} = 1$, exact barrier constant $L = \frac{9682849}{23040000}$, and exact `D2` second-derivative midpoint remainder bounds.

## Repository Contents
- `paper_bressan_record.tex` — Complete arXiv-ready LaTeX manuscript.
- `verify_bressan_N240_exact.py` — Standalone zero-float-slip 40-digit `mpmath.iv` interval-arithmetic verifier (`~4.5s` runtime).
- `free_valid_edges_N240_round01.json` — The 228-cell $N = 240$ certificate specification.
- `BressanCore.lean` — Self-contained Lean 4.37.0 formalization of the algebraic/order-theoretic logical core (no Mathlib, zero `sorry`, zero `native_decide`, zero custom axioms).

## Independent Reproduction

### 1. Interval-Arithmetic Certification (`~4.5 seconds`)
Requires Python 3 with `mpmath`, `numpy`, and `scipy`:
```bash
pip install mpmath numpy scipy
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

### 2. Lean 4.37.0 Formal Core Verification (`~1 second`)
```bash
lean BressanCore.lean
```
Verifies all 7 theorems with exit code 0 and prints standard axioms only (`propext`, `Classical.choice`, or no axioms).

## Methodology, AI Disclosure & Acknowledgments

In accordance with arXiv and standard mathematical research transparency conventions (where AI systems are transparently disclosed and credited rather than listed as co-authors, and the human author takes full scholarly responsibility):

- **Human direction & authorship:** Pranav Bijwe conceived the research effort, designed the hybrid discovery-and-verification workflow, made all strategic decisions, and assumes full responsibility for all results.
- **Exploratory optimization & drafting:** **DeepSeek (`deepseek-v4.1-flash`)** (via OpenCode) performed exploratory LP/variational optimization of variable-$\alpha$ double bubbles, tested nondecreasing marginal profiles, and drafted initial scripts and text.
- **Orchestration, proof refinement & independent skeptical audit:** **Google Antigravity (Gemini / Neon)** coordinated the multi-agent workflow, performed blind first-principles mathematical auditing, supplied the analytical monotonicity proof and continuity-free step-marginal proof, authored the zero-float-slip 40-digit `mpmath.iv` verifier, and audited the Lean 4.37.0 formalization and LaTeX manuscript.

**Verification principle:** No mathematical claim in this repository rests on LLM trust. Every result is backed by deterministic, independently executable verification (`verify_bressan_N240_exact.py` + `BressanCore.lean`) reproducible on any machine in under 6 seconds.

## References
- A. Bressan and L. Talamini, *On the minimum speed for a fire blocking problem*, `arXiv:2610.36919v1` [math.OC], October 28, 2026.
- G. R. Lawlor, *Double bubbles for immiscible fluids in $\mathbb{R}^n$*, J. Geom. Anal. **24** (2014), 190–204 (`arXiv:1212.4580`).
