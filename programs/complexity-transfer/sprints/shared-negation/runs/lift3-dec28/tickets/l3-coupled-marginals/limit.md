# No growing saving by covering the disagreement with fixed dimension ranges

**Candidate · restricted lower.** The rank window in [the image construction](images.md) can be narrow even at linear cut codimension. Can a list of partitions and windows make this work for all positive residual inputs? For the following resource even free choice of an entry after seeing the word cannot give full coverage at a growing saving. This identifies a limitation of the new construction itself.

## Exact restriction

Use the fixed graph, both closures, singleton charge, ports and costs of [the sprint](../../../../SPRINT.md). Consider the **unfiltered** images of [the block test](images.md#subspaces-at-the-physical-cut), either physical or on the one all-owner template. One entry fixes a partition into blocks of size at most $`T=P^{o(1)}`$, all intervals $`[l_i,l_i+b_i]`$ and a width $`2\le w\le C\ell`$ for a fixed $C$. Widths can differ across entries. To use an entry require the true dimension of **each** projected image to lie in its interval. Charge the index range as in (9),

```math
 J_{\max}=\sum_i \left((b_i+1)\lfloor N_i/w\rfloor+b_i\right).
```

Here $`N_i`$ counts the raw local star or permission inputs, at least one per vertex or owner. There is no deletion of cut coordinates before measuring dimension. There is no exemption for a block supplied separately by a different computation. A block known to have a fixed dimension on this class can have $`b_i=0`$. The upper construction can also omit some blocks by separate arguments, which would require different accounting.

Let $`\epsilon\gt0`$ be fixed. On a common distribution of **positive** inputs inside the strengthened disagreement $Z'$, each such entry with $`J_{\max}=o(P)`$ has probability at most

```math
                 2^{-P^{1-o(1)}}                                      \qquad (11)
```

of having all dimensions in range. This is uniform in a list under the common bounds on $T,w$ and maximum $`J_{\max}`$. Thus a list of at most $`2^{P^{1-\epsilon}}`$ entries, including any polynomial list, cannot cover even these residual positives with a growing saving in this index. This works along every subsequence. In particular a complete cover at all sufficiently large orders requires $`\max J_{\max}=\Omega(P)`$, hence $`\ell-O(1)`$ NOTs **if selecting among all the prescribed levels of such a worst entry**. It excludes the midpoint and every smaller growing saving for this strategy at any fixed degree. This conclusion concerns interval coverage and the declared indices. It gives no lower bound for a different encoding that discards unattained levels or exploits the promise first.

## Two independent sets of switches on the same words

Use [the template](../l3-row-mass/residual.md#a-fixed-physical-substitution) with a single unit stem. On the skeleton of order $`\Theta(P)`$ choose a symbol of first digit one, and another nonzero symbol $a$ of first digit zero. At every socket enable the tuples over zero and the first symbol whose incident first digits sum to zero. At a link socket additionally enable the tuple with zero cycle symbols and link symbol $a$ exactly when the switch of that link is on, at **both** ends. Use independent fair switches on the links. The all-zero logical labeling always works. Each owner's link first-digit parities must still sum to zero, so an isolated first-digit flip is impossible. The whole connected skeleton remains unreleased. The old free-boundary tests pass by the common witness.

For the physical switches use the [cubic core](../../reports/2026-12-29-003129-core.md#a-common-path-to-many-unit-trees) of order $`n_c=\Theta(P)`$ and fixed expansion $`\sigma`$. Keep the tree, connector and stem on fewer than $`\sigma n_c/12`$ vertices, by choosing their positive linear constants sufficiently small, with only one required contact. The stem is still longer than the reviewed regions. At all remaining core vertices keep the zero star. Independently for every cubic core edge between remaining vertices, enable the star with a single one there at both endpoints exactly when its own fair switch is on. Keep all other optional incidences zero. These extra stars preserve the original coherent witness and cannot affect the stem propagation. The broken-stem witness and the missing response give $`F_+=1,F_-=0`$ everywhere. The old release test fails and the upper bound of the [strengthened pair](../l3-row-mass/release.md#two-physical-bounds) holds on all positives. Hence the entire distribution is in $Z'$. Neither randomness nor any revealed switch is supplied to the separator.

For any fixed physical partition condition on all the logical switches. For a logical partition use the logical switches. In either case let $`S_i`$ index the switched edges with exactly one endpoint in block $i$, and $`s_i=|S_i|`$. On these inputs

```math
 d_i=d_i(0)+\sum_{e\in S_i}x_e,\qquad
 \sum_i s_i\ge c_1 P,\qquad s_i\le c_2N_i,\qquad s_i\le c_2 T        \qquad (12)
```

for constants $`c_1,c_2\gt0`$. In the physical formula the baseline keeps the conditioned logical switches. To see the dimension identity, a new star differs from the available zero star at precisely its own edge. Its difference is an independent direction with zero common total. On an internal edge the changes must match and can be discarded at both ends with no projection effect. On a cut edge its new coordinate was formerly zero. For logical switches the added tuple differs from the all-zero tuple only at that socket's link. Again the new nonzero marginal coordinate at $a$ was previously absent, and internal paired changes can be removed. This proves both inclusions of the direct sum. In particular the logical calculation uses the very links subject to the joint first-digit equations.

For the incidence bound sum expansion over the intersections of the blocks with the skeleton or cubic core. Each nonempty intersection has size below half order eventually. Physical switches omit edges touching the used core vertices. This discards at most $`6(\sigma n_c/12)`$ incidences from a lower bound $`\sigma n_c`$. The upper bounds follow from bounded degree.

## A small common probability, including very slow savings

Write $`J=J_{\max}`$ for one entry. By (9) and (12),

```math
 \sum_i b_i\le J,\qquad
 \sum_i b_i\sqrt{s_i}\le c_3\sqrt w\, J .
```

Indeed $`\sqrt{s_i/w}\le 1+s_i/w\le c_3(1+\lfloor N_i/w\rfloor)`$. Discard blocks with $`s_i=0`$ or $`b_i\ge s_i/4`$, losing at most $4J=o(P)$ incidences. Discard also those with $`b_i>A\sqrt{s_i}`$, where $`A=1+4c_3\sqrt w\,J/(c_1P)`$. This loses at most $`c_1P/4`$ incidences. The key point is $`A=o(\sqrt\ell)`$ even when $P/J$ grows arbitrarily slowly. At least $`\Omega(P/T)`$ blocks remain.

Color **blocks** independently red or blue. For each remaining block, conditional on its being red, the expected number of switched cut edges into blue blocks is $`s_i/2`$. With probability at least $1/3$ it is at least $`s_i/4`$, by bounding the complementary counts by $`s_i/4`$ and all counts by $`s_i`$. This requires no independence of the neighbors along parallel edges. Fix a coloring retaining $`\Omega(P/T)`$ such red blocks. Condition on every switch except the red-to-blue switches from those retained blocks. Their remaining sets of switches are disjoint. At a retained block write $`m_i\ge s_i/4`$ for the remaining count. Now

```math
 b_i\lt m_i,\qquad b_i\le 2A\sqrt{m_i}.
```

Every interval of width $`b_i`$ misses probability at least $`2^{-O(1+A^2)}`$ of a fair binomial count on $`m_i`$ bits. For completeness take $`d=\lceil 64(1+A)^2\rceil`$. If $`m_i\lt 2d`$, the two extremes cannot both be covered and each has mass $`2^{-m_i}`$. Otherwise split the bits into $d$ groups of sizes at least $`m_i/(2d)`$. For $n$ independent fair signs the sum $Y$ has second moment $n$ and fourth moment $`3n^2-2n`$ by pairing. Cauchy–Schwarz on the event $`Y^2\ge n/2`$ gives probability at least $1/12$, hence each tail beyond or at $`\sqrt{n/2}`$ has probability at least $1/24$. Simultaneously reaching the high tails of all groups, or the low tails of all groups, has probability at least $`24^{-d}`$ each. Converting signs to bits, the respective counts are separated by at least $`\sqrt{dm_i}/2\gt b_i`$. This proves the miss estimate uniformly in the conditioned shift.

Thus the probability all retained blocks pass is at most

```math
 \exp\left(-\Omega(P/T)\,2^{-O(1+A^2)}\right)
       =2^{-P^{1-o(1)}}.
```

Uncondition and take a union bound. This proves (11) even for an adaptive choice among the fixed entries. At the endpoint price $J=O(P/w)$ the same calculation gives $`2^{-\Omega(P/T)}`$ per entry.

## First failure of a more general inference

The logical switches generate directions removable by projecting away symbol $a$ on these inputs. The physical switches preserve an external zero solution throughout. A separator may safely ignore them **on this cube**. The bound tests any use of the unfiltered ranks to cover the residual, even with a very large menu. It cannot require the original circuit to traverse labels when varying these switches. It leaves open a method that removes irrelevant directions, changes coordinates with the input, or uses a different decision on the exceptional cases.
