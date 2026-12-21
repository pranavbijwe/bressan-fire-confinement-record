#!/usr/bin/env bash
# Portable local replay for Bressan V20 independent audit artifacts.
# No absolute paths; all outputs are written under ./replay_logs.
set -euo pipefail
cd "$(dirname "$0")"

PYTHON="${PYTHON:-python3}"
LEAN="${LEAN:-lean}"
LEAN_TOOLCHAIN="${LEAN_TOOLCHAIN-+leanprover/lean4:v4.37.0}"
LOG_DIR="${LOG_DIR:-replay_logs}"

unset PYTHONOPTIMIZE || true
export PYTHONDONTWRITEBYTECODE=1
mkdir -p "$LOG_DIR"

if [[ -n "$LEAN_TOOLCHAIN" ]]; then
  LEAN_CMD=("$LEAN" "$LEAN_TOOLCHAIN")
else
  LEAN_CMD=("$LEAN")
fi

# Pin and verify dependency versions; assertions must not be disabled.
"$PYTHON" - <<'PY'
import sys, flint
assert sys.flags.optimize == 0, "run Python with assertions enabled (no -O)"
assert sys.version.split()[0] == "3.15.2", f"expected Python 3.15.2, got {sys.version.split()[0]}"
assert flint.__version__ == "0.9.0", f"expected python-flint 0.9.0, got {flint.__version__}"
print("DEPENDENCY Python", sys.version.split()[0], "python-flint", flint.__version__, "assertions=on")
PY

LEAN_VER="$("${LEAN_CMD[@]}" --version)"
[[ "$LEAN_VER" == *"version 4.37.0"* ]] || { echo "expected Lean 4.37.0, got: $LEAN_VER" >&2; exit 1; }
echo "DEPENDENCY $LEAN_VER"

# Verify the five independent audit artifacts are byte-identical copies.
"$PYTHON" - <<'PY'
import hashlib, pathlib
expected = {
    "Audit.lean": "3d702d4fa4affd5556e761f17c8186ab42344e9394ccea5e962972e853b97b6e",
    "Check.lean": "f9a427a3d8793c4164eb49cec12e91e2ab080deffd0d7c9c2a6efb8146430e91",
    "boxes.py": "84add75385b4d949a698b82cee4d7fc5b7b6aaf35621012993561334ae2c147c",
    "referee.py": "33b841d284092bf0cfd6ce2c852905bc4aa5d3f8134f37b553c37d959922a960",
    "verify.py": "7be63fb254aa5a32c87dc4fcf7a5db32b4f5ee2aff527703c66c1bc4a4f6f6db",
}
for name, digest in expected.items():
    got = hashlib.sha256(pathlib.Path(name).read_bytes()).hexdigest()
    assert got == digest, f"hash mismatch for {name}: {got}"
print("ARTIFACT hashes verified: 5/5")
PY

"$PYTHON" verify.py | tee "$LOG_DIR/verify.log"
"$PYTHON" referee.py | tee "$LOG_DIR/referee.log"
"$PYTHON" boxes.py | tee "$LOG_DIR/boxes.log"
"${LEAN_CMD[@]}" Audit.lean | tee "$LOG_DIR/audit_lean.log"
"${LEAN_CMD[@]}" Check.lean | tee "$LOG_DIR/check_lean.log"

# Strict post-run checks for C0, coverage, coefficient, Lean axioms, and scope.
"$PYTHON" - "$LOG_DIR" <<'PY'
import pathlib, re, sys
log = pathlib.Path(sys.argv[1])
def text(name):
    return (log / name).read_text()
def num(line):
    m = re.search(r'\[([0-9.eE+-]+)', line)
    assert m, line
    return float(m.group(1))
def line_starting(body, prefix):
    hits = [ln for ln in body.splitlines() if ln.startswith(prefix)]
    assert len(hits) == 1, (prefix, hits)
    return hits[0]

v = text("verify.log")
assert v.splitlines()[-1] == "SCALARS PASS"
assert "4.5990639697678244" in line_starting(v, "D [")
assert "2.2656326100459677e-5" in line_starting(v, "log gap [")
assert "1.0361750000000000e-5" in line_starting(v, "forcing [")
assert "0.00010689079161738036" in line_starting(v, "clip gap [")

r = text("referee.log")
D = num(line_starting(r, "D ["))
gain = num(line_starting(r, "gain ["))
assert abs((D + gain) - 4.64270) < 1e-14, (D, gain)
assert "1.00113086913086913" in line_starting(r, "C [")
assert "0.0448278804576734761" in line_starting(r, "delta [")
assert "0.0173885502834207531" in line_starting(r, "C4 [")
assert "0.138464111448780916" in line_starting(r, "b [")
assert "2.43979690805590469" in line_starting(r, "slope [")
assert "0.0128197961365577917" in line_starting(r, "large V [")
assert "0.0370252756880600791" in line_starting(r, "pressure slack [")

b = text("boxes.log").splitlines()
assert len(b) == 2, b
assert b[0].startswith("True 9416 86 35 [")
assert b[1].startswith("False 2290 39 33 [")
m0 = float(b[0].split("[")[1].split()[0])
m1 = float(b[1].split("[")[1].split()[0])
assert m0 > 0 and m1 > 0

axiom = "depends on axioms: [propext, Classical.choice, Quot.sound]"
for name, n in (("audit_lean.log", 3), ("check_lean.log", 4)):
    body = text(name)
    assert body.count(axiom) == n, (name, body)
    assert "sorry" not in body

# Source-level confirmation of C0, coverage, coefficient, and non-optimized calls.
vsrc = pathlib.Path("verify.py").read_text()
rsrc = pathlib.Path("referee.py").read_text()
bsrc = pathlib.Path("boxes.py").read_text()
assert "map(R,'1.372 1.001 .875 .405 1.6602 .24 1.065 2.1651 .876 .1214 4.64270'" in vsrc
assert "a,A,k,t,lam,C0,G,J,L,M,U=vals('1.372 1.001 .405 .875 1.6602 4.64270 2.1651 .876 .1214 .24 1.065')" in rsrc
assert "C=(k*G/(A*t)).min(J/t)" in rsrc and "d=(1-k)/t" in rsrc
assert "('.164025','.2201')" in bsrc and "('.2201','.24')" in bsrc
assert "('1','1.065'),('0','.76'),('0',r),('0','3')" in bsrc and "if sl>mr or ql*hl>sr" in bsrc
for src in (vsrc, rsrc, bsrc):
    assert "assert " in src
print("CHECKS PASS C0=4.64270 coverage=9416+2290 leaves C=1.00113086913086913 scope=scalar+boxes+Lean")
PY

echo "REPLAY PASS"
