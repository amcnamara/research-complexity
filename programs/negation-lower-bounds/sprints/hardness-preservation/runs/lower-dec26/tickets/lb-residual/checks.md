# RESIDUAL handback

**Candidate method exclusion.** The [two-signal construction](residual.md) attains the independent restriction limit in surviving blocks for positive correction on unchanged data. It fixes the first two signals jointly only in the baseline upper guarantee. For the obstruction the decoder may return the answer by any positive computation on raw data and adaptive replies. The [three-cut criterion](cuts.md) and [movement price](movement.md) test exactly how this distinction affects the comparison.

**Additional lower bound.** [Many local queries](combinations.md#consequence-for-a-redesigned-circuit-on-full-k3) keeps the original $j$-NOT lower bound for K3 even with the extra operations specified there. At fixed local dependence it excludes size $`2^{\Omega(\log n\sqrt{\log\log n})}`$ up to a sufficiently small constant in the exponent. This is a statement about operations allowed at the opening budget. It does not improve $j$, establish the larger HC budget in this model, or settle the [original comparison](../../../../../../../negation-bounds.md). The [parallel HC transfer](https://github.com/amcnamara/research-complexity/blob/533d860dced24293b086eba38cea5f084440c972/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth/bound.md) is separate.

**Next decision.** Check the [pinning lemma](seed.md) and the replacement for many intersecting supports before reusing the larger-basis claim. For unrestricted elimination, the concrete unresolved case is a query whose data coordinates are themselves many different previously computed signals. A proof needs to charge their joint positive cost. Granting an arbitrary Boolean table on all those signals at unit cost would trivialize the test. Direct internal access to a nonmonotone continuation also escapes the first obstruction. There is no new numerical lower budget or class conclusion here.

## Reproduction and formal coverage

From the checkout root use

```sh
d=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual
python3 -B "$d/replay.py"
python3 -B "$d/clip.py"
for name in Cuts Score Clip
do
  (cd lean && `/.elan/bin/lean -t0 -DwarningAsError=true "../$`d/`$name.lean")
done
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```

[Two-signal replay](replay.py) covers 1,152 comparisons, 336 legal tests of the one-call construction, 408 finite inclusion-exclusion comparisons and 1,378 distinct affine supports over the field of size 53. It checks all four conditioned mismatch histories with all four surviving states, 32,768 easy control rows, 55,335 score crossings at maximal allowed drift, 10,952 calls on the OR faces, 6,656 child triples and 360 deletion minima. Small field, graph and tree parameters are independent diagnostics. They are not claimed to satisfy the asymptotic parameter choices simultaneously.

[Local-gate replay](clip.py) tests the deterministic replacement on 116,928 root input rows for three-coordinate lists. Including recursive calls and three additional examples it reaches 35,724 constant cases, 10,380 small covers, 133 disjoint selections and 538 cut checks. The toy test uses three disjoint positions and checks directions only on the corresponding low and high events. Separate exact rational tails cover 30 sizes with the actual selection rule. The asymptotic probabilities follow from the hand arguments.

Lean 4.19.0 with trust zero and warnings as errors checks the following parts. The source files include `#print axioms`.

| Source | Coverage | Axioms |
|---|---|---|
| [Cuts](Cuts.lean) | Wrapper, one-call sufficiency, both inequalities, positive proxies and propagation through adaptive queries | None for `positive` and `compareRuns`, `propext` for the rest |
| [Score](Score.lean) | Clipping, existence of a cut, per-block and aggregate dense-side cost and the excess arithmetic | `propext`, `Quot.sound`, also `Classical.choice` for `aggregate` |
| [Clip](Clip.lean) | Both interpolation directions, deterministic weight inequalities, register induction, recursion budget identity and the one-sided OR step | None for `sparse`, `dense` and `adaptive`, `propext` for `branchBudget` and `orStep`, `propext` and `Quot.sound` for `thresholds` |

The circuit semantics, physical cost accounting, graph and seed installations, conditioning, packing and asymptotic size deductions remain hand proofs. Independent review is pending.

## Prior evidence and limits of the search

Starting checkout `12d06029a8b742afed3039fd75b90b930d2a3ca0`. [The earlier one-gate interface](https://github.com/amcnamara/research-complexity/blob/12d06029a8b742afed3039fd75b90b930d2a3ca0/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-repair/interface.md) and [coordinate bound](https://github.com/amcnamara/research-complexity/blob/12d06029a8b742afed3039fd75b90b930d2a3ca0/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual/faces.md) supplied distinct starting tests. [Matching deficiency](https://github.com/amcnamara/research-complexity/blob/12d06029a8b742afed3039fd75b90b930d2a3ca0/branches/first-inversion-restrictions-preserve-the-matching-deficiency.md) depends on installing complete free submatrices. The present proof instead uses low and high parts of one seed and comparable settings in every other block. The [concurrent single-cut result](https://github.com/amcnamara/research-complexity/blob/23e4d67b648fc05d7930a0f725c8522d9c15f678/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy/copies.md) prompted the combination test. The [shared comparison](https://github.com/amcnamara/research-complexity/blob/71b866ef57964fd83517c1373d40da46d361d282/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/address.md) uses the same majority sweep.

* [Kardeş v1, 30 November 2026](https://arxiv.org/abs/2612.00464), preprint, §§2–3 and Theorem 5.2. The inspected PDF matched the [manuscript ledger](https://github.com/amcnamara/research-complexity/blob/12d06029a8b742afed3039fd75b90b930d2a3ca0/metrics/2026-12-25-circuits/documents.tsv). Use the two mismatch signs, seed parameters and HC restriction, with the ordinary circuit premise only for the optional conditional completion.
* [Cavalar, Kumar and Rossman, Algorithmica 2022](https://doi.org/10.1007/s00453-022-01000-3) is the published approximation input. The [v2 text](https://arxiv.org/abs/2012.03883v2) supplies the specific lemmas in [the seed proof](seed.md#the-external-approximation-input). The pinning, conditioning and replacement estimates here are deductions.
* [Cruz, TR26-361, December 2026, Lemma 1 and Theorem 2](https://eccc.weizmann.ac.il/report/2026/361/download/#page=2) already gives the disjoint OR reduction. I inspected the indexed report, with intermittent access to the ECCC landing page. The larger-basis statement needs the additional closure argument and clipped-gate bound. [Fathi v1, 23 December 2026](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8), working paper, Lemma 7, Proposition 89 and Theorems 90 and 104, was checked in indexed pages 8, 82–84 and 93–94. Direct Zenodo access was incomplete. The matching theorems permit preprocessing with a different call-count and layer dependence. [Sheshadri v2, §10](https://arxiv.org/pdf/2608.07611v2#page=29) also charges changes in negation transcripts. No claim of novelty for transcript ordering, the sweep, the CKR approximations or the OR reduction.

I searched program and historical records, semantic and full-text indexes, academic titles, references, citations and web sources on negation elimination, local projections, adaptive correction, sparse and dense tests, and Harnik–Raz restrictions. Some vector collections were stale. The offline S2AG CS snapshot is dated 10 November 2026 with citing papers from 2020, Crossref-to-arXiv through July 2026 and arXiv changes through 25 December 2026. I checked the CKR and Kardeş DOI and arXiv identifiers, the Fathi record and the [local citation ledger](https://github.com/amcnamara/research-complexity/blob/12d06029a8b742afed3039fd75b90b930d2a3ca0/metrics/2026-12-25-circuits/citations.tsv). The local graph had no S2AG corpus identifier for the recent Kardeş and Fathi items. Coverage of newer work and parallel proofs is incomplete. Priority remains open.
