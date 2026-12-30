# Pairing modes allows nearly exponential slope covers

**Strengthening of [the simultaneous test](simultaneous.md).** Let $`L=\ln n`$, $`D=D_n=n(n+1)/2`$, $`D_t=t(t+1)/2`$ and fix $`0\lt\lambda\le1`$. Choose an integer with $`L^4\le t\le n/L^{10}`$. In the same physical graph and all-real error model, prescribe up to

```math
 \exp\big(n/(tL^6)\big)
```

spaces of dimension at most $`(1-\lambda)D`$ before choosing the price. One nonzero price forces at least

```math
  (\lambda-o(1))D\log_2 t                                                    \qquad (4)
```

distinct original maxima tied in the zero-bias graph. For each label both strict sides have incident slot-gap slopes outside the entire list.

For example in any polynomial-size graph, fix $`0\le\alpha\lt1`$. There are at least $`((1-\alpha)\lambda-o(1))D\log_2 n`$ labels each needing **more than** $`\exp(n^\alpha)`$ such spaces to cover either strict side. Take $`t=\lfloor n^{1-\alpha}/L^{10}\rfloor`$ and include covers of one side for every label having a small cover. Taking $`t=\lceil L^4\rceil`$ instead gives $`\Omega(D\log\log n)`$ labels with threshold $`\exp(n/(3L^{10}))`$. These are simultaneous restrictions on the complexity of individual comparisons under arbitrary reuse. They give no multiplicative improvement in the number of physical maxima.

## Why change the modes?

The previous proof used one flag for each of order $`n^2/t^2`$ modes. That alone can exceed $`n`$. Instead choose one left and one right flag from compatible lists, and use the **same** $`t`$ variable bits on their two disjoint groups of data labels. Mixed pair coefficients will distinguish the combinations. The possible error is to treat the combinations as independently priced when the weights within either side also contribute. We will first force independence of all the products of the group indicators, including internal products and those of different groups on the same side.

Retain the simultaneous proof's notation $`E`$ for prices on distinct data pairs, $`K`$ for each price space of dimension at least $`\lambda D`$ (orthogonals of the listed spaces, plus the whole space), and $`q`$ for the largest power of two at most $`n/L^3`$. Set

```math
 \rho=\frac{1}{10^7 L},\quad
 R=\left\lfloor\frac{\rho n}{t}\right\rfloor,\quad
 j=\left\lfloor\frac{(\lambda-2/L)D}{D_t}\right\rfloor,\quad
 s=\left\lceil j/R^2\right\rceil .
```

There are $`s`$ stages, each with $`R`$ left and $`R`$ right flags. Allow all within-stage pairs up to $`j`$ modes, deleting unused pairs at the end. No cross-stage pair is allowed. Use $`q`$ nearly equal nonempty buckets of data labels and reserve

```math
 20q(1+\log_2 q)+2sR+t
```

control labels. This is $`O(n/L^2)`$ since $`R=\Theta(\rho n/t)`$, $`s=O(L^2)`$ and $`t\ge L^4`$. In particular the remaining number $`N`$ of data labels is positive and larger than $`q`$ for large $`n`$.

At the start of each stage intersect each $`K`$ with $`E`$ and the kernels of the previous modes' readings. Each residual space still has dimension at least $`D/L`$ by the reservation and the definition of $`j`$. Its dual contains the evaluation of each data pair. Write $`B(e_v,e_w)`$ for this vector, symmetric with zero diagonal. All the following choices work for these duals simultaneously. We reset the construction at the next stage on its own residual spaces.

## Selection within one stage

**Split whole buckets.** Independently assign each bucket to the left or right with equal probability. For each residual space take a basis from the pair entries. At most $`N^2/q`$ basis edges lie inside buckets. Of the others, at least one quarter in expectation land in each prescribed type (left within, right within, cross). Changing a bucket moves at most $`2n^2/q`$ edges. Using the [bounded differences estimate](simultaneous.md#2-a-common-face-for-a-list-of-price-spaces) for each type gives, except with probability $`\exp(-\Omega(q/L^2))`$, at least $`10^4\rho n^2`$ basis edges of that type. Fix a split good for every space. In this proof the number of spaces times any polynomial in $`n`$ is $`\exp(o(\rho^2 q/t))`$, since $`\rho^2 q/t=\Omega(n/(tL^5))`$ and $`t\le n/L^{10}`$. All union bounds are for sufficiently large $`n`$.

**Goal within the stage.** Each flag gets $`t`$ disjoint indicator vectors on labels on its side, with at most one used label per bucket among these vectors. Different flags on the same side may reuse labels. Process the flags in any fixed order, making an overall list $`f_1,\ldots,f_m`$, with $`m=2Rt\le2\rho n`$. We want independence of $`B(f_i,f_j)`$ for all $`1\le i\le j\le m`$ in every residual dual. For each dual separately write $`H_i`$ for the span of $`B(f_h,e_v)`$ with $`h\le i`$ and **all data labels** $`v`$. Maintain the following conditions.

1. The map $`B(f_i,\cdot)`$ modulo $`H_{i-1}`$ has rank at least $`16\rho n`$ on the columns of each whole side when $`f_i`$ is chosen.
2. For every old $`i`$, the current list of $`B(f_i,f_h)`$ with $`h\ge i`$ already chosen is independent modulo $`H_{i-1}`$.

To choose the next flag let $`k`$ be the number of vectors already chosen and let its side be $`P`$. Modulo $`H_k`$ the rank on each of the three edge types is still at least $`10^3\rho n^2`$, since $`\dim H_k\le2\rho n^2`$. For an old index $`i\le k`$, take the map in condition 1 on side $`P`$, and further quotient by the existing list in condition 2. It still has rank at least $`14\rho n`$, by the length of the list.

**One representative set per flag.** Sample one independent uniform representative in every bucket of $`P`$, obtaining $`U`$. Require the following simultaneous ranks.

| Map or array | Required rank on restriction |
|---|---|
| Entries of $`B`$ modulo $`H_k`$ on $`U`$ by $`U`$ | $`50\rho q^2`$ |
| Entries of $`B`$ modulo $`H_k`$ on $`U`$ by either whole side | $`50\rho qn`$ for each side |
| Each further-quotiented old map on $`U`$ | $`4\rho q`$ |

Here entry rank means the dimension spanned by the displayed output vectors. For the first row, from a basis on $`P`$ discard internal-bucket edges (at most $`N^2/q`$) and retain each other edge with probability at least $`(q/(2n))^2`$. The mean retained count is at least $`200\rho q^2`$ and a changed representative affects at most $`q`$ retained edges. For the second row orient each basis edge with its first endpoint in $`P`$, choosing one orientation in the within case. Retain it when that endpoint is picked. The mean is at least $`500\rho qn`$, with change at most $`2n`$. For the last row take a column basis. The mean retained count is at least $`7\rho q`$, with change at most one. Thus each failure probability is $`\exp(-\Omega(\rho^2 q))`$. A common choice exists even for all previous indices. The sampled columns are renewed at the next flag.

**The $`t`$ vectors of this flag.** Draw each new indicator on the still unused part of $`U`$ with independent bits of mean $`p=\rho/(4t)`$. Limit each support size to $`4pq`$, with failure probability at most $`1/4`$. Across this flag at most $`\rho q`$ columns will be removed. The new quotients by the extra stars cost at most $`tn=o(\rho q^2)`$ dimensions. Hence at each draw the current entry ranks on the unused set squared and the unused set by either whole side are at least $`40\rho q^2`$ and $`40\rho qn`$, respectively. Deleting rows and columns for the first bound loses at most $`2\rho q^2`$ entries. For the second bound delete only rows.

Apply the [two probability estimates](simultaneous.md#two-probability-estimates). The new diagonal is nonzero modulo the preceding stars except with probability $`\exp(-\Omega(p\rho q))`$. The new map modulo those stars has rank at least $`4\rho q`$ on the current unused columns and at least $`16\rho n`$ on each whole side, with the same order of failure probability. In detail, for entries spanning at least $`40\rho q b`$ dimensions, with at most $`q`$ input and $`b`$ column coordinates, the vectors giving rank less than $`16\rho b`$ span a subspace of codimension at least $`24\rho q`$. Use $`b=q`$ or $`b=n`$. This gives condition 1, including for a later flag on the opposite side.

Test every previously chosen vector against the current draw in the quotient of condition 2 by its existing list. For vectors of earlier flags, the third row of the table loses at most $`\rho q`$ ranks from deletions and $`t`$ from new entries since the start of this flag. For earlier vectors of the same flag, the $`4\rho q`$ rank at their own step loses at most those same amounts. Thus at least $`2\rho q`$ dimensions remain for large $`n`$. By the pivot bound the chance of a zero extension is at most $`\exp(-2p\rho q)`$. The sum of all failures other than the support limit is $`o(1)`$. Fix a good draw and proceed. Condition 2 then proves independence of the whole list of products by quotienting at the largest first index in a proposed dependence.

## Price independence and the common face

For a permitted flag pair write $`a_1,\ldots,a_t`$ and $`b_1,\ldots,b_t`$ for its left and right vectors. Disjointness on each side and the bucket split make $`a_i+b_i`$ disjoint indicators. Assign one common bit to all labels in each of these $`t`$ unions, with all other data zero. The resulting singleton and distinct pair readings are respectively

```math
 \tfrac12 B(a_i+b_i,a_i+b_i),\qquad
 B(a_i+b_i,a_h+b_h)\quad(i\lt h).
```

The first contains $`B(a_i,b_i)`$ with coefficient one. The second contains $`B(a_i,b_h)`$ with coefficient one. Each indicated mixed product is private to that coordinate and that pair of flags, since the indices refer to positions in the **vector list**. By the full product independence proved above, this proves independence of the readings across all modes of this stage, despite the within-side contributions. Working on the previous kernels therefore gives surjectivity for all stages by successive correction. Unused pairs at the end cost nothing.

For completeness realize the union by one quadratic penalty. Use two one-hot constraints on the flags and forbid every disallowed pair by a product penalty. For permitted pairs the status of a particular data label as used is a linear function of all flags. It is the sum of the indicators of using that label on the two sides. It is at most one because in a given stage a whole bucket belongs to just one side. Similarly the total activity in one bucket is zero or one.

* Use one proxy per bucket with the [same penalties](simultaneous.md#2-a-common-face-for-a-list-of-price-spaces) for the data and pin inactive proxies. The same proxy serves all stages.
* Use two permutation networks of $`q`$ wires each. For each side and bucket set the corresponding input equal to its proxy if the bucket belongs to that side, and zero otherwise. This uses a conditional equality with one relay plus a conditional pin to zero. On permitted pairs the enable bit for the side is a linear function of that side's chosen flag.
* For each side the permutation and the ending group intervals depend only on that side's chosen flag. A varying choice of which common bit to attach to a final wire could require many extra relays. Use fixed slots for whole groups. Each group has at most $`4pq=\rho q/t`$ members. Allot $`\lceil\rho q/t\rceil`$ consecutive slots per group, so the total is at most $`\rho q+t\le q`$. Route the group contiguously to the start of its slots, filling all unused slots with zero wires. Enable equalities only within the occupied part. The first slot is always occupied, so use ordinary squared agreement between that position and the common bit.

The two networks together use at most $`12q\log_2 q+2q`$ bits for wires and internal and ending relays. Proxies and input relays add $`3q`$, within the reservation. Penalize invalid flags with a multiplier larger than the sum of absolute coefficients of the rest and pin spares to zero. Each permitted assignment extends, and the penalty vanishes only on the intended data. Its negative with constant dropped exposes the face.

## Cost and scope

Apply [the derivative argument](simultaneous.md#3-why-the-derivative-cannot-use-the-listed-slopes) unchanged. The binomial correction there can be written $`O(jD_t\log\log t)`$ by first disposing of the case of more than $`2jD_t\log_2 t`$ remaining maxima. Since $`t`$ tends to infinity and $`jD_t=(\lambda-o(1))D`$, this proves (4).

The added step beyond the simultaneous test is the independence of the **products** over two banks under repeated sampling, with the old column ranks kept on both sides. It removes the $`j=o(n)`$ requirement on the number of modes. It still uses $`2sR`$ flag bits and requires $`t`$ to grow in the asymptotic conclusion. All cost statements count physical binary maxima, with real coefficients, unrestricted depth, arbitrary fan-out and free linear readout. No simultaneous separate output tuple is supplied by the graph. The [common-choice counterexample](simultaneous.md#limit-of-the-inference) still applies to multiplying costs.
## Verification boundary

This proof uses the probability estimates, conditional wiring and scalar transfer of [the simultaneous test](simultaneous.md), including its pointers to the original one-space placement. The additional selection with two banks and distinct mixed readings is a hand proof, with no independent review, formal certification of the new selection, or priority claim. The rank inequality in [StarRank.lean](StarRank.lean) applies to the rectangular rank test with separate counts of input and column coordinates.

Run `python3 -B modes.py` here. [The check](modes.py) uses two flags per bank and two groups per flag on 16 data labels. It forms all unordered product rows and the actual mixed readings over the rationals, checking 1,920 coordinate evaluations per arrangement. Reuse across flags gives rank 36 for the products and 12 for the readings in the first arrangement. In the adverse example the same union of labels is repartitioned on a change of flag. Each flag alone still gives two disjoint nonempty groups, but the respective ranks drop to 21 and 8. Thus merely checking disjointness within each mode cannot replace the simultaneous rank proof.
