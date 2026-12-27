# Evidence and verification boundaries for the two-bit question

**Decision.** The [pinned uniform argument](https://github.com/amcnamara/research-complexity/blob/734ece42794c8ff009d05d7b5554677a3df28e31/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/proof.md) rules out a linear sequence under the specified hypotheses, subject to independent review. At pointwise error $1/3$ and one exact second bit, the first budget at which linear chain cost can occur is therefore three bits if both this result and the [earlier example](https://github.com/amcnamara/research-complexity/blob/ef31cfb99cff70ebb94736a3347a342b72641640/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-first-three/proof.md) hold. The [margin check](slack.md) even excludes five values. The argument does not determine an optimal power of $w$ or the exact number of values needed within three bits. The [control](labels.md) needs exactly two first bits, with a one-bit lower bound against arbitrary encoders proved by comparing the true and resampled laws at a single named slot.

## What the argument needed

The [earlier exclusion](https://github.com/amcnamara/research-complexity/blob/1c82382ee9d5fcaa24cb3bfdec61486b562eeaf9/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/erased_symbol.md) embeds a particular erased-symbol question. An arbitrary new task need not contain one. Here the analogue of the resampling test applies under any joint supplier and observer law. A short supplier message lets the observer choose a test from a list *before* a fresh comparison tape. Success of the argument also requires that most actual tiles have a confident score at every step. The reason for looking at pairs is that a common returning endpoint forces both predictions to agree on any observer activating both. This uses the exact second bit, including on legal inputs of zero probability.

An attempted proof would transmit sparse corrections to the set of tiles with high return probability after a long walk. A fixed number of observer responses can be simulated by tabulating supplier answers, but the number of responses needed to reach a given precision may grow with the desired sparsity. Multiplying a sparse cost by that branching factor gives no sublinear guarantee. Another attempted shortcut gives the observer a private label indexing its list of representatives and sends just their answers. The reader may lack the label and cannot identify which representative answers its question.

The conflict calculation resolves both issues. The observer can report a default plus a small set of indices in the **public** cover. The [two transcript argument](https://github.com/amcnamara/research-complexity/blob/734ece42794c8ff009d05d7b5554677a3df28e31/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/refinement.md#choosing-the-error-after-the-transcript-size-is-known) lets the supplier pay for its small set of exceptions at the coarse branching cost. The later, more detailed transcript is used only for the probabilistic proof. The earlier [shared comparison method](https://github.com/amcnamara/research-complexity/blob/d27c79c0b89208cbdaf331e5fcb8e5c7089d81e2/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/observer_masks.md#decoding-overlapping-tiles) handles overlaps, without transmitting the observer's question set here.

## Source comparison

* [Sundaresan, ITCS 2025, Theorem 3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol325-itcs2025/LIPIcs.ITCS.2025.89/LIPIcs.ITCS.2025.89.pdf#page=3) gives an $`\Omega(n-k\log n)`$ total communication lower bound at success $2/3$ for Chained Index. For two strings the condition that the two selected bits coincide couples the earlier players at a fixed reader position. Crossing an all-zero and an all-one instance fails the promise. The uniform upper bound here requires closure under that crossing and charges the larger of the two private forward messages.
* [Chen, Papadimitriou and Peng, v1, Section 3.3.1, Lemma 3.4](https://arxiv.org/pdf/2204.10830v1#page=16) prove a distributional error lower bound of $`9/200`$ under asymmetric lengths in a line and excluded-set game. Their later question comes from the designated line or outside a union of lines. Here the claim is an upper bound for every factored task meeting two separate code hypotheses. The law is chosen arbitrarily before building a protocol and the last step is finite minimax.
* [Goemans and Williamson, Lemma 3.2](https://math.mit.edu/~goemans/PAPERS/maxcut-jacm.pdf#page=7) give the random hyperplane separation probability used in the refinement. Estimating a scalar product this way is an ingredient. The transcript bound needs energy estimates for alternating conditional means that themselves change under refinement.
* [Grigorescu, Nasa and Seth, RANDOM 2026, Section 1.2.1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol392-approx-random2026/html/LIPIcs.APPROX-RANDOM.2026.73/LIPIcs.APPROX-RANDOM.2026.73.html) describe the graph container procedure using selected vertices of an independent set to remove neighbors and then vertices of excessive degree. Our alternate label test uses that principle. The main argument needs a variant allowing internal edges, two **different** graphs at the two players and a reader who sees neither graph. [Bousquet, Lagoutte and Thomassé, v2, Section 1](https://arxiv.org/pdf/1301.2474v2#page=1) consider a clique and a stable set in a public graph with a different communication contract.

**Attribution and coverage.** I checked the shared research history, program records, semantic search and the academic graph for one-way communication, Chained Index, conditional resampling, clique versus independent set and the container method, then inspected the primary texts above. The local history and DOI vectors were stale. The offline graph reported S2AG CS v2 of 10 November 2026 with citing years from 2020, July 2026 Crossref to arXiv links and arXiv 316 with changes through 25 December 2026. The following numbers are the total incoming and outgoing S2AG records reported during the lookups, with samples inspected in both directions when available.

| Paper | Preprint | Publication DOI |
|---|---|---|
| Chained Index | 4 and 32 | unresolved |
| Continual learning | 26 and 54 | 26 and 54 |
| Random hyperplanes | no preprint used | 1167 and 0 |
| Hypergraph testing | 1 and 8 | unresolved |
| Clique versus independent set | 14 and 0 | 14 and 0 |

The preprint and published identifiers can resolve to the same record. Zeros and missing identifiers reflect partial coverage. Priority is open, including for the resampling and container combination. The result prices a restricted access order and carries no unrestricted class consequence.

## Exact tests and formal coverage

From the repository root run

```sh
D=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits
python3 -B "$D/replay.py"
sh "$D/verify.sh"
```

The [integer and rational replay](replay.py) checks the constants in the proofs for four and five labels and counts all 12,870 balanced colorings for a fixed pair in the sixteen-letter control. It gives $`61/90`$ and $`29/90`$ for ideal match and mismatch acceptance.

* On 496 joint tables of size three by two, with weights zero through two and nonzero marginals, the replay optimizes the observer test for all 31,744 four-label maps. The largest score is $`1/27`$. It also checks 31,248 return inequalities and 1,488 scalar martingale variances by following the two-resampling walk.
* On four vertices, every pair has one of five nested threshold patterns, from absence through the highest conflict class. Across 234,375 graph and nonempty true-set cases the supplier and observer residuals differ 17,280 times. In 48,720 cases the observer's first deletions remove a true vertex charged to the exceptions. The protected true vertices always survive. The test also checks opposite sign counts on the resulting residuals.
* In 700 overlap cases with at most four kept vertices all covering the question, every legal comparison passes and the others are arbitrary. Choosing the first sign before filtering fails 238 times. After filtering every remaining answer is correct. These small tests do not run the very large refinement bound.

The [verification script](verify.sh) uses Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and warnings as errors. All nine printed declarations use only `propext`, `Classical.choice` and `Quot.sound`.

* [Reversal](Reversal.lean) checks the four-label scalar bound from its score and conditional error hypotheses, the polynomial and the finite geometric-series estimate.
* [Energy](Energy.lean) checks a quantitative version of the finite-move argument. With $m$ moves take $`x=1/m`$, $`e(i,j)=\|F_{j+1}\|_2^2`$ just before move $i$, and use the $`a_j,b_j`$ of (1) in the refinement lemma at each move. The squared recurrence comes from $`b_{j+1}^2\le2a_j+2b_j^2`$. The declaration `short_move` gives a move of total charge at most `budget` at depth $2K$. The declaration `budget_cont` proves continuity and value zero at zero, so $m$ can be chosen independently of the law and message sizes. The projections giving the hypotheses are hand arguments.
* [Pruning](Pruning.lean) checks preservation under the two threshold graphs from proximity, safety and the stopping condition. It bounds the opposite set from the surviving degree and cross-conflict assumptions, and checks the numerical transfer of the signed pair margin.

**First missing verification.** Independently verify that the fine endpoint variances control all necessary projections while the coarse supplier, knowing only its own transcript, can identify the exception set in (5). Check in particular the quantifiers on the returning endpoint, the restriction to true pairs and the use of the same coarse law in the initial sign test. The general Hilbert arguments, actual transcript simulation, sparse accounting, protocol and minimax are still hand proofs. The same is true of the five-label substitution. No independent verdict is claimed.
