# Checking the bound 1.6602

[Mathematical argument](PROOF.md) · [Project history and attribution](../README.md)

## Replay

From this directory, use Python with python-flint 0.9.0 and Lean 4.37.0. The replay requires no network access once dependencies are installed.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install python-flint==0.9.0
PYTHON=.venv/bin/python bash replay.sh
```

By default the script uses elan to select Lean 4.37.0. To use a standalone binary, set `LEAN` to its path and `LEAN_TOOLCHAIN` to the empty string. A successful replay ends with `REPLAY PASS`.

## What to check

The two scalar calculations in [verify.py](verify.py) and [referee.py](referee.py) check margins used in the comparison. The intercept is 4.64270. The combined excess is capped at 0.1214, so the constant target is 4.76410.

[boxes.py](boxes.py) subdivides the continuous parameter region using interval arithmetic. For the first range of the mass variable it proves the affine lower bound. For the second it proves the constant bound. Either suffices for their pointwise minimum. The two ranges share an endpoint, so there is no gap.

| Mass range | Target | Certified leaves | Infeasible leaves |
|---|---|---:|---:|
| 0.164025 to 0.2201 | Affine | 9,416 | 86 |
| 0.2201 to 0.2400 | Constant | 2,290 | 39 |

Both runs cover total mass from 1 to 1.065, with the remaining coordinates and feasibility conditions specified in the proof. The reported counts describe this implementation. A different subdivision can yield different counts.

[Audit.lean](Audit.lean) and [Check.lean](Check.lean) verify selected identities and rational implications in the Lean kernel. The argument that the geometric problem reduces to the inequalities is in the manuscript. The interval checks rely on the Python programs and Arb.
