# Evidence for the four-label conversion

**Decision.** The [pointwise reduction](proof.md) preserves the fractional rectangle weight exactly. A uniform sublinear upper bound with one exact second bit implies the same conclusion for every fixed exact second budget. The converse follows by padding. The [assigned one-bit argument](https://github.com/amcnamara/research-complexity/blob/c2666a2b0814c265d8ee36d96849d56bcbd5f7b2/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/proof.md) supplies the upper bound for two first bits as a candidate. I worked on that argument. This deduction provides no independent review of it.

## What carries over

* [Seven tests for exact protocols](https://github.com/amcnamara/research-complexity/blob/a176998921c055660b4904145cffffa205a3b12b/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-four-labels/proof.md) already gives the single enlarged observer alphabet and a common supplier map. There the answer is available from $`y,z`$ alone, the parameter is triangular length, and the protocol must be exact. Here the first decoder can depend on a randomized supplier message. The same choice of test preserves its error event. For the resulting chain the observer forms every report on **one** tape, and the reader needs only the report selected by its own question. This last fact is why no union bound over reports is necessary. With one exact bit there is just one test, including when some reader columns are constant.
* The [parent's observations](https://github.com/amcnamara/research-complexity/blob/c2666a2b0814c265d8ee36d96849d56bcbd5f7b2/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/comparison.md) about hyperplanes and graph containers apply inside the one-bit proof. No new geometric or graph assumption is needed for crossing columns. Its [five-value extension](https://github.com/amcnamara/research-complexity/blob/c2666a2b0814c265d8ee36d96849d56bcbd5f7b2/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/slack.md) transfers verbatim if accepted. The [growing-label estimates](https://github.com/amcnamara/research-complexity/blob/a4f422263930c0611876ffc7241d935f7644f21e/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-growing-labels/result.md) are for the exact deterministic model. They do not give those rates for this first code.
* The [three-report bound and example](price.md) compare two report optima at the same supplier budget with different error targets. The [earlier table converse](https://github.com/amcnamara/research-complexity/blob/eae10f8adb525e4a6c5db91cc6b6092ec32c4153/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-chain/tradeoff.md#converse-with-the-actual-conditional-index) works with the actual conditional index and binary entropy. Here the row average bounds the advantage of choosing among $`2^p`$ messages. This leaves an independent question in a comparison experiment. Summing squares over **all** reports before factoring the three block averages allows arbitrary joint encoders.

## A finite control on report cost

Use the [seven-block construction](price.md#seven-parity-questions-per-direction) with $`p=0`$ and $`r=1`$. For the lifted task the report optimum at error $1/16$ is one bit. Sending the requested block works exactly. With zero bits two inputs with the same reader question would require opposite outputs.

For the original task restrict to one row, direction one and a uniform choice of test and seven-bit word. Use any ordinary supplier realizing each requested test. On each tape a one-bit report offers two seven-bit answer vectors. Translate the first to zero, which preserves uniformity of the word. For difference vector $v$ and word $W$, even the best encoder can answer only

```math
7-\min\{|W|,|W\oplus v|\}
```

tests correctly, where the bars count ones. Enumerating the 128 possibilities for $v$ gives maximum mean success $`21/32\lt2/3`$. The bound persists under public mixing.

For a two-bit report, mask each bit independently by a fair public bit. Split the seven positions into groups of sizes three and four and send one masked majority per group, breaking ties by a fair public coin. For direction one unmask the prediction at the requested position. With a fixed input the masked bits are uniform, so each position has success $3/4$ or $11/16$ according to the group. For direction zero output zero. This handles the extra supplier too. Thus the original report optimum at error $1/3$ is two bits in this control, even though the asymptotic coefficient is three.

## Primary comparisons

* [Dietterich and Bakiri, JAIR 2, Table 5 and Section 2.3.1](https://arxiv.org/pdf/cs/9501101#page=8) explicitly count seven informative binary columns for four classes after removing complements. Their objective is multiclass prediction. Here a question picks a single column and the chain can fail to reconstruct the class.
* [Du, Mitzenmacher, Woodruff and Yang, Theory of Computing 19, Theorems 3.1 and 4.1](https://theoryofcomputing.org/articles/v019a010/v019a010.pdf#page=12) separate player counts for a partial symmetric problem and give a deterministic streaming simulation for total symmetric functions with logarithmic position cost. For three players, fix the last set to be empty and use the two disjoint instances with the same singleton first in one and second in the other. Crossing them puts that singleton in both earlier sets only, violating the promise. Such a domain cannot equal $`P(x,z)\land Q(y,z)`$.
* [Sundaresan, ITCS 2025, Theorem 3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol325-itcs2025/LIPIcs.ITCS.2025.89/LIPIcs.ITCS.2025.89.pdf#page=3) gives the $`\Omega(n-k\log n)`$ Chained Index total communication bound at success $2/3$. Even with two strings and the same selected positions, crossing the all-zero and all-one examples breaks the required agreement. [Chen, Papadimitriou and Peng, v1, Section 3.3.1, Lemma 3.4](https://arxiv.org/pdf/2204.10830v1#page=16) give a distributional error floor of $`9/200`$ for asymmetric messages in their line and exclusion problem. That bound at its stated lengths leaves open error $1/3$. Neither comparison supplies an obstruction to this pointwise transfer.
* [Doriguello and Montanaro, Definitions 6 and 7](https://arxiv.org/pdf/2011.06535#page=4) consider classical random access for a Boolean function on every choice of a fixed number of positions, with private or shared randomness. In the report lower bound a question asks for parity in **one** of seven designated blocks, with arbitrary support inside the block. For larger blocks a lower bound requiring access across blocks would impose extra questions.

**Search coverage.** I checked program records and the shared research index, searched for one-way simulation, binary output codes, random access, parity and inner product, and compared the primary texts above. Local history and DOI vectors were stale. The academic graph used S2AG CS v2 of 10 November 2026 with citing years from 2020, Crossref to arXiv links of July 2026 and arXiv 316 with updates through 25 December. Here are the reported S2AG incoming and outgoing totals. I inspected samples in both directions where available.

| Work | Preprint | Publication DOI |
|---|---|---|
| Output codes | 431 and 0 | unresolved |
| Communication and streaming | 2 and 0 | ICALP 2 and 0, journal 0 and 0 |
| Chained Index | 4 and 32 | unresolved |
| Continual learning | 26 and 54 | 26 and 54 |
| Random access codes | 12 and 48 | 12 and 48 |

Records may coincide. Zeros and unresolved identifiers reflect limited coverage. Priority remains open, in particular for the fixed-budget report comparison. These are results about the specified communication order only.

## Reproduction and remaining checks

From the repository root run

```sh
D=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-four-answers
python3 -B "$D/replay.py"
sh "$D/verify.sh"
```

[The finite replay](replay.py) rejects all 256 one-bit descriptions of the incompatible pair and checks 8192 cases of the full transfer using one-bit blocks and arbitrary joint error patterns. The minimum success with sampled reports at auxiliary error $1/16$ is $701/1024$. The one-row control covers 2048 legal local cases and gives the rates above. It also checks 4096 triples of decoder tables for two-bit parity blocks and 2187 discretized instances of the scalar inequality. These checks exercise small cases only.

[The Lean script](verify.sh) expects the pinned toolchain 4.19.0 and built Mathlib revision `c44e0c8ee63ca166450922a373c7409c5d26b00b` under `MATH_PACKAGES` (default `$HOME/Workspace/math/.lake/packages`). It compiles the [pinned exact library](https://github.com/amcnamara/research-complexity/blob/a176998921c055660b4904145cffffa205a3b12b/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-four-labels/Lift.lean) as `ExactSplit` in a temporary directory. With trust level zero and warnings treated as errors, all eight printed declarations reported only `propext`, `Classical.choice` and `Quot.sound`.

* [Transfer.lean](Transfer.lean) proves the pointwise implication for finite weighted tapes, the four-label specialization at lengths $`p,7q`$, and the scalar inequality used in sampling. The one-bit chain bound for the enlarged observer alphabet is an explicit hypothesis. Grouping tapes by the maps they induce, fixing the exact code, instantiating the bound uniformly in $w$, and constructing the three-report sampling law are hand arguments.
* [Price.lean](Price.lean) proves inequality (3) of [the lower bound](price.md#recovering-an-arbitrary-parity) by induction and the sum of squares estimate for an arbitrary choice of report. The task construction, exponential moment argument, character identity, independence at fixed report and assembly of the lower bound remain hand proofs.

**First independent check.** Test the one-bit proof's two transcript sizes and order of parameter choices at the assigned pin. For the conversion, check that the single supplier map works simultaneously for every legal lift at the original weight. In the lower bound, test the change to fixed message and row and the order of summation before independence. A distinct question is whether uniform sublinearity still holds with two randomized first bits and up to $`\lfloor\log_2\log_2(w+4)\rfloor`$ exact second bits. The present reduction pays for every distinct normalized test, and the lower example controls the cost of this particular comparison alone.
