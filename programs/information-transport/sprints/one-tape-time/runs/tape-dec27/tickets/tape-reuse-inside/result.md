# A selector partway through each block

**REUSE · candidate · yes for every fixed $`0\lt \lambda\le 1`$.** Put $`p=k^2`$. In each of $`k`$ blocks reveal $`b_i`$ after the first $`q=\lfloor\lambda p\rfloor`$ source bundles and before any targets in that block. Use [the stated grid and parity](inside.md#law-and-charged-resource), independent fair physical data jointly independent of the preparation and selector vector $`(P,b)`$, and

```math
\mathbb E_P\max_v\Pr[b=v\mid P]\le 2^{-\epsilon k}
```

for fixed $`\epsilon\gt 0`$. The machine has fixed finite control and alphabet, one local work head, one pausable forward input with permanent marker, fresh independent coins and one final answer at almost sure halt. Count work displacements $`M`$ from the prepared cut through halt. If $`Z`$ is $`+1`$ on a correct answer and $`-1`$ otherwise, there are constants $`a,c\gt 0`$ depending only on the machine, $`\lambda`$ and $`\epsilon`$ such that eventually

```math
\left|\mathbb E\big[Z\mathbf 1_{\{M\le a kp^2\}}\big]\right|\le 2^{-ck}.
```

This is signed mass before normalization. For success $`1/2+\eta`$ with fixed $`\eta\gt 0`$, at least $`2\eta-2^{-ck}`$ of executions exceed the cutoff. Expected movement is $`\Omega(kp^2)`$. A block can be rearranged after its selector and before any target. All such work is included.

## What forces movement

**At the last bundle.** With $`\lambda=1`$ a selected nonidentity port and the identity port at its target have both already passed. If the two source positions are far apart the later target cannot share both tiles. The full-grid estimate of [CHECK order](../tape-check-order/derivation.md) at `6966ce399a53c9731153b4da869d6fde832e0ff5` suffices.

**At any fixed earlier fraction.** [Large cuts in the early rows](strip.md) · `7e0c638d462383e168bbaed551772f12dc60e9b2`. Take only complete early rows and only shear arcs with both ends there. Every coloring with all classes of size at most two thirds has $`\Omega_\lambda(p)`$ changes. A low-cut coloring would be approximately invariant under the horizontal shear and two unit translations. The vertical translation can be routed on all but an arbitrarily small fraction of rows. Fourier concentration then forces vanishing centered correlation with the vertical shear. The overlap of the strip with its vertical image forces a positive correlation. Even at fraction $`1/4`$ a rectangle of $`\sqrt{k}`$ rows can have vanishing boundary ratio, including extra source pairs sharing a target. A uniform bound for small sets would be false.

**From sources to the actual run.** [Inside-block proof](inside.md) · `32d28dc8b6bb6335ca71d0ac06d79b85e5158cff`. Predict the orientation with fewer long source pairs. A median cut of the early identity positions forces wrong guesses to pay for separated targets or actual motion between ports. Concentration in one tile is charged by its snapshot just before the selector. This single forecast works at every offset. In the full record, fix a candidate offset and use visit-indexed draws. Save each side's movement and bisection subtotals to verify the choice of offset. Cancellation on separated pairs then prices whole rectangles.

**Earlier bits matter.** For $`0\le r\lt k`$ let $`B_r`$ be the expected best posterior probability of making at most $`r`$ errors using a prediction tree with the earlier true bits as feedback. Put $`d=r+1`$. The [stronger estimate (2)](inside.md#a-posterior-bound-with-feedback) bounds the absolute signed mass through a small constant times $`dp^2/\log_2(2k/d)`$ by $`B_r+2^{-\Omega_\lambda(dp)}`$, even with a bounded weight of preparation, selectors, movement and answer. The error positions recover the word, so the ordinary guessing cap suffices by volume. A fixed posterior Hamming ball may have much less mass. [Rare constant lists](controls.md#a-counterexample-to-retaining-a-fixed-center) defeat the fixed-center bound even under the cap.

## Upper bounds and failure tests

[Interrupted scans](controls.md) · `e5ef1e8d1ec29ef360f9dfb17912a268a0162355`. For $`q`$ computable in polynomial time in $`\log(k+2)`$ from the header, predicting the previous bit and correcting $`E`$ wrong predictions takes $`O(p^2+Eqp)`$ total time on the format. This changes [the budget layout](../tape-reuse-budget/layout.md) at `246b67851ecfad4019ede5a162c1198b5893edb8` by replaying just the interrupted prefix. Before all data, or immediately before each block, early selectors cost $`O(p^2)`$ from blank. Guessing and checking one bit per block also costs $`O(p^2)`$ on every branch. Any such computable $`q=o(p)`$ permits exact answers in $`o(kp^2)`$ worst-case time on the test lengths. The fixed-fraction qualification is necessary.

[Actual visits](visits.md) · `9bc447e8112bd0b252c4b8382df0dc9b03126587`. Two four-input tests each remove precisely the incorrect corner if the raw movement or offset filter is applied without recording its selection. The side counts separate the corners. A second test includes selector-dependent target locations, holds, ties and variable draw counts.

## External comparison

* [Hoory, Linial and Wigderson, Construction 8.1 and Theorem 8.2](https://www.ias.edu/sites/default/files/math/csdm/05-06/shoory_expander_graphs_and_their_applications.pdf#page=69) describe the full Margulis–Gabber–Galil graph and Fourier method. Removing rows changes the available shear comparisons. The strip conclusion is a large-set expansion property in the sense of [Khukhro, Li, Vigolo and Zhang, v1, Definition 2.5](https://arxiv.org/pdf/1910.13320v1#page=7). The graph is connected since horizontal unit paths stay in a row and column zero connects consecutive rows. Bounded degree turns our two-color edge estimate into a vertex boundary estimate at every fixed positive density.
* [Böckenhauer and coauthors, extended abstract, Lemma 2 and Theorem 2](https://citeseerx.ist.psu.edu/document?doi=e56ff36f96e6eeb467e0957920e6ec2ce657188a&repid=rep1&type=pdf#page=8) already give the known-history string-guessing volume. We weight it by posterior mass. The new task is to get the predictors and their cost when the machine owes no predictions.
* [Viola, Theory of Computing 18 (2022), Theorem 2.2 and Section 3](https://theoryofcomputing.org/articles/v018a010/v018a010.pdf#page=6) certifies a canonical boundary per range in a branching-program simulation. [REUSE forecast](../tape-reuse-forecast/result.md) at `0287adade6b4d6b149edc7a4a756ca2f7bfaa4ad` supplies the weighted signed calculation for selectors after all data, with bisection by movement counts. Here feedback is interleaved with the data and no target of a block is visible at prediction time.

Searches covered the shared index, induced shear graphs, asymptotic expansion, string guessing with known history and boundary verification. The S2AG CS v2 snapshot of 10 November 2026, arXiv release 316 through 25 December and Crossref-to-arXiv linkage of July 2026 are partial. Some historical vectors were stale. The asymptotic expansion preprint lacked an S2AG match and the survey and guessing entries had empty outgoing reference lists locally. Numbering for string guessing refers to the extended abstract. Priority for the combination remains open.

## Reproduction and decision

From here use

```sh
python3 -B formal.py
python3 -B strip.py
python3 -B attacks.py
python3 -B replay.py
python3 -B visits.py
```

Lean 4.19.0 with sibling mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` checks two frequency lemmas, error-pattern injection, conditional weighting and aggregation of the movement charges. Axioms are `propext`, `Classical.choice` and `Quot.sound`. I also replayed the [forecast formal checks](../tape-reuse-forecast/formal.py) and [filter tests](../tape-reuse-forecast/filters.py). The geometric and tape arguments and resource bounds remain hand proofs. Finite checks include 129,541 bisections, 1,194,123 vertical routes, 525,348 tree and word pairs, 105,416 interrupted layouts and 8,948 record classes. Independent review is pending.

**Decision.** Retain the fixed-fraction separation. For independent review first test vertical routing at composite moduli and the conditional tree argument when a bit changes all later work. A transfer beyond the test requires a source with cancellation under the same tape records and a paid early strategy on that source. The result makes no circuit-table or complexity-class claim.
