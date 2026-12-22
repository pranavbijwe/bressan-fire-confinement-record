#!/usr/bin/env bash
# Portable replay for the standalone Bressan V28 release (Lambda=1.6660).
# No absolute paths; all outputs are written under ./replay_logs.
set -euo pipefail
cd "$(dirname "$0")"

unset PYTHONOPTIMIZE || true
export PYTHONDONTWRITEBYTECODE=1
LOG_DIR="${LOG_DIR:-replay_logs}"
mkdir -p "$LOG_DIR"

# Select a Python interpreter with python-flint unless PYTHON was supplied.
if [[ -z "${PYTHON:-}" ]]; then
  if [[ -x ".venv/bin/python" ]] && .venv/bin/python -c 'import flint' >/dev/null 2>&1; then
    PYTHON=".venv/bin/python"
  elif python3 -c 'import flint' >/dev/null 2>&1; then
    PYTHON="python3"
  else
    echo "ERROR: set PYTHON to a Python 3 with python-flint installed" >&2
    exit 1
  fi
fi

"$PYTHON" - <<'PY'
import sys, flint
assert sys.flags.optimize == 0, "run Python with assertions enabled (no -O)"
print("DEPENDENCY Python", sys.version.split()[0], "python-flint", flint.__version__, "assertions=on")
PY

# Select an interpreter with mpmath (may be the same Python).
if [[ -z "${MPMATH_PYTHON:-}" ]]; then
  if "$PYTHON" -c 'import mpmath' >/dev/null 2>&1; then
    MPMATH_PYTHON="$PYTHON"
  elif python3 -c 'import mpmath' >/dev/null 2>&1; then
    MPMATH_PYTHON="python3"
  else
    echo "ERROR: set MPMATH_PYTHON to a Python with mpmath installed" >&2
    exit 1
  fi
fi
"$MPMATH_PYTHON" -c 'import sys, mpmath; assert sys.flags.optimize == 0; print("DEPENDENCY mpmath", mpmath.__version__, "assertions=on")'

# Auto-detect Lean 4.37.0: explicit LEAN, path `lean` if pinned 4.37.0,
# elan toolchain selector, or an elan-installed 4.37.0 binary under $HOME.
LEAN_CMD=()
if [[ -n "${LEAN:-}" ]]; then
  if [[ -n "${LEAN_TOOLCHAIN+x}" && -n "${LEAN_TOOLCHAIN:-}" ]]; then
    LEAN_CMD=("$LEAN" "$LEAN_TOOLCHAIN")
  else
    LEAN_CMD=("$LEAN")
  fi
elif command -v lean >/dev/null 2>&1 && [[ "$(lean --version 2>/dev/null || true)" == *"version 4.37.0"* ]]; then
  LEAN_CMD=(lean)
elif command -v lean >/dev/null 2>&1 && [[ "$(lean +leanprover/lean4:v4.37.0 --version 2>/dev/null || true)" == *"version 4.37.0"* ]]; then
  LEAN_CMD=(lean +leanprover/lean4:v4.37.0)
elif [[ -x "$HOME/.elan/toolchains/leanprover--lean4---v4.37.0/bin/lean" ]]; then
  LEAN_CMD=("$HOME/.elan/toolchains/leanprover--lean4---v4.37.0/bin/lean")
fi
if [[ ${#LEAN_CMD[@]} -eq 0 ]]; then
  echo "ERROR: Lean 4.37.0 not found; set LEAN (and optionally LEAN_TOOLCHAIN)" >&2
  exit 1
fi
LEAN_VER="$("${LEAN_CMD[@]}" --version)"
[[ "$LEAN_VER" == *"version 4.37.0"* ]] || { echo "ERROR: expected Lean 4.37.0, got: $LEAN_VER" >&2; exit 1; }
echo "DEPENDENCY $LEAN_VER"

# Verify every digest in SHA256SUMS before running any code.
"$PYTHON" - <<'PY'
import hashlib, pathlib
lines = pathlib.Path("SHA256SUMS").read_text().splitlines()
assert len(lines) == 16, f"expected 16 hashed files, got {len(lines)}"
seen = set()
for line in lines:
    digest, name = line.split()
    assert name not in seen, f"duplicate {name}"
    seen.add(name)
    got = hashlib.sha256(pathlib.Path(name).read_bytes()).hexdigest()
    assert got == digest, f"SHA256 mismatch for {name}: {got} != {digest}"
print("SHA256SUMS verified: 16/16")
PY

"$PYTHON" verify_scalars_v28.py | tee "$LOG_DIR/verify_scalars_v28.log"
"$PYTHON" verify_dual_exact.py | tee "$LOG_DIR/verify_dual_exact.log"
"$PYTHON" verify_dual_arb.py | tee "$LOG_DIR/verify_dual_arb.log"
"$MPMATH_PYTHON" verify_mpmath_v28.py | tee "$LOG_DIR/verify_mpmath_v28.log"
"$PYTHON" verify_boxes_v28.py | tee "$LOG_DIR/verify_boxes_v28.log"
"$PYTHON" falsify_v28.py | tee "$LOG_DIR/falsify_v28.log"
"${LEAN_CMD[@]}" AuditV28.lean | tee "$LOG_DIR/audit_v28_lean.log"

# Strict post-run checks on counts, margins, dual values, and axioms.
"$PYTHON" - "$LOG_DIR" <<'PY'
import pathlib, re, sys
log = pathlib.Path(sys.argv[1])

def text(name):
    return (log / name).read_text()

sc = text("verify_scalars_v28.log")
assert "[FAIL]" not in sc
assert sc.splitlines()[-1] == "SCALARS_V28 PASS checks=65"
assert sc.count("[PASS]") == 65
assert "0.296341916164145309" in sc
assert "0.00172963448261836950" in sc
assert "5.67837561976452910e-7" in sc

mp = text("verify_mpmath_v28.log")
assert "[FAIL]" not in mp
assert mp.splitlines()[-1] == "MPMATH_V28 PASS checks=63"
assert mp.count("[PASS]") == 63
assert "0.2963419161641453089" in mp
assert "0.169234474772649591" in mp

de = text("verify_dual_exact.log")
assert "[FAIL]" not in de
assert "cells=96/96" in de
assert "1.6923447477264958e-01" in de
assert de.splitlines()[-1] == "VERIFY_DUAL_EXACT PASS"

da = text("verify_dual_arb.log")
assert "[FAIL]" not in da
assert "jumps=1 upward" in da
assert "min_slack=[0.16923447477264959" in da
assert da.splitlines()[-1] == "VERIFY_DUAL_ARB PASS"

bx = text("verify_boxes_v28.log")
assert "[FAIL]" not in bx
pat = re.compile(
    r"\[PASS\] (\d+)-bit (\S+): proved=(\d+) empty=(\d+) depth=(\d+) "
    r"min_margin=\[([0-9.eE+-]+)"
)
expected = {"R1": 16158, "R2": 7230, "R3": 1389, "R4": 1519}
seen = {}
for m in pat.finditer(bx):
    prec, label, proved, empty, depth, margin = (
        int(m.group(1)), m.group(2), int(m.group(3)), int(m.group(4)),
        int(m.group(5)), float(m.group(6))
    )
    key = (prec, label[:2])
    assert key not in seen, f"duplicate box summary {key}"
    assert label[:2] in expected
    seen[key] = (proved, empty, depth, margin)
assert set(seen) == {(p, r) for p in (200, 256) for r in expected}, seen
for prec in (200, 256):
    total = 0
    for r, exp_count in expected.items():
        p, e, d, margin = seen[(prec, r)]
        assert p == exp_count, ((prec, r), p)
        assert margin > 7.60e-9, ((prec, r), margin)
        total += p
    assert total == 26296
assert "BOXES_V28 PASS 200-bit total_proved=26296" in bx
assert "BOXES_V28 PASS 256-bit total_proved=26296" in bx

fa = text("falsify_v28.log")
assert "TOTAL VALID TESTS = 12819, VIOLATIONS = 0" in fa

ln = text("audit_v28_lean.log")
axiom_lines = [x for x in ln.splitlines() if "depends on axioms:" in x]
assert len(axiom_lines) == 20, len(axiom_lines)
for x in axiom_lines:
    assert x.endswith("depends on axioms: [propext, Classical.choice, Quot.sound]"), x
assert "error" not in ln.lower()
assert "sorry" not in ln.lower()

for src_name in ("AuditV28.lean", "verify_scalars_v28.py", "verify_mpmath_v28.py",
                 "verify_dual_arb.py", "verify_dual_exact.py", "verify_boxes_v28.py",
                 "falsify_v28.py"):
    src = pathlib.Path(src_name).read_text()
    assert "sorry" not in src, f"sorry found in {src_name}"
    assert "native_decide" not in src, f"native_decide found in {src_name}"
print("POSTRUN CHECKS PASS scalars+dual+mpmath+boxes+falsify+Lean axioms+scope")
PY

echo "REPLAY PASS"
