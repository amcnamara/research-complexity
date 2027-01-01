# Common contacts after arbitrary lift redesign

GLUE · [slack](../../../../../../OBLIGATIONS.md) · author results at block review. **Open.** For every fixed $`K\gt0`$, does $`\mathrm{xc}(R)\le K N^2\log N`$ imply $`H(R)=\omega(N^2\log N)`$ uniformly? Neither the implication nor a counterexample for unrestricted labelings follows from the tests below. The strongest adverse control uses all laws for every bipartite pairing. The strongest surviving necessary conditions concern repeated identifications in the same lift.

## Exact price

Use the [fixed core and actual probabilities](contacts.md#applied-price-and-resource) of [the direct model](../../../../MODEL.md). The zero word wins throughout the original mixture family. After the restriction, each triple loses its monochromaticity indicator on test words. All vertices of the added body, including every loser, occur with their actual support deficits. For the joint width $b$,

```math
            5b\ge 2H(R),\qquad P(2r+3)\le B(n)\le V(C_n).
```

The [rectangle count](contacts.md#counting-patterns-with-row-dependent-masses) is sharp on the tested pattern submatrix, including arbitrary unrelated positive amplitudes. One common point suffices and a common vertex then works. No choice of row multipliers or bound on optimizer walls is assumed. The transfer is one-way. The separate equivalence of the two specified reading layouts is for one fixed order. No lower bound for $B$ is inherited from one for $V$.

The [first test](contacts.md#all-contacts-at-the-matching-face) gives exactly $`\binom m3`$ simultaneous patterns on the specified matching face of the earlier projection. The positive corner survives the four-atom changes. The [whole-polytope criterion](contacts.md#a-criterion-using-the-whole-polytope) explains why restricting to an anchor can miss other contacts.

## A failure of pairing tests

The [marked body](marked.md) costs $`N^2`$ inequalities for even $N$. For all $`(N/2)!`$ bipartite perfect matchings of fixed banks, and all labelings whose opposite pairs extend to one, at most $`O(N^2)`$ patterns can meet at a point. This includes ties away from the anchor, fractional lifted vertices and arbitrary repetitions of one-sided bits. It has cubic $H$ after one more identification. The [cyclic version](cyclic.md) keeps a higher-dimensional face and just one contact per point there, with the same eventual failure.

**Extension to arbitrary banks for a bounded number of pairs.** For each fixed integer $`j\ge1`$ and all large even $N$, a single $`O_j(N^2\log N)`$ lift keeps the same quadratic contact bound on **every** labeling whose opposite pairs form a matching of size at most $j$, without prescribing the bipartition. It still has cubic $H$.

To see this, fix $`m=\lfloor N/(16j)\rfloor`$ bits with $`8j`$ copies of each sign. Add any extra labels to one sign class. Every sign class has even size at least $`8j`$. Make a random bipartition by putting half of each class uniformly on the left and the rest on the right, independently by class. For a given matching of size at most $j$, prescribe opposite banks for the endpoints of each edge in either fixed orientation. At each of the at most $`2j`$ reveals, the conditional probability of the required side is at least $`1/4`$, even if all earlier placements used that side of the same class. The prescribed separation has probability at least $`4^{-2j}`$. With $`O_j(\log N)`$ independent bipartitions the probability of missing any matching is less than one by the union bound over at most $`(j+1)N^{2j}`$ matchings.

Take the Minkowski sum of the marked bodies for such a list, with the product lift. A fixed decomposition of any common winner wins separately for every law in every summand. Apply the marked bound to a separating summand. This proves the restricted conclusion.

For the original repeated labeling, take one generic positive law on all permanently nonmonochromatic triples, generic simultaneously for the finitely many summands. Throughout the entire winning face in any one summand, differences of left-bank entries have the form $`y_a+y_b`$ by the marked formula. They sum to zero on every tight triple. Any two left labels have the same $y$ by using the same disjoint opposite pair on the left as the other two labels. All values are then zero. For any right label $c$, take two of its opposite copies on the left, say $a,b$. Its two edge differences to these labels agree by comparing the tight triples with $c$ and any one further left label. Their sum is zero by the triple $`abc`$. Using one of these copies with $c$ and any further label now gives zero on all cross edges, and then on all right-bank edges. Thus each summand has a unique winning point. The same holds for their sum. Small steps toward all $`4\binom m3`$ patterns give the cubic claim. This is a negative-body control only.

## What a counterexample must sustain

For $`a,H(R)=O(N^2\log N)`$ with $a$ inequalities, write $M$ for feasible slack differences and $U$ for their kernel of projection to physical readings. The following tests allow free equations, arbitrary real lifts, unbounded fibers and unrestricted reuse.

* The [overlap](overlap.md) and [shared-index bounds](shared.md) force $`\Omega(N^2/\log N)`$ hidden dimensions and simultaneous reuse at many pairings. In particular $`\dim U=o(N^2/\log N)`$ at counting cost implies $`H(R)=\Omega(N^3/\log^6 N)`$. The [partial trace bound](trace.md) gives $`H(R)=\Omega(N^3/\log^9 N)`$ if instead the branchwidth of $U$ is $`o(N/\log^2 N)`$, even with arbitrary total kernel dimension.
* The [common cut test](common.md) locates both the $M$ and $U$ cut requirements on one set of indices carrying $`\Omega(N^2)`$ visible dimensions. Large connectivity by itself allows generic subspaces. The [three-face test](relations.md) excludes those, forcing $`\Omega(N)`$ equations already on $`O(N\log^2 N)`$ coordinates after one shared restriction.
* The [sequence bound](sequence.md) controls reuse of equations on one branch leaving any prescribed half of the labels for a fresh test. After [simple perturbation](basis.md#perturbation-and-the-quantifier-over-contacts), the remaining system has $`\Omega(N^2/(\log N\log\log N))`$ independent equations on supports of size $`O(N^{2/3}(\log N)^{10/3})`$ each. For the original system account separately for equations lost on the final active set. The proof uses [incremental incidences](incidence.md) and [successive smaller tests](local.md).
* The [disjoint-face bound](packing.md) forces at least $`2^{\Omega(N^{4/3}/(\log N)^{1/3})}`$ disjoint faces even in a [strict order with fixed singles](link.md). The recursive use of the pattern cap alone has a counting-order ceiling. Separately, [parity](parity.md), [weighted boxes](boxes.md) and [binary colors](colors.md) force $`\Omega(N^{7/2}/\sqrt{\log N})`$ distinct new price vertices in each balanced three-bank test. The [permutation control](order.md) shows why a price vertex cannot simply be counted as a paid inequality.

**First missing implication.** The equations forced on three alternative faces can survive as equations on slack coordinates that become irrelevant to later prices. The simultaneous cut tests give no lower bound on how much of that surviving space must constrain the next exposed faces. No additive charge beyond counting cost has been proved. In particular the separate conditional conclusions for joint factors in these notes do not supply that charge. Testing repeated identifications is essential even after all bipartite matching tests.

## Evidence

The pin for other work in this run is `3f3376a4f86bde944fa91a25a657cf7ba607685d`. The matching and signed-block arguments use [DENSE](../om-dense-triples/spaces.md), [SWITCH](../om-switch/intersections.md) and the [earlier partition proof](../om-check/review.md). The linked notes give the differences, primary sources, local citation coverage and verification boundaries. Priority and independent review are open.

[Banks.lean](Banks.lean) verifies the conditional quarter bound and the within-bank zero identities in the extension. [banks.py](banks.py) checks 25,920 conditional counts and exact rank on three through five bits with four copies per sign on the left. The probabilistic choice, summation of bodies and geometry are hand proofs. In total the directory contains 19 Python replays and 20 Lean files with 94 printed axiom checks. Run each by [the indicated commands](contacts.md#evidence-and-scope), substituting its filename. The Lean checks cover selected lemmas. They do not constitute a formal proof of the complete arguments.
