# Decoder evidence and scope of verification

**Status.** [The decoder theorem](decode.md), [stage tradeoff](stages.md) and the derivation of the [ordinary composition control](composition.md) are candidates. The [original review](https://github.com/amcnamara/research-complexity/blob/1f7b76a7351b3f6d2237da83da9786727c558f1d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-hall/review.md) covers the one-shape bound with the old spread parameter. The [parent decoder](https://github.com/amcnamara/research-complexity/blob/bd80e350219281af35ee57a924a27eae6c8fc5b8/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-schedule/decoder.md) is a candidate, used directly in [the first estimate](first.md). The stronger path argument (2)–(17) gives its own version of the needed estimates. It changes the permutation estimate, the placement of subpanels and the error accounting through successive gates. The [growing-deletion verdict](https://github.com/amcnamara/research-complexity/blob/b565d7efe6d2900e4d80d6704926a966510b5bdc/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-growing/review.md) enters only the separate lower control (20). No host hardness theorem is required.

## Adverse checks for review

1. **Promise versus total computation.** A negated threshold beats the promise at once. Closing only the positive or only the negative inputs still permits a one-NOT computation. In the lower bound, acceptance is needed at the assigned board, and rejection at the deficient panel board. A randomized draw need not be correct on both simultaneously. Histories are generated independently of the draw in the outer argument. Both panel dimensions must be chosen before sampling.
2. **Access to earlier wires.** Freezing the decoder comparison leaves all auxiliary answers live. Internal signs can be shared within a block. A wire leaving a block must itself meet the increasing-output condition, or one must charge the circuit that produced it to the block using it. If nonmonotone intermediate bits could be supplied for free one could supply every negated raw edge using separate one-NOT blocks. This defeats the conclusion by ordinary polynomial matching with both signs.
3. **Concentration.** The weight of exposed vertices in (2) must be re-estimated at $`n^{5/4}`$. For (7)–(9) the two denominators differ, a random panel restricts only rows, and the uniform reference law can lose columns after every assignment. Balancing the two shores by equal numbers preserves deficiency one. The bound on single-column mass in (7) protects arbitrary earlier column images. Disjoint panels take care of rows.
4. **Errors under nesting.** Check the factors for the retained leaf size in (16) and the fixed failing leaf in the last part of [the induction](induction.md#complete-the-induction-at-the-positive-circuit). They are different operations. The generator count is charged separately in (3). The induction permits a fresh family-dependent panel choice at a *single* extra input. The eventual zero label collects all qualifying records, independently of the family used to prove their existence.
5. **Cost.** The path product is a necessary test for recovery. It does not implement all replies in that budget. In (20) the hard examples are disjoint and apply at infinitely many lengths. In (21) absorption of one-word blocks must preserve sharing and the new size must fit (17). The two stated scales have the required slack. No sharp stage bound is asserted for an arbitrarily slowly diverging ratio $`k\log n/\log N`$.

## Finite replay

Run from the repository root with Python 3.14.0 and the standard library.

```sh
python3 -B programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-decode/replay.py
```

The [replay](replay.py) prints

```text
boards, yes, downward no, clips, roots (512, 247, 178, 9728, 2048)
odd cuts, ordered pairs, output falls, words (512, 729, 179, 7)
joint tables, shifted cuts (2688, 3430)
law, prescriptions, products, moments, exclusions (91, 198, 2112, 228, 2445)
panel steps, negatives, rank falls (1440, 5760, 1064)
permutations, completions (720, 8640)
parameter levels 32
```

* Enumerate all three-by-three boards with shape two. Check both one-sided controls, the local missing signs, and every intermediate merge for budgets one through four. The small matching truth table is the OR over six permutations. A complement is shared across the split tests at each depth of a merge.
* Test two increasing blocks in parallel, another increasing block consuming both, and a nonmonotone output with three NOTs and reconverging wires. Check all comparison words, including the missing one, for all six-bit inputs. Every odd cut is increasing across all ordered pairs even though the output falls on 179 of them. Use the same network in two successive panels after one anchor and test the precise inclusions and cut implications. History counts include repetitions.
* Test (19) at widths $`(1,0,3,2)`$, every rank and reply and every proposed sum. Test shifted cuts beneath a true upper tail in (20). Separately complete partial bijections on two shores with deficient rows restricted to four of six positions. Every permutation has equal multiplicity.
* For (6)–(9), take a dependent distribution on 91 pairs of sets on six rows and eight columns. Use exact rational arithmetic for the prescription masses, balanced ratios, previous-union expansion and moment inequalities at orders one, two, five and 256. For every two-row panel try every set of up to four forbidden columns against the actual marginal bound. These small numbers check local identities, without requiring the asymptotic panel sizes or extrapolating any failure probability from the finite law. The last line checks exponent arithmetic and the first 32 numerical choices of the induction parameters.

## Lean coverage

Use [Decode.lean](Decode.lean) in a Lake project at Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Point `MATH_WORKSPACE` to that project and run from the research root.

```sh
file="$PWD/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-decode/Decode.lean"
(cd "$MATH_WORKSPACE" && lake env lean -t0 -DwarningAsError=true "$file")
```

All ten declarations in `HallDecode` compiled with these `#print axioms` results.

| Declarations | Scope | Axioms |
|---|---|---|
| `avoidColumns`, `manyGood` | Union charge for any fixed excluded columns and existence from the mean number of good panels | `propext`, `Classical.choice`, `Quot.sound` |
| `countFalls`, `hit`, `noRecovery` | Count strict decreases, obtain a hit under the equal-rank implication, and contradict the four-times-rank experiment from its assumed probability inequalities | `propext`, `Classical.choice`, `Quot.sound` |
| `coordinate`, `rankCost` | Reconstruction at the known sum and telescoping disjoint row charges | `propext`, `Quot.sound` |
| `shiftCuts`, `merge` | Translated cuts on the clipped rank and the two-child interval identity | `propext`, `Classical.choice`, `Quot.sound` |
| `clipMono` | Monotonicity of the clipped answer | None |

The formal statements assume their local hypotheses. Permutation spread, tree steering, conditional density and concentration, the circuit interpretation of the hypotheses, all asymptotic bounds and gate counts remain hand proofs.

## Source comparison

* [Fathi, Lemma 7, Theorem 9 and Proposition 11, pp. 8–11](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf?download=1) supply the transcript comparison, addition on disjoint ballots and a common rank. Formula (19) uses the coordinate reconstructions before the outer rule, allowing an ordinary nonmonotone decoder. Formula (20) uses the disjoint addition argument. [Theorems 90 and 104, pp. 83 and 94](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=83) constrain specific increasing scores with a weight sandwich. Our inputs can be arbitrary total increasing functions with the stated implementation costs. The consulted 245-page PDF has SHA-256 `45d5ef2ff93d7d3ee5ed7b8c8db35dd3ceea352d321aad378d9ee7d0eec6236c`.
* [Sheshadri, v2 `10, Theorem 17 (35)](https://arxiv.org/pdf/2608.07611v2#page=30) conditions on a common prefix for a randomized OR of independent copies. [Cruz, TR26-361](https://eccc.weizmann.ac.il/report/2026/361/) gives a deterministic extraction from disjoint copies. The [program comparison](https://github.com/amcnamara/research-complexity/blob/3a6af8ee3c5a2f55246b3597c352acba68792440/metrics/2026-12-25-circuits/README.md#follow-up-screen) also records the packing and alternate gate models. Our charge uses nested rows on shared columns and new conditional estimates at the block outputs. No numerical improvement to the published bounds for ordinary circuits on their respective functions is claimed.
* [Kardeş, v1, Lemma 5.1, p. 10](https://arxiv.org/pdf/2612.00464v1#page=10) gives positive weight clips. Singletons and threshold bisection give the upper construction in (21). [Jukna and Lingas, STACS 2019](https://drops.dagstuhl.de/storage/00lipics/lipics-vol126-stacs2019/LIPIcs.STACS.2019.41/LIPIcs.STACS.2019.41.pdf#page=1) count distinct negated literals in syntactic De Morgan terms. Even one internal complemented OR can have many such literals. That width differs from the block condition here.
* [Krajíček and Oliveira, `2, p. 5](https://arxiv.org/pdf/1704.06241#page=5) require correct behavior for every allowed sequence of monotone oracle functions and control rectangle locality. The [earlier translation](https://github.com/amcnamara/research-complexity/blob/a24d83cfe662a51c8434b60d36ae68fb8dbb4922/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-oracles/transfer.md) explains the locality issue for adaptive subgraph calls. Here the actual functions are fixed and priced. There is no locality bound. [BAND's one-NOT study](https://github.com/amcnamara/research-complexity/blob/e23916a23cecb8b0796afe7f01c464d26b33e0fb/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-readonce/result.md) gives positive removal for structured guards. Our conclusion for Hall recovery uses no guard structure and gives no general removal procedure.

I used lexical and semantic program and literature search, the local academic graph in both citation directions and web and primary-text checks on negation-limited circuits, local oracles, matching, increasing intermediates and depth. Keys included `1704.06241`, `10.4086/cjtcs.2018.001`, `10.1016/j.jcss.2022.05.003`, `2608.07611`, `2612.00464` and `10.5281/zenodo.25582128`. Local metadata reaches 25 December 2026 for arXiv, 10 November 2026 for S2AG computer science and July 2026 for the Crossref to arXiv source. Some recent identifiers and published versions were unresolved. I excluded an unrelated local citation hit by checking the Sheshadri preprint. The ECCC downloads for TR26-361 and TR26-213 were unavailable during this pass. Their abstract-level comparisons supply no proof premise. The latter [multislice work](https://eccc.weizmann.ac.il/report/2026/213/) concerns a formula model with specified gates. Priority remains open.
