# Replay and scope of the free placement test

[Proof and cost](incidence.md) · [Independent obstruction to uniqueness in the expansion](controls.md)

## What was verified

**General argument.** The proof gives one invalid graph per $`n\ge4`$ for a lower-bound stress test. All vertex residues are legal, and the label graph is complete even with one actual unit edge in each required direction. Here unit means primitive lattice length. The same physical gate witnesses every requested incidence. The example has zero coverage of the prescribed generally positioned walls with their correct endpoint labels. Different occurrences of the same label may have different even translations.

**Formal checks.** [Patch.lean](Patch.lean) was checked under the repository pin, Lean 4.19.0, with `--trust=0` and warnings as errors.

| Declaration | Coverage |
|---|---|
| `address` and `letter` | Boolean interpretation and separation of the three thresholds. Each letter has separation at least $`3H/4`$. The upper bound $H$ uses a letter $01$, present at the first differing position. |
| `competitor` | Given the scaled literals and coordinate bounds, the selected score really is zero or the designated single. |
| `selection` | For any finite coordinate set and certified literals, the mask sums under the guard inequalities give a cap or one of the two scores. In the latter alternative both scores lose by the claimed margin against the supplied competitor. |
| `losingTie` and `interior` | With the pair contributions bounded, the pivot supplies the tie and strict loss. The stated scale bounds make the remaining coordinate and loss comparisons and both cap comparisons strict. |
| `branches` | In an additive commutative group, the two branch slopes through the shared final gates differ by exactly the signed jump. Both have the same even offset. |

The real lemmas report `propext`, `Classical.choice` and `Quot.sound`. The branch identity and [Triple.lean](Triple.lean) report only `propext`. The passage from the coordinate formulas to the whole graph, the distinctness of the perturbed forms, exposure and closure of cones, extraction of gradients, exact gate count and asymptotics are hand proofs. These files do not formalize a whole graph compiler or a lower bound for the original problem.

**Exact computation.** [incidence.py](incidence.py) builds the actual positive graph once at each tested length. For each pair it checks the integer tie and a named strictly better word. It propagates *all* maximizing formal exponents through the physical graph by integer addition and union at ties. It traces reached wires backwards and checks singleton faces before the designated maximum, the two point inputs, the exact exposed output terms, residues, primitive difference and distinct pair requests. It also checks the gate count and the incorrect parity at the first coordinate vector. There is no search for a maximizing word.

| $n$ | Gates | Shared maximum wire | Labels | Unordered pairs |
|---:|---:|---:|---:|---:|
| 4 | 1109 | 1107 | 16 | 120 |
| 5 | 1523 | 1526 | 32 | 496 |

Wire numbers include the input wires. The replay does not enumerate the entire fan. Its scope is one price per pair and the explicit failure price. The separate [control replay](controls.py) covers the even box, the star, the perfect matching collision and 255 triple sumsets.

Run from the repository root with the built sibling Mathlib packages.

```sh
set -e
d="$PWD/programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-escape"
python3 -B "$d/controls.py"
python3 -B "$d/incidence.py"
node graph/github_math.cjs "$d/controls.md" "$d/incidence.md" "$d/evidence.md"
export LEAN_PATH="$(python3 -c 'import os,pathlib; print(os.pathsep.join(str(p.resolve()) for p in pathlib.Path("../math/.lake/packages").glob("*/.lake/build/lib/lean")))')"
(cd lean && for f in Triple Patch; do
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$d/$f.lean"
done)
```

## Attribution and remaining comparisons

Repository comparisons use published files at `c691460ccd4b460f8770211cf61912e67aab2ca0`. The [brief](../../../../SPRINT.md) proposes the free incidence test, the three controls and the quasipolynomial estimate. The [transfer note, sections 1–3](../../../../TRANSFER.md) supplies the signed pair rule, unit shifts and the generic earliest-odd test. The pair rule is checked by subtracting the two output slots. None of the compiler claims is needed for the counterexample.

* The [earlier exact winner review](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-winner-count/review.md) charges physical ties using many faces of one exact winner family at a common price. Here the edge prices vary and the output disagrees with the target. The [earlier derivative comparison](../../../../../irreversible-restrictions/runs/restrictions-dec31/tickets/ir-transition/crossing.md) has a movable positive part and an exact signed support on all prices. It tracks updating derivatives across a chosen wall.
* The [binary union and sumset argument, SI-SUM](../../../../../../../../branches/sidon-interfaces.md) requires the entire decoded output set to be Sidon. The [tripling test](controls.md) at `d5cd04d4a7df7d684ccb728972799e73c62c0600` addresses [Jukna's inside condition, Theorem A](https://web.vu.lt/mif/s.jukna/tropical/sidon-inside.html) on formal integer terms. These requirements differ from a condition only on the residues of vertices.
* [Hrubeš and Yehudayoff, CCC 2021, Remark 3 and Theorem 30](https://drops.dagstuhl.de/storage/00lipics/lipics-vol200-ccc2021/LIPIcs.CCC.2021.9/LIPIcs.CCC.2021.9.pdf#page=13) already give a bivariate Newton polygon with exponentially many vertices from a linear-size monotone circuit. A polygon has cyclic adjacency. Their vertex count does not supply the complete prescribed colored incidence or control of the primitive changes here.
* The [matching comparison](controls.md#three-controls-and-their-limits) uses public preprints [Hertrich and Stargalla v2](https://arxiv.org/abs/2607.11540v2) and [Kolman, Koreček and Tiwary v1](https://arxiv.org/abs/2612.21167v1) only as conditional controls. The four-permutation collision is independent of those claims.

**Priority open.** On 31 December 2026 the comparison covered published program records, local lexical and semantic leads on winning slopes, primitive directions, shadows and Sidon sets, a bulk academic search for tropical circuits and Sidon sets, and external primary texts. The local historical index flagged staleness. Source comparisons above use pinned Git files. The academic cache reported arXiv 316 with updates through 29 December, S2AG CS v2 dated 10 November 2026 and Crossref links from July 2026. Reference and citation probes used DOI `10.1137/16M1064738`, DOI `10.4230/LIPIcs.CCC.2021.9`, arXiv `2607.11540` and arXiv `2612.21167`. The CCC DOI had no local identifier match. The first DOI lacked outgoing links in S2AG. The December arXiv record had selected OpenAlex citations dated 30 December and no S2AG corpus match. These are incomplete comparisons. There is no independent verdict or claim of first discovery here.

**Next decision.** Retire the inference based only on label incidences. A distinct test would bound the fraction of the actual prescribed wall interiors where one reached gate can be the earliest odd change, with the output labels verified on both sides. That simultaneous cost estimate remains open under unrestricted reuse.
