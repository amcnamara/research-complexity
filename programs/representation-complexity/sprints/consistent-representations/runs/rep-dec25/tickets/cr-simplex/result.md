# A linear list for the parity simplex and a square-root list for a plane

DEPEND · `cr-simplex` · `reuse` · 26 December 2026 UTC. Candidate hand proof. Independent review and literature priority remain open.

## Decision

**Order $`\sqrt n`$ cannot attain the requested error on the simplex.** On three disjoint blocks of $n$ signs, record the three negative-count parities as bits. Take the target uniform on the words in the specified four cells. The [bounds (1) and (2)](simplex.md#decision) at `0d9a4bb25aae424787e878254bd6708e5960c621` give the following comparison at whole-word TV $`1/100`$.

| Cells | Minimum labels | Fixed address bits |
|---|---|---|
| Simplex $`000,001,010,100`$ | $`\Theta(n)`$ | $`\log_2 n+O(1)`$ |
| Affine plane $`000,011,101,110`$ | $`\Theta(\sqrt n)`$ | $`\tfrac12\log_2 n+O(1)`$ |

One label from one prechosen list selects a normalized exponential of a real quadratic on all visible signs, including limits. Probabilities, fields, strengths and all within-block and cross-block interactions may be chosen jointly and redesigned by label. No auxiliary sites, observations or free shared seed. The upper bounds work with finite coefficients. The results charge list length, leaving computation, precision, learning and entropy optimization separate.

The same distinction holds throughout the 70 four-cell supports, with 56 simplexes and 14 planes. The masses alone are identical up to permutation. Their placement relative to the parity equations changes the label order. This resolves the [nonaffine test](../cr-dyadic/result.md#replay) at `aaabbdc977f00eb62b9914c37165222975d143b7`. I worked on that predecessor and predicted linear cost here. The competing prediction was that arbitrary dense components might improve on grouping the cells in pairs.

## How the obstruction works

For each of the four desired cells choose a parity equation whose plane contains that cell and excludes the other three desired cells. In any weighted component cap the desired words at their target probabilities and subtract the **full** mass of the three other cells in that plane. The [conditional comparison (3)](simplex.md#a-comparison-inside-one-plane) bounds this excess by $`2b_n^3\sqrt{3n-1}`$, with $`b_n=2^{-n}\binom n{\lfloor n/2\rfloor}`$. All four tests use the same list. Each outside cell occurs in precisely three comparisons, so for TV $`\epsilon`$ they imply

```math
 1-4\epsilon \le 8K b_n^3\sqrt{3n-1}.
```

Pair two words with the same full parity label. Fixing their disagreement set cancels every quadratic term crossing that set. In each product apply the [reviewer's signed row lemma](../cr-pairing/induction.md#the-product-step-from-a-row-estimate) at `25c4fde753344fcd173c3b4d536c6317efa3e761` **within each of two parts** determined by the chosen equation. This costs a factor two, absorbed by the [earlier scale inequality](../cr-four-marks/quarter.md#closing-the-bound) at `7130a9f469c0eea16bf9a34d2cc3aff63afe410c`. The current proof rederives the needed inequality. It never assumes that conditioning on a parity or marginalizing some signs preserves the quadratic family. The [earlier review](../cr-pairing/review.md) covers the half-mass estimate and its original application only.

The [supervisor's pair construction](../../reports/2026-12-26-060558-three.md#use-two-parity-cells-per-group) at `2074e0753552c4a63dc9e6a80fa44363ed196a09` supplies the matching upper bound. Pairing costs two integer counts per group. A plane takes just one. I replayed [the seven-block table](../../reports/2026-12-26-065058-seven.md) and [its exact checks](../../reports/seven_marks.py) at `f2350308b4063a0cc998b585376b7f51ac6aeed9`, recovering TV $`139/16384`$. That construction prices a different profile. The simplex has distance $`1/4`$ from mixtures of uniform planes. Its distance alone would exclude only those mixtures.

## How much a shorter list can save

For the same simplex, [the sharpness calculation (6)](transition.md) at `40f23bd713ced8a160210d40bf2e2a39fd72ce10` gives

```math
 K_n(\epsilon)=\Theta\!\left(\sqrt n+n(1/4-\epsilon)\right),
 \qquad 1/100\le\epsilon\le1/4 .
```

The constants are uniform even for varying tolerance. Every sublinear list has TV at least $`1/4-o(1)`$. At equality a square-root list suffices. The construction averages truncated counts over translations that preserve the defining plane. This restores the four plane cell masses exactly in the ideal list and keeps every supported word below the target. Spending additional labels on selected two-count tuples then improves TV by order $`1/n`$ per additional label in the regime where that cost dominates. Each translation and tuple is paid for. Finite penalties fit the remaining slack.

## External comparison

[Montúfar and Morton, v5, Theorem 3.7](https://arxiv.org/pdf/1206.0387v5#page=12) bound strong modes for mixtures of product laws. The distinction is reversed as a diagnostic here. The simplex has no strong mode because every supported word has a one-sign neighbor with the same probability. Every supported word of the even-total plane is a strong mode because one flip leaves the plane. A visible quadratic can already concentrate on an entire count slice. The product-component hypothesis fails.

[Montúfar, v4, Lemma 4](https://arxiv.org/pdf/1008.0204v4#page=6) bounds exact family inclusion by coverings. Our test allows fixed positive error on a specified target and needs an estimate on weighted overlap. The cancellation in a doubled Ising energy is established algebra, as in [Chayes, Machta and Redner, equation (13)](https://arxiv.org/pdf/cond-mat/9806312#page=7) and [the prior agreement split](../../../../../../../../metrics/information-dec20/i20-mix-positive.md#two-independent-copies-and-their-agreement-mask) at `5fc541532cb50f44fc8da04dab026bef7dd4bf18`. The application here is the comparison within one parity equation and the use of several such equations on the same list.

I searched the program and historical records, scholarly titles, public papers and citations under nonaffine parity cells, quadratic mixtures, strong modes, parity distributions and agreement masks. Some semantic vectors were stale. The local sources included S2AG CS dated 10 November 2026, Crossref-to-arXiv of July 2026 and arXiv metadata through 25 December. The December 23 OpenAlex snapshot returned seven citing records for Montúfar's mixture paper. The local S2AG lookup had no resolved corpus ID for it. This leaves priority open.

## Verification and replay

* Run `python3 -B -W error simplex_check.py` here. [The principal checks](simplex_check.py) at `2e0ad8320b45c73bac86834675179e19f5601fa8` cover every four-cell support, all 28 pair fibers, seven sharp factor-two examples and 100 further arbitrary products. They tested 165 quadratic scores through nine sites, including ties, dense mixed signs and empty blocks. All 1,540 even cuts, 23,058 product comparisons, 764,827 cell and cap comparisons and 2,310 squared tests passed. The replay computes TV exactly for ten finite lists covering both targets at lengths one through five.
* Run `python3 -B -W error transition_check.py`. [The threshold checks](transition_check.py) use eight block lengths from 32 to 201 and six gains per length. All 48 tests passed. Twenty of the 32 plane windows discard positive mass. These checks compute translated cell masses, pointwise density bounds, retained fiber sizes and the resulting ideal TV with explicit penalty slack. Both scripts use standard-library exact arithmetic and ran with Python 3.14.0. They are finite tests.
* From the Mathlib environment run `sh /absolute/path/to/cr-simplex/check_lean.sh`. The [runner](check_lean.sh) builds the sibling [PairCut.lean](../cr-pairing/PairCut.lean) in a temporary directory. The file matches the review revision. The runner then checks [Simplex.lean](Simplex.lean). The two new files are at `d51d9286df218dcc421da2b0b6ee1d16c4fe9650`. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` passed with trust zero and warnings as errors. The seven imported and five new printed declarations use only `propext`, `Classical.choice` and `Quot.sound`. The new file checks relabeling, restriction, the product inequality after relabeling, pairing given the enumeration premise and the four-test arithmetic. The parity instantiation, enumeration, quadratic factorization, induction, TV application, constructions and uniform tradeoff remain hand proofs.

**Next decision.** Independently check (3)–(5), especially the translation of right labels, the negative mass in each part and the exceptional cuts. The result decides this four-cell comparison. The broader `reuse` obligation still lacks a criterion for general profiles. A distinct test would ask whether distance from mixtures of uniform planes forces a linear price on three blocks with unequal positive cell masses when the tested plane comparisons have no fixed excess.
