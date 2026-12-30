# Independent check of conditional loss and outer approximation

[Independent proof](proof.md) · [Audit of the parent argument](audit.md) · [Exact stress tests](stress.py)

## Verdicts

**(i) Confirmed.** For a fixed identity $`C_n+Q=R`$ and fixed split, the probability in [Switches, (5)](../outside-switches/switches.md#3-loss-theorem) is at most $`2^{2b-h(t-k_*)L}`$ for each $`1\le h\le N`$ at total loss at most $`\rho/(128b^3P\,2^L)`$. One outside price is shared by the selected cells. That price, the set of cells and each permitted primary may all depend on the array. The proof allows the entire maximizing face and all remaining ties. The full support identity, the lift of $R$ with $b$ inequalities, independent uniform array entries and the displayed bank and selector score are essential inputs to the argument. The bound can exceed one.

**(ii) Confirmed separately.** In [Averages, (1)–(3)](../outside-switches/averages.md#1-a-finite-family-of-bounded-prices), fix all primaries and target anchors once. For any containing polytope $T$ with lift size $`B\ge1`$ and $`2B\lt N(t-k_*)L`$, some array has

```math
 h_T(z_A/2^L)-h_K(z_A/2^L)
 \gt \frac{\gamma\rho}{128B^3P\,2^{2L}} .
```

This uses containment, the prescribed positive Minkowski weights and fixed translations. The cost $B$ controls the outer slack rows. The original cost $b$ controls the conditional width via $`k_*`$ and $`\rho`$. No small loss in (i) is assumed in (ii). The two arguments share a geometric obstruction but use different lifted endpoints.

Both verdicts use the exact setup in [statements 1 and 3](../outside-switches/statement.md), including $`t\gt k_*`$, real lifts with free equations and possibly unbounded fibers, and every unordered product coordinate. No representation of $Q$ is required. This review gives no verdict on the separated-column construction, exact-retention strengthening, rank variants, asymptotic costs, preimage rules or priority.

**First gap.** A lift of $R$ need not recover the negative average at the tested precision. High losses can occur without a charge of fresh inequalities for every switch. A useful next test would keep the same lift and change which labels are outside, tracking whether the same inequalities can pay for all the changes at the stated tolerance.

## Independence and sources

The supervisor linked [outside-switches](../outside-switches/result.md) after its sole publication of the full result. After freezing I used that closure revision `7a9cbc9d6caf8092e0927421b75843deb5023e85`, also identified in the [supervisor alignment](../../reports/2026-12-30-171502-conditional-loss.md). The default pin matched the full directory and [result record](../../results/outside-switches.json), 16 SHA-256 digests. I read the evidence with `git show` at that revision.

This is a reused reviewer after sixteen checks, with prior exposure to program and sprint records, related face, rank, slack and circuit arguments and potentially overlapping summaries. The public result includes the frozen exposure and test. New program and source access followed that freeze. I specifically tested adversarial cell and price selection, nearly tied grid values and arbitrary outer translations. After freezing, the hourly report identified determinant bases and a cube section before I read the parent. I recorded the grid-minor approach before opening its proof.

The [independent derivation](proof.md) uses two subsets of physical inequalities to approximate array parameters, including the directions lost upon projection to slack rows. It uses one cell at a time and an invertible minor of perturbed readings. The [published route](audit.md) uses a simultaneous collection of signed column differences on refined negative faces. Both yield the same count by fixing one representative per class.

## Prior work and coverage

* [Awerbuch and Kleinberg, STOC 2004, Proposition 2.2](https://www.cs.jhu.edu/~baruch/RESEARCH/Research_areas/Collaboration%2BLearning/STOC%202004/p20-awerbuch.pdf#page=4) gives the maximum-determinant basis bound. [Rothvoß, v1, pp. 5–7, Theorem 3](https://arxiv.org/pdf/1105.0036v1#page=5) uses a maximum-volume selection and rounding for binary polytopes. Here the row labels cost two subsets without discretizing the real lift. Only the tested array uses integer spacing.
* [Kaibel and Weltge, v6, equation (1) and proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) supplies the valid-set count. Both proofs need an explicit threshold argument for nonzero crosses. [Braun, Fiorini, Pokutta and Steurer, v3, Theorem 5(i)](https://arxiv.org/pdf/1204.0957v3#page=16) treats constant shifts asymptotically. The two finite verdicts use the elementary bound. The independent-set estimate for the parent's qualitative variant is unnecessary.
* [Mixed reassignment](../mixed-reassignment/packing.md) at `1be4f3e4f18aa8366245f73560a042db9d882cdc` uses a shared translating optimizer. [Conditional faces](../../reports/2026-12-30-164502-conditional-faces.md) at `af7643b6ff74f6ffe21714772d6a9b1c12266dac` averages positive faces retaining target responses. Here the old negative optimizers can differ and the fixed anchors contribute only a translation. These earlier comparisons are context.

I searched the programs, historical and public semantic indexes for conditional face losses, determinant selection, barycentric spanners and shifted disjointness. I checked both citation directions in the offline academic graph for the three preprints and published identifiers [Awerbuch–Kleinberg](https://doi.org/10.1145/1007352.1007367), [Rothvoß](https://doi.org/10.1007/s10107-012-0574-3), [Kaibel–Weltge](https://doi.org/10.1007/s00454-014-9655-9) and [Braun et al.](https://doi.org/10.1287/moor.2014.0694). The sources cover arXiv 316 with changes through 29 December 2026, S2AG CS v2 of 10 November 2026 with CS endpoints, citing years from 2020 and abstracts from 2018, July 2026 Crossref-to-arXiv data and selected updates. The S2AG slice returned no outgoing records for those four. Additional citation and PDF requests were pending, and some refreshes had failed. Older and non-CS references, recent citations, equality of editions and priority remain unresolved.

## Reproduction and limits

Run from the repository root. The last loop and the first two Python scripts replay the relevant parent files directly from the pin.

```sh
set -eo pipefail
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/check-conditional
r=7a9cbc9d6caf8092e0927421b75843deb5023e85
p=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/outside-switches
for file in payment crossings; do git show "$r:$p/$file.py" | python3 -B -; done
python3 -B "$d/stress.py"
(
cd lean
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
for f in Grid Rectangles Counting Transport; do "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean"; done
for f in Payment Lengths Averages; do git show "$r:$p/$f.lean" | "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --stdin; done
)
```

All eleven independently printed declarations passed Lean 4.19.0 with exactly `propext`, `Classical.choice` and `Quot.sound`. The thirteen printed parent declarations used subsets of the same axioms.

| Independent file | Verified implication |
| --- | --- |
| [Grid](Grid.lean) | Too many distinct grid rows with small pair errors force a square with an entrywise bounded left inverse, including the pigeonhole and cofactor steps |
| [Transport](Transport.lean) | The two parameter errors, endpoint costs, signed coefficient bounds and normalized support budget give the stated error and width estimates |
| [Rectangles](Rectangles.lean) | The valid-set count, numerical margin and perturbed nonnegative cover including the empty row give $`3^m\le (b+1)2^m`$ |
| [Counting](Counting.lean) | A projection cap on one representative's chosen cells bounds the array count and excludes a full witness at the strict outer threshold |

The geometric construction, LP multipliers, determinant and volume choices for the class labels, projection to the product face and identification of the hypotheses between files remain written arguments. The formal files do not assert the whole statements end to end.

The independent Python run used exact rational arithmetic on 882 ordered comparisons in five families, including zero weights, near dependence and a nonzero space of invisible prices. Ten projections moved the input. It checked 372 perturbed grids and 2,048 crossed readings of translated averages. These are arithmetic tests. The parent replays also reproduced 8,424 payment comparisons, 16,384 outside-word comparisons, 1,280 group ties, 7,680 individual readings and 40 signed mixtures.
