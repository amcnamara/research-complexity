# All free moments, conditional on a supplied residual pair

The explicit [two-count example](control.md) keeps the free bits and three aggregate moments. Here **all** their mutual products may be retained. The result is a structural comparison of minimum sizes. There is no assertion that the residual problem has a cheap pair.

## The two observations

Take the same one-edge join and base restrictions as in [the layout](overlap.md#the-layout). All base readings use the height convention, vanishing at the two endpoints.

* $B$ keeps the edge coordinate, the height, the one-hot selector, the full free moment vector and every selector–free product.
* $`P^*`$ additionally keeps all outer payload singles and their products with each selector, and the three [pair sums (11)](control.md#a-hull-for-two-counts-and-their-product) in each outer chain. In particular all outer row prices are present. Payload–free products are absent.

Write $`b_X(c)`$ for the least positive real lift size in an identity $X+Q=R$ at every price with $`\mathrm{xc}(Q)\le c`$. Equations are free. With a single integer $`K=O(D\log D)`$ we have

```math
 b_B(c)\le b_{P^*}(c),\qquad b_{P^*}(c+K)\le b_B(c)+K.             \qquad (15)
```

The second comparison works even with the extra demand of $`2^{\Omega(D\log D)}`$ distinct negative traces at the outer prices. In particular, at freely chosen polynomial negative cost a positive lower bound beyond counting from this whole display would already have to hold for the residual display $B$. Its projection contains the whole free moment hull. The equivalence applies to the specified $B$ with its selectors.

## Addition with selector masses

For each selector $i$ let $`A_i`$ be its ordinary outer payload hull, in the extra output coordinates of $`P^*`$. Thus its own selector–payload readings copy its singles and all other selector–payload readings are zero. The shared aggregates have their actual values. For any polytope $X$ in the space of $B$ on which selector coordinates $`s_i`$ are nonnegative put

```math
 \mathcal P(X)=\{(x,y): x\in X,\ y=\sum_i y_i,\ y_i\in s_i(x) A_i\}.
                                                                        \qquad (16)
```

This is a polytope. Use a lift for $X$ and homogenize one lift of each $`A_i`$ by $`s_i(x)`$. When the mass is zero the output is zero by boundedness of $`A_i`$, even with unbounded fibers. Positive masses normalize. In particular $`\mathrm{xc}(\mathcal P(X))\le \mathrm{xc}(X)+K`$ with $`K=\sum_i\mathrm{xc}(A_i)=O(D\log D)`$ by (11)–(13). The products among chains here are Cartesian products because all listed readings are separate by chain. No auxiliary choice made at a price enters the lift.

The one-hot condition at every base generator and zero masses at the endpoints give $`\mathcal P(B)=P^*`$. Indeed, in any mixture representing $x$ each active category $i$ may use the same independent distribution in $`A_i`$ conditional on that category. Conversely grouping a mixture by category gives (16). For nonnegative masses one has exactly

```math
 \mathcal P(X+Y)=\mathcal P(X)+\mathcal P(Y).                          \qquad (17)
```

For each decomposition $x+y$ and each $i$ this is $`(s_i(x)+s_i(y))A_i=s_i(x)A_i+s_i(y)A_i`$ by convexity. One may split a common point proportionally or combine two points by their mass-weighted average, including at zero. The selector readings are linear in this identity.

Given any $`B+Q_0=R_0`$, translate both supplied terms by a common vector making every selector coordinate strictly positive on them. Apply (17). The result pays for each supplied lift once on its own side. There is no copy of the negative lift inside the positive cost. Forgetting the extra readings gives the other direction of (15). For each sum choose one feasible lifted point and keep it across all prices. Support addition proves the identity on every tied face, even when a point has multiple decompositions.

The scaling operation is related to [Ayzenberg, Definition 3.1](https://arxiv.org/pdf/1301.4459v1#page=4) on composition of stochastic polytopes. Here the original coordinates are kept, masses need not sum to one, and the scaled output blocks can overlap. The use in (15) is the distributivity (17) on a single pair after translating both terms. Compare [the earlier parity comparison](../tied-parity-cost/transport.md#which-costs-are-equivalent) at `c2bd3aac4a38a22a45be0fc449674805487c8973`. That argument transports a supplied face pair to many projected neighborhoods using a switch and a repair of fractional witnesses. The present comparison on the reduced display is global and uses the actual selector masses. It does not require a new pair for each menu.

## Visible negative traces really occur

Let $Q$ be (16) for the translated negative summand. Choose one decomposition (16) per member of the finite visible list, once. At the outer price for an array $`\alpha`$ each component in any winning decomposition, divided by its strictly positive mass, must maximize the outer score of its own category on $`A_i`$. Otherwise changing just that component improves the objective. These maxima are zero. All the categories participate even when their masses differ and even when the supplied summand changes its winning points.

Conversely, fix any tuple of winning outer binary patterns, one per category. Perturb the selector–payload prices to favor each indicated bit independently in its category, penalizing the opposite choice. An additive constant per pattern is immaterial within the category. The component optimizers now are unique. Make a still small adjustment of the base height to leave only the edge on the target. More explicitly both price changes may be scaled together to zero, taking the height penalty larger than the maximal base gain. The height has no effect on the within-category choices. Then perturb generically within the edge hyperplane to expose a unique projected negative vertex. Strict component choices persist and the negative face can only refine the original one. Every representative of that projection must use the prescribed tuple in **every** decomposition. Thus the component choices visible on the original trace recover each winning binary pattern. They recover the tags of (7) by inspecting lengths. This proves the negative trace assertion in (15) for the actual outer price list, regardless of the starting pair. There is no claim that a global optimum minimizing both budgets must keep these particular components.

## Completing all original word columns for projected prices

One can test the control or (15) against all original word columns, even those outside the join. Here is the observation loss precisely. Use the canonical joining edge $`(1,0,0),(0,1,0)`$. A fixed quadratic primary price $u$ exposes the restricted join. First take the joining price, then enforce one-hot selection on the base and zeros on unused bits by a sufficiently small extension of their negative penalties. Rescale so every outside word has loss at least one and the support at $u$ is zero, dropping global constants and using the support value in place of zero if necessary.

Let $`\pi`$ be the retained affine readout of the join for either display. Use the linear part for additive terms and for prices. Keep distinct selector and height readings even though their sums agree on the restricted target. Take one endpoint bit for the edge coordinate, minus the sum of the two endpoint bits for the linear part of height, then the indicated singles, selector products and pair readings. They are independent, and the endpoint product in $u$ gives independence from $u$. This last choice works for (14) and (15), including their negative terms.

In coordinates consisting of the primary price, this readout and a linear completion, embed the negative term in the readout only. Use the supplied positive image plus a vector $r$ on these coordinates, primary value $`h_{C_n}(u)-\xi`$ and arbitrary completion entries in a box containing all word readings. Impose

```math
 0\le\xi\le H_0,\qquad |r_j|\le M\xi .
```

Here $`H_0`$ bounds all primary losses and $M$ bounds the coordinate differences of every projected word from a fixed projected winner. Use affine coordinates for target and positive output, with the corresponding linear coordinates for the negative term. Every word plus every negative point is covered, using its actual projection at zero loss and the fixed winner with the same translate at positive loss. This also covers all convex mixtures. The cost is $`O(D)`$ further inequalities.

At a price $`Lu+\pi^\top z`$ with $`L\gt M\lVert z\rVert_1`$ every positive optimum has $`\xi=0`$ and $r=0$ by comparison with that same positive image. Hence support and projected ties are exact for the entire family, as are all numerical slacks on translated columns. For the target this follows also by comparing each outside word to the fixed winner. On the edge wall the small perturbations used above can be realized with $L$ fixed and $`\lVert z\rVert_1`$ sufficiently small. The completion box can introduce extra winners outside the retained display. The ambient conclusion is containment and **projected** agreement only. No all-price upper bound for the full original identity is obtained.
