# When a change of lift can make the witness additive

WILD · [Recourse](../../../../../../OBLIGATIONS.md) · Author argument

**Decision.** For bounded integer prices, polynomial positive size and polynomial ambient dimension, a polynomial nonnegative rank on the retained target slack table is **equivalent** to having an additive section there after polynomial redesign, assuming a polynomial positive lift of some pair exists. One can keep the old pair and add a common polytope. No bound on the old negative lift is required. The same equivalence holds for arbitrary real prices if the retained columns include a winner per row, or if both starting lifts are polynomial. Constant mixed dimension buys no further polynomial feasibility under these assumptions.

The polynomial statement for integer prices allows a polynomial number of bits per coefficient. The criterion is nonuniform and concerns real lift size. It makes no assertion about locating a section, recognizing a cheap subtable or generating a pair uniformly.

## Exact and shifted statements

Fix a nonempty pair $C+Q=R$ in dimension $`D\ge1`$, a lift of $R$ with $m$ inequalities and, only when specified, a lift of $Q$ with $a$ inequalities. Free equations, unbounded fibers and affine projections are allowed. Select any finite nonempty lists of prices $`w_i`$ and vertices $`x_j`$ of $C$. A section selects $`q_i\in Q`$ once per price and a preimage of $`x_j+q_i`$ per cell, common to every objective. Allow defect $`h_Q(w_i)-w_i\cdot q_i\le\tau`$, with $`\tau\ge0`$. Call it additive if the preimages are $`u_i+v_j`$ for some vectors. This is precisely zero mixed dimension. Write

```math
S_{ij}=h_C(w_i)-w_i\cdot x_j,\qquad
r=\mathop{\mathrm{rank}}\nolimits_+(S+\tau J),\qquad J_{ij}=1.
```

**Necessary.** For an additive section, $`r\le m+1`$. Use nonnegative optimal dual multipliers for the support rows on $R$. Every lifted slack is an additive nonnegative array, so shifting its minimum gives nonnegative row and column terms. The column terms use $m$ factors. All row terms and the unused part of the defect allowance merge into one. More generally, for mixed dimension $g$, [the restricted cone argument](../joint-feature/span.md#exact-comparison) at `f0b628389aaa5d95232d1a7512f4f544e6dcdaf3` gives

```math
r\le1+\sum_{s=1}^{g+1}\binom ms. \qquad (1)
```

Indeed all translated points project exactly, so the duals annihilate the mixed differences. The same unused row budget restores the shift. This implication applies to **every** redesigned pair.

**Sufficient.** A factorization $`S+\tau J=UV`$ gives a polytope $P$ containing all $`x_j`$ and satisfying $`h_P(w_i)\le h_C(w_i)+\tau`$. Take

```math
h_C(w_i)+\tau-w_i\cdot x=(Uz)_i\quad\text{for every }i,\qquad z\ge0,
```

and bound $x$ by a coordinate box containing the retained columns. The lifts of those columns use $V$. Put $b=r+2D$ for the inequality budget. This is the sandwich argument of [Braun, Fiorini, Pokutta and Steurer, v3, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7). A different supplied $P$ with those properties can use its own budget $b$.

In each construction below choose one true optimizer $`q_i`$ of $Q$ at each price. When needed use a true optimizer $`r_i`$ of $R$ as well. The changed terms are always $Q'=Q+H$ and $R'=R+H$ for the **same** $H$. Consequently the full identity holds on every direction, with the full faces added at ties. We choose one optimizer only to give a section.

### Case 1 — a retained winner on every row

For each row choose such a winner $`x_{j(i)}`$. Add $H=P$. The point $`q'_i=q_i+x_{j(i)}`$ has defect at most $`\tau`$ in $Q'$ and belongs to $R$. Use the product lift of $R+P$ with a preimage of $`q'_i`$ in the first factor and a preimage of $`x_j`$ in the second. This is additive with positive size at most $m+b$. Having one true winner in $P$ per row suffices even if outside the retained list.

### Case 2 — a facet for each nonzero price

Suppose a full-dimensional auxiliary polytope $T$ has a facet with outward normal $`w_i`$ for every nonzero tested price. Choose $`t_i`$ in the relative interior of that facet, or in the interior of $T$ for price zero. Choose $`p_i\in P`$ with

```math
w_i\cdot p_i=\min(h_P(w_i),h_C(w_i)).
```

This is possible by interpolating between an optimizer of $P$ and any retained column. Then $`d_i=p_i+q_i-r_i`$ satisfies $`w_i\cdot d_i\le0`$. Hence for some single sufficiently large $`K\gt0`$,

```math
K t_i+d_i\in K T\quad\text{for all }i. \qquad (2)
```

Only the designated facet is tight at $`t_i`$ for nonzero price. It tolerates the displacement, including a tangential one, and every other facet has slack growing linearly in $K$. At zero price all facets have this slack. Finiteness gives the common choice.

Add $H=P+KT$. Then $`q'_i=q_i+p_i+Kt_i`$ has defect at most $`\tau`$. Lift the translated point in the product $R+KT+P$ using

```math
(r_i,\ Kt_i+d_i,\ x_j).
```

Choose preimages separately in each factor. The sum is exactly $`x_j+q'_i`$. This costs $`m+b+\mathrm{xc}(T)`$ positive inequalities. In both cases so far any available negative lift pays only the cost of $H$ in addition to $a$.

### Case 3 — arbitrary prices with both lifts available

Add $`H=\mathrm{conv}(R\cup(Q+P))`$. At a tested price $`h_H`$ lies in $`[h_R,h_R+\tau]`$, so use $`q'_i=q_i+r_i`$. Lift the translated point via the product $R+H$, selecting $`r_i`$ in the first factor and the branch $Q+P$ with choices $`q_i,x_j`$ in the second. The branch is constant and all varying entries separate. This uses at most $m+a+b+2$ inequalities for $H$, paid once on each side of the identity. Indeed homogenize the two descriptions with two nonnegative weights summing to one, scaling the translation in each projection by its weight. At weight zero the homogeneous directions project to zero because each projected set is bounded. Choose the zero vector for that branch. This proves the assertion also for unbounded lifts.

### Several rectangles on the same pair

Use a separate $`P_h`$ per rectangle. In Case 1 or 2 add their sum and, when needed, **one** dilate $KT$. In row $i$ choose $`p_{ih}`$ as prescribed for each applicable rectangle and as a true optimizer for the others. Use the same $`q_i,r_i,t_i`$ for all applicable rectangles. For rectangle $h$ put $`x_j`$ in factor $`P_h`$, leave the other factors at $`p_{if}`$ and use (2) with $`d_{ih}`$ for the active factor. In Case 1 use $`q_i+p_{ih}`$ in $R$ instead. In Case 3 add all the hulls, choosing $`r_i`$ in each applicable hull for the negative point and true optimizers in the others. In the positive lift switch just the applicable hull used for the cell to its $`Q+P_h`$ branch, taking $`r_i`$ in $R$.

Thus one negative point serves a given row across the menu. Its defect is at most the sum of applicable allowances, zero for exact tests. Every rule gives honest preimages on its entire rectangle. On overlaps the rules can give different preimages of the same point. A partition gives a single section everywhere. Nothing here forces different rules to agree on lifted coordinates of overlaps. If the same column list is used throughout, one can instead stack the slack factorizations and apply the single-rectangle result directly.

## All bounded integer rays with a small lift

For $`B\ge0`$ integral there is a full-dimensional $T$ in dimension $D$ as in Case 2 simultaneously for all nonzero integer prices of maximum absolute coordinate at most $`2^B`$. It has a lift with at most

```math
2G+2D\quad\text{inequalities},\qquad
G=2D-1+D(B+1)(B+3). \qquad (3)
```

The same conclusion covers positive multiples of these prices. Rational lists can clear denominators row by row, using the resulting bit bound only to construct $T$. The original scores and defect allowances are unchanged.

**A homogeneous function.** Compute all $`|w_i|`$ and their maximum $M$ once. For each coordinate start $`(x,y)=(M,|w_i|)`$. Repeat the following $B+1$ times. Start $z=x$ and, for $`j=B-1,\ldots,0`$, replace $z$ by $`|z-2^j y|`$. Set

```math
v=\min(z,|z-y|),\qquad
(x,y)\leftarrow(\max(y,v),\min(y,v)).
```

Take $f(w)$ to be the sum of the final smaller coordinates. This nonnegative continuous homogeneous function costs at most $G$ binary maxima in a signed graph. Each absolute value is one maximum, the last minimum costs one more after the absolute value, and the sort needs only one maximum since the two outputs sum to the two inputs. Ties do not change either sorted output. The bound counts physical operations, with arbitrary fan-out of already computed values.

On the stated integers each round preserves $`0\le y\le x\le2^B`$ and at least halves the smaller coordinate. Indeed for $`y\ge1`$ the initial $`x\le2^B y`$. The descending absolute differences bring the residual into $[0,y]$ by successively halving the upper bound. Only then does the minimum bring it into $[0,y/2]$. If $y=0$, the smaller coordinate stays zero. Integrality gives $f(w)=0$ after the indicated rounds. [Facets.lean](Facets.lean) checks this arithmetic. Omitting the final fold against $y$ can leave $z=2y$, for which the displayed minimum alone gives $y$.

Conversely the nonzero zero set lies on a finite union of rays. On any branch each two-coordinate update acts on the pair by an invertible linear map. The residual and $v$ are of the form $`\pm x+c y`$, and the sort permutes $y,v$. This remains true for either branch at equality. Therefore a final zero forces a nontrivial linear relation between $M$ and $`|w_i|`$ for every $i$. For $`M\gt0`$ only finitely many ratios $`|w_i|/M`$ are possible, even accounting for all branch choices.

**From zeros to facets.** Write $`f=h_A-h_Z`$ with lifts of at most $2G$ inequalities per term by the [signed triangular construction](../joint-feature/prices.md#what-a-scalar-graph-does-imply) at `f0b628389aaa5d95232d1a7512f4f544e6dcdaf3`. That construction works for arbitrary homogeneous signed graphs by expressing each maximum as an affine term plus a positive part. Its two triangular supports differ by the signed output whether or not that output is convex. Compare [Hertrich and Loho, v4, Theorem 4.1 and Proposition 4.2](https://arxiv.org/pdf/2411.03006v4#page=12) for the size conversion. Here $`Z\subseteq A`$ by nonnegativity. At every nonzero zero $w$, $`F_Z(w)\subseteq F_A(w)`$.

If $`F_A(w)`$ had dimension below $D-1$, there would be a direction $v$ independent of $w$ constant as a linear functional on that face. For sufficiently small real $s$, all of $`F_A(w)`$ and no other vertices of $A$ maximize $w+sv$, by finiteness. A point of $`F_Z(w)`$ still attains that value, contradicting the finite-ray conclusion. Thus this face has dimension $D-1$. Add the unit cube to $A$ to get a full-dimensional $T$. At each such price the exposed face still has dimension $D-1$, proving (3).

**Boundaries.** The cost of $T$ for constant-size prices is linear in dimension. The bounded-height result forces a facet at each individual test ray. It does not establish a refinement of all normal cones between the rays. The dilation in (2), the list of equations from the sandwich, or the factors of $`S+\tau J`$ may have uncontrolled description complexity. A small lift for $H$ alone does not give a cheap original pair. These are conditional structural implications for redesign, with explicit controls only on tractable families.
