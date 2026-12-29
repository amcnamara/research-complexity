# Exposure, comparisons and coverage

[Result](result.md) · [Geometry](geometry.md) · [Exact reports](exact.md)

## Status and prior exposure

Candidate for [alternative](../../../../../../OBLIGATIONS.md). This is continuing work on geometric cancellation. The order-matching obstruction answers the assigned question and justifies early handback. No independent review is claimed. The unrestricted separator obligation is unchanged.

Starting revision `fc5d1149dbfa5b171af4a6d27937d07cd8f4e2aa`. I wrote the earlier [named-box bound](https://github.com/amcnamara/research-complexity/blob/4eb9cd1ea9ca691a50e096d747ea71cd623458ef/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-neutral-location/result.md), [minority budget](https://github.com/amcnamara/research-complexity/blob/c9f40db8f4e92956dafb3ecf50a2f07bad4f385f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minority-budget/result.md), and related tile and parity arguments. I knew the linear obstruction, the upper bound by subsets, the role of a guaranteed occupied candidate, and the correction exchange. The exposure and first prediction were recorded before comparisons. This is an extension of that work.

My first prediction was a superlinear obstruction from separated exchanges with one hidden attachment. The rival was a new graph replacing interior components by slices, retaining only order $S$ corrections. An attachment revealing its identity too early might make the obstruction fail. A later prediction was to force one observation near a movable endpoint and replay many of them in expectation, initially by randomizing interior colours. I refined this to independent choices on tile walls to preserve the fixed southwest label. Disjoint row bands allow a permutation test in one unobserved strip. A common answer name might still merge many demands. The new [disjoint regions](geometry.md#controls-and-disjoint-supports) and [bound on reuse of a name](Area.lean) control those two possibilities separately. The cap and exact-report variations were predicted and tested after the area argument. They are deductions for this model.

## Short label circuits

Even the accessible label functions can be required to have short descriptions. Fix $`p,r`$ and let $`a=\lceil\log_2(4S+1)\rceil`$. One may restrict every promised comparison to vertex functions with $`O_{p,r}(a)`$ binary gates including inputs, thus $`O_{p,r}(a\log(a+1))`$ explicit bits with fixed-width wire names. Label queries alone disclose information about these circuits. The representation cannot read their wiring or ask intermediate values. The counting inequality loses at most one factor of two.

For the mixed family replace the independent choices on all internal edges by the following finite distribution. Encode a free edge by a distinct $`O(a)`$-bit coordinate and direction string. Use a uniform binary matrix with that many columns and $b$ rows, with $`2^b\ge (4p)^2`$ and $b$ least possible. Map each edge to its matrix product over the two-element field, then use one independent unbiased bit per image bucket. For any two distinct strings a row separates them with probability one half, by toggling the coefficient of any differing position. Thus on a given set of at most $`4p`$ relevant strings, collision probability is at most

```math
\binom{4p}{2} 2^{-b}\lt\frac12 .
```

Conditional on separation, all required edge values agree with probability at least $`2^{-4p}`$. The switch and possible block choice remain independent. Each site's set of required edges was fixed on its deterministic control before this experiment. No simultaneous separation of the whole board is needed. Apply the same double count, now with $`2^{4p+2}`$ in place of $`2^{4p+1}`$ in (1).

Here are the size details.

* Addition, comparison, subtraction, fixed shifts and division with remainder by the tile constant cost $`O(a)`$ gates. For division use a left-to-right scan with a constant-sized remainder state. Only a constant number of tiles and edge names are needed per vertex. The fixed alphabet can be tabulated once per use. Each matrix product uses $`O_p(a)`$ gates and the bucket table has constant size for fixed $p$. The matrix and table entries are charged.
* Include separate direct templates for a site control, the same control plus a chosen switch, and every band comparison. A control is specified by two tile coordinates. Test membership of a tile edge in its initial segment, turn and final segment by comparisons. The detour adds a row index and two tables of constant size for fixed $r$. Thus the control with a switch used to force the initial bit need not occur in the matrix distribution.
* In the supplied case test equality to the coordinates of up to three active slots. In the [variants with an exact global report](exact.md) the extra pairs have stride four and a power-of-two row width. Concatenating the row and column gives the extra index. The few individual erasures, ordinary-column assignments and endpoints of a removed interval all cost $`O_{p,r}(a)`$ gates. Include a comparison to each active slot's assigned pair for the unsigned report. A mixed board can hardwire the computed erasure count as an interval length. Only existence of small descriptions is used.
* Constants, choices among these finitely many modes, input gates, padding to common length and output bits can all be included. A single circuit format with common dimensions and padded variable fields works. In particular lengths give no free observation of the chosen case.

These are access bounds even on short descriptions. Reading the description could disclose the case immediately. The earlier [individual printed-bit result](https://github.com/amcnamara/research-complexity/blob/4eb9cd1ea9ca691a50e096d747ea71cd623458ef/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-neutral-location/printed.md) has a different cost model and a linear product bound. No quadratic transfer for that model or unrestricted time lower bound follows here.

## Prior work

* [Kontogiannis, Panageas, Pollatos and Yan, v3, Section 4, Theorem 4.2](https://arxiv.org/pdf/2609.23879v3#page=19) and [Lemmas 4.3 through 4.5](https://arxiv.org/pdf/2609.23879v3#page=27) give the broad signed endpoint correspondence. This is prior work. The present proofs use only finite oriented edge cancellation and explicit tile fills. They use no withdrawn analytic claim.
* [Spakowski and Tripathi, Lemma 3.1, part two, base case](https://arxiv.org/pdf/cs/0702047#page=10) count conflicts of accepting paths on singleton extensions. [Beigel's bounded ambiguity comparison](https://www.cis.temple.edu/~beigel/papers/ukp-structures.html) concerns additional accepting paths. The earlier [empty-top proof](https://github.com/amcnamara/research-complexity/blob/c9f40db8f4e92956dafb3ecf50a2f07bad4f385f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minority-budget/cost.md#removing-the-top-slots-for-the-argument) already adapts singleton replay to one or three slots. In this problem a single accepting word can serve many different endpoints. The cost studied here is how many endpoints require it.
* [Göös et al., v3, Definition 4](https://arxiv.org/pdf/2205.02168v3#page=13) define decision-tree reductions with output-bit trees and an answer decoder. Here source setup and the complete answer test are charged, with a separate budget for a proposed correction. [Friedl, Ivanyos, Santha and Verhoeven](https://arxiv.org/pdf/quant-ph/0505185#page=1) discuss deterministic search for a Sperner solution in the black-box model. Finding a full triangle is a different task from bounding the population of wrong initial votes with endpoints quantified over. The area bound is not an area lower bound for finding a triangle.
* Internally the [earlier placement](https://github.com/amcnamara/research-complexity/blob/4eb9cd1ea9ca691a50e096d747ea71cd623458ef/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-neutral-location/result.md#the-table-inequality) gives a linear product in a named, possibly neutral box. The [deletion exchange](https://github.com/amcnamara/research-complexity/blob/92cf44ec8296170e6aba006b98dceee6d6ef01ce/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-port-parity/exchange.md#exchange-among-several-controls) forces one observation when there is a single accepted name. The [subset graph](https://github.com/amcnamara/research-complexity/blob/270cf7a2ce46cf1dcf2308bf9dbb163a1d57979b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-hidden-ports/result.md#giving-every-endpoint-a-named-port) and [mixed-word accounting](https://github.com/amcnamara/research-complexity/blob/c9f40db8f4e92956dafb3ecf50a2f07bad4f385f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minority-budget/flow.md#two-ways-to-count-answers) give the upper comparison. The new step is to place enough disjoint regions in two dimensions and count their simultaneous replays without fixing all transcripts at once. This addresses arbitrary output graphs, including ones that discard all original paths.

I searched program records and local history with lexical and vector queries for geometric cancellation, correction population, neutral ports, grid query lower bounds, permutation packing and adaptive local witnesses. The local graph warned of stale data. I checked the pinned sources directly. Offline academic discovery used arXiv release 316 through 2026-12-25, S2AG CS v2 dated 2026-11-10 with both endpoints in scope and citing years from 2020, Crossref to arXiv from July 2026, and selected updates. I searched titles for Sperner queries, hierarchical unambiguity and End of Line, then sampled citation and reference directions for the following records.

| Preprint or seed | Other identifiers checked |
|---|---|
| Signed correspondence | [arXiv DOI](https://doi.org/10.48550/arxiv.2609.23879) |
| Hierarchical unambiguity | [Journal](https://doi.org/10.1137/07068196X) |
| Decision trees and TFNP | [FOCS](https://doi.org/10.1109/FOCS54457.2022.00111) and [JACM](https://doi.org/10.1145/3663758) |
| Additional accepting paths | [Conference](https://doi.org/10.1109/SCT.1989.41827) |
| Black-box Sperner | [FCT](https://doi.org/10.1007/11537311_22) and [Journal](https://doi.org/10.1007/S00224-008-9121-2) |

The signed, hierarchical and Sperner preprint searches lacked local edges. The FCT DOI did not resolve locally. Older citing coverage is sparse. I checked external searches and the primary statements linked above. Equivalence of versions and priority for the exact quantitative obstruction remain open.

## Reproduction

Use Python 3.10 or later with assertions enabled in this ticket directory.

```sh
python3 -B tiles.py
python3 -B bands.py
python3 -B overlay.py
```

* [Geometry](geometry.md#replay) reports the exhaustive constant template checks and $`870`$ small detour comparisons. The two Python source dependencies of `tiles.py` are [routing.py](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/routing.py) and [copies.py](https://github.com/amcnamara/research-complexity/blob/bd7ba2b2a254f1cb57cb8be9de5c7c153008894d/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-ports/copies.py), with the scale set in their private namespaces.
* [Overlay checks](overlay.py) exhaust $`2048`$ internal edge settings on a four by four tile square with a fixed switch. They check cancellation, block lengths, all four site controls used in that test and $`312`$ pairs of observed tiles against every assignment matching their incident edges. They also test $`360`$ arithmetic cases of size and report preservation including empty, singleton and triple tops. The small square tests local identities below the asymptotic placement threshold. The arithmetic tests check budget formulas, without expanding those large grids.

From `lean` with the repository's pinned Lean 4.19.0 and matching Mathlib libraries on `LEAN_PATH` run

```sh
lean --trust=0 -DwarningAsError=true ../programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-correction-count/Area.lean
```

In [Area.lean](Area.lean), `match_bound` injects assignments into agreeing assignments paired with the overwritten bits. `keep_bound` includes avoidance of forbidden slot choices. `load_bound` counts distinct regions hit by each corrected name. `area` double counts retained sites, using finite types for edge positions, slots and sites. Each `#print axioms` lists only `propext`, `Classical.choice` and `Quot.sound`. Input hypotheses include the relevant edge sets, the proportion of forbidden slot choices, the deterministic per-name read bound and a corrected answer hitting the required region on every retained site-board pair. The Lean proof uses fully independent edge bits.

For separate formal ingredients see [adaptive replay](https://github.com/amcnamara/research-complexity/blob/4eb9cd1ea9ca691a50e096d747ea71cd623458ef/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-neutral-location/Neutral.lean), [the empty-top lemma](https://github.com/amcnamara/research-complexity/blob/c9f40db8f4e92956dafb3ecf50a2f07bad4f385f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minority-budget/Budget.lean) and [exchange capacity](https://github.com/amcnamara/research-complexity/blob/92cf44ec8296170e6aba006b98dceee6d6ef01ce/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-port-parity/Exchange.lean). The graph semantics, application of those comparisons, placement for general sizes, cap and exact-report reductions, short descriptions and asymptotics are hand arguments. There is no formal composition of the whole graph statement.

## Next decision

Test the first unclosed scale of the raw budget. With a constant correction budget in probes and $`O(\log S)`$ total setup and raw probes, is a graph with $`O(S)`$ corrected answers possible on every named-candidate board? The exponential dependence on $p$ in (1) no longer excludes this. This question changes the observation budget. It is separate from the open unrestricted separator problem.
