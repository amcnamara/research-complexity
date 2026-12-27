# Two reads attain exactly the one-read limit

**Candidate for the reuse obligation.** For the [four-direction task](https://github.com/amcnamara/research-complexity/blob/7908c4cca50c1baf0ec2891f0f1485e51e246716/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-four-directions/proof.md), every protocol with two adaptive intervals of length $o(h)$ each satisfies

```math
\liminf q/h\ge 2^{-6/7}=0.5520447568\ldots .
```

The [proof](proof.md) applies to arbitrary joint supplier encodings and arbitrary readers on the actual addressed letters. The word in $`[h]^h`$, binary table and request are fixed before independent public coins. The supplier sends $h$ bits before demand, with $`h=D^3`$ and $D$ growing through primes. The observer knows the request and table. It can choose the second read using the first reply. The reader has the request, its letters and the fixed $q$-bit report including control, with public tape. Require probability at least $2/3$ of at most $b=o(D)$ wrong answers jointly per horizontal or vertical line, and none per singleton. Work and descriptions are free.

| Maximum short reads | Limiting report rate | Evidence |
|---|---|---|
| One | $`2^{-6/7}`$ | [Lower bound and construction](https://github.com/amcnamara/research-complexity/blob/aae99be6696798671b207dc0ce2d59ca3be3a11d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/one_interval.md) |
| Two | $`2^{-6/7}`$ | [Converse](proof.md) and the same construction |
| Three | At most $0.55199$ | [Shared exclusions](https://github.com/amcnamara/research-complexity/blob/aec596f3a3c602438d35ee9b69e6816ac5f9db4c/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-beat-planes/proof.md) |

Both constructions use $`O(D^2)`$ bits per read and $b=0$. The lower bound holds for every sublinear cap, with no claim of attainability for every smaller prescribed cap. Thus **three** is the first number of sublinear intervals permitting a strict gain, subject to independent checks of these results.

## Why the earlier obstacles leave room

The [name count](https://github.com/amcnamara/research-complexity/blob/5d68fea7c02b801f1c61a7293b1bbaf4212007c8/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/strip_reads.md) addresses recovery of particular indices. The [fresh sample calculation](https://github.com/amcnamara/research-complexity/blob/1d892916ccfe0f7923968e7ebb792e85168df9ec/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/list_price.md) prices the guarantee of answering on a new sample from a prescribed list, with the report held fixed. Its threshold $0.662388$ belongs to that experiment. Here the reader may succeed only on the actual word. The proof needs neither of those guarantees. The input law is used to test a pointwise promise.

Group tables by report and the two windows used. A trace of $o(h)$ bits fixes which pair determines each extracted list and which rows to count. A random sample of windows, also costing $o(h)$ bits in expectation, controls correlations between the resulting list indicators on a uniform test letter. At points with all four directions counted, a vertical usually has one direction in which neither window is used frequently along its strip, after exposing globally popular windows. This lets us charge two full lists. With two horizontals and a vertical we charge three half lists by also testing how much a random layer's frequently used windows change a prediction.

The crucial [sampling estimate](proof.md#predicting-a-list-indicator-by-sampling) uses a different signed sum for each predictor and test letter. Its signs may depend on the current observations. There is only one sampled record for all of them. The choice of the numerical test costs no communication because it is used solely to bound conditional covariances. Finally, [relative entropy](proof.md#charging-the-word) pays for the bias of the actual letter after conditioning. The total cost is at least $`(7/6-o(1))h\log_2(1/d)`$ when the lists have density $d$.

## How often a third vertical read is necessary

Here is a consequence for comparison with the three-read construction. Keep the horizontal limit at two. Allow the vertical observer to make further reads. Let $`\theta_D`$ be the chance of making a third read on an independent uniform word, table and vertical with public coins. If $`\limsup q/h\le d_0`$ with $`0\lt d_0\lt1`$, the same argument yields

```math
\liminf \theta_D\ge \frac73-\frac{2}{\log_2(1/d_0)}.
```

To see this, at a fixed word, tape and vertical let $s,l$ be the uniform-table probabilities of success within two reads and success using more, respectively. In the extraction use the old classes for at most two reads, and group the remaining tables by report alone with a separate flag. Both sets of classes together still have at most $`((h+1)^2+1)2^q`$ members. A short class can be replayed by rejecting any table proceeding to a third read. For a long class allow the full message in replay. The flag costs one bit per vertical.

Prefer an adequate short trial, otherwise use an adequate long one if available. Apply the same convexity estimate separately to each kind, zeroing the other classes. Whenever $`s\ge1/K`$, a short list is found with probability $`1-o(1)`$. If $`s\lt1/K`$ and $`l\ge1/K`$, at least one kind is found with that probability. Therefore the expected vertical credit, one for short and half for long, is at least $`s+l/2-o(1)`$ even after subtracting the fraction marked. Its average is at least $`2/3-\theta_D/2-o(1)`$.

Use the strip assignment only for short verticals. For long ones with three counted horizontals select the vertical and **two** of the horizontals, with weight $3/2$. Equation (8) in the proof only needs the vertical indicator to be a fixed function of the message shared across heights. It still applies. For other long cases keep the selection rule. Equation (9) then holds with the vertical indicator replaced by the credit on an unmarked row, zero elsewhere, and exceptions only for short verticals. The mean required weight is at least $`7/6-\theta_D/2-o(1)`$. Apply (13) first for each fixed $`R\gt d_0`$ below one, then take $`R\downarrow d_0`$.

At $`d_0=0.55199`$ the [pinned logarithm bound](https://github.com/amcnamara/research-complexity/blob/aec596f3a3c602438d35ee9b69e6816ac5f9db4c/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-beat-planes/proof.md#choice-b-and-the-report) gives $`\log_2(1/d_0)\gt0.857285`$, so the lower bound exceeds $`199/514371\gt0.00038`$. That construction uses the third read on a limiting fraction $`0.40017\cdot0.0025421763=0.001017302689971`$ of verticals under the same test. The exact tradeoff is open.

## Comparison with source results

* [Barak, Raghavendra and Steurer, v1, Lemma 5.2](https://arxiv.org/pdf/1104.4680v1#page=13) relate a variance decrement to correlations between categorical variables. [Jain, Koehler and Risteski, v2, Theorem 3.2 and Remark 3.3](https://arxiv.org/pdf/1808.07226v2#page=7) give a higher-order correlation rounding statement attributed to Manurangsi and Raghavendra. It controls average total correlation on a uniform subset by conditioning on sampled variables. Here the averages are over incidences inside strips and layers, and revealing one whole list per test could exceed the available budget. Equation (5) works with the actual cost of partially exposing their common storage.
* [Horvitz and Thompson, equation (6)](https://ww2.arb.ca.gov/sites/default/files/2025-09/Horvitz-GeneralizationSamplingWithout-1952.pdf#page=8) give the classical inverse-inclusion weighting. We use it conditionally on the past for a signed sum. The new estimate needed here comes from bounding its second moment by counts of overlapping **window sets** and pairing it with the next prediction increment.
* [Golovnev, Gur and Shinkar, v3, Theorem 2 and comparison on page 3](https://arxiv.org/pdf/2108.05970v3#page=3) count edges spanned by a small vertex subset in the cell sampling approach. We need enough sampled edges to estimate an average, even if they represent a vanishing fraction of the requests. The trace fixes the adaptive access pairs before sampling. [Byramji, Kane, Morris and Ostuni, v2](https://arxiv.org/abs/2605.12873v2) study a different adaptive probe problem, generating a distribution from independent random cells. The supplier's windows here may have arbitrary correlations.
* [Makhdoumi, Huang, Médard and Polyanskiy, v1, Theorem 3 and Corollary 3](https://arxiv.org/pdf/1308.5239v1#page=4) obtain rate one for almost lossless Bernoulli source coding with a two-local decoder. Their queries recover source bits using bit probes. In our problem the observer can read two whole intervals, and the reader already has the addressed source symbols. The priced report answers a separate table input.

For the constructions retain the [earlier source comparisons](https://github.com/amcnamara/research-complexity/blob/aec596f3a3c602438d35ee9b69e6816ac5f9db4c/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-beat-planes/result.md#relation-to-source-results) on shared descriptions, local decoding and covering arrays. This return adds the converse using the same message for all requests. No general local source coding bound or complexity-class implication is asserted.

**Priority remains open.** I searched the program and historical records, semantic and lexical indexes, Mathlib and the academic graph for local source decoding, two probes, cell sampling, conditional covariance and correlation rounding. I checked references and citations under the preprint and published identifiers where available, and inspected primary statements. The local arXiv changes ran through 25 December 2026, the Crossref mapping was from July 2026 and the S2AG computer science snapshot was from 10 November 2026. Its endpoints are restricted to computer science, with citing years from 2020 and abstracts from 2018. Historical vectors were stale, some reference lists were empty, and the published cell sampling and older sampling identifiers did not resolve locally. I have not compared every edition. Locators above refer to the versions linked.

## Replay and next decision

Run `python3 -B check.py` and `sh replay.sh` in this directory.

* [Exact finite tests](check.py) check 1,414 adaptive classes across completions of unseen bits, 537,696 table and ordered letter cases, and 78,995 vertical assignments across five primes, including ten exceptions. On a nonuniform source with overlapping windows they check the signed covariance identity, second moment, layer prediction change and energy sum using 196,608 cases. The conditional three-list estimate passes 14,400 cases, of which 305 violate its version without the two error terms. The information charge passes 2,000 cases, with 1,878 falsifying the version that drops the cost of bias. These tests use rational arithmetic, integer powers and rational root enclosures.
* [Lean](TwoReads.lean) checks eight steps with [replay](replay.sh) on Lean 4.19.0 and sibling Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. At trust zero and with warnings as errors, `#print axioms` reports only `propext`, `Classical.choice` and `Quot.sound`. Coverage includes the finite second moment given a row sum bound, the covariance estimate given the sampling and orthogonality identities, the energy telescope, the two square-root steps, a log-sum charge in nats on the positive support, the exceptional count arithmetic and the point inequality.
* Extraction, conditional measurability, the incidence arguments giving the moment hypotheses, the entropy chain and the asymptotic and third-read deductions remain hand proofs.

**Decision.** Route the two-read converse for independent review. First test whether conditioning on the full trace preserves replay and whether the extra layer information in (8) is charged correctly through (6). The exact optimum with three reads or unrestricted access and the sharp cost of occasional third reads remain open.
