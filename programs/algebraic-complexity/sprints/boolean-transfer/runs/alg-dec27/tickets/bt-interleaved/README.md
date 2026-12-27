# Random edge order suffices on the full grid

**Yes.** Width of order $`\sqrt{\log n}`$ suffices for a constant number of binary observations without knowing a matching. The same distribution works for every mask, including arbitrary two-row masks and masks admitting no injective matching projection. The lower bound for polynomially many observations already holds with independent two-label switches on one public perfect matching.

The argument uses the fact that a varying edge has two different endpoint readings, one on each color of the grid. A random order puts such a pair inside a short block of varying vertices with high probability. In that block, two different edge labels give a block diagonal minor. The extra rank in the minor compensates for losses during interleaved multiplication. Only the proof identifies that edge or the block.

## Parameters and result

Use the [binary matrix model](../bt-matrix/README.md) at `4814d95b9db9894e9efb0c5c29b0d800d98a3c26`. The ordinary grid of even side $`n\ge2`$ has $`d=n^2`$ sites and edge labels in $`\{0,\ldots,n-1\}`$. The mask $X$ has one bit per incident tuple per vertex, hence $`N=4n^2+4(n-2)n^3+(n-2)^2n^4`$ bits. A witness labels all edges consistently and selects an enabled tuple at every vertex. It has $`2n(n-1)\lceil\log_2 n\rceil`$ bits. The [verifier](../bt-decision/language.md) at `ae687a857fea4f6822a2edc20779c72d952a36b5` checks the codes and selected entries. Let $`S=W(X)`$ be the set of witnesses.

The target is $`[S\ne\emptyset]`$. A query chooses one permutation of all sites, a $`w\times w`$ binary matrix $`A_v(x)`$ per site and possible tuple, a row $l$ and a column $r$ of length $w$. It receives just

```math
 lY(S)r,\qquad
 Y(S)=\sum_{a\in S}\prod_{v\text{ in order}} A_v(a_v)
 \quad\text{over }\mathbb F_2 .
 \qquad (1)
```

Coins are independent of $X$. Free computation and arbitrary classical adaptation to earlier bits are allowed. There is no other access to $X$. Let $T$ be the least worst-input reply count at error at most $`1/3`$ on each mask.

For $w$ divisible by eight and at least 128, put $`\eta=2^{-w^2/32}`$. On each nonempty $S$ the distribution below satisfies

```math
 \Pr[lY(S)r=1]\ \ge
 \tfrac14 (1-3\eta)^d(1-2^{-w^2/8}).
 \qquad (2)
```

In particular choose the smallest multiple of eight at least

```math
 \max\{128,\sqrt{32\log_2(6d+2)}\}.
```

Then the right side of (2) is at least $`1/8`$, since $`(1-3\eta)^d(1-2^{-w^2/8})\ge1-(3d+1)\eta`$. Nine independent observations have one-sided error at most $`(7/8)^9\lt 1/3`$. Every NO mask gives only zero.

## A single distribution of orders

Draw a uniform random permutation of **all grid edges**. Emit each vertex on its first incident edge, breaking simultaneous ties by a fixed rule. The matrix product visits the black sites in emission order, then the white sites in reverse emission order. Draw each tuple matrix independently and uniformly from $`{\rm GL}_w(\mathbb F_2)`$, and both boundary vectors independently and uniformly from all binary vectors. All choices are made before any observation.

These are the only choices used by the query. In particular, neither the permutation nor the matrices depend on which tuples vary among witnesses. The proof works for any subset of edge assignments. It only uses finiteness, consistent endpoints, a bipartition and maximum degree at most four.

### Coverage of a varying edge

In the proof, expose a prefix of the permutation and fix the tuples of all vertices already emitted. Retain any nonempty set of completions $S$ consistent with them. Consider a fresh uniform ordering of the remaining edges. Every varying edge, meaning one with different labels on some two members of $S$, has **both** endpoints un-emitted. Every edge at an un-emitted vertex is still unexposed. If no edge varies there is exactly one completion.

Otherwise mark all varying edges for this step. Reveal more of the order, stopping as soon as both endpoints of some marked edge have been emitted. They need not have been emitted together. A site is active for this step if its tuple varies on $S$, equivalently if it is incident to a marked edge. Keep the marks fixed throughout the step.

Call a marked edge untouched while neither endpoint has appeared. A trial occurs when the next exposed edge meets an endpoint of an untouched marked edge. With $m$ untouched marked edges, at most $`8m`$ unexposed edges meet these endpoints and they include all $m$ untouched marked edges. Conditional on the history, the first of these incident edges is uniform among them. Skipping earlier edges changes none of the untouched edges unless the step has already stopped. Equivalently, compute the first incident edge even if an earlier stopping event would make the trial unnecessary. With probability at least $`1/8`$ this first edge is itself marked and completes a pair. The chance of reaching and failing $`w^2`$ trials is at most

```math
 (7/8)^{w^2}\le 2^{-w^2/8}\le\eta .
 \qquad (3)
```

For a bounded stopping rule, declare a failed step if the last permitted trial leaves no completed pair. If no untouched edges remain before the trial limit, continuing to a completed pair is certain.

Here is a precise majorant for (3). Let $A$ be the current untouched marked edges, $`N(e)`$ the edges sharing a vertex with $e$ including itself, and $`C=\bigcup_{a\in A}N(a)`$. Ignore all early completions except the direct trial hits in $A$. Each edge of $C$ is still unexposed, since the endpoints of $A$ have not been emitted. The next trial is therefore uniform on $C$. A miss at $e$ leaves $`A\setminus N(e)`$ untouched, with a fresh uniform suffix. The probability of $j$ more trial misses in this relaxed experiment satisfies

```math
 f_0(A)=1,\qquad
 f_{j+1}(A)=\frac{1}{|C|}\sum_{e\in C\setminus A} f_j(A\setminus N(e))
 \le (7/8)^{j+1},
```

with zero for a positive number of trials from an empty frontier. The inequality follows by induction using $`A\subseteq C`$ and $`|C|\le 8|A|`$. Every sequence of trial failures counted in (3) is also counted here.

Each trial takes at most eight edges out of the untouched set. Every emitted active vertex belongs to an edge that has left this set, including vertices emitted on skipped edges. Hence a successful block contains at most $`16w^2`$ active sites. Its number of fixed sites is immaterial. Conditional on the actual stopped prefix the remaining permutation is uniform. Indeed the stop uses only the fixed support and the exposed edges. Every continuation of this prefix has the same stopping history. No suffix matrices have been examined.

### Induction without independence of the completions

Let $`\delta=2^{-w/8}`$ and $`\phi(t)=1-\delta^t`$. For any residual problem as above with $s$ un-emitted sites, take the sum in (1) over the retained completions, using just the remaining vertex factors. We show

```math
 \mathbb E\,\phi({\rm rank}(Y(S)))
 \ \ge\ (1-3\eta)^s\phi(w).
 \qquad (4)
```

If $S$ is a singleton the product is invertible, including the empty product. Otherwise expose a successful block as above, discarding the failed-step event in the lower bound. Its black vertices are the outer left factors and its white vertices are the outer right factors of this residual product. Group completions by the pair of words $`(a,b)`$ of selected tuples on these block sites. Write $`Y_{ab}`$ for the sum of the remaining products for that pair, with zero for an empty fiber. Then

```math
 Y(S)=\sum_{a,b} U(a)Y_{ab}V(b).
 \qquad (5)
```

Choose two completions differing on the completed marked edge, using a fixed tie rule based on $S$ and this prefix alone. Call their block words $`(a_1,b_1)`$ and $`(a_2,b_2)`$. The labels at the two ends force $`a_1\ne a_2`$, $`b_1\ne b_2`$ and

```math
 Y_{a_1 b_2}=Y_{a_2 b_1}=0 .
```

The two chosen fibers are nonempty. Either of their actual matrices can vanish by cancellation. Condition temporarily on the entire suffix order and its matrices. Now [the block comparison](block.md) gives

```math
 \mathbb E_{\rm block}\,\phi({\rm rank}(Y(S)))
 \ \ge\ (1-2\eta)
 \frac{\phi({\rm rank}(Y_{a_1 b_1}))+\phi({\rm rank}(Y_{a_2 b_2}))}{2}.
 \qquad (6)
```

Average over the suffix. Both chosen fibers satisfy the induction hypothesis, each with at most $`s-1`$ remaining sites. Although their suffix orders and matrices are shared, only their separate expectations enter (6). Independence of the two terms is unnecessary. Including (3) costs a factor of at most one step in (4), since $`(1-\eta)(1-2\eta)\ge 1-3\eta`$. This finishes the induction. All recursive choices are for estimating (1) under the original distribution.

Finally $`\phi(t)\le[t\ne0]`$. For fixed rank $t$ the random boundaries give one with probability $`(1-2^{-t})/2`$, at least $`1/4`$ when the matrix is nonzero. This proves (2).

## Threshold and cost

For the stated widths, (2) implies

```math
 \log(1+T)=O(1+d\,2^{-w^2/32}).
```

Indeed a hit probability $p$ suffices for $`\lceil(\log 3)/p\rceil`$ independent calls and $`-\log(1-3\eta)\le6\eta`$. One can pad a smaller width by unused coordinates, so rounding down to a multiple of eight changes at most the absolute constant in the exponent. For bounded smaller widths the [scalar upper bound](../bt-matrix/README.md#one-bit-observations-of-an-extension-field) gives $`\log(1+T)=O(d)`$.

For the converse, the [order-independent collision bound](../bt-matrix/README.md#a-collision-that-survives-every-order) uses a fixed perfect matching. Pin all other edges and independently select two distinct uniform labels on each matching edge. Every witness is a choice of one per pair. In any fixed query at most $`K_2=1+(2^{w^2}-1)^2`$ colors distinguish the endpoint matrix pairs, with a single color for all pairs containing a zero matrix. Any same-color switch cancels the sum by flipping its choice. Thus the per-query hit probability on this YES law is at most

```math
 \left(\min\left\{1,\frac{n}{n-1}(1-1/K_2)\right\}\right)^{d/2}.
```

For fixed coins, use the list of queries made on the all-zero transcript of an empty mask. The difference in acceptance probabilities between any YES mask and this NO mask is at least $`1/3`$. They must therefore diverge on some such query with probability at least $`1/3`$. Average over the YES law and union bound over that list. If $`2^{2w^2}\le n/2`$ this gives $`\log T\ge d/(4\cdot2^{2w^2})-\log 3`$. In particular polynomial reply cost requires $`2w^2\gt\log_2 n-1`$ eventually.

This lower bound holds on the promised class (including NO masks) and on arbitrary two-row masks. It also applies to the task with only these switch masks as YES inputs and an empty alternative. Both the width and reply counts charge the actual chosen orders. In summary, the minimum width scale for polynomial cost and for constant cost is $`\Theta(\sqrt{\log n})`$ on all these domains. For commuting weights the [parent comparison](../bt-matrix/README.md#how-much-commutativity-buys-the-lower-bound) requires order $`\log n`$ even on the switch test with its NO alternative. Constants in the exponent for general products remain open.

A running row needs $w$ bits, a partial product $`w^2`$ bits and a dense query description at most $`Nw^2+2w+d\lceil\log_2 d\rceil`$ bits. Randomness and computation for choosing the addresses are free here. The proof does not assess the cost of computing a reply. If separate evaluations cost $E$ each, $t$ calls cost $`tE`$ before address preparation and combination. Sharing would require another analysis. Direct mask access can already decide the two-row case in polynomial time by [signed equalities](../bt-decision/language.md). No general Boolean circuit lower bound or efficient evaluator follows.

## A linear consequence

Fix the order and matrices but keep the unsandwiched sum. This defines a linear map from the binary vector space indexed by all edge assignments to $`w\times w`$ matrices. Every nonzero vector is the indicator of a nonempty support $S$, including supports that no grid mask realizes. Thus (4) implies

```math
 \mathbb E\,\delta^{{\rm rank}(Y(S))}
 \le (3d+1)\eta,\qquad
 \Pr[{\rm rank}(Y(S))\lt w/8]\le (3d+1)2^{-w^2/64}.
```

For each **fixed** binary subspace of dimension $t$, union over its $`2^t-1`$ nonzero vectors. If $`w^2\ge64(t+\log_2((3d+1)/\epsilon))`$, then with probability at least $`1-\epsilon`$ this map is injective there and every nonzero image has rank at least $`w/8`$. This applies to the distribution of maps, with the subspace fixed before the draw. Reading out an entire image matrix by coordinate boundaries costs $`w^2`$ scalar replies per vector when such observations are available. The observer in (1) only receives the chosen bit on its mask.

## Evidence

- [Exposure.lean](Exposure.lean) checks the finite trial recurrence bound and the count of active vertices under the neighborhood and coverage hypotheses.
- [Block estimate](block.md) proves (6), with the scalar comparison checked in [Lean](Potential.lean).
- [Controls and comparisons](controls.md) gives the two tilings, the conditional rank obstruction, the limits of projection, source comparisons and replay instructions for the [finite checks](controls.py).
- The result is a candidate hand proof. Independent review should first check the stopped-prefix law and the two distinct uses of conditioning in the block estimate. The hypothesis that either of two chosen completions has a nonvanishing suffix sum is never needed.
