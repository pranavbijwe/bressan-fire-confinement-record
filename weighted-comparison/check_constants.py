from fractions import Fraction as F

# Polynomial helpers: coefficients low to high.
def mul(p, q):
    r = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return r

def add(p, q):
    n = max(len(p), len(q))
    r = [(p[i] if i < len(p) else F(0)) + (q[i] if i < len(q) else F(0)) for i in range(n)]
    while len(r) > 1 and r[-1] == 0:
        r.pop()
    return r

def scale(p, c):
    return [c * a for a in p]

def deriv(p):
    return [F(i) * p[i] for i in range(1, len(p))]

def sub(p, q):
    return add(p, scale(q, F(-1)))

# C numerator P(z) = (1-z^2)(1+4z+z^2) = 1+4z-4z^3-z^4.
P = mul([F(1), F(0), F(-1)], [F(1), F(4), F(1)])
assert P == [F(1), F(4), F(0), F(-4), F(-1)]
assert add(mul([F(1), F(1)], deriv(P)), scale(P, F(-4))) == [F(0), F(-12), F(-12)]
assert P[0] == 1 and P[1] == 4  # C <= 5 delta / 6 on [0,1] from P = 1+4z-4z^3-z^4 <= 5

# Check d/dz [2(1+z)^4 I(z)] = (1/3)P(z) where I'(z) = -z/(1+z)^4.
# Equivalently d/dz[(1/6)P(z)] = (4/3)P(z)/(1+z) - 2z.
lhs = scale(deriv(P), F(1, 6))
rhs = sub(scale(P, F(2, 3)), [F(0), F(2)])  # (2/3)P/(1+z) - 2z
# Multiply identity by 6(1+z) and compare polynomials.
lhs2 = mul([F(1), F(1)], scale(lhs, F(6)))
rhs2 = sub(scale(P, F(4)), mul([F(1), F(1)], scale([F(0), F(2)], F(6))))
assert lhs2 == rhs2

# Rational parameter checks matching referee32b/Arithmetic.lean.
a = F(154867, 100000)
A = F(1336053, 1000000)
k = F(321195, 1000000)
t = F(82147717, 100000000)
lam = F(16398402111, 10000000000)
slo = F(1772453850905, 1000000000000)
shi = F(1772453850906, 1000000000000)
delta = lambda s: t * t - s * t + lam / 2
assert 1 < A < a < A + 1 and 0 < k < 1 and 0 < t and 2 * t < slo
assert 0 < delta(shi) and delta(slo) < t * t * k * k
assert delta(slo) < F(38714473, 1000000000) and F(38714472, 1000000000) < delta(shi)
Dlo = F(46960023209747112, 10000000000000000)
eta = t * Dlo - lam * (1 + (a - 1) * k) - 2 * t * t * (1 + A * k)
assert eta > F(818, 1000000000000000) > 0
assert F(1452247, 1000000) - F(1425427, 1000000) > F(2681, 100000)
print("check_constants: all exact polynomial and rational checks PASS")
print("delta(slo) =", float(delta(slo)), "delta(shi) =", float(delta(shi)))
print("t^2 k^2 =", float(t*t*k*k), "eta(Dlo) =", float(eta))
