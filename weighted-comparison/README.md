# Fire confinement at speed 1.6398402111

Pranav Bijwe · 18 December 2026 · Weighted comparison

This directory contains a written proof and reproducible interval and
Lean checks for an unrestricted planar Bressan-fire lower bound of
**1.6398402111**, with area constant $(0.82147717)^2$. It adapts the earlier
project draft at 1.6398401 using the exponent-4 differential bound and eight
equal slabs. The proof rules out confinement for every speed
$\lambda\le 1.6398402111$ in the unrestricted model, allowing arbitrarily many
barrier components and free switching between locations.

The [prize problem](https://bpb-us-e1.wpmucdn.com/sites.psu.edu/dist/c/168431/files/2023/07/prize2.pdf)
asks for the exact threshold, which remains open. This addendum makes no
optimality or priority claim.

## Result and parameters

The constants are

- $\lambda_0=1.6398402111$
- $\alpha=1.54867$
- $A=1.336053$
- $k=0.321195$
- $t=0.82147717$

The proof uses the exponent-4 differential bound
$dB\ge(4B/(1+z)-2\delta z)\,dz$ (valid because $2t<\sqrt\pi$), giving
$C(z)=\delta(1-z^2)(1+4z+z^2)/6$, and partitions $[k,1]$ into **eight** equal
slabs. The certified margins are $\eta\approx8.18345875\times10^{-13}$ and
$\log\rho(k)-\log(A/k)\approx0.026821175$.

## Files

- [PROOF.md](PROOF.md) — complete adapted proof with all constants,
  exponent-4 estimates, and eight-slab references.
- [referee32/arb32.py](referee32/arb32.py) — first independent interval verifier
  (python-flint 0.9.0, 180-bit Arb, 80 certified bisections).
- [referee32b/verify.py](referee32b/verify.py) — second independent interval
  verifier (python-flint 0.9.0, 160-bit Arb, 78 certified bisections, direct
  arc energy).
- [referee32/Check32.lean](referee32/Check32.lean) and
  [referee32b/Arithmetic.lean](referee32b/Arithmetic.lean) — Lean 4.37.0
  rational and polynomial checks.
- [check_constants.py](check_constants.py) — standard-library exact rational
  and polynomial check of the identities and parameter inequalities.
- [logs/](logs/) — fresh rerun logs for both interval verifiers, both Lean
  files, the exact constant/polynomial check, and tool versions.
- [replay.sh](replay.sh) — portable checksum and full replay script.
- [requirements.txt](requirements.txt) — pinned `python-flint==0.9.0`.
- [lean-toolchain](lean-toolchain) — pinned `leanprover/lean4:v4.37.0`.
- [SHA256SUMS](SHA256SUMS) — SHA-256 manifest for the public files.
- [LICENSE](LICENSE) — MIT License.

## Reproduction

Run from this directory with one CPU thread, assertions enabled, python-flint
0.9.0, and Lean 4.37.0. Checksums can be verified first, then the full replay
run with explicit executable overrides if needed:

```sh
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
python3 -m pip install -r requirements.txt
shasum -a 256 -c SHA256SUMS   # or: sha256sum -c SHA256SUMS
./replay.sh
# or: PYTHON=/path/to/python LEAN=/path/to/lean-4.37.0 ./replay.sh
```

The individual commands, with `python3` supplying python-flint 0.9.0 and
`lean` pinned to 4.37.0, are:

```sh
python3 -B check_constants.py
python3 -B referee32/arb32.py 8
python3 -B referee32b/verify.py 8
lean referee32/Check32.lean
lean referee32b/Arithmetic.lean
```

Do not pass `-O` or set `PYTHONOPTIMIZE`; both interval scripts check that
assertions are active. The replay script enforces `python-flint==0.9.0` and
Lean `4.37.0` and fails otherwise. Any Python environment with
`python-flint==0.9.0` may replace `python3`. The recorded rerun outputs are
[logs/arb32_n8.log](logs/arb32_n8.log), [logs/verify_n8.log](logs/verify_n8.log),
[logs/Check32.lean.log](logs/Check32.lean.log),
[logs/Arithmetic.lean.log](logs/Arithmetic.lean.log), and
[logs/check_constants.log](logs/check_constants.log).

## Scope and limitations

- The theorem is for the unrestricted planar Bressan fire model with
  cumulative wall budget and arbitrary disconnected barriers. The proof uses
  rational Borel hulls, finite-perimeter partitions, and the cited
  De Lellis–Robyr, Braides–Conti–Garroni, and Lawlor results.
- The Lean files check only rational arithmetic and polynomial identities.
  Neither the analytic argument nor the python-flint interval arithmetic is
  formalized in Lean.
- The interval certificates establish the two strict signs in (13) for the
  stated rational parameters on eight slabs. The written proof supplies the
  geometric, measure-theoretic, and regularity reductions.
- This is not a proof of optimality of 1.6398402111, nor of the conjectured
  threshold 2.

## AI Methodology & Acknowledgments

Pranav Bijwe is the sole human author and research director and assumes
scholarly responsibility for this addendum. DeepSeek v4.1 Flash, operating via
OpenCode, adapted the proof, prepared and ran the interval and rational
checks, and assembled this release under his direction. Google
Antigravity (Gemini / Neon) provided the earlier project groundwork,
including the baseline proof framework. Astra provided orchestration and
audits of the research and verification work. The AI-assisted checks are
disclosed as such and do not constitute external peer review,
self-certification, or a priority claim.

## License

MIT License; see [LICENSE](LICENSE). Copyright (c) 2026 Pranav Bijwe.
