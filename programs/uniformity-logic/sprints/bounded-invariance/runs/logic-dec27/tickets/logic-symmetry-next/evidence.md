# Sources, checks and review boundary

## Dependencies and priority

**Local inputs.** The direct proof extends the [grid, block code and blank-machine clock](https://github.com/amcnamara/research-complexity/blob/f7b97b91586ae220bc5232f376214b3cb1caca4e/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-fo/result.md) at `f7b97b91586ae220bc5232f376214b3cb1caca4e`. The additional claim here is pointwise elimination of the only remaining comparison by two inclusions on block links. We retain the old machine convention and exact constants.

The parallel route uses the [SYNTH text and stream notes](https://github.com/amcnamara/research-complexity/blob/9aca64aad798f00c6979001f80c2654646ea3a82/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-text/result.md) at `9aca64aad798f00c6979001f80c2654646ea3a82` and the [scan review](https://github.com/amcnamara/research-complexity/blob/891693dccf1ae0b6718f33834b45dce0b98a9944/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-heads/review.md) at `891693dccf1ae0b6718f33834b45dce0b98a9944`. The source supplies fully paired streams with a bound on gaps between consecutive events of the same side. The receiver accepts that interface with new guard and decoding formulas. The three-name translation and exact size proof here concern a successor in place of the auxiliary order. The review of the scan does not certify either new construction.

**Grid and text precedents.** [Benedikt and Segoufin, Proposition 3.1](https://lsv.ens-paris-saclay.fr/Publis/PAPERS/PDF/BS-jsl09.pdf#page=5) already use a string successor and the successor induced by an auxiliary order to encode computation grids on strings. [Manuel, MFCS 2010, Theorem 4(b)](https://devmanuel.github.io/papers/mfcs2010.pdf#page=11) states undecidability with three names and two successors on coloured texts. Neither global statement supplies the required increasing polynomial time map on uncoloured digraphs. For the two-variable control we use [Figueira, Theorem 1 and footnote 1](https://arxiv.org/pdf/1204.2495v3). His warning concerns the decidability proof using Manuel's Lemma 4 and distinguishes it from the undecidability statements. No proof of the direct construction relies on a satisfiability reduction from Manuel.

**Inspection and the neighboring fragment.** [Chen and Flum, Pr998, Propositions 13–14 and Lemma 17](https://ddd.uab.cat/pub/prepub/2011/hdl_2072_169261/Pr998.pdf#page=12) already compare unrestricted first-order and least fixed-point inspection with bounded acceptance. [Definition 6, equation (4) and Theorem 7 in their author text](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5) concern the deterministic, polynomial-per-description endpoint used in [the result](result.md). This is distinct from a mere bound on proof lengths.

For global successor-invariance see [Zeume and Harwath, LICS 2016, Theorem 13](https://informatik.rub.de/wp-content/uploads/Zeume/ZeumeH2016-fo2invariant.pdf#page=10), also [extended version, Theorem 6.2](https://arxiv.org/pdf/1604.05843#page=24). For counting we use the published finite satisfiability theorem for [one or two forests, LPAR 2018, Theorem 1](https://doi.org/10.29007/24fm). These are external published dependencies. The [adjacent transposition argument](https://arxiv.org/pdf/2610.20937v1#page=9) also occurs in the 2026 preprint on two-dimensional structures. We prove the substitution used here directly. The [control proof](control.md) identifies where each hypothesis applies, without requiring a decidability result for counting logic with three forests.

**Search boundary.** Compared the program and shared semantic index, searched the indexed Lean libraries for successor relations and checked primary texts. Terms included successor-invariance, two successors, satisfiability on finite texts, three variables, counting in forests and order-invariance on paths. Historical local vectors were stale. The academic index used S2AG CS v2 dated November 10, 2026 with citing years from 2020, arXiv snapshot 316 with updates through December 25, and Crossref-to-arXiv matches from July 2026. Both [publication](https://doi.org/10.1145/2933575.2933594) and preprint identifiers for Zeume and Harwath resolved to the same 13 local citing records. Manuel and the forests paper had four each. Figueira's preprint had three S2AG and two Crossref matches, with possible overlap. Reference lists for these older papers were empty in this subset. The [2026 many-successor preprint](https://arxiv.org/pdf/2610.19943#page=4) also discusses the two-forest case. No recent result for an arbitrary number of successors is needed here. Coverage is incomplete and priority is open for the particular combination of syntax, support, timing and counts.

## Replay

From the repository root with Python assertions enabled and the pinned Lean toolchain, run

```sh
t=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-next
python3 -B "$t/check_grid.py"
python3 -B "$t/check_text.py"
python3 -B "$t/boundary.py"
node graph/github_math.cjs "$t"/*.md
(
  cd lean || exit 1
  PATH="$HOME/.elan/bin:$PATH"
  for f in Shift Starts Swap
  do
    lean -t0 -DwarningAsError=true "../$t/$f.lean" || exit 1
  done
)
```

These tests evaluate supplied structures and finite variations. They do not search for computations of the source machines. The direct generator can expand very large sentence trees. The Python controls are for small descriptions with adequate recursion depth and memory. Effectivity follows from the finite substitution proofs.

| File | Checked result | Reported axioms |
| --- | --- | --- |
| [Shift.lean](Shift.lean) | `shift`, `increasing`, `equal_jump`, `canonical` | `propext`, `Quot.sound` |
| [Starts.lean](Starts.lean) | `isolated`, `exact_starts`, `initial` | `propext`, `Quot.sound` |
| [Swap.lean](Swap.lean) | `substitution` | `propext` |

The files use Lean 4.19.0 with warnings as errors. These lemmas address the indicated rank, boundary and substitution arguments. The formal results assume their respective local hypotheses. The global interpretation of the guards, machine and stream reductions, clock application and the Python implementations have no end-to-end formal verification here.

**Next decision.** Independently test the pointwise equivalence of the old and new grid sentences, including the jump across the last cell of a column. For the text proof separately challenge whether an apparent start can survive both prefix closure and alignment on a disconnected graph. Reopen the claimed equivalence if any old true order fails under its successor or if any new true instance decodes off the old path. The existence of a general inspector remains open.
