import Std

set_option maxRecDepth 8000
set_option maxHeartbeats 8000000
set_option linter.unusedVariables false

namespace AuditV28

/-!
# AuditV28 — Lean 4.37.0 exact algebra for the 100%-unconditional
# V28 certificate at lambda = 833/500 = 1.6660.

This file formalizes selected exact rational identities and algebraic
implications used in the certificate:
1. rational parameter bounds and positivity (`eta > 0`, `C0 > C0req`,
   `qcut > 0`, `hcut > 0`, `L = GM*dm1 + GV*dm2`, `cap = C0 + L`);
2. Lemma A3 perimeter-weight identity and three-isoperimetric monotonicity;
3. monotonicity, four-region tiling, fixed-origin affinity and clamp
   inactivity of the clamped target;
4. quadratic completion in the one-time integral envelope;
5. exact two-time log coefficients, Abel summation, upward-jump
   nonpositivity, and the five-line BV contradiction (with the composite
   jump continuity and upward jump following from w(-Delta^+)-w(-Delta^-)=A/k);
6. direct-cap sufficiency, B4 perimeter weights, and Y_* = y + 4r.

All theorems are checked by Lean's kernel with no admitted steps and no
untrusted evaluator; every theorem depends only on the standard axioms.
-/

-- Exact V28 parameters for lambda = 1.6660 = 833/500
def lam    : Rat := 833 / 500
def alpha  : Rat := 129 / 100
def A      : Rat := 23 / 20
def k      : Rat := 163 / 400
def t      : Rat := 1741 / 2000
def GM     : Rat := 39 / 20
def GV     : Rat := 9 / 5
def C0     : Rat := 4696893 / 1000000
def b2     : Rat := 117090899541 / 500000000000
def b3     : Rat := 374658100449 / 1000000000000
def Mg     : Rat := 109 / 200
def Ug     : Rat := 687 / 500
def Delta  : Rat := 76441 / 1000000
def cpress : Rat := 137 / 50
def f0     : Rat := 1 / 500
def qmax   : Rat := 77 / 100
def hmax   : Rat := 3
def CY     : Rat := 4

def m0    : Rat := k * k
def c     : Rat := alpha - A
def d     : Rat := (1 - k) / t
def dm1   : Rat := m0 * b3
def dm2   : Rat := b2
def Mb    : Rat := m0 + dm1
def Ub    : Rat := 1 + dm2
def L     : Rat := GM * dm1 + GV * dm2
def cap   : Rat := C0 + L
def C0req : Rat := (lam * (1 + (alpha - 1) * k) + 2 * t * t * (1 + A * k)) / t
def eta   : Rat := t * C0 - lam * (1 + (alpha - 1) * k) - 2 * t * t * (1 + A * k)

def w1 : Rat := (alpha + A - 1) / 2
def w2 : Rat := (alpha + 1 - A) / 2
def w3 : Rat := (A + 1 - alpha) / 2

def qcut : Rat := 2 * qmax * (alpha + A + 1) - cap
def hcut : Rat := 6 * A - cap

def sqrtPiLo : Rat := 177245385 / 100000000
def sqrtPiHi : Rat := 1773 / 1000

-- Rational lower proxies for sqrt(Mg) and sqrt(1 - Mb)
def sqrtMgLo : Rat := 738 / 1000
def sqrtNMbLo : Rat := 878 / 1000

def targetCl (m V : Rat) : Rat :=
  C0 + GM * (min m Mb - m0) + GV * (min V Ub - 1)

theorem v28_rational_bounds :
    0 < k ∧ k < 1 ∧ 0 < t ∧ t < 1 ∧ 1 < A ∧ A < alpha ∧ alpha < A + 1 ∧
    0 < c ∧ c < 1 ∧ m0 < Mb ∧ Mb < Mg ∧ Mg < 1 ∧ 1 < Ub ∧ Ub < Ug ∧
    -- exact identities
    dm1 = (26569 / 160000) * (374658100449 / 1000000000000) ∧
    L = GM * dm1 + GV * dm2 ∧ cap = C0 + L ∧
    eta = 16447 / 3200000000 ∧
    C0 - C0req = 16447 / 2785600000 ∧
    qcut = 185157885525330241 / 3200000000000000000 ∧
    hcut = 5312837885525330241 / 3200000000000000000 ∧
    -- positivity requirements
    0 < eta ∧ C0req < C0 ∧ 0 < qcut ∧ 0 < hcut ∧
    -- 2*lam > pi and sqrt(pi) enclosure
    2 * lam > 31415926535 / 10000000000 ∧
    sqrtPiLo ^ 2 < 31415926535 / 10000000000 ∧
    31415926536 / 10000000000 < sqrtPiHi ^ 2 ∧
    -- Lemma A3 rational floor comparison and square proxies
    w1 = 18 / 25 ∧ w2 = 57 / 100 ∧ w3 = 43 / 100 ∧
    sqrtMgLo ^ 2 < Mg ∧ sqrtNMbLo ^ 2 < 1 - Mb ∧
    2 * sqrtPiLo * (w1 * sqrtMgLo + w2 * 1 + w3 * sqrtNMbLo) > cap := by
  decide +kernel

-- ---------------------------------------------------------------------------
-- Lemma A3: perimeter-weight identity, volume excess, and monotonicity
-- ---------------------------------------------------------------------------
theorem v28_lemma_a3_identity (L10 L12 L20 V m : Rat)
    (hV : 1 ≤ V) (hm : m ≤ Mb) :
    alpha * L10 + A * L12 + L20
      = w1 * (L10 + L12) + w2 * (L10 + L20) + w3 * (L12 + L20)
    ∧ 1 - Mb ≤ V - m := by
  constructor
  · simp only [w1, w2, w3, alpha, A]
    grind
  · grind

theorem v28_A3_monotone
    (s w1v w2v w3v x v y s' w1' w2' w3' x' v' y' : Rat)
    (hs : 0 ≤ s) (hs' : s ≤ s')
    (hw1 : 0 ≤ w1v) (hw2 : 0 ≤ w2v) (hw3 : 0 ≤ w3v)
    (hw1' : w1v ≤ w1') (hw2' : w2v ≤ w2') (hw3' : w3v ≤ w3')
    (hx : 0 ≤ x) (hx' : x ≤ x') (hv : 0 ≤ v) (hv' : v ≤ v')
    (hy : 0 ≤ y) (hy' : y ≤ y') :
    2 * s * (w1v * x + w2v * v + w3v * y)
      ≤ 2 * s' * (w1' * x' + w2' * v' + w3' * y') := by
  have hinner : w1v * x + w2v * v + w3v * y ≤ w1' * x' + w2' * v' + w3' * y' := by
    have a1 : w1v * x ≤ w1' * x' := by
      have h1 : w1v * x ≤ w1v * x' := Rat.mul_le_mul_of_nonneg_left hx' hw1
      have h2 : w1v * x' ≤ w1' * x' := by
        have : (w1' - w1v) * x' ≥ 0 := Rat.mul_nonneg (by grind) (by grind)
        grind
      grind
    have a2 : w2v * v ≤ w2' * v' := by
      have h1 : w2v * v ≤ w2v * v' := Rat.mul_le_mul_of_nonneg_left hv' hw2
      have h2 : w2v * v' ≤ w2' * v' := by
        have : (w2' - w2v) * v' ≥ 0 := Rat.mul_nonneg (by grind) (by grind)
        grind
      grind
    have a3 : w3v * y ≤ w3' * y' := by
      have h1 : w3v * y ≤ w3v * y' := Rat.mul_le_mul_of_nonneg_left hy' hw3
      have h2 : w3v * y' ≤ w3' * y' := by
        have : (w3' - w3v) * y' ≥ 0 := Rat.mul_nonneg (by grind) (by grind)
        grind
      grind
    grind
  have hinner_nn : 0 ≤ w1v * x + w2v * v + w3v * y := by
    have a1 : 0 ≤ w1v * x := Rat.mul_nonneg hw1 hx
    have a2 : 0 ≤ w2v * v := Rat.mul_nonneg hw2 hv
    have a3 : 0 ≤ w3v * y := Rat.mul_nonneg hw3 hy
    grind
  have hleft : 2 * s * (w1v * x + w2v * v + w3v * y)
      = (2 * s) * (w1v * x + w2v * v + w3v * y) := by grind
  have hright : 2 * s' * (w1' * x' + w2' * v' + w3' * y')
      = (2 * s') * (w1' * x' + w2' * v' + w3' * y') := by grind
  rw [hleft, hright]
  have h2s : 0 ≤ 2 * s := by grind
  have h2ss : 2 * s ≤ 2 * s' := by grind
  have b1 : (2 * s) * (w1v * x + w2v * v + w3v * y)
      ≤ (2 * s) * (w1' * x' + w2' * v' + w3' * y') :=
    Rat.mul_le_mul_of_nonneg_left hinner h2s
  have b2 : (2 * s) * (w1' * x' + w2' * v' + w3' * y')
      ≤ (2 * s') * (w1' * x' + w2' * v' + w3' * y') :=
    Rat.mul_le_mul_of_nonneg_right h2ss (by grind)
  grind

-- ---------------------------------------------------------------------------
-- Clamped target: monotonicity, tiling, fixed-origin affinity, clamp inactivity
-- ---------------------------------------------------------------------------
theorem v28_clamped_target_monotone_and_cover
    (m1 m2 V1 V2 : Rat) (hm12 : m1 ≤ m2) (hV12 : V1 ≤ V2) :
    targetCl m1 V1 ≤ targetCl m2 V2 ∧
    (∀ m V : Rat, (m0 ≤ m → m ≤ Mg → 1 ≤ V → V ≤ Ug) →
      (m ≤ Mb ∧ V ≤ Ub) ∨ (Mb ≤ m ∧ V ≤ Ub) ∨
      (m ≤ Mb ∧ Ub ≤ V) ∨ (Mb ≤ m ∧ Ub ≤ V)) ∧
    (∀ m V : Rat, m0 ≤ m → m ≤ Mb → 1 ≤ V → V ≤ Ub →
      targetCl m V = targetCl m0 1 + GM * (m - m0) + GV * (V - 1)) ∧
    (∀ m V : Rat, Mb ≤ m → 1 ≤ V → V ≤ Ub →
      targetCl m V = targetCl Mb 1 + 0 * (m - Mb) + GV * (V - 1)) ∧
    (∀ m V : Rat, m0 ≤ m → m ≤ Mb → Ub ≤ V →
      targetCl m V = targetCl m0 Ub + GM * (m - m0) + 0 * (V - Ub)) ∧
    (∀ m V : Rat, Mb ≤ m → Ub ≤ V →
      targetCl m V = targetCl Mb Ub + 0 * (m - Mb) + 0 * (V - Ub)) ∧
    (∀ m V : Rat, m0 ≤ m → m ≤ Mb → 1 ≤ V → V ≤ Ub →
      targetCl m V = C0 + GM * (m - m0) + GV * (V - 1)) := by
  have hGM : (0 : Rat) ≤ GM := by decide +kernel
  have hGV : (0 : Rat) ≤ GV := by decide +kernel
  have hm0Mb : m0 ≤ Mb := by decide +kernel
  have hUb1 : (1 : Rat) ≤ Ub := by decide +kernel
  have hminm : min m1 Mb ≤ min m2 Mb := by
    rw [Rat.min_def, Rat.min_def]
    split <;> split <;> grind
  have hminV : min V1 Ub ≤ min V2 Ub := by
    rw [Rat.min_def, Rat.min_def]
    split <;> split <;> grind
  have hmono : targetCl m1 V1 ≤ targetCl m2 V2 := by
    have h1 : GM * (min m1 Mb - m0) ≤ GM * (min m2 Mb - m0) :=
      Rat.mul_le_mul_of_nonneg_left (by grind) hGM
    have h2 : GV * (min V1 Ub - 1) ≤ GV * (min V2 Ub - 1) :=
      Rat.mul_le_mul_of_nonneg_left (by grind) hGV
    simp only [targetCl]
    grind
  refine ⟨hmono, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro m V _
    by_cases hm : m ≤ Mb <;> by_cases hV : V ≤ Ub
    · exact Or.inl ⟨hm, hV⟩
    · exact Or.inr (Or.inr (Or.inl ⟨hm, by grind⟩))
    · exact Or.inr (Or.inl ⟨by grind, hV⟩)
    · exact Or.inr (Or.inr (Or.inr ⟨by grind, by grind⟩))
  · intro m V hm hmb hV hVb
    have h1 : min m Mb = m := by rw [Rat.min_def]; simp [hmb]
    have h2 : min V Ub = V := by rw [Rat.min_def]; simp [hVb]
    have h3 : min m0 Mb = m0 := by rw [Rat.min_def]; simp [hm0Mb]
    have h4 : min (1 : Rat) Ub = 1 := by rw [Rat.min_def]; simp [hUb1]
    simp only [targetCl, h1, h2, h3, h4]
    grind
  · intro m V hmb hV hVb
    have h1 : min m Mb = Mb := by rw [Rat.min_def]; split <;> grind
    have h2 : min V Ub = V := by rw [Rat.min_def]; simp [hVb]
    have h3 : min Mb Mb = Mb := by rw [Rat.min_def]; simp
    have h4 : min (1 : Rat) Ub = 1 := by rw [Rat.min_def]; simp [hUb1]
    simp only [targetCl, h1, h2, h3, h4]
    grind
  · intro m V hm hmb hVb
    have h1 : min m Mb = m := by rw [Rat.min_def]; simp [hmb]
    have h2 : min V Ub = Ub := by rw [Rat.min_def]; split <;> grind
    have h3 : min m0 Mb = m0 := by rw [Rat.min_def]; simp [hm0Mb]
    have h4 : min Ub Ub = Ub := by rw [Rat.min_def]; simp
    simp only [targetCl, h1, h2, h3, h4]
    grind
  · intro m V hmb hVb
    have h1 : min m Mb = Mb := by rw [Rat.min_def]; split <;> grind
    have h2 : min V Ub = Ub := by rw [Rat.min_def]; split <;> grind
    have h3 : min Mb Mb = Mb := by rw [Rat.min_def]; simp
    have h4 : min Ub Ub = Ub := by rw [Rat.min_def]; simp
    simp only [targetCl, h1, h2, h3, h4]
    grind
  · intro m V hm hmb hV hVb
    have h1 : min m Mb = m := by rw [Rat.min_def]; simp [hmb]
    have h2 : min V Ub = V := by rw [Rat.min_def]; simp [hVb]
    simp only [targetCl, h1, h2]

-- ---------------------------------------------------------------------------
-- Envelope quadratic completion
-- ---------------------------------------------------------------------------
theorem v28_envelope_algebra (x u j lam_v : Rat) (h : u * u + j * j = lam_v / 2) :
    (x - u) * (x - u) + j * j = x * x - 2 * u * x + lam_v / 2 ∧ (x - u) + u = x := by
  grind

-- ---------------------------------------------------------------------------
-- Two-time log coefficients and dual jump algebra
-- ---------------------------------------------------------------------------
theorem v28_log_coeff_identity (Bk B r A_v k_v t_v GM_v GV_v : Rat)
    (hA : A_v ≠ 0) (hk : k_v ≠ 0) (ht : t_v ≠ 0) (hr : r ≠ 0) :
    let W := (A_v / k_v) * Bk + B
    let C_v := k_v * GM_v / (A_v * t_v)
    let D_v := GV_v / t_v
    (C_v * W + (D_v - C_v) * B) / r
      = (GM_v / (t_v * r)) * Bk + (GV_v / (t_v * r)) * B := by
  intro W C_v D_v
  simp only [W, C_v, D_v]
  have h1 : k_v * GM_v / (A_v * t_v) * (A_v / k_v * Bk) = (GM_v / t_v) * Bk := by
    have hmul : (A_v * t_v) ≠ 0 := by
      intro h; cases (Rat.mul_eq_zero.mp h) with
      | inl ha => exact hA ha
      | inr htv => exact ht htv
    have h_eq : (k_v * GM_v) * (A_v * Bk) * t_v = GM_v * Bk * ((A_v * t_v) * k_v) := by grind
    grind
  grind

theorem v28_dual_jump_identity (wL wR : Rat) (hj : wR - wL = A / k) :
    (wR + (A / k) * 0) - (wL + (A / k) * 1) = 0 ∧
    (A / k) * (wR - wL) = (A / k) * (A / k) ∧
    0 ≤ (A / k) * (wR - wL) := by
  have hge : (0 : Rat) ≤ A / k := by decide +kernel
  have hsq : 0 ≤ (A / k) * (A / k) := Rat.mul_nonneg hge hge
  constructor
  · grind
  constructor
  · rw [hj]
  · rw [hj]; exact hsq

-- ---------------------------------------------------------------------------
-- Discrete Stieltjes sums and the V28-dual BV integration-by-parts core
-- ---------------------------------------------------------------------------
def isum : Nat → (Nat → Rat) → Rat
  | 0, _ => 0
  | n + 1, f => isum n f + f n

theorem isum_congr {n : Nat} {f g : Nat → Rat}
    (h : ∀ i, i < n → f i = g i) : isum n f = isum n g := by
  induction n with
  | zero => simp [isum]
  | succ n ih =>
    simp only [isum]
    rw [ih (fun i hi => h i (Nat.lt_succ_of_lt hi))]
    rw [h n (Nat.lt_succ_self n)]

theorem isum_zero (n : Nat) : isum n (fun _ => 0) = 0 := by
  induction n with
  | zero => simp [isum]
  | succ n ih => simp [isum, ih]; grind

theorem isum_neg (n : Nat) (f : Nat → Rat) :
    isum n (fun i => - f i) = - isum n f := by
  induction n with
  | zero => simp [isum]
  | succ n ih =>
    simp only [isum, ih]
    grind

theorem isum_add {n : Nat} (f g : Nat → Rat) :
    isum n (fun i => f i + g i) = isum n f + isum n g := by
  induction n with
  | zero => simp [isum]; grind
  | succ n ih =>
    simp only [isum, ih]
    grind

theorem isum_nonneg {n : Nat} {f : Nat → Rat}
    (h : ∀ i, i < n → 0 ≤ f i) : 0 ≤ isum n f := by
  induction n with
  | zero => simp [isum]
  | succ n ih =>
    have h1 : 0 ≤ isum n f := ih (fun i hi => h i (Nat.lt_succ_of_lt hi))
    have h2 : 0 ≤ f n := h n (Nat.lt_succ_self n)
    simp only [isum]
    grind

theorem isum_le {n : Nat} {f g : Nat → Rat}
    (h : ∀ i, i < n → f i ≤ g i) : isum n f ≤ isum n g := by
  have hsub : 0 ≤ isum n (fun i => g i - f i) := by
    apply isum_nonneg
    intro i hi
    have := h i hi
    grind
  have hg : isum n g = isum n (fun i => (g i - f i) + f i) := by
    apply isum_congr
    intro i hi
    grind
  rw [hg, isum_add]
  grind

theorem rat_mul_nonneg' {a b : Rat} (ha : 0 ≤ a) (hb : 0 ≤ b) : 0 ≤ a * b :=
  Rat.mul_nonneg ha hb

/-- Discrete Abel summation by parts. -/
theorem abel_sum (B Phi : Nat → Rat) (N : Nat) :
    isum N (fun j => Phi j * (B (j + 1) - B j))
      = Phi N * B N - Phi 0 * B 0
        - isum N (fun j => B (j + 1) * (Phi (j + 1) - Phi j)) := by
  induction N with
  | zero => simp [isum]; grind
  | succ n ih =>
    simp only [isum]
    rw [ih]
    grind

/-- Singular part sign: dB_sing >= 0 helps since Phi >= 0. -/
theorem v28_singular_helps (N : Nat) (Phi dBa dBs B : Nat → Rat)
    (hPhi : ∀ j, j < N → 0 ≤ Phi j)
    (hBs : ∀ j, j < N → 0 ≤ dBs j)
    (hinc : ∀ j, j < N → B (j + 1) - B j = dBa j + dBs j) :
    isum N (fun j => Phi j * dBa j)
      ≤ isum N (fun j => Phi j * (B (j + 1) - B j)) := by
  apply isum_le
  intro j hj
  have hprod : 0 ≤ Phi j * dBs j :=
    rat_mul_nonneg' (hPhi j hj) (hBs j hj)
  have hincj := hinc j hj
  rw [hincj]
  have hdist : Phi j * (dBa j + dBs j) = Phi j * dBa j + Phi j * dBs j := by
    grind
  rw [hdist]
  grind

/-- Pointwise dual inequality transfers to weighted Stieltjes sum. -/
theorem v28_pointwise_dual_sum (N : Nat) (B Phi R : Nat → Rat)
    (hB : ∀ j, j ≤ N → 0 ≤ B j)
    (hdual : ∀ j, j < N → - (Phi (j + 1) - Phi j) ≤ R j) :
    isum N (fun j => - (B (j + 1) * (Phi (j + 1) - Phi j)))
      ≤ isum N (fun j => B (j + 1) * R j) := by
  apply isum_le
  intro j hj
  have hBp : 0 ≤ B (j + 1) := hB (j + 1) (Nat.succ_le_of_lt hj)
  have hm := Rat.mul_le_mul_of_nonneg_left (hdual j hj) hBp
  have hleft : B (j + 1) * (-(Phi (j + 1) - Phi j))
      = - (B (j + 1) * (Phi (j + 1) - Phi j)) := by grind
  rw [hleft] at hm
  exact hm

/-- Upward-jump sign: an upward jump `J = Phi^+ - Phi^- >= 0` of Phi produces
a nonpositive atom `-J*B <= 0` in `-dPhi`, so it helps. -/
theorem v28_upward_jump_atom_nonpositive (Bval J : Rat)
    (hB : 0 ≤ Bval) (hJ : 0 ≤ J) : -(J * Bval) ≤ 0 := by
  have h : 0 ≤ J * Bval := rat_mul_nonneg' hJ hB
  grind

/-- Downward-jump obstruction: a downward jump gives a positive atom that an
absolutely continuous density cannot dominate. -/
theorem v28_downward_jump_atom_positive (Bval J : Rat)
    (hB : 0 < Bval) (hJ : J < 0) : 0 < -(J * Bval) := by
  have hpos : 0 < -J := by grind
  have hprod : 0 < (-J) * Bval := Rat.mul_pos hpos hB
  grind

/-- The five-line BV integration-by-parts dual-multiplier contradiction
(in discrete Stieltjes-sum form).  The two-time composite weight
`Phi(u) = w(u) + (A/k) w(u + Delta)` has jump cancelation at `u = -Delta`
and a single upward jump `(A/k)^2` at `u = -2Delta` when
`w(-Delta^+) - w(-Delta^-) = A/k`; see `v28_dual_jump_identity`. -/
theorem v28_dual_weight_algebra_and_bv_contradiction
    (N : Nat) (B dBa dBs Phi R : Nat → Rat) (eta I : Rat)
    (hB : ∀ j, j ≤ N → 0 ≤ B j)
    (hPhi : ∀ j, j ≤ N → 0 ≤ Phi j)
    (hBs : ∀ j, j < N → 0 ≤ dBs j)
    (hinc : ∀ j, j < N → B (j + 1) - B j = dBa j + dBs j)
    (hBN : B N = 0)
    (hPhi0 : Phi 0 = 0)
    (hdual : ∀ j, j < N → - (Phi (j + 1) - Phi j) ≤ R j)
    (hdelay : eta * I + isum N (fun j => B (j + 1) * R j)
                ≤ isum N (fun j => Phi j * dBa j))
    (heta : 0 < eta) (hI : 0 < I) : False := by
  have hsing := v28_singular_helps N Phi dBa dBs B
    (fun j hj => hPhi j (Nat.le_of_lt hj)) hBs hinc
  have habel := abel_sum B Phi N
  have habel2 : isum N (fun j => Phi j * (B (j + 1) - B j))
      = isum N (fun j => - (B (j + 1) * (Phi (j + 1) - Phi j))) := by
    rw [habel, hBN, hPhi0]
    have hneg := isum_neg N (fun j => B (j + 1) * (Phi (j + 1) - Phi j))
    grind
  have hdual_sum := v28_pointwise_dual_sum N B Phi R hB hdual
  have hchain : isum N (fun j => Phi j * dBa j)
      ≤ isum N (fun j => B (j + 1) * R j) := by
    grind
  have hprod : 0 < eta * I := Rat.mul_pos heta hI
  grind

-- ---------------------------------------------------------------------------
-- Direct cap, B4 perimeter weights, and Y_* = y + 4r
-- ---------------------------------------------------------------------------
theorem v28_direct_cap_and_b4_weights
    (Gv Dstar S_v p x y m V r P : Rat)
    (hcap : Gv ≥ Dstar + S_v) (hS : Dstar + S_v ≥ cap)
    (hr : 0 ≤ r) (hy : 0 ≤ y) (hP : 4 * P ≤ 8 * y) :
    Gv ≥ targetCl m V ∧
    ((2 * A - 1) / 2) * p + (1 / 2) * (x + y) + (1 / 2) * (p - x + y) = A * p + y ∧
    (y + CY * r) * (y + CY * r) - y * y = 8 * y * r + 16 * r * r ∧
    4 * P * r ≤ (y + CY * r) * (y + CY * r) - y * y := by
  have hGM : (0 : Rat) ≤ GM := by decide +kernel
  have hGV : (0 : Rat) ≤ GV := by decide +kernel
  have hMb : Mb - m0 = dm1 := by simp [Mb]; grind
  have hUb : Ub - 1 = dm2 := by simp [Ub]; grind
  have hcapdef : cap = C0 + GM * (Mb - m0) + GV * (Ub - 1) := by
    rw [cap, L, hMb, hUb, Rat.add_assoc]
  have hminm : min m Mb ≤ Mb := by rw [Rat.min_def]; split <;> grind
  have hminV : min V Ub ≤ Ub := by rw [Rat.min_def]; split <;> grind
  have hle : targetCl m V ≤ cap := by
    have h1 : GM * (min m Mb - m0) ≤ GM * (Mb - m0) :=
      Rat.mul_le_mul_of_nonneg_left (by grind) hGM
    have h2 : GV * (min V Ub - 1) ≤ GV * (Ub - 1) :=
      Rat.mul_le_mul_of_nonneg_left (by grind) hGV
    rw [hcapdef]
    simp only [targetCl]
    have hsum : GM * (min m Mb - m0) + GV * (min V Ub - 1)
        ≤ GM * (Mb - m0) + GV * (Ub - 1) := by
      have ha : GM * (min m Mb - m0) + GV * (min V Ub - 1)
          ≤ GM * (Mb - m0) + GV * (min V Ub - 1) :=
        (Rat.add_le_add_right).mpr h1
      have hb : GM * (Mb - m0) + GV * (min V Ub - 1)
          ≤ GM * (Mb - m0) + GV * (Ub - 1) :=
        (Rat.add_le_add_left).mpr h2
      exact Rat.le_trans ha hb
    have hsum' : C0 + GM * (min m Mb - m0) + GV * (min V Ub - 1)
        ≤ C0 + GM * (Mb - m0) + GV * (Ub - 1) := by
      rw [Rat.add_assoc, Rat.add_assoc]
      exact (Rat.add_le_add_left).mpr hsum
    exact hsum'
  have hG : Gv ≥ targetCl m V :=
    Rat.le_trans hle (Rat.le_trans hS hcap)
  have hb4 : ((2 * A - 1) / 2) * p + (1 / 2) * (x + y) + (1 / 2) * (p - x + y) = A * p + y := by
    grind
  have hCY : CY = 4 := rfl
  have hexp : (y + CY * r) * (y + CY * r) - y * y = 8 * y * r + 16 * r * r := by
    rw [hCY]; grind
  have hY : 4 * P * r ≤ (y + CY * r) * (y + CY * r) - y * y := by
    rw [hexp]
    have h1 : 4 * P * r ≤ 8 * y * r :=
      Rat.mul_le_mul_of_nonneg_right hP hr
    have h2 : 0 ≤ 16 * r * r := Rat.mul_nonneg (by grind) (by grind)
    grind
  exact ⟨hG, hb4, hexp, hY⟩

-- ---------------------------------------------------------------------------
-- Axiom audit: every theorem must depend only on standard Lean axioms
-- ---------------------------------------------------------------------------
#print axioms v28_rational_bounds
#print axioms v28_lemma_a3_identity
#print axioms v28_A3_monotone
#print axioms v28_clamped_target_monotone_and_cover
#print axioms v28_envelope_algebra
#print axioms v28_log_coeff_identity
#print axioms v28_dual_jump_identity
#print axioms isum_congr
#print axioms isum_zero
#print axioms isum_neg
#print axioms isum_add
#print axioms isum_nonneg
#print axioms isum_le
#print axioms abel_sum
#print axioms v28_singular_helps
#print axioms v28_pointwise_dual_sum
#print axioms v28_upward_jump_atom_nonpositive
#print axioms v28_downward_jump_atom_positive
#print axioms v28_dual_weight_algebra_and_bv_contradiction
#print axioms v28_direct_cap_and_b4_weights

end AuditV28
