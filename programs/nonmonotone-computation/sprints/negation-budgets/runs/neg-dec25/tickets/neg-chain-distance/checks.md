# Comparison and verification

## What the supplied circuit can hide

The [shared-switch example](switch.md#both-consumers-can-matter) has maximal possible **negation width** for its output in the sense of [Jukna and Lingas, STACS 2019, Definition 1.2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol126-stacs2019/LIPIcs.STACS.2019.41/LIPIcs.STACS.2019.41.pdf#page=3). See also [the 2022 journal version](https://doi.org/10.1016/j.jcss.2022.05.003). This is a statement about that circuit's terms. The same function has polynomial positive circuits.

Use the formal DNF after pushing negation to the inputs by De Morgan's laws. The width asks, for every prime implicant, for a produced term extending it by at most the specified number of distinct negative variables. Consider the minimal positive with $`w=1`$ and exactly $`b_i`$ data ones in each block. It has weight $`d+1`$. Removing $w$ or any present data bit makes it false. No input of smaller weight passes, since the zero face requires at least $a$ data ones and $`a\ge d+1`$.

Every produced term extending this prime implicant and true at this word must use the second consumer of the NOT. Both the direct acceptance tests and the first consumer fail there. Within that term, the factor from $`\neg G`$ must contain the negative literal of **each** of the $`N-d=a`$ absent data bits. Otherwise turning on that bit would keep the factor true and also turn on $J$, hence $G$, an impossibility.

Conversely a minimal positive of weight $j$ satisfies some produced term. Its positive part must contain every one of those $j$ bits since otherwise a deletion preserves the term. No negative literal can use those positions. Thus width is at most $`n-(d+1)=a`$ for every circuit for this function, and is exactly $a$ for the displayed source. The supplied formal expansion can therefore have linear width even though the positive rewrite has width zero. No lower bound on minimum width over all circuit descriptions follows.

## Relation to prior work

* The [shared question](https://github.com/amcnamara/research-complexity/blob/f9a4649e09eb7ea32f0173fcae935389c3788a3e/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-072058-hour-03.md) tests necessity for a **specific price**. The [two one-direction identities](https://github.com/amcnamara/research-complexity/blob/b324db8a895f2e73ae287de5ba46b7959a931809/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/masks.md) come from SHARE. The [directed height and forced sets](https://github.com/amcnamara/research-complexity/blob/58cd61a82e92c7b8fd6cdb6340984c971c6802fe/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-guard/height.md) come from BAND. We use their endpoint observations for the lower comparison. No general sufficiency proof is needed here.
* The [dense example in the same BAND revision](https://github.com/amcnamara/research-complexity/blob/58cd61a82e92c7b8fd6cdb6340984c971c6802fe/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-guard/dense.md) already points to **qualitative** failure of necessity. Its unclipped intermediate guard has a polynomial full-cube implementation of the pivot test. Inside its test strip it agrees with the clipped guard, including the fixed amount of filler slack needed at any bounded height. The same lower witnesses there preclude polynomial DNF and CNF counts at any fixed height. A polynomial price would require bounded height because at unbounded heights the binomial sum eventually exceeds each prescribed fixed power on a subsequence. This observation uses the intermediate guard, with no assumption that the clipped example is solved on the whole cube. Our comparison computes the unique optimum on a different family with every input relevant, reaches limiting exponential rate one, and still gives an exponential obstruction on a second family after fractional subdivision.
* [SIGN's disjoint rows](https://github.com/amcnamara/research-complexity/blob/72dbeff567e57ba43efa514aa87ff751c368de2d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-tribes/mixed.md) combine selective edits with row completions. Its interface lower bounds concern a common template. The present sweep is an upper bound, payable even when all the frozen calls are copied. The price lower bound does not constrain the gates of another circuit.
* [Rivest, §2.6](https://people.csail.mit.edu/rivest/pubs/Riv87b.pdf#page=6) supplies the decision-list convention. The [sign comparison](sweep.md#scope-and-control) distinguishes the monotone-term terminology. [Blais et al., preprint Theorem 1.1](https://arxiv.org/pdf/1410.8420#page=3) represent functions of bounded alternation by parity or its complement applied to increasing functions. Their statement does not price positive elimination from a particular pair of branches. [Kardeş, v1, Lemma 2.1](https://arxiv.org/pdf/2612.00464v1#page=4) forces a first NOT to a constant while preserving a chosen recursive child. Here every assignment must be handled by the same resulting DAG.

**Priority is open.** I searched the program and historical indexes for one negation, replacement, monotone guards and boundary size. Some semantic searches used lexical fallback because of stale vectors. I also searched published texts and the academic graph for few negations, negation-limited circuits, bounded negation width and decision lists. The snapshot reports S2AG CS v2 of 2026-11-10 with citing years from 2020, Crossref to arXiv through 2026-07 and arXiv metadata through 2026-12-25. I sampled both citation directions under the [STACS](https://doi.org/10.4230/LIPIcs.STACS.2019.41) and [JCSS](https://doi.org/10.1016/j.jcss.2022.05.003) identifiers, [Rivest](https://doi.org/10.1023/A:1022607331053), [Guijarro et al.](https://doi.org/10.1016/S0304-3975(00)00043-8), the [Blais preprint](https://arxiv.org/abs/1410.8420) and [conference](https://doi.org/10.4230/LIPIcs.APPROX-RANDOM.2015.512) identifiers and the [Kardeş preprint](https://arxiv.org/abs/2612.00464). Only the JCSS lookup among these returned outgoing S2AG references. The Blais conference query and Kardeş query had no resolved S2AG corpus ID. The edition and citation comparison is partial.

For the additional [parity test](parity.md#a-restriction-count-for-parity), I checked the [arXiv proof](https://arxiv.org/pdf/math/0702773#page=17) and resolved the [journal record](https://doi.org/10.1007/s00037-008-0244-2). The broad local text search exceeded the temporary storage limit after finding the arXiv entry. The title lookup and both citation directions succeeded, returning four citing S2AG records and no outgoing references on this snapshot. No new bound for parity sign representations is claimed.

## Reproduction and coverage

From the repository root, with the pinned Lean 4.19.0 on the path and Python 3, run

```sh
d=programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-chain-distance
(cd lean && lean "../$d/Masks.lean" &&
  lean "../$d/Count.lean" &&
  lean "../$d/Sweep.lean" &&
  lean "../$d/Pivot.lean")
python3 -B "$d/circuits.py"
python3 -B "$d/controls.py"
python3 -B "$d/sweep_checks.py"
python3 -B "$d/parity_checks.py"
```

* [Masks.lean](Masks.lean) proves `GuardMasks.mixed` for actual conjunction and disjunction tests, with arbitrary overlap, and checks the copy-count identity `GuardMasks.cost`. [Sweep.lean](Sweep.lean) proves `GuardSweep.eliminate` by the two one-sided implications on suffixes. Both proofs take the branch order and total monotonicity as hypotheses.
* [Count.lean](Count.lean) proves `GuardCount.level` from the two directed endpoint implications, incidence degree bounds and existence of minimal witnesses. It derives the weight cutoff for every replacement witness. `GuardCount.localBound` checks the local multiplication giving (3). `GuardCount.weighted` checks double counting for integer weights and a common denominator. The argument for arbitrary real weights in [cover.md](cover.md#fractional-covers-and-adaptive-splits) is by hand.
* [Pivot.lean](Pivot.lean) checks both implications on arbitrary replies in [the parity comparison](parity.md#compatibility-with-composition), assuming the given high masks and the alternative for high words. The specialized verification and the threshold lower bound are hand proofs.
* Printed axioms are `propext` and `Quot.sound` for `cost`, `localBound` and `weighted`. The remaining five declarations also use `Classical.choice`. The concrete Boolean-lattice hypotheses, coefficient calculations, gate realizations, price optimization, width comparison and asymptotics remain hand proofs.

[circuits.py](circuits.py) evaluates the literal positive and one-NOT netlists on every input. It checks the masks of the two-face and two-bank constructions independently of the drop tests. Each individual substitution at a consumer changed the output on at least the number of words in the last column.

| Guard | Block lengths | Input bits | Source gates | Positive gates | Minimum changes |
|---|---|---:|---:|---:|---:|
| One-bit split | 3, 3 | 7 | 78 | 1,092 | 6 |
| One-bit split | 3, 5, 3 | 12 | 200 | 6,800 | 90 |
| One-bit split | 5, 5, 5 | 16 | 344 | 21,328 | 1,000 |
| Two banks | 3, 3 | 12 | 214 | 2,781 | 36 |
| Two banks | 3, 5 | 16 | 366 | 9,881 | 580 |

[controls.py](controls.py) checks (2) for all increasing three-bit $`C,J`$ and ordered increasing branches. It gets equality on 46,372 compatible cases and inequality on 20,828 failures of total monotonicity. It verifies (1) in all 3,951 applicable four-bit cases, including 3,856 at positive height. It checks the numeric price comparisons for eight block lists and both lengths at every height. For the two-bank example with two triples per bank, 130,321 subcubes meet the orientation layer, giving 919,106 subcube and height combinations. The latter check uses the derived incidence bound and does not enumerate all replacement functions on twelve bits.

[sweep_checks.py](sweep_checks.py) checks all four-rule lists on two bits with both defaults and all ordered compatible branch pairs, including empty tests and overlaps. It verifies 141,848 cases including 16,948 with alternating answers on all successive rules. On the three one-bit split lists in the table it also checks the 9, 90 and 1,000 minimum positive words on the one face and the 4, 7 and 9 absent data positions forced at each such word.

[parity_checks.py](parity_checks.py) compares the [parity construction](parity.md) with the explicit one-NOT circuits for $`m=2,3,4,5`$ on all $`7,10,13,16`$ bits respectively. Source and positive gate counts are $`(82,753)`$, $`(145,1762)`$, $`(226,3419)`$ and $`(325,5886)`$, with both pin values changing the output at each consumer. It checks the minimum allowed one replies and maximum allowed zero replies on every word. It also checks all 5,380,840 signed intersections between conjunctions and subcubes through seven variables, and the witness counts and height slack on all 882 and 18,522 faces meeting the sampling support for $`m=2,3`$. This tests the counting argument without enumerating real coefficients.
