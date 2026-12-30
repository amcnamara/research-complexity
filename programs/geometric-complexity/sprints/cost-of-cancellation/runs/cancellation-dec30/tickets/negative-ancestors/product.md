# Separation of physical comparisons at minimum size

**UNIFORM · signed · author proof.** Use exact scalar support on all real prices, arbitrary real affine operations, biases, skips and unrestricted sharing. Count each physical binary maximum once. Write $g(P)$ for the minimum count for a nonempty polytope $P$. Fix a full-dimensional $K$ on $r$ coordinates with $g(K)=r$, for instance the unit cube. There is no restriction on $P$.

**Claim.** In **every** minimum graph for $`h_P(x)+h_K(y)`$, affine collection separates the physical labels into a minimum graph on $x$ and a minimum graph on $y$. No nonzero comparison coefficient crosses between them. At any fixed $x$, the complete family of compatible backward influences on the first block, including their joint signs, is identical for every $y$. All influences in the second block are nonnegative at every compatible resolution.

The count $g(P)+r$ is already covered by the [strict comparison bound](../full-reading/strict.md) and [surplus argument](../full-reading/surplus.md) at `5d05c21279c8f12e482f4054f6b169ffebb8042c`. The issue here is the **wiring at equality** and the influences even on ties. Compare the [running maxima example](../surviving-jumps/chain.md) at `8105de776fbdeb0ca268e95da2e03e6bb97df0aa`. There the whole output meets its dimension bound. Here one summand can be arbitrarily expensive and cancellation inside it is allowed.

## Physical labels, signs and deletion

Write each physical maximum as $`b+(a-b)_+`$, with $`t_+=\max(0,t)`$. Substitute affine expressions through the graph in topological order. This gives one hinge per original maximum, with slot difference $`z_i`$, output $`r_i`$ and final scalar $F$,

```math
z_i=b_i+v_i x+w_i y+\sum_{j\lt i}A_{ij}r_j,\quad
r_i=(z_i)_+,\qquad F=\ell(x,y)+\sum_i c_i r_i. \qquad (1)
```

Here $`v_i,w_i`$ are rows and $`\ell`$ is affine. A nonzero $`A_{ij}`$ entails a path from physical maximum $j$ to $i$ in the original graph. A path in (1) therefore lifts to a path through those original labels in order. Extra syntactic dependencies can be discarded by building (1) itself, without adding labels.

At a price, put $`s_i=1`$ for $`z_i\gt0`$, $`s_i=0`$ for $`z_i\lt0`$, and allow **every** $`s_i\in[0,1]`$ at zero, one value shared over all uses. Inject a unit perturbation just after gate $i$ and propagate formally, mixing later slots with weights $`s_j,1-s_j`$. Its output coefficient is

```math
\lambda_i=c_i+\sum_{j\gt i}A_{ji}s_j\lambda_j. \qquad (2)
```

Indeed $`b+s_i(a-b)`$ is the slot linearization. Adding the perturbation to the hinge output gives the same perturbation of the physical output. Affine substitution preserves the total coefficient, including bypasses. Reversing slots complements the corresponding choice. Thus a claim about (2) holds in the supplied graph as well. The test does not require the fractions to arise from actual input perturbations.

Two deletion tests will be used.

* At any price take the one-sided directional derivative in arbitrary direction. Strict maxima select one slot, tied maxima take the maximum of the derivatives. At the origin the derivative of the target is the target. A strict maximum there would give an exact smaller graph, hence all $`b_i=0`$ at minimum by induction, and $`\ell(0,0)=0`$.
* If a nontrivial linear combination of hinge functions is affine **globally**, solve for its last hinge with nonzero coefficient and substitute in every later occurrence and the readout. This deletes one physical maximum with no change on any price, including all target ties. Thus in a minimum graph the hinges are independent modulo affine functions. In the [redundant matching chain](../uniform-cost/result.md#what-remains), $`r_p=(r_{p-1})_+=r_{p-1}`$, so a gate with $`\lambda_p=-1`$ disappears by just this test. Repeat to reach one maximum. Local agreement of the slots near a wall would not justify this substitution.

## A two-sided wall test

Take the two outward derivatives along $u$ and $-u$ at the same price and denote their sums on $`z_i,r_i`$ by $`Z_i,R_i`$. For **any** compatible fractions at the center put $`e_i=R_i-s_i Z_i`$. At a strict gate $`e_i=0`$. At a tie with outward slot-difference derivatives $`a_i^+,a_i^-`$,

```math
 e_i=\sum_{\sigma\in\{+,-\}}\big((a_i^\sigma)_+-s_i a_i^\sigma\big)\ge0,\qquad
 D_u F+D_{-u}F=\sum_i c_i R_i=\sum_i \lambda_i e_i . \qquad (3)
```

The identity follows by $Z=AR$ and (2), interchanging the two finite sums. If only $k$ switches, with nonzero slope $t$, and all other gates are strict through the center or tied throughout the segment, then $`e_k=|t|`$. Convexity forces $`\lambda_k\ge0`$ for every choice, even if the persistently tied gates have arbitrary independent fractions. Each one-sided choice on a small open half segment also extends to the center. The same conclusion holds on either side. For simultaneous changes, (3) controls the weighted sum. A negative term with positive weight needs compensation.

[Wall.lean](Wall.lean) proves the defect sign, the opposite-slope value, the finite sum identity and the isolated inference given the derivative and backward equations. The calculus of gates and the graph results below are mathematical arguments. [Gagneux et al., v2, Proposition 6.3](https://arxiv.org/pdf/2501.03017v2#page=12) ([journal](https://doi.org/10.1007/s10851-025-01253-x)) already test downstream path signs at isolated switches. Equation (3) keeps simultaneous changes and every formal fraction in the directed graph. No priority claim is needed.

## Proof of separation

1. On $x=0$ choose $y$ in a dense open union of cells where every comparison is strict or identically tied locally. A finite piecewise linear graph gives such cells by subdivision. Let $S$ be the strict labels and $T$ the tied ones. The rows $`w_i`$ span dimension $r$. Otherwise some $`u\ne0`$ kills them all, leaving only linear dependence on the line $y=t u$ at $x=0$, contrary to $`h_K(u)+h_K(-u)\gt0`$. On the chosen cell each tied row lies in the span of earlier strict rows. Indeed all earlier tied outputs vanish and earlier strict outputs are linear combinations of the corresponding raw price rows evaluated on $y$. The tied comparison vanishes on an open set. Thus $`|S|\ge r`$. The derivative in directions $(x',0)$ at $(0,y)$ computes $`h_P(x')`$ with at most $`|T|`$ maxima. The separate graphs attain $g(P)+r$, so equality forces $`|S|=r`$ and $`|T|=g(P)`$.

2. The strict rows are therefore a basis. In the original order they are exactly the rows that increase the span of the preceding raw $w$ rows. This rule fixes **the same labels** for every chosen cell. By continuity $`z_i(0,y)=0`$ for all $`i\in T`$ and all $y$.

3. The $S$ hinges restricted to $x=0$ are independent modulo linear functions of $y$. Use the basis coordinates $`w_i y`$ for $`i\in S`$. If a combination has a last nonzero coefficient, vary only the corresponding coordinate. All earlier outputs stay fixed and the last hinge crosses with unit slope change. This contradicts linearity. Applying independence to each identity $`z_i(0,y)=0`$ for $`i\in T`$ gives $`w_i=0`$ and $`A_{ij}=0`$ for $`j\in S`$. The $T$ gates depend only on $x$.

4. Now fix **any** $x$. The derivative at $(x,0)$ in the $y$ directions computes $`h_K`$ and all $T$ derivatives vanish. Thus all $r$ labels of $S$ must tie there, or fewer than $r$ maxima would suffice. In $`z_i(x,0)=0`$ for $`i\in S`$ the terms from earlier $S$ vanish. Independence of the $T$ functions modulo linear functions of $x$ follows from the global deletion test since they are pure. Hence $`v_i=0`$ and $`A_{ij}=0`$ for $`j\in T`$. The separate outputs with their respective linear parts equal the summands by setting the other block to zero.

5. The compatible masks now factor as a Cartesian product and (2) separates. In $S$, every vector of slot differences is attainable by solving successively for the basis coordinates. To test label $i$, put its difference at zero, all others at arbitrary prescribed strict signs. Vary only $`w_i y`$ near that point. Equation (3) gives $`\lambda_i\ge0`$ for every prescribed binary downstream mask. The backward polynomial is affine in each mask variable separately, by acyclicity. Interpolation over binary masks proves nonnegativity for all fractions, even beyond the compatible ones.

In particular take $`K=[0,1]^r`$. The fixed wall $`y_1=0`$ can be crossed at arbitrary fixed other nonzero cube prices with **any** first-block comparison pattern. Even at the wall, each compatible first-block resolution has exactly the same first-block influences as on both sides. For a whole open set of first-block prices with constant signs including zeros the same holds simultaneously. If each resolution needs some negative gate in a specified first-block set, this property passes to every such test. A common resolution uses the same negative labels and can use the same ancestor paths. Allowing a fresh resolution per test still leaves all those choices inside the one physical first block. This distinction preserves the order of quantifiers.
