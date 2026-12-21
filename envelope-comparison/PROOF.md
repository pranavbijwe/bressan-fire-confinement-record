# A lower bound of 1.6616 for planar fire confinement

**Claim.** Suppose the initial fire contains a nonempty open disk. At each time $b\ge 0$ the barrier $\gamma(b)$ is rectifiable, the barriers increase by inclusion, and their lengths satisfy $\mathcal H^1(\gamma(b))\le 1.6616\,b$. Paths are absolutely continuous, move at speed at most one almost everywhere, and avoid the barrier at every corresponding time, including the endpoints. Then for **every** $b>0$ the reachable set at time $b$ contains a measurable subset of area greater than $0.765625\,b^2$. In particular, no such strategy confines the fire.

This is a computer-assisted argument for the planar confinement problem. It uses a cumulative length budget and allows disconnected walls. Sections 1–7 give the mathematical reduction and Section 8 describes the finite arithmetic checks and their scope.

We use two times in a fixed ratio. Shared blocked boundary costs less than two independent walls. The later fire must also lie near the convex hull of the earlier fire. We exploit this distance constraint to improve a weighted double-bubble estimate, then compare a weighted sum of two area excesses with an explicit function at the last time of an interval.

All terminating decimals used as parameters are exact. Fix

$$
\begin{aligned}
\lambda&=1.6616,& \alpha&=1.34,& A&=1.0001,& c&=\alpha-A=0.3399,\\
k&=0.405,& t&=0.875,& m_0&=k^2=0.164025,& d&=(1-k)/t=0.68,\\
C_0&=4.619295,& G_M&=2.161,& G_V&=1.44,& L&=0.060.
\end{aligned}
$$

Set

$$
\begin{aligned}
\text{cap}&=C_0+L=4.679295, & M&=0.24, & U&=1.065,\\
\text{split}&=m_0+\frac{L}{G_M}=\frac{16578321}{86440000}, &
C&=\frac{kG_M}{At}=\frac{350082}{350035},\\
D&=\frac{G_V}{t}=\frac{288}{175}, &
b_{\min}&=\frac{L}{Ct}=\frac{20002}{291735},\\
v_*&=\frac{3+m_0}{4}=\frac{126561}{160000}, &
\eta&=tC_0-\lambda[1+(\alpha-1)k]-2t^2(1+Ak)=\frac{20063}{1600000000}.
\end{aligned}
$$

The exact rational identities and strict inequalities used below are verified in `verify_scalars_terminal.py` and `AuditV23.lean`.

## 1. Area and the cost of two boundaries

Restrict the initial set to an open disk $D_0$. For every positive rational $q$ choose a Borel hull $H_q$ of the barrier at $q$ of equal length. It can be made rectifiable by intersecting it with a countable union of Lipschitz images together with a Borel null cover of the remainder. Replace each barrier by $\bigcap_{q>b} H_q$, with rational indices. These Borel barriers are nested, contain the originals, and have length at most $\inf_{q>b}\lambda q=\lambda b$. Both changes only remove paths. Keep the notation $\gamma$.

Let $v$ be the infimum of positive arrival times, with value $+\infty$ for an empty set. Use the actual strict sublevels

$$
E_b=\{v<b\},\qquad F(b)=|E_b|.
$$

By [De Lellis and Robyr, Definition 3 and Theorem 1](https://www.math.ias.edu/delellis/sites/math.ias.edu.delellis/files/Obs_Ham.pdf#page=3), $v$ is measurable and $v\wedge q$ is locally of special bounded variation for each $q>0$. Its jumps are on $\gamma(q)$ up to a length-null set, and its absolutely continuous gradient has norm at most one almost everywhere. We use membership in their solution class for an admissible strategy. The cost density is $1/\lambda$, the velocities form the closed unit disk, the Hamiltonian is $|p|-1$, and the initial disk has smooth boundary.

The sets $E_b$ are bounded by finite propagation. They increase with $b$ and are unions of the earlier sublevels, so $F$ is nondecreasing and left continuous. Waiting gives $D_0\setminus\gamma(b)\subset E_b$. Each point in $E_b\setminus\gamma(b)$ can likewise be reached and held until $b$ by nesting. Thus $F(b)\ge |D_0|$, and the latter measurable subset of the reachable set has area $F(b)$ because the wall has zero area.

Write $P$ for perimeter, $\partial^*$ for reduced boundary and $\ell=\mathcal H^1$. For rational $q$ clip $v\wedge q$ to $[a,e]\subset(0,q)$. The BV chain rule gives no Cantor part and no jumps of positive length off $\gamma(q)$. The gradient is supported up to null sets on $a<v<e$. Coarea off the wall gives

$$
\int_a^e \ell(\partial^* E_b\setminus\gamma(q))\,db\le F(e)-F(a).
$$

One can work inside a ball strictly containing the radius-$q$ neighborhood of the disk. Level sets have zero area for almost every level. Unrestricted coarea gives finite perimeter almost everywhere. By differentiation and countability, at every time $b$ outside one null set, $F'(b)$ exists, $P(E_b)<\infty$ and $F'(b)\ge\ell(\partial^* E_b\setminus\gamma(q))$ for **all** rational $q>b$. Call these times good. Compare [Bressan and Talamini, Proposition 2.1](https://arxiv.org/pdf/2610.36919v1#page=5).

At good times $a<b$ put

$$
i=\ell(\partial^*E_a\cap\partial^*E_b),\qquad
Q=AP(E_a)+P(E_b)-(1-c)i .
$$

Choose rationals $q,h$ with $a<q<b<h$. Take the parts of the two reduced boundaries blocked at $q,h$ respectively. Write $u,z$ for lengths exclusive to the first and second blocked parts and $j$ for their overlap. Then $j\le i$, $u+z+j\le\lambda h$ and $u+j\le\lambda q$. Since $1<A<\alpha<A+1$,

$$
A(u+j)+(z+j)-(1-c)i
\le u+z+j+(\alpha-1)(u+j)
\le\lambda[h+(\alpha-1)q].
$$

Take the later rational times down to $a,b$. The one-time version uses planar isoperimetry. We obtain

$$
\begin{aligned}
A F'(a)+F'(b)&\ge Q-\lambda[b+(\alpha-1)a],\\
F'(b)&\ge 2\sqrt{\pi F(b)}-\lambda b .
\end{aligned}\tag{1}
$$

## 2. The V23 exact envelope and terminal comparison

Define the coordinatewise nondecreasing target with one cap on the combined increment

$$
\mathcal T(m,V)=C_0+\min\{G_M(m-m_0)+G_V(V-1),\,L\},
\qquad C_0+L=4.679295.
$$

The geometric assertion proved in Sections 3–7 applies at good times $a=kb$, with length unit $tb$. If $m_{\rm raw}=F(a)/(tb)^2>m_0$ and $V_{\rm raw}=F(b)/(tb)^2>1$, then

$$
Q/(tb)\ge\mathcal T(m_{\rm raw},V_{\rm raw}).\tag{2}
$$

First see why this suffices. Suppose $F(b)\le t^2 b^2$ somewhere and let $T$ be the infimum of these times. The disk gives $T>0$. A violating sequence tending to $T$ from above or at $T$ gives the upper bound by monotonicity. Approach from below and use left continuity for the reverse inequality. Hence for $0<z\le1$,

$$
Y(z)=F(zT)/T^2\le t^2,\qquad B(z)=Y(z)-t^2z^2,\qquad B(1^-)=0,
$$

with $B>0$ in the interior. The singular part of $dB$ is nonnegative. Put $\delta=t^2-\sqrt\pi\,t+\lambda/2$. By (1),

$$
dB\ge\left(\frac{2\sqrt\pi\,B}{\sqrt Y+tz}-2\delta z\right)dz\ge\left(\frac{4B}{1+z}-2\delta z\right)dz. \tag{2a}
$$

### Exact one-time integral envelope

The following replacement for the old quartic C4 bound uses the exact quadratic completion of the right side of (1). Since $2\lambda>\pi$, set

$$
u=\frac{\sqrt\pi}{2},\qquad j=\sqrt{\frac{\lambda}{2}-\frac{\pi}{4}}>0,\qquad Q(x)=(x-u)^2+j^2>0.
$$

For $y=\sqrt Y$ and $x=y/z\in[t,t/k]$, equation (2a) gives $y'\ge\sqrt\pi-\lambda z/(2y)$ almost everywhere, hence

$$
x'_{\rm ac}=\frac{y'-x}{z}\ge-\frac{Q(x)}{xz}.
$$

All singular derivatives of $x$ are nonnegative. Define

$$
I(x)=\frac12\log\!\left(1+\left(\frac{x-u}{j}\right)^2\right)+\frac{u}{j}\arctan\!\left(\frac{x-u}{j}\right).
$$

Direct differentiation gives $I'(x)=x/Q(x)>0$ on $(0,\infty)$. By the BV chain rule, $d(I\circ x)\ge-dz/z$ as Radon measures on $(k,1)$, including jumps and the Cantor part. Integrating on the open interval $(z,1)$ for any $z\in[k,1)$ gives $I(x(1^-))-I(x(z^+))\ge\log z$; since $x$ has nonnegative singular derivative, $x(z^-)\le x(z^+)$. Therefore

$$
I(x(z\pm))\le I(t)+\log(1/z)\le I(t)+\log(1/k).
$$

The scalar check verifies

$$
I(t\sqrt{1+b_{\max}})-I(t)-\log(1/k)=0.0012450467\ldots>0,
\qquad b_{\max}=0.1081.
$$

Strict monotonicity of $I$ now yields

$$
\frac{B(z\pm)}{(tz)^2}<b_{\max}\qquad (z\in[k,1)),\qquad B(1^-)=0.\tag{2b}
$$

This argument uses neither $2t<\sqrt\pi$ nor numerical ODE propagation.

### Small-$b$ branch, including $E=0$

Let $E=B(k^-)\ge0$ and $b=E/(tk)^2\le L/(Ct)$. For $k<r<1$, take $a=krT,b=rT$ (both good almost everywhere by dilation) and set

$$
W(r)=\frac{A}{k}B(kr)+B(r).
$$

At $(krT,rT)$ the paired inequality (1) and estimate (2), after multiplication by $tr$ and subtraction of the quadratic terms, give the BV differential inequality

$$
dW(r)\ge\left[\eta r+\min\left\{\frac{CW(r)+(D-C)B(r)}{r},\,tLr\right\}\right]dr,
\tag{2c}
$$

with nonnegative singular part. Indeed, the exact identity

$$
C W(r)+(D-C)B(r)
=\frac{C A}{k}B(kr)+D B(r)
=\frac{G_M}{t}B(kr)+\frac{G_V}{t}B(r)
$$

matches the two target slopes, and $D>C$. Dropping the nonnegative term $(D-C)B(r)$ gives

$$
dW(r)\ge[\eta r+\Psi(r,W(r))]\,dr,\qquad
\Psi(r,w)=\min\{Cw/r,\,tLr\}.\tag{2d}
$$

Define $H(r)=(A/k)E r^C$ on $[k,1]$. Since $C<2$ and $E=b(tk)^2$,

$$
\frac{H(r)}{(tr)^2}
=\frac{A}{k}b\,k^2r^{C-2}
\le\frac{A}{k}k^C b\le b\le\frac{L}{Ct}.
$$

The inequality $(A/k)k^C<1$ is equivalent to $C\log(1/k)>\log(A/k)$, whose exact rational lower bound is positive (`loggap` $>2.136\times10^{-5}$ in the scalar check). Consequently $H' = CH/r\le tLr$, so $H'=\Psi(r,H)$. Let $a_*(r)$ be the measurable secant slope of $\Psi(r,\cdot)$ between $W(r)$ and $H(r)$, set to zero at equality; it lies in $[0,C/r]$. With $J(r)=\exp(-\int_k^r a_*(x)\,dx)\in(0,1]$, the BV product rule applied to (2d) gives

$$
d[J(W-H)]\ge J(r)\eta r\,dr.
$$

Integrating over $(k,1)$ and using $H(1^-)=W(1^-)=(A/k)E$ yields $W(k^+)<H(k)$. On the other hand,

$$
H(k)=\frac{A}{k}k^C E\le E\le B(k^+)\le W(k^+),
$$

where $B(k^+)\ge B(k^-)=E$ because $B$ has nonnegative jumps, and $B((k^2)^+)\ge0$. This contradiction excludes the small-$b$ branch, including $E=0$.

### Main-$b$ branch ($b_{\min}<b\le b_{\max}$)

Now $b>L/(Ct)$, so $E=b(tk)^2>0$. Set $f(r)=B(r)/E$ and $h(r)=W(r)/E$ on $[k,1)$. Then

$$
f(k^+)\ge1,\qquad h(k^+)\ge1,\qquad h(1^-)=\frac{A}{k},
$$

and $D_sf,D_sh\ge0$. From (2b), $\sqrt{t^2r^2+B(r)}\le tr\sqrt{1+b_{\max}}$, so (2a) and (2c) give

$$
\begin{aligned}
f'_{\rm ac}(r)&\ge\frac{a f(r)}{r}-\frac{2\delta r}{t^2k^2b},
& a&=\frac{2\sqrt\pi}{t(1+\sqrt{1+b_{\max}})}>0,\\
h'_{\rm ac}(r)&\ge\min\left\{\frac{Ch(r)+(D-C)f(r)}{r},\,
\frac{Lr}{tk^2b}\right\}.
\end{aligned}\tag{2e}
$$

In particular $h$ is nondecreasing.

Cover $[b_{\min},b_{\max}]$ by exact rational bins $[\mathrm{lo},\mathrm{hi}]$ and subdivide $[k,1]$ by rational cells $[r,s]$ of width $e=s-r$ with $e=(1-k)/N$. On a cell and bin, if $f(r^+)\ge F$ and $h(r^+)\ge H$, put

$$
\begin{aligned}
m&=\max\!\left(0,\,F-\frac{2\delta s e}{t^2k^2\,\mathrm{lo}}\right),\\
F_{\rm new}&=m\left(1+\frac{a e}{s}\right),\\
H_{\rm new}&=H+e\min\left\{
\frac{CH+(D-C)m}{s},\,
\frac{Lr}{tk^2\,\mathrm{hi}}\right\}.
\end{aligned}\tag{2f}
$$

Then $f(x)\ge m$ on the cell (by discarding $af/r\ge0$ and integrating the remaining loss), so integrating (2e) over the cell yields $f(s^-)\ge F_{\rm new}$; the $m=0$ case is immediate from $f>0$ on $(r,1)$. Likewise $h\ge H$ by monotonicity, and the cell slope is at least the minimum in (2f), giving $h(s^-)\ge H_{\rm new}$. Because $D_sf,D_sh\ge0$, the right traces at interior grid points dominate the left traces, so the induction propagates through $[k,1]$. At $s=1$ this produces $h(1^-)\ge H_N$, contradicting $h(1^-)=A/k$ whenever $H_N>A/k$.

The standalone script `verify_scalars_terminal.py` evaluates the exact rational partition with $(N,\text{bins})=(384,48)$ and again with $(768,96)$ in 256-bit Arb arithmetic. The final margins above $A/k$ are

$$
0.0060451321\ldots\quad\text{and}\quad0.0125486675\ldots,
$$

both strictly positive in every bin. This proves (2) and hence the claim by the opening argument.

## 3. Reduction to nested polygons

Work in the units of (2), denoting the scaled early and late sets by $E,D$ and the scaled cost by $Q_*$. Take the closed convex hull $K$ of the **actual** $E$, before changing any null sets. Write $p=P(K)$. It has interior by the disk bound. The later set lies in the closed $d$-neighborhood of $K$. Indeed a path ending before $a$ has endpoint in $E$, and otherwise its positions just before $a$ belong to $E$. Taking a limit and using speed one proves the assertion.

**Slice witnesses.** Every bounded finite-perimeter set $S$ containing $E$ almost everywhere has $P(S)\ge p$. Fix a projection direction. Almost every line normal to that direction meets the wall at $a$ in finitely many points by rectifiable coarea. Inside the projected disk, the disk minus the wall gives positive slice length. Between the disk projection and either extreme of the hull projection, choose an actual early endpoint projecting farther out. Its path crosses the line with strictly positive time left before $a$. From the crossing, continue a short positive distance along the line avoiding the time-$a$ wall on the open segment and at its far endpoint. This works even if the crossing point itself is blocked later, since it was admissible at departure. The resulting segment gives positive slice length in $E$. Fubini transfers the conclusion to $S$ for almost every line. One-dimensional variation is then at least two on almost every slice across the width. Integrate the directional BV slicing inequality over angles in $[0,\pi]$. The integral of absolute normal projection is two, and Cauchy's width formula gives $P(S)\ge p$.

Set $U=D\cup K$. Applying this result to $E$ and $D\cap K$, and perimeter submodularity to $D,K$, gives $P(E)\ge p$ and $P(U)\le P(D)$. The common reduced boundary lies in $K$, and $U=D$ off $K$. Splitting the late perimeter into fractions $c,1-c$ therefore gives

$$
Q_*\ge\mathcal E(K,U):=Ap+cP(U)+(1-c)|D\mathbf1_U|(\mathbb R^2\setminus K).\tag{3}
$$

Here $|D\mathbf1_U|$ denotes perimeter measure.

**Approximation.** Choose convex polygons $K_j$ strictly enclosing $K$ within distance $1/j$. Their areas and perimeters converge by convexity and the width formula. For each fixed $j$, approximate $U$ strictly in BV by polygonal regions $Z_i$ in the closed $(d+1/j)$-neighborhood of $K$. Strict convergence means convergence in area of symmetric difference and convergence of perimeters. To construct them, mollify the characteristic function with compactly supported kernels of shrinking radius. Each fixed level in $(0,1)$ gives convergence in measure of superlevel sets. Coarea bounds the average perimeter by $P(U)$ and lower semicontinuity gives pointwise lower limit at least $P(U)$. Fatou on the complementary levels thus allows regular levels in $[1/4,3/4]$ with converging perimeter. Compact regular boundaries are finite unions of smooth circles in the topological sense. Approximate each by sufficiently fine inscribed polygons and translate slightly to avoid vertex contacts and make crossings transverse to $\partial K_j$ **before** union.

Put $W_i=Z_i\cup K_j$. By submodularity and lower semicontinuity on intersections,

$$
\limsup_i P(W_i)\le P(U)+P(K_j)-P(U\cap K_j)\le P(U)+P(K_j)-p.
$$

Strict convergence on common compact support implies weak convergence of perimeter measures by local lower semicontinuity and convergence of total mass. Off $K_j$, $W_i$ agrees with $Z_i$. The closed complement of $\operatorname{int} K_j$ misses $K$, so the closed-set upper bound gives

$$
\limsup_i |D\mathbf1_{W_i}|(\mathbb R^2\setminus K_j)
\le |D\mathbf1_U|(\mathbb R^2\setminus\operatorname{int}K_j)
\le |D\mathbf1_U|(\mathbb R^2\setminus K).
$$

A transverse crossing becomes a turn upon union. The boundary consists of disjoint simple loops, possibly sharing edges with $K_j$. Fill bounded complementary components now. This deletes whole loops, decreases both perimeter terms weakly and stays within the convex support neighborhood. By diagonal choice we obtain filled polygons $W_j\supset K_j$ with cost upper limit at most $Q_*$, area lower limit at least $|U|$, and support distance from $K_j$ at most $d+1/j$.

If (2) fails, continuity and monotonicity of $\mathcal T$ give a fixed positive shortfall below $\mathcal T(|K_j|,|W_j|)$ for all sufficiently large $j$. Both masses eventually exceed the lower thresholds because the raw inequalities are strict. We rule out this sequence below. Only the last arc bound depends on the extra $1/j$.

## 4. The weighted double bubble and large-$V$ direct cap

Suppress the polygon index and write $K\subset W$, $m=|K|$, $V=|W|$, $p=P(K)$. For the two open chambers given by the interiors of $K$ and $W\setminus K$, (3) counts exposed inner boundary at weight $\alpha$, separating boundary at $A$, and exposed second chamber at weight one. Edges give this identity directly, and vertices have zero length. Throughout we apply [Lawlor, Theorem 9.1](https://arxiv.org/pdf/1212.4580#page=16) only to piecewise smooth open chambers, including disconnected configurations. The weights satisfy the strict triangle inequalities. Thus with $g(\xi)$ the standard bubble energy at areas $\xi,1-\xi$,

$$
\mathcal E(K,W)\ge G(m,V):=\sqrt V\,g(m/V).
$$

The scaling follows by dilation. Disk endpoints follow by isoperimetry. We derive the profile estimates to specify exactly what the numerical comparisons use.

Let $\phi,\chi\in(0,\pi)$ satisfy

$$
\cos\phi=\frac{\alpha^2+A^2-1}{2A\alpha},\qquad
\cos\chi=\frac{\alpha^2-A^2-1}{2A}.
$$

Then $\alpha e^{i\phi}=A+e^{i\chi}$ and $0<\phi<\chi<\pi$. For $-\phi<\theta<\pi-\chi$ set $u=\pi-\phi-\theta$, $y=\theta+\chi$. Put

$$
f_0(z)=z-\sin z\cos z,\quad S(z)=f_0(z)/\sin^2 z,\quad l(z)=z/\sin z,
$$

with $S(0)=0$, $l(0)=1$. For endpoints $(0,\pm1)$ the signed half-angles of the three circular arcs from left to right are $-u,\theta,y$. Their horizontal midpoint displacements are $\tan(z/2)$ in this order. Distinct circles through both endpoints cannot intersect again, and a straight separator is included by continuity. At the top junction the tangents into the arcs are $(\sin z,-\cos z)$. Their weighted sum vanishes by the complex identity multiplied by $e^{i\theta}$. These are the standard configurations of [Lawlor, Definition 6.1 and Proposition 6.2](https://arxiv.org/pdf/1212.4580#page=6).

Sector minus triangle gives signed area $S(z)$ and arc length $2l(z)$. Thus the first area, total area and energy are

$$
N_*=S(u)+S(\theta),\quad H_*=S(u)+S(y),\quad
J_*=2[\alpha l(u)+l(y)+A l(\theta)].
$$

Both areas of individual chambers are positive since $S$ is odd and strictly increasing, with derivative $2(\sin z-z\cos z)/\sin^3 z$ and derivative $2/3$ at zero. The ratio $\xi=N_*/H_*$ is injective by uniqueness of the standard bubble after rescaling to total area one, since its shape determines the signed angle. At the left endpoint only $S(u)$ diverges, and at the right only $S(y)$ diverges. Hence the ratio decreases continuously from one to zero. The energy $g(\xi)=J_*/\sqrt{H_*}$ has limits $2\alpha\sqrt\pi$ and $2\sqrt\pi$ respectively.

From $2l'=\sin z\,S'$, $l=\sin z\,S+\cos z$ and force balance,

$$
J_*'=A\sin\theta\,N_*'+\sin y\,H_*',\qquad
J_*/2=A\sin\theta\,N_*+\sin y\,H_* .
$$

Consequently $(J_*/\sqrt{H_*})'=A\sin\theta\sqrt{H_*}\,\xi'$. Integrating by monotone substitution, with continuous integrand in $\xi$, gives

$$
g'(\xi)=A\sin\theta\sqrt{H_*},\qquad
P_*(\xi):=g(\xi)/2-\xi g'(\xi)=\sin y\sqrt{H_*}.
$$

Indeed $H_*'/2=S(u)\cot u-S(y)\cot y$, so differentiation yields

$$
\begin{aligned}
\frac{d}{d\theta}(A\sin\theta\sqrt{H_*})
&=\frac{A}{\sqrt{H_*}}\left[
\frac{\sin\phi\,f_0(u)}{\sin^3 u}+\frac{\sin\chi\,f_0(y)}{\sin^3 y}\right]>0,\\
\frac{d}{d\theta}(\sin y\sqrt{H_*})
&=-\frac{\sin(\chi-\phi)f_0(u)}{\sin^3 u\sqrt{H_*}}<0 .
\end{aligned}
$$

Here $f_0'=2\sin^2 z$ and $0<u,y<\pi$. Thus $g$ is concave and $P_*$ increases in $\xi$ from $\sqrt\pi$ at zero. In particular

$$
\partial_V G(m,V)=P_*(m/V)/\sqrt V\ge\sqrt\pi/\sqrt V.\tag{4}
$$

**Restricting the masses.** Set $D_*=g(m_0)$ and $\Delta=C_0-D_*$. The scalar check gives

$$
\begin{aligned}
&D_*=4.572247650493681\ldots,\qquad \Delta=0.0470473495063188\ldots,\\
&g(M)=4.750377152317427\ldots,\qquad g(M)-(C_0+L)=0.0710821523\ldots,\\
&\frac{g(M)-D_*}{M-m_0}-G_M=0.1835804781\ldots,\\
&2\alpha\sqrt\pi-(C_0+L)=0.0708813204\ldots.
\end{aligned}
$$

For $m\ge M$ at fixed $V\ge1$, concavity of $m\mapsto G(m,V)$ between $M$ and $V$ and (4) suffice: both endpoint energies exceed the cap $\text{cap}=C_0+L$.

For $m_0\le m\le M$ and $V\ge1$, integrate the chord at $V=1$ and (4). Since the chord slope exceeds $G_M$,

$$
G(m,V)\ge D_*+G_M(m-m_0)+2\sqrt\pi(\sqrt V-1).\tag{4a}
$$

For $V\ge U=1.065$ we use the **direct cap**: dropping the nonnegative chord term and checking

$$
D_*+2\sqrt\pi(\sqrt U-1)-(C_0+L)=0.0063484768\ldots>0
$$

shows $G(m,V)\ge C_0+L\ge\mathcal T(m,V)$ for all $m\in[m_0,M]$ and all $V\ge U$, by monotonicity in $V$. This replaces the old uncapped-affine continuation at $U$.

On the remaining rectangle $m_0\le m\le M$, $1\le V\le U$, the derivative of the last term in (4a) is $\sqrt\pi/\sqrt V\ge\sqrt\pi/\sqrt U>G_V$ (the gap is $0.2775133935\ldots>0$), so

$$
G(m,V)\ge D_*+G_M(m-m_0)+G_V(V-1)
=\mathcal T_{\rm aff}(m,V)-\Delta,\tag{4b}
$$

where $\mathcal T_{\rm aff}(m,V)=C_0+G_M(m-m_0)+G_V(V-1)$. The pocket estimates of Section 5 supply enough extra credit to overcome the remaining $\Delta$ on this rectangle.

## 5. Decomposing the exterior and estimating the smaller pieces

Orient the main outer loop containing $K$ counterclockwise. An excursion is a maximal open arc off $K$ with endpoints on $K$. When there are contacts, the construction in Section 3 gives shared edges and distinct excursion endpoints, or the loop equals $\partial K$. Close each excursion from $a$ to $b$ with the reverse of the positive $K$ arc from $a$ to $b$. The resulting Jordan loop and its interior lie in the filled main domain since the exterior connects to infinity. Its interior lies on the left along the excursion, hence the orientation is positive. Along the closing arc the interior is outside $K$. Connectedness of $\operatorname{int}K$ and avoidance of it by the loop show that the entire interior of $K$ is excluded.

The winding number about a fixed interior point of $K$ is therefore zero for each closed excursion. Its open part has the same angular increment as the positive skipped arc. Replacing all excursions by those arcs gives a positive traversal of $\partial K$ with total increment $2\pi$, since shared edges also have positive orientation. Each ray from the chosen interior point meets the convex boundary once, so this traversal covers it once. Subtracting the boundary of $K$ from the main loop now gives the sum of the closed excursions as oriented chains. Winding numbers give disjoint interiors and exact addition of areas. Call these regions pockets. If the main loop misses $K$, take the region between the two loops as a single enclosing pocket skipping all of $\partial K$. Other filled components are detached pockets with zero skipped length.

Write $v_i,X_i,L_i$ for area, skipped length and exterior length. We have

$$
\sum v_i=N=V-m,\quad \sum X_i\le p,\quad
\mathcal E=\alpha p+\sum_i(L_i-cX_i),\qquad
L_i\ge X_i,\qquad L_i\ge\sqrt{2\pi v_i}.\tag{5}
$$

For a proper excursion, replacing only its skipped arc gives a Jordan curve enclosing $K$ of length $p-X_i+L_i$. Its length dominates $p$ by projection variation and the width formula. The signed area of the excursion closed by its chord equals $v_i$ plus the nonnegative convex segment area of the skipped arc. Reflecting the excursion across the chord and traversing the reflection backwards doubles that signed area, with total length $2L_i$. For any closed rectifiable curve of length $b$, even with self-intersections, absolute signed area is at most $b^2/(4\pi)$. Indeed center its arclength parametrization at its mean and apply Cauchy–Schwarz to the area integral and periodic Wirtinger to the position vector. This proves (5). For enclosing and detached loops the same inequalities follow from width and ordinary isoperimetry.

In the rectangle $0.76\le N\le0.900975$ (the upper value is $U-m_0=1.065-0.164025$), retain one largest pocket of area $n$, skipped length $x$ and exterior length $y$. Put $w=p-x$, $r=N-n$, $f=r/N$. The omitted exterior lengths sum to at least

$$
R=\sqrt{2\pi}\max\{\sqrt r,r/\sqrt n\},
$$

by summing square roots and using $v_i\le n$. Equation (5) gives two useful bounds,

$$
\begin{aligned}
\mathcal E&\ge \alpha w+Ax+y+(1-c)R\ge G(m,m+n)+(1-c)R,\\
\mathcal E&\ge Ap+y+R .
\end{aligned}\tag{6}
$$

The first applies Lawlor to $K$ and the retained pocket alone. The second discards the nonnegative term $c(p-\sum X_i)$. The perimeters of $K$, the retained pocket and their union with the common edge restored are $p,x+y,p-x+y$. Weights $(2A-1,1,1)/2$ on them give exactly $Ap+y$.

**For $0.002\le f\le0.25$**, write $v_*=(3+m_0)/4$. We have $V-r\ge v_*$ and $P_*(M/v_*)/\sqrt{v_*}<2.2$ by Section 8 (pressure slack $0.0298243262\ldots>0$). Thus (4) bounds the loss from $G(m,V)$ to $G(m,V-r)$ by $2.2r$. The credit net of this loss is at least

$$
(1-c)\sqrt{2\pi\cdot0.76\,f}-2.2\cdot0.900975\,f .
$$

This concave function exceeds $\Delta$ by more than $0.0134975315$ and $0.1786508582$ at the endpoints respectively.

**For $0.25\le f\le0.5$**, apply isoperimetry to the three perimeters above. The second estimate in (6) gives

$$
\mathcal E\ge\sqrt\pi\left[(2A-1)\sqrt m+\sqrt n+\sqrt{m+n}+\sqrt{2fN}\right].
$$

Subtract the full affine target $\mathcal T_{\rm aff}(m,V)$. The difference is concave in $f$ at fixed masses and jointly concave in $m,V$ for fixed $f$, since the radicands in each step are affine. At the eight endpoint combinations the smallest affine margin is $>0.1110139062$. Against the cap $C_0+L$ instead, the smallest of the same eight corners is $>0.1574030349$. For $f>0.5$, replace the last term inside brackets by $\sqrt2(N-n)/\sqrt n$. This agrees at $n=N/2$. Its derivative in $n$ at fixed $N$ is at most $-\sqrt2/\sqrt n$, while the two positive derivatives sum to at most $1/\sqrt n$. Decreasing $n$ therefore preserves the bound.

**For $f<0.002$**, a detached largest pocket costs at least $2\sqrt\pi(\alpha\sqrt m+\sqrt n)$ by the first line of (6) and isoperimetry; with $n\ge0.998\cdot0.76$ this exceeds the cap by more than $0.3318133714$. An enclosing pocket costs at least $2\sqrt\pi(A\sqrt m+\sqrt{V-r})$; with $n\ge0.998\cdot0.76$ and $V-r\ge1-0.002\cdot0.900975$, this exceeds the cap by more than $0.2982485765$ (the weaker $V-r\ge1-0.002$ still gives $>0.2978972079$). A proper excursion has

$$
y\ge\sqrt{2\pi n}>2.1\qquad(\text{gap }0.0830415461\ldots>0).
$$

Use the scalar length $Y_*=y+3r$. The first line of (6) pays for it since $9r\le9\cdot0.002\cdot0.900975<2\pi(1-c)^2$ (credit margin $2.7215674131\ldots>0$). Also

$$
Y_*^2-y^2\ge6yr\ge4\pi r
$$

since $12.6>4\pi$ and $6y>4\pi$ (direct margin $0.5318786620\ldots>0$). This permits replacing $n$ by $N$ in every outer squared-length inequality below. No geometric realization of the increased length is required.

## 6. Three arc lengths

Choose coordinates so the skipped arc and the excursion run from $(q,0)$ to $(-q,0)$, $q>0$. Close each by the base for signed area, positive for an upper circular arc. Let $s$ be the convex segment area of the skipped arc and $h$ its maximum height. The remaining inner arc has signed area $m-s$ with its own closing chord. The excursion has signed area $s+n$, and its height is at most $h+d'$ where $d'=d+1/j$ for the approximating polygon of index $j$. Indeed the upper support of $K$ is $h$, including when the skipped arc is a flat supporting segment and $h=s=0$. Convexity gives the triangle bound $qh\le s\le m$. We always have $w,y\ge2q$.

**Signed area inequality.** Write $J$ for positive quarter-turn and $\mathcal A$ for signed area with chord closure. Compare a curve $X$ of length $b$ at constant speed on $[0,\ell]$ with a unit-speed reference $C$ having the same endpoints and continuous, piecewise smooth tangent. For $R>0$, $\ell\le2\pi R$, put $e=X-C$. Then

$$
\mathcal A(X)\le\mathcal A(C)+\frac{R(b^2-\ell^2)}{2\ell}
+\int_0^\ell(RC''-JC')\cdot e\,du .\tag{7}
$$

Expanding $\frac12\int JX\cdot X'$ and integrating by parts, the right side minus the left is $\frac12\int(R|e'|^2-Je\cdot e')$. Rotate $e(u)$ by $-u/(2R)$ to obtain $v(u)$. This difference is $\frac R2\int(|v'|^2-|v|^2/(4R^2))\ge0$ by Dirichlet Wirtinger since $v$ vanishes at both ends.

For a circular reference of half-angle $0<z<\pi$ and half-chord $a$, take $R=a/\sin z$, $\ell=2zR$. The integral term vanishes and the reference area is $R^2 f_0(z)$. Thus for every such $z$,

$$
b^2\ge 4z[\mathcal A(X)+a^2\cot z].\tag{8}
$$

Use this with half-chord $q$ and pairs $(w,m-s),(x,s),(y,s+n)$.

**Inner height.** For a secant chord, center the horizontal intervals of the upper convex segment. This preserves area, height and base. If the side abscissae are $l(v),r(v)$ at height $v$, the new combined speed is

$$
2\sqrt{1+((r'-l')/2)^2}\le\sqrt{1+(l')^2}+\sqrt{1+(r')^2}
$$

by the triangle inequality. A top flat keeps its length. When a supporting chord skips the long way around $K$, center the entire bottom face and retain both tails outside the centered chord. Their total length remains the face length minus $2q$. The centered arc splits at $(0,h)$ into halves of length at most $x/2$. The two signed areas with separate closing chords plus the triangle $qh$ give $s$. Applying (8) with half-chord $\sqrt{q^2+h^2}/2$ and using straight distances gives

$$
x^2\ge4(q^2+h^2),\qquad
x^2\ge8z(s-qh)+4z(q^2+h^2)\cot z .\tag{9}
$$

For the flat skipped segment these follow from $x=2q$ and $z\cot z\le1$.

**Outer ceiling.** For $0<\beta<\pi$, $\xi\ge0$, $j_*=2\beta+\xi\le2\pi$, take

$$
R=\frac{2q}{2\sin\beta+\xi},\qquad \ell=j_*R,\qquad H_0=R(1-\cos\beta).
$$

Turn left at radius $R$ through $\beta$ until horizontal pointing left, travel straight for $\xi R$, then turn left through $\beta$ again. This joins the prescribed endpoints with flat height $H_0$. The two circular pieces contribute the circular segment area and the inserted strip adds $\xi RH_0$, giving $R^2f_0(\beta)+\xi RH_0$. On the arcs $RC''=JC'$, and on the straight part $-JC'$ points up. The integral in (7) is at most $\xi R(h+d'-H_0)$. Substitution gives

$$
y^2\ge2j_*[s+n+R^2(\sin\beta\cos\beta+\xi/2)-\xi R(h+d')].\tag{10}
$$

The excursion can cross below the chord. Only the upper support was used. The coefficients of $n$ in (8) and (10) are at most $4\pi$, proving the replacement asserted in Section 5.

## 7. Compactness and the finite inequality

Along a sequence with fixed positive shortfall, Sections 4–5 leave only proper excursions with

$$
\alpha w+Ax+Y_*<\mathcal T(m,V)\le4.679295
$$

by at least that shortfall in the first inequality. Thus all lengths are bounded. Since $2(0.76)(\alpha+A+1)>4.679295$ (margin $0.397657$) and $6A>4.679295$ (margin $1.321305$), straight distances and (9) give $q\le0.76$ and $h\le3$. Take a convergent subsequence of the three lengths and the five scalars $m,V,q,s,h$. Every fixed inequality (8)–(10) passes to this same limit with $Y_*,N$ in place of $y,n$ and $d$ in place of $d'$. Indeed for fixed angles $R$ in (10) is linear in $q$, so the bounds are polynomial even at $q=0$. The strict shortfall persists.

The last obligation is now purely numerical. For

$$
m_0\le m\le0.24,\quad 1\le V\le1.065,\quad 0\le q\le0.76,\quad
0\le h\le3,\quad qh\le s\le m,
$$

take nonnegative $w,x,Y_*$ satisfying the stated squared bounds and $w,Y_*\ge2q$. The following lower bounds on $\alpha w+Ax+Y_*$ each imply the required target on their own closed interval.

| Interval for $m$ | Lower bound |
|---|---|
| $[m_0,\text{split}]$ | $C_0+G_M(m-m_0)+G_V(V-1)$ |
| $[\text{split},M]$ | $C_0+L$ |

Here $\text{split}=16578321/86440000=0.191789923646460\ldots$ and $m_0=0.164025<M=0.24$. The two closed intervals cover $[m_0,M]$ with a shared endpoint; beating either lower bound beats the minimum target. Section 8 verifies both.

## 8. Arithmetic verification and scope

Run `bash replay.sh` (optionally with `PYTHON`, `MPMATH_PYTHON` and `LEAN` set to local interpreters) to reproduce every check from this directory. The script first verifies `SHA256SUMS`, then executes all verifiers and checks their output.

**Primary Arb scalar and terminal checks.** `verify_scalars_terminal.py` uses 256-bit Arb ball arithmetic with assertions enabled. It enforces fail-closed structural guards ($N>0$, $\text{bins}>0$, $0<b_{\min}<b_{\max}$, $\eta>0$, $2\lambda>\pi$, parameter orderings), checks all scalar margins of Sections 2, 4, 5 and 7, including the detached and enclosing pocket estimates, $Y_*=y+3r$ length and credit checks, both compactness cutoffs, and the Lawlor bubble bisection bracket $- \phi<\mathrm{lo}<\mathrm{hi}<\pi-\chi$ with $\mathrm{hi}=1.4$ and strict opposite signs. It evaluates both energy formulas at each bubble solution and checks that they overlap. It also evaluates the exact rational ODE certificate (2f) for $(N,\text{bins})=(384,48)$ and $(768,96)$. Every assertion must pass.

**Secondary interval cross-check.** `verify_mpmath.py` repeats the scalar, bubble, envelope, direct-cap and terminal inequalities independently in 200-bit `mpmath.iv` interval arithmetic.

**Full 5D interval subdivision.** `verify_boxes_5d.py` performs independent interval branch-and-bound in 200-bit and 256-bit Arb on the two closed mass regions of Section 7, with variables $(m,V,q,s,h)$. At each box, only rational feasibility conditions $s\le m_{\max}$ and $q_{\min}h_{\min}\le s_{\max}$ discard a box. Floating point proposes reference angles and split axes; Arb rigorously checks all angle admissibility and polynomial enclosures before either direct or centered mean-value certification. A leaf is accepted only with a strictly positive lower margin. The observed totals are:

| Precision | Region | Proved leaves | Empty leaves | Max depth | Min margin |
|---|---|---:|---:|---:|---:|
| 200-bit | Affine $[m_0,\text{split}]$ | 9824 | 64 | 40 | `1.0458e-8` |
| 200-bit | Constant cap $[\text{split},M]$ | 3449 | 44 | 41 | `2.6736e-7` |
| 256-bit | Affine $[m_0,\text{split}]$ | 9824 | 64 | 40 | `1.0460e-8` |
| 256-bit | Constant cap $[\text{split},M]$ | 3449 | 44 | 41 | `2.6739e-7` |

Both regions share the closed endpoint `split`, so there is no gap; every leaf has positive certified margin in both precisions.

**Lean checks and scope caveat.** `AuditV23.lean` is compiled with Lean 4.37.0. It contains 10 theorems, zero `sorry`, zero `native_decide`, and every theorem depends only on the standard axioms `[propext, Classical.choice, Quot.sound]`. The theorems check selected exact rational bounds and implications: parameter orderings, $\eta$ and $b_{\min}$ identities, rational log and square-root enclosures, the paired-slope identity, envelope quadratic completion, split coverage and target sufficiency, direct-cap sufficiency, clipped secant bounds, the small-$b$ contradiction, and soundness of the two cell-update steps. They do **not** formalize the real logarithm/trigonometric interval enclosures, the 5D subdivision, the BV chain rule and product rule, the geometric lemmas, or the theorem as a whole. The Lean file is a kernel-checked arithmetic supplement, not a full formal proof.

**Overall scope.** The complete mathematical argument is conditional on the cited external theorems and the written geometric reductions, together with correct execution of the Arb/mpmath computations. It has not been externally peer reviewed or fully formalized.
