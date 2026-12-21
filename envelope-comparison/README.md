# Bressan planar fire confinement: verified lower bound 1.6616

**Author:** Pranav Bijwe

This standalone release package certifies the lower bound

$$
\lambda = 1.6616
$$

for planar fire confinement: under the hypotheses stated in [PROOF.md](PROOF.md), for every $t>0$ the reachable set contains a measurable subset of area greater than $0.765625\,t^2$. Equivalently, no barrier strategy with cumulative rectifiable length $\mathcal H^1(\gamma(t))\le 1.6616\,t$ can confine a fire that starts in a nonempty open disk. The proof permits disconnected barriers.

## Contents

- [PROOF.md](PROOF.md): unified standalone mathematical proof, combining the V21 analytic/geometric reduction, the V23 exact-Q one-time integral envelope, the V23 large-$V$ direct cap at $U=1.065$, and the V23 small-$b$ and main-$b$ induction with exact parameters $\alpha=1.34$, $A=1.0001$, $k=0.405$, $t=0.875$, $G_M=2.161$, $G_V=1.44$, $L=0.060$, $C_0=4.619295$, $M=0.24$, and split $m_0+L/G_M=16578321/86440000$.
- [verify_scalars_terminal.py](verify_scalars_terminal.py): 256-bit Arb scalar, Lawlor bubble, exact-envelope, direct-cap, Section 5/7, and exact rational terminal ODE checks with fail-closed guards, including all previously omitted detached, enclosing, $Y_*=y+3r$, and compactness cutoff checks.
- [verify_boxes_5d.py](verify_boxes_5d.py): standalone 5D interval branch-and-bound over the affine and constant-cap mass regions at both 200-bit and 256-bit Arb precision.
- [verify_mpmath.py](verify_mpmath.py): secondary independent 200-bit `mpmath.iv` cross-check of the scalar, bubble, envelope, direct-cap, Section 5/7, and terminal inequalities.
- [AuditV23.lean](AuditV23.lean): Lean 4.37.0 kernel checks of selected rational inequalities, algebra, split coverage, direct-cap implication, small-$b$ contradiction, and cell-update soundness.
- [replay.sh](replay.sh): portable one-command replay with source hash verification and strict log checks.
- [SHA256SUMS](SHA256SUMS): SHA-256 digests of the release files.
- [LICENSE](LICENSE): MIT license.

## Replay

Requirements: Python 3.15.2 with `python-flint 0.9.0` for the primary Arb verifiers, an interpreter with `mpmath` for the secondary cross-check, and Lean 4.37.0.

```sh
PYTHON=/path/to/venv/bin/python \
MPMATH_PYTHON=/path/to/python-with-mpmath \
LEAN=/path/to/lean \
bash replay.sh
```

`MPMATH_PYTHON` is optional if `$PYTHON` itself imports `mpmath` or `python3` on `PATH` does. `LEAN_TOOLCHAIN` defaults to `+leanprover/lean4:v4.37.0`; set it to the empty string when `LEAN` is a direct 4.37.0 binary. A successful run writes logs under `replay_logs/` and ends with `REPLAY PASS`. No paths outside this directory are hardcoded.

Observed replay totals:

- Scalar/terminal Arb checks: all pass; terminal margins `0.0060451321...` (`N=384, bins=48`) and `0.0125486675...` (`N=768, bins=96`).
- 5D affine box: 9824 proved leaves, 64 empty leaves, depth 40, minimum margin `>1.04e-8` at 200-bit and 256-bit.
- 5D constant-cap box: 3449 proved leaves, 44 empty leaves, depth 41, minimum margin `>2.67e-7` at 200-bit and 256-bit.
- `mpmath.iv` 200-bit cross-check: all pass.
- Lean 4.37.0: 10/10 theorems compiled, zero `sorry`, zero `native_decide`, standard axioms only.

## Scope and Lean caveat

The mathematical proof is computer-assisted and remains conditional on the cited external theorems and on correct execution of the interval-arithmetic verifiers. It has not been externally peer reviewed as a complete formal proof.

The Lean file verifies only selected exact rational inequalities and algebraic implications listed in Section 8 of [PROOF.md](PROOF.md). It does **not** formalize the real logarithm, trigonometric/envelope interval enclosures, the 5D subdivision, the BV chain rule and product rule, the geometric lemmas, or the theorem as a whole. Passing Lean checks must not be read as full formal verification of the result.

## AI disclosure

This package was assembled, cleaned, and replayed under the direction of Pranav Bijwe with assistance from AI systems: DeepSeek and Google Antigravity / Gemini Neon. The mathematical reductions follow the prior V21/V23 research artifacts, and all numerical claims are independently replayable from the included scripts. No priority claim is made.

## License

Released under the [MIT License](LICENSE).
