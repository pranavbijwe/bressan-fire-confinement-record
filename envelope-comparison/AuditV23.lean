import Std

set_option maxRecDepth 8000
set_option maxHeartbeats 8000000

namespace AuditV23

-- Exact V23 parameters for Lambda = 1.6616
def lam   : Rat := 16616 / 10000
def alpha : Rat := 134 / 100
def A     : Rat := 10001 / 10000
def k     : Rat := 405 / 1000
def t     : Rat := 875 / 1000
def GM    : Rat := 2161 / 1000
def GV    : Rat := 144 / 100
def L     : Rat := 60 / 1000
def C0    : Rat := 4619295 / 1000000
def M     : Rat := 24 / 100
def U     : Rat := 1065 / 1000
def bmax  : Rat := 1081 / 10000

def m0    : Rat := k * k
def c     : Rat := alpha - A
def d     : Rat := (1 - k) / t
def cap   : Rat := C0 + L
def split : Rat := m0 + L / GM
def C     : Rat := k * GM / (A * t)
def D     : Rat := GV / t
def bmin  : Rat := L / (C * t)
def eta   : Rat := t * C0 - lam * (1 + (alpha - 1) * k) - 2 * t * t * (1 + A * k)

-- Positive-term lower bound for log(1/k) = 2 * sum_{n>=0} v^(2n+1)/(2n+1)
def vLog : Rat := (1 - k) / (1 + k)
def lowerLog : Rat := 2 * (vLog + vLog^3 / 3 + vLog^5 / 5 + vLog^7 / 7 + vLog^9 / 9)

-- Rational enclosures for sqrt(pi)
def sqrtPiLo : Rat := 177245385 / 100000000
def sqrtPiHi : Rat := 1773 / 1000

theorem v23_rational_bounds :
    -- Basic parameter ordering and triangle inequalities
    1 < A ∧ A < alpha ∧ alpha < A + 1 ∧ 0 < c ∧ c < 1 ∧
    0 < k ∧ k < 1 ∧ m0 < split ∧ split < M ∧ M < 1 ∧ 1 < U ∧
    -- Exact identities
    d = 17 / 25 ∧
    eta = 20063 / 1600000000 ∧
    bmin = 20002 / 291735 ∧
    -- V23 terminal structural inequalities
    eta > 0 ∧
    1 < C ∧ C < 2 ∧ C < D ∧
    0 < bmin ∧ bmin < bmax ∧
    -- log(1/k) and loggap certification: C*log(1/k) - log(A/k) > (C-1)*lowerLog - (A-1) > 2.136e-5
    lowerLog > 9 / 10 ∧
    (C - 1) * lowerLog - (A - 1) > 2136 / 100000000 ∧
    -- 2*lam > pi and delta > 0
    2 * lam > 31416 / 10000 ∧
    0 < t * t - t * sqrtPiHi + lam / 2 ∧
    sqrtPiLo ^ 2 < 31415926535 / 10000000000 ∧
    2 * t < sqrtPiLo ∧
    -- Section 7 compactness cutoffs
    2 * (76 / 100) * (alpha + A + 1) > cap ∧
    6 * A > cap := by
  decide +kernel

-- Exact identity for V23 paired derivative: (C*W + (D-C)*B)/r = (GM/t)*Bk/r + (GV/t)*B/r
theorem v23_paired_identity (Bk B r A_v k_v t_v GM_v GV_v : Rat)
    (hA : A_v ≠ 0) (hk : k_v ≠ 0) (ht : t_v ≠ 0) (hr : r ≠ 0) :
    let W := (A_v / k_v) * Bk + B
    let C_v := k_v * GM_v / (A_v * t_v)
    let D_v := GV_v / t_v
    (C_v * W + (D_v - C_v) * B) / r = (GM_v / (t_v * r)) * Bk + (GV_v / (t_v * r)) * B := by
  intro W C_v D_v
  simp only [W, C_v, D_v]
  have h1 : k_v * GM_v / (A_v * t_v) * (A_v / k_v * Bk) = (GM_v / t_v) * Bk := by
    have hmul : (A_v * t_v) ≠ 0 := by
      intro h; cases (Rat.mul_eq_zero.mp h) with
      | inl ha => exact hA ha
      | inr htv => exact ht htv
    -- Cross-multiply to eliminate divisions
    have h_eq : (k_v * GM_v) * (A_v * Bk) * t_v = GM_v * Bk * ((A_v * t_v) * k_v) := by grind
    grind
  grind

-- Exact algebra for V23 envelope quadratic completion Q(x) = (x - u)^2 + j^2
theorem v23_envelope_algebra (x u j lam_v : Rat) (h : u * u + j * j = lam_v / 2) :
    (x - u) * (x - u) + j * j = x * x - 2 * u * x + lam_v / 2 ∧ (x - u) + u = x := by
  grind

-- Split-interval target sufficiency: proving affine or cap implies min(affine, cap)
theorem v23_split_target (Q C0_v E_v L_v : Rat)
    (h : Q ≥ C0_v + E_v ∨ Q ≥ C0_v + L_v) :
    Q ≥ C0_v + min E_v L_v := by
  change Q ≥ C0_v + (if E_v ≤ L_v then E_v else L_v)
  split <;> grind

-- Coverage of [m0, M] by [m0, split] union [split, M]
theorem v23_split_cover (m : Rat) (hlo : m0 ≤ m) (hhi : m ≤ M) :
    (m0 ≤ m ∧ m ≤ split) ∨ (split ≤ m ∧ m ≤ M) := by
  by_cases h : m ≤ split
  · exact Or.inl ⟨hlo, h⟩
  · exact Or.inr ⟨by grind, hhi⟩

-- Direct cap sufficiency for V >= U in Section 4
theorem v23_direct_cap (G_v Dstar S_v C0_v E_v L_v : Rat)
    (h1 : G_v ≥ Dstar + S_v) (h2 : Dstar + S_v ≥ C0_v + L_v) :
    G_v ≥ C0_v + min E_v L_v := by
  change G_v ≥ C0_v + (if E_v ≤ L_v then E_v else L_v)
  split <;> grind

-- Secant slope bounds for clipped comparison in small-b branch
theorem v23_secant_bounds (u w p R : Rat) (hp : 0 ≤ p) (hu : u ≤ w) :
    0 ≤ min (p * w) R - min (p * u) R ∧
    min (p * w) R - min (p * u) R ≤ p * (w - u) := by
  have hmul : 0 ≤ p * (w - u) := Rat.mul_nonneg hp (by grind)
  change 0 ≤ (if p * w ≤ R then p * w else R) - (if p * u ≤ R then p * u else R) ∧
         (if p * w ≤ R then p * w else R) - (if p * u ≤ R then p * u else R) ≤ p * (w - u)
  split <;> split <;> grind

-- Small-b endpoint contradiction (valid including E = 0)
theorem v23_small_b_contradiction (E rk Hk Wkp : Rat)
    (hE : 0 ≤ E) (hrk : rk ≤ 1) (hHk : Hk = rk * E)
    (hW : Wkp ≥ E) (hlt : Wkp < Hk) : False := by
  have h1 : rk * E ≤ 1 * E := by
    have hdiff : 0 ≤ (1 - rk) * E := Rat.mul_nonneg (by grind) hE
    grind
  grind

-- V23 finite certificate F-update soundness on one cell [r, s]
theorem v23_ode_f_step (F drop factor fs : Rat)
    (hfs0 : 0 ≤ fs)
    (hpos : F - drop > 0 → fs ≥ (F - drop) + (F - drop) * factor) :
    let m := max 0 (F - drop)
    fs ≥ m * (1 + factor) := by
  intro m
  change fs ≥ (if (0 : Rat) ≤ F - drop then F - drop else 0) * (1 + factor)
  split
  · rename_i hge
    by_cases hgt : F - drop > 0
    · have h := hpos hgt
      grind
    · have heq : F - drop = 0 := by grind
      grind
  · grind

-- Helper: cross-multiplication for positive denominators on Rat
private theorem rat_div_le_div {a b d1 d2 : Rat} (hd1 : 0 < d1) (hd2 : 0 < d2)
    (h : a * d2 ≤ b * d1) : a / d1 ≤ b / d2 := by
  by_cases hle : a / d1 ≤ b / d2
  · exact hle
  · exfalso
    have hgt : b / d2 < a / d1 := by grind
    have hdiff : 0 < a / d1 - b / d2 := by grind
    have hden : 0 < d1 * d2 := Rat.mul_pos hd1 hd2
    have hprod : 0 < (a / d1 - b / d2) * (d1 * d2) := Rat.mul_pos hdiff hden
    have hd1_ne : d1 ≠ 0 := by grind
    have hd2_ne : d2 ≠ 0 := by grind
    have hmul : (a / d1 - b / d2) * (d1 * d2) = a * d2 - b * d1 := by grind
    grind

-- V23 finite certificate H-slope monotonicity on one cell [r, s] and bin [lo, hi]
theorem v23_ode_h_slope (C_v D_v L_v H_v m_v h_u f_u r u s b hi tk2 : Rat)
    (hC : 0 < C_v) (hDC : C_v ≤ D_v) (hL : 0 < L_v)
    (hH : 0 ≤ H_v) (hm : 0 ≤ m_v) (hhu : H_v ≤ h_u) (hfu : m_v ≤ f_u)
    (hr : 0 < r) (hru : r ≤ u) (hus : u ≤ s)
    (hb : 0 < b) (hbhi : b ≤ hi) (htk : 0 < tk2) :
    min ((C_v * H_v + (D_v - C_v) * m_v) / s) (L_v * r / (tk2 * hi)) ≤
    min ((C_v * h_u + (D_v - C_v) * f_u) / u) (L_v * u / (tk2 * b)) := by
  have hu_pos : 0 < u := by grind
  have hs_pos : 0 < s := by grind
  have hhi_pos : 0 < hi := by grind
  have h1 : (C_v * H_v + (D_v - C_v) * m_v) / s ≤ (C_v * h_u + (D_v - C_v) * f_u) / u := by
    apply rat_div_le_div hs_pos hu_pos
    have hnum_le : C_v * H_v + (D_v - C_v) * m_v ≤ C_v * h_u + (D_v - C_v) * f_u := by
      have ha : 0 ≤ C_v * (h_u - H_v) := Rat.mul_nonneg (by grind) (by grind)
      have hb' : 0 ≤ (D_v - C_v) * (f_u - m_v) := Rat.mul_nonneg (by grind) (by grind)
      grind
    have hnum_nn : 0 ≤ C_v * H_v + (D_v - C_v) * m_v := by
      have ha : 0 ≤ C_v * H_v := Rat.mul_nonneg (by grind) hH
      have hb' : 0 ≤ (D_v - C_v) * m_v := Rat.mul_nonneg (by grind) hm
      grind
    have hstep1 : 0 ≤ (C_v * H_v + (D_v - C_v) * m_v) * (s - u) :=
      Rat.mul_nonneg hnum_nn (by grind)
    have hstep2 : 0 ≤ ((C_v * h_u + (D_v - C_v) * f_u) - (C_v * H_v + (D_v - C_v) * m_v)) * s :=
      Rat.mul_nonneg (by grind) (by grind)
    grind
  have h2 : L_v * r / (tk2 * hi) ≤ L_v * u / (tk2 * b) := by
    have hden1 : 0 < tk2 * hi := Rat.mul_pos htk hhi_pos
    have hden2 : 0 < tk2 * b := Rat.mul_pos htk hb
    apply rat_div_le_div hden1 hden2
    have hLr : 0 < L_v * r := Rat.mul_pos hL hr
    have ha : 0 ≤ (L_v * r) * (tk2 * (hi - b)) :=
      Rat.mul_nonneg (by grind) (Rat.mul_nonneg (by grind) (by grind))
    have hb' : 0 ≤ (L_v * (u - r)) * (tk2 * hi) :=
      Rat.mul_nonneg (Rat.mul_nonneg (by grind) (by grind)) (by grind)
    grind
  change (if (C_v * H_v + (D_v - C_v) * m_v) / s ≤ L_v * r / (tk2 * hi)
          then (C_v * H_v + (D_v - C_v) * m_v) / s else L_v * r / (tk2 * hi)) ≤
         (if (C_v * h_u + (D_v - C_v) * f_u) / u ≤ L_v * u / (tk2 * b)
          then (C_v * h_u + (D_v - C_v) * f_u) / u else L_v * u / (tk2 * b))
  split <;> split <;> grind

#print axioms v23_rational_bounds
#print axioms v23_paired_identity
#print axioms v23_envelope_algebra
#print axioms v23_split_target
#print axioms v23_split_cover
#print axioms v23_direct_cap
#print axioms v23_secant_bounds
#print axioms v23_small_b_contradiction
#print axioms v23_ode_f_step
#print axioms v23_ode_h_slope

end AuditV23
