# One parent against many common subtractions

**Author result for [faces](../../../../../../OBLIGATIONS.md).** A proposed proof by removing common summands from arbitrary supplied pairs has a quantifier problem. For any fixed polynomial list of the restrictions below, one polynomial pair can defeat **all** net subtractions on those children if polynomial pairs exist at all. Even a tiny positive residual can keep nearly every row, and erasing the last copy without a new addition costs an ordinary formulation. The adversary pays more than the minimum. This leaves the [record test](../../../../SPRINT.md) Open.

## The list and the cost

Use the notation and the local construction in [pyramid.md](pyramid.md) at `0f885239b597095ed8ea6db9eaf1617fb4551338`. Start with any pair $`Q,\ R=C_m+Q`$ of cost $`M=a+b`$, including a minimizing pair. Translate both to make $`0\in Q`$. Write $`d=D_m`$. Specify $t$ distinct nonempty proper faces $`F_i`$ in advance. For each specify

* a nonempty compact set $`U_i`$ of unit prices each exposing **exactly** $`F_i`$,
* a linear map $`P_i`$ sending $`F_i`$ onto $`C_{n_i}`$, every vertex to a displayed word, $`n_i\ge3`$,
* a polytope $`G_i`$ with a lift of $`g_i`$ inequalities containing $`v-c_i`$ for every vertex $v$ of $`C_m`$ outside $`F_i`$, with $`h_{G_i}(q)\lt0`$ on $`U_i`$. Here $`c_i`$ is the vertex average of $`F_i`$.

The third item is a price test. If $`h_{G_i}(w)\lt0`$, every vertex outside $`F_i`$ loses to $`c_i`$. No claim is needed when that support is zero.

For an integer $`H\ge4`$ there is one pair $`\widehat Q,\widehat R=C_m+\widehat Q`$ with total cost at most $`2H+B`$, where one explicit allowance is

```math
\begin{aligned}
 B={}&2+M+4d+2\sum_i g_i+14t+4\\[0pt]
 &+\sum_i\left[((n_i+1)^2+3)a+(n_i+2)b+4d+(n_i+1)\right].
                                                                       \qquad (5)
\end{aligned}
```

Fix **any** listed index and $`q\in U_i`$. Expose both terms at $q$ and apply $`P_i`$. The child has the exact full support difference $`h_{n_i}`$. Suppose its negative term is replaced by a body with support linear on each old vertex cone, and its positive term replaced by any body restoring the exact difference. Even with fresh optimal lifts the combined endpoint cost is at least

```math
 \min\{2H,\mathrm{xc}(C_{n_i})\}.                                  \qquad (6)
```

In particular (6) covers subtracting any common Minkowski summand. This includes subtractions at the parent or along a nested sequence with the same composite exposure and projection on the original bodies. Each whole exposed face and each linear image respects addition. A chain of subtractions therefore leaves a summand of the original child. The bound does not require the old lifts to move continuously, or hold any particular feasible basis or preimage fixed.

If $`F_i`$ is an affine copy of the target, **every** surjection from that face to the target works even if chosen later. More generally another surjection with the same kernel on $`W_i=\mathrm{span}(F_i-F_i)`$ works. The local negative body lies in $`W_i`$, up to translation. The two images then differ by an invertible linear map and translation. The pyramid, its polygon face and the projected cost after additions are preserved. At a face with more freedom the specified map matters.

## Affordable price tests

For a finite list of $r$ prices exposing the same face, use a box containing every outside difference intersected with $r$ halfspaces. For each listed price set its upper bound to the maximum value on the outside differences. This is strictly negative. Thus $`g_i\le 2d+r`$, including for nonlinear completions. For general compact sets the hull of the outside differences works, possibly at high cost.

A stronger uniform bound applies to fixing $k$ bits. Complement any fixed ones. This acts by an invertible affine transformation on the entire display since products of two complemented or uncomplemented bits are affine combinations of the displayed coordinates. Transfer differences by the linear part and prices by the corresponding pullback. Work with the zero fixing and split coordinates into the retained display and those involving a fixed bit. Put the retained differences in a box. In the other coordinates take the hull of all outside readings. For each of the $`2^k-1`$ nonzero fixed strings these are affine in the remaining $`m-k`$ bits, so use a cube and the convex hull construction. The product gives

```math
 g_i\le 2d+(2^k-1)(2(m-k)+1).
```

Any exposing price is zero on retained coordinates by full dimension of the retained display, and strictly negative on every outside reading. Thus the box is harmless. For every prescribed $`\epsilon\gt0`$ the same count covers the **entire** set of unit prices whose outside gaps are at least $`\epsilon`$, when nonempty. The final parent may depend on $`\epsilon`$. No uniform coefficient bound or zero-margin conclusion follows.

## Sharing one polygon across all bases

For each $i$ take (2) in [the local proof](pyramid.md#coupling-the-apex-to-the-whole-negative-body), using exactly the same $T$ and possibly unrelated embeddings $`J_i`$. Write the pieces $`A_i^\pm,B_i^\pm`$ and negative body $`N_i`$. Let $`r_i`$ be translation vectors to be fixed below. Construct a body $`X^\pm`$ for each sign. Use nonnegative masses $`\alpha_i,\beta_i`$ with $`\sum_i(\alpha_i+\beta_i)=1`$. Take outputs

```math
 \sum_i\big((\alpha_i+\beta_i)r_i+x_i+y_i+J_i z_i\big),\qquad
 x_i\in\alpha_i A_i^\pm,\quad y_i\in\beta_i B_i^\pm,                   \qquad (7)
```

with the following additional constraints.

```math
 z_i\in[-\alpha_i,\alpha_i]^2,\qquad
 \sum_i z_i\in\left(\sum_i\alpha_i\right)T.                            \qquad (8)
```

The masses are input variables of the lift. All scaled memberships use homogenized lifts, valid also at zero mass as explained before (2). Equation (8) charges just one polygon lift on each side. It allows more mixed points than separate constraints $`z_i\in\alpha_i T`$. At a pure index it is exact. We prove that this relaxation preserves the required support difference on the **final** bodies, including the prices that prefer mixed points.

Choose $`L\ge1`$ bounding the Euclidean norms of all points of all $`B_i^\pm`$, $`A_i^\pm+J_i[-1,1]^2`$ and $Q$. For any unit price $w$, let $`p_i=w\cdot r_i`$ and $`p_*=\max_i p_i`$. For either sign,

```math
 p_*-L\le h_{X^\pm}(w)\le p_*+L .
```

Also every positive-mass index in **any** optimum has $`p_i\ge p_*-2L`$. Otherwise transfer its two masses to a maximizing index $j$, adding $`z_i`$ to $`z_j`$. The box inequalities and total membership are preserved by addition. Use arbitrary new scaled points of the matching type at $j$, keeping the old contributions there. By convexity this is feasible. The unshifted contribution lost is at most $`2L(\alpha_i+\beta_i)`$ and the translation gain is larger. This proves the assertion. In particular a gap exceeding $`2L`$ isolates the top index even for the relaxed system.

## The other branch and all prices

Choose scalars $`s_i\gt0`$ such that $`s_i h_{G_i}(w)\lt-(5\sqrt d+4)L`$ on $`U_i`$ by compactness. Form

```math
 S=\mathrm{conv}\bigcup_i(r_i+s_i G_i)+[-5L,5L]^d,\qquad
 \widehat Q=\mathrm{conv}\big(X^-\cup(S+Q)\big),\quad
 \widehat R=\mathrm{conv}\big(X^+\cup(S+R)\big).
```

Take $`r_i`$ so that throughout $`U_i`$ one has $`p_i-p_j\gt 2L`$ for every $`j\ne i`$, and $`p_j+s_j h_{G_j}(w)\lt p_i-(5\sqrt d+4)L`$ there for every such $j$. To see existence let $c$ be the average of all target vertices. On $`U_i`$ one has $`w\cdot(c_i-c)\gt0`$. If $`F_j\not\subseteq F_i`$ one also has $`w\cdot(c_i-c_j)\gt0`$. Both strict inequalities have positive margins on these compact sets. Thus for a sufficiently small common $`\delta\gt0`$ the vectors $`(1+\delta\dim F_i)(c_i-c)`$ strictly select the desired index on each set. When $`F_j\subsetneq F_i`$ the dimension factor breaks the original tie. Scale all vectors by one large constant to get the required $`r_i`$.

For any unit $w$ put $`l=h_{S+Q}(w)`$. Always

```math
 h_{X^+}(w)\le h_{X^-}(w)+h_{C_m}(w).                               \qquad (9)
```

Indeed for fixed masses and plane coordinates the support contributions of the $A$ terms change by $`\alpha_i h_{F_i}(w)`$, and the $B$ terms by $`\beta_i`$ times the support of the top layer of $`F_i`$. Both supports are bounded above by $`h_{C_m}(w)`$. Taking maxima gives (9).

If $`l\ge h_{X^-}(w)`$, the branches $`S+Q,S+R`$ supply equality of the desired difference by (9). Otherwise, for every active index in a negative optimum,

```math
 p_i+s_i h_{G_i}(w)+5L\le l\lt h_{X^-}(w)\le p_*+L,\qquad p_i\ge p_*-2L .
```

Here $`0\in Q`$ and a unit price earns at least $`5L`$ on the cube. Hence $`h_{G_i}(w)\lt0`$ and $`h_{F_i}(w)=h_{C_m}(w)`$. Whenever $`\beta_i\gt0`$ in that optimum, $`h_{B_i^-}(w)\ge h_{A_i^-}(w)`$. Otherwise move that mass to $`\alpha_i`$ with no change to any $`z_j`$. The box grows and (8) remains feasible because $`0\in T`$. This would improve the value. The inequality means that the apex wins against $K$ alone in the local proof, so the top layer also attains $`h_{F_i}(w)`$. This uses the ball test even at equality and covers prices zero on $`W_i`$. Now keep these masses and plane coordinates on the positive side. The value increases by exactly $`h_{C_m}(w)`$. This proves equality in (9) in the remaining case. By homogeneity and uniqueness of supports the displayed pair is exact everywhere.

For $`w\in U_i`$, the separation gives $`l\lt p_i-3L`$. The $X$ terms win strictly on both sides and use only index $i$. Since $w$ annihilates $`W_i`$, the whole optimal images are $`r_i+N_i`$ and $`r_i+F_i+N_i`$. This identifies the child bodies, so [the local endpoint bound](pyramid.md#what-every-endpoint-costs) proves (6).

Finally the four local pieces per index cost at most the second line of (5) by the table in the local proof. Each sign pays $`2t`$ mass inequalities, $`4t`$ box inequalities, at most $`H+1`$ for (8), $`\sum_i g_i+t+2d`$ for $S$ and two masses for the final hull. The original pair in the second branches costs $M$. This proves (5) with every inequality counted.

## Comparison at a record and a legal escape

Take $`M=V(m)`$, $`n_i=m-k_i`$, $`1\le k_i\le c\log_2 m`$ for any fixed $`c\gt0`$. Suppose the whole list including the price tests has polynomial total description in rows. The construction applies at every such size with its actual $M$. Choose $`H=\lceil m^2 B\rceil`$. There are two possibilities.

**First case.** If $`2H\le (3/2)^{\min_i n_i}`$, the combined cost $`\widehat M`$ of minimum lifts for the new parent bodies satisfies $`2H\le\widehat M\le2H+B`$. The lower bound follows by taking even one listed child. For every allowed endpoint of cost $`M'`$ in (6),

```math
 \frac{\widehat M-M'}{\widehat M}\le\frac{B}{2H}\le\frac{1}{2m^2}.       \qquad (10)
```

This includes any choice of preimages, row tightening, basis changes or entirely new lifts producing such bodies. It rules out charging a larger number of newly tight rows on **one** such path, since those rows could all become equations. Even against this inflated starting count the saving misses a fixed fraction and the brief's (2) for every fixed power $`A\ge4`$, cubic and near cubic. In each case $`f(x)/x`$ is eventually increasing, so the required fraction is at least $`k_i/m`$.

**Second case.** Otherwise (5) and the polynomial list bound already give $`M+1\ge(3/2)^{\min_i n_i}/\mathrm{poly}(m)`$ at this size. Thus along any unbounded sequence with $`M\le m^b`$ for fixed $b$, the first case applies eventually and the displayed parent also has polynomial cost. The same calculation applies to a list of subexponential total cost at polynomial $M$, now giving only a subexponential parent. This includes all complete assignments to up to $`c\log_2 m`$ chosen positions at any prescribed positive normalized gap.

**Charge against the minimum.** Manufacturing the new parent and using one of its protected endpoints gives $`M-M'\le M-2H\lt0`$ in the first case. In the other direction, a complete redesign can take the original $`P_i F_Q(q),P_i F_R(q)`$ at cost at most $M$, using only pullback equations and projections. Erasing the negative pyramid and supplying that new negative term in the same step is such a redesign. Even if a sequence of operations is desired, add the new negative term to both sides before removing the entire old negative term. The intermediate pair costs at most $`\widehat M+2a`$ by product lifts. Only the final endpoint cost counts. This is why (6) requires a net subtraction or a coarsening on the negative side. A sequence with both signs can change its normal fan arbitrarily.

**Adversarial choice of price after construction.** Suppose no listed face is a facet, for example a list of ordinary bit fixings with $`n_i\ge3`$. Choose a facet strictly containing a listed face $`F_i`$ and a unit price $`q_*`$ exposing it. For **every** index $j$ that facet contains an outside vertex of $`F_j`$, so $`h_{G_j}(q_*)\ge0`$. Taking a top translation index gives $`h_{S+Q}(q_*)\ge p_*+5L`$. Both second branches win strictly by (9) and keep winning in a neighborhood. Perturb $`q_*`$ slightly toward any price exposing exactly $`F_i`$ and renormalize. The new price exposes exactly $`F_i`$, by intersection of maximizing faces. Both second branches still win. After projection one can subtract the common projected face of $S$ and use the original child lifts for at most $M$ rows. Thus even a **net** subtraction defeats this construction when the price may approach the boundary after the pair is chosen. The margin and the ordering of choices in the theorem matter.

No loss is summed over the menu. There is no stronger rate here for $V$ or the unrestricted signed cost $G$.
