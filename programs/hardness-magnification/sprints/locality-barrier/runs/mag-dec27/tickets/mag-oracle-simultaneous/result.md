# Simultaneous decision at the square threshold

**ORACLE · [locality](../../../../../../OBLIGATIONS.md) · candidate.** A positive fraction of positions with at most four distinct readers is impossible. The question for every constant remains open. The proof also excludes any constant number of layers of bounded finite-group sums with one additional arbitrary bounded-width group per position, all simultaneous. The first remaining regular case has a specific restriction on its nonlinear inputs.

Use $`N=2^n`$, $`s=n^2`$, $`B=\Theta(n^4\log n)`$, $`L=N/B`$. A table belongs to $Y$ when its address function has size at most $s$ in binary AND and OR, unary NOT and constants at unit cost, with free inputs, fanout and output choice. All readers are fixed Boolean functions of at most $B$ raw pins. Any decoder sees only the answer string. All inputs require exact decision. There is no list of projections.

| Evidence | Conclusion |
|---|---|
| [Three readers, including high girth](four.md) | Exact threshold extension transfers sparse changes at one projected background. Both a pair of short cycles and a large affine fiber present obstructions. |
| [Four readers](five.md) | For $`Q=O(L)`$, raw pins $`W\ge(5-o(1))N`$ and calls $`Q\ge(5-o(1))L`$. Two erased occurrences can leave two endpoints. The remaining case uses disjoint local affine spaces at a shared positive. |
| [Any fixed budget](overlap.md) | On sparse activations, almost every active position must be exceptional at two or more groups beyond bounded abelian sums, in the expectation sense of (15). At regular degree five with uniform pair multiplicity $`o(B)`$, typically two exceptional and three additive occurrences are necessary. |
| [Overlap control](overlap.md#a-control-for-overlapping-affine-spaces) | At $`5N`$ pins two intersecting families of residue tests obstruct the naive flat argument. One extra parity per input gives separation through distance $`N^{1/4}`$. The zero fiber is still exponential. |

## Direct control for degree three

Here the parity comparison can retain **both** local separation and distinct labels for all positives using just three occurrences per input. This also tests the case with no small excess in the incidence pattern. The [SYNTH transfer](../mag-synth-sparse/transfer.md#nearby-pairs) uses balanced partitions and a further sample before compression. Use independent bin assignments instead. Reserve $`c=O(n)`$ pins per reader for optional tags. For each of three layers let $`m=\lceil(1+1/n)N/(B-c)\rceil`$. Independently send every raw position to a uniform bin in each layer. Read all bin parities. The probability any load exceeds $`B-c`$ is at most $`3m\exp(-\Omega(B/n^2))=o(1)`$ by the binomial tail.

For a fixed nonempty difference of weight $j$ let $`p_j`$ denote the probability one layer misses it. For odd $j$ this is zero. For even $j$ pair the differing positions inside bins to obtain $`p_j\le(j/m)^{j/2}`$. The union bound for $`1\le j\le R=\lfloor N^{1/4}\rfloor`$ over all supports in three layers is at most
```math
 \sum_{j=1}^{R}
 \left(\frac{eN\sqrt j}{m^{3/2}}\right)^j=o(1).
```
Every such nonempty set thus has at least as many incident readers as positions, since otherwise its parity columns are dependent. For far pairs take independent uniform signs $`\sigma_i`$. Averaging products of the signs assigned to the differing positions gives
```math
 p_j=\mathbb E\left(m^{-1}\sum_{i=1}^m\sigma_i\right)^j .
```
Indeed, sign averaging kills every outcome with a bin of odd occupancy. Even moments decrease with the exponent. Thus for $`j\gt R`$, putting $`r=2\lfloor R/2\rfloor`$, even one layer misses with probability at most $`(r/m)^{r/2}`$. This pays for a union bound over $`|Y|^2=2^{O(n^2\log n)}`$ positive pairs. Fix successful choices. The resulting $`3m=(3+o(1))L`$ one-bit queries use $`3N`$ raw pins. Every fiber has at least $`2^{N-3m}`$ words. Thus every positive shares its answers with negatives, regardless of the decoder. The obstruction for degree three in [the first proof](four.md) genuinely needs more than ruling out small changes.

## Counting an implementation of the decoder

For any simultaneous tuple $F$ with $`q=\Theta(L)`$ answers, exactness with a free decoder is equivalent to $`F^{-1}(F(Y))=Y`$. If this holds, checking membership in the sparse set $`F(Y)`$ suffices. If it fails, that check accepts the whole enlarged preimage. It cannot repair either control above.

There is a separate **conditional conversion** to a circuit consisting of one-bit queries and two constants. Pad the answer string with zeros to $`M=2^{\lceil\log q\rceil}`$ and put $`n'=\log M=n-O(\log n)`$. The padded positive images have log size $`O((n')^2\log n')`$. Apply [SYNTH's sparse decision construction](../mag-synth-sparse/transfer.md#model-and-return) at length $M$, with arity $`B=\Theta((n')^4\log n')`$. Beyond the raw readers it uses
```math
 O(M/B)=o(L)\text{ calls},\qquad O(M)=o(N)\text{ pins},\qquad
 (2+o(1))\,n/\log B\text{ additional query depth}.
```
Those calls operate only on answers and their descendants. They may be nested. The original simultaneous raw layer has depth one. For a single language for the entire family reserve $`O(n)`$ pins per raw reader to encode size, kind and index, and use the remaining arity for data. The total tag cost at $`O(L)`$ readers is $`o(N)`$. An arbitrary proposed tuple already using all $B$ data pins can instead be converted with arity $`B+O(n)`$ under this tagging argument. The lower bound allows even separate arbitrary functions at full arity.

The [three-pin feedback construction at 062e28b93](../../reports/2026-12-27-100944-lists.md) has $`Q\le(3+o(1))L`$, $`W\le(3+o(1))N`$, arity $B$ and $`J\le(2+o(1))n/\log B`$ query depth inclusive of decoding. Its last block comparisons use a common name computed from earlier answers. That step changes the raw functions tested in (7) and (11). Similarly the [audit at d10a96494](../mag-synth-sparse/audit.md) distinguishes parallel calls on linear-size ordinary preprocessing from simultaneous functions of raw bits alone. [Chen, Jin and Williams, Theorem III.4, Algorithms 1 and 2](https://conferences.computer.org/focs/2019/pdfs/FOCS2019-7pBwCpNH4Mz2L4MJWVl6Xp/5ScL7GgiEnHPjewpfISl0N/B38JapkkBgqolhJJCWLrC.pdf#page=8) compute an identifier before the block checks. [Chen et al., v1, Definition 11](https://arxiv.org/pdf/1911.08297v1#page=13) count query number, fan-in and calls along paths in an ambient circuit class. None of the pin bounds here charges ordinary operations inside an arbitrary query or supplies an unrestricted circuit lower bound.

## Source comparison and scope

This is an internal candidate with priority and independent review open. The exact-cost extension is due to [MERGE at 11fba9bad](../mag-merge-feedback/feedback.md#an-exact-size-witness-with-one-unused-input). The supervisor's [three-reading control at 0e637d59a](../../reports/2026-12-27-103944-readers.md) also treats limited feedback and uses activation and excess subgraphs. The [menu comparison at 6f9d68e7a](../../reports/2026-12-27-105444-menu.md) follows the first proof here. The degree-four step adds the comparison for adjacent identical colors and the disjoint affine spaces on one locally random positive. The finite-group extension uses [van Emde Boas and Kruyswijk, Theorem 7.1](https://ir.cwi.nl/pub/7217/7217D.pdf#page=23). The group theorem concerns zero-sum subsequences. The input selection, disjoint switches and application to sparse fibers are separate deductions.

For the short-cycle argument compare the properly colored graph in [Kim, Lee, Liu and Tran, Theorem 1.1 and Section 2](https://arxiv.org/pdf/2211.03291#page=2) and the weighted color lists in [the 2026 generalization, Theorem 1.1](https://arxiv.org/pdf/2611.05034#page=2). In (5) a forbidden list at one vertex applies to every step, and in (10) repeats on neighboring edges are explicitly allowed. The proof gives its own length and multiplicity estimates. For the earlier small-distance detector I used [SYNTH's source comparison](../mag-synth-sparse/checks.md). [TR21-125](https://eccc.weizmann.ac.il/report/2021/125/download/#page=22) and its revision were unavailable directly in this check. Both probabilistic detector calculations here are given from first principles.

The program history search used simultaneous sparse decision, fixed Boolean readers and incident pins. The local scholar search used rainbow cycle and citation and reference lookups for arXiv 2211.03291 and DOI 10.1007/s00493-024-00101-7. These resolve to the same work in the partial S2AG CS snapshot of 2026-11-10 with selected arXiv metadata through 2026-12-25 and Crossref links through 2026-07. Online source checks supplemented this for depth-two gates, cycle bounds, sparse decisions and the finite-group theorem. The index lacks comprehensive coverage of combinatorics, books and recent work.

**Next decision.** For regular degree five with rare pair intersections, test two overlapping arbitrary output families plus three additive occurrences on the sampled cube. A further result must handle the shared positions after (15), or furnish a functioning exact decoder. The modular graph control rules out assuming large compatible affine spaces from local ones alone. The existence of a simultaneous family with any fixed larger budget remains unresolved.

## Reproduction and checks

Run from the repository root.

```sh
ticket=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-oracle-simultaneous
python3 -B "$ticket/checks.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Simultaneous.lean")
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$ticket/Roles.lean")
node graph/github_math.cjs "$ticket"/*.md
node --test graph/test_markdown_math.cjs
```

[Finite checks](checks.py) use exact arithmetic. They verified 968 inclusion-exclusion patterns under a bounded-independence law, all 65,812 Boolean tables on one through four inputs for the additive decomposition, and weighted trace identities against 1,352 rooted closed walks on an irregular graph with two color roles. The total walk weight was $`46873/23328`$. On the complete bipartite graph with sides two and three, 142 of 262,144 parameterized binary affine maps preserved all residues, each with rank at most one as predicted. The remainder count passed 22 mixed cyclic examples. These checks test identities on small instances.

Lean 4.19.0 reported the following with `#print axioms`.

* [Simultaneous.lean](Simultaneous.lean) checks the binary cube count, the red reader comparison on the union of witnesses, the collision given excess and the deduction of two cycles from the list condition. `restrictRed`, `redFixed` and `colorSeparation` have no axioms. `excess`, `collide` and `twoCycles` use `propext`, `Classical.choice` and `Quot.sound`.
* [Roles.lean](Roles.lean) checks the adjacent and single-use comparisons given their incidence hypotheses, the separation of the two alternations, and consequences of commutation and maximality for zero-sum lists. `separate`, `adjacent` and `once` use `propext`. `sumColor` and `reorder` have no axioms. `remainder` uses `propext` and `Quot.sound`.

The circuit saturation argument, graph extraction, spectral estimates, local probability bounds, flat and group applications and complete decision implications remain hand proofs.
