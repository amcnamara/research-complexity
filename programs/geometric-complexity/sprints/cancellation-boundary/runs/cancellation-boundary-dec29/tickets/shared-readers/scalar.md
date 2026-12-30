# One scalar from many restrictions

**Candidate for signed.** An entire tuple is sufficient but is not necessary if the target records enough of each block. This is a one-observation extension of [the simultaneous bound](joint.md). The supervisor already treats sums at adaptive order in [the joint report](../../reports/2026-12-30-022116-joint.md) at `b99c7837bb6a1abf4318663be1e36a5ed1ff3117`. FACE isolates a block of a maximum by a positive exposing center in [the second answer proof](../two-round-faces/fiber.md#second-answer) at `6331afffdbd52899ec3df4bb5f01e85f8fa2f332`. Here we permit a whole polytope of outer weights and keep the leading rank constant.

## Hypothesis and charge

Let $B$ be any nonempty polytope in the nonnegative orthant of $`\mathbb R^k`$ with each coordinate strictly positive somewhere on $B$. For arbitrarily large boxes require one affine substitution with fixed linear part as in [the direct sum](joint.md#model-and-statement), now for **one** scalar target

```math
 g(w_R+Jv)=\lambda_R(v)+
 \max_{\beta\in B}\sum_{i=1}^k\beta_i h_{C_n}(v_i)
 \qquad(\|v\|_\infty\le R).
```

There is one affine correction outside the maximum. It is not enough to have separate uncontrolled offsets inside. This covers a sum, a maximum, the sum of the largest $l$ with $`1\le l\le k`$ by taking the hull of the weight-$l$ incidence vectors, and positive mixtures with unequal weights. The shape of $B$ is free here. The graph still pays for its entire computation.

Use the same notation and hypotheses on $`a,d,B_0,B_1,b,h,r`$ as in the direct sum. For $`3\le t\le r+1`$ put $`p=t-2`$ and $`j=p-d\lceil\log_2(4pB_1+1)\rceil`$. Then

```math
 j\ge1,\quad b+2\lt(3/2)^j
 \quad\Longrightarrow\quad
 h\gt k\left(D_r-2048(r+1)t\lceil\log_2(8t)\rceil\right).
```

For a sum alone one can still use $`p=t-1`$. The same asymptotic estimate holds in either case.

## Proof

The simultaneous weighted registers retain the exact inner support at each step, with no added constant in any block. Thus after the preparation the target retains this outer form on $k$ independent boxes of order $r$. Assuming failure of the bound, fix one possible affine slope matrix of the observation. The [projected kernel argument](joint.md#charge-the-projected-kernel) supplies a block $i$ and a face isomorphic to $`C_{t-1}`$ transverse to the annihilator of that projected kernel.

Require a subface isomorphic to $`C_p`$ **excluding zero**. If zero belongs to the first face its inverse is a vertex. Fix one terminal bit opposite its value there. Otherwise fix any bit. Transversality is inherited. Since zero is in $`C_r`$, a normal exposing just this subface has strictly positive support. Use an exposing normal of the all-ones vertex in each other block, also with positive support.

Choose positive numbers $`s_l`$ such that $s$ uniquely exposes a vertex $`\beta^*`$ of $B$ with $`\beta_i^*\gt0`$. This is possible by first favoring coordinate $i$ sufficiently strongly and then avoiding finitely many ties between distinct vertices by a small perturbation. Scale the inner normals so their respective supports equal $`s_l`$. This gives a common center $u$.

As in the direct sum, lift the inverse price probes of the chosen subface to a linear map $S$ into the joint observation kernel, with arbitrary compensation on the other blocks. Take scores

```math
 Mu+\gamma Sx,\qquad \gamma=1/\beta_i^* .
```

Here $x$ runs over the finite terminal probe set. At a sufficiently large common $M$ each other block stays on its chosen vertex and contributes an affine function of $x$. The chosen block contributes $`M s_i+\gamma h_{C_p}(x)`$ plus a linear translation term. The outer maximizer remains $`\beta^*`$ since the strict gaps against all other vertices grow proportionally to $M$ and the perturbations are bounded. The scalar therefore reduces to $`h_{C_p}(x)`$ plus an affine term. The whole observation is constant. Choose the radius over the finite menu before realizing the actual box, exactly as in [the joint argument](joint.md). The finite-box contradiction applies. For a sum no selection of an outer vertex is necessary, so zero need not be excluded and the extra bit can be retained.

This is a real-score claim. The probes can depend on $B$ and its gaps, with no uniform precision assumption on the weights. A fixed polytope of rational vertices with polynomial bit length permits a small generic integer perturbation after clearing denominators of the relevant comparisons individually. More explicitly, favor $i$ over all other positive coordinates by a power of two exceeding the largest possible total weight divided by the least positive coordinate, using the bit bound. Perturb the other coordinates and this one within a small relative neighborhood preserving positivity of the winning $i$th component. A grid with more points per side than the number of pairs of vertices avoids every tie by the coordinate-line count. The logarithm of this count is polynomial for polynomial dimension and polynomial vertex bit lengths. The resulting strict gaps are at least inverse exponential in a polynomial by rational arithmetic. This observation concerns test precision only.

## On the one host

For compact faces $`F_i`$ in the common dictionary the support of the following polytope gives the outer expression on their support values.

```math
 A_B=\mathrm{conv}\bigcup_{\beta\in\mathrm{vert}(B)}
              \left(\sum_i\beta_i F_i\right).
```

When using [the dense layouts](dense.md) or [the plain placements](plain.md) translate each $`F_i`$ by minus a fixed reading of the all-zero free core assignment. On the test substitution that reading has exactly the affine correction of its block. In the plain case the chosen assignment satisfies every monomial penalty, and its score remains optimal for the common offset. In the dense case any one of its unused-row completions works. The translated supports on the substitution are exactly the independent inner supports. A plain sum needs no translations regardless of signs, since the offsets simply add.

There is an untranslated version even for the other selectors. On the original plain cycles use **all positive signs**, and suppose every outer weight has sum one. Every private edge now reads $`1-Y_\nu`$. In the complemented core variables $`Z_i=1-X_i`$, the single marks read $`Z_i`$ and pair marks read $`Z_i+Z_j-Z_iZ_j`$. For desired prices $`v_i,v_{ij}`$ use $`-v_{ij}`$ at a pair and $`v_i+\sum_{j\ne i} v_{ij}`$ at a single, using symmetric pair notation. These are integer operations with $`O(q)`$ entries per placement and logarithmic extra bits. Increase the protecting multiplier to $`1+2qt\lceil R\rceil`$ for initial box radius $R$. The unpriced constant of the common penalty is the same in every block and so passes through the maximum as one affine term. In particular $B$ equal to the simplex yields the support of the convex hull of the **actual** exposed faces without translations. This hull is contained in the original target. No faciality in that target is asserted.

For any nonempty common addition $Q$ the scalar is $`h_{A_B+Q}-h_Q`$. When the weights sum to one, using the same $Q$ on each component before taking the weighted hull gives exactly $`A_B+Q`$ by convexity. Different exposed pieces of an earlier addition need not agree, so that last commutation requires its stated common summand. This is a lower bound on one specified scalar difference under joint redesign. It does not infer a bound for the unrestricted original support from one for a subset.

## Check

[scalar.py](scalar.py) checks the complemented mark formula on all words at core orders four and five. It verifies 1,500 exact three-block price probes with compensating changes, for a sum, a maximum, the sum of the largest two and an unequal-weight example. The argument about transverse faces and finite boxes retains the [original candidate dependencies](joint.md#checks-and-premises).

```sh
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/shared-readers
python3 -B "$d/scalar.py"
```
