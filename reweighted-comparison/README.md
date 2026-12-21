# Reproducing the 1.6605 comparison

[Mathematical argument](PROOF.md) · [Project and earlier bounds](../README.md)

## Replay

From this directory, use Python 3.15.2 with python-flint 0.9.0 and Lean 4.37.0:

```sh
python3 -m venv .venv
.venv/bin/python -m pip install python-flint==0.9.0
PYTHON=.venv/bin/python bash replay.sh
```

By default replay.sh selects Lean 4.37.0 through elan. To use a standalone
binary, set `LEAN` to its path and `LEAN_TOOLCHAIN` to the empty string.
A successful replay ends with `REPLAY PASS`.

## Parameters

`lambda=1.6605, alpha=1.372, A=1.0001, k=.405, t=.875, GM=2.1610, GV=.8752,
C0=4.64246, L=.1217, cap=4.76416, M=.24, U=1.065`, with affine/constant split
`.2204`, mass lower endpoint `k^2=.164025`. `replay.sh` checks source hashes,
the exact parameter strings, and absence of obsolete parameter values.

## What is checked

- `verify.py` and `referee.py`: scalar margins in 190/150-bit Arb arithmetic
  (`D=4.59845500928693979...`, `g(M)=4.78373914047327402...`, slope margin,
  B1/B4 corners, detached/enclosing, q/h cutoffs, forcing/log/clip gaps).
- `boxes.py`: 5-variable interval subdivision on total mass `[1,1.065]`.
  Affine box `[.164025,.2204]`: 11,867 proved leaves, 90 infeasible, depth 42,
  reported minimum margin approximately `2.7459e-9`. Constant box `[.2204,.24]`: 2,565 proved leaves,
  39 infeasible, depth 35, reported minimum margin approximately `5.7552e-8`. The boxes share an
  endpoint, so there is no gap.
- `Audit.lean` and `Check.lean`: Lean 4.37.0 kernel checks of rational
  inequalities and implications for the same constants (no `sorry`).

## Scope and limitations

The replay checks selected rational implications in Lean and numerical inequalities with Arb. The [proof](PROOF.md) supplies the geometric and analytic reduction. The full theorem has not been formalized in Lean or externally peer reviewed.
