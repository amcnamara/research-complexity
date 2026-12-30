# High trace entropy with a single residual lift

Here is an adverse case on a tractable projection of [the same grid](overlap.md#the-layout). It keeps every selector–bit product, all the outer tag arrays, the inner mixed selector tests and all numerical slacks at **every price on the display**. A second, conditional comparison keeps every free–free pair product as well. Neither claim includes all the products of a varying payload bit with a free bit.

## A hull for two counts and their product

For two sets of $`u,v\ge1`$ bits take all singles together with the three readings

```math
 \binom K2,\qquad \binom L2,\qquad KL,
 \qquad K=\sum_{a=1}^u A_a,\quad L=\sum_{j=1}^v B_j .                \qquad (11)
```

Their convex hull has a lift of size $`O((u+v)\log(2(u+v)))`$. This is a cardinality family. At fixed counts the singles are chosen independently within each block, and the other readings are fixed.

Use two nonincreasing lists $`a\in[0,1]^u`$ and $`b\in[0,1]^v`$. They stand for the tails $`\Pr[K\ge i]`$ and $`\Pr[L\ge j]`$ of distributions on the integer counts. Consecutive differences, with one and zero at the ends, give the probabilities. Read the first two expected coordinates of (11) by $`\sum_i(i-1)a_i`$ and $`\sum_j(j-1)b_j`$. The exact interval for the third, $c$, is

```math
 v\sum_i a_i - S(a,\tilde b)\ \le\ c\ \le\ S(a,b),\qquad
 S(a,b)=\sum_{i,j}\min(a_i,b_j),\qquad
 \tilde b_j=1-b_{v+1-j}.                                            \qquad (12)
```

Indeed each joint tail is at most the smaller marginal and at least their sum less one or zero, whichever is greater. Using the same uniform coordinate for both threshold lists gives every upper endpoint simultaneously. Using opposite orientations gives all lower endpoints. Mixtures give the full interval without changing either marginal. Only finite mixtures are required since finitely many thresholds cut the interval.

To impose the upper bound, sort the concatenation in nonincreasing order to a vector $z$. For an exact sort,

```math
 S(a,b)=\sum_s(s-1)z_s-\sum_i(i-1)a_i-\sum_j(j-1)b_j .              \qquad (13)
```

The first sum counts the smaller entry of every unordered pair. Subtract the two within-list sums. Use a relaxed sorting network with conservation at each comparator and both inputs bounded above by its high output. Require sorted final outputs. Backwards each input pair is a convex combination of the output pair and its swap. The symmetric sum of pairwise minima is concave, so its value cannot decrease going backwards. Thus the right side of (13) using any relaxed output is at most the true $`S(a,b)`$. Exact sorting is available, proving the desired hypograph description. Use another network with $`\tilde b`$ in the same way for the lower bound of (12).

Finally undo separate sorting networks from $`a,b`$ to the two lists of visible singles, carrying the three readings unchanged. Initially the two prefix vectors with the chosen count coupling have expectation $`(a,b)`$ and the required readings. Every reverse step mixes two permutations within a block, so stays in the true hull. Conversely a binary generator uses deterministic counts and its exact forward sorts. Convexity proves equality. These are linear constraints. The same reverse argument keeps outputs bounded even at zero mass in a homogenization.

The sorting input is [Kaibel and Pashkovich, Proposition 5 and Theorem 4](https://arxiv.org/pdf/1011.3597v1#page=8), [Goemans, Theorem 3](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4) and the [Ajtai–Komlós–Szemerédi network size bound](https://doi.org/10.1007/BF02579338). Compare [the single cardinality construction](../row-cone/control.md#1-the-target-and-its-inexpensive-components) at `4eef618a4886d93386df4bb9e02cf21b83e79535` and [the folded array lift](../common-box-rank/array.md#a-single-outer-polytope) at `3e2c78d1860d4744337216a62372e158bb2c2ac6`. The extra step here couples the two entire count distributions with a visible product. A separate variable for each pair of counts would give a quadratic cost per component.

## The simultaneous display

Use the edge join directly, keeping the edge coordinate and base height. On the base keep the one-hot selector, all singles of the payload and free bits, and all products of the selector indicators with these bits. In each payload chain keep (11) for its anchors and items. In the free bits use (11) for the two groups of sizes $`p,q`$ of the [first residual grid](overlap.md#two-residual-grids). All these base readings vanish on the endpoints. Call the hull $P$. It is a linear or affine image of the exposed join with the one-hot restriction. The displayed dimension is of order $D$.

At each fixed selector take the product of the component lifts for (11), one per chain and one for the free bits. The Cartesian product is exact since no other cross terms are retained inside this branch. Give the branches nonnegative masses, using two more for the endpoints, totaling one. Homogenize each lift by its mass, using that mass as its selector output. A zero mass gives zero readings, and a positive mass normalizes to the given hull. Selector–bit products are precisely the corresponding branch singles. This costs $`O(D\log D)`$ inequalities altogether, with that order of auxiliary variables and nonzero entries using intermediate sums and wires. Data are rational and each coefficient has $`O(\log n)`$ bits. The claim is about sizes.

Take $`H_0`$ to be the projection of the base onto the selector and outer payload readings only, embedded with zero edge coordinate, height and free readings. Use

```math
 Q=\tfrac14 H_0,\qquad R=P+Q .                                         \qquad (14)
```

Both sides have $`O(D\log D)`$ lifts by the same descriptions and one product. Every vertex of $Q$ is visible near the joining price, taken as zero on this join. Expose it with a price on outer coordinates, then penalize height enough to leave exactly the edge on $P$ and scale down. Height has no effect on $Q$. Thus all the maximizing vertices at any boundary row are in its trace.

All outer rows (7) are exact display prices and retain all free words. Their negative trace sets recover **every** tag by looking at each selector and length, since each generating binary pattern is a vertex by its singles and selector. Distinct short arrays give $`d^{thd}=2^{\Theta(D\log D)}`$ traces. The references, scores and four simultaneous ties (3)–(5) on the selector by free-word grid also occur exactly, with the outer payload set to zero. Further arbitrary prices work on this display. The lower bound (6) on that grid applies after any redesign of the pair. Thus the least positive width is $`\Theta(D\log D)`$.

Use one decomposition and one lifted point per sum, and pick dual multipliers independently per row. All word translates, winning or losing, work together. In fact on translates of generating words the selector and binary singles reveal the original word by taking integer parts, with height and the edge coordinate distinguishing endpoints. Thus the translate is also fixed. For each branch and each component choose a lift of each binary pattern once. At fixed selector, the free component of the positive lift is identical across all payloads and translates of the same free word. It does not need a new copy when the trace changes. All sums of general points also have lifts by convexity. The product in (14) keeps all ties even outside the arrays.

### The first lost reading

At fixed selector, vary a long payload prefix from length $a-1$ to $a$ and one free bit from zero to one, holding the other free bits fixed. Use a common winning translate. Every linear price in this display has zero four-corner difference on these words. The actual base price $`-A_a x_j`$ gives a slack difference of one on the four columns before step scaling. It keeps the endpoints and three of the four base choices. No common summand can change the difference, by (1). Thus even a single such price is missing in this observation model. Reintroducing one product alone on the tractable display is easy by branching on its payload bit and taking the convex hull of the two lifts. The joint requirement on the original lift is [the family (8)–(10)](overlap.md#separation-on-one-fixed-translate).

The displayed example also omits individually priced free–free products. The next comparison separates this omission from the payload interaction.
