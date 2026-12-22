# A lower bound of 1.6660 for planar fire confinement

**Claim.** Suppose the initial fire contains a nonempty open disk. At each time $b\ge 0$ the barrier $\gamma(b)$ is rectifiable, the barriers increase by inclusion, and their lengths satisfy $\mathcal H^1(\gamma(b))\le \frac{833}{500}\,b$. Barriers may be disconnected and may accumulate. Paths are absolutely continuous, move at speed at most one almost everywhere, and avoid the barrier at every corresponding time, including the endpoints. Then for **every** $b>0$ the reachable set at time $b$ contains a measurable subset of area greater than
$$\left(\frac{1741}{2000}\right)^2 b^2=\frac{3031321}{4000000}\,b^2=0.75777025\,b^2.$$
In particular, no such strategy confines the fire.

This is a computer-assisted proof of a 100% unconditional bound: it uses no `E_wrap` compactness assertion and no free-boundary regularity. The barrier formulation matches Bressan's cumulative-length formulation as documented in [STATEMENT_CHECK.md](STATEMENT_CHECK.md) and improves on Bressan–Talamini, arXiv:2610.36919v1, where the corresponding constant is $1.6262117$.

All terminating decimals below denote the exact rationals in `params.py`. Set
$$
\begin{aligned}
\lambda&=\frac{833}{500}=1.6660,& \alpha&=\frac{129}{100}=1.29,& A&=\frac{23}{20}=1.15,\\
k&=\frac{163}{400}=0.4075,& t&=\frac{1741}{2000}=0.8705,& m_0&=k^2=\frac{26569}{160000},\\
C_0&=\frac{4696893}{1000000},& G_1&=\frac{39}{20},& G_2&=\frac{9}{5},\\
b_2&=\frac{117090899541}{500000000000},&
b_3&=\frac{374658100449}{1000000000000},& d&=\frac{1-k}{t}=\frac{1185}{1741},\\
\mathrm{dm}_1&=m_0b_3,& \mathrm{dm}_2&=b_2,& M_b&=m_0+\mathrm{dm}_1,\\
U_b&=1+b_2,& L&=G_1\mathrm{dm}_1+G_2\mathrm{dm}_2,&
\mathrm{cap}&=C_0+L,\\
M_g&=\frac{109}{200}=0.545,& U_g&=\frac{687}{500}=1.374,&
c&=\alpha-A=\frac{7}{50},\\
\Delta&=\frac{76441}{1000000},& c_{\mathrm{press}}&=\frac{137}{50},&
f_0&=\frac{1}{500},\\
q_{\max}&=\frac{77}{100},& h_{\max}&=3,& C_Y&=4.
\end{aligned}
$$
The exact identities
$$
\eta:=tC_0-\lambda[1+(\alpha-1)k]-2t^2(1+Ak)=\frac{16447}{3200000000}>0,
\qquad C_{0,\mathrm{req}}:=\frac{\lambda[1+(\alpha-1)k]+2t^2(1+Ak)}{t}=C_0-\frac{16447}{2785600000}
$$
are checked in `AuditV28.lean` and in both interval verifiers.

## 1. Area and the cost of two boundaries

Restrict the initial set to an open disk $D_0$. For every positive rational $q$ choose a Borel hull $H_q$ of the barrier at $q$ of equal length; it can be made rectifiable by intersecting it with a countable union of Lipschitz images together with a Borel null cover of the remainder. Replace each barrier by $\bigcap_{q>b}H_q$ with rational indices. These Borel barriers are nested, contain the originals, and have length at most $\inf_{q>b}\lambda q=\lambda b$. Both changes only remove paths; keep the notation $\gamma$.

Let $v$ be the infimum of positive arrival times, with value $+\infty$ for an empty set, and use the strict sublevels
$$E_b=\{v<b\},\qquad F(b)=|E_b|.$$
By Bressan–Talamini / De Lellis–Robyr (Definition 3 and Theorem 1 of *Observed Hamiltonian PDEs*, as cited in arXiv:2610.36919v1), $v$ is measurable, $v\wedge q$ is locally of special bounded variation for each $q>0$, its jumps lie on $\gamma(q)$ up to a length-null set, and its absolutely continuous gradient has norm at most one almost everywhere. The cost density is $1/\lambda$, the velocity set is the closed unit disk, and the Hamiltonian is $|p|-1$.

The sets $E_b$ are bounded by finite propagation, increase with $b$, and $D_0\setminus\gamma(b)\subset E_b$; waiting shows every point of $E_b\setminus\gamma(b)$ is reachable at time $b$. Thus $F(b)\ge |D_0|$, and this measurable subset of the reachable set has area $F(b)$ because the wall has zero area.

Write $P$ for perimeter, $\partial^*$ for reduced boundary, and $\ell=\mathcal H^1$. The BV chain rule and coarea give, at almost every time $b$, $P(E_b)<\infty$ and
$$F'(b)\ge \ell(\partial^*E_b\setminus\gamma(q))\quad\text{for all rational }q>b.$$
Call these times good. At good times $a<b$ set
$$i=\ell(\partial^*E_a\cap\partial^*E_b),\qquad Q=AP(E_a)+P(E_b)-(1-c)i,\qquad c=\alpha-A=\frac{7}{50}.$$
Choose rationals $q,h$ with $a<q<b<h$. Take the parts of the two reduced boundaries blocked at $q,h$ respectively. Write $u,z$ for lengths exclusive to the first and second blocked parts and $j$ for their overlap. Then $j\le i$, $u+z+j\le\lambda h$, and $u+j\le\lambda q$. Since $1<A<\alpha<A+1$,
$$A(u+j)+(z+j)-(1-c)i\le u+z+j+(\alpha-1)(u+j)\le \lambda[h+(\alpha-1)q].$$
Letting the rational times decrease to $a,b$ and using planar isoperimetry for the one-time term yields
$$
\begin{aligned}
AF'(a)+F'(b)&\ge Q-\lambda[b+(\alpha-1)a],\\
F'(b)&\ge 2\sqrt{\pi F(b)}-\lambda b.
\end{aligned}\tag{1}
$$

## 2. One-time envelope and raw mass bounds

Define the coordinatewise nondecreasing clamped target
$$\mathcal T_{\mathrm{cl}}(m,V)=C_0+G_1\bigl(\min(m,M_b)-m_0\bigr)+G_2\bigl(\min(V,U_b)-1\bigr),\qquad \mathrm{cap}=C_0+L.$$
It is affine on each of the four rectangles cut by $m=M_b$ and $V=U_b$, and $\mathcal T_{\mathrm{cl}}\le\mathrm{cap}$ everywhere. The four-corner agreement, monotonicity, tiling, and clamp inactivity identities are checked in Lean (`v28_clamped_target_monotone_and_cover`) and in exact rational arithmetic in `verify_boxes_v28.py`.

Suppose $F(b)\le t^2b^2$ somewhere and let $T$ be the infimum of these times. The disk gives $T>0$. Monotonicity and left continuity give $F(T)=t^2T^2$ (a violating sequence from above gives the upper bound; approach from below gives the reverse). For $0<z\le1$ put
$$Y(z)=\frac{F(zT)}{T^2},\qquad B(z)=Y(z)-t^2z^2,\qquad B(1^-)=0,$$
with $B>0$ in the interior. The singular part of $dB$ is nonnegative. Put $\delta=t^2-\sqrt\pi\,t+\lambda/2$. By (1),
$$dB\ge\left(\frac{2\sqrt\pi\,B}{\sqrt Y+tz}-2\delta z\right)dz\ge\left(\frac{4B}{1+z}-2\delta z\right)dz.\tag{2a}$$

### Exact one-time integral envelope

Since $2\lambda>\pi$, put
$$u=\frac{\sqrt\pi}{2},\qquad j=\sqrt{\frac{\lambda}{2}-\frac{\pi}{4}}>0,\qquad Q(x)=(x-u)^2+j^2>0.$$
For $y=\sqrt Y$ and $x=y/z>0$, (2a) gives $y'\ge\sqrt\pi-\lambda z/(2y)$ almost everywhere, hence $x'_{\mathrm{ac}}\ge-Q(x)/(xz)$; all singular derivatives of $x$ are nonnegative. Define
$$I(x)=\frac12\log\!\left(1+\left(\frac{x-u}{j}\right)^2\right)+\frac{u}{j}\arctan\!\left(\frac{x-u}{j}\right).$$
Direct differentiation gives $I'(x)=x/Q(x)>0$ on $(0,\infty)$. By the BV chain rule, $d(I\circ x)\ge-dz/z$ as Radon measures on $(k^3,1)$, including jumps and the Cantor part. Integrating on $(z,1)$ and using monotonicity of $x$ at jumps gives
$$I(x(z\pm))\le I(t)+\log(1/z).$$
For any rational $b>0$ the strict inequality
$$I(t\sqrt{1+b})-I(t)-\log(1/z)>0$$
implies $B(z)/(tz)^2<b$ on $[z,1)$. The verifier checks three exact 256-bit Arb inequalities:
- at $z=k^2$ with $b=b_2$: margin $\approx 3.7273677288\times10^{-13}>0$, giving $B(z)/(tz)^2<b_2$ for all $z\in[k^2,1)$;
- at $z=k^3$ with $b=b_3$: margin $\approx 4.3158183165\times10^{-12}>0$, giving $B(z)/(tz)^2<b_3$ for all $z\in[k^3,1)$;
- at $z=k$ with $b=b_2$ (a redundant guard).

Consequently, for $r\in[k^2,1]$ and $z=r$ or $z=kr$,
$$V_{\mathrm{raw}}:=\frac{F(rT)}{(t rT)^2}\le 1+b_2=U_b,\qquad
m_{\mathrm{raw}}:=\frac{F(krT)}{(t rT)^2}\le k^2(1+b_3)=M_b.\tag{2b}$$
Thus the clamps at $M_b,U_b$ are **inactive on the actual raw masses**; they are needed only when passing to the convex hull and filled domain below.

## 3. Two-time delay, exact log coefficients, and Theorem V28-Dual

Let $B(r)=\frac{F(rT)}{T^2}-t^2r^2$ and $W(r)=\frac{A}{k}B(kr)+B(r)$ for $r\in[k^2,1]$. At the two good times $a=krT$, $b=rT$ (good for almost every $r$), apply (1), the geometric inequality of Sections 4–7 with raw targets (2b), and the identity
$$\frac{GM}{t}B(kr)+\frac{GV}{t}B(r)=C\,W(r)+(D-C)B(r),\qquad C=\frac{kG_1}{At},\quad D=\frac{G_2}{t},\tag{3}$$
which is checked exactly in Lean (`v28_log_coeff_identity`). Using $F'(krT)=2t^2krT+B'(kr)/T$ (and similarly at $rT$) gives the BV differential inequality
$$dW(r)\ge\left[\eta r+\frac{G_1}{t}\frac{B(kr)}{r}+\frac{G_2}{t}\frac{B(r)}{r}\right]dr\tag{4}$$
with nonnegative singular part.

### Logarithmic time and the dual weight

Put $\Delta=\log(1/k)>0$, logarithmic time $u=\log r\in[-2\Delta,0]$, and $\widetilde B(u)=B(e^u)\ge0$. Since $r\frac{d}{dr}B(kr)=\widetilde B'(u-\Delta)$, equation (4) becomes, for a.e. $u\in[-2\Delta,0]$,
$$\widetilde B'_{\mathrm{ac}}(u)+\frac{A}{k}\widetilde B'_{\mathrm{ac}}(u-\Delta)
\ge \eta e^{2u}+\frac{G_2}{t}\widetilde B(u)+\frac{G_1}{t}\widetilde B(u-\Delta).\tag{5}$$
All singular derivatives of $\widetilde B$ are nonnegative.

Choose a nonnegative piecewise-linear rational weight $w$ on $[-2\Delta,0]$, extended by zero outside, with $w(-2\Delta)=0$, $w(0^-)=1$, and a single upward jump $w(-\Delta^+)-w(-\Delta^-)=A/k$. Define
$$\Phi(u)=w(u)+\frac{A}{k}w(u+\Delta)\ge0\quad\text{on }[-3\Delta,0].$$
At $u=-\Delta$ the upward jump of $w$ cancels the drop of $w(u+\Delta)$ from $1$ to $0$; at $u=-2\Delta$ the composite has an upward jump $(A/k)(w(-\Delta^+)-w(-\Delta^-))=(A/k)^2\ge0$. Thus $\Phi$ has no downward jumps, and upward jumps give nonpositive atoms in $-d\Phi$ (checked in Lean: `v28_dual_jump_identity` and `v28_upward_jump_atom_nonpositive`).

Multiply (5) by $w(u)\ge0$ and integrate over $[-2\Delta,0]$. Shifting the derivative terms produces $\int_{-3\Delta}^0\Phi\,d\widetilde B_{\mathrm{ac}}$ on the left. Since $\Phi\ge0$ and $d\widetilde B_{\mathrm{sing}}\ge0$, dropping the singular part can only lower the left side; discrete/continuous Abel summation (checked in Lean: `abel_sum`) with $\widetilde B(0^-)=0$ and $\Phi(-3\Delta)=0$ gives
$$\text{LHS}\le\int_{-3\Delta}^0\bigl(-\Phi'(u)\bigr)\widetilde B(u)\,du.$$
The right side of (5), after the shift, contributes
$$\eta\int_{-2\Delta}^0 w(u)e^{2u}\,du+\int_{-3\Delta}^0\left(\frac{G_2}{t}w(u)+\frac{G_1}{t}w(u+\Delta)\right)\widetilde B(u)\,du.$$
Therefore any weight satisfying the pointwise dual inequality
$$-\Phi'(u)\le\frac{G_2}{t}w(u)+\frac{G_1}{t}w(u+\Delta)\quad\text{on every cell}\tag{6}$$
yields
$$0\ge \eta\int_{-2\Delta}^0 w(u)e^{2u}\,du>0,$$
a contradiction. This is the five-line BV contradiction formalized in `AuditV28.lean` (`v28_dual_weight_algebra_and_bv_contradiction`).

### Exact rational certificate for (6)

The file `weights_v28.json` (`v28_k4075_t8705_P2_n32`, $P=2$, $n=32$) gives the exact rational left/right vertex values of $w$ on a $64$-cell mesh of $[-2\Delta,0]$; shifted by $n$ cells it occupies $[-2\Delta,0]$ inside the global $96$-cell mesh of $[-3\Delta,0]$. `verify_dual_exact.py` verifies in pure `Fraction` arithmetic (zero floats):
- nonnegativity, boundary values, and the jump $w(-\Delta^+)-w(-\Delta^-)=A/k$;
- that $\Phi$ has no downward jumps and exactly one upward jump of size $(A/k)^2=211600/26569\approx7.96417$;
- all $96$ cell endpoint inequalities (6) with $\Delta=\log(1/k)$ enclosed by a positive rational atanh series, minimum slack $1.6923447477264958\times10^{-1}>0$.

`verify_dual_arb.py` repeats the cell slacks and the exponential integral in 256-bit Arb: minimum slack $0.1692344747726496$, integral $1.0649551304$, and $\eta\,I=5.4735366\times10^{-6}>0$. `verify_mpmath_v28.py` independently confirms the same minimum slack in true 256-bit `mpmath.iv`. Thus the assumption $F(b)\le t^2b^2$ is impossible.

## 4. Clamped target geometry and the Lawlor bubble

Work at good times $a=krT<b=rT$, with length unit $t\,b$, and write $Q_*$ for the scaled weighted cost. Sections 4–7 prove the geometric assertion
$$Q_*\ge\mathcal T_{\mathrm{cl}}(m_{\mathrm{raw}},V_{\mathrm{raw}})\quad\text{whenever }m_{\mathrm{raw}}>m_0,\ V_{\mathrm{raw}}>1,$$
which by (2b) and the unclamped identities on $[m_0,M_b]\times[1,U_b]$ is equivalent to the finite-target estimate used in Section 3.

Pass to the closed convex hull $K$ of the actual scaled early set $E$ and to a filled polygon approximation $W\supset K$ of the late set plus $K$, as in the V23 reduction: slice witnesses give $P(E)\ge P(K)$ and submodularity gives $P(W)\le P(U)+P(K)-p$; mollification, coarea, and polygonal approximation yield polygons with cost at most $Q_*$, area at least the raw area, and support distance at most $d+1/j$. Suppressing $j$ and writing $m=|K|$, $V=|W|$, $p=P(K)$,
$$
\mathcal E(K,W):=\alpha\,\ell(\partial K\cap\partial W)+A\,\ell(\partial K\setminus\partial W)+\ell(\partial W\setminus\partial K)
=A p+cP(W)+(1-c)\ell(\partial W\setminus K),\qquad c=\alpha-A.
$$

### Lawlor bubble and monotonicity of $g$

Let $g(\xi)$ be the standard weighted bubble energy at areas $\xi,1-\xi$. With
$$\cos\phi=\frac{\alpha^2+A^2-1}{2A\alpha},\qquad \cos\chi=\frac{\alpha^2-A^2-1}{2A},$$
we have $0<\phi<\chi<\pi$ and $\alpha e^{i\phi}=A+e^{i\chi}$. For $-\phi<\theta<\pi-\chi$ put $u=\pi-\phi-\theta$, $y=\theta+\chi$, and
$$f_0(z)=z-\sin z\cos z,\quad S(z)=\frac{f_0(z)}{\sin^2 z},\quad l(z)=\frac{z}{\sin z}.$$
Then
$$N_*=S(u)+S(\theta),\quad H_*=S(u)+S(y),\quad J_*=2[\alpha l(u)+l(y)+A l(\theta)],\quad \xi=\frac{N_*}{H_*},\quad g(\xi)=\frac{J_*}{\sqrt{H_*}}.$$
The identity $J_*/2=A\sin\theta\,N_*+\sin y\,H_*$ gives
$$g'(\xi)=A\sin\theta\sqrt{H_*}>0,\qquad P_*(\xi):=\frac{g(\xi)}2-\xi g'(\xi)=\sin y\sqrt{H_*}.$$
Moreover $\frac{d}{d\theta}(A\sin\theta\sqrt{H_*})>0$ and $\xi'(\theta)<0$, so $g$ is concave in $\xi$ and $P_*$ increases in $\xi$ from $\sqrt\pi$ at zero; in particular $\partial_V G(m,V)=P_*(m/V)/\sqrt V\ge\sqrt\pi/\sqrt V$. At the parameters of this certificate, $2\alpha\sqrt\pi-D_*=-0.05818\ldots<0$, so the direct cap below relies explicitly on $g'>0$ on the relevant range; the verifiers evaluate the exact dual Lawlor identity $A\sin\theta\sqrt H$ at $\xi_{\max}=M_g/(3/4+M_g/4)$ (margin $+0.29634192>0$), and both bubble energy formulas $J_1,J_2$ are checked to overlap at every solved $\xi$.

### Mass reduction, direct cap, and overflow closure

Let $D_*=g(m_0)$ and $\Delta_{\mathrm{p}}:=\Delta=76441/1000000$. Since $g$ is concave with $g'(\xi_{\max})>0$, $G(m,V)=\sqrt V g(m/V)$ is increasing in $m$ for $m/V\le\xi_{\max}$, increasing in $V$, and separately concave in $m$ ($g''<0$) and in $V$ ($G_{VV}=-\frac{P_*}{2V^{3/2}}-\frac{mP_*'}{V^{5/2}}<0$): indeed
$$\partial_mG=\frac{g'(\xi)}{\sqrt V}>0,\qquad
\partial_VG=\frac{P_*(\xi)}{\sqrt V}\ge\frac{\sqrt\pi}{\sqrt V}>0.$$
For $m\ge M_g$ at $V\ge1$ we use the three-isoperimetric floor of Lemma A3 below. For $V\ge U_g$ and $m\ge m_0$, monotonicity in $m$ and integration in $V$ give
$$G(m,V)\ge G(m_0,V)\ge G(m_0,1)+2\sqrt\pi(\sqrt V-1)=D_*+2\sqrt\pi(\sqrt V-1).$$
The direct-cap check
$$D_*+2\sqrt\pi(\sqrt{U_g}-1)-\mathrm{cap}=+0.0017296345\ldots>0$$
therefore proves $G(m,V)\ge\mathrm{cap}\ge\mathcal T_{\mathrm{cl}}(m,V)$ for all $m\in[m_0,M_g]$, $V\ge U_g$.

On the complement $m_0\le m\le M_g$, $1\le V\le U_g$, the target is affine on each of the four regions cut by $M_b,U_b$. On the inner rectangle $[m_0,M_b]\times[1,U_b]$ the clamp is inactive, $\mathcal T_{\mathrm{cl}}=\mathcal T_{\mathrm{aff}}$ with $\mathcal T_{\mathrm{aff}}(m,V)=C_0+G_1(m-m_0)+G_2(V-1)$. Since $G$ is separately concave in $m$ and $V$ and $\mathcal T_{\mathrm{aff}}$ is affine, $G-\mathcal T_{\mathrm{aff}}$ is separately concave in each coordinate and attains its minimum on a rectangle at a corner. The scalar verifier checks the four corner margins
$$\Delta_{\mathrm{p}}-\bigl(\mathcal T_{\mathrm{aff}}-G_{\mathrm{lower}}\bigr)$$
at $(m_0,1),(M_b,1),(m_0,U_b),(M_b,U_b)$, all positive (smallest $+5.6783756\times10^{-7}$ at $(m_0,U_b)$). Hence
$$G(m,V)\ge\mathcal T_{\mathrm{aff}}(m,V)-\Delta_{\mathrm{p}}\tag{8}$$
on $[m_0,M_b]\times[1,U_b]$. On the other three clamped regions, monotonicity of $G$ in $m$ and $V$ replaces $m$ by $\min(m,M_b)$ and $V$ by $\min(V,U_b)$, so the same bound holds with $\mathcal T_{\mathrm{aff}}(\min(m,M_b),\min(V,U_b))=\mathcal T_{\mathrm{cl}}(m,V)$:
$$G(m,V)\ge\mathcal T_{\mathrm{cl}}(m,V)-\Delta_{\mathrm{p}}\quad\text{on }[m_0,M_g]\times[1,U_g].$$
The remaining deficit $\Delta_{\mathrm{p}}$ is exactly what the exterior-pocket estimates of Section 5 and the flat-roof box supply.

### Lemma A3 (three-isoperimetric overflow floor)

For any finite-perimeter raw pair $E\subset D$ with $K=\operatorname{conv}(E)$ of area $m_K$, filled polygon $W$ of area $V_W$, and raw scaled areas $m_E=|E|$, $V_D=|D|$, slicing gives $P(E)\ge P(K)\ge2\sqrt{\pi m_K}$, $P(D)\ge2\sqrt{\pi V_W}$, and $P(D\setminus E)\ge2\sqrt{\pi(V_D-m_E)}$. With
$$w_1=\frac{\alpha+A-1}{2}=\frac{18}{25},\quad w_2=\frac{\alpha+1-A}{2}=\frac{57}{100},\quad w_3=\frac{A+1-\alpha}{2}=\frac{43}{100},$$
the exact identity of Lean theorem `v28_lemma_a3_identity` gives
$$\alpha L_{10}+A L_{12}+L_{20}=w_1(L_{10}+L_{12})+w_2(L_{10}+L_{20})+w_3(L_{12}+L_{20}),$$
hence for the raw boundary cost $Q_*(E,D)$ (before passing to $(K,W)$),
$$Q_*(E,D)\ge2\sqrt\pi\left(w_1\sqrt{m_K}+w_2\sqrt{V_D}+w_3\sqrt{V_D-m_E}\right).\tag{9}$$
Since raw masses satisfy $m_E\le M_b$ and $V_D\ge1$ by (2b), $V_D-m_E\ge1-M_b$ and $V_D\ge1$. Therefore, for all raw pairs with $m_K=|\operatorname{conv}(E)|\ge M_g$, (9) and monotonicity (`v28_A3_monotone`) give
$$Q_*(E,D)\ge2\sqrt\pi\left(w_1\sqrt{M_g}+w_2+w_3\sqrt{1-M_b}\right)
=\mathrm{cap}+0.0041750244\ldots>\mathrm{cap}\ge\mathcal T_{\mathrm{cl}}.$$
This closes all $m_K\ge M_g$ with no compactness or regularity hypothesis. Combined with the direct cap at $V_W\ge U_g$, all remaining configurations lie in the closed box
$$m_0\le m\le M_g,\qquad 1\le V\le U_g.$$

## 5. Exterior pockets, B4 weights, and $Y_*=y+4r$

Orient the main outer loop containing $K$ counterclockwise. Its excursions off $K$ and skipped arcs of $\partial K$ decompose the exterior into pockets with areas $v_i$, skipped lengths $X_i$, exterior lengths $L_i$ satisfying
$$\sum v_i=N=V-m,\qquad \sum X_i\le p,\qquad \mathcal E=\alpha p+\sum_i(L_i-cX_i),\qquad L_i\ge X_i,\qquad L_i\ge\sqrt{2\pi v_i}.\tag{10}$$
The argument is the winding-number decomposition of the V23 proof: each proper excursion closed by the reverse of the skipped $\partial K$ arc has winding number zero about an interior point of $K$; replacing all excursions by their skipped arcs gives a positive traversal of $\partial K$; subtracting $\partial K$ yields disjoint pockets. Other filled components are detached or enclosing pockets.

Retain one largest pocket of area $n$, skipped length $x$, exterior length $y$, and put $w=p-x$, $r=N-n$, $f=r/N$. The omitted exterior lengths contribute at least
$$R=\sqrt{2\pi}\max\{\sqrt r,\,r/\sqrt n\},$$
and (10) yields two bounds
$$\mathcal E\ge G(m,m+n)+(1-c)R,\qquad \mathcal E\ge Ap+y+R.\tag{11}$$
(The first applies Lawlor to $K$ and the retained pocket; the second discards the nonnegative term $c(p-\sum X_i)$.)

### Small pocket fraction $0<f\le 1/4$

For $0.002\le f\le0.25$, put $v_*=(3+m_0)/4$. The pressure bound $P_*(M/V')\le c_{\mathrm{press}}\sqrt{v_*}$ for $V'\ge v_*$ (checked in 256-bit Arb as $c_{\mathrm{press}}\sqrt{v_*}-P_*(\xi_{\max})=+0.01804528>0$) bounds the loss from $G(m,V)$ to $G(m,V-r)$ by $c_{\mathrm{press}}r$. The net credit is
$$(1-c)\sqrt{2\pi\,N f}-c_{\mathrm{press}}Nf,$$
which the scalar verifier checks at $f\in\{f_0,1/4\}$ for both $N=1-M_b$ and $N=U_g-m_0$; the smallest margin is $+0.00402066$ (Region A threshold $\Delta_{\mathrm{p}}$) and $+0.024296$ (Region B target). For $f<f_0$, a detached largest pocket costs at least $2\sqrt\pi(\alpha\sqrt m+\sqrt n)$ and an enclosing pocket at least $2\sqrt\pi(A\sqrt m+\sqrt{V-r})$, both exceeding $\mathrm{cap}$ at the verified endpoints; a proper excursion has $y\ge\sqrt{2\pi n}$.

### Medium pocket fraction $1/4\le f\le 1/2$: B4 weights

Apply isoperimetry to the three perimeters $p$, $x+y$, and $p-x+y$ of $K$, the retained pocket, and their union. The exact weight identity, formalized in Lean (`v28_direct_cap_and_b4_weights`) and checked in the scalar verifier, is
$$\frac{2A-1}{2}\,p+\frac12(x+y)+\frac12(p-x+y)=Ap+y.$$
Hence
$$\mathcal E\ge\sqrt\pi\left[(2A-1)\sqrt m+\sqrt n+\sqrt{m+n}+\sqrt{2fN}\right].\tag{12}$$
The difference between (12) and $\mathcal T_{\mathrm{cl}}$ is concave in $f$ at fixed masses and jointly concave in $m,V$ at fixed $f$, since all radicands are affine and square roots are concave; the verifier checks the 18 endpoint combinations $m\in\{m_0,M_b,M_g\}$, $V\in\{1,U_b,U_g\}$, $f\in\{1/4,1/2\}$, with smallest margin $+0.32446888$ against the clamped target. For $f>1/2$ the monotonicity argument replaces the last term by $\sqrt{2}(N-n)/\sqrt{n}$, decreasing $n$ preserves the bound.

### Length shift $Y_*=y+4r$

In the outer squared-length inequalities below the retained pocket is replaced by the full remainder $N$, at the cost of increasing the excursion length from $y$ to
$$Y_*=y+C_Yr=y+4r.$$
The first line of (11) pays for this length: the credit check
$2\pi(1-c)^2-C_Y^2f_0(U_g-m_0)=4.60839>0$ covers $C_Y^2r\le16f_0(U_g-m_0)$ for $r\le f_0N$. Further,
$$Y_*^2-y^2=8yr+16r^2,$$
and because $y\ge\sqrt{2\pi(1-f_0)(1-M_g)}$ gives $2C_Yy_{\min}-4\pi=+0.946602>0$, one has
$$Y_*^2-y^2\ge8yr\ge4\pi r.$$
The expansion and inequality are also part of Lean theorem `v28_direct_cap_and_b4_weights`. This permits replacing $n$ by $N$ in every outer squared-length inequality; no geometric realization of the increased length is needed.

## 6. Three arc lengths

Choose coordinates so the skipped arc and the excursion run from $(q,0)$ to $(-q,0)$, $q>0$. Close each by the base for signed area. Let $s$ be the convex segment area of the skipped arc and $h$ its maximum height; the remaining inner arc has signed area $m-s$, the excursion has signed area $s+n$, and its height is at most $h+d+1/j$. Convexity gives $qh\le s\le m$, and $w,y\ge2q$.

**Signed area inequality (Dirichlet–Wirtinger).** For a curve $X$ of length $b$ and a unit-speed reference $C$ with the same endpoints and continuous piecewise smooth tangent, for $R>0$ with $\ell\le2\pi R$,
$$\mathcal A(X)\le\mathcal A(C)+\frac{R(b^2-\ell^2)}{2\ell}+\int_0^\ell(RC''-JC')\cdot(X-C)\,du.\tag{13}$$
Indeed the difference is $\frac12\int(R|e'|^2-Je\cdot e')$ with $e=X-C$; rotating by $-u/(2R)$ makes it $\frac R2\int(|v'|^2-|v|^2/(4R^2))\ge0$ by Dirichlet Wirtinger since $v$ vanishes at both ends. For a circular reference of half-angle $z$ and half-chord $a$, this gives
$$b^2\ge4z\left[\mathcal A(X)+a^2\cot z\right].\tag{14}$$
Use (14) with half-chord $q$ and pairs $(w,m-s),(x,s),(y,s+n)$.

**Inner height.** For a secant chord, center the horizontal intervals of the upper convex segment. The combined speed satisfies $2\sqrt{1+((r'-l')/2)^2}\le\sqrt{1+(l')^2}+\sqrt{1+(r')^2}$; a top flat keeps its length. When a supporting chord skips the long way, center the bottom face and retain both tails. Splitting at $(0,h)$ and using the triangle area $qh$ gives
$$x^2\ge4(q^2+h^2),\qquad x^2\ge8z(s-qh)+4z(q^2+h^2)\cot z.\tag{15}$$

**Outer ceiling.** For $0<\beta<\pi$, $\xi\ge0$, $j_*=2\beta+\xi\le2\pi$, set
$$R=\frac{2q}{2\sin\beta+\xi},\qquad H_0=R(1-\cos\beta).$$
Travel straight for $\xi R$ between two left turns of radius $R$ and angle $\beta$. On the circular arcs $RC''=JC'$; on the straight part $-JC'$ points up, so the integral in (13) is at most $\xi R(h+d+1/j-H_0)$. Substitution gives
$$y^2\ge2j_*\left[s+n+R^2(\sin\beta\cos\beta+\xi/2)-\xi R(h+d+1/j)\right].\tag{16}$$
The excursion may cross below the chord; only its upper support was used. The coefficients of $n$ in (14) and (16) are at most $4\pi$, so the replacement $y\mapsto Y_*$ of Section 5 is legitimate.

## 7. Compactness and the finite 5D inequality

Along a minimizing sequence with fixed positive shortfall, Sections 4–6 leave only proper excursions with
$$\alpha w+Ax+Y_*<\mathcal T_{\mathrm{cl}}(m,V)\le\mathrm{cap}.$$
Thus all lengths are bounded. The verified cutoffs
$$2q_{\max}(\alpha+A+1)-\mathrm{cap}=+0.05786184>0,\qquad 6A-\mathrm{cap}=+1.66026184>0$$
give $q\le q_{\max}=0.77$ and $h\le h_{\max}=3$ by (15) and straight distances. Take a convergent subsequence of the three lengths and the five scalars $(m,V,q,s,h)$. Every inequality (14)–(16) passes to the limit with $Y_*,N$ in place of $y,n$ and $d$ in place of $d+1/j$; for fixed angles $R$ is linear in $q$, so the bounds are polynomial even at $q=0$. The strict shortfall persists.

The remaining obligation is finite. On
$$m_0\le m\le M_g,\quad 1\le V\le U_g,\quad 0\le q\le q_{\max},\quad 0\le h\le h_{\max},\quad qh\le s\le m,$$
take nonnegative $w,x,Y_*$ satisfying the squared bounds (14)–(16) and $w,Y_*\ge2q$. Then
$$\alpha w+Ax+Y_*\ge\mathcal T_{\mathrm{cl}}(m,V).\tag{17}$$
The target is affine on each of the four regions cut by $M_b,U_b$. `verify_boxes_v28.py` performs sound 5D interval branch-and-bound on each region using a **fixed region origin**: on a region with lower-left corner $(m_{\mathrm{reg,lo}},v_{\mathrm{reg,lo}})$ and affine coefficients $(g_m,g_v)$,
$$\text{target}(m,V)=\text{base}+g_m(m-m_{\mathrm{reg,lo}})+g_v(V-v_{\mathrm{reg,lo}}),$$
with exact four-corner agreement with $\mathcal T_{\mathrm{cl}}$ asserted before the search. At each box, float angles propose reference circular/ceiling coefficients; Arb rigorously checks angle admissibility and polynomial enclosures; a leaf is accepted only via a positive direct lower bound or a centered mean-value bound with sound interval derivatives. Observed totals at both 200-bit and 256-bit Arb:
$$R_1:\ 16158,\quad R_2:\ 7230,\quad R_3:\ 1389,\quad R_4:\ 1519,\qquad \text{total }26\,296\text{ proved leaves},$$
with minimum margin $7.6111\times10^{-9}>0$. The four regions share their boundaries, so there is no gap.

## 8. Arithmetic verification and scope

Run `bash replay.sh` from this directory to verify `SHA256SUMS`, replay all seven verifiers, and check counts, margins, and axioms. The engines are:

1. **256-bit Arb scalars** (`verify_scalars_v28.py`): exact parameter ordering, $\eta>0$, $C_0-C_{0,\mathrm{req}}>0$, $2\lambda>\pi$, the three envelope inequalities, Lemma A3 floor, $g'(\xi_{\max})>0$, the dual Lawlor formulas $J_1,J_2$ overlap, direct cap, four $\Delta$-corners, Region A/B pocket margins, cpress, 18 detached/enclosing corners, 18 B4 corners, $Y_*$ direct/credit, and both compactness cutoffs. All 65 checks pass.
2. **True 256-bit `mpmath.iv`** (`verify_mpmath_v28.py`): independent implementation with `mp.iv.prec=256`, strict post-bisection bracket assertions, dual-formula overlap, and exact `Fraction` minimum before interval conversion. All 63 checks pass and agree with 256-bit Arb to more than 16 significant digits.
3. **Exact rational dual** (`verify_dual_exact.py`, `verify_dual_arb.py`): pure `Fraction` verification of the 96-cell dual certificate, zero floats; 256-bit Arb cross-check of cell slacks and exponential integral.
4. **5D Arb branch-and-bound** (`verify_boxes_v28.py`): 26,296 leaves at 200-bit and at 256-bit, minimum margin $7.6111\times10^{-9}$.
5. **Adversarial falsification** (`falsify_v28.py`): 12,819 valid shapes in 8 families (wrapped caps, non-convex annuli, eccentric crescents, deep bays, detached disks, enclosing ellipses, multi-pocket disks, extreme aspect ratios), zero violations.
6. **Lean 4.37.0** (`AuditV28.lean`): 20 theorems, zero `sorry`, zero `native_decide`, every theorem depends only on `[propext, Classical.choice, Quot.sound]`. The six referee-required items are `v28_rational_bounds`, `v28_lemma_a3_identity` + `v28_A3_monotone`, `v28_clamped_target_monotone_and_cover`, `v28_envelope_algebra`, `v28_dual_weight_algebra_and_bv_contradiction` (with exact log coefficients, Abel sum, upward-jump nonpositivity, and jump identity helpers), and `v28_direct_cap_and_b4_weights`.

**Scope.** The complete argument is conditional on the cited external theorems (De Lellis–Robyr level-set framework, Lawlor's weighted double-bubble theorem) and on correct execution of the interval/rational verifiers. Lean checks only the exact rational identities and algebraic implications listed in [VERIFICATION.md](VERIFICATION.md); it does not formalize the real logarithm/trigonometric intervals, the 5D subdivision, the BV chain/product rules, or the geometric lemmas. The result has not been externally peer reviewed as a fully formal proof.
