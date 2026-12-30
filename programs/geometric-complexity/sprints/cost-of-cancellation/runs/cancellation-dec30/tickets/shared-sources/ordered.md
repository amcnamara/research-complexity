# Prescribed orders within every role

There is no need to let the control choose the order of the bit labels. There is a large family of *the original equal-weight centers* for which **all $`n!`$ permutations** can be used simultaneously, with the ordering in each role prescribed arbitrarily. This costs $`O(D\log n)`$ outside the two scalar restrictions. The loss in the logarithm of the number of orders is $`O(n\log n)`$. We keep local minimality on the smaller family and identify the charged histories even there.

Use $`q=p+1`$ and $`t,p,q=\Theta(n)`$, $`t+p+q=n`$. Use the ordinary unmarked prices of [equation (11)](prices.md) with every $`X_{lj}=1`$ at the designated centers. Only the comparison counts below use an external theorem. No ability to evaluate the unknown minimum scalar restrictions is presumed.

## Three strict orders

At the centers put $`b_{il}=u_{il}`$ and $`c_{ij}=\#\{l:u_{il}\lt j\}`$. These are the negatives of the two selector-payload arrays. Define integer keys

```math
      r_j=\sum_i c_{ij},\qquad
      y_i=\sum_{j=1}^q(n+1)^{j-1}c_{ij},\qquad
      x_l=\sum_{i=1}^t(n+1)^{i-1}b_{il}.                               \qquad (22)
```

The canonical family $`H`$ consists of precisely those orders where all three lists, in the order written and in their own prescribed coordinates, are **strictly increasing**. First order the right labels, then use that order for the selector keys, then the resulting selector order for the left keys. All these choices commute with relabelling. Uniqueness of base-$`(n+1)`$ digits shows that the selector keys are different exactly when the respective count profiles differ. The last keys separate distinct left columns.

For independent uniform $`u`$ we have

```math
         |H|\ t!\,p!=(1-2^{-\Omega(n)})(q+1)^a .                        \qquad (23)
```

Indeed $`r_j`$ already increases weakly and equality at an interior step means one particular position was missed in all $`a`$ trials. This costs at most $`(q-1)(1-1/(q+1))^a`$ in probability over all steps. Two selector profiles agree only if the second is a permutation of the first row of positions, with probability at most $`p!/(q+1)^p=2^{-\Omega(n)}`$ by bounding the first half of the factors. Two left columns agree with probability $`(q+1)^{-t}`$. Use a union bound over pairs. On the resulting good set there is exactly one representative in $`H`$ under arbitrary selector and left permutations. No nontrivial such permutation fixes a point because the two sorts are unique. This proves (23), with the error understood as an upper bound.

## An all-price representation at constant cost relative to the minimum

Let $`h_H`$ be the minimum homogeneous signed cost on neighborhoods of the centers in $`H`$, with free radii as in [equation (14)](germs.md). Then
$`\log_3 |H|\le h_H\le g`$
by the same true-face record argument. The following equivalent representation costs at most

```math
                      g+h_H+O(D\log n)=O(g).                            \qquad (24)
```

For every permutation $`P_s`$ of bit labels including the given ordering in each role, it reduces locally to the **same minimum graph** $`B`$ on $`P_s^{-1}w`$ near all $`P_s w^u`$ for $`u\in H`$. Here are the guard details ensuring that this assertion extends to an exact scalar on all real prices.

* Start with [the guard (13)](prices.md) and the corresponding role permutation, at scale $`e=s/P`$, $`P=8pq`$. On $`T\gt0`$ all absolute prices are below $`3s`$ and the role permutation is exact. Use the negatives of the actual two selector-payload rectangles for the linear keys (22), measured in price units, which at the designated points give the keys times $`e`$.
* Sort by the three successive lists using the [Ajtai–Komlós–Szemerédi sorting network theorem, 1983, opening guarantee](https://doi.org/10.1007/BF02579338). It provides a fixed list of $`O(n\log n)`$ comparators per sort. At each comparator use the key difference and [the saturated bit (12)](prices.md) at scale $`e`$, with constants $`(-3/4,-1/2,1/2,3/4)`$ for the outer and inner thresholds. Charge its violation as there. If the sum of violations is below $`e/8`$, each comparison acts as an exact strict decision. Swap the indicated two rows and the same two columns of the price matrix under this bit, using (9) at scale $`s`$ with the flag multiplied by $`P`$. Each exchange costs $`O(n)`$ maxima. Recompute the linear keys of the current sort from the moved rows or columns. Each such transposition just exchanges its two keys because the other role in its definition is fixed. Subsequent sorts preserve the earlier strict orders. The whole preprocessing is defined even when some decision fails its margin test.
* Feed this new array to $`B`$ before the finer tests. Use [the ordinary histogram tests (15)–(17)](germs.md) on the same array with $`d_j=1`$. Include in $`Z_1`$ the sorting violations and, for each pair of successive keys of each type **on the reconstructed levels**, include $`[v_{\rm earlier}-v_{\rm later}+e/2]_+`$. For $`Z_1\lt\eta e`$, $`\eta\lt1/8`$, these reconstructed levels are exact integer multiples of $`e`$. Thus the reconstructed array belongs to $`H`$ after normalization. Choose the radius in that proof for the finite set $`H`$ only. The distance bound there proves that when (18) is positive, $`B`$ is correct on the new array and the latter is a genuine relabelling. The exterior argument (6) now proves (24).
* At the designated prices all discrete keys that must be compared are separated by at least $`e`$. All tests are strict, and on neighborhoods of these points the input to the exterior graph vanishes. Across $`u\in H`$ for fixed $`P_s`$ the preliminary color decisions and each sorting decision are the same. Indeed the total order of each list at its sort depends just on the original external label permutation and the preceding sorts. Thus all preprocessing through the input of $`B`$ has a single **linear** word on this copy, and the permutation is exactly $`P_s^{-1}`$. The small real data selectors are strict even on zero entries. The later reconstructed-level comparisons can vary with $`u`$ but have no edges to $`B`$.

Consequently each label in $`B`$ is again indispensable against fixing either slot on each of these families with fixed interfaces. Even granting access to the earlier preprocessing signals would give only linear readings on that copy. The [interior recovery proof](germs.md#why-the-whole-scalar-stays-correct) applies. The entire upper estimate admits arbitrary real coefficients. In particular bounding the coefficients in (22) would change this test.

## Cost of the advice and the resulting overlap

Once the split including its order is named, use the same canonical $`u`$ on every copy. As before take an open weight patch common to all points and permutations, shrinking it if necessary, and one generic $`X_0`$ in it. This permits arbitrary mixed increments, regardless of how small a margin maintains the key order. All the transported ambient gradients are actual winners.

Here the counting argument for $`B`$ only requires the [parent (32)](../surviving-interactions/pools.md) at `4091a321146c974759784d3e4f61485855327764` on a subset. For clarity, on an exceptional set $`F\subseteq H`$ of relative size at least $`2^{-ca}`$ within $`H`$ the entropy deficiency from the full grid is at most $`ca+O(n\log n)`$. This is small enough for that contradiction with a decreased $`c`$. At each $`u\in F`$ the annihilation and rank hypotheses hold directly. Actual right-step gradient differences have unit $`C`$ coefficients, giving the full projected rank. The [fractional sampling price (34)](../surviving-interactions/bits.md) at that pin uses the grid as a reference law and the uniform law on $`F`$. It requires no graph identities at missing orders. The same reasoning applies to (4)–(5). This explains why a subfamily of negligible density here still retains the source bound.

Hence (20) holds at $`h_H=O(aL)`$, and (21) under its own premise, with the same labels on **all $`n!`$ copies**, outside a $`2^{-\Omega(a)}`$ fraction of $`H`$. These are tests of the graph after supplying the true preprocessing signs. Their physical cost is included in (24). The common order need not be random. Even if one starts with a uniform point in the original grid, with probability $`1-2^{-\Omega(n)}`$ it has a good canonical representative by (23). Transport back through its selector and left permutations. Every one of the $`n!`$ relabellings is still covered. In this last formulation recording the two permutations costs $`O(n\log n)`$ bits, within the permitted menu. This is a coupling across splits. Arbitrary independent order choices instead have the averaging statement (3) under its size premise.

[ordered.py](ordered.py) tests all 256 orders for $`(t,p,q)=(2,2,3)`$. It finds 104 with distinct keys and 26 canonical ones. For two canonical points and their mixed-entry changes it recovers the prescribed permutation and the same sorting decisions at each of 5,040 labellings, for 20,160 arrays. It uses a small adjacent sort in place of the external size theorem. The proof uses only that theorem's comparator count and fixed comparisons. [Goemans, pp. 2–4](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=2) also uses the sorting bound for a permutahedron lift. That comparison does not supply the price keys, incident gradients or a continuous global guard here.
