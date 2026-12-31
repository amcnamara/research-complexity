# A repair that preserves every score order still has exponential cost

The entire [space of directional readings](span.md) for the supplied wall is linear on each open region where all child word scores are strictly ordered. Allow **any** additional readings with this property. In particular one can introduce maxima of arbitrary subsets of the words and their linear combinations. These functions need not belong to the old span.

**Author result.** If all maxima of a homogeneous graph for $`h_n`$ have this property then its size $g$ satisfies

```math
             2^n\le 1+g\,2^{\lfloor(n-1)/2\rfloor}.                 \qquad (32)
```

The graph may use arbitrary signed real linear forms, raw bypasses, depth, fan-out and full redesign. We count each physical binary maximum once. The assumption is on the resulting functions. It is **not** a requirement of the [sprint](../../../../SPRINT.md). We also give an unconditional necessary condition on the places where a cheap graph must violate it.

## Local tests and the first bend

Use the singles and pair scores $`u\cdot p_n(x)`$, with $`N=2^n`$. Call a top test on a set of two, three or four words a price where precisely those words tie for the maximum, and all other word scores are distinct. For a two-word set also test prices where just one additional pair of lower words ties, with all remaining scores distinct. A set is bad if at some test price one of the maximum readings fails the following condition. In a sufficiently small ball about that price the reading must be affine on each part with a fixed strict order of all the scores. Thus the allowed bend hyperplanes locally are just those of the displayed ties. Sets without a test impose no condition.

Take a subset $X$ of words containing no bad set. The tests on $X$ still refer to the scores of **all** words, including the lower pair. Give the physical maxima a topological order. Color each pair of words of $X$ by the first maximum with a nonzero gradient jump across its top tie at a test price with no other ties. Such a price exists by [pair exposure and perturbation](span.md#prices-for-the-proof). The color exists because the scalar itself bends there.

**The color is independent of the lower order.** Within the relatively open cone of that top pair, one can go between generic points by a polygonal path crossing one lower equality at a time. Indeed the cone is convex, and two different lower ties cut it in codimension at least two when imposed together. The corresponding three pair differences form a forest on at most six words and are independent by the [affine independence argument](span.md#prices-for-the-proof). One may perturb the intermediate point of a two-segment path to avoid the finitely many such intersections. Between crossings, the local affine pieces make the jump of each maximum locally constant.

At a crossing of one lower tie, the two hyperplanes are transverse. The four sector gradients of each maximum agree tangentially across each boundary by continuity. In particular, evaluate them on a vector tangent to the lower tie with upper score difference one. On each side of the upper tie the two evaluations are equal across the lower tie. Subtracting shows that the upper jump coefficient is unchanged. This holds even for a zero jump. Hence the first color is well defined.

**On every exposed simplex of three or four words of $X$, the least pair color occurs exactly once.** Choose a generic top tie there. Some maximum must be locally nonaffine since the output is. At the first such maximum both slots are locally affine, so there is one full bend through the price. It lies in one pair plane of the tied words, since otherwise a relatively open part of the bend crosses a strict order region. Different pairs have different planes by affine independence. Make that pair uniquely top among pairs by a small perturbation keeping it tied. The simplex permits arbitrary small relative score changes. This first maximum bends there and no earlier one does. At a nearby generic top tie of any other pair, this maximum too is locally affine. The independence of the lower order then proves the assertion about colors.

## Counting the repetitions

All triples are exposed simplices. Four distinct words are an exposed simplex whenever their bitwise sum modulo two is nonzero. Indeed, then one coordinate singles out one of them. On the slice with the other three words, expose their projected triple by a quadratic score with top value zero. On the other slice add a sufficiently large multiple of a singleton score favoring the fourth projection uniquely, and shift its height to zero there. The added affine function of the remaining bits is multiplied by the slice indicator, so this is a legal quadratic score. The [independence and genericity proof](span.md#prices-for-the-proof) applies, since at most six words occur even when checking for a further tie.

Among the remaining words of $X$, take all edges of least color. They form a matching by the triple test. Two such edges cannot have an exposed four-word simplex as their union. Thus all the edges have the same nonzero bitwise difference modulo two. Write $`S_0`$ for its support and $`s=|S_0|`$. Each edge consists of complementary patterns on $`S_0`$ with a fixed pattern off $`S_0`$.

Two edges cannot share their unordered complementary pair on $`S_0`$. Otherwise the four words are obtained by independently choosing a pattern on $`S_0`$ and one of two outside patterns. This is an exposed face by the separate two-word tests on disjoint sets of bits. Nor can two edges share their outside pattern. In that case complement some bits to reduce the two pairs inside $`S_0`$ to the all-zero and all-one pair, and a nonconstant word and its complement. Force equality within the two nonempty groups of the nonconstant word, and fix the outside bits. This again exposes just those four words. Both faces are simplices by affine independence. Consequently the number of edges of least color is at most

```math
        \min(2^{s-1},2^{n-s})\le 2^{\lfloor(n-1)/2\rfloor}.
```

Remove one endpoint per such edge. Until at most one word remains, repeat with a strictly later color. There are at most $g$ colors, hence

```math
                   |X|\le 1+g\,2^{\lfloor(n-1)/2\rfloor}.            \qquad (33)
```

Taking all words proves (32) under the order hypothesis. For a set $X$ with no four distinct words summing to zero modulo two the same proof removes at most one word per step, giving $`|X|\le g+1`$.

## An unrestricted consequence and its failure as a size charge

In **any** exact graph take a maximal family of pairwise vertex-disjoint bad sets. Removing their words leaves a set as in (33). Hence the family has size at least

```math
               \frac{N-1-g\,2^{\lfloor(n-1)/2\rfloor}}4 .
```

The disjointness is on the top words only. A lower tie used in a pair test can involve any other words. In particular a polynomial child needs exponentially many such violations on disjoint top words.

One can also bound the density. For $`n\ge2`$ let $`\beta_i`$ be the fraction of all $i$-subsets that are bad. In a uniform sample of $q$ distinct words, delete one witness per bad set and one per four-set summing to zero modulo two, ignoring repeated deletions. At most $g+1$ words remain by the sharper bound. Given three words there is just one possible fourth completing a zero sum, so taking expectations gives

```math
         \sum_{i=2}^4\binom qi\beta_i\ge q-g-1-\binom q4/(N-3).                                 \qquad (34)
```

For $`g=o(N^{1/3})`$ take $`q=2(g+1)`$. The right side is $`\Omega(g+1)`$, so some $`\beta_i`$ is $`\Omega((g+1)^{-3})`$. All counts concern the same graph. For the [wall example](crossing.md), any violation must involve a reading outside the supplied score-order space. Even the functions in any basis of the new readings modulo that space must collectively witness all bad sets, since local affinity on each sector is closed under linear combinations.

**One gate can violate many tests.** Take the hinge $`[u_1-2u_2]_+`$ in the first two singleton prices. For every pair of words with first two bits zero, expose the pair in the other bits and extend by two sufficiently negative singleton prices with $`u_1=2u_2`$. The designated pair remains top. A generic perturbation within the two equations removes all other ties. Indeed a different word difference in the span of the top difference and this hinge row must have zero coefficient on the hinge row, since its first two single entries cannot be nonzero in ratio $`1:-2`$. Parallel distinct pair differences are impossible. The hinge cuts a strict order region near that pair since its row is independent of the top difference. This one hinge can therefore witness a positive fraction of all pair failures. It can even be added to a redundant computation without affecting the answer. The example only defeats charging a separate maximum per bad set.

These arguments apply to any all-price derivative child of the assigned problem, including further coordinate fixings, at its own dimension and cost. A cheap child must create bends inside some strict score orders. Nothing here bounds how efficiently arbitrary new signed gates can share those bends.

## Provenance and checks

[Grillo, Hertrich and Loho, NeurIPS 2025, Section 3 and Theorem 4.8 with Corollary 4.9](https://papers.nips.cc/paper_files/paper/2025/file/b98d5883da07b3b3b8afd3fd654dc57a-Paper-Conference.pdf#page=5) study hidden functions compatible with a fan and obtain depth bounds for maxima of independent inputs under braid compatibility. See also [arXiv v2](https://arxiv.org/abs/2502.09324v2). Here the ordering is pulled back to a space of dimension $`n(n+1)/2`$ with $`2^n`$ dependent scores. We count binary maxima, using only the specified local tests. [Das, v1, Section 3.3](https://arxiv.org/pdf/2604.02480v1#page=6) studies dimension and circuit relations in spaces of functions on arrangements. A dimension count of that space alone does not force the first comparison on a top wall. [Deza, Laurent and Poljak, Theorem 2.4 and Corollary 2.5](https://pure.uvt.nl/ws/files/1216097/ConeIII.pdf#page=5) establish three-neighborliness for cuts, equivalent here by the linear coordinates $`x_i`$ for the new-root edges and $`x_i+x_j-2x_ix_j`$ for all other cut edges. The proof above includes the face facts it uses.

[Order.lean](Order.lean) checks the scalar jump comparison, the batch cardinality bound given the two injections, and the sample deletion inequality given the residual bound. Geometry, first colors, matching, sampling and the asymptotic deductions are hand proofs. The comparison with [first changes](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/merged-fan/adjacency.md) and [adjacent witnesses](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/scalar-records/adjacent.md) at `e1919659d1befee4672c0a21efc15b8715b75c21` is that earlier resolutions can vary on one top wall in an unrestricted graph. Constancy here needs the local order condition. Priority remains open.
