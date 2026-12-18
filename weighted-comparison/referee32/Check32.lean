import Std
-- P is the numerator of 6C/d, Q its formal derivative.
theorem factor (z : Rat) :
    (1-z*z)*(z*z+4*z+1) = 1+4*z-4*z*z*z-z*z*z*z := by grind
theorem ode (z : Rat) :
    (1+z)*(4-12*z*z-4*z*z*z) =
     4*((1-z*z)*(z*z+4*z+1))-12*z*(1+z) := by grind
theorem eta (D : Rat) (h : D ≥ 46960023209747112/10000000000000000) :
    (82147717/100000000)*D -
    (16398402111/10000000000)*(1+(154867/100000-1)*(321195/1000000)) -
    2*(82147717/100000000)^2*(1+(1336053/1000000)*(321195/1000000)) >
    8/10000000000000 := by grind
#print axioms factor
#print axioms ode
#print axioms eta
