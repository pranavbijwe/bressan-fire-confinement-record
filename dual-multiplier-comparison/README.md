# Bressan planar fire confinement: verified lower bound 1.6660

**Author:** Pranav Bijwe  
**Result:** 100% unconditional computer-assisted proof of $\Lambda \ge 833/500 = 1.6660$ for planar fire confinement with possibly disconnected barriers.

This standalone package certifies the lower bound

$$
\lambda = \frac{833}{500} = 1.6660
$$

for the Bressan planar fire-confinement problem: under the hypotheses stated in [PROOF.md](PROOF.md), for every $b>0$ the reachable set at time $b$ contains a measurable subset of area greater than $t^2 b^2 = (1741/2000)^2 b^2 = 0.75777025\,b^2$. Equivalently, no barrier strategy with cumulative rectifiable length $\mathcal H^1(\gamma(t)) \le 1.6660\,t$ can confine a fire starting in a nonempty open disk. Barriers are allowed to be disconnected, accumulate, and lie on the boundary of the reachable set.

The bound improves on the live $1.6616$ release by $+0.0044$ and on Bressan–Talamini's arXiv:2610.36919v1 bound $1.6262117$ by $+0.0397883$. The proof uses **no `E_wrap` compactness hypothesis and no free-boundary regularity**; it is a fully unconditional elementary reduction plus finite exact/interval arithmetic.

## Certificate parameters

All parameters are exact rationals (`params.py`):

| Parameter | Value |
|---|---|
| $\lambda$ | $833/500 = 1.6660$ |
| $\alpha$ | $129/100 = 1.29$ |
| $A$ | $23/20 = 1.15$ |
| $k$ | $163/400 = 0.4075$, $m_0=k^2=26569/160000$ |
| $t$ | $1741/2000 = 0.8705$ |
| $G_1,G_2$ | $39/20=1.95$, $9/5=1.80$ |
| $C_0$ | $4696893/1000000=4.696893$ |
| $b_2,b_3$ | $117090899541/500000000000$, $374658100449/1000000000000$ |
| $M_b,U_b$ | $m_0(1+b_3)=0.228270569\ldots$, $1+b_2=1.234181799\ldots$ |
| $M_g,U_g$ | $109/200=0.545$, $687/500=1.374$ |
| $\Delta,c_{\rm press},f_0$ | $0.076441$, $2.74$, $0.002$ |
| $q_{\max},h_{\max},C_Y$ | $0.77$, $3$, $4$ |

Exact algebraic identities:
$\eta=tC_0-\lambda(1+(\alpha-1)k)-2t^2(1+Ak)=16447/3200000000>0$ and
$C_0-C_{0,\rm req}=16447/2785600000>0$.

## Contents

- [PROOF.md](PROOF.md): complete standalone mathematical proof: level-set/BV reduction, one-time integral envelope, two-time delay dual multiplier (Theorem V28-Dual), clamped target geometry, Lawlor bubble, direct cap, pocket/B4/$Y_*$ estimates, Lemma A3 overflow closure, arc-length inequalities, and the 5D finite B&B.
- [STATEMENT_CHECK.md](STATEMENT_CHECK.md): point-by-point comparison with Bressan's disconnected-barrier formulation and Bressan–Talamini arXiv:2610.36919v1; zero conditional assumptions; honest scope.
- [VERIFICATION.md](VERIFICATION.md): exact description of every verifier, observed outputs, cross-engine agreement, and what Lean does and does not formalize.
- [verify_scalars_v28.py](verify_scalars_v28.py): 256-bit Arb scalar, envelope, bubble, overflow, pocket, B4, and cutoff checks (65/65 PASS), including $g'(\xi_{\max})>0$ and the two-formula bubble overlap check.
- [verify_mpmath_v28.py](verify_mpmath_v28.py): independent true 256-bit `mpmath.iv` cross-check (63/63 PASS) using exact `Fraction` minimum before interval conversion.
- [verify_dual_exact.py](verify_dual_exact.py): pure-stdlib exact `Fraction` verifier for the 96-cell two-time dual weight (zero floats).
- [verify_dual_arb.py](verify_dual_arb.py): 256-bit Arb check of the dual cell slacks, jump signs, and positive integral.
- [verify_boxes_v28.py](verify_boxes_v28.py): sound 5D interval branch-and-bound for all four clamped regions at both 200-bit and 256-bit Arb, with fixed region origin and exact four-corner target agreement.
- [falsify_v28.py](falsify_v28.py): 12,819 adversarial geometric shapes in 8 families; 0 violations.
- [AuditV28.lean](AuditV28.lean): pinned Lean 4.37.0 kernel checks of exact rational bounds and algebraic implications; 20 theorems, 0 `sorry`, 0 `native_decide`, only standard axioms.
- [weights_v28.json](weights_v28.json): exact rational piecewise-linear dual weight `v28_k4075_t8705_P2_n32` ($P=2$, $n=32$, 96 global cells on $[-3\Delta,0]$).
- [replay.sh](replay.sh): portable one-command replay with SHA-256 check, dependency auto-detection, and strict log assertions.
- [SHA256SUMS](SHA256SUMS), [COMMITMENTS.jsonl](COMMITMENTS.jsonl), [LICENSE](LICENSE).

## Replay

Requirements: Python 3 with `python-flint` (developed with 0.9.0), an interpreter with `mpmath` (may be the same one), and Lean 4.37.0 (directly or via `elan`). Assertions must be enabled (no `-O`). No path outside this directory is hardcoded.

```sh
bash replay.sh
```

The script auto-detects `PYTHON`, `MPMATH_PYTHON`, and `LEAN` (preferring identical 4.37.0 or `lean +leanprover/lean4:v4.37.0`); override with the environment variables `PYTHON`, `MPMATH_PYTHON`, `LEAN`, `LEAN_TOOLCHAIN` if desired. It verifies `SHA256SUMS`, runs all seven verifiers, checks counts/margins/axioms, and ends with `REPLAY PASS`.

Observed totals on the release machine:

- 256-bit Arb scalars: 65/65 PASS; envelope margins `3.7273677288e-13` ($k^2$), `4.3158183165e-12` ($k^3$); Lemma A3 overflow floor `+0.00417502`; $g'(\xi_{\max})=+0.29634192$; direct cap `+0.00172963`; smallest $\Delta$ corner `+5.6783756e-7`; cpress `+0.01804528`.
- 256-bit `mpmath.iv`: 63/63 PASS, agreeing with 256-bit Arb to 16+ digits on every scalar value.
- Exact rational dual: 96/96 cells, one upward jump, minimum cell slack `1.6923447477264958e-1` (Arb `0.1692344747726496`); Arb dual integral `1.0649551304`, $\eta I=5.4735366\times10^{-6}>0$.
- 5D Arb boxes: `26,296` proved leaves at 200-bit and at 256-bit (`R1: 16158`, `R2: 7230`, `R3: 1389`, `R4: 1519`), minimum margin `7.6111e-9 > 0`.
- Falsification: `12,819` valid shapes, 0 violations (tightest gap `+0.078710`).
- Lean 4.37.0: exit 0, 20/20 theorems depend only on `[propext, Classical.choice, Quot.sound]`.

## Scope and Lean caveat

The mathematical proof is computer-assisted and remains conditional on the cited external theorems (especially the De Lellis–Robyr level-set framework and Lawlor's weighted double-bubble theorem) and on correct execution of the interval-arithmetic verifiers. It has not been externally peer reviewed as a complete formal proof.

`AuditV28.lean` verifies only selected exact rational inequalities and algebraic implications listed in [VERIFICATION.md](VERIFICATION.md). It does **not** formalize the real logarithm/trigonometric interval enclosures, the 5D subdivision, the BV chain rule and product rule, the geometric lemmas, or the theorem as a whole. Passing Lean checks must not be read as full formal verification of the result.

## AI methodology disclosure

This package was assembled, patched (all five blind-referee patches), replayed, and documented under the direction of Pranav Bijwe with assistance from AI systems: DeepSeek (packaging, patching, verification and documentation) and Gemini 4 Neon (independent blind referee audit, exact checks, Lean theorem checklist, and falsification suite), building on prior V28 research artifacts. All numerical claims are independently replayable from the included scripts. Sole human author: Pranav Bijwe. No priority claim is made beyond the recorded values.

## License

Released under the [MIT License](LICENSE). Copyright (c) 2026 Pranav Bijwe.
