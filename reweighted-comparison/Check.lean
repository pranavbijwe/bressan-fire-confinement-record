import Std

theorem majorants (Q D E L : Rat)
    (h : Q ≥ D + E ∨ Q ≥ D + L) :
    Q ≥ D + min E L := by
  grind

theorem force :
    (875/1000 : Rat)*(232123/50000) -
    16605/10000*(1+(1372/1000-1)*(405/1000)) -
    2*(875/1000)^2*(1+10001/10000*(405/1000)) > 1330/100000000 := by
  grind

theorem scaled (X Y : Rat) (hy : Y ≥ 0) :
    (2161/1000)*X + (8752/10000)*Y ≥
    (405/1000)*(2161/1000)/(10001/10000)*((10001/4050)*X + Y) := by
  grind

theorem noGap (x y w b s : Rat) (hs : s > 0)
    (h : x > s*w) (hx : x ≤ y*b) (hw : w ≥ b)
    (hb : b ≥ 0) (hy : y ≤ s) : False := by
  have h1 := Rat.mul_le_mul_of_nonneg_left hw (Rat.le_of_lt hs)
  have h2 := Rat.mul_le_mul_of_nonneg_right hy hb
  grind

#print axioms majorants
#print axioms force
#print axioms scaled
#print axioms noGap
