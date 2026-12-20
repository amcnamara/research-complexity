# The inverse step on the cone of two terminal probabilities

CHECK `j20-check-born-tv`, start `02724a498`. I confirm [RANK (1)–(9)](j20-rank-born-tv.md) at `2318330e2`, with controls added at `dbecb34b0`. I knew [the exact comparison](j20-check-bertini.md), its warning about tracing future variables, and the statement before reading this argument. I challenged a possible complex phase choice using the two remaining bit probabilities, and checked interleaved orderings by a column basis estimate.

## External comparison

[Glasser et al., v2, Proposition 5](https://arxiv.org/pdf/1907.03741v2#page=7) separate width-two nonnegative trains from real Born trains for exact representation. Their Table 3 stars concern one **complex** amplitude versus nonnegative trains and both purification fields. [Section 4, final paragraph](https://arxiv.org/pdf/1907.03741v2#page=8) raises approximation without specifying the error measure. The verified comparison uses whole-word TV of probability laws. The amplitude is unconstrained apart from normalization and the open tensor train width. All its entries, phases and tensors may depend on time and horizon.

This gives one mechanism for the three exact comparisons and their fixed-TV versions. A nonnegative matrix of rank at most two in nonnegative factors always has a complex amplitude of rank at most two, by using the two square-root products in quadrature. The obstruction has to constrain simultaneous factorizations. The [coordinator example](j20-bertini.md) at `3f8957f58` has a matrix obstruction at rank three, but itself approaches uniform in TV. Neither argument needs the other.

## The test on one block

A block has $m$ fair independent bits $x$ and one bit $Y$ reporting survival. Initial survival probability is one half, and each one halves the chance of remaining alive. Emit the terminal state and reset independently. These two states give the exact nonnegative train with dyadic entries on the supplied schedule. Both outcomes have positive conditional probability. A path flag at each site recording the outgoing state, with the initial distribution absorbed into the first emission kernel, separates the classical paths when local amplitudes are squared and summed. This gives both real and complex purification bonds at most two. Already the first completed block has dependence, so the three bonds are exactly two once that block is present.

Allow a column of amplitudes of final dimension at most $W$ and use its squared norm as the weight. All intermediate dimensions are also at most $W$. Set $`K=W^2+1`$ and $`m\ge2K^W`$. In any order, pin $`Y=0`$ and absorb its matrix into an adjacent map. The remaining weights, invariant under reordering the $x$ bits, are

```math
2^{-m}(1-2^{-1-|x|}).
```

Reserve the last bit. For any subinterval of the other bits, minimize the product rank over its words. This rank is positive by full support and can only decrease on enlarging the interval. Start with length $`2K^W-1`$. Recursively split length $`2K^d-1`$ into $K$ intervals of length $`2K^{d-1}-1`$ separated by single sites. Following a strictly larger child rank for $W$ descents is impossible. Thus some node and every one of its children have common minimum rank $r$.

Fix minimizing words in the children and call their products $`C_i`$. For either separator value $b$, the product $`C_{i+1}D_{i,b} C_i`$ has rank at most $r$ by factorization and at least $r$ by extension to the parent. Consequently $`C_{i+1}D_{i,b}`$ is invertible **between the two child images**. This requires no invertibility of the original transitions.

Fix all remaining bits except these separators and the final test bit. At each child exit span the reachable matrices $`vv^*`$ over the reals, with $v$ the unnormalized column. The positive dimensions are at most $`r^2`$. Each congruence for either separator value maps the current span injectively into the next. Among $K$ spans there is an equal-dimension step. There both congruences $`T_0,T_1`$ map the earlier span onto the later one. Thus $`T_0T_1^{-1}`$ acts on the later span and preserves its intersection with the positive semidefinite cone by invertible congruence. No assertion about inverse reachability is needed.

### A two-dimensional contradiction

Fix the later separators. Let $p,q$ be the linear tests on the later span obtained by finishing with zero and one respectively. Each test has form $`X\mapsto\mathrm{Tr}(A X A^*)`$ and is nonnegative on the entire positive cone in this span. On a reachable matrix before the step the two possible test pairs are, for $`c=2^{-m}`$ and some $`a\gt0`$ depending on the other bits,

```math
(p,q)\circ T_0=(c-a,c-a/2),\qquad (p,q)\circ T_1=(c-a/2,c-a/4).
```

The first is obtained from the second by the linear map $`(p,q)\mapsto(3p-2q,p)`$. This identity extends by span, so the image cone of test pairs is closed under that map. It contains a pair with $`q\gt p`$. Rescale the gap to one and let $S$ be the set of possible first coordinates with that gap. Then

```math
\varnothing\ne S\subseteq[0,\infty),\qquad x\in S\ \Longrightarrow\ x/2-1\in S .
```

Indeed the new gap is two before rescaling. If $`s=\inf S`$, then $`2(s+1)`$ is a lower bound for $S$, impossible. The image need not be closed. This rules out even terminal-vector fits, including singular and highly ill-conditioned maps.

## Why marginalization and repetition work

For fixed $m,W$ pad the final column to dimension $W$. Its entries over all words form a unit tensor. Matricization ranks across successive cuts at most $W$ are closed conditions and sufficient for a train. Choose bases of suffix arrays indexed by prefixes. Slicing a basis array by the next symbol gives a linear combination of the next basis by construction. The coefficients implement the maps and the last arrays give the terminal columns. Hence the available probability laws form a compact set, even taking the finite union of orders. The block has affinity at most $`\rho\lt1`$ with that set.

In a scalar train fix a preceding history of positive probability. All future amplitudes together map the column exiting the current block into a space of dimension potentially exponential, but their **range** has dimension at most $W$. Take orthonormal coordinates on this range and divide by the square root of the history probability. The resulting columns have squared norms equal to the conditional block probabilities. This proves the required closure even with null directions. It would be incorrect to insist that each block still had a scalar amplitude of that width.

Schedule independent blocks of sizes $`m_i=1+v_2(i)`$ plus one terminal site each. The first $`J=\lfloor N/3\rfloor`$ complete blocks fit because $`2J+\sum_{j\ge1}\lfloor J/2^j\rfloor\le3J`$. For fixed $W$ choose one fixed qualifying $m$. There are $`s\ge J/2^m-1`$ copies. In the given order, summing conditional affinities backwards gives at most $`\rho^s`$ overall, using one for all other blocks and ignoring null common histories. Overlap is at most affinity. This proves the exponential bound on overlap at each fixed width for the supplied order.

## If the competitor chooses the order

The $s$ labeled copies determine intervals from first to last site. Greedily choose the smallest right endpoint and delete every interval containing it. The selected intervals are disjoint. All deleted in any one step cross the cut just before that endpoint because the sites are distinct and each interval has length at least two. Thus either at least $`\sqrt s`$ selected intervals are disjoint or a cut splits at least $`\sqrt s`$ copies.

For disjoint intervals fix all sites outside the selected **copies**. In every positive conditional cell absorb fixed sites and the scalar normalization into the proposal train. The remaining target blocks are still independent and consecutive. Applying the preceding range argument costs $`\rho^{\sqrt s}`$ in affinity, and the exterior affinity is at most one.

At a crossing cut, let $B$ be the nonnegative square root of the target matrix and $A$ the proposal amplitude. Both have Frobenius norm one. Write $`A=\sum_{i=1}^d e_i v_i^*`$ by an orthonormal column basis, with $`d\le W`$. Then

```math
\sum_{l,r} B_{lr}|A_{lr}|\le\sum_i |e_i|^\top B |v_i|\le\|B\|_{\mathrm{op}}\sqrt{d\sum_i\|v_i\|^2}\le\sqrt W\,\|B\|_{\mathrm{op}} .
```

Each nontrivial split of a chosen block has square-root matrix norm strictly below one. Rank one would imply independence across that split, impossible since conditioning any single input bit to one halves its terminal survival probability compared with zero. Take the maximum $`\sigma\lt1`$ over the finitely many splits. Tensorization gives $`\|B\|_{\mathrm{op}}\le\sigma^{\sqrt s}`$. Together the cases bound overlap by $`\exp(-c_W\sqrt N)`$ eventually for positive $`c_W`$. The source's cheap representation is in its original order.

## Limits and checks

This proves vanishing overlap for each fixed bond, with no uniform estimate of the bond needed at a given error as length grows. It concerns one complex amplitude. Neither arbitrary external mixtures nor discarded local flags satisfy the same restriction. No stationary or priority conclusion follows.

[Lean](j20-check-born-tv.lean) checks the reverse identity and the image cone contradiction at trust zero with `propext`, `Classical.choice` and `Quot.sound`. [Python](j20-check-born-tv.py) checks 2,044 block cells, 40,320 labeled permutations and 1,536 suffix norm identities including singular cases. The parent controls also passed. The matrix selection, compactness, schedule and affinity arguments above remain hand proofs.
