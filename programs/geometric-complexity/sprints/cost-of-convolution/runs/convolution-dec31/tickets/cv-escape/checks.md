# What the counterexamples establish

**Decision for the faces obligation.** Retire the proposed general bounds on the rank of one incidence table and on the number of distinguishable high-order losses after redesign. Both implications fail on controls. No claim on the existence of an inexpensive correlation presentation follows. The unrestricted lower bound remains $`\Omega(D\log D)`$. Reopening the argument would require a restriction on how often the same original inequalities can serve different losses, specific enough to exclude the controls and valid after changing both lifts.

## Tests and exposure

At `5aa35c204c8506f7b9f1e9c37dc2bd024b5a0a54` the first checkpoint recorded the assignment, ticket, run status including the signed identity, workflow and goal as prior exposure. The sprint sources and proofs were still unread. The budget protected this decision through the 04:34:31 UTC review on 1 January 2027 unless resolved earlier, with a 06:34:31 UTC cutoff. The counterexamples resolve it early. This is an author test. Independent review of these deductions remains open.

1. The first proposed implication bounded the real rank of the final binary point table by a fixed polynomial in dimension and minimum total rows. Products can multiply rank at additive cost. The [triangle product](controls.md#redundancies-and-direct-sums) defeats the first version. It also shows why one fixed split is insufficient.
2. The [two-terminal section](sections.md) defeats even the best balanced coordinate split with $`4D+2n`$ total inequalities. Its high real rank follows by hand. The sign-rank lower bound also uses [Forster's spectral inequality](https://www.sciencedirect.com/science/article/pii/S0022000002000193). The witness for both ranks is part of the fixed visible table. It persists under every exact change of presentation.
3. For the original negative rows, [the cover bound](incidence.md#the-common-price-of-a-cover) uses the ordinary intersection price. [The cube with a free sum](controls.md#a-private-square-of-maximal-order-on-a-supplied-cube) distinguishes padding and simultaneous redesign. The [odd-component comparison](incidence.md#the-counterexample-after-full-redesign) forces an exponential square of minimal losses on **every** polynomial-cost pair, even after ignoring all tests through order $`\Omega(n/\log n)`$. This uses both costs from [Black, Hertrich, Kober and Loho v1, Theorem 1.1](https://arxiv.org/pdf/2610.15909v1#page=2) as external premises. No part of the priced section depends on those costs.
4. The [relative restriction maps](controls.md#forced-restriction-maps-after-redesign) are a hand consequence for bounded lifts. The crossing can be infeasible and off-diagonal groups vanish. A requirement that the common crossing be feasible and all compared groups have the same positive dimension would be a different test.

All point comparisons use one pair over all real parameters, with no error. The probabilistic arguments prove existence of a convex combination or of fixed sets of coordinates. They introduce no random operation into the compared presentations. The passage from unbounded to bounded lifts here concerns only the supplied real row counts. The historical equivalence and incidence check in [cv-check](../cv-check/review.md) covers the original transfer statement, excluding these new deductions.

## Reproduction

Run from the repository root with the pinned Lean toolchain and prebuilt sibling Mathlib. Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` were used.

```sh
S=programs/geometric-complexity/sprints/cost-of-convolution
T=$S/runs/convolution-dec31/tickets/cv-escape
python3 -B "$S/controls.py"
python3 -B "$T/controls.py"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$T/Private.lean")
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$T/Ranks.lean")
node graph/github_math.cjs "$T"/*.md
```

The [ticket script](controls.py) checked 298,368 labeled face incidences and signed sums on the stated radial samples, 16,932 section words for $`3\le n\le6`$, and 1,364 entries of the switching tables and their row orthogonality for one through five steps. It checked both partition join identities entry by entry and counted nonzero diagonal coefficients. The following are the implied ranks over the reals. The Python check does not independently eliminate the matrices.

| Labels | Partitions | Separated | Same block |
|---:|---:|---:|---:|
| 2 | 2 | 1 | 2 |
| 3 | 5 | 3 | 4 |
| 4 | 15 | 10 | 11 |
| 5 | 52 | 37 | 38 |
| 6 | 203 | 151 | 152 |

[Private.lean](Private.lean) checks `Exterior.privateMisses` given the cover hypotheses and `Exterior.diagonalRank` for arbitrary nonzero diagonal values. [Ranks.lean](Ranks.lean) checks `TerminalRanks.zetaRank` for a unit upper triangular factor and `TerminalRanks.rankComplement` when the top column is all ones and its coefficient is zero. All four report only `propext`, `Classical.choice` and `Quot.sound`. The geometry, interpolation, embedding for all splits, topology, external results and asymptotic estimates are outside Lean.

## Attribution and limits of search

The starting revision above pins the [sprint comparison](../../../../LITERATURE.md), [search record](../../../../SEARCH.md), [restriction closeout](../../../../../irreversible-restrictions/runs/restrictions-dec31/reports/2026-12-31-211230-closeout.md), [earlier price comparison](../../../../../../SECOND-LOOK.md#2-ask-a-control-theorists-question-about-the-two-lifts) and [intersections at new prices](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-price/price.md). The last concerns a prescribed table on other columns. The proof here uses one translate per covering label to enforce actual facet inequalities. Published comparisons in this run are pinned in [controls.md](controls.md), including the overlapping facet criterion and the different equal-dimension map test. The [historical review](../cv-check/review.md) is cited at `ff245045a2b65f3240d505ef9cc3407c4cb313c7`.

The program and history searches used terms including translated intersection, odd component, incidence rank, negative faces, cross polytope and negative cube. The semantic history snapshot reported staleness. Only published evidence was used for comparisons. The local academic graph has arXiv 316 with updates through 29 December 2026, S2AG CS of 10 November with citing years from 2020, Crossref to arXiv of July and selected OpenAlex records dated 30 December. Searches of references and citing papers via `python3 -B graph/ontology.py scholar cite` sampled the following records, with overlap and gaps.

* The [odd-component preprint](https://arxiv.org/abs/2610.15909) and `10.48550/arxiv.2610.15909` yielded 20 S2AG references and no incoming S2AG hit. Revision and correction searches did not establish a superseding edition. The checked premise is v1 of 11 October 2026. The absence of a hit says little about such a recent paper.
* Other comparisons included `1307.3543` and `10.1007/s00454-014-9655-9`, `2411.03006` and `10.1137/25M180130X`, `1111.0444` and `10.1016/j.disc.2012.09.015`, and `2203.03571` and `10.1016/j.exmath.2023.04.005`. The last pair and the [Hertrich and Loho journal DOI](https://epubs.siam.org/doi/full/10.1137/25M180130X) have no resolved S2AG corpus ID here. The theorem locators in the proofs refer to the linked editions.
* The [October 2012 survey](https://www.andrew.cmu.edu/user/gc0v/webpub/ExtendedFormulation.pdf#page=14) is the comparison for the potential inequalities. Its [journal record](https://doi.org/10.1007/s10479-012-1269-0) is distinct from the similarly titled `1104.1023`. The proof for bounded complemented coordinates is given in full.
* The [STOC 1988 scan](https://igi-web.tugraz.at/PDF/38.pdf#page=2) at pp. 187–190 and [proceedings record](https://doi.org/10.1145/62212.62228) provide the partition comparison. The one-unit difference concerns the printed same-block convention in that scan. I have not reconciled its attribution with all editions of [Lovász and Saks](https://doi.org/10.1016/0022-0000%2893%2990035-U). For Forster, the conference identifier `10.1109/CCC.2001.933877` and journal identifier `10.1016/S0022-0000(02)00019-3` were compared. The square spectral inequality used here appears directly in the journal abstract. Access to the full publisher text was intermittent.

The comparisons do not establish priority. The primary new question tested here is whether the large simultaneous incidence patterns force a high **minimum** price for a pair. Neither the preprint gap nor the printed rank convention is a claimed discovery of this ticket.
