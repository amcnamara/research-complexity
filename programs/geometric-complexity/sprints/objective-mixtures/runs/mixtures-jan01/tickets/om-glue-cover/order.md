# A common edge order and the limits of counting extra vertices

GLUE · [slack](../../../../../../OBLIGATIONS.md) · author proof. Use the [actual laws and cost model](contacts.md). The question about $H$ is equivalent at counting order to its restriction with **one common edge order and both signs present for every free bit**. The order can have ties. Imposing these conditions in the lower test costs at most a factor of two and an additive quadratic term after the augmentation below.

There is a reason to retain the order condition. One affordable addition forces at least $`2^{\Omega(N^2)}`$ distinct new price vertices on **each** of the [centered simplex faces](parity.md#the-test-faces) and at least $`2^{\Omega(N^2\log N)}`$ different optimizer regions. It also forces the corresponding counts on the smaller problems of [the sequence argument](local.md#many-choices-with-all-earlier-targets-zero), irrespective of earlier laws. The addition by itself has cubic $H$. Thus large counts, including a high density of small supports in [the weighted vertex test](boxes.md), can come from a single source whose effect disappears on a suitable tight restriction.

## Exact order condition

Put $`p=\binom N2`$. Let $`\Pi`$ be the convex hull of permutations of $`1,\ldots,p`$ in the edge coordinates. Its lift cost is $`O(p\log p)`$ by [Goemans, Theorem 3](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4) and the [AKS size bound](https://doi.org/10.1007/BF02579338). On a legal triple law a permutation wins just when it assigns higher ranks to all strictly larger edge frequencies. Swapping an inversion gives a strict gain, and sorting by such swaps proves sufficiency.

In $`R+\Pi`$ take a fixed decomposition of any common winning point. Both summands must win separately for every row, by equality of the sums of their two upper bounds. At a nonvertex in the second summand every permutation used in one fixed convex representation works throughout. Conversely common winners add. Hence

```math
 H(R+\Pi)=\max\{\text{contacts for }R\text{ witnessed with one common edge order}\}.
                                                                         \qquad (1)
```

Every law may use different tight weights and different positive masses. The order must work at their **actual frequencies**, including the frequencies contributed by their tight parts. Shared equations are unnecessary. The product lift gives $`\mathrm{xc}(R+\Pi)\le\mathrm{xc}(R)+O(N^2\log N)`$.

Call a free bit paired if it occurs with both signs, simple if it occurs once with each sign, and one-sided if it occurs with only one sign. Ignore unused bits. Consider any family in (1), with $b$ paired bits. No tight triple contains labels of two distinct one-sided bits. Restrict the common order to edges between such bits. The positive edges on that list in any winning row form a final interval, including when the cutoff frequencies tie at zero. Mapping to unordered pairs of bit names preserves nesting. A pattern using two one-sided bits has just their pair on that list of names. A pattern using three has all three pairs. Thus at most one pair of the first kind and one triple of the second kind occur. The first allows at most two relative signs for each paired third bit. At most $`2b+1`$ patterns have two or more one-sided bits.

Drop those patterns and, if the number of one-sided bits is odd, the patterns involving one leftover such bit, costing at most another $`4\binom{N-1}2`$. Group the remaining one-sided bits in twos, substituting literals of a fresh bit so their physical labels have opposite signs. Opposite old pairs stay opposite. Replace the two constants by opposite signs of one more fresh bit if both occur. A lone constant and any dropped labels may be assigned to an already paired bit since no old tight condition requires them. If no pattern survives there is nothing to show. Every retained pattern still uses three distinct bits, with at most one from the newly grouped bits. At most two of them have the same image. Each original law, optimizer and order is unchanged. Thus if $`H_{\mathrm{ord}}^\pm(R)`$ counts only those common-order tests using both signs of every bit and no constants,

```math
     H_{\mathrm{ord}}^\pm(R)\le H(R),\qquad
     H(R+\Pi)\le 2H_{\mathrm{ord}}^\pm(R)+2N^2+2N+1 .                 \qquad (2)
```

The desired uniform implication for all fixed cost constants therefore implies its restricted version by applying it at the augmented cost. The restricted version implies the original by the first inequality. There is no assertion that adding $`\Pi`$ preserves the value of $H$ for a specified body.

## How many subdivisions the same order pays for

Take a simplex face on $k$ pure triple prices each with a private edge, meaning that edge occurs only in that triple among these vertices. The private edge frequencies on the simplex are exactly the barycentric coordinates. A fixed winning point of $`R+\Pi`$ has its whole region inside a single weak order cone by (1). Every strict order of those $k$ coordinates occurs, so at least $`k!`$ distinct winning regions meet the face. If desired, retain that strict order on a nearby relatively open set of the full price domain, where a generic law exposes a single vertex.

For **every nonempty subset** of the $k$ atoms its uniform average is a price vertex of every closed winning region containing it. Indeed, in a convex decomposition into two points of the region the endpoints must remain on the simplex face. All missing barycentric coordinates remain zero. Every pair of equal positive private frequencies must stay equal since their difference has a fixed weak sign on that region. The sum constraint then fixes the endpoints. This gives $`2^k-1-k`$ distinct new vertices.

One such simplex consists of all triples containing a given label. Use its frequency one to expose the face and the other two labels as the private pair. Also, in **every** centered test keep the doubles replacing two prescribed positions by unselected values. These form a subface of a simplex, with private edges and $`k\ge(m-r-1)^2`$ in [the test notation](parity.md#the-test-faces). The count holds there for arbitrary matchings and any choices of the optional edges. Even without a star, any two distinct pure triples span an exposed edge. Set to zero all pair frequencies outside their combined edge set. The union of two triangles contains no third triangle, since a vertex exclusive to one copy is joined only to the other vertices of that copy. Their segment already contributes its midpoint.

For the [successive blocks](local.md#many-choices-with-all-earlier-targets-zero), no current physical edge occurs in any earlier law. Two block indices determine the third by the sum constraint. Faces exposed successively on the sum are sums of the two exposed faces, by the same support equality. In the permutation factor all current physical coordinates have been zero in every earlier test. Swapping their ranks between any two preserves every earlier optimum. In the six placements of the current test, each positional edge frequency is copied at scale $`1/6`$ onto its six distinct physical edges, disjoint for different positional edges. Thus a permutation in a fixed preimage of a common winner must again respect a common positional order, by swaps between current edges. This includes nonvertex preimages by convex interpolation. All the preceding private-edge counts apply on the local price polytope, at its own size. In particular the logarithm of the number of regions can have the full order $`l^2\log l`$ through every stage in that argument.

## Exact contact count of the addition by itself

Write $`N=2M+\epsilon`$ with $`\epsilon\in\{0,1\}`$. For $`M\ge14`$,

```math
                    H(\Pi)=4\binom M3+\epsilon\binom M2.              \qquad (3)
```

For the lower bound label $M$ simple pairs by opposites and use one one-sided label if necessary. At a generic positive average of all tight triples, distinct edge frequencies tie only for the two edges joining the extra label to a given pair. To see this, matching edges occur $`N-2`$ times, cross edges between pairs twice and extra edges once. A cross edge is determined by the intersection of its two triples. Different matching edges have disjoint lists. Only the two indicated extra edges have the same singleton list. Avoid the other equality hyperplanes. At the extra ties rank the link to the positive sign higher. A sufficiently small positive move toward any pattern on three pairs keeps the order. The same holds for the extra label with two positive representatives. These give (3) at one permutation. In the even case, all four-atom changes of [contacts](contacts.md#all-contacts-at-the-matching-face) are also possible from such an anchor with one common strict order.

For the upper bound return to an arbitrary labeling. Let $d$ of the $b$ paired bits have more than two labels, and let $s$ count **physical labels** on one-sided bits. Then $`s+d\le2(M-b)+\epsilon`$. For any such label and any simple pair the two edge frequencies from it to the pair are equal in the tight part of a law, since every tight triple contributing to either must use the whole pair. If this label occurs in the moving part with that pair's bit, the relative sign is fixed by the pattern and the one-sided bit. All positive contributions on those two edges in the moving part go to a single side. The common order therefore determines that side. For a nonsimple pair allow both choices.

Every pattern with one one-sided bit has some such physical representative, so the total number of these patterns is at most

```math
        s\left(\binom{b-d}2+2(b-d)d+4\binom d2\right)
                      \le s\left(\binom b2+\tfrac32 bd\right).
```

With no one-sided bit the bound is $`4\binom b3`$. With two or more it is $`2b+1`$, as above. If $`b=M`$, at most one one-sided label is possible, and the last category is empty. This proves the result then.

Otherwise put $`h=M-b\ge1`$. Since $s,d$ are nonnegative integers of sum at most $`2h+\epsilon`$, $`sd\le h(h+\epsilon)`$. Subtract the bounds for the first two categories from the right side of (3), expanding the binomial coefficients. What remains is at least

```math
        hb(b-1)+(h^2-5h)b/2+2h(h-1)(h-2)/3.
```

The mixed contribution after keeping $`\epsilon bh`$ is bounded below by $`b(h^2-(4+\epsilon)h)/2`$. One may discard $`\epsilon\binom h2`$. For $`b\ge8`$ use $`h^2-5h\ge-25/4`$, $`h\ge1`$ and the nonnegative last term to cover $`2b+1`$. For $`b\lt8`$ we have $`h\ge7`$, which also suffices. This proof of the upper bound allows every mixture of physical representatives.

## Evidence and remaining decision

[Order.lean](Order.lean) proves exchange, the support equality for sums and the upper-bound arithmetic including the final reserve. At Lean 4.19, trust zero and warnings as errors, the reports use only `propext`, `Classical.choice` and `Quot.sound`. [order.py](order.py) checks the multiplicity maximum for all sizes 28 through 300, the lower family with exact frequencies for 7 through 15 labels and all star subsets for 4 through 7 labels. Use [the reproduction commands](contacts.md#evidence-and-scope) with these filenames. The geometric and labeling arguments and the appearance of every subset as a vertex are hand proofs.

[The earlier signed permutahedron test](incidence.md#a-control-separating-pairs-from-larger-groups) concerns dimension after identifications. [DENSE](../om-dense-triples/projection.md#5-the-missing-cost-on-this-projection) already retained a strict edge order on a matching neighborhood. Here (1)–(2) address all legal laws, and (3) is an upper bound as well as a witness. The lift uses the comparator size premise and [the same literature limitations](incidence.md#evidence-and-gap). Priority is open.

These changes of optimizer are genuine and inexpensive. They do not settle the incidence question. In particular (3) is cubic and cannot serve as a counterexample to the proposed uniform implication. The unresolved step is to force sufficiently many contacts for arbitrary further projected comparisons after a common order is fixed.
