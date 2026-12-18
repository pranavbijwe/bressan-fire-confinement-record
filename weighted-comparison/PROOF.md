# A lower bound of 1.6398402111 for the fire confinement speed

Pranav Bijwe · 18 December 2026

Consider [Bressan's fire blocking problem](https://bpb-us-e1.wpmucdn.com/sites.psu.edu/dist/c/168431/files/2023/07/prize2.pdf).
The fire starts from a nonempty bounded open subset of the plane and
spreads at unit speed along paths avoiding the barriers in the sense of
[Bressan and Talamini, §1, (1.1)–(1.2)](https://arxiv.org/pdf/2610.36919v1#page=2).
The rectifiable barriers satisfy $\gamma(a)\subseteq\gamma(b)$ for
$a<b$ and $\mathcal H^1(\gamma(a))\le\lambda a$. They may have
arbitrarily many components, and construction may switch freely
between locations.

**Theorem.** If $\lambda\le 1.6398402111$, no such strategy keeps
the reachable sets uniformly bounded. More precisely, at each time
$a>0$ the reachable set contains a Lebesgue measurable set $S_a$ with

$$
|S_a|>(0.82147717)^2 a^2.
$$

Every terminating decimal in this proof denotes a rational number.
We use the constants

$$
\lambda_0=1.6398402111,\quad \alpha=1.54867,\quad
A=1.336053,\quad k=0.321195,\quad t=0.82147717 .
$$

The proof builds on the two-time perimeter comparison of
[Bressan and Talamini, §4](https://arxiv.org/pdf/2610.36919v1#page=7).
We pair times in the fixed ratio $k$ and weight the earlier area
derivative by $A$. Before a hypothetical first crossing of the
quadratic bound, the area at each of the two times
exceeds the comparison value. A chord and a derivative bound for the
weighted double-bubble profile convert the two excesses into a lower
bound for the weighted sum of the area derivatives. An integrating
factor then gives a contradiction. The proof covers all times in the
comparison interval by verifying uniform estimates on eight subintervals.

## 1. The fire inequalities

### Measurable sets inside the fire

Restrict the initial fire to an open disk $D_0$ contained in it.
Any admissible path starting in this disk is also admissible for the
original initial fire. We can also enlarge the barriers to nested
Borel barriers. For each positive rational $q$, take a Borel hull
$H_q$ of $\gamma(q)$ of the same one-dimensional Hausdorff measure.
Intersect it with a countable union of Lipschitz images and a Borel
null cover of the rectifiability remainder so that it remains
rectifiable. Put

$$
\Gamma(a)=\bigcap_{q\in\mathbb Q,\ q>a}H_q .
$$

These Borel sets are nested, contain $\gamma(a)$, and have length at
most $\inf_{q>a}\lambda_0 q=\lambda_0 a$. Each is rectifiable as a
subset of any of its defining hulls. The enlargement can only remove
paths. We use $\gamma$ for the enlarged strategy from here on.

Let $R_a$ be the endpoints at time $a$ of absolutely continuous paths
starting in $D_0$, with speed at most one almost everywhere, avoiding
$\gamma(\tau)$ at every time $\tau$ including the endpoints. Define

$$
v(x)=\inf\{a>0:x\in R_a\},\qquad
E_b=\{x:v(x)<b\},\qquad F(b)=|E_b|,
$$

where $\inf\varnothing=+\infty$. By [De Lellis and Robyr, Definition 3
and Theorem 1](https://www.math.ias.edu/delellis/sites/math.ias.edu.delellis/files/Obs_Ham.pdf#page=3),
$v$ is measurable. For each $q>0$, $v\wedge q$ is locally a special
function of bounded variation. Its jump set lies in $\gamma(q)$ up to
a length-null set, and its absolutely continuous gradient has magnitude
at most one almost everywhere. Their hypotheses H1 and H2 apply with
cost density $1/\lambda_0$, H3 with the constant closed unit disk of
velocities and Hamiltonian $|p|-1$, and H4 with $D_0$. We use the
membership of the minimum-time function in their class
$\mathcal S_\gamma$ for every admissible strategy. No completeness
hypothesis is needed.

The sets $E_b$ are nested and bounded by the radius-$b$ neighborhood
of $D_0$. If $x\in E_b\setminus\gamma(b)$, there is some arrival at
$x$ strictly before $b$. The path can wait there until $b$ since the
walls are nested. Since the barrier has finite length and hence zero
planar area, $S_b=E_b\setminus\gamma(b)$ is a measurable subset
of $R_b$ of area $F(b)$. Also $D_0\setminus\gamma(b)\subset E_b$
by waiting to $b/2$. In particular $F(b)\ge |D_0|$ for $b>0$.
The strict sublevels make $F$ nondecreasing and left continuous.
No measurability of the full endpoint sets is needed.

### Coarea and rational later times

Write $\ell=\mathcal H^1$, $P$ for perimeter and $\partial^*$ for
the reduced boundary.
For each rational $q>0$, almost every $b\in(0,q)$ satisfies

$$
P(E_b)<\infty,\qquad
F'(b)\ge\ell(\partial^*E_b\setminus\gamma(q)).
\tag{1}
$$

To see this, fix $0<a<c<q$ and clip $v\wedge q$ to $[a,c]$.
By the chain rule for functions of bounded variation, the clipped
function has no Cantor part, its jumps lie on the original jump set
up to a length-null set, and its absolutely continuous gradient
vanishes almost everywhere outside $\{a<v<c\}$. Its variation off
$\gamma(q)$ is at most $F(c)-F(a)$. Coarea on the complement of
$\gamma(q)$ gives

$$
\int_a^c\ell(\partial^*E_b\setminus\gamma(q))\,db
\le F(c)-F(a).
$$

One may work in a ball strictly containing the radius-$q$
neighborhood of $D_0$. Unrestricted coarea there gives the finite
perimeter assertion. Strict sublevels and complements of strict
superlevels agree up to planar null sets for almost every level.
Differentiation gives (1). Remove the union of the exceptional sets
in $(0,q)$ over all positive rational $q$, and also the null set
where $F$ is not differentiable. At every remaining time $b$,
called a good time, (1) holds simultaneously for every rational $q>b$.
This gives a version of the free-front estimate in
[Bressan and Talamini, Proposition 2.1](https://arxiv.org/pdf/2610.36919v1#page=5)
suited to strict sublevels.

### Counting the barrier at two times

Take good times $a<b$ and rationals $a<q<b<h$. Put

$$
U=\partial^*E_a\cap\gamma(q),\qquad
V=\partial^*E_b\cap\gamma(h),\qquad
I=\partial^*E_a\cap\partial^*E_b.
$$

Let $u=\ell(U\setminus V)$, $z=\ell(V\setminus U)$,
$j=\ell(U\cap V)$ and $i=\ell(I)$. Then $j\le i$,
$u+z+j\le\lambda_0 h$ and $u+j\le\lambda_0 q$ by nesting.
Using $1<A<\alpha<A+1$, we get

$$
\begin{aligned}
A\ell(U)+\ell(V)-(A+1-\alpha)i
&\le u+z+j+(A-1)u+(\alpha-1)j\\
&\le u+z+j+(\alpha-1)(u+j)\\
&\le\lambda_0[h+(\alpha-1)q].
\end{aligned}
$$

Write

$$
Q=A P(E_a)+P(E_b)-(A+1-\alpha)\ell(I).
$$

Use (1) at both good times, then let $q\downarrow a$ and
$h\downarrow b$ through rationals. The one-time estimate follows
from (1) and planar isoperimetry in the same way. We obtain

$$
\begin{aligned}
A F'(a)+F'(b)&\ge Q-\lambda_0[b+(\alpha-1)a],\\
F'(b)&\ge 2\sqrt{\pi F(b)}-\lambda_0 b.
\end{aligned}
\tag{2}
$$

This uses the cumulative wall budget at the two times, with no bound
on the amount added in the intervening time.

## 2. The ordinary weighted comparison for finite perimeter

The phases $\Omega_1=E_a$, $\Omega_2=E_b\setminus E_a$ and
$\Omega_0=\mathbb R^2\setminus E_b$ form a finite-perimeter
partition. Let $L_{ij}$ denote the common reduced-boundary length
of phases $i,j$. Almost every interface point belongs to exactly
two reduced boundaries by the structure theorem for such partitions.
In particular $\ell(I)=L_{10}$ and
$Q=\alpha L_{10}+A L_{12}+L_{20}$.

Write $D_{\alpha,A}(m,n)$ for the energy of the standard planar double
bubble of areas $m,n$ with exterior weights $\alpha,1$ and interface
weight $A$. Set

$$
G(M,V)=D_{\alpha,A}(M,V-M)=\sqrt V\,g(M/V),\qquad
g(\xi)=D_{\alpha,A}(\xi,1-\xi).
$$

The scaling follows by dilating lengths. The comparison we need is

$$
Q\ge G(F(a),F(b)).
\tag{3}
$$

Here is the passage from [Lawlor, Theorem 9.1](https://arxiv.org/pdf/1212.4580#page=16)
to the bounded finite-perimeter chambers in (3). Lawlor's statement
concerns open chambers with piecewise smooth boundaries. Our weights
satisfy the strict triangle inequalities. A common positive rescaling
of the weights leaves the comparison unchanged. Choose a ball
$B_R$ containing both chambers and label the three phases by distinct
coordinate vectors on $B_{R+3}$. This finite partition defines a
finite-valued special function of bounded variation. Apply
[Braides, Conti and Garroni, Theorem 2.1](https://arxiv.org/pdf/2105.14530#page=4)
and [Corollaries 2.4–2.5](https://arxiv.org/pdf/2105.14530#page=9).
Their polyhedral partitions converge locally in $L^1$ and the lengths
of all pairwise interfaces converge inside the domain. This controls
the weighted sum jointly.

The approximate chambers occupy area tending to zero in the annulus
$R+1<|x|<R+2$. Integrating in radius, choose a circle there meeting
their union in length tending to zero, avoiding vertices and tangencies.
Clip both chambers at this circle and declare the outside to be phase
zero. The added cost tends to zero, and removed interfaces only reduce
cost. The finite planar subdivision gives open representatives by
joining equal-labelled faces across artificial edges. Vertices have
zero length. The resulting piecewise smooth chambers have areas
$m_j,n_j$ tending to the prescribed $m,n$ and energies with upper limit
at most $Q$.

For positive $m,n$ dilate this pair by
$d_j=\min(1,\sqrt{m/m_j},\sqrt{n/n_j})\to1$. Place a separate small
open disk in the exterior for each positive remaining area deficit,
disjoint from the pair and each other. The additional energy is
$2\sqrt\pi(\alpha\sqrt{m-d_j^2m_j}+\sqrt{n-d_j^2n_j})\to0$. Lawlor's
comparison at the exact areas now gives (3). A zero chamber is handled
by ordinary isoperimetry. This argument needs only the unrestricted
area comparison. No distance or obstacle constraint is involved.

## 3. The signed-angle profile and its slopes

Define $\phi,\chi\in(0,\pi)$ by

$$
\cos\phi=\frac{\alpha^2+A^2-1}{2A\alpha},\qquad
\cos\chi=\frac{\alpha^2-A^2-1}{2A}.
$$

The triangle inequalities ensure both angles exist. The cosine laws
and positivity of the sines give $\alpha e^{i\phi}=A+e^{i\chi}$,
so $0<\phi<\chi<\pi$. For $-\phi<\theta<\pi-\chi$ put

$$
u=\pi-\phi-\theta,\quad y=\theta+\chi,\quad
f(z)=z-\sin z\cos z,\quad
S(z)=\frac{f(z)}{\sin^2 z},\quad L(z)=\frac z{\sin z},
$$

with $S(0)=0$ and $L(0)=1$. Use triple junctions at $(0,\pm1)$.
Take the separator with signed half-angle $\theta$, the left
exterior with half-angle $u$ and the right exterior with half-angle
$y$. At the top junction the outward-going tangents are
$(\sin\theta,-\cos\theta)$, $(-\sin u,-\cos u)$ and
$(\sin y,-\cos y)$. Their weighted sum with coefficients $A,\alpha,1$
vanishes because multiplying the complex identity by $e^{i\theta}$ gives

$$
\alpha\sin u=\sin y+A\sin\theta,\qquad
\alpha\cos u=-\cos y-A\cos\theta .
$$

The three arcs are ordered by $-u<\theta<y$ since their signed
horizontal displacements at the arc midpoints are $\tan(z/2)$
for $z=-u,\theta,y$ respectively. They meet only at the two
endpoints. This is the standard
configuration of [Lawlor, Definition 6.1 and Proposition 6.2](https://arxiv.org/pdf/1212.4580#page=6).

For a chord of half-length one, signed sector minus triangle gives
segment area $S(z)$ and arc length $2L(z)$. The first area, total
area and energy therefore equal

$$
N=S(u)+S(\theta),\quad H=S(u)+S(y),\quad
J=2[\alpha L(u)+L(y)+A L(\theta)].
$$

Thus $\xi=N/H$ and $g(\xi)=J/\sqrt H$. Both chamber areas are
positive since $S$ is odd and strictly increasing on $(-\pi,\pi)$,
as follows from $S'(z)=2(\sin z-z\cos z)/\sin^3 z$ for $z\ne0$
and $S'(0)=2/3$. The map $\theta\mapsto\xi$
is continuous and injective by uniqueness of the standard bubble at
fixed areas after rescaling to total area one. The shape determines
the signed angle. At the two ends $S(u)$ and $S(y)$ respectively
diverge while the other terms stay finite. Hence $\xi$ decreases
strictly from $1$ to $0$. Since $H\sin^2 u\to\pi$ at the first
end and $H\sin^2 y\to\pi$ at the other, $J/\sqrt H$ tends to
$2\alpha\sqrt\pi$ and $2\sqrt\pi$ respectively, the disk energies.

Using $2L'(z)=\sin z\,S'(z)$, $L(z)=\sin z\,S(z)+\cos z$ and the
two components of force balance gives

$$
J'=A\sin\theta\,N'+\sin y\,H',\qquad
J/2=A\sin\theta\,N+\sin y\,H.
$$

Differentiating $J/\sqrt H$ yields
$d(g(\xi))/d\theta=A\sin\theta\sqrt H\,d\xi/d\theta$. Integrate this
identity and use monotone substitution to get the following relations
without assuming differentiability of the inverse angle function.

$$
g'(\xi)=A\sin\theta\sqrt H,\qquad
\frac{g(\xi)}2-\xi g'(\xi)=\sin y\sqrt H,\qquad
g(\xi)=2\sqrt H(A\xi\sin\theta+\sin y).
\tag{4}
$$

The identity $S'(z)=2-2\cot(z)S(z)$ away from zero gives
$H'/2=S(u)\cot u-S(y)\cot y$. Differentiating the two factors
in (4) and using $u+\theta=\pi-\phi$, $y-\theta=\chi$ and
$u+y=\pi+\chi-\phi$ gives

$$
\begin{aligned}
\frac{d}{d\theta}(A\sin\theta\sqrt H)
 &=\frac{A}{\sqrt H}
\left[\frac{\sin\phi\,f(u)}{\sin^3 u}
+\frac{\sin\chi\,f(y)}{\sin^3 y}\right]>0,\\
\frac{d}{d\theta}(\sin y\sqrt H)
 &=-\frac{\sin(\chi-\phi)\,f(u)}{\sin^3 u\sqrt H}<0 .
\end{aligned}
$$

The signs use $0<u,y<\pi$ and $f'(z)=2\sin^2 z$. Because $\xi$
decreases, $g$ is concave and $\sin y\sqrt H$ is increasing in
$\xi$. Its limit at $\xi=0$ is $\sqrt\pi$ by $y\to\pi$. Thus,
differentiating $G$ with $M$ fixed and $\xi=M/V$, we obtain

$$
G_V(M,V)=\frac{g(\xi)/2-\xi g'(\xi)}{\sqrt V}
=\frac{\sin y\sqrt H}{\sqrt V}
\ \ge\ \frac{\sqrt\pi}{\sqrt V}.
\tag{5}
$$

## 4. Area excess at a first crossing

Suppose $F(a)\le t^2a^2$ at some positive time and let $T$ be the
infimum of such times. The disk lower bound gives $T>0$. Monotonicity
and a sequence of such times tending to $T$ give $F(T)\le t^2T^2$.
Approaching from below gives $F(T^-)\ge t^2T^2$. Thus
$F(T^-)=F(T)=t^2T^2$. For $0<z<1$ put

$$
Y(z)=F(zT)/T^2,\qquad B(z)=Y(z)-t^2z^2,\qquad
\delta=t^2-\sqrt\pi t+\lambda_0/2.
$$

Then $B(z)>0$, $B(1^-)=0$ and $Y(z)\le t^2$. The derivative
measure of the nondecreasing function $Y$ has nonnegative singular
part. Subtracting $t^2z^2$ leaves that singular part unchanged, so
all jumps of $B$ are upward. Almost everywhere $Y'(z)=F'(zT)/T$.
Subtract $2t^2z$ from the one-time bound in (2) and use
$\sqrt{Y}-tz=B/(\sqrt{Y}+tz)$ to obtain the measure inequalities

$$
dB\ \ge\ \left[\frac{2\sqrt\pi B}{\sqrt Y+tz}-2\delta z\right]dz.
$$

Since $2t<\sqrt\pi$ and $\sqrt Y\le t$, this strengthens to

$$
dB\ \ge\ \left[\frac{4B}{1+z}-2\delta z\right]dz.
$$

Multiply by $(1+z)^{-4}$ and integrate the resulting inequality for
$d[(1+z)^{-4}B]$ to the terminal left trace. The continuous bound
applies also to both one-sided traces at any interior jump. We obtain

$$
0\le B(z)\le 2\delta(1+z)^4\int_z^1\frac{x}{(1+x)^4}\,dx
=\frac{\delta}{6}(1-z^2)(1+4z+z^2)=:C(z).
\tag{6}
$$

Indeed the numerator $P(z)=1+4z-4z^3-z^4$ satisfies $P(1)=0$ and
$(1+z)P'(z)-4P(z)=-12z(1+z)$. The factorization gives
$C(z)\le 5\delta/6<\delta$ on $[0,1]$. For the parameters of this
theorem, §7 verifies $0.03871447<\delta<0.03871448<t^2k^2$ and
$\sqrt\pi>2t$. We use the full interval enclosure for $\delta$ when
evaluating $C$.

## 5. Uniform estimates over the time interval

Pair the earlier time $krT$ with the later time $rT$ for $k<r<1$.
Put
$$
M_0=t^2 k^2r^2,\quad V_0=t^2r^2,\quad
M=Y(kr),\quad V=Y(r),\quad D=g(k^2).
$$

Partition $[k,1]$ at the points
$$
r_j=k+(1-k)j/n,\qquad 0\le j\le n,\qquad n=8.
$$
On each interval $[r_j,r_{j+1}]$, define
$$
w_j=\frac{C(kr_j)}{(tr_j)^2}.
$$
Since
$$
\frac{(1-k^2r^2)(1+4kr+k^2r^2)}{r^2}
=r^{-2}+4k/r-4k^3r-k^4r^2
$$
decreases on $r>0$, (6) gives the uniform estimate
$$
0\le\frac{M-M_0}{V_0}
=\frac{B(kr)}{V_0}
\le\frac{C(kr)}{(tr)^2}\le w_j .
\tag{7}
$$
At the endpoints of the time domain we use interior traces. The
finite checks in §7 verify $w_j>0$ and $k^2+w_j<1$ for every $j$.
In particular $M<V_0$. The fraction $M/V_0$ lies on the segment
from $k^2$ to $k^2+w_j$ at interpolation fraction $B(kr)/(w_jV_0)$.
Concavity of $g$ and multiplication by $\sqrt{V_0}=tr$ yield
$$
G(M,V_0)\ge trD+
\frac{g(k^2+w_j)-D}{trw_j}B(kr).
\tag{8}
$$

For the later time, (6) gives
$V-V_0\le C(r)\le\delta<t^2k^2\le V_0$.
Integrating (5) from $V_0$ to $V<2V_0$ gives
$$
G(M,V)-G(M,V_0)
\ge\frac{2\sqrt\pi}{\sqrt V+\sqrt{V_0}}B(r)
\ge \frac{2\sqrt\pi}{(1+\sqrt2)tr}B(r).
\tag{9}
$$

Let $c_j$ be any positive number satisfying
$$
c_j\le\min\left\{
\frac{2\sqrt\pi}{(1+\sqrt2)t},
\frac{k[g(k^2+w_j)-D]}{Atw_j}
\right\}.
\tag{10}
$$
Section 7 specifies how to choose the $c_j$ by interval arithmetic.
Define $c(r)=c_j$ on each open subinterval. The values at the
finitely many division points do not affect integration. Adding (8)
and (9) and using the nonnegative excesses gives
$$
G(M,V)\ge trD+\frac{c(r)}r\left[\frac A k B(kr)+B(r)\right].
\tag{11}
$$

## 6. The integrating factor

Set
$$
\eta=tD-\lambda_0[1+(\alpha-1)k]-2t^2(1+Ak),
\qquad W(r)=\frac A k B(kr)+B(r).
$$

For almost every $r\in(k,1)$, both $krT$ and $rT$ are good times
from §1, since the two affine maps have nonzero slopes. Applying
(2) and (3) at this pair and dividing by $T$ gives, by scaling,
$$
A Y'(kr)+Y'(r)
\ge G(M,V)-\lambda_0 r[1+(\alpha-1)k].
$$

The absolutely continuous part of the derivative of $A B(kr)/k$
has density $A B'(kr)$. The singular parts of both terms of $W$
remain nonnegative after the positive dilations. Subtracting the
quadratic derivatives and using (11) therefore gives
$$
\begin{aligned}
dW&\ge [A Y'(kr)+Y'(r)-2t^2(1+Ak)r]\,dr\\
  &\ge [\eta r+c(r)W(r)/r]\,dr.
\end{aligned}
\tag{12}
$$

Define the positive Lipschitz function
$$
\rho(r)=\exp\left(\int_r^1\frac{c(x)}x\,dx\right).
$$
We need two strict inequalities, established in §7,
$$
\eta>0,\qquad
\log\rho(k)=\sum_{j=0}^{n-1}c_j\log(r_{j+1}/r_j)>\log(A/k).
\tag{13}
$$
Since $\rho'=-c\rho/r$ almost everywhere, the product rule for
functions of bounded variation gives $d(\rho W)\ge\eta r\rho(r)\,dr$.
There is no jump of $\rho$ at any division point. Integrating over
the open interval $(k,1)$ yields
$$
0<\eta\int_k^1r\rho(r)\,dr\le W(1^-)-\rho(k)W(k^+).
$$
But $B(1^-)=0$ and all jumps of $B$ are upward. Hence
$$
W(1^-)=\frac A k B(k^-),\qquad
W(k^+)=\frac A k B((k^2)^+)+B(k^+)\ge B(k^-)\ge0.
$$
The right side of the integral inequality is at most
$[A/k-\rho(k)]B(k^-)\le0$ by (13), a contradiction.

This excludes a first crossing. Consequently $F(b)>t^2b^2$ for
every $b>0$. By §1 the measurable subset $E_b\setminus\gamma(b)$
of that area is reachable even with the original walls and initial fire.
No fixed bounded region can contain all these subsets.

## 7. Interval certificate and reproduction

Two independent verifiers are included, both using python-flint 0.9.0
with outward-rounded Arb arithmetic and the exponent-4 bound (6) on
eight equal subintervals. The first is
[referee32/arb32.py](referee32/arb32.py), which uses 180-bit precision
and 80 certified bisections per profile angle. The second is
[referee32b/verify.py](referee32b/verify.py), which uses 160-bit
precision, 78 certified bisections, and evaluates the direct arc energy
$J/\sqrt H$ on the final angle bracket. Run both from this directory
with assertions enabled and python-flint 0.9.0 (do not use `-O` or set
`PYTHONOPTIMIZE`):

```sh
python3 -B referee32/arb32.py 8
python3 -B referee32b/verify.py 8
```

The recorded outputs are [logs/arb32_n8.log](logs/arb32_n8.log) and
[logs/verify_n8.log](logs/verify_n8.log). Here is the full verification
procedure.

1. Read the five rational parameters from decimal strings into
   intervals. Compute $\phi,\chi$ by evaluating
   $\mathrm{acos}$ at each of their specified cosines.
   Verify $1<A<\alpha<2$, $\alpha<A+1$, $0<\phi<\chi<\pi$,
   $2t<\sqrt\pi$ and $0<\delta<t^2k^2$.
2. For each requested $\xi$, bracket the zero of $N-\xi H$.
   Certified bisection from a fixed initial bracket (with floating-point
   guesses used only to propose centers) and interval evaluation give
   strictly positive sign at the lower endpoint and strictly negative
   sign at the upper endpoint, including the entire uncertainty in
   $\xi$. The upper endpoint is checked to be below $\pi-\chi$. By §3
   the bracket contains the unique required angle. The profile is
   evaluated on the whole bracket using (4), or directly as $J/\sqrt H$
   in the second verifier.
3. First enclose $D=g(k^2)$ and verify $\eta>0$. Then for each
   $j=0,\ldots,7$, enclose $r_j,r_{j+1}$ and $w_j$ using (6).
   Verify $0<w_j$ and $k^2+w_j<1$. Enclose $g(k^2+w_j)$ by step 2.
   Take $c_j$ to be the smaller of the two lower endpoints in (10)
   and check $c_j>0$. Accumulate the interval product of this fixed
   lower value and $\log(r_{j+1}/r_j)$. The logarithms are positive,
   so this choice provides the required lower bound. The reported
   sum is the integral for these specific lower coefficients.
4. Compare the lower endpoint of the sum with the upper endpoint
   of $\log(A/k)$. This uses the exact logarithmic integral of the
   piecewise constant coefficients against $dr/r$. Inequality (7)
   holds everywhere on each subinterval, so there is no quadrature
   error or interpolation assumption for the time dependence.

The resulting enclosures, rounded outward and covering both verifier
runs, are:

| Quantity | Lower bound | Upper bound |
|---|---:|---:|
| $\delta$ | 0.03871447298374365 | 0.03871447298374366 |
| $D$ | 4.6960023209747112 | 4.6960023209747113 |
| $\eta$ | 8.18345 × 10⁻¹³ | 8.18347 × 10⁻¹³ |
| $\log\rho(k)$ | 1.45224778364975246504 | 1.45224778364975246505 |
| $\log(A/k)$ | 1.4254266086421241252112038113 | 1.4254266086421241252112038114 |
| $\log\rho(k)-\log(A/k)$ | 0.0268211750076283398 | 0.0268211750076283399 |

In particular $\eta>8.18\cdot10^{-13}$ and the logarithmic margin
exceeds $0.02682117$. These are the two strict signs needed in (13).
The recorded 8-slab outputs are [logs/arb32_n8.log](logs/arb32_n8.log)
and [logs/verify_n8.log](logs/verify_n8.log).

Two Lean 4.37.0 files check rational arithmetic and polynomial
identities, with no analytic content formalized. The file
[referee32/Check32.lean](referee32/Check32.lean) verifies the
factorization and differential identity for $P(z)$ and the rational
implication $D\ge4.6960023209747112\Rightarrow\eta>8\cdot10^{-13}$.
The file [referee32b/Arithmetic.lean](referee32b/Arithmetic.lean)
verifies the rational parameter inequalities, $2t<\sqrt\pi$ via
rational bounds, the $\delta$ bounds, $\eta>8.18\cdot10^{-13}$, and
the logarithmic margin $>0.02681$. They can be checked with Lean
4.37.0, the toolchain pinned in [lean-toolchain](lean-toolchain)
(`leanprover/lean4:v4.37.0`; [replay.sh](replay.sh) verifies the
version):

```sh
lean referee32/Check32.lean
lean referee32b/Arithmetic.lean
```

The rerun logs are [logs/Check32.lean.log](logs/Check32.lean.log)
and [logs/Arithmetic.lean.log](logs/Arithmetic.lean.log); both use
only the standard axioms `propext`, `Classical.choice`, and
`Quot.sound`. The interval arithmetic depends on python-flint. The
interpretation of its bounds, the geometric and measure-theoretic
arguments, and the passage from the cited results to the theorem are
given by the written proof.
