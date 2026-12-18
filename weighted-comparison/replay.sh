#!/bin/sh
# Portable replay: requires python-flint 0.9.0 and Lean 4.37.0.
set -eu

SCRIPT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
cd "$SCRIPT_DIR"

PYTHON=${PYTHON:-python3}
LEAN=${LEAN:-lean}

export OMP_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1
export MKL_NUM_THREADS=1
unset PYTHONOPTIMIZE

command -v "$PYTHON" >/dev/null 2>&1 || {
  echo "Python executable not found: $PYTHON" >&2
  exit 1
}
command -v "$LEAN" >/dev/null 2>&1 || {
  echo "Lean executable not found: $LEAN" >&2
  exit 1
}

"$PYTHON" -B -c 'import sys, flint
assert sys.flags.optimize == 0, "assertions required; do not use -O"
assert flint.__version__ == "0.9.0", "python-flint 0.9.0 required (found %s)" % flint.__version__
print("Python", sys.version.split()[0], "| python-flint", flint.__version__)'

lean_version=$("$LEAN" --version)
case "$lean_version" in
  *"version 4.37.0,"*|*"version 4.37.0)"*|*"version 4.37.0 "*) ;;
  *)
    echo "Lean 4.37.0 required (found: $lean_version)" >&2
    exit 1
    ;;
esac
printf '%s\n' "$lean_version"

if command -v sha256sum >/dev/null 2>&1; then
  sha256sum -c SHA256SUMS
else
  shasum -a 256 -c SHA256SUMS
fi

echo "== exact rational and polynomial check =="
"$PYTHON" -B check_constants.py
echo "== interval verifier 1: 180-bit Arb, 8 slabs =="
"$PYTHON" -B referee32/arb32.py 8
echo "== interval verifier 2: 160-bit Arb, 8 slabs, direct arc energy =="
"$PYTHON" -B referee32b/verify.py 8
echo "== Lean 4.37.0: Check32.lean =="
"$LEAN" referee32/Check32.lean
echo "== Lean 4.37.0: Arithmetic.lean =="
"$LEAN" referee32b/Arithmetic.lean
echo "== replay PASS =="
