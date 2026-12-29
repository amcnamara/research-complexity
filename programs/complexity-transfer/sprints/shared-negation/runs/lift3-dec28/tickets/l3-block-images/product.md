# A cubic cost for grouped products of image coordinates

**MERGE · reuse · candidate.** A product on complete signed matrices can be fast. Even in the actual image states, a product on **marginals** of several admissible matrices costs the full school method order. This lower bound allows arbitrary nonlinear positive gates, sharing across all outputs, incomplete tables, and simultaneous pattern flags on growing groups of entries. We give the Boolean reduction first. The [realization](relay.md) places its tests on a single admissible matrix using a block of consecutive permissions. It also gives an escape by keeping the incoming labels.

## Contract tested

Use dimensions $r,b+2,s$ for a binary product $XY$. Regard a row of $X$ and a column of $Y$ as words of length $b+2$. The required outputs are the **one** flags of the $rs$ entries at a specified outgoing label. All gates are binary AND and OR. The two incoming signs, when available, are **separate positive signals**. Mixed signs can occur for an entry on some tests.

Give the circuit all individual sign flags. Optionally color the outside indices of each factor with $c$ colors and the inner indices with $e$ colors. Give every pattern flag on any set of cells of a single factor having distinct pairs of outside and inside colors. A flag means there is a joint alternative with precisely that pattern on the specified cells. Even the costs of acquiring all such signals can be set to zero for the lower bound. Any other input to the product must be fixed across the tests, or accounted for as below. In particular there is no requirement that the product use a linear or bilinear circuit.

There are just two requirements.

1. At every matched pair of singletons $`X_{ik}=Y_{kj}=1`$ for $`1\le k\le b`$, all other entries zero, the flag at $(i,j)$ must be one. Each factor has only its singleton alternative.
2. For each $(i,j)$ and $`S\subseteq[b]`$ we use one test with some simultaneous alternatives per factor. It only requires the bit at $(i,j)$ to be **zero**. In the first $b$ positions, the possible ones of $X$ fill row $i$ on $S$ and every other row everywhere. Those of $Y$ fill column $j$ on the complement and every other column everywhere. The two last positions and actual alternative sets are specified below.

Let $`X^*,Y^*`$ be the respective maximal patterns for the second test. They have at most two row types for $`X^*`$ and two column types for $`Y^*`$. Index the ordinary type by zero and the distinguished type by one. In the first $b$ bits put

```math
             x_0=y_0=\mathbf 1,\qquad x_1=1_S,\qquad y_1=1_{\bar S}.
```

Over the binary field use $`p_{uv}=1`$ except $`p_{11}=0`$. Append the two-bit unit vector indexed by $u$ to $`x_u`$. Append $`(p_{0v}+x_0\cdot y_v,p_{1v}+x_1\cdot y_v)`$ to $`y_v`$. Thus the parity product on the extended words is $`p_{uv}`$. The Boolean product is the same. In the sole zero case, the two ordinary supports are disjoint and the two added positions have no overlap at all. When parity is one there is necessarily some overlap. Without the extra positions one cannot generally replace Boolean overlap by parity.

Each factor is a sum of two disjoint rectangles, one per outside type. Split each into rectangles by outside and inside color. For each factor take as alternatives all subunions of its $2ce$ rectangles. Each alternative has binary rank at most $2ce$. In particular the coordinate-only case $c=e=1$ uses at most four alternatives per factor, each of rank at most two. For just the individual signs the two alternatives zero and the maximal pattern would already have identical marginal flags. On any permitted group one can expose just a single desired supported cell and leave the other observed cells zero, since they use other color pairs. All-zero patterns are always available.

## Interpolation at the gate inputs

For arbitrary Boolean matrices $U,V$ of shapes $`r\times b,b\times s`$, specialize every offered pattern flag as follows. For the zero pattern use constant one. For a single one in the ordinary positions use the corresponding entry of $U$ or $V$. For all other patterns use zero. The result need have no interpretation as a legal table. This substitution uses no gates.

* At an overlap $(i,k,j)$ this signal vector dominates the input of requirement 1 for that triple. Indeed each observed pattern of those singleton matrices is empty of ones or has exactly its one pulse.
* At an output $(i,j)$ with no overlap, take $S$ to be the support of $U$ on row $i$. The support of $V$ on column $j$ is contained in $`\bar S`$. Every signal set by the substitution is set on the corresponding test 2, including simultaneous patterns by the coloring property.

By monotonicity the specialized circuit therefore computes **all** entries of the rectangular Boolean matrix product, on its entire input cube. This argument makes no demand for correct answers on arbitrary incomplete tables or corrupted assignments anywhere else.

By [Mehlhorn and Galil, 1976](https://doi.org/10.1007/BF02241983), see [Mehlhorn's presentation, Chapter V.7, Theorem 1](https://people.mpi-inf.mpg.de/~mehlhorn/ftp/EATCSmonograph/chapter5.pdf#page=23), at least

```math
                       rsb\ \text{ANDs},\qquad rs(b-1)\ \text{ORs}           \qquad (1)
```

are necessary. Free constants can be simplified. In particular even if arbitrary positive postprocessing is shared across all names and all steps, the cost is $`\Omega(rsb)`$. The two-test problem itself has a matching order upper bound by taking the ordinary school Boolean product on all $b+2$ one flags. No promise about exact arithmetic on other inputs is made by this particular upper bound.

More generally allow any additional wires admitting a monotone interpolation between the same lower and upper tests. If their joint interpolation takes $A$ ANDs, at least $rsb-A$ ANDs are still needed downstream. For example any family of separately observed predicates of an allowed group, with the flag meaning that some alternative satisfies the predicate, costs **zero ANDs** in the interpolation. Take one if the all-zero pattern satisfies it, otherwise OR the corresponding single pulses accepted by the predicate. This applies to both existential signs of a predicate. A bit certifying that no alternative gives a value would require a different proof.

## Sharing across blocks and its limit

Consider $t$ copies with common outside dimensions and inner lengths $`b_l+2`$. If one circuit serves independently supplied copies at all tuples of valid inputs, allow arbitrary sharing even **between** copies. Use the specialization above in parallel and OR the $t$ outputs at each position. For a needed one, put the matching singleton pair into its copy. At the other copies a lower input is needed as well. For this statement include the all-zero singleton chart (the pair of zero matrices) as an allowed input, with no required answer. Its flags are dominated everywhere. For a needed zero put the appropriate distinguished test into **each** copy. This realizes the Boolean product with inner dimension $`\sum_l b_l`$, using no extra ANDs. Hence at least $`rs\sum_l b_l`$ ANDs are necessary. The same bound follows by direct addition for separately instantiated block modules, which need only the two original requirements. This distinction matters if several blocks of one computation are correlated.

For $n$ proportional to the number of ordinary permissions, one may take $`b=\lfloor n^\delta\rfloor`$ for fixed $`0\lt \delta\lt 1`$ and $`r,s=\Theta(n/(1+ce))`$ in the [single-matrix tests](relay.md#size-and-embedding). At $c=e=1$ one block already costs $`\Omega(n^2 b)`$, equal in polynomial order to executing the individual updates. Even $ce$ growing as a small multiple of $`\min(g,\sqrt{\log_2 n})`$ gives $`\Omega(n^2 b/(ce)^2)`$. Over a total inner dimension $`\Theta(n)`$ the two resource conventions above force $`n^{3-o(1)}`$ gates. Thus neither can have trial price $`n^{3-\epsilon}2^{O(g)+o(\log n)}`$ uniformly through the prescribed widths for fixed $`\epsilon\gt 0`$. Take $`g\to\infty`$ with $`g=o(\log n)`$, or a sufficiently small fixed positive fraction of $`\log_2 n`$. The result charges a class of grouped updates. It supplies no sum over artificially independent calls for an arbitrary single-mask circuit.

## Status

The [hazard-free lower bound of Ikenmeyer et al., Corollary 1.8](https://arxiv.org/pdf/1711.01904#page=4) already forces the school size for hazard-free **Boolean** matrix product. Here exact values on singletons come from binary-field multiplication. The middle specialization is on raw flags, and the other required tests are chosen from the correlated families above. [Panels.lean](Panels.lean) proves the Boolean implication from those extremal inputs, the color isolation step, the parity adjustment and two elementary relay and dimension facts. [panels.py](panels.py) checks the extremal patterns and the failure of deleting either the last two coordinates or the output label. The gate count uses the cited rectangular theorem.
