# One projection at every signed grouping, including unbalanced copies

DENSE · [faces](../../../../../../OBLIGATIONS.md) · author proof for the [same prices, controls and contact count](order.md#1-prices-and-contacts) as `37f4a0afedd2190029484b7002cc9466ee719371`. The proof uses actual exposed faces of a polytope on the $`\binom N2`$ edge slots. No assertion about a joint upper bound is needed.

**Theorem.** One body $R$ of cost $`O(N^2\log N)`$ works simultaneously for the following tests. Fix **any** labeling by free literals and constants, with at least three free bits occurring. Let $`\mathcal T`$ contain all triples nonmonochromatic for every assignment. If this list is nonempty put $`\mu`$ uniform on it.

* At **any** point of $R$ winning for a price within $`1/(128N^4)`$ of $`W(\mu)`$ in maximum entry norm, at most **one** pattern is usable. It suffices that the point's closed winning region **meets** this ball. The usable rows themselves may lie anywhere, use arbitrary and distinct tight parts and have arbitrarily small positive masses. If $`\mathcal T`$ is empty this conclusion holds at every point.
* The same bound holds away from these balls under the selection condition in section 4. The proof covers tied points and all fractional preimages. A version with $h$ unresolved bits bounds the count by $`1+2h+4m\binom h2`$ on $m$ occurring bits.
* This settles the two-copy adverse case of [the previous response order](order.md#5-two-copies-suffice-to-restore-a-cubic-count) around the uniform distribution on the **whole** tight list. The unrestricted count of this very body is still $`\Theta(N^3)`$ by section 5. The location of the anchor matters.

## 1. Which components to form

Put $`L=\max_{i\lt j}W_{ij}`$ and

```math
             b_j=1-\frac{j}{16N^2},\qquad \gamma=1-\frac1{4N}.
```

For each label $i$ the choices are another label $j$ with score $`b_jW_{ij}`$, or $i$ itself with score $`\gamma L`$. A self choice means skip. Call a row separated if every best choice beats every alternative by at least $`1/(4N^4)`$. Write $p(i)$ for those best choices. Join the distinct pairs $`i,p(i)`$ by undirected edges.

At $`\mu`$, each opposite pair (including opposite constants) occurs $`N-2`$ times. Any other pair misses at least one occurrence. Indeed one can choose a third label on a free bit different from those of both endpoints. With no opposite the three can be made equal. Thus every opposite pair has frequency $L$ and every other pair at most $`(1-1/(N-2))L`$. Since $`L\ge 6/(N(N-1))`$, the least gap is at least $`L/(16N^2)\ge 3/(8N^4)`$. Changing each edge by at most $`1/(128N^4)`$ changes each score by at most this amount. Hence throughout the ball the row is separated. Each label chooses the first representative of its opposite side if there is one, and otherwise skips. For each bit represented by both signs this gives a single connected bipartite component with the two signs as parts. This holds also for the constants if both occur. All other labels are singletons.

## 2. A lift that copies a selected row arbitrarily many times

The main summand uses $`D_{ij}\ge0`$ with row sums one and $`g_{ij}\ge0`$ on unordered pairs with $`\sum_{i\lt j}g_{ij}=\sum_i D_{ii}`$. Its center reading is

```math
     \sum_i\sum_{j\ne i} D_{ij} b_j W_{ij}
                   +\gamma\sum_{i\lt j} g_{ij}W_{ij}.
```

At an integral selector the best center reading is the sum of the chosen scores, by placing all $g$ on any largest edge. The matrix variable $B$ is symmetric and in the signed permutation hull on $`N^2`$ slots with levels $`j/(4N^2)`$ as in [the order lift](order.md#2-one-body-for-all-matchings). We impose linear inequalities that at a deterministic $`D_{i,p(i)}=1`$ require exactly

```math
             B_{i,*}=-B_{p(i),*}\qquad(p(i)\ne i).                  \qquad (1)
```

No bound on the number of times a label is chosen is required. The image of the main summand is

```math
 q_{ij}=b_j D_{ij}+b_iD_{ji}+\gamma g_{ij}+\eta B_{ij},\qquad
             \eta=\frac1{65536N^9},\quad i\lt j .                    \qquad (2)
```

Finally add the ordinary permutation hull on the $`\binom N2`$ edge slots as a separate Minkowski summand. It fixes a weak order of the raw entries at a common point. Its cost too is $`O(N^2\log N)`$ by [Goemans, Theorem 3](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4) and [the AKS bound](https://doi.org/10.1007/BF02579338).

**The copying equations.** Sort $`2N`$ records by keys in $`[1,2N]`$ using exactly the key and bounded transport constraints of [section 2 of the order lift](order.md#2-one-body-for-all-matchings), with final keys $`1,\ldots,2N`$. Data travel from the initial records to the sorted records here. The same inequalities apply, since at a permutation each gate forces a swap or identity in both directions.

There is a source for each $j$ and a query for each $i$. The source key is

```math
       r_j=j+\sum_{a=1}^N\sum_{b\lt j}D_{ab}.
```

For query key $k_i$ impose for each $j$

```math
       \left|k_i-r_j-\sum_{a\le i} D_{aj}\right|\le2N(1-D_{ij}).
```

For deterministic choices these keys give exactly the permutation listing each source followed by its queries in increasing index order. The unused inequalities hold since the compared ranks are between one and $`2N`$. In fact $`r_j+\sum_{a\le i}D_{aj}\le j+N`$.

A source carries flag one and vector $`B_{j,*}`$. A query carries flag zero and vector $`U_i`$ satisfying

```math
        |U_i-B_{i,*}|\le1-D_{ii},\qquad |U_i+B_{i,*}|\le D_{ii}.
```

Bound transported flags in $`[0,1]`$ and data in $`[-1/2,1/2]`$, using the same comparator inequalities for each scalar. In the sorted list require each vector after the first to differ coordinatewise from its predecessor by at most its own flag. At integral choices the exact permutation is forced by the squared increment argument in [order](order.md#2-one-body-for-all-matchings). Queries therefore equal their source. This imposes (1), and conversely every $B$ satisfying (1) gives feasible data. Jumps at new sources meet the flag bound. There are $`O(N^2)`$ constraints outside the networks and $`O(N)`$ per record comparator. This is a bounded lift. The zero matrix works at any deterministic selector.

## 3. A margin for every fractional preimage

Take a separated row, $p$ as in section 1 and any point of the main lift. Put $`\rho=\sum_i (1-D_{i,p(i)})`$. Replacing $D$ by the intended selector and choosing $g$ on a largest edge gains at least $`\rho/(4N^4)`$ on the center. We bound the cost of repairing the data.

The source key errors are at most $`\rho`$ and query key errors at most $`(2N+2)\rho\le3N\rho`$. The latter follows from the inequality at $`j=p(i)`$ and the two prefix errors. The sum $T$ of $`(a-c)(b-c)`$ over comparisons with inputs $a,b$ and smaller output $c$ is at most $`16N^3\rho`$. Indeed twice this sum is the difference of the final and initial squared norms. The initial total key error is at most $`8N^2\rho`$ and each key has magnitude at most $`2N`$.

Suppose $`256N^3\rho\le1`$. Comparing with the true permutation, forward key errors stay at most $`3N\rho+2T\le35/256`$. As in [the earlier radius estimate](../om-dense-triples/radius.md#quantitative-return-through-the-wires), the two keys keep their order and remain at least $`1/2`$ apart by induction, and $`\min(a,b)-c\le2(a-c)(b-c)`$. The transported flag and vector errors relative to permuting their actual inputs are at most $`2T\le32N^3\rho`$. Between a source and any of its intended queries there are at most $N$ steps of sorted differences, each at most this much since every corresponding query flag was zero. Accounting for both transport errors and the initial query vector error of at most $`\rho`$ gives, for each selected nonloop,

```math
 \|B_{i,*}+B_{p(i),*}\|_\infty
       \le (N+2)\,32N^3\rho+\rho\le128N^4\rho .
```

For $`256N^3\rho\gt1`$ the final bound holds directly since the left side is at most $`1/2`$.

Let $S$ be the orthogonal projection to vectors with opposite entries on every selected nonloop. On a bipartite component $C$ it averages with the two signs $`s_i`$ of the parts, acting by $`s_i\sum_{j\in C}s_j v_j/|C|`$. It fixes singletons and is zero on a component with an odd cycle. Applied to rows this is an average of signed permutations within components, with a fair overall sign on a component to be zeroed. Thus $`B'=SBS`$ remains in the signed permutation hull, by averaging separately on rows and columns. It is symmetric and satisfies (1).

Along a path, the signed row error is bounded by the length times the edge error. For an odd component a walk to an odd cycle, around it and back takes at most $`3N`$ steps and compares a row with its negative. Consequently $`\|B-SB\|_{\max}\le384 N^5\rho`$. Symmetry and contraction in maximum norm give

```math
                \|B-B'\|_{\max}\le768N^5\rho .
```

Any actual triangle has only three edges. Thus the repair costs at most $`2304\eta N^5\rho\lt\rho/(4N^4)`$ for $`\rho\gt0`$. Every maximizing preimage has the intended selector, even when the best skip edge or the data orders are tied.
## 4. What one winning point permits

Fix any preimage of the common point, including a decomposition into the two summands. Each summand must maximize separately at every row sharing the point. Suppose the selector in this preimage is deterministic. Section 3 supplies this condition from one separated row, but the next argument needs only **one** deterministic preimage.

Holding the selector and $g$ fixed, $B$ must maximize among the symmetric matrices satisfying (1) in the signed permutation hull. These matrices are exactly the images of that entire hull by

```math
                 Z\longmapsto S(Z+Z^\top)S/2 .
```

Indeed this averaging preserves the hull and fixes every required matrix. A single signed permutation from a fixed positive convex decomposition of any preimage $Z$ therefore maximizes the pairing against $`SWS`$ for all these laws. The factor of two from symmetric off-diagonal slots is immaterial. As in [the order argument](order.md#3-fractional-choices-and-a-single-order), the same signs and weak order of the magnitudes apply to every row. In particular the sets of nonzero positions on any fixed sublist are nested.

Call an occurring bit resolved if both signs occur and all its labels form a single component with exactly that bipartition, or if only one sign occurs and all its labels are isolated. Let $h$ count the other bits. Inspect all cross entries of $`SWS`$ between distinct resolved bits. On this sublist the contribution of **any tight triple is zero**. If it has labels from two such bits it must contain an opposite pair on one of them, which cancels in the signed averages. Other triples without these two bits cannot contribute to their sublist.

For a usable pattern the projected support on this sublist, mapped from physical pairs to bit pairs, is exactly the set of pairs of resolved bits in the pattern. For any two of them, undo the fixed component signs at the two positions, orienting signs by the literals even on isolated labels. Every contribution to a given entry has the same sign, the product of the two pattern signs. The weights are nonnegative and the averaging denominators positive. Some entry records every such pair because the pattern mass is positive. This argument permits splitting the mass across different copies and both global reversals.

Nested supports imply nested bit pair sets. Among rows with three resolved bits the three bit pairs must coincide. Their signs agree too by inspecting the nonzeros of the smaller support inside the larger. These products specify **one** pattern. With two resolved bits, their one bit pair and sign product must coincide. This permits at most two patterns per unresolved third bit. The other rows use two or more unresolved bits. This proves $`1+2h+4m\binom h2`$.

At the anchor of section 1 every bit is resolved. A row in the ball anywhere in the closed winning cell suffices, including a convex combination of rows sharing the winner. For an empty tight list, every usable law consists solely of the displayed pattern. The ordinary permutation summand alone gives nested physical edge supports. The pairs of literal labels in a smaller support already specify the three bit pairs and their signs in a larger one. This proves the remaining assertion. The same proof applies to arbitrary laws of those patterns with no tight mass.

## 5. Why the anchor cannot just be dropped

Use $`N=2m+2`$, $`m\ge3`$. Give two labels $a,b$ opposite constants. Take a different bit on each of the $m$ remaining pairs with one copy of each sign. Give mass $`1-\delta`$ uniformly to the triples $`abi`$ for outside labels $i$. Give mass $`\delta=1/(100N)`$ to a strictly positive law on **all** outside triples containing an outside matched pair. Choose distinct outside pair frequencies as in [the occurrence-list argument](order.md#5-two-copies-suffice-to-restore-a-cubic-count). Such a choice is possible since the outside bank has size at least six.

Here $`W_{ab}=1-\delta`$, $`W_{ai}=W_{bi}=(1-\delta)/(N-2)`$ and all outside frequencies are at most $`\delta`$. Thus the two special labels choose each other and all the others skip. The row is separated by section 1's numerical threshold on gaps. Indeed for $a,b$ the gap over skip is at least $`3L/(16N)`$ and all other choices are at most $`L/6`$. For the outsiders skip beats every other choice by at least $`(\gamma-1/6)L`$. The skip payment uses just the edge $ab$.

Apply the four-atom displacement of [order, section 5](order.md#5-two-copies-suffice-to-restore-a-cubic-count) on each outside pattern at a common sufficiently small positive scale. The center, choices and all entries involving the special labels stay fixed. On the outside bank $S$ acts as the identity. Between that bank and the special pair the compressed entries vanish, and the special block has magnitudes $`L/2`$. Every outside edge remains positive in the same strict order. This keeps one maximizing signed permutation for the compressed matrix and one maximizing permutation for the original edge list, including every persistent equality. Only the indicated deterministic selector can win, so these choices really do supply a common maximizing point. Hence

```math
                         H(R)\ge4\binom m3 .
```

For odd $N$ take the same even example on $`N-1`$ labels with an additional unused label on which the law puts no mass. It skips, all its zero coordinates remain unchanged, and the gap estimates still hold. Together with the elementary upper bound $`4\binom N3`$ this gives the stated order. In this example **all** outside matched triples can have positive mass before the move. Mere coverage of the tight edges does not force the selectors. A further construction would need to handle nonuniformity across groups or use a different mechanism altogether.
