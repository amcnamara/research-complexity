# Evidence for the power saving

[Result](result.md) · [Sampler](sampling.md) · [Matching](routing.md) · [Examples](scales.md) · [Costs](costs.md)

## Status

Candidate for [alternative](../../../../../../OBLIGATIONS.md). The argument gives a deterministic upper bound $`O(S^2/p^{4/3})`$ for $`p=\lceil\log_2 S\rceil`$ with a common word. The lower example at the same order concerns this specific graph. The optimal exponent for arbitrary graph redesign remains undetermined. No implication for unrestricted polynomial-time separators is proved. No independent review has been performed.

I started at `5faf4e67c5c22cc7a09a45ddab3ef91ca0ae8dbe` having written the [preceding comparison](https://github.com/amcnamara/research-complexity/blob/f18a852f990c31afe9810170d1ee4c42db4d22d8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-perimeter-savings/result.md) and earlier signed layouts. Before comparisons I predicted an obstruction to every fixed power saving, from signed mass one on controls with large imbalances. The competing idea was local rounding. Above the square-root scale sampling can expose large imbalances and the old second moment estimate is no longer uniform. I found that samples could instead guide a partial matching. Using estimates as actual endpoints would expose false answers in empty boxes. The construction uses only genuine leaf ends. Its rank rule lets a single query trace a whole proposed match. Directly sampling each internal perimeter makes the lookup cost summable over levels.

## Prior work

The [subset joins](https://github.com/amcnamara/research-complexity/blob/270cf7a2ce46cf1dcf2308bf9dbb163a1d57979b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-hidden-ports/result.md#giving-every-endpoint-a-named-port), [block rank pairing](https://github.com/amcnamara/research-complexity/blob/17733124413d2f05e74aa6a707547cc5578e0124/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-logarithmic-raw/bounds.md#perimeter-pairing), [isolated-pair test](https://github.com/amcnamara/research-complexity/blob/f18a852f990c31afe9810170d1ee4c42db4d22d8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-perimeter-savings/access.md#exact-count-for-perimeter-pairing) and [tile alphabet](https://github.com/amcnamara/research-complexity/blob/7e8f08f8cc78cff5452dce7d0e92332558a20bee/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-correction-count/geometry.md#a-finite-tile-alphabet) are earlier inputs. The new claim combines simultaneous perimeter estimates, partial matching in a tree, direct leaf arcs and aggregate error accounting. The earlier lower bound is a comparison only.

* [Kontogiannis et al., v3, Section 4, Theorem 4.2](https://arxiv.org/pdf/2609.23879v3#page=19) and [Lemmas 4.3–4.5](https://arxiv.org/pdf/2609.23879v3#page=28) are prior for the broad signed endpoint correspondence. Only discrete cancellation is used here. The withdrawn analytic degree claim is excluded.
* [Vadhan, Construction 3.23](https://people.seas.harvard.edu/~salil/pseudorandomness/pseudorandomness-Aug12.pdf#page=51) and [Theorem 3.30](https://people.seas.harvard.edu/~salil/pseudorandomness/pseudorandomness-Aug12.pdf#page=55) supply the standard affine and sampling background. Here all channels are used deterministically with a bound summed over them, including truncation.
* [Göös et al., v3, Section 6.1](https://arxiv.org/pdf/2205.02168v3#page=21) compare formulation depth and size with unary Nullstellensatz. We count corrected answers simultaneously present on a board and charge full proposal evaluations. [Local computation of maximum matching, Theorem 1](https://arxiv.org/pdf/2311.09359#page=3) concerns adjacency access on general bipartite instances. We control which pairs may be used and exploit a geometric bound on each region's charge. [Flow Rounding, Section 1](https://arxiv.org/pdf/1507.08139#page=1) addresses integral flows with cost or expectation guarantees. The tree interfaces here may have unmatched slots.

I searched both shared indexes lexically and semantically for signed compression, approximation, samplers and local matching. The local shard warned of staleness. I checked the original linked arguments. The academic snapshot reported arXiv release 316 through 2026-12-25, S2AG CS v2 of 2026-11-10 with citing years from 2020 and both endpoints in scope, Crossref to arXiv from July 2026 and selected updates. I sampled references and citations under preprints and the [signed DOI](https://doi.org/10.48550/arxiv.2609.23879), [FOCS](https://doi.org/10.1109/FOCS54457.2022.00111) and [JACM](https://doi.org/10.1145/3663758) proof-complexity records, [matching](https://doi.org/10.1109/FOCS57990.2023.00143), [sampling survey](https://doi.org/10.1007/978-3-642-22670-0_24), [pseudorandomness](https://doi.org/10.1561/0400000010), [averaging sampler preprint](https://arxiv.org/abs/2411.10870) and [CCC record](https://doi.org/10.4230/LIPIcs.CCC.2025.6). I also consulted external primary texts. Some local records lack edges, and edition equivalence and priority of this quantitative construction remain open.

## Replay and limits

Use Python 3.10 or later with assertions in this directory.

```sh
python3 -B samples.py
python3 -B routing.py
python3 -B boards.py
python3 -B scales.py
```

* [Samples](samples.py) passes $`14703`$ checks across $`21`$ designs. [Routing](routing.py) compares expanded paths and local rank lookups on $`74`$ groups. A first circulation test reversed the horizontal signs. After correction it checks zero charge at every node and a nonzero estimate explicitly.
* [Boards](boards.py) uses the earlier [tile check](https://github.com/amcnamara/research-complexity/blob/7e8f08f8cc78cff5452dce7d0e92332558a20bee/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-correction-count/tiles.py) and expands all graph joins with one side-$`108`$ tile per block, four blocks per side, to exercise a small hierarchy. These are finite tests of the rules with the block size chosen for the physical tiles. The code checks the exterior, diagonal pair and tile fills separately, uses wall states for the joined layout and checks actual proposals including both mixed orientations and a neutral through box. Among $`32`$ boards, $`16`$ red, the $`2298`$ answers include $`2266`$ detached and $`260`$ needing the common word. The test enumerates triples of actual ports with repetitions. Nonport rejection and canonical padding follow from the verifier definition.
* [Scales](scales.py) checks $`16`$ small expanded groups with $`1440`$ genuine surplus terminals and $`680`$ left unmatched. It checks $`116`$ large size and tile inequalities separately. These tests do not enumerate exponentially large grids.

From `lean` with Lean 4.19.0 and matching Mathlib on `LEAN_PATH` run

```sh
d=../programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-flip-exponent
lean --trust=0 -DwarningAsError=true "$d/Sampling.lean"
lean --trust=0 -DwarningAsError=true "$d/Junctions.lean"
```

[Sampling.lean](Sampling.lean) proves `distinctPair`, `cross`, `variance` and `allSamples` for centered bounded rows over a finite field. [Junctions.lean](Junctions.lean) proves `once`, `channel` and `leftover` given the slot imbalance bounds and an injection of unmatched ends. All seven `#print axioms` reports list only `propext`, `Classical.choice` and `Quot.sound`. Projection, integer allocation, the path injection, geometry, graph joins, physical cost and asymptotic application are hand arguments. This is a structural result in the stated label model.
