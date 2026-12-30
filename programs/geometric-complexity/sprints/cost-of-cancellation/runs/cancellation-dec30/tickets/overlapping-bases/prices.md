# A shared collection of bases and incompatible prices

Use the [mixed lift and group deletions](common.md). Fix **one** negative vertex $q$ and its original edge $f=e+q$ throughout. Let $I(S)$ be the set of $U$ retained ordinary blocks on test $S$. Let $A=m!$. Write $`\Lambda`$ for the fewest **original active bases at this edge** whose cones serve the union of the secondary price tests. This means every price in every corresponding closed projected edge cone has some member covering its path $`u_S+\epsilon M_S^\top w`$ for all sufficiently small $`\epsilon\gt0`$. Different prices may use different members. This is the tangent convention in [the parent, (11)](../wall-bases/restriction.md) at `a2a8a71b338d3bbf07d7e7921c1cef3a39d51ec0`.

For $K$ tests, including the entire family of [the example](common.md#the-whole-family-and-the-scale), one has

```math
 (A/2^{m+1})^U\ \le\ \Lambda\ \le\ \left\lceil A^U(1+\ln K+U\ln A)\right\rceil .                      \qquad (9)
```

The lower bound already holds for **one** test. The same leading log works even if the collection must include bases at every negative vertex. Yet a simultaneous tuple with one price per test can force **every two** chosen bases to differ on $`\Omega(D\log D)`$ physical indices, in each direction.

## One actual basis per tuple of block orders

Normalize the two endpoint tag prices to zero, possible since both win and the tags sum to one. The strict variables and their active tag bounds contribute only mandatory independent columns at $f$. Every price on the path is valid there for small enough steps. Indeed the projected edge maps from $f$, the primary face contains $f$, and strict primary losers stay strict. Hence its normal admits a nonnegative representation. In the active direct sum the coefficients of mandatory columns are fixed and nonnegative. It remains to represent the ordinary components.

For an ordinary block with tag price $`\tau`$, data prices $w$ and count prices $c$, use the slack of the target at the normalized endpoint, namely $`-\tau t-w\cdot x-c\cdot \sum_k\lambda_k\psi(k)`$, omitting the low bit as in the display. This is nonnegative precisely when $`\tau+h_X(w,c)\le0`$. Fix an order refining the data prices from high to low. Follow the comparison network on prices, resolving ties by that order. At a gate with current prices $`a\ge b`$ on the two inputs $x,y$ respectively,

```math
 aH+bB-ax-by=(a-b)(H-x).
```

Exchange $x,y$ in the identity if the second price is larger. Thus the block slack is a combination of one slack per comparator, with coefficient the absolute price gap, and all mass slacks, with coefficients

```math
 -\tau-\sum_{j\le k}w_{(j)}-c\cdot\psi(k),\qquad 0\le k\le m,
```

where the prices are in the chosen order. These are nonnegative, even with ties. This identity is a representation of a price by the corresponding outward normals, by taking negatives of the linear parts. The chosen columns are a basis by backward substitution. A retained ordinary block has zero primary price so the representation scales by $`\epsilon`$. An omitted one has only tag price $-1$ on the path. **Every order basis** represents this using just the mass slacks. Together with the mandatory columns, any one order per original ordinary block gives a genuine basis at $f$.

For two different tests match their retained block indices bijectively, fixing their intersection. Index the collection by an arbitrary order tuple on the first set. Copy the orders by this bijection to the second and use a default order elsewhere. There is no conflict on the intersection. These $`A^U`$ original bases suffice for either test at any price. This construction specifies a choice separately for each request.

For the entire family, an array with $T$ columns and alphabet the $A$ orders suffices if on each $I(S)$ all order tuples occur. This is the familiar variable-strength covering array of [Moura, Raaphorst and Stevens, v2, Definition 1.1 and Theorem 1.3](https://arxiv.org/pdf/1901.05386v2#page=2) ([journal](https://doi.org/10.1016/j.tcs.2019.10.022)). Here the columns stand for actual direct summands and an array row specifies one full basis. For completeness, take the number of rows on the right of (9), independently uniform. The probability any required tuple is missing is at most $`K A^U\exp(-\lceil A^U(1+\ln K+U\ln A)\rceil/A^U)\lt1`$. Fix a successful array. This proves existence without any random operation in either lift. The array is a count of certificates and need never be printed as part of a lift. Taking a union over $q$ multiplies the bound by at most the winner count in (6).

## Forced supports at prefix ties

On a retained ordinary block use $`\tau=0`$, the data prices $`-1,-3,\ldots,-(2m-1)`$ in any prescribed order and count score $`k^2`$. The square is linear on the count bits and pair products. On dropping the low bit replace it by the sum of data minus the weighted higher bits. This shifts all data prices equally, preserving strict order and all gaps. The winners are exactly the prefixes of sizes zero through $m$. On the strict blocks prescribe prices selecting $q$ and lower their target tags to keep them strictly losing. Such prices are compatible with the segment endpoints. This tests the closed cone of the same projected witness. All choices on the retained ordinary blocks are independent.

At a prefix price every nonnegative representation of the ordinary component has the following forced coefficients.

* Every mass coefficient is zero. Each mass is one on the forward trajectory of its own winning prefix, on which the total slack vanishes.
* For every comparator, the slack opposite the order choice must have coefficient zero. At that comparator the two distinct price labels have different ranks. Take a prefix cutting between those ranks. Propagating its zero-one values by the network gives exactly the thresholded price trajectory, since threshold commutes with high and low. The chosen slack is zero and the opposite slack is one. Total slack again vanishes.
* The remaining comparator slacks are independent, and the gap identity gives strictly positive coefficients on **all** of them. So every serving basis must include precisely these forced choices among the rows with positive coefficient. It may also include other rows at zero coefficient.

These tests of an ordinary slack identity are within that homogeneous block. The normal of the full sum has already been decomposed using the active direct sum, so no freedom to exchange coefficients with another block or a tied negative fiber is being assumed. The argument applies at every small positive scale of the path. [Simultaneous.lean](Simultaneous.lean) proves the finite support implication in `forced` with one blocking evaluation per excluded column and coordinate functionals on the independent chosen slacks.

Thus a block basis serving even one order has one or both sides available at every comparator. Since it has $N+m+1$ entries, at most $m+1$ comparators can have both sides. There are at most $`2^{m+1}`$ possible strict decision words in that basis. Distinct orders give distinct words, since the word determines the final wire permutation. Multiplying across the $U$ retained blocks proves (9), allowing arbitrary active bases. If one insists on the particular order bases, only one tuple per test can be covered per basis, so the two-test construction is exactly optimal in that narrower class.

In particular

```math
 \log\Lambda=U\log(m!)+O(Um+\log(2+\ln K+U\ln A)) =(\alpha^2/2+o(1))D\log D .                                      \qquad (10)
```

Here $`Um=(\alpha^2+o(1))D`$ and $`\log(m!)=m\log m-O(m)`$. Adding $`\log J_S=o(D\log D)`$ to the upper estimate covers all witnesses. For **arbitrary redesigns of this same target** with the same order of positive cost and small projected winner logs, a matching leading lower bound for the union follows even from a single restriction. The retained $U$ ordinary target blocks still yield $`A^U`$ distinct faces through the segment by their independent prefixes. Retain a witness with at least $`A^U/J_S`$ faces and apply [the original section count](reuse.md#how-far-must-the-bases-move). Its per-basis log loss is $`O(D\log\log D)`$. The sharp finite bound (9) and the identity of a common $f$ are specific to the displayed lift.

## A simultaneous tuple that no two tests can share

The two orders on a shared block can be incompatible even for arbitrary basis choices. Write $d$ for the number of comparators on which they differ. Let $B,C$ be the respective block bases. Every changed side is either among the $m+1$ spare slots of $B$ or a new member of $C$. Therefore

```math
 |C\setminus B|\ \ge\ d-(m+1).                                    \qquad (11)
```

The same holds in reverse. This finite injection is `changes` in [Simultaneous.lean](Simultaneous.lean). In particular the fact that a common collection suffices for both requests does not even imply a common basis for an arbitrary pair.

Select $K$ strict orders whose comparison words have pairwise distances at least $`\delta N`$ for a fixed small constant $`\delta\gt0`$. To justify existence, $m!$ distinct words have length $`N\le C_1 m\log m`$. A ball of radius $`\lfloor\delta N\rfloor`$ has log size at most $`N\delta\log(e_{\rm nat}/\delta)`$ by the binomial bound, where $`e_{\rm nat}`$ is the base of natural logarithms. Take $`\delta`$ small enough to make this at most $`\tfrac12\log(m!)`$ eventually. Repeated selection and exclusion leaves enough choices since $`\log K=O(\log^2 n)=o(\log(m!))`$.

Assign each test its own order and use its prefix price on every retained ordinary block. Keep $q$ and the strict prices fixed. Any two tests share $`\Omega(T)`$ blocks, and (11) costs $`\Omega(m\log m)`$ new indices on each, in either direction. The block indices are disjoint inside one lift, so any choices of serving original bases for these two prices differ in each direction on $`\Omega(D\log D)`$ indices. This is true simultaneously for every pair. The lift still has just $`O(D\log D)`$ inequalities.

All these statements preserve complete maximizing faces. Choosing an order to certify a price leaves all zero coefficients and hence ties available. No comparison of two basis certificates counts a second copy of any inequality or physical maximum.
