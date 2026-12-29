# Even adaptive exact reads cost linear work on some inputs

The [matching obstruction](matching.md) extends to deterministic implementations that choose each next address after seeing the previous bits. Here the implementation must compute the same equivariant Boolean operation on **arbitrary** operand columns. The algorithm itself need not respect any symmetry. Count the number of distinct other rows inspected in one call, giving both operand bits at a read and the local bits for free. Work on the requested print is unrestricted.

Under the individual-hit and simultaneous-sparsity hypotheses of (4), some output needs more than $`k/1000`$ such reads in the worst case, with $`k=(m-2)/2`$ sufficiently large. This holds even for an implementation specialized to that output. In fact every matching has a different moving output requiring this much. The upper bound [with fixed probes](sharp.md) therefore also gives the right order of growth for this adaptive model. The constant here is conservative.

## Moving two short certificates apart

Fix a matching $M$. Denote its group by $H$, the group that permutes the $k$ pairs with independent flips. The fixed prints are precisely $`C\cup A_M`$ in the [matching proof](matching.md#the-fixed-rows-of-a-matching). Let $`\delta=1/1000`$. We prove the following property of its action on prints.

> If $X$ and $Y$ each contain at most $`\delta k`$ nonfixed prints, some $`g\in H`$ satisfies $`gX\cap Y=\varnothing`$.

Here both sets consist entirely of nonfixed prints. First we need a support statement. A support of a print is a subset of the $k$ pairs such that fixing all their members pointwise makes every remaining permutation and flip preserve that print.

**Small orbits.** A print whose orbit has size less than $`2^{\delta k}`$ has a support of at most $`k/8`$ pairs. To prove this, draw a directed edge between distinct pairs when some used name at an output in the first pair belongs to the second pair. Take a maximal collection of vertex-disjoint edges. If there were at least $`t=\lceil\delta k\rceil`$ of them, permuting $t$ destination pairs while fixing their source pairs would give at least $`t!\ge 2^{\delta k}`$ different images for large $k$. The ordered slots at the fixed outputs read the different destinations.

Thus the collection has size $`h\lt\delta k`$. Include both endpoints of each chosen edge, every pair mentioned from their coordinates, and every pair mentioned from zero or one. The resulting set $P$ has size at most $`18h+8`$, since each coordinate has at most four used names. No row at a fixed coordinate or at a pair in $P$ mentions a pair outside $P$. For the pairs added as destinations this follows by maximality, since every edge meets an original endpoint.

Fix $P$ pointwise. Every remaining coordinate now has a symbol recording its two records, with names written as self, partner, or a specific fixed coordinate. Look at the multisets of two symbols on the remaining pairs. All but fewer than $t$ pairs must have the same multiset. Otherwise, among $`n=k-|P|`$ pairs one could select a union of multiset classes of size $`t\le r\le n-t`$. Indeed take a single such class if present, or accumulate classes of size less than $t$ until the first crossing of $t$. The selected set could be moved to $`\binom nr\ge\binom nt\ge2^t`$ places, a contradiction. The dominant multiset must have equal symbols, since independent flips on at least $t$ unequal pairs would also give $`2^t`$ images. Adding the exceptional pairs to $P$ therefore gives a support of size at most $`19\delta k+8\le k/8`$ for large $k$.

There is a canonical minimum such support. The intersection of two supports of size at most $`k/8`$ is a support. The two groups fixing them pointwise generate the group fixing their intersection. In fact their complementary pair sets overlap, so transpositions within the two complements generate all transpositions on the union, and all flips there are available. Intersect the finite family. This minimum support is transported by $H$ and is nonempty for a nonfixed print.

**Separating the sets.** For small-orbit members of $X$ with singleton minimum support let $S$ be the union of these singletons. Define $U$ from $Y$ in the same way. Choose a uniform group element conditional on $`gS\cap U=\varnothing`$ for the induced pair permutation. The event has probability at least

```math
\prod_{i=0}^{|S|-1}\left(1-\frac{|U|}{k-i}\right)
\ \ge\ (1-1/999)^{\delta k}\ \ge\ 2^{-\delta k/2}.
```

There are no singleton-support collisions. Consider any proposed collision $`gx=y`$ between $`x\in X`$ and $`y\in Y`$.

* If the orbit of $x$ has size at least $`2^{\delta k}`$, its unconditional probability is at most $`2^{-\delta k}`$. Conditioning leaves at most $`2^{-\delta k/2}`$.
* Otherwise the two small supports must agree after transport. For common size $`2\le u\le k/8`$, the chance of taking one particular support to another is at most $`u!(2/k)^u`$. Under the conditioning, first assign the images of $S$ by a uniform injection into the complement of $U$, then extend uniformly. Expose the prescribed members in $S$ first, and those outside $S$ after the injection. Each prescribed image has conditional probability at most $`2/k`$ given earlier choices, since at least $`k-|S|-|U|-u\ge k/2`$ places remain. Sum over bijections of the support. Hence the probability is bounded by
  $`(2u/k)^u\le(4u^2/k^2)4^{-(u-2)}\le16/k^2`$.

The larger of these two bounds is at most $`16/k^2`$ eventually. Summing over at most $`\delta^2k^2`$ pairs gives probability less than one. This proves the displacement property. Randomness was used only for this existence argument.

## From certificates to probe cost

At an output fixed by $H$, fix both operand bits on **all** fixed prints in any way. The resulting Boolean function of the remaining two columns is invariant under $H$. Suppose it can take both values. Choose one evaluation transcript of each value. The nonfixed addresses and corresponding bit pairs on a transcript force its answer by deterministic replay, regardless of the other values. These are opposite certificates on the same fixed background.

If both transcripts inspect at most $`\delta k`$ nonfixed rows, move the first certificate off the second by the displacement property. The transported certificate still forces the same answer by invariance, regardless of whether the algorithm would follow the transported query order. Disjoint certificates can be realized simultaneously, contradicting their opposite answers. This is the step that needs unrestricted operands. If one promised an implementation only the operands arising at circuit gates, the combined columns might be unavailable.

Therefore an implementation with that worst-case bound can depend only on the fixed prints at this output. But [the first-error argument](matching.md#only-the-moving-templates-need-to-have-small-probe-sets) produces, for every matching, an output in $`A_M`$ with an essential address outside the fixed prints. To see the last implication directly, if **all** moving outputs depended only on the fixed prints, the record count (5) would apply to them, even if the list of fixed templates were allowed in full. Equivalently the bounded number of fixed templates is eventually less than $k$. This gives the claimed adaptive lower bound.

This is a hand proof. Its support step parallels the small-orbit method in [Anderson and Dawar, v1, Theorem 21](https://arxiv.org/pdf/1401.1125v1#page=10), with the matching group acting on actual bounded-arity prints. Compare the transitive-set argument in [Kulkarni and Tal, 2016, Lemma 4.2 and Theorem 4.4](https://cjtcs.cs.uchicago.edu/articles/2016/8/cj16-08.pdf#page=9). They lower-bound fractional block sensitivity for transitive functions. Here the action on available addresses has many orbits and fixed points. Conditioning away the singleton supports before estimating the other collisions is important for the linear bound.
