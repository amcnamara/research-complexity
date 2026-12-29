# Evidence for the simultaneous-change comparison

[Decision and implications](decision.md) · [pooled predictions](pool.md) · [density](squares.md) · [varying partners](partners.md) · [full upper](selector.md) · [single-change transition](singles.md).

**Candidate status.** The written proof is the basis of the result. The computation and local Lean proofs below test specific steps. This is no independent review of any new assertion. The starting revision was `e518777db7baca42620b04e0bc40378f3b479aa2`. The proof-register obligation is [compare](../../../../../../OBLIGATIONS.md). No change to the register or to the fixed family is proposed.

## What changed

* [The individual construction and obstruction](../l3-essential-arcs/decision.md) at `6912fecee8f21e58ad20b01ae53bf831c64a82ce` count single effective incidences on a common raw chain. The two-change obstruction there uses collisions forced by **that construction**. Here the first changes themselves supply a set for a second prediction, even across different trials with arbitrary recovery. The raw order can reverse across trials. It is recovered only at the first difference at an untouched source. The partner bound uses another fact, that an observed prefix containing the first effective change determines which list of later trials is available.
* [The earlier square bound](../l3-omitted-arcs/squares.md) at `212b39e6d88f33b26c9d0a94d87458b1cef65727` controls unwitnessed pairs. We keep its ordered labels and charge. We only need local abstentions on two different classes of words, controlled by the paid second trials. No equivalence between robustness of a pair and absence of its physical paths is assumed. The weighted-prefix level in [the earlier synthesis](../l3-omitted-arcs/selector.md) is retained. The extra block gates here let real matched supplies change an actual mask while the decision survives, and the final comparisons distinguish changes elsewhere. On the single-test side we extend the [marker argument](../l3-essential-arcs/recovery.md) to a shortened terminal run. The two scales and the transition in [the table](decision.md#scales-comparison-and-limits) use all these steps.
* The three inputs to [common descent](pool.md#one-chain-paid-at-a-fixed-polynomial-price) are retained exactly as in [the placement](../../reports/2026-12-29-063129-hour-seven.md) at `c68d8b7635d8257066d6dc50971722673a08d8cd`. The [original pair](../l3-review-projections/review.md) at `e19221cea2f5b9a84a12e56f9555f32cd008740c` defines the residual even if the implementation discards all its outputs. This proof uses one positive substitution and one selection of inputs for all tested versions. There is no cost model in which a trial can change the decoder, receive a fault location, or buy a second uncharged NOT list.
* [The earlier whole-output comparison](../l3-strict-words/replacement.md) at `795f2484f276be557c68f6cfc31e2359ae1b9474` and the [port-column test](../l3-interfaces/columns.md) at `f710864360bdd4f45e268026587e9a4e263757d2` supply the sign witnesses and the matrix. The [checked interval assertion](../l3-review-images/review.md) at `ae8e3b973120a86cd4d12ca768dcaa5a0c3fa39a` is used on the matrix with the identity summand, including arbitrary nullity. The [checked middle construction](../l3-review-middle/review.md) at `b91f575a9a92cafe56fc8489b8dded7c359bb4f5` supplies the historical opposing decision. Their parent pins are respectively `6e1abb0bb3a03ff070c6455ee3ab43fa0442d89f` and `adc74c64a55af2b82e0eced3c945867b1d66b938`. Neither verdict covers this adaptation. The [smaller degree conclusions](selector.md#total-price) are separately conditional on other candidates.

## Reproduction

From the repository root, with the pinned Lean toolchain and Mathlib available on `LEAN_PATH`, run

```sh
set -e
T=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets
d="$PWD/$T/l3-simultaneous-changes"
for file in pool partners selector singles
do
    python3 -B "$d/$file.py"
done
for file in Pool Selector Tail
do
    (cd lean && lean -j2 --trust=0 -DwarningAsError=true --root="$d" "$d/$file.lean")
done
node graph/github_math.cjs "$d/"*.md
```

* [pool.py](pool.py) checked 721 chains and 2,399,200 rank slots across the trial tables, including 11,885 effective first and 3,312 doubly effective incidences. The two fixed reversal examples gave six pooled lexicographic reversals. In 385 finite lists the local abstention test marked 724 words and charged 32 squares, checking endpoint and edge multiplicities.
* [partners.py](partners.py) tried 824 pools. In the binary-search part there were **zero** assigned prediction errors. This would miss the key test. The last four pools use a nine-NOT DAG with separate lists and an untouched copy of the raw bit to keep every trial strict. In each sign combination an error needs a witness from a different list. Two additional errors would have been outside the available lists. The code checks prefix identification, assignment before the digit, conservation on every word and the resulting double mismatches.
* [selector.py](selector.py) used $`(P,g,r,K)=(224,8,4,8),(512,9,5,10),(352,7,6,13)`$ with three matchings. At each raw weight it propagated all $3^r$ intervention patterns through the gated input formulas. Across 400,221 weight and intervention pairs it checked the honest order, live ranks, cumulative basic permissions, all optional masks at both special bins, weight interval, both possible span answers and the threshold for deliberate failure. The last bin can have just one weight. For $K=8,10$ it tested every nonempty set of whole-output clamps with both constants independently. At $K=13$ it tested every fully clamped suffix after the first clamp and also each isolated clamp. There were 82,016 wrong whole-output examples. The span bit is a parameter in this test. It does not enumerate the supplied host or build the asymptotic span circuit.
* [singles.py](singles.py) checked 102 lists with adjacent, nested and shuffled matchings, including extra positions after the recovery suffix. The producer and decoder tables screened 64,065,724 ordered pairs of descriptions. The 96,764 actual substitution and payload cases included 7,584 changed suffix digits. The tested descriptions included 6,436 changes at the final position.
* [Pool.lean](Pool.lean), [Selector.lean](Selector.lean) and [Tail.lean](Tail.lean) passed Lean 4.19.0 with trust zero and warnings as errors. The 16 printed declarations used only `propext`, `Classical.choice` and `Quot.sound` or subsets. Coverage includes the source order and second comparison, moment and error inequalities, sign-parametrized label conflict, identification of the first site on a prefix, mask arithmetic, positive comparisons, earliest whole-output clamp and the two short-run lemmas. The joint chain construction, global counting, list selection and realization, full physical prices and lifting premises remain written mathematics.

For dependency replay I compared the relevant directories with the above revisions and ran the following successfully. The two review scripts recover the specified historical Git objects. No later proof suffix is included by inference.

```sh
for file in l3-omitted-arcs/squares l3-omitted-arcs/selector \
    l3-essential-arcs/prediction l3-essential-arcs/selector \
    l3-essential-arcs/joint l3-review-middle/verify l3-review-images/verify
do
    python3 -B "$T/$file.py"
done
```

## Comparison with prior work

[Kim, Agrawal and Saluja, Section 3.2 and Figure 5 with Table 2](https://www.eng.auburn.edu/~vagrawal/TALKS/vd02f.pdf#page=4) exhibit jointly detectable faults among individually redundant ones. Their comparison already prevents a general inference from single-site redundancy to simultaneous redundancy. Our quantitative question allows complete redesign subject to correct trials, targets direct supplies into specified positive cones, and charges physical negations in one decision for a growing promise family. The example distinguishing $t$ from $t+1$ here is a scope test, with no priority claim for multiple-fault detection.

[Amireddy, Jayasurya and Sarma, Theorem 4.3](https://arxiv.org/pdf/2301.00136v1#page=17) turn a circuit with $k$ negations into a monotone decision tree of height $k+1$. Here the same earlier NOT can feed many ordinary and substituted cones. Counting the depth of the tree does not identify faulty prefixes across trials. [Rivest, Meyer, Kleitman, Winklmann and Spencer, Theorem 2](https://people.csail.mit.edu/rivest/pubs/RMKWS80.pdf#page=5) compare search costs under erroneous answers. That search model must recover the item and can adapt later queries. Here only one output is required, there is no erroneous-query oracle and even across different fault histories every producer must be positive in the supplied wires. Our upper can afford to vary the mask while keeping the output.

I searched local history and program evidence semantically for simultaneous substitutions, disjoint ordered negations, missing direct paths and safe erasures. I also used the scholar index for multiple redundant faults, stuck-at redundancy removal and inversion complexity. I sampled both citation directions for the search paper, the fault paper, the monotone tree preprint and related versions, feedback codes and negation limits, including `10.1145/320941.320945`, `10.1109/ASPDAC.2002.995000`, `2301.00136`, `10.1007/978-3-030-58150-3_23`, `10.1016/0022-0000(80)90014-8`, `2007.10265` and `10.1109/ACCT51235.2020.9383411`. The shared local search was stale. The CS citation sample from November 2026 has partial coverage with recent citing years, the Crossref snapshot is from July and arXiv titles run through 25 December. Some citation lists were empty or editions unresolved. This is a limited comparison. Literature priority remains open.
