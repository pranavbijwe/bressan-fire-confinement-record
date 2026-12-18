import Std
def a : Rat := 154867/100000
def A : Rat := 1336053/1000000
def k : Rat := 321195/1000000
def t : Rat := 82147717/100000000
def l : Rat := 16398402111/10000000000
def Dlo : Rat := 46960023209747112/10000000000000000
def slo : Rat := 1772453850905/1000000000000
def shi : Rat := 1772453850906/1000000000000
def delta (s : Rat) := t*t-s*t+l/2
theorem checks :
    1 < A ∧ A < a ∧ a < A+1 ∧ 0 < k ∧ k < 1 ∧ 0 < t ∧ 2*t < slo ∧
    0 < delta shi ∧ delta slo < t*t*k*k ∧
    t*Dlo-l*(1+(a-1)*k)-2*t*t*(1+A*k) > 818/1000000000000000 ∧
    (1452247:Rat)/1000000 - 1425427/1000000 > 2681/100000 := by
  decide +kernel
#print axioms checks
