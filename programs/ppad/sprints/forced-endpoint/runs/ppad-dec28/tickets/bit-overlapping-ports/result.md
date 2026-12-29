# How many terminal layouts survive half inspection?

**Yes for the count in the alternative obligation.** For either fixed proposed side there are synthetic four-port boards for which every adaptive inspection of $`p\le q=\lfloor N/2\rfloor`$ combined printed bits and vertex labels leaves a transcript with at least

```math
 \boxed{\frac{49}{100}N-\frac p2}
```

bits of distinct remaining port assignments, for all sufficiently large sizes in the family. This is a lower bound on the **binary logarithm of the number of different assignments**. It holds even counting just the sets of charged boxes. It also holds if the observer learns the supplied face for free. The physical bits which position the terminals position the turns as well.

The bounds below concern the same printed family. All logarithms are binary.

| Quantity on this family | Bound |
|---|---|
| Minimum over inspections of the maximum remaining log count at depth $`p\le q`$ | $`H-p/2+O(n)`$, with $`H=\log((m!)^{ak})`$ and $`n=\Theta(N/\log N)`$ |
| Boxes needed to hit every charged set at a fixed side with the neutral supply, with zero probes | Exactly $`P^2`$, where $`\log P=\log R-O(\log N)`$ |
| Sum of guess length and probes to name one charged box, with dimensions public and that supply | $`2\log R`$ up to an additive $`O(\log N)`$ |
| Guessed bits to verify the side at half inspection | Zero, using an actual perimeter audit. Sound on every promised board, complete on this family |

Thus the [earlier necessary count](https://github.com/amcnamara/research-complexity/blob/736660f28172d48deabb3f76dd17027d1d4e1188/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-majority-inspection/result.md#necessary-conditions-for-a-different-lower-bound) can hold with room to spare while a short inspection already finds a witness shared by all survivors at each of its leaves. The question of a two-offset **bit certificate lower bound** for a different family at half inspection is open.

## Construction and promises

Follow [the geometry and gate list](layout.md). With $j$ a sufficiently large power of two and $`n=2^j`$, the side is $`S=36`$, the board has $`2t`$ by $t$ boxes for $`t=2^n`$, the coverage radius is $`R=2^{j^2}`$ and $`N=\Theta(nj)`$ includes the supplied arbitrary full triangle. The sign of a full face is positive for counterclockwise cyclic order $`012`$ and negative otherwise. Nonzero box charges agree in each literal half. The signed right total $d$ determines the bit $`[d\gt0]`$ by cancellation. With $`J=t/(2R)`$ there are $`2J+3`$ full triangles. All terminals vote for the side, and the two neutral-box faces have opposite votes. Both are counted. The resulting relative margin $`1-2/(2J+3)`$ keeps the [previous schedules](https://github.com/amcnamara/research-complexity/blob/978f4a6ddf2aaa46af8fd77123f4bc69d53ab96d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-offset-fraction/layout.md#what-stays-public-and-what-varies). The signed box promise permits this dissent. Mixed endpoint instances in the original problem continue to have free answers.

In $L$ rows a table $f$ selects one of $`P=m^k`$ slots per row. Each active slot places two opposite terminals across the seam, joined by a path with two bends. Repeated groups use the same slots. Two common offsets move the endpoints and turns, including the incoming path. With the offsets fixed, distinct tables give distinct **physical terminal sets**, even keeping just the first group. A vertex query uses at most one test of membership in the graph of $f$.

Each band at each step has two printed permutations of $m$ symbols. An AND gate at a state reads a state in the same band of the previous step specified by one index and the equality indicator specified by its other index. The two permutation arrays are the only large variable parts of the print. Knowing either array and the resulting table recovers the other. This reversibility is the reason a preliminary inspection cannot usually remove one bit of table uncertainty for each printed bit it reads.

## Lower bound at each budget

Fix the offsets and the side, and give them to the observer. Use the notation of [the inspection lemma](inspection.md#adaptive-reads-of-both-kinds). The two arrays vary independently over $`U=(m!)^{ak}`$ choices each. Every printed read outside the supplied address is constant or a bit from just one array. The entire history of vertex answers can be replayed from the direct replies by also recording, for each of the $L$ rows, the first time a membership test succeeds, or zero. This costs at most $`L\log(p+1)`$ bits of counting loss, even for label reads selected adaptively after inspecting indices. No table is drawn at random by the verifier.

Let the list at each transcript comprise the distinct tables consistent with it. The logarithm of the largest list is at least

```math
 H-\lfloor p/2\rfloor-1-L\log(p+1),\qquad H=\log U,             \qquad (1)
```

when the same face of the neutral pair is supplied. Indeed, in each run the less inspected array contributed at most $`\lfloor p/2\rfloor`$ direct bits. The entire other array, those replies, the membership record, the rank of the table in the list and a bit identifying which array was read less suffice to reconstruct the printed pair. This encodes $`U^2`$ inputs. The [replay proof](inspection.md) allows an arbitrary adaptive inspection tree.

**Supply quantifiers.** The same conclusion with a small loss holds for more general supplies.

* For **each fixed eligible face address** on this side, fix offsets compatible with that address. The inlet and neutral pair do not constrain $f$. An ordinary terminal address can be retained by fixing one row word. Each letter of that row is uniform under independent uniform second permutations, for every fixed first array. Hence at least $`U^2/P`$ pairs remain and the loss in (1) is at most $`\log P`$.
* For **any rule choosing one eligible face per print**, use the full $`I+1`$ bits of its address as extra replay information. This costs at most $`I+1=2n+14`$ in (1). It also covers a tree getting the face before its first paid read. If it pays instead, we can only strengthen it by giving this information freely.

An actual inspection may mix headers, wire fields, the supply and labels in any order, with no restriction on local computation. The proof even permits arbitrary functions of one permutation array for a bit read. For a fixed tree through depth $q$, [the subset estimate](inspection.md#adaptive-reads-of-both-kinds) gives a **single path** satisfying all prefix bounds with only $`\lceil\log(q+1)\rceil+1`$ additional loss. Under uniform pairs, for a fixed supply rule, at least half have this property. For randomized inspection one may fix any tape in advance. No randomization assumption is needed in the deterministic assertion.

## Comparison of sizes

Use $`s=\log j`$, $`e=j-2s`$, $`m=2^e`$, $`a=2^{32}j`$, $`k=j+2s-1`$ and $`L=am`$. Since $`m(e-2)\le\log(m!)\le me`$,

```math
 kL(e-2)\le H\le kLe .
```

The [wire and header accounting](layout.md#gate-and-header-accounting) gives $`kL\le g\le kL+2^{22}n`$ gates, $`\lambda=j+O(1)`$ bits per wire index and $`N=2g j+O(n)`$. Thus

```math
 \liminf_{s\to\infty}\frac{H}{N}
 \ \ge\ \frac{2^{32}}{2(2^{32}+2^{22})}
 \ \gt\ \frac{49}{100}.
```

All the losses beyond $`p/2`$ total $`O(n)`$ uniformly through $q$, since $`L=2^{32}n/j`$ and $`\log N=j+O(\log j)`$. This proves the claimed lower bound. For $`p\le q-4-4S`$, subtracting the requested threshold without its logarithmic allowance leaves at least

```math
 \frac{49}{100}N-\frac q2+2+2S-2\log R
 \ \ge\ \frac{24}{100}N+2+2S-2j^2 .
```

This is positive and linear in $N$ eventually, while $`\log R/\log N\to\infty`$.

**Matching inspection to lower order.** Read both low index fields of every gate in the first $`\lfloor p/(2me)\rfloor`$ complete step and band pairs in step order. The positions are public at each family size. Here $`q\lt2kLe`$ eventually by the same budget bounds. These reads fix the corresponding columns of the table. The [complete-pair calculation](inspection.md#cost-of-reading-complete-permutation-pairs) leaves log count at most $`H-p/2+me+2kL`$ for the tables. If the offsets are unknown, add at most $`2\log P`$ for all ways of turning the table into port assignments. Varying the supply adds no ports. This proves the upper estimate in the table. Even charging $`O(n)`$ for reading the header first changes only the error term, using the initial count when the budget is smaller.

## What the count misses

Even **before** inspection this example has no common charged box on a side with the neutral face supplied. The [shift argument](lists.md#a-box-determines-both-offsets) shows that varying the two offsets while freezing the permutations gives $`P^2`$ pairwise disjoint sets of charged boxes. Moreover a word of length $w$ and at most $p$ probes per word to name a list of $C$ boxes, some word hitting the charged set on each input, must satisfy

```math
 2^w(p+1)2^p C\ge P^2 .
```

The [three-label analysis](lists.md#a-bound-with-adaptive-reads) is needed here. Yet one can read the actual offsets and audit a single box in $`A+2\log P+4S`$ combined probes, where $A$ charges geometry and supply. The [zero-word test](lists.md#what-can-be-accepted) is sound on all promised inputs and complete on this family at that cost. The hypothetical decisions on mixed inputs play no role. Neither the count nor the witness result rules out unrestricted polynomial time. The [previous small-fraction lower bound](https://github.com/amcnamara/research-complexity/blob/978f4a6ddf2aaa46af8fd77123f4bc69d53ab96d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-offset-fraction/result.md) for a different family is unaffected.

**Next decision.** Can one construct a family and a constant $c$ such that every preliminary tree of $`q-4S`$ combined probes leaves a transcript on a fixed side requiring at least $`R^2/N^c`$ boxes to meet every surviving charged set? Here the offsets defeat that requirement. In general, if some such tree has maximum hitting list size $B$, a word of $`\lceil\log B\rceil`$ bits indexes a box and the last $`4S`$ probes authenticate it. A superpolynomial saving in $B$ relative to $`R^2`$ would defeat a lower bound within $`O(\log N)`$ on that family. This asks about a necessary obstruction to one shared preliminary tree. Even that obstruction would leave open distinct trees chosen by different words and tests which never identify a charged box.

## Exposure, sources and scope of verification

I wrote [the preceding count condition](https://github.com/amcnamara/research-complexity/blob/736660f28172d48deabb3f76dd17027d1d4e1188/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-majority-inspection/result.md#necessary-conditions-for-a-different-lower-bound) and [the control and turn construction](https://github.com/amcnamara/research-complexity/blob/978f4a6ddf2aaa46af8fd77123f4bc69d53ab96d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-offset-fraction/storage.md). Before comparison I predicted the count could survive through overlapping index data and uncertain ordering. The first attempted objection was reading all the meaningful index bits, allowing for permutations of an unchanged computation. In the construction above each block is a complete description of the table **given the other block**, and the two blocks together contain $`2kLe\gt q`$ variable positions. The argument counts different physical placements after quotienting out all descriptions of a given table. The new candidate is this costed realization and its matching inspection estimate. It does not claim priority for the counting methods.

* [Rao and Yehudayoff, draft, proof of Theorem 1.7](https://yehudayoff.net.technion.ac.il/files/2016/03/book.pdf#page=19) give the ordinary transcript partition. Compare [the 2020 book](https://doi.org/10.1017/9781108671644). [Bhaskar, v4, 9 April 2020, Theorem 4.1](https://arxiv.org/pdf/1702.03956v4#page=5) and [Walker, v2, 21 May 2022, Corollary 1.10](https://arxiv.org/pdf/2203.12211v2#page=3) bound the number of binary paths under a dimension assumption. We count first successful queries jointly with one private answer stream, allowing interleaving. The [direct argument](inspection.md#adaptive-reads-of-both-kinds) assumes no dimension theorem.
* [Garg and Radhakrishnan, v1, 8 April 2015, opening problem](https://arxiv.org/pdf/1504.02035v1#page=1) and [SODA 2015](https://doi.org/10.1137/1.9781611973730.53) concern storage for answering membership by probing bits. Here a label probe itself can supply membership information while printed bits can be read separately.
* [Kontogiannis, Panageas, Pollatos and Yan, v3, 26 October 2026, Section 4, Theorem 4.2](https://arxiv.org/pdf/2609.23879v3#page=19) and [Lemma 4.5](https://arxiv.org/pdf/2609.23879v3#page=28) are prior for the broad signed correspondence. We use the direct discrete port computation. No withdrawn analytic degree claim is used.

**Search limits.** I checked program and history matches, semantic searches for adaptive probes, permutation and rectangle arguments and sparse membership, primary statements and the [offline academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph). The graph used arXiv 316 with changes through 25 December 2026, July Crossref links and S2AG computer science from 10 November 2026 with citing years from 2020. In both directions the book DOI gave 101 S2AG references and 62 citing papers. A separate similar title had nine and 140, with uncertain edition matching. Under preprint and publication identifiers Bhaskar had zero and ten and Garg and Radhakrishnan had zero and nine respectively. Walker had no linked corpus ID and one mined Crossref citation. No S2AG links were returned for the signed correspondence preprint. Coverage and identifier gaps leave external priority open.

**Checks.** [Inspection.lean](Inspection.lean) verifies six statements about permutation recovery, one step, replay and the finite count with supplied ranks. [Lists.lean](Lists.lean) verifies four about the observation tree and coverage. Axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. The [layer tests](inspection.md#comparison-and-verification), [physical print and size controls](layout.md#physical-and-binary-checks) and [shift tests](lists.md#checks) record their finite scope separately. The geometry, interface with the formal counts, supply argument and asymptotic inequalities are hand proofs. Independent review is pending.

```sh
sh programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlapping-ports/check.sh
```
