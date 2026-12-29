# Exact face recognition under local changes of names

**SYMMETRY · candidate for [structure](../../../../../../OBLIGATIONS.md), with implications for alternative.** The common half is always blue on the examples used for width. Restricting the computation to recognize a proposed full triangle can cost linearly many reread coordinates. The signed geometric correspondence by itself does not imply this cost.

## Answers by observation

Use an exact deterministic fixed sequence chosen with the full description, bounded forward and inverse row sizes $a,b$, polynomial zero padding and polynomial width. The unit of charge is a physical word coordinate, even for replicas, helper data and labels. Write $m$ for the vertex length of the family in the indicated row. The grid has side $`64\cdot2^m`$. Half means the high bit of the least horizontal coordinate. The sign is positive at sinks.

| Placement and data | Conclusion | Argument |
|---|---|---|
| Unary pair, centred full address with geometric selector only | Every allowed change requires $`\Omega_{a,b}(m)`$ distinct repeats. At identity the minimum total repeats are $`\lceil n/2\rceil+o(n)`$ for $n$ indices per shore. | [Centred placement and cost](center.md) |
| Same unary pair, original rim address in the specified significance order | Same leading identity cost. A change with both caps three permits constant width and zero repeats. Supplying a sign bit to the centred version likewise permits zero. | [Templates and scan](rim.md) |
| Original rim on this unary pair with input use charged | Sublinear distinct repeats require linear forward use of a single input in nonlinear rows, both caps at least three, and inverse maximum use $`\Omega_{a,b}(m^{1/(a-2)})`$. The orders are attained together. | [Masks and inverse supports](use.md) |
| Original rim on a new family of proposal locality six, even with exact sign and a neighbourhood | Every allowed change requires $`\Omega_{a,b}(m)`$ distinct repeats. Constant width and $`O(m)`$ repeats at identity. One family works for all fixed caps and polynomial radii. | [Batches and templates](pairs.md) |

A **polynomial side** changes the question. If the number of unit steps along the entire board side is polynomial in the size parameter used for width, there are only polynomially many candidate faces. With polynomially evaluable labels and polynomial-length words, list the actual accepted codes including all required data, padding and the given change of names. A prefix tree in any fixed order with one reject state has width at most the list size plus one. It reads each coordinate once, has polynomial print cost and rejects all other words. This also works for any polynomial bound on the number of full faces with nonuniform advice. A small window on an exponentially large board gives no such upper bound on the number of full faces across the board.

The succinct lower bounds grant the scan arbitrary instance knowledge before the proposed address arrives, including both directions of the change of names. During execution there is no free label oracle or promise of consistency. Error is zero. Every proposed word follows the same query sequence. The labeller is a polynomial-size **general circuit**. Even when the proposals are unary or six-local, no bounded row size of this circuit as a function of the address is assumed. A separator on the printed instance only has to choose one common half on the promise. No implication forces it to recognize an individual face or even process one proposed word.

## Predictions and revisions

I authored the earlier [overlap](https://github.com/amcnamara/research-complexity/blob/fb0fae733ce53be686e7822620146b7c4942fc58/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlapping-layers/obstruction.md), [padding](https://github.com/amcnamara/research-complexity/blob/fb0fae733ce53be686e7822620146b7c4942fc58/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-extra-labels/padding.md), [error](https://github.com/amcnamara/research-complexity/blob/fb0fae733ce53be686e7822620146b7c4942fc58/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-label-errors/phase.md) and [reread](https://github.com/amcnamara/research-complexity/blob/fb0fae733ce53be686e7822620146b7c4942fc58/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-label-rereads/rereads.md) arguments. I knew the signed boundary cancellation and the assignment's suggested replica and stencil tests. Before new comparisons I recorded a prediction of linear distinct repeats for succinct exact face codes, with a polynomial-side table as the control. The first proposed test used separated pairs of opposite signs and a constant tag slice. The stronger objective was a signed bijection. This is a continuation with prior exposure and has no independent review credit.

After reading the [signed grid construction](https://github.com/amcnamara/research-complexity/blob/fb0fae733ce53be686e7822620146b7c4942fc58/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simplex/geometry.md), I predicted the central filling, a cheap controlled change for the original rim and a separate high-use requirement. Rechecking raw anchors corrected an indexing error in the initial centre checkpoint. The actual pairing is $`A(u)\to B(u\oplus r)`$. This changes the prefix used to force the bottom entry to 001, while leaving the layer images, sign totals and centre bound intact. The raw direction comparison and all proposals are tested in [rim.py](rim.py). In particular, using the same 101 prefix indiscriminately would lose the intended first-shift guarantee.

For supplied stencils the initial plan checked every pair of opposite tests. That gives a quadratic flag field and loses linearity in the new vertex length. The replacement groups tests by index, allowing genuine additional answers. The key extra charge is one temporary opposite failure **per surviving batch**, together with the cost of dropping batches whose guards are exhausted. The final proof counts all answers allowed by this change.

## Comparison and priority

* [Chen and Deng, TR06-037, Definition 3, Lemma 3 and Section 5 through Theorem 1](https://eccc.weizmann.ac.il/report/2006/037/download/#page=7) already give an efficient decoding from any fully coloured triangle of their planar construction to a noninitial leaf. See the [conference record](https://doi.org/10.1007/11786986_43) and [journal record](https://doi.org/10.1016/j.tcs.2009.07.052). The locators refer to the report. [Goldberg, June 2015](https://arxiv.org/abs/1506.04882) studies the solution selected by a specified path.
* [Kontogiannis, Panageas, Pollatos and Yan, v3, Lemmas 4.3–4.5](https://arxiv.org/pdf/2609.23879v3#page=28) give one fully coloured triangle per sink and noncanonical source, and opposite determinant signs at the corresponding zeros. The internal signed grid record already has literal halves and signed decoding. The centre changes the location within a tile to remove direction information. The batched examples retain the original rim and change the input graphs.
* [Krause, RAIRO 1992, Lemma 4.3 and proof](https://www.numdam.org/item/ITA_1992__26_6_507_0.pdf#page=15) uses segment states to obtain rectangle covers for oblivious programs. [Jukna, TCS 2008](https://doi.org/10.1016/j.tcs.2008.09.012) gives linear replication thresholds on expander functions. See also the [author's book draft, Section 16.6](https://web.vu.lt/mif/s.jukna/boolean/bool-V7.pdf#page=468). The [earlier comparison](https://github.com/amcnamara/research-complexity/blob/fb0fae733ce53be686e7822620146b7c4942fc58/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-label-rereads/checks.md) discusses distinct retested variables and total repeats. Here the scale and lower bound must survive a two-way local change of a redundant **geometric** address. The claim on inverse use also needs the Boolean path argument. The grouped family needs the modified product bound because the two global layers no longer exhaust the accepted set.

I checked published program evidence at revision `fb0fae733ce53be686e7822620146b7c4942fc58`, Git history, scoped lexical and semantic matches, historical searches and the offline academic index. Search terms included Sperner, trichromatic triangle, endpoint signs, grid addressing, oblivious branching programs, repeated reads, replication and Boolean dependency graphs. The historical index reported staleness. The academic snapshot reports S2AG CS v2 dated 10 November 2026, arXiv 316 with changes through 25 December 2026, and July 2026 Crossref-to-arXiv links. I checked both citation directions under the report's two publication identifiers, the above arXiv numbers and their preprint DOIs, [Krause's conference identifier](https://doi.org/10.1007/BFb0029633) and Jukna's journal identifier. Links were sparse, especially for older records and the recent preprint. I used direct primary texts for the indicated statements. Other versions, related Boolean network results and citation coverage remain incomplete. No priority claim or external hardness assumption is needed.

## Replay and formal boundary

From the repository root run the following.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-face-reads
for f in tiles rim pairs; do python3 -B "$d/$f.py"; done
(
  cd lean
  for f in Patch Relay Pairs; do
    "$HOME/.elan/bin/lean" --trust=0 -j1 -t0 -DwarningAsError=true "../$d/$f.lean"
  done
)
for f in "$d"/*.md; do node graph/github_math.cjs "$f"; done
node --test graph/test_markdown_math.cjs
```

* [tiles.py](tiles.py) checked 27 allowed words and 534 ordered compatible seams for each filling. All eight positive colour planes agreed with the Lean masks.
* [rim.py](rim.py) checked all 262,144 payload and template combinations for the four forms at $`n=3`$, obtaining the same 11 addresses as the actual proposals and tiles. The 16-mask reduction agreed on all 65,536 payload pairs. The larger checks enumerate all proposal words through $`n=6`$, then all legal addresses and all single vertical payload flips there. The helper checks visited 2, 32 and 8,192 control words at depths zero, one and two, with a fixed test payload. High prefixes are separate fixed comparisons. The small graphs test the formulas and do not claim asymptotic girth.
* [pairs.py](pairs.py) checked a four-index graph with batches of size two. There were 16,384 choices of data and control fields, identifying all nonzero spare strings by their failed condition. For each choice it tested both values of each of 34 independent flags in the fixed-point equation. Of 90 passing data words, two passed on both shores everywhere and 60 required mixed batch choices. Of 275 touched tiles, 177 carried a full face. Their positions and signs agreed, with signed sum one. There were three templates on all 1,369 stencil sites at radius 18. The parity and discard checks covered 672 shore and pin choices.

Lean 4.19.0 checked the following. The axioms shown are the dependencies reported by `#print axioms`.

| File | Claims and dependencies |
|---|---|
| [Patch.lean](Patch.lean) | `all_four` checks rim and face masks with `propext`. `project` checks arithmetic with `propext`, `Classical.choice` and `Quot.sound`. |
| [Relay.lean](Relay.lean) | `one_step` eliminates one row with `propext`. `linear` proves parity up to a constant under the separation and witness assumptions with `propext` and `Quot.sound`. |
| [Pairs.lean](Pairs.lean) | `outgoing` proves the flag criterion from the reverse-bit implication with `Quot.sound`. `batch` and `missing_after_freeze` prove the batch equivalences and the product omission with `propext`, `Classical.choice` and `Quot.sound`. |

The mask interpretation, full grid and routing proofs, geometric isolation, graph bounds, product counts, inverse support graph, asymptotics and printed costs remain hand arguments. The checks above give finite or conditional coverage. They have no independent review status.

**Next decision.** A review can challenge the alternating freeze and the surviving comparison count in (8), and separately the nonlinear-row radius in (4). A distinct follow-up would ask whether the unmodified rim with a charged sign can force linear repeats already for **unary** proposals. The zero-repeat construction rules out using the same ordered unary pair for that claim. The six-local family leaves that locality question open. Reopening the separator implication would need a link from an arbitrary colour computation on descriptions to a charged observation of proposed positions.
