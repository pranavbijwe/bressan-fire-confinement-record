# Statement check and scope audit

## 1. Bressan's disconnected-barrier formulation

The theorem proved in [PROOF.md](PROOF.md) concerns the following formulation of planar fire confinement (Bressan's formulation with cumulative rectifiable length and possibly disconnected barriers).

- **Initial fire:** a nonempty open disk $D_0\subset\mathbb R^2$.
- **Barriers:** for every time $b\ge0$ a set $\gamma(b)\subset\mathbb R^2$ which is rectifiable, with the barriers increasing by inclusion ($\gamma(b_1)\subseteq\gamma(b_2)$ for $b_1\le b_2$), and with cumulative length
  $$\mathcal H^1(\gamma(b))\le \lambda b,\qquad \lambda=\frac{833}{500}=1.6660.$$
  No connectedness, graph structure, or regularity of $\gamma(b)$ beyond rectifiability is required. Barriers may be disconnected, may be non-convex, and may accumulate.
- **Paths / admissible strategies:** an absolutely continuous path $x:[0,B]\to\mathbb R^2$ with $|x'(s)|\le1$ almost everywhere, starting in $D_0$, and satisfying $x(s)\notin\gamma(s)$ for every $s$, including endpoints. Thus hitting the wall at the terminal time is forbidden.
- **Conclusion:** for every $b>0$ the reachable set at time $b$ contains a measurable subset of area greater than
  $$t^2b^2=\left(\frac{1741}{2000}\right)^2b^2=0.75777025\,b^2.$$
  In particular, no such strategy confines the fire: confinement with $\mathcal H^1(\gamma(b))\le\lambda b$ and bounded reachable area for all $b$ is impossible.

This is exactly the Bressan-style non-confinement statement: a barrier strategy is admissible if it is inclusion-nested, rectifiable at each time, and has length budget $\lambda b$; the conclusion is a quantitative lower bound on the area of the reachable set. The half-open convention was made explicit above (no path may touch the barrier at any time, including the endpoint); in the proof, waiting, nesting, and the Borel-hull replacement preserve this convention.

## 2. Comparison with Bressan–Talamini, arXiv:2610.36919v1

Bressan and Talamini, arXiv:2610.36919v1, prove the same form of non-confinement for cumulative rectifiable barriers under the state-constrained Hamilton–Jacobi / BV level-set framework, with lower-bound constant

$$\lambda_{\mathrm{BT}}=1.6262117.$$

The present certificate improves this by

$$\lambda-\lambda_{\mathrm{BT}}=\frac{833}{500}-1.6262117=0.0397883>0$$

and improves the previous package constant $1.6616$ by $+0.0044$. The two formulations agree on what is allowed (disconnected barriers, cumulative length budget, speed-one paths): no extra restriction is imposed here, and no compactness or regularity hypothesis hidden in the older `E_wrap`/free-boundary route is used.

## 3. Zero conditional assumptions

The certificate is unconditional in the following precise sense. It does **not** assume or prove:

- any `E_wrap` compactness assertion or a priori diameter/curvature bounds on a minimizer;
- free-boundary regularity, $C^{1,1}$ regularity, Euler–Lagrange equations, Young's law at triple junctions, or classification of minimizers;
- connectedness or simple-connectivity of barriers or of the late set;
- convexity of the late set, or existence of a minimizing pair $(K^*,W^*)$;
- non-concentration / non-Cantor behavior of contact sets;
- any conjectural numerical bound beyond the verified parameters.

The proof uses only:

1. the De Lellis–Robyr / Bressan–Talamini BV level-set framework for the reachable-time function (as in the cited paper);
2. Lawlor's weighted double-bubble theorem for two-chamber clusters with weights satisfying the strict triangle inequalities $1<A<\alpha<A+1$;
3. elementary BV chain rule/coarea, slicing, planar isoperimetry, and the Dirichlet–Wirtinger signed-area inequality;
4. exact rational arithmetic and 200/256-bit interval arithmetic for the finite scalar, dual-weight, and 5D B&B checks;
5. the pinned Lean 4.37.0 kernel checks of selected exact rational algebra.

## 4. What is proved by each engine (and what is not)

| Item | Engine | Status |
|---|---|---|
| Exact parameter identities, $\eta>0$, $C_0>C_{0,\rm req}$, $L,\mathrm{cap}$, cutoffs, Lemma A3 floor | Arb, mpmath.iv, Lean `decide +kernel` | Verified |
| Envelope inequalities at $k^2,k^3,k$ | 256-bit Arb, 256-bit mpmath.iv | Verified ($>10^{-12}$ margins) |
| Dual weight nonnegativity, jump, 96 cell inequalities, positive integral | exact `Fraction`, 256-bit Arb, 256-bit mpmath.iv | Verified |
| Lawlor bubble brackets, $J_1/J_2$ overlap, $g'(\xi_{\max})>0$, direct cap, pockets, B4, $Y_*=y+4r$ | 256-bit Arb, 256-bit mpmath.iv | Verified |
| 5D flat-roof inequality on $[m_0,M_g]\times[1,U_g]$ (4 clamped regions) | 200-bit and 256-bit Arb B&B | Verified, 26,296 leaves |
| Exact rational identities and algebraic implications listed in §5 | Lean 4.37.0 | Kernel-checked, standard axioms only |

**Honest scope.** This is a computer-assisted mathematical proof, not a fully formal proof in a proof assistant and not yet externally peer reviewed. The mathematical argument is conditional on the cited external theorems and on correct execution of the included verifiers. Lean does **not** formalize the real logarithm/trigonometric interval enclosures, the 5D subdivision, the BV chain/product rules, or the geometric lemmas; see [VERIFICATION.md](VERIFICATION.md) for the exact list of Lean theorems.

## 5. Check of the five referee-requested patches

1. `verify_boxes_v28.py` uses the fixed region origin in `target_true` and asserts exact four-corner agreement with $\mathcal T_{\mathrm{cl}}$; all four regions pass with 26,296 proved leaves and minimum margin $7.6111\times10^{-9}>0$ at both 200-bit and 256-bit Arb.
2. `verify_mpmath_v28.py` uses `mp.iv.prec=256`, strict post-loop bracket assertions, lawlor $J_1/J_2$ overlap, and exact `Fraction` minimum before interval conversion; 63/63 checks pass and agree with 256-bit Arb to 16+ digits.
3. `verify_dual_arb.py` has the `min_slack_arb` initialization fixed and reports $0.1692344747726496$; `verify_dual_exact.py` performs the same check in pure `Fraction` arithmetic (96/96 cells, zero floats).
4. `verify_scalars_v28.py` asserts $g'(\xi_{\max})=A\sin\theta\sqrt H>0$ ($+0.29634192$) and $J_1$ overlaps $J_2$; `weights_v28.json` metadata is `v28_k4075_t8705_P2_n32` ($P=2$, $n=32$, 96 global cells).
5. `AuditV28.lean` deletes the vacuous `∨ True` stub, fixes the $1.6660=833/500$ comment, and contains all six checklist theorem groups with `0 sorry`, `0 native_decide`, and `#print axioms` on every theorem: only `[propext, Classical.choice, Quot.sound]`.

## 6. Priority and attribution

Sole human author: **Pranav Bijwe**. AI methodology: the package was assembled, patched, replayed, and documented with assistance from DeepSeek; the independent blind referee verification, exact checks, Lean checklist, and 12,819-shape falsification suite were produced with Gemini 4 Neon. No priority claim is made beyond reporting the recorded constant $1.6660$ and its reproducible certificate.
