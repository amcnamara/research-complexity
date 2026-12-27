# Forcing movement after recovery on the same selected negative

**LAYOUT · candidate for [reuse](../../../../../../OBLIGATIONS.md).** Yes, with a new selection. Keep the exact planted YES marginal. Both executions retain the unconditional movement bound from the common zero half, with the stated exceptional probability. **On every seed** the same NO also forces $`\Omega_{\mathcal M}(ZQ)`$ further moves whenever it reaches the [tagged marker layout](https://github.com/amcnamara/research-complexity/blob/cb1f05a645d0f8c70f54a65a6ac82886f7181211/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-witness/tags.md) with sufficiently few literal pins. This includes arbitrarily expensive reads. Since $`Q=\Theta(\sqrt Z)`$, this exceeds the requested $`\Omega_{\mathcal M}(ZL)`$ scale.

## Precise statement

Use the [sprint machine](../../../../SPRINT.md#target-and-failure-tests) and [exact field source](pool.md#marginal-and-protected-work). Fix rational $`0\lt\mu\lt1/8`$ and take sufficiently large $n$, with binary logs and

```math
\begin{aligned}
N&=2^n,\quad B=N/2,\quad S=\lfloor N^\mu\rfloor,\quad L=\lceil\log S\rceil,\quad Z=SL,\\[0pt]
Q&=2^{\lfloor(\log Z)/2\rfloor-8},\quad T=Q^2,\quad t=\lfloor Q/\sqrt n\rfloor,\quad H=Q\lfloor Q/t\rfloor .
\end{aligned}
```

For a uniform draw of the original $T$ bits, [one law](law.md) gives a genuine opposite-label pair at distance at most $33Z$ in the suffix, under both free and paid constants. It is fixed before the individual machine. The selection can be deterministic and need not be efficient. Fix a full-domain deterministic exact decider and its recovery convention before drawing the seed. Work starts from blank on a single two-way work tape, with one head and a separate pausable forward input in increasing binary order. There is no length signal, clock, advice or reset. Include every step through halt. All the lower bounds here count unit work displacements.

* Except on original seed mass $`2^{-\Omega(H)}`$, **each** execution costs $`\Omega_{\mathcal M}(B\sqrt S)`$ from its common configuration immediately after the zero half. The [linear-read changed-site conclusion](pool.md#marginal-and-protected-work) also survives. Constants can depend on the fixed source exponent and the fixed accuracy below.
* At actual arrival on the permanent marker consider **all** lists of at most $`\lceil33Z/Q\rceil`$ distinct suffix chunks containing the changed chunks. Unchanged rows may be included. Use any realized profile of mask weights on that list. The comparison slice varies all arrangements at those weights, keeping the base and omitted positions fixed. It includes positives.
* Allow disjoint consecutive strips holding these rows in either direction with arbitrary gaps, order and position-dependent symbol pairs. With at most $`\lfloor Z/4096\rfloor`$ actual mask literals pinned, every agreeing comparison must reach the target's state, placement relative to the head, orientations and codes applied to its own bits. The initial exterior symbols on cells scanned later by the target must agree. A code fixed throughout the profile suffices with those other conditions. Even a target-specific interpretation is allowed if it holds throughout the promised comparisons.
* Under that condition the NO pays $`\Omega_{\mathcal M}(ZQ)`$ **from arrival to rejection**, with any finite number of copies. With a fixed cap $a$ per row, at least $Z/1024$ distinct physical edges each have $`\Omega_{\mathcal M,a}(Q)`$ later crossings. These assertions also hold at one specified later recovery per input for every fixed uniform convention in [the enumeration](law.md#order-of-choices).

These are movement and hence time bounds. They do not count edits. All prior preparation is charged. The negative's earlier read and later crossings are disjoint, so a read already costing the full first bound pays the later bill in addition. The bound **from the zero-half cut** can itself count those later moves. Use the larger overlapping charge in that case. The two executions are billed separately. A guessed path has no requirement to realize the same comparisons or to follow the forced rejecting continuation.

## Why selection works

1. [Retune the density records](pool.md#retune-the-two-losses-separately) by fixed constants. On good seeds a single product on $`32Z\le M\le33Z`$ positions has log size at least $M-Z/512$ while preserving the earlier work on both runs. Keep all seeds. For the fallback use the whole cube on the first $M$ suffix positions and apply the same later exclusions.
2. [Count quick negative words](trace.md) in that **same** cube, including every eligible profile and placement. Fewer than $`2^{M-Z/32}`$ escape per test. A large common class of short visit lists would force rejection of an entire product of block projections. [Two extreme runs](edges.md) give a common description of the scanned tape at a single cut even without fixing the placements in advance.
3. [Synthesize a positive in the product](pieces.md). Arbitrary allowed sets inside blocks of width $w=Q/4096$ are possible. Total deficit $`\Delta=\sum_b(w-\log\lvert A_b\rvert)\le Z/5`$ suffices. The circuit pays for each selected piece by a gain in conditional density. Shared templates in aligned windows permit long pieces without a separate large list at every start. The resulting rejected YES contradicts exactness.
4. [Subtract the absolute counts](law.md#remove-words-by-absolute-counts) for all included machines and tests and the whole YES catalogue before selecting. This step requires no uniformity of the selected profile. There is no implication for the old first qualifying negative.

## How much extra data can survive?

| At the cut | Guarantee on the same selected NO |
|---|---|
| [One cut and local computation](local.md) | Each site may hold an arbitrary function of its cyclic row neighborhood of radius $`\lfloor Q/2^{28}\rfloor`$. Both single-cut assertions survive. Fix the two ends of each block once across all copies. |
| [Multiple actual cuts](trace.md#what-counts-as-an-eligible-cut) | Up to $`2^{Z/4096}`$ configurations per input under one menu rule, at most $`Q/n^2`$ copies per row. Each comparison uses one entire configuration. [Sampling 65 comparison words](anchors.md) pays for varying indices. The later bound remains $`\Omega_{\mathcal M}(ZQ)`$. |
| [Additional summary](limits.md#summaries-that-preserve-the-product-argument) | In that menu test permit $`2^{Z/64}`$ predeclared products per shift to certify stability. This covers $`\lfloor Q/2^{24}\rfloor`$ fixed binary linear measurements, or a deterministic transcript with the indicated bit budget. |
| [One cut rule per product label](rates.md) | For fixed $`0\lt\varepsilon\lt1/4`$ chosen before the law, with sufficiently few pins, $`Z-T-\varepsilon Z`$ label bits still force $`\Omega_{\mathcal M,\varepsilon}(ZL^2)`$ later moves. With costly preparation $`Z-T+O_\mu(S)`$ bits suffice on typical seeds for an $O(Z)$ final comparison on every NO. This leading price concerns shared rules. |
| [Unrestricted selector or summary](limits.md#one-unconstrained-bit-can-defeat-the-assertion) | One precomputed verdict bit, even selecting between two fixed encodings, can eliminate the later charge. Its computation was paid earlier. |

The arrival result is simultaneous over interpretations. For very late cuts distinguish listed conventions from externally chosen [unbounded comparison times](limits.md#the-boundary-for-arbitrary-late-conventions). A deterministic assignment can be singled out by an unlisted rule with more than the allowed exceptional mass. [Randomizing among survivors](law.md#what-if-the-cut-rule-is-not-listed) gives a conditional tail for any one further fixed rule.

**First missing implication.** The [normalized recovery](https://github.com/amcnamara/research-complexity/blob/cb1f05a645d0f8c70f54a65a6ac82886f7181211/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-witness/recovery.md) realizes such a cut at the old read scale. A general machine could prepare nonlocal data or use a different ordering. The next useful test is whether an inexpensive read can compute a rejection certificate escaping the product bounds on this same pool, including the cost of selecting it. Since $`ZQ=o(B)`$, the later charge alone gives no larger unconditional exponent or class separation.

## Dependencies, comparisons and status

The [assigned density argument](https://github.com/amcnamara/research-complexity/blob/88b02dc751164c35f1865fda3d3afd40f1f328b7/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-density/density.md) and its [reviewed version](https://github.com/amcnamara/research-complexity/blob/e9efbae3f45845c6f8d7b61633a777e0dafa87e2/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-density/density.md) have identical Git blob `ae79b6b407df62fca0f1d7af60f1046824eaddcb`. The [independent review](https://github.com/amcnamara/research-complexity/blob/a0259ba59ffe8203729249173c44ef17bbaebc62/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-check-density/review.md) confirms the two inherited assertions. The retuning, product synthesis, counts and combined law here remain candidates for independent review.

The [four-reader obstruction](https://github.com/amcnamara/research-complexity/blob/e9e397f574b6a8619ce056768e677591fc1ca4a2/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-coupled/readers.md#quantifiers-and-costs) requires matching advance tiles and marker reports through a fixed fraction of $BQ$ moves. Here a read can stop being matched already at order $`Bt=\Theta_\mu(B\sqrt S)=o(BQ)`$. After expensive reads the tag argument counts failures on the negative alone. Its visit records compare different potential negatives, without requiring marker agreement with the planted YES.

[Hennie, Theorem 1](https://www.eecs.tufts.edu/~aloupis/comp260/lectures/hennie-1965.pdf#page=6) gives crossing-sequence replacement. [Thistlethwaite](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L97-L143) and [Khanukov](https://github.com/khanukov/mcsp-adaptive-splicing/blob/c98b0f6e4bee36ea14909ed381137e19aa0bcef6/paper.tex#L83-L130) use local records on MCSP computations. Here rejecting visits in all copies must allow a simultaneous mixture with a small circuit. The [STACS 2021 comparison, Theorem 1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol187-stacs2021/LIPIcs.STACS.2021.23/LIPIcs.STACS.2021.23.pdf#page=3) concerns total time. The present localization assumes the stated structure at the cut.

[Linial, Luby, Saks and Zuckerman](https://www.cs.utexas.edu/~diz/pubs/llsz.pdf#page=1) and [Bhaskara, Desai and Srinivasan, Theorem 1.1 and reference 15](https://theoryofcomputing.org/articles/v009a013/v009a013.pdf#page=3) study explicit hitting sets. The resource here is the gate cost of one member of a given product after XOR with the planting. [Chashkin, Theorem 5.1, p. 180](https://keldysh.ru/papers/2024/mvk/mvk2024_152.pdf#page=30) treats partial specifications. Here each block can impose correlations among all its bits.

I checked the program and historical indexes and the partial academic graph for product hitting, partial synthesis, crossing and splicing. The S2AG CS v2 snapshot of 2026-11-10 covers citing years from 2020, with July 2026 Crossref mapping and arXiv data through December 25. Citing and reference counts were 10 and 0 for the Linial et al. conference record, 1 and 0 for Bhaskara et al., 31 and 0 for Hennie and 0 and 4 for Chashkin. The Linial et al. journal identifier was unresolved locally. The Russian comparison uses indexed excerpts. Coverage is incomplete and priority remains open.

## Checks to reproduce

[Prefix.lean](Prefix.lean), [Anchors.lean](Anchors.lean) and [Span.lean](Span.lean) check eight lemmas on prefix volume, sampling, symbol agreement, spans and averaging. [formal.py](formal.py) verifies dependency revisions and runs Lean 4.19.0 at trust zero with warnings as errors. Reported axioms are subsets of `propext`, `Classical.choice` and `Quot.sound`. The [density](pool.md#dependency-checks) and [path](trace.md#replay-and-its-scope) sections give pinned dependency checks. The finite tests cover prefix choice, code mismatch, replays, label counts and boundary data. Machine interpretation, gate accounting, asymptotics and selection are hand proofs.

```sh
d=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pool
for check in pieces menus rates seams formal; do
  python3 -B "$d/$check.py" || exit 1
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
