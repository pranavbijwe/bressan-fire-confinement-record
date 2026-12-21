#!/usr/bin/env bash
# Portable replay for the standalone Bressan V23 release package (Lambda=1.6616).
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
    echo "ERROR: set PYTHON to a Python 3 with python-flint 0.9.0" >&2
    exit 1
  fi
fi

# Lean selection: by default ask elan for Lean 4.37.0; override LEAN and
# set LEAN_TOOLCHAIN="" to use a direct 4.37.0 binary.
LEAN="${LEAN:-lean}"
if [[ -z "${LEAN_TOOLCHAIN+x}" ]]; then
  LEAN_TOOLCHAIN="+leanprover/lean4:v4.37.0"
fi
if [[ -n "$LEAN_TOOLCHAIN" ]]; then
  LEAN_CMD=("$LEAN" "$LEAN_TOOLCHAIN")
else
  LEAN_CMD=("$LEAN")
fi

# Pin and check primary dependency versions; assertions must stay enabled.
"$PYTHON" - <<'PY'
import sys, flint
assert sys.flags.optimize == 0, "run Python with assertions enabled (no -O)"
assert sys.version.split()[0] == "3.15.2", f"expected Python 3.15.2, got {sys.version.split()[0]}"
assert flint.__version__ == "0.9.0", f"expected python-flint 0.9.0, got {flint.__version__}"
print("DEPENDENCY Python", sys.version.split()[0], "python-flint", flint.__version__, "assertions=on")
PY

# Select an interpreter that can import mpmath for the secondary cross-check.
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

# Verify every digest in SHA256SUMS before running any code.
"$PYTHON" - <<'PY'
import hashlib, pathlib
lines = pathlib.Path("SHA256SUMS").read_text().splitlines()
assert len(lines) == 8, f"expected 8 hashed files, got {len(lines)}"
for line in lines:
    digest, name = line.split()
    got = hashlib.sha256(pathlib.Path(name).read_bytes()).hexdigest()
    assert got == digest, f"SHA256 mismatch for {name}: {got} != {digest}"
print("SHA256SUMS verified: 8/8")
PY

LEAN_VER="$("${LEAN_CMD[@]}" --version)"
[[ "$LEAN_VER" == *"version 4.37.0"* ]] || { echo "expected Lean 4.37.0, got: $LEAN_VER" >&2; exit 1; }
echo "DEPENDENCY $LEAN_VER"

"$PYTHON" verify_scalars_terminal.py | tee "$LOG_DIR/verify_scalars_terminal.log"
"$PYTHON" verify_boxes_5d.py | tee "$LOG_DIR/verify_boxes_5d.log"
"$MPMATH_PYTHON" verify_mpmath.py | tee "$LOG_DIR/verify_mpmath.log"
"${LEAN_CMD[@]}" AuditV23.lean | tee "$LOG_DIR/audit_v23_lean.log"

# Strict post-run checks on logs, counts, margins, axioms, and source cleanliness.
"$PYTHON" - "$LOG_DIR" <<'PY'
import pathlib, re, sys
log = pathlib.Path(sys.argv[1])

def text(name):
    return (log / name).read_text()

sc = text("verify_scalars_terminal.log")
assert "[FAIL]" not in sc
assert sc.splitlines()[-1].startswith("SCALARS_TERMINAL PASS CHECKS=")
assert sc.count("[PASS]") >= 28
assert "0.00604513214805652486" in sc
assert "0.0125486675595899334" in sc
assert "0.00124504674093444791" in sc

bx = text("verify_boxes_5d.log")
assert "[FAIL]" not in bx
pat = re.compile(
    r"\[PASS\] (\d+)-bit (AFFINE|CONSTANT_CAP)\s+\| proved=\s*(\d+) \| empty=\s*(\d+) \| "
    r"max_depth=\s*(\d+) \| min_margin=\[([0-9.eE+-]+)"
)
expected = {
    (200, "AFFINE"): (9824, 64, 40),
    (200, "CONSTANT_CAP"): (3449, 44, 41),
    (256, "AFFINE"): (9824, 64, 40),
    (256, "CONSTANT_CAP"): (3449, 44, 41),
}
seen = {}
for m in pat.finditer(bx):
    prec, label, proved, empty, depth, margin = (
        int(m.group(1)), m.group(2), int(m.group(3)), int(m.group(4)),
        int(m.group(5)), float(m.group(6))
    )
    key = (prec, label)
    assert key not in seen, f"duplicate box summary {key}"
    seen[key] = (proved, empty, depth, margin)
assert set(seen) == set(expected), seen
for key, (proved, empty, depth) in expected.items():
    p, e, d, margin = seen[key]
    assert (p, e, d) == (proved, empty, depth), (key, seen[key])
    if key[1] == "AFFINE":
        assert margin > 1.0e-8, (key, margin)
    else:
        assert margin > 2.5e-7, (key, margin)
assert bx.splitlines()[-1] == "BOXES_5D PASS 200-bit and 256-bit"

mp = text("verify_mpmath.log")
assert "[FAIL]" not in mp
assert mp.splitlines()[-1].startswith("MPMATH_CROSSCHECK PASS CHECKS=")
assert mp.count("[PASS]") >= 29

ln = text("audit_v23_lean.log")
axiom_lines = [x for x in ln.splitlines() if "depends on axioms:" in x]
assert len(axiom_lines) == 10, len(axiom_lines)
for x in axiom_lines:
    assert x.endswith("depends on axioms: [propext, Classical.choice, Quot.sound]"), x
assert "error" not in ln.lower()
assert "sorry" not in ln.lower()

for src_name in ("AuditV23.lean", "verify_scalars_terminal.py", "verify_boxes_5d.py", "verify_mpmath.py"):
    src = pathlib.Path(src_name).read_text()
    assert "sorry" not in src, f"sorry found in {src_name}"
    assert "native_decide" not in src, f"native_decide found in {src_name}"
print("POSTRUN CHECKS PASS scalars+boxes+mpmath+Lean axioms+scope")
PY

echo "REPLAY PASS"
