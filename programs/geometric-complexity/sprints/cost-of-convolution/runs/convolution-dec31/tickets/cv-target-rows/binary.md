# A binary control with genuine facets at every edge

The [supplied join test](control.md) leaves open whether switching to **actual facets** would force mixed motion by itself. Even with this extra condition a different full-dimensional binary target can have zero mixed motion, simultaneous factorial facet counts at **every** edge, and large independent sets of positive rows shared across incompatible endpoint choices. The total cost is of order $`d\log d`$ in dimension $d$. The obstruction to zero mixed motion in [the correlation test](rows.md#second-restriction-retaining-only-mixed-differences) uses additional slack data.

## The published block and its row count

Use the binary polytope of [Castillo and Ferroni, v1, Propositions 2.1–2.2 and Theorem 3.1](https://arxiv.org/pdf/2608.27247v1#page=6). Here is the part of the statement needed for this audit. With $`t_j=j(j+1)/2`$, let $`s_1=1`$ and let $`s_{i+1}`$ be the largest triangular number no larger than $`s_1+\dots+s_i`$. Stop at the first $p$ with sum at least $`t_m`$. Each size $`0\le j\le m`$ has a fixed binary tag $`y_j\in\{0,1\}^p`$ with $`s\cdot y_j=t_j`$. If $`s_i=t_j`$ with $`i\ge2`$, use a tag supported before $i$ and allow the extra tag $`e_i`$ at this size. Thus there are $`m+p`$ size and tag classes. Take the hull $P$ of $`(\mathbf1_S,y)`$ for every subset $S$ of size $j$ and each allowed tag $y$ for $j$.

Indeed subset sums cover the entire integer interval up to the running sum by induction, as each next number is no larger than that sum. Successive positive triangular numbers have ratio at most three. Thus each step increases the sum by at least one third and $`p=O(\log m)`$. This weaker growth estimate suffices.

For any order with positions $`\pi(i)`$ the following slack is nonnegative and is zero exactly at its prefixes, **with all allowed tags**.

```math
                 \sum_i\pi(i)x_i-\sum_i s_i y_i .
```

The $m$ nonempty prefixes with the fixed tags have independent bit projections, measured from the empty prefix at zero. At the sizes with extra tags, differences from the corresponding fixed tags give $`p-1`$ more independent vectors by their last nonzero coordinate. A nonprefix loses, giving full dimension $`m+p`$ and a facet of dimension $`m+p-1`$. Each prefix chain recovers the order. A given vertex of size $j$ therefore belongs to exactly $`j!(m-j)!\ge m!/2^m`$ members of this family.

Audit the [supplied cardinality row count](../cv-edge-control/joins.md#total-price-and-the-minimum) at `e4f1c43a39c87f716c5831f360959bda307934ae` with its mass coordinates split by tag. There is one nonnegativity row per class. Their masses sum to one. The sorted bits are the weighted sum of the corresponding prefix indicators and the tag is the weighted sum of the tags, all by equations. Each reverse comparison uses just the original two upper bounds and a sum equation. These put the inputs on the segment between the two possible orders of the outputs, so mixtures of permitted tagged words stay such mixtures. Conversely each tagged word follows its own sort. All variables stay bounded. For $c_m$ comparators this charges

```math
                    f=2c_m+m+p
```

rows. The external input $`c_m=O(m\log m)`$ is the [Ajtai–Komlós–Szemerédi bound](https://doi.org/10.1007/BF02579338), with the comparison count as in [Goemans, Theorem 3](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4). This audit is specific to the supplied cardinality and tag descriptions.

## Every edge and both costs

For each sufficiently large $d$ take $`m=\lfloor d/6\rfloor`$, $`r=d-3(m+p)\ge1`$. Consider

```math
             C'=P^3\times[0,1]^r,\qquad Q'=C',\qquad R'=C'+Q'.
```

These are fixed independently of all prices. The negative lift has $`a=3f+2r`$ rows, and the positive product lift has $`b=2a`$. This counts **three** copies of the entire display in total. Both lifts are bounded. The entire maximizing faces agree with the sum identity for every real price. For each target and negative vertex use any one preimage in its own lift and pair them. Consequently $`W=0`$ on this common table.

Every edge varies in just one factor, by the product formula for faces and their dimensions. In two different $P$ factors it stays at fixed vertices. In the first fixed factor choose a nonzero facet price $`w_0`$ from the stated family containing the fixed vertex, with zero prices elsewhere. In the second fixed factor vary all the stated facet prices $u$ through its fixed vertex, again extended by zeros. Take the negative linear parts of the slacks as maximizing prices.

* Each $u$ exposes a different **ambient facet** containing the edge, simultaneously on the target, negative body and up to dilation on the positive body. There are at least $`m!/2^m=2^{\Theta(d\log d)}`$ of them.
* Each $`w_0+\epsilon u`$ for $`\epsilon\gt0`$ exposes the product intersection of the two facets, of ambient codimension **two** on each body and relative codimension **one** in its face at $`w_0`$. These prices retain the edge in the target and approach $`w_0`$ on its closed wall. Indeed an arbitrarily small perturbation by a price exposing exactly the edge leaves just the edge there.

The coarse face here is a product. It need not be a join with the given edge. For the join condition separately, one can take the join of three such $P$ blocks and $`r-2`$ singletons when $`r\ge2`$, using block coordinates scaled by their masses and omitting one redundant mass. This is again full-dimensional and binary in $d$ dimensions since its dimension is $`3(m+p)+2+(r-2)`$. Each edge touches at most two blocks. Give the edge value zero, an untouched block value zero, and all other vertices strictly smaller scores. This is possible by using an exposing score for the edge on the touched factors and independent mass constants on the others. The resulting join of the edge with that block has the relative facets from the block. Those also extend to ambient facets by keeping all the other factors, with the same fixed pair convention $`Q'=C'`$. The supplied mass count becomes $`3f+r-2`$ per copy, since a block of mass zero has zero bits and tag. This variant does not claim ambient codimension two for the nearby contacts.

Even after arbitrary changes of lifts or of the common summand, the target facets alone require $`\Omega(d\log d)`$ positive rows. Indeed they remain distinct positive facets, and a lift with $b$ inequalities has at most $`2^b`$ exposed faces, by the sets of tight rows at relative interior points. In either variant, [(6)](rows.md#first-restriction-giving-a-facet) with the full target list forces $`r_G=\Omega(d\log d)`$ in every certificate for almost every tested ambient facet at this budget. For the nearby product contacts use [(8)](control.md#a-count-for-arbitrary-target-ties) with codimension two instead. These counts apply after fixing **any** table. In the separate table all that rank comes from the reference slice.

## Even sharing of independent rows on the larger space can occur

In the product let a padding bit vary on an edge, fixing all other padding bits at zero. Mark one such edge per fixed-tag vertex of size $`j=\lfloor m/2\rfloor`$ in the second block. Keep the first and third blocks fixed at zero. For each marker use all orders having its subset as the prefix of length $j$ of the second block. These are $`L=j!(m-j)!`$ ambient facets per marker, and both endpoints of every other marked edge lose strictly. Every one of the $m!$ facet tests admits the single common negative winner zero.

Fix the separate table and any supporting certificate at every such facet. By (6) all but at most $`\sqrt{m!}`$ of the tests admit, in the chosen certificate, at least $`K=\lfloor\alpha d\log d\rfloor`$ independent rows on $G$, for a fixed sufficiently small $`\alpha\gt0`$. Choose $`h=\lfloor\gamma d\rfloor`$ with small positive $`\gamma`$. Averaging $h$-subsets as in [the sharing calculation](sharing.md#proof) gives one set of $h$ original indices independent on $G$ and active on a fraction at least

```math
      \frac{\binom Kh}{2\binom bh}
                \ge \frac12\left(\frac{K}{2b}\right)^h=:\delta
```

of all tests. At least a fraction $`\delta/2`$ of the markers have this set on at least $`\delta L/2`$ of their orders. Since $`K/b`$ is bounded below by a positive constant, choosing $`\gamma`$ small keeps $`2^{\Omega(d)}`$ markers, each with $`2^{\Omega(d\log d)}`$ orders.

Thus even repeated independent rows on $G$ across incompatible edges are consistent with counting cost. The mixed rank and the size requirement for the negative witness list in [the correlation statement](sharing.md#assertion) fail here. This control separates those requirements from the facet counts and the larger rank. It does not supply an upper bound for the correlation target.
