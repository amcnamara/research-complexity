# Many genuine changes on every segment still cost only the counting order

DENSE · [faces](../../../../../../OBLIGATIONS.md) · author adverse example in [the direct edge family](order.md#1-prices-and-contacts). This tests the direction conclusion of [the packing estimate](packing.md) **with [its correction](packing-correction.md)**. It also tests vanishing on all tight triples of a prescribed labeling. The example does not assume a bound on the support sizes of other cell vertices.

Write $`N=2sm`$, with $m$ sufficiently large, $`s\ge1`$, and $`p=\binom N2`$. For these parameters **one** polytope of cost $`O(N^2\log N)`$ has all the following properties.

1. Distinct pure prices never have a common winner.
2. On every ordered pair of distinct triples $e,f$, at $`y=(2t_e+t_f)/3`$, there are actual crossing edges of the polytope that each also maximize at a legal price with positive pairwise distinct frequencies. To cover their directions by $M$ subspaces of codimension at least $h$ requires
```math
                   M\ \ge\ \frac{(3/2)^{h-6}}{(p+1)^3}.               \qquad (1)
```
In particular every segment passes the numerical cover requirement in the packing conclusion with room to spare.
3. For any balanced placement of $s$ copies of each sign of $m$ bits, suppose the two triples each use three different bits and their two sets of bits differ. Some such crossing edge has direction **zero on every tight triple** of that placement. The edge can be chosen after the placement.
4. Yet $`H(R)=\Theta(N^3)`$ for fixed $s$. With $`s=1`$, for the triples in part 3 no winner at $y$ can win at a tight law with strictly ordered frequencies for that placement.

Thus vanishing of comparisons, even on the whole required list, does not give simultaneous optimality. In [the conditional vertex proof](local.md#3-an-actual-crossing-edge-with-both-contacts) both endpoints win at the original tight law as well as at the new vertex. This additional condition is essential to distinguish the example. The subspace estimate strengthens the test in [the tagged curve](curve.md) on the same segments.

## 1. The two level lists

Use the [two permutation hulls](switch.md#1-two-permutation-hulls) construction, changing the level differences. Put $`b_i=4(p+1-i)`$ for rank $i$ in decreasing order and $`a_i=b_i+d_i`$. Prescribe
```math
       (d_1,\ldots,d_6)=(0,1,0,-1,-1,0),\qquad
              t=\left\lfloor\tfrac12\binom m2\right\rfloor .
```
Complete the list by zeros, ones and minus ones so that the entire list has $`2s^2 t`$ entries of **each** strict sign. Any one fixed order of the remaining entries suffices. Their three proportions after removing the first six tend to $`1/2,1/4,1/4`$ uniformly in $s$, since $`p=2s^2m^2-sm`$.

Take the convex hull of both permutation hulls on the physical edge coordinates. The levels in each list decrease strictly. The [sorting-network lift and homogeneous combination](switch.md#1-two-permutation-hulls) use $`O(p\log p)`$ inequalities with all fractional choices accounted for. The difference of supports of the two pieces is $`\sum_i d_i W_{(i)}`$ on the decreasingly ordered edge frequencies. This follows by swapping any inverted pair. At a pure price only the first piece wins, by a difference of one. In any maximizing permutation the top three slots must be exactly the three edges of its triple. Any common point would have a fixed positive decomposition into simultaneous maximizing permutations. This proves part 1.

## 2. Every indicated permutation is an actual edge

Two distinct triangles share zero or one edge. For $`W=\alpha t_e+(1-\alpha)t_f`$ with $`1/2\lt\alpha\lt1`$, the top three positions are the edges of $e$. If there is a common edge, it comes first. The next two or three positions are the remaining edges of $f$. For every ordering compatible with these requirements the permuted difference $D$ has
```math
                   D\cdot t_e=1,\qquad D\cdot t_f=-2,
                   \qquad D\cdot W=3\alpha-2 .
```
In particular the difference vanishes at $y$. The segment is a price edge because the two triangles have no other triangle in their edge union. The genuine slope change there makes $y$ a vertex of a closed cell in the whole price hull.

Take any such ordering, including **any** order of the unused physical edges. There is a strictly positive legal price $V$ in that strict order. Indeed the [physical triangle span](cells.md#1-what-a-pure-subdivision-buys) gives full affine dimension in the hyperplane of edge sum three. The uniform average is a relative interior point with equal entries. A sufficiently small perturbation of zero sum realizes the order.

For small positive $`\epsilon`$ use $`(1-\epsilon) W+\epsilon V`$ with
```math
                \alpha=\frac23-\frac{\epsilon\,D\cdot V}{3(1-\epsilon)} .
```
The strict order holds, since all gaps between unequal levels persist and every tie within a level is broken by $V$. The two permutations are unique within their pieces and tie by this choice of $`\alpha`$. Thus they are distinct endpoints of an actual exposed edge. Both win also at $y$ by continuity. The positive companion may depend on the permutation.

Fix the first six positions. The direction on the remaining $`p-6`$ positions can be any permutation of the residual histogram, even when one of the first six slots is on an unused edge. To prove (1), draw independent entries in those positions with probabilities equal to the residual proportions. Each probability is at most $`2/3`$ for sufficiently large $m$. After fixing the six entries, a subspace of codimension $h$ gives an empty set or an affine subspace of codimension at least $`h-6`$ in the remaining positions. Reveal the free positions first and then require the determined coordinates. The chance is at most $`(2/3)^{h-6}`$.

The specified histogram has probability at least $`(p+1)^{-3}`$. It is a most probable one. Moving one count from any overrepresented symbol to an underrepresented one increases probability, by the factorial formula and the chosen proportions. There are at most $`(p+1)^3`$ histograms. The union of the subspaces must capture this event. This proves (1).

## 3. Tight identities and their limitation

For the labeling in part 3 choose $t$ active unordered pairs of bits. On active pairs use values $`T_{ij}=\pm1`$, and use zero on inactive pairs and the diagonal. On a physical edge put the corresponding bit-pair value times its two literal signs. This has zero sum on every tight triangle by cancellation. Each active pair supplies $`2s^2`$ of each sign.

The two bit triangles share at most one bit pair. Keep any shared bit pair inactive. On the first triangle use one unshared pair with sign giving physical value one. On the second use two unshared pairs with signs giving physical values minus one. Use zero on the remaining pairs of the two triangles. Fill the rest of the active list on unused bit pairs, possible for large $m$. The histogram is exactly that in section 1. These entries fit the first six positions, including a zero first if the triangles share a physical edge. In that case slot six uses an extra physical zero. Section 2 proves the asserted edge property.

At the uniform law on all tight triples every opposite edge occurs $`N-2`$ times and every other edge fewer, by taking a third bit outside its endpoints. Perturb generically on that list. The strict lead persists and all frequencies can be positive and distinct. Every edge has two distinct completing labels, hence a comparison with any other edge is nonconstant. In the resulting order the first two entries are opposite edges. The comparator $D$ takes zero and one there. It cannot vanish on the full tight list, where the [opposite-copy identity](erasure.md#3-a-small-space-of-invisible-changes) requires all opposite entries to coincide. Thus there is no tie between the two pieces at a generic such law. Its winner is unique, so the [four-atom changes](order.md#5-two-copies-suffice-to-restore-a-cubic-count) retain that winner on all $`4\binom m3`$ patterns, proving the count for fixed $s$.

For $`s=1`$ take any tight law for the placement. A triple containing a matched edge meets at most one of the three pairs of $e$, since $e$ uses three different bits. If it meets one then it contains one of the three original matched edges incident to the labels of $e$. Thus the sum of the three frequencies on $e$ is at most the sum on these three matched edges. The edges of $e$ cannot be the three highest at a strict order. Any winner at $y$ has a positive permutation term whose first three positions are exactly those edges. A common winner would need that term to win at the strict order as well, which is impossible. This proves the last assertion for **every** strict tight law, not only around the uniform one.

## 4. Controls

Run `python3 -B crossings.py` from this directory. At $`m=6`$ and $`s=1,2`$ it checks both orders of every pair of different bit triples with all literal signs, for 24,320 tests at each multiplicity and specified representatives. They include 2,880 and 1,440 pairs sharing a physical edge, respectively. It checks the histogram, each equal-frequency block at $y$, the two strict evaluations, and vanishing on all 60 and 504 tight triples. With one copy it checks the matched-edge inequality on each tight atom. The true-edge argument, the subspace count and general sizes are hand proofs. No new lift premise beyond [the source comparison](switch-checks.md) is used. Independent review and priority are open.
