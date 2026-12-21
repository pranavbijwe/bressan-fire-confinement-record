#!/usr/bin/env bash
# Portable local replay for Bressan V21 1.6605 candidate audit artifacts.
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
    "Audit.lean": "e9393c84df8b3c48b1b69b7c4da53c75721eea4671d034544aa3863663ab6978",
    "Check.lean": "801740c7ec5567e07ad8a494ba4d203f8bb5d539f83579ce724b307c3035b4a8",
    "boxes.py": "c67c0e6cc143cbb4a7a132de40a8862718dcf88626fb91476e7ccce22d51b530",
    "referee.py": "217a29d9f330c3ad5ac81fe570166c854ebe50457914ec05aadf002eb5e842dd",
    "verify.py": "d4445a5722e58348bcbe596d8afafabd71a0aa34d8026a16ca0118a836435a82",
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

# Strict post-run checks for C0, coverage, coefficients, Lean axioms, and scope.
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
assert "4.5984550092869397862243739478" in line_starting(v, "D [")
assert "2.1369451673357003e-5" in line_starting(v, "log gap [")
assert "1.3304375000000000e-5" in line_starting(v, "forcing [")
assert "0.00012217586085468882" in line_starting(v, "clip gap [")
assert "1.3153844585051714e-6" in line_starting(v, "chord [")
assert "0.012502835655673079" in line_starting(v, "vertical [")
assert "0.037244029989813859" in line_starting(v, "pressure [")
assert "0.013412646735836227" in v and "0.14672957111540323" in v
assert "0.087848906249275760" in v
assert "0.29289037523913706" in v and "0.21303220787608892" in v

r = text("referee.log")
D = num(line_starting(r, "D ["))
gain = num(line_starting(r, "gain ["))
assert abs((D + gain) - 4.64246) < 1e-14, (D, gain)
assert "1.00013427228705701" in line_starting(r, "C [")
assert "0.0449778804576734761" in line_starting(r, "delta [")
assert "0.0174467346659051281" in line_starting(r, "C4 [")
assert "0.138927430626606596" in line_starting(r, "b [")
assert "1.33043750000000000e-5" in line_starting(r, "eta [")
assert "2.13694516733570034e-5" in line_starting(r, "log [")
assert "0.000122175860854688825" in line_starting(r, "clip [")
assert "4.78373914047327402" in line_starting(r, "g [")
assert "2.43875131538445851" in line_starting(r, "slope [")
assert "0.0125028356556730794" in line_starting(r, "large V [")
assert "0.0372440299898138591" in line_starting(r, "pressure slack [")
assert "0.292890375239137064" in line_starting(r, "detached [")
assert "0.213383576492038927" in line_starting(r, "enclosing [")
assert "0.361432" in line_starting(r, "q [")
assert "1.23644" in line_starting(r, "h [")

b = text("boxes.log").splitlines()
assert len(b) == 2, b
assert b[0].startswith("True 11867 90 42 [")
assert b[1].startswith("False 2565 39 35 [")
m0 = float(b[0].split("[")[1].split()[0])
m1 = float(b[1].split("[")[1].split()[0])
assert m0 > 2.74e-9 and m1 > 5.75e-8, (m0, m1)

axiom = "depends on axioms: [propext, Classical.choice, Quot.sound]"
for name, n in (("audit_lean.log", 3), ("check_lean.log", 4)):
    body = text(name)
    assert body.count(axiom) == n, (name, body)
    assert "sorry" not in body

# Source-level confirmation of V21 parameters, split, coverage, and coefficients.
vsrc = pathlib.Path("verify.py").read_text()
rsrc = pathlib.Path("referee.py").read_text()
bsrc = pathlib.Path("boxes.py").read_text()
audsrc = pathlib.Path("Audit.lean").read_text()
chksrc = pathlib.Path("Check.lean").read_text()
assert "map(R,'1.372 1.0001 .875 .405 1.6605 .24 1.065 2.1610 .8752 .1217 4.64246'" in vsrc
assert "a,A,k,t,lam,C0,G,J,L,M,U=vals('1.372 1.0001 .405 .875 1.6605 4.64246 2.1610 .8752 .1217 .24 1.065')" in rsrc
assert "C=(k*G/(A*t)).min(J/t)" in rsrc and "d=(1-k)/t" in rsrc
assert "('.164025','.2204')" in bsrc and "('.2204','.24')" in bsrc
assert "('1','1.065'),('0','.76'),('0',r),('0','3')" in bsrc and "if sl>mr or ql*hl>sr" in bsrc
for src in (vsrc, rsrc, bsrc):
    assert "assert " in src
for stale in ("1.6602", "2.1651", "4.64270", ".1214", ".2201", "2.43979",
              ".00001036", ".00002265", ".0001068", "464270", "21651",
              "16602", "1036/100000000", "1068/10000000", "876/1000",
              "607/5000", "8301/5000", "1001/1000"):
    for src in (vsrc, rsrc, bsrc, audsrc, chksrc):
        assert stale not in src, (stale, src[:30])
print("CHECKS PASS C0=4.64246 coverage=11867+2565 leaves C=1.00013427228705701 scope=scalar+boxes+Lean")
PY

echo "REPLAY PASS"
