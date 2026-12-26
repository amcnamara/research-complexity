# Does one affordable deletion carry the EVEN lower bound?

**COMPOSITION · [saving](../../../../../../OBLIGATIONS.md) · candidate.** No such inference follows from the endpoint estimates. There is a uniform one-step reduction. It identifies a sufficient test on a single seed for a separation after padding. The polynomial simulation and the existence of a superpolynomial step are both open.

## The change in the comparison

* **Any budget.** Let $W(s)$ be the largest exact positive size of any total increasing bit of one-NOT size at most $s$. Let $A(s)$ maximize the receiver size after one deletion, starting at size at most $s$ at any positive budget. Both maxima allow arbitrary input length, unrestricted fan-out, depth and complete redesign. By [the prefix comparison (1)–(4)](reduction.md),

```math
W(s)\le A(s)\le s+W(4s).
```

Consequently the sprint's two universal polynomial questions are equivalent, even when the one-NOT source size is at most its input length. A witness at a larger budget transfers to the last NOT on a related increasing bit. The enlarged input is used in the reduction. The upper bound it implies for the receiver preserves the original function and coordinates.

* **One fixed language.** [The seed comparison (5)–(8)](profile.md) prices each budget on exactly the reviewed EVEN bit by a rank problem on one seed, to within $`O(r/\log N)`$ in the size exponent. A deletion halves the allowed seed rank width, with integer rounding. The new [intermediate upper bound (9)](crossing.md#a-stronger-upper-bound-inside-the-interval) keeps the first three deletions at $`(1+o(1))N`$ gates. Under the reviewed graph premises, every growing terminal interval contains a step of exponent at least $`2-o(1)`$ in the previous size.
* **First crossing.** [Three numerical profiles](crossing.md#fixed-powers-and-moving-powers) agree even on the exact two endpoint values. One obeys repeated squaring. One crosses every fixed power from the same linear source. The third has an unbounded exponent ratio only after leaving every fixed source cap. These are counterexamples to a numerical implication, without asserting realizability. For actual optima a [sufficient stronger hypothesis](crossing.md#when-a-late-crossing-would-suffice) is a polynomial source already at $`r+o(r)`$ NOTs. This would yield a last-NOT separation after changing length. The current source has $2r$ NOTs.
* **Obligation.** No unbounded saving for all increasing polynomial-size families, no superpolynomial single deletion on EVEN and no change to the separate class threshold have been established. Park inference from the endpoints alone. Reopen on a new intermediate bound, for example [a subpower rank width at the specified seed cost](profile.md#endpoints-the-plateau-and-the-missing-upper-input).

## Which corrections are valid?

The [supervisor comparison](https://github.com/amcnamara/research-complexity/blob/4598765cee4bedde1776b958a980fc61acc50a0f/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/reports/surplus.md#a-direct-comparison-with-the-last-not) uses simultaneous tests. [RANDOM](https://github.com/amcnamara/research-complexity/blob/44f132c6f902884f8996470037ebf15b0f01abe0/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-success/deletion.md#a-single-total-increasing-test-for-the-last-not) and [SEPARATION](https://github.com/amcnamara/research-complexity/blob/e34279c89142ed8efe2902c2b73ab9edcc144afc/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-one-fall/lift.md#a-finite-reduction-with-additive-costs) also derive the prefix reduction. Count this as **one** conclusion. The formulas need not agree on invalid histories.

Here is an exact test unifying these constructions. Take any fixed increasing correction $`P(a,z,y)`$ where $a$ lists the prefix guard inputs in the modified DAG, $z$ their proposed NOT outputs, and $y$ the modified answer. Require the corrected bit to be increasing and to return the original answer on the true section, for **every** circuit with increasing answer. These are necessary and sufficient conditions on $P$.

1. If all pairs $`(a_i,z_i)`$ are complementary, $P$ passes $y$.
2. Otherwise $`P(a,z,0)=P(a,z,1)`$.

For sufficiency the modified guards are increasing in the raw inputs and $z$. A fall on comparable points requires sensitivity to $y$ at **both** endpoints. Otherwise the constant response at either endpoint and monotonicity of $P$ preclude a fall. Both histories are then genuine by induction through the prefix, so the original increasing answer cannot fall. For necessity choose constant guards $a$. Constant answers force condition 1. At a violating pair in condition 2, if $`a_i=z_i=1`$, use $`y=z_i\land\neg x`$ for a fresh raw bit $x$. The true section has constant answer zero. If $`a_i=z_i=0`$, use $`y=z_i\lor\neg x`$ with true answer one. In both cases $y$ falls while the proposed word stays fixed. An increasing correction sensitive to that last argument must fall too. This counterexample uses only one suffix NOT.

Every order of nested majorities satisfies these conditions. The first equal pair encountered from the **outside** forces its common bit. For example take two constant guards $`a=(0,1)`$ and proposed outputs $`z=(0,1)`$. The backward sweep in (1) returns zero and the forward sweep returns one. Both give the same value on genuine histories. The [formal proof](formal.md) puts the newest correction on the outside and proves the finite cost and substitution statements. Only the backward order is used for the explicit lexicographic formula.

## Checks, dependencies and priority

Run from this ticket directory with Python 3.12 or later and the repository's pinned Lean 4.19.0.

```sh
python3 -B check.py
python3 -B profiles.py
d="$PWD"
(cd "$(git rev-parse --show-toplevel)/lean" && \
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$d/Lift.lean" && \
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$d/Cuts.lean")
```

* [Gate replay](check.py) checks the [reported finite counts](reduction.md#finite-checks) and also verifies that the changed forward tables stay increasing and correct on the true section. [Lift.lean](Lift.lean) checks the circuit transformation with explicit counts. Its four printed declarations use `propext` and `Quot.sound`.
* [Seed tests](profiles.py) checked 337,430 stopping cases, including 19,677 after a rank drop and 137,995 with a clipped rank. Reducing the allowance by one where possible made the stopping procedure fail in 63,594 cases. This tests that procedure only. There were 6,692 score combination entries, 100 paired cuts and 84,164 cached clip outputs on increasing bits through four variables. Exact arithmetic checked 20,979 schedule positions and 864 fixed crossings of sample rational exponent profiles before integer rounding. These are synthetic checks. They do not measure circuit optima.
* [Cuts.lean](Cuts.lean) proves `SeedCuts.extract` under the AND semantics and rank hypotheses, `halve` given the quotient inequalities, and `paired` for the merged odd cut. All three print `propext`, `Classical.choice` and `Quot.sound`. Compare [the earlier zero-width OR extraction](https://github.com/amcnamara/research-complexity/blob/2e4fc47244c31a63beb00f4dede938c26308bf22/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/Rank.lean). The marked-wire count, decoded score costs, memoization, asymptotics and correction criterion use hand proofs. I did not rebuild the [external graph inputs](profile.md#endpoints-the-plateau-and-the-missing-upper-input).
* **Priority open.** The closest inputs are [Fathi v1, December 23, 2026, pp. 8–11](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) on cuts and private copies, [Kardeş v1, sections 5–6](https://arxiv.org/pdf/2612.00464v1#page=10) on clips, fixed savings and the separate threshold, and [Cruz, TR26-361](https://eccc.weizmann.ac.il/report/2026/361/) on extracting one copy at zero width. Fathi's Theorem 46 concerns one fewer than the full inversion allowance. [The published sprint comparison](https://github.com/amcnamara/research-complexity/blob/a1e38eed9c27260269de507e0e7eb650e12d2786/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-prior/sources.md#the-control-pairs) records the falling control in Cslib Frontier. None is invoked as a universal polynomial deletion theorem.
* I searched the shared program and historical indexes, semantic and public results, formal sources, the academic graph and current public sources for limited negations, transcript cuts, adjacent budgets, clipping and repeated deletion. The offline graph covers S2AG CS of November 10, 2026 with citing years since 2020, Crossref to arXiv through July and arXiv metadata through December 25. Some vectors were stale. Reference and citation coverage was incomplete for the Kardeş preprint and DOI, Fathi DOI and older negation-limited work. The live Zenodo request failed. I read Fathi in the [indexed edition](https://github.com/amcnamara/research-complexity/blob/9f5c64745ac45eeb9dc2031bb00307cb5daa2ed9/metrics/2026-12-25-circuits/documents.tsv). This ticket is a derivation awaiting independent review.
