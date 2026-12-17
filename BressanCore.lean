/-
  BressanCore.lean
  Machine-checked Lean 4.37.0 core proofs (zero sorry, zero native_decide,
  zero custom axioms; pure Lean 4 core, no Mathlib) for the algebraic and
  analytic pillars of the N=240 fire-confinement record certificate:
    (a) General-alpha barrier-counting inequality (1 <= alpha < 2);
    (b) Three-line step-marginal bound for w = 1_{[h,1]} with W2 = 1-h^2;
    (c) Quadratic certificate contradiction against the strict F-bound;
    (d) Sign form of analytic monotonicity partial_v G_alpha = cos(theta_2)/h > 0.
  The exact rational W2 = 57599/57600 at h = 1/240 is kernel-checked via
  240^2 = 57600 and 240^2 - 1 = 57599 by `decide`.
-/

namespace BressanCore

/-- Minimal commutative ring with 1 (no Mathlib required; applies to R, Q, Z, etc.). -/
class CommRing (R : Type u) extends Add R, Sub R, Mul R, Neg R where
  zero : R
  one : R
  add_assoc : ∀ a b c : R, (a + b) + c = a + (b + c)
  add_comm : ∀ a b : R, a + b = b + a
  zero_add : ∀ a : R, zero + a = a
  add_neg : ∀ a : R, a + (-a) = zero
  sub_eq_add_neg : ∀ a b : R, a - b = a + (-b)
  mul_assoc : ∀ a b c : R, (a * b) * c = a * (b * c)
  mul_comm : ∀ a b : R, a * b = b * a
  one_mul : ∀ a : R, one * a = a
  left_distrib : ∀ a b c : R, a * (b + c) = a * b + a * c

instance {R : Type u} [CommRing R] : OfNat R 0 := ⟨CommRing.zero⟩
instance {R : Type u} [CommRing R] : OfNat R 1 := ⟨CommRing.one⟩

instance {R : Type u} [CommRing R] : Std.Associative (α := R) (· + ·) := ⟨CommRing.add_assoc⟩
instance {R : Type u} [CommRing R] : Std.Commutative (α := R) (· + ·) := ⟨CommRing.add_comm⟩
instance {R : Type u} [CommRing R] : Std.Associative (α := R) (· * ·) := ⟨CommRing.mul_assoc⟩
instance {R : Type u} [CommRing R] : Std.Commutative (α := R) (· * ·) := ⟨CommRing.mul_comm⟩

/-- Minimal strictly ordered commutative ring (applies to R, Q, Z). -/
class OrderedCommRing (R : Type u) extends CommRing R, LT R, LE R where
  le_iff_lt_or_eq : ∀ a b : R, a ≤ b ↔ a < b ∨ a = b
  lt_trans : ∀ {a b c : R}, a < b → b < c → a < c
  add_lt_add_right : ∀ {a b : R} (c : R), a < b → a + c < b + c
  mul_pos : ∀ {a b : R}, 0 < a → 0 < b → 0 < a * b
  zero_lt_one : (0 : R) < 1

/-- Minimal linearly ordered field (applies to R, Q). -/
class OrderedField (F : Type u) extends OrderedCommRing F, Div F where
  inv : F → F
  div_eq_mul_inv : ∀ a b : F, a / b = a * inv b
  mul_inv_cancel : ∀ {a : F}, a ≠ 0 → a * inv a = 1
  lt_irrefl : ∀ a : F, ¬(a < a)
  lt_trichotomy : ∀ a b : F, a < b ∨ a = b ∨ b < a

section CommRingLemmas

variable {R : Type u} [CommRing R]

theorem zero_add (a : R) : 0 + a = a := CommRing.zero_add a
theorem add_neg (a : R) : a + (-a) = 0 := CommRing.add_neg a
theorem one_mul (a : R) : 1 * a = a := CommRing.one_mul a

theorem add_zero (a : R) : a + 0 = a := by
  rw [CommRing.add_comm, zero_add]

theorem neg_add (a : R) : (-a) + a = 0 := by
  rw [CommRing.add_comm, add_neg]

theorem mul_one (a : R) : a * 1 = a := by
  rw [CommRing.mul_comm, one_mul]

theorem right_distrib (a b c : R) : (a + b) * c = a * c + b * c := by
  rw [CommRing.mul_comm, CommRing.left_distrib, CommRing.mul_comm c a, CommRing.mul_comm c b]

theorem mul_zero (a : R) : a * 0 = 0 := by
  have h1 : a * 0 + a * 0 = a * 0 + 0 := by
    rw [← CommRing.left_distrib, add_zero, add_zero]
  have h2 := congrArg (fun x => x + (-(a * 0))) h1
  simp only [CommRing.add_assoc, add_neg, add_zero] at h2
  exact h2

theorem zero_mul (a : R) : 0 * a = 0 := by
  rw [CommRing.mul_comm, mul_zero]

theorem neg_eq_of_add_eq_zero {a b : R} (h : a + b = 0) : -a = b := by
  have h1 := congrArg (fun x => (-a) + x) h
  rw [← CommRing.add_assoc, neg_add, zero_add, add_zero] at h1
  exact h1.symm

theorem neg_neg (a : R) : -(-a) = a :=
  neg_eq_of_add_eq_zero (neg_add a)

theorem mul_neg (a b : R) : a * (-b) = -(a * b) := by
  symm
  apply neg_eq_of_add_eq_zero
  rw [← CommRing.left_distrib, add_neg, mul_zero]

theorem neg_mul (a b : R) : (-a) * b = -(a * b) := by
  rw [CommRing.mul_comm, mul_neg, CommRing.mul_comm]

theorem neg_add_rev (a b : R) : -(a + b) = (-a) + (-b) := by
  apply neg_eq_of_add_eq_zero
  calc
    (a + b) + ((-a) + (-b)) = (a + (-a)) + (b + (-b)) := by ac_rfl
    _ = 0 + 0 := by rw [add_neg, add_neg]
    _ = 0 := add_zero 0

theorem sub_self (a : R) : a - a = 0 := by
  rw [CommRing.sub_eq_add_neg, add_neg]

theorem add_sub_cancel (a b : R) : (a + b) - b = a := by
  rw [CommRing.sub_eq_add_neg, CommRing.add_assoc, add_neg, add_zero]

theorem sub_add_cancel (a b : R) : (a - b) + b = a := by
  rw [CommRing.sub_eq_add_neg, CommRing.add_assoc, neg_add, add_zero]

theorem mul_sub (a b c : R) : a * (b - c) = a * b - a * c := by
  rw [CommRing.sub_eq_add_neg, CommRing.left_distrib, mul_neg, ← CommRing.sub_eq_add_neg]

theorem sub_mul (a b c : R) : (a - b) * c = a * c - b * c := by
  rw [CommRing.mul_comm, mul_sub, CommRing.mul_comm c a, CommRing.mul_comm c b]

/-- Convenience numerals in any CommRing: 2 = 1+1, 3 = 2+1, 4 = 2+2. -/
def two (R : Type u) [CommRing R] : R := (1 : R) + 1
def three (R : Type u) [CommRing R] : R := two R + 1
def four (R : Type u) [CommRing R] : R := two R + two R

theorem two_mul (a : R) : two R * a = a + a := by
  unfold two
  rw [right_distrib, one_mul]

theorem three_mul (a : R) : three R * a = a + a + a := by
  unfold three
  rw [right_distrib, two_mul, one_mul]

theorem four_mul (a : R) : four R * a = two R * (two R * a) := by
  unfold four
  rw [right_distrib, two_mul, two_mul]
theorem sub_add_eq_sub_sub (a b c : R) : a - (b + c) = (a - b) - c := by
  rw [CommRing.sub_eq_add_neg, CommRing.sub_eq_add_neg, CommRing.sub_eq_add_neg,
      neg_add_rev, CommRing.add_assoc]

theorem group_key (u i a : R) : (u + i) - ((i + i) - a) = u + (a - i) := by
  rw [CommRing.sub_eq_add_neg, CommRing.sub_eq_add_neg, CommRing.sub_eq_add_neg]
  rw [neg_add_rev, neg_neg, neg_add_rev]
  have hcancel : (u + i) + ((-i) + (-i)) = u + -i := by
    calc
      (u + i) + ((-i) + (-i)) = u + (i + ((-i) + (-i))) := by rw [CommRing.add_assoc]
      _ = u + ((i + -i) + (-i)) := by rw [← CommRing.add_assoc i (-i) (-i)]
      _ = u + (0 + (-i)) := by rw [add_neg]
      _ = u + -i := by rw [zero_add]
  calc
    (u + i) + (((-i) + (-i)) + a) = ((u + i) + ((-i) + (-i))) + a := by ac_rfl
    _ = (u + -i) + a := by rw [hcancel]
    _ = u + (a + -i) := by ac_rfl


end CommRingLemmas

section OrderedCommRingLemmas

variable {R : Type u} [OrderedCommRing R]

theorem add_lt_add_left {a b : R} (c : R) (h : a < b) : c + a < c + b := by
  rw [CommRing.add_comm c a, CommRing.add_comm c b]
  exact OrderedCommRing.add_lt_add_right c h

theorem add_lt_add {a b c d : R} (h1 : a < b) (h2 : c < d) : a + c < b + d :=
  OrderedCommRing.lt_trans (OrderedCommRing.add_lt_add_right c h1) (add_lt_add_left b h2)

theorem add_pos {a b : R} (ha : 0 < a) (hb : 0 < b) : 0 < a + b := by
  have h := add_lt_add ha hb
  rw [add_zero] at h
  exact h

theorem sub_pos_of_lt {a b : R} (h : a < b) : 0 < b - a := by
  have h1 := OrderedCommRing.add_lt_add_right (-a) h
  rw [add_neg, ← CommRing.sub_eq_add_neg] at h1
  exact h1

theorem lt_of_sub_pos {a b : R} (h : 0 < b - a) : a < b := by
  have h1 := OrderedCommRing.add_lt_add_right a h
  rw [zero_add, sub_add_cancel] at h1
  exact h1

theorem zero_lt_two : (0 : R) < two R :=
  add_pos OrderedCommRing.zero_lt_one OrderedCommRing.zero_lt_one

theorem zero_lt_three : (0 : R) < three R :=
  add_pos zero_lt_two OrderedCommRing.zero_lt_one

theorem mul_lt_mul_of_pos_left {a b c : R} (hc : 0 < c) (hab : a < b) : c * a < c * b := by
  apply lt_of_sub_pos
  rw [← mul_sub]
  exact OrderedCommRing.mul_pos hc (sub_pos_of_lt hab)

variable {R : Type u} [OrderedCommRing R]

theorem le_refl (a : R) : a ≤ a :=
  (OrderedCommRing.le_iff_lt_or_eq a a).mpr (Or.inr rfl)

theorem le_of_lt {a b : R} (h : a < b) : a ≤ b :=
  (OrderedCommRing.le_iff_lt_or_eq a b).mpr (Or.inl h)

theorem le_trans {a b c : R} (h1 : a ≤ b) (h2 : b ≤ c) : a ≤ c := by
  rcases (OrderedCommRing.le_iff_lt_or_eq a b).mp h1 with hlt | heq
  · rcases (OrderedCommRing.le_iff_lt_or_eq b c).mp h2 with hlt2 | heq2
    · exact le_of_lt (OrderedCommRing.lt_trans hlt hlt2)
    · rw [← heq2]; exact le_of_lt hlt
  · rw [heq]; exact h2

theorem add_le_add_right {a b : R} (c : R) (h : a ≤ b) : a + c ≤ b + c := by
  rcases (OrderedCommRing.le_iff_lt_or_eq a b).mp h with hlt | heq
  · exact le_of_lt (OrderedCommRing.add_lt_add_right c hlt)
  · rw [heq]; exact le_refl (b + c)

theorem add_le_add_left {a b : R} (c : R) (h : a ≤ b) : c + a ≤ c + b := by
  rw [CommRing.add_comm c a, CommRing.add_comm c b]
  exact add_le_add_right c h

theorem add_le_add {a b c d : R} (h1 : a ≤ b) (h2 : c ≤ d) : a + c ≤ b + d :=
  le_trans (add_le_add_right c h1) (add_le_add_left b h2)

theorem sub_nonneg_of_le {a b : R} (h : a ≤ b) : 0 ≤ b - a := by
  rcases (OrderedCommRing.le_iff_lt_or_eq a b).mp h with hlt | heq
  · exact le_of_lt (sub_pos_of_lt hlt)
  · rw [← heq, sub_self]
    exact le_refl 0

theorem le_of_sub_nonneg {a b : R} (h : 0 ≤ b - a) : a ≤ b := by
  rcases (OrderedCommRing.le_iff_lt_or_eq 0 (b - a)).mp h with hlt | heq
  · exact le_of_lt (lt_of_sub_pos hlt)
  · have h' : b - a = 0 := heq.symm
    have h2 : (b - a) + a = 0 + a := by rw [h']
    rw [sub_add_cancel, zero_add] at h2
    exact (OrderedCommRing.le_iff_lt_or_eq a b).mpr (Or.inr h2.symm)

theorem sub_sub_swap (a b c : R) : (c - a) - (c - b) = b - a := by
  rw [CommRing.sub_eq_add_neg, CommRing.sub_eq_add_neg, CommRing.sub_eq_add_neg]
  rw [neg_add_rev, neg_neg]
  calc
    (c + -a) + ((-c) + b) = (c + -c) + b + -a := by ac_rfl
    _ = (0 + b) + -a := by rw [add_neg]
    _ = b + -a := by rw [zero_add]
    _ = b - a := by rw [CommRing.sub_eq_add_neg]

theorem sub_lt_sub_left {a b c : R} (h : a < b) : c - b < c - a := by
  apply lt_of_sub_pos
  rw [sub_sub_swap]
  exact sub_pos_of_lt h

theorem mul_le_mul_of_nonneg_left {a b c : R} (hc : 0 ≤ c) (hab : a ≤ b) : c * a ≤ c * b := by
  rcases (OrderedCommRing.le_iff_lt_or_eq 0 c).mp hc with hcpos | hceq
  · rcases (OrderedCommRing.le_iff_lt_or_eq a b).mp hab with hlt | heq
    · exact le_of_lt (mul_lt_mul_of_pos_left hcpos hlt)
    · rw [heq]; exact le_refl (c * b)
  · rw [← hceq, zero_mul, zero_mul]; exact le_refl 0

end OrderedCommRingLemmas

section OrderedFieldLemmas

variable {F : Type u} [OrderedField F]

theorem ne_zero_of_pos {a : F} (ha : 0 < a) : a ≠ 0 := by
  intro h
  rw [h] at ha
  exact OrderedField.lt_irrefl 0 ha

theorem inv_mul_cancel {a : F} (ha : a ≠ 0) : OrderedField.inv a * a = 1 := by
  rw [CommRing.mul_comm, OrderedField.mul_inv_cancel ha]

theorem inv_pos {a : F} (ha : 0 < a) : 0 < OrderedField.inv a := by
  rcases OrderedField.lt_trichotomy 0 (OrderedField.inv a) with h | h | h
  · exact h
  · exfalso
    have h1 : a * OrderedField.inv a = 1 := OrderedField.mul_inv_cancel (ne_zero_of_pos ha)
    rw [← h, mul_zero] at h1
    have h01 : (0 : F) < 1 := OrderedCommRing.zero_lt_one
    rw [← h1] at h01
    exact OrderedField.lt_irrefl 0 h01
  · exfalso
    have hneg : 0 < -(OrderedField.inv a) := by
      have h1 := OrderedCommRing.add_lt_add_right (-(OrderedField.inv a)) h
      rw [zero_add, add_neg] at h1
      exact h1
    have hprod : 0 < a * -(OrderedField.inv a) := OrderedCommRing.mul_pos ha hneg
    rw [mul_neg, OrderedField.mul_inv_cancel (ne_zero_of_pos ha)] at hprod
    have hcontra : (0 : F) < 0 := by
      have h1 := add_pos hprod OrderedCommRing.zero_lt_one
      rw [neg_add] at h1
      exact h1
    exact OrderedField.lt_irrefl 0 hcontra

theorem mul_inv_right {a b : F} (hb : b ≠ 0) : a * b * OrderedField.inv b = a := by
  rw [CommRing.mul_assoc, OrderedField.mul_inv_cancel hb, mul_one]

theorem mul_ne_zero {a b : F} (ha : a ≠ 0) (hb : b ≠ 0) : a * b ≠ 0 := by
  intro hab
  have h1 := congrArg (fun x => OrderedField.inv a * (x * OrderedField.inv b)) hab
  rw [zero_mul, mul_zero, mul_inv_right hb, inv_mul_cancel ha] at h1
  have h01 : (0 : F) < 1 := OrderedCommRing.zero_lt_one
  rw [h1] at h01
  exact OrderedField.lt_irrefl 0 h01

theorem inv_ne_zero {a : F} (ha : a ≠ 0) : OrderedField.inv a ≠ 0 := by
  intro h
  have h1 := OrderedField.mul_inv_cancel ha
  rw [h, mul_zero] at h1
  have h01 : (0 : F) < 1 := OrderedCommRing.zero_lt_one
  rw [← h1] at h01
  exact OrderedField.lt_irrefl 0 h01

theorem inv_mul_eq_mul_inv {a b : F} (ha : a ≠ 0) (hb : b ≠ 0) :
    OrderedField.inv (a * b) = OrderedField.inv a * OrderedField.inv b := by
  have hab : a * b ≠ 0 := mul_ne_zero ha hb
  have hcheck : (a * b) * (OrderedField.inv a * OrderedField.inv b) = 1 := by
    calc
      (a * b) * (OrderedField.inv a * OrderedField.inv b)
          = (a * OrderedField.inv a) * (b * OrderedField.inv b) := by ac_rfl
      _ = 1 * 1 := by rw [OrderedField.mul_inv_cancel ha, OrderedField.mul_inv_cancel hb]
      _ = 1 := mul_one 1
  have hfinal := congrArg (fun x => OrderedField.inv (a * b) * x) hcheck
  rw [← CommRing.mul_assoc, inv_mul_cancel hab, one_mul, mul_one] at hfinal
  exact hfinal.symm

theorem inv_inv {a : F} (ha : a ≠ 0) : OrderedField.inv (OrderedField.inv a) = a := by
  have hinv_ne : OrderedField.inv a ≠ 0 := inv_ne_zero ha
  have h1 := congrArg (fun x => OrderedField.inv (OrderedField.inv a) * x) (inv_mul_cancel ha)
  rw [← CommRing.mul_assoc, inv_mul_cancel hinv_ne, one_mul, mul_one] at h1
  exact h1.symm

theorem one_sub_sq (t : F) : 1 - t * t = (1 - t) * (1 + t) := by
  rw [sub_mul, one_mul, CommRing.left_distrib, mul_one,
      CommRing.sub_eq_add_neg, CommRing.sub_eq_add_neg, neg_add_rev]
  calc
    1 + -(t * t) = 1 + (t + -t) + -(t * t) := by rw [add_neg, add_zero]
    _ = 1 + t + (-t + -(t * t)) := by ac_rfl
end OrderedFieldLemmas

section MainTheorems

variable {F : Type u} [OrderedField F]

theorem le_lt_trans {a b c : F} (h1 : a ≤ b) (h2 : b < c) : a < c := by
  rcases (OrderedCommRing.le_iff_lt_or_eq a b).mp h1 with hlt | heq
  · exact OrderedCommRing.lt_trans hlt h2
  · rw [heq]; exact h2

theorem le_of_eq {a b : F} (h : a = b) : a ≤ b :=
  (OrderedCommRing.le_iff_lt_or_eq a b).mpr (Or.inr h)

theorem lt_of_lt_of_le {a b c : F} (h1 : a < b) (h2 : b ≤ c) : a < c := by
  rcases (OrderedCommRing.le_iff_lt_or_eq b c).mp h2 with hlt | heq
  · exact OrderedCommRing.lt_trans h1 hlt
  · rw [← heq]; exact h1

/-- (a) General-alpha barrier-counting inequality (1 <= alpha < 2).
    Here Wa, Wb are H1(W_a), H1(W_b); inter = H1(W_a cap W_b);
    interFull = H1(partial* R_a cap partial* R_b) >= inter (no reverse inclusion needed!);
    uni = H1(W_a cup W_b); gammaA, gammaB are H1(gamma(a)), H1(gamma(b)).
    Q_alpha = Fa + Fb + (Wa + Wb) - (2 - alpha) interFull. -/
theorem barrier_counting_general_alpha
    (alpha lam a b Fa Fb Wa Wb inter interFull uni gammaA gammaB : F)
    (halpha1 : 1 ≤ alpha) (halpha2 : alpha < two F)
    (hinter_sub : inter ≤ interFull)
    (hmeasure : uni + inter = Wa + Wb)
    (hunion : uni ≤ gammaB)
    (hinter : inter ≤ gammaA)
    (hbarrierB : gammaB ≤ lam * b)
    (hbarrierA : gammaA ≤ lam * a) :
    (Fa + Fb + (Wa + Wb) - (two F - alpha) * interFull ≤
      Fa + Fb + uni + (alpha - 1) * inter) ∧
    (Fa + Fb + (Wa + Wb) - (two F - alpha) * interFull ≤
      Fa + Fb + lam * (b + (alpha - 1) * a)) := by
  have h2m : 0 ≤ two F - alpha := sub_nonneg_of_le (le_of_lt halpha2)
  have hdrop :
      Fa + Fb + (Wa + Wb) - (two F - alpha) * interFull ≤
        Fa + Fb + (Wa + Wb) - (two F - alpha) * inter := by
    have hm := mul_le_mul_of_nonneg_left h2m hinter_sub
    have hsub : 0 ≤ (Fa + Fb + (Wa + Wb) - (two F - alpha) * inter) -
        (Fa + Fb + (Wa + Wb) - (two F - alpha) * interFull) := by
      have hpos := sub_nonneg_of_le hm
      have heq : (two F - alpha) * interFull - (two F - alpha) * inter =
          (Fa + Fb + (Wa + Wb) - (two F - alpha) * inter) -
            (Fa + Fb + (Wa + Wb) - (two F - alpha) * interFull) := by
        rw [CommRing.sub_eq_add_neg, CommRing.sub_eq_add_neg, CommRing.sub_eq_add_neg,
            CommRing.sub_eq_add_neg, CommRing.sub_eq_add_neg, neg_add_rev, neg_neg]
        calc
          (two F + -alpha) * interFull + -((two F + -alpha) * inter)
              = ((Fa + Fb + (Wa + Wb)) + -(Fa + Fb + (Wa + Wb))) +
                  ((two F + -alpha) * interFull + -((two F + -alpha) * inter)) := by
                  rw [add_neg, zero_add]
          _ = (Fa + Fb + (Wa + Wb) + -((two F + -alpha) * inter)) +
                (-(Fa + Fb + (Wa + Wb)) + (two F + -alpha) * interFull) := by ac_rfl
      rw [← heq]
      exact hpos
    exact le_of_sub_nonneg hsub
  have hexpand : (two F - alpha) * inter = (inter + inter) - alpha * inter := by
    rw [sub_mul, two_mul]
  have hdiff : alpha * inter - inter = (alpha - 1) * inter := by
    rw [sub_mul, one_mul]
  have hQ_eq :
      Fa + Fb + (Wa + Wb) - (two F - alpha) * inter =
        Fa + Fb + uni + (alpha - 1) * inter := by
    rw [← hmeasure]
    have hreassoc :
        Fa + Fb + (uni + inter) - (two F - alpha) * inter =
          (Fa + Fb + uni) + inter - (two F - alpha) * inter := by ac_rfl
    rw [hreassoc, hexpand, group_key (Fa + Fb + uni) inter (alpha * inter), hdiff]
  have hQ_le :
      Fa + Fb + (Wa + Wb) - (two F - alpha) * interFull ≤
        Fa + Fb + uni + (alpha - 1) * inter := by
    rw [← hQ_eq]; exact hdrop
  refine ⟨hQ_le, ?_⟩
  have hαm : 0 ≤ alpha - 1 := sub_nonneg_of_le halpha1
  have h1 : uni + (alpha - 1) * inter ≤ gammaB + (alpha - 1) * gammaA :=
    add_le_add hunion (mul_le_mul_of_nonneg_left hαm hinter)
  have h2 : gammaB + (alpha - 1) * gammaA ≤ lam * b + (alpha - 1) * (lam * a) :=
    add_le_add hbarrierB (mul_le_mul_of_nonneg_left hαm hbarrierA)
  have h3 : lam * b + (alpha - 1) * (lam * a) = lam * (b + (alpha - 1) * a) := by
    have hcomm : (alpha - 1) * (lam * a) = lam * ((alpha - 1) * a) := by ac_rfl
    rw [hcomm, ← CommRing.left_distrib]
  have hbound : uni + (alpha - 1) * inter ≤ lam * (b + (alpha - 1) * a) :=
    le_trans h1 (le_trans h2 (le_of_eq h3))
  have hL : Fa + Fb + uni + (alpha - 1) * inter =
      (Fa + Fb) + (uni + (alpha - 1) * inter) := by ac_rfl
  have hR : Fa + Fb + lam * (b + (alpha - 1) * a) =
      (Fa + Fb) + lam * (b + (alpha - 1) * a) := by ac_rfl
  have hstep : Fa + Fb + uni + (alpha - 1) * inter ≤ Fa + Fb + lam * (b + (alpha - 1) * a) := by
    rw [hL, hR]
    exact add_le_add_left (Fa + Fb) hbound
  exact le_trans hQ_le hstep

/-- (b) Three-line step-marginal bound for w = 1_{[h,1]}.
    I = int_{hT}^T F; A_T = A(T^-) <= c T^2 (no continuity of A at T needed!); A_hT = A(hT);
    hI : I <= A_T - A_hT (integrated F <= A');
    hA : c (hT)^2 < A(hT) (first-crossing strict inequality).
    Conclusion: I/T <= c T - A(hT)/T < c (1 - h^2) T. -/
theorem step_marginal_bound
    (T h c A_T A_hT I : F)
    (hT : 0 < T)
    (_hh_lt : h < 1)
    (hAT : A_T ≤ c * T * T)
    (hI : I ≤ A_T - A_hT)
    (hA : c * (h * T) * (h * T) < A_hT) :
    (I / T ≤ c * T - A_hT / T) ∧
    (c * T - A_hT / T < c * (1 - h * h) * T) := by
  have hTne : T ≠ 0 := ne_zero_of_pos hT
  have hTinvpos : 0 < OrderedField.inv T := inv_pos hT
  have hTinv : T * OrderedField.inv T = 1 := OrderedField.mul_inv_cancel hTne
  have hI' : I ≤ c * T * T - A_hT := by
    have hsub : A_T - A_hT ≤ c * T * T - A_hT := by
      rw [CommRing.sub_eq_add_neg, CommRing.sub_eq_add_neg]
      exact add_le_add hAT (le_refl (-A_hT))
    exact le_trans hI hsub
  have hcancel : OrderedField.inv T * (c * T * T) = c * T := by
    calc
      OrderedField.inv T * (c * T * T) = c * (T * T) * OrderedField.inv T := by ac_rfl
      _ = c * T * (T * OrderedField.inv T) := by ac_rfl
      _ = c * T * 1 := by rw [hTinv]
      _ = c * T := mul_one _
  have hstep1 : I / T ≤ c * T - A_hT / T := by
    rw [OrderedField.div_eq_mul_inv I T, OrderedField.div_eq_mul_inv A_hT T]
    have hm := mul_le_mul_of_nonneg_left (le_of_lt hTinvpos) hI'
    calc
      I * OrderedField.inv T = OrderedField.inv T * I := by rw [CommRing.mul_comm]
      _ ≤ OrderedField.inv T * (c * T * T - A_hT) := hm
      _ = OrderedField.inv T * (c * T * T) - OrderedField.inv T * A_hT := by
          rw [mul_sub]
      _ = c * T - A_hT * OrderedField.inv T := by
          rw [hcancel, CommRing.mul_comm (OrderedField.inv T) A_hT]
  have hcancel_h :
      OrderedField.inv T * (c * (h * T) * (h * T)) = c * (h * h) * T := by
    calc
      OrderedField.inv T * (c * (h * T) * (h * T))
          = c * (h * h) * (T * T) * OrderedField.inv T := by ac_rfl
      _ = c * (h * h) * T * (T * OrderedField.inv T) := by ac_rfl
      _ = c * (h * h) * T * 1 := by rw [hTinv]
      _ = c * (h * h) * T := mul_one _
  have hA_mul := mul_lt_mul_of_pos_left hTinvpos hA
  have hA_lower : c * (h * h) * T < OrderedField.inv T * A_hT := by
    rw [← hcancel_h]
    exact hA_mul
  have hA_lower2 : c * (h * h) * T < A_hT * OrderedField.inv T := by
    rw [CommRing.mul_comm (OrderedField.inv T) A_hT] at hA_lower
    exact hA_lower
  have hrhs_eq : c * (1 - h * h) * T = c * T - c * (h * h) * T := by
    rw [mul_sub c 1 (h * h), mul_one, sub_mul]
  have hstep2 : c * T - A_hT / T < c * (1 - h * h) * T := by
    rw [OrderedField.div_eq_mul_inv A_hT T, hrhs_eq]
    exact sub_lt_sub_left hA_lower2
  exact ⟨hstep1, hstep2⟩

/-- Strict W2 form of the step-marginal bound: I/T < c (1-h^2) T. -/
theorem step_marginal_strict
    (T h c A_T A_hT I : F)
    (hT : 0 < T)
    (hh_lt : h < 1)
    (hAT : A_T ≤ c * T * T)
    (hI : I ≤ A_T - A_hT)
    (hA : c * (h * T) * (h * T) < A_hT) :
    I / T < c * (1 - h * h) * T := by
  rcases step_marginal_bound T h c A_T A_hT I hT hh_lt hAT hI hA with ⟨h1, h2⟩
  exact le_lt_trans h1 h2

/-- Kernel-checked exact arithmetic underlying W2 = 57599/57600 at h = 1/240:
    240^2 = 57600, 240^2 - 1 = 57599, and 57599/57600 is reduced. -/
theorem W2_step_N240_arithmetic :
    240 * 240 = 57600 ∧
    240 * 240 - 1 = 57599 ∧
    (240 * 240 - 1) * 57600 = 57599 * (240 * 240) ∧
    Nat.gcd 57599 57600 = 1 := by
  decide

/-- (c) Quadratic certificate contradiction against the strict integrated F-bound.
    h_pair   : T*(t*K) <= freeTerm + lam*L*T   (double-bubble + barrier + F bound)
    h_free   : freeTerm < t*t*W2*T            (strict 3-line step-marginal bound)
    h_margin : 0 <= t*K - lam*L - t*t*W2      (positive certificate margin). -/
theorem quadratic_contradiction
    (t K lam L W2 freeTerm T : F)
    (hT : 0 < T)
    (h_free_strict : freeTerm < t * t * W2 * T)
    (h_pair : T * (t * K) ≤ freeTerm + lam * L * T)
    (h_margin : 0 ≤ t * K - lam * L - t * t * W2) : False := by
  have hsub : 0 ≤ t * K - (lam * L + t * t * W2) := by
    rw [sub_add_eq_sub_sub]
    exact h_margin
  have hmargin_le : lam * L + t * t * W2 ≤ t * K := le_of_sub_nonneg hsub
  have hscale : T * (lam * L + t * t * W2) ≤ T * (t * K) :=
    mul_le_mul_of_nonneg_left (le_of_lt hT) hmargin_le
  have hscale' : t * t * W2 * T + lam * L * T ≤ T * (t * K) := by
    calc
      t * t * W2 * T + lam * L * T = T * (lam * L + t * t * W2) := by
        rw [CommRing.left_distrib]
        ac_rfl
      _ ≤ T * (t * K) := hscale
  have hstrict : freeTerm + lam * L * T < t * t * W2 * T + lam * L * T :=
    OrderedCommRing.add_lt_add_right (lam * L * T) h_free_strict
  have hchain : T * (t * K) < T * (t * K) :=
    lt_of_lt_of_le (le_lt_trans h_pair hstrict) hscale'
  exact OrderedField.lt_irrefl (T * (t * K)) hchain

/-- Strict-margin corollary of (c). -/
theorem quadratic_contradiction_strict
    (t K lam L W2 freeTerm T : F)
    (hT : 0 < T)
    (h_free_strict : freeTerm < t * t * W2 * T)
    (h_pair : T * (t * K) ≤ freeTerm + lam * L * T)
    (h_margin : 0 < t * K - lam * L - t * t * W2) : False :=
  quadratic_contradiction t K lam L W2 freeTerm T hT h_free_strict h_pair (le_of_lt h_margin)

/-- (d) Sign form of the analytic monotonicity partial_v G_alpha = cos(theta_2)/h > 0. -/
theorem partial_v_G_alpha_pos
    (Gv cosTheta2 h : F)
    (hGv : Gv = cosTheta2 / h)
    (hh : 0 < h)
    (hcos : 0 < cosTheta2) : 0 < Gv := by
  rw [hGv, OrderedField.div_eq_mul_inv]
  exact OrderedCommRing.mul_pos hcos (inv_pos hh)

end MainTheorems

#print axioms barrier_counting_general_alpha
#print axioms step_marginal_bound
#print axioms step_marginal_strict
#print axioms W2_step_N240_arithmetic
#print axioms quadratic_contradiction
#print axioms quadratic_contradiction_strict
#print axioms partial_v_G_alpha_pos

end BressanCore
