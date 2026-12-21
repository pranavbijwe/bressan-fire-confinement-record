import Std
set_option maxRecDepth 6000
set_option maxHeartbeats 5000000
def α : Rat := 343/250
def A : Rat := 10001/10000
def k : Rat := 81/200
def t : Rat := 7/8
def C : Rat := k * (2161/1000)/(A*t)
def T : Rat := 232123/50000
def L : Rat := 1217/10000
def speed : Rat := 3321/2000
def v : Rat := (1-k)/(1+k)
def lowerLog : Rat := 2*(v+v^3/3+v^5/5+v^7/7+v^9/9)
def piRootLower : Rat := 177245385/100000000
def deltaUpper : Rat := t*t-t*piRootLower+speed/2
def bUpper : Rat := deltaUpper*(1-k*k)*(1+4*k+k*k)/(6*(t*k)^2)
theorem bounds :
    1 < C ∧ C < 2 ∧ C*t < 8752/10000 ∧
    lowerLog > 9/10 ∧
    (C-1)*lowerLog-(A-1) > 2136/100000000 ∧
    t*T-speed*(1+(α-1)*k)-2*t*t*(1+A*k)>1330/100000000 ∧
    piRootLower^2 < 31415926535/10000000000 ∧ 2*t < piRootLower ∧
    0 < t*t-t*(1773/1000)+speed/2 ∧ deltaUpper < (t*k)^2 ∧
    L-C*t*bUpper > 1221/10000000 ∧
    2*(76/100)*(α+A+1)>T+L ∧ 6*A>T+L ∧ (1-k)/t=17/25 := by
  decide +kernel
theorem secant (u w p R : Rat) (hp : 0 ≤ p) (hu : u ≤ w) :
    0 ≤ min (p*w) R - min (p*u) R ∧
    min (p*w) R - min (p*u) R ≤ p*(w-u) := by
  have h := Rat.mul_nonneg hp (show 0 ≤ w-u by grind)
  change 0 ≤ (if p*w ≤ R then p*w else R) - (if p*u ≤ R then p*u else R) ∧ (if p*w ≤ R then p*w else R) - (if p*u ≤ R then p*u else R) ≤ p*(w-u)
  split <;> split <;> grind
theorem antiderivative (z : Rat) :
    6*(1+z)^2-4*(1+z)-(1+z)^4 =
    (1-z*z)*(1+4*z+z*z) := by grind
#print axioms bounds
#print axioms secant
#print axioms antiderivative
