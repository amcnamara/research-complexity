# Decision and verification for the power bound

The [candidate theorem](proof.md) answers the quantitative question affirmatively. It strengthens the [reviewed qualitative conversion](https://github.com/amcnamara/research-complexity/blob/734ece42794c8ff009d05d7b5554677a3df28e31/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/proof.md) from $`o(w)`$ to $`O(w^{1-\gamma})`$ with an explicit positive absolute $`\gamma`$. I worked on the earlier proof. Its [independent verdict](https://github.com/amcnamara/research-complexity/blob/27305dbe9de308ef517c17b7137cecea7ae875ff/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-two/review.md) applies to the earlier five files at the reviewed revision. The power bound and [controls](controls.md) are hand deductions here and await independent review.

## Where the quantitative gain enters

The earlier [variance budget](https://github.com/amcnamara/research-complexity/blob/734ece42794c8ff009d05d7b5554677a3df28e31/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/proof.md#parameters-and-transcripts) feeds a power of the desired sparsity into inverse precision costs that can occur in a reverse message. Tabulating that message costs exponentially in its length. This is a limitation of the estimate. It implies no lower bound for a protocol, even one using a walk.

The [replacement](tails.md) chooses a short list at each conditioning value. It needs accurate estimates only at **fixed** resolution on that list. Its number of bits is logarithmic in the reciprocal of the small tail probability. A single move with small projection gain makes the mass removed across all lists small. Typical starts then have enough surviving paths. The return estimate is charged using the original law. This lets one pay for the reverse table while retaining a power saving. The stage count, the reverse growth factor per stage and finally the exponent are chosen in that order, independently of the alphabets. The numerical bound on the stage count is extremely large. A [second calculation](stages.md) improves this bound while keeping the same protocol.

There are two distinct limits on this conclusion.

* The [dense-mask examples](controls.md) force $`\gamma\le1/2`$ for a universal bound, even with both separate lengths optimal. The full set of observer masks is compatible with both square-root and constant chain cost on one domain. Neither an exponential number of masks nor failure of an individual representation certifies a larger cost.
* The earlier [three-first-bit example](https://github.com/amcnamara/research-complexity/blob/ef31cfb99cff70ebb94736a3347a342b72641640/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-first-three/proof.md) has linear cost at an exact second bit. The sign test uses the bound on the first alphabet. The result concerns the stated access order only.

## Consequence for larger exact codes

Here is one quantitative consequence of [the pointwise lift](https://github.com/amcnamara/research-complexity/blob/d93b5f42df1c212eff9d0b6b8539db7fda37e091/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-four-answers/proof.md#decoding-on-the-original-domain). With $`s\ge2`$ exact labels, normalize each reader column by complementing it if necessary to vanish at a fixed label. There are at most $`2^{s-1}-1`$ distinct nonzero tests. A constant column can use a dummy choice of any one test and constant postprocessing. Give the test index to the auxiliary observer and restrict its legal questions to that type. This keeps the full supplier predicate and the two-bit first code. One exact bit evaluates the selected test. The new theorem gives one supplier message for the enlarged observer alphabet. Form every observer report on the same tape and let the reader select the desired one. For each fixed input the selected report has the stated pointwise error. Thus

```math
|A|\le C_0 w^{1-\gamma},\qquad
|B|\le (2^{s-1}-1) C_0 w^{1-\gamma}.
```

Every fixed second budget inherits the exponent. Even $`s\le(\gamma/2)\log_2 w`$ gives both costs $`O(w^{1-\gamma/2})`$ uniformly. In bits this allows $`\lfloor\log_2\log_2 w+\log_2(\gamma/2)\rfloor`$ for sufficiently large $w$. The additive shift depends on the very small exponent. This calculation does not settle the unshifted double logarithm.

## Checks for a reviewer

1. Make the direction at the far end of a walk depend on its start. In [the list estimate](tails.md#lists-and-sketches), the sketch guarantee is simultaneous only over the old list. The new conditional mean is used in (2) because it includes the selected test. On the residual edges (1) then holds separately for **every** direction, sufficient for (4) conditional on the start.
2. Delete a tiny isolated component. Its whole mass fails every positive return threshold, even one much smaller than that mass. This defeats the bound if $`S_*`$ is omitted. [The proof](tails.md#returning-on-good-paths) discards low-survival starts once. Its two half walks have the same good-edge restriction in reverse order. At a midpoint of original mass $`q_j`$ let $`K_{ji}`$ be the probability of reaching endpoint $i$ through a surviving half path. Reversibility of each adjacent pair of conditional draws gives surviving joint mass $`\sum_j q_jK_{ji}K_{ji'}`$ for endpoints $`i,i'`$. The row sums of $K$ can be less than one.
3. Test a reverse transcript at full allowed size. It multiplies every supplier response including the exceptions. The separate products $`2^R h^2\le\sqrt n`$ and $`2^R\rho n=n/h^2`$ in [the cost calculation](proof.md#cost-and-quantifiers) are both needed. An inactive stage can always be padded with zero additional bits.

From the checkout root run

```sh
D=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-power-saving
python3 -B "$D/replay.py"
python3 -B "$D/stages.py"
sh "$D/verify.sh"
```

[The exact replay](replay.py) checked 13,824 list cases, 512 surviving midpoint laws, 9,743 return thresholds and 3,072 scalar tails, including 214 nonzero ones bounded below one. It found the required common endpoint in all 128 instances meeting the pair threshold. Deleting a component of mass $`2^{-90}`$ without the survival filter violates the proposed mass bound by a factor of two. At grid size $`m=2`$ it checked all 65,536 masks and 1,048,576 possible local predictions using a distinct symbol for each connected component. It checks the constants and short recurrence prefixes. The [stage replay](stages.py) checks the energy and projected increment identities at 20 stage and parameter pairs on a nonuniform joint law, and verifies 1,630 coefficient identities at degrees four through 24 in steps of four. These are finite tests.

[The Lean replay](verify.sh) uses Lean 4.19.0 and built Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` under `MATH_PACKAGES`, by default `$HOME/Workspace/math/.lake/packages`. It compiles the pinned [midpoint library](https://github.com/amcnamara/research-complexity/blob/27305dbe9de308ef517c17b7137cecea7ae875ff/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-two/Midpoint.lean) in a temporary directory. At trust level zero with warnings as errors, all 16 printed declarations reported only `propext`, `Classical.choice` and `Quot.sound`.

* [Direction.lean](Direction.lean) proves the list bound for arbitrary direction types and the selected-score estimate assuming the pointwise accuracy inequality, tower identity and energy bound.
* [Returns.lean](Returns.lean) proves the low-return bound given the surviving midpoint representation, the balance identities for common deletion and concatenation, the midpoint factorization from half-path balance, the step composing directional tails, and existence of the two-test witness.
* [Costs.lean](Costs.lean) proves the stage recurrence bound, positivity and range of the exponent and both table products from the stated per-stage budget and scale.

The interpretations of the hypotheses, construction of the sketches, uniform stage count, application of these identities to the alternating process, and the rest of the protocol and minimax argument remain hand proofs. The next independent check should address these dependencies before narrowing the gap to the square-root bound.

## Source comparisons

The [earlier comparison](https://github.com/amcnamara/research-complexity/blob/c2666a2b0814c265d8ee36d96849d56bcbd5f7b2/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/comparison.md#source-comparison) and the [review's additional comparisons](https://github.com/amcnamara/research-complexity/blob/27305dbe9de308ef517c17b7137cecea7ae875ff/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-two/review.md#attribution-and-decision) remain relevant.

**Communication.** [Sundaresan, ITCS 2025, Definition 9 and Theorem 3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol325-itcs2025/LIPIcs.ITCS.2025.89/LIPIcs.ITCS.2025.89.pdf#page=3) gives a total lower bound $`\Omega(n-k\log n)`$ at success $2/3$ in Chained Index. With two strings, fix both selected positions. Crossing all-zero and all-one examples breaks their agreement, while each reader slice here must be a product. [Chen, Papadimitriou and Peng, v1, Section 3.3.1, Lemma 3.4](https://arxiv.org/pdf/2204.10830v1#page=16) give distributional error at least $9/200$ at lengths at most $`0.05\log_2 p`$ and $`\sqrt p`$ in their line versus excluded-set problem. This leaves error $1/3$ possible. Here the required upper bound is pointwise for all tasks with both specified codes. [Du, Mitzenmacher, Woodruff and Yang, Theory of Computing 2023, Theorems 3.1 and 4.1](https://theoryofcomputing.org/articles/v019a010/v019a010.pdf#page=12) give a promised player-count separation and a deterministic total symmetric simulation. In their three-player separation the empty last set requires the first two sets to be disjoint, again violating product legality.

**Agreement and approximation.** [Aaronson, v1, Theorems 5 and 6](https://arxiv.org/pdf/cs/0406061v1#page=7) bounds the messages for agreement on a scalar conditional expectation. [Tao, v2, Theorem 2.11](https://arxiv.org/pdf/math/0504472v2#page=8) gives two levels of approximation with refinement accuracy related to coarse complexity. [Carenini and Franchi, v1, Theorem 2.1](https://arxiv.org/pdf/2606.06192v1#page=2) assume a refinement scheme making local witnesses measurable. For the present application one has to produce and charge messages for changing vector forecasts. The list argument controls the probability of a large directional deviation **on surviving paths**. It needs only logarithmic cost in the inverse tail probability even for the messages subsequently tabulated.

**Sketches and graphs.** [Goemans and Williamson, Lemma 3.2](https://math.mit.edu/~goemans/PAPERS/maxcut-jacm.pdf#page=7) gives the hyperplane separation formula. Here its precision is fixed, and simultaneous estimation is only over each conditional list. [Grigorescu, Nasa and Seth, RANDOM 2026, Section 1.2.1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol392-approx-random2026/html/LIPIcs.APPROX-RANDOM.2026.73/LIPIcs.APPROX-RANDOM.2026.73.html) explain the graph container procedure using a small list of selected vertices and removal of high-degree vertices. [Bousquet, Lagoutte and Thomassé, v2, Section 1](https://arxiv.org/pdf/1301.2474v2#page=2) discuss the public graph clique versus stable set problem. Here the supplier and observer use different nearby graphs, the true set may have internal edges, and the reader sees neither graph. I retain the earlier two-graph proof and charge the supplier exceptions on every branch.

**Coverage.** I searched the shared program index and cumulative records for alternating conditional means, Chained Index, concentration and regularity, followed the pinned sources and inspected the primary statements above. The history index and local and DOI vectors reported staleness. Separate title and web searches included one-way simulation, agreement, graph containers and regularity. The offline graph reported S2AG CS v2 of 10 November 2026, citing years from 2020, Crossref to arXiv of July 2026 and arXiv 316 with updates through 25 December. Reported incoming and outgoing S2AG totals follow. I sampled both directions where available.

| Work | Preprint | Publication DOI |
|---|---|---|
| Chained Index | 4 and 32 | unresolved |
| Continual learning | 26 and 54 | 26 and 54 |
| Player counts | 2 and 0 | ICALP 2 and 0, journal 0 and 0 |
| Agreement | 19 and 0 | 19 and 0 |
| Tao regularity | 12 and 0 | earlier DOI 12 and 0 |
| Abstract regularity | 0 and 3 | preprint used |
| Axioms of adaptivity | 84 and 0 | 84 and 0 |
| Goemans and Williamson | publication used | 1167 and 0 |
| Hypergraph testing | 1 and 8 | unresolved |
| Clique versus independent set | 14 and 0 | 14 and 0 |

Identifiers may resolve to the same record. Missing edges and unresolved identifiers limit the search. Independent priority remains open for the quantitative conversion and the surviving-path argument. No unrestricted class consequence follows.
