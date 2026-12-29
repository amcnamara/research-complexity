# Verification and source boundaries

## Replay

Run from the checkout root with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. These are independent files. The local command uses the sibling Mathlib installation.

```sh
set -e
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-independent-bins
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
for name in Dimensions Crossings Pooling Leakage
do
    (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$name.lean")
done
for name in dimensions crossings pooling leakage
do
    python3 -B "$d/$name.py"
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

All sixteen `#print axioms` reports use subsets of `propext`, `Classical.choice` and `Quot.sound`. All four Python controls use the standard library with assertions enabled. The sizes below describe finite tests of the scalable arguments.

| Proof and computation | Formal coverage | Finite checks |
|---|---|---|
| [Dimensions](Dimensions.lean) and [data paths](dimensions.py) | Local dimension recovery, odd sums in a coset, monotonicity of support | 2,016 two-bit layouts, a cancellation witness, 24,750 local alternatives |
| [Crossings](Crossings.lean) and [grids](crossings.py) | Charging two events, products meeting a pair of changes, discrepancy from independence, two injective projections | 19,404 monotone grid pairs, 225 product corrections, 490 ordered grids, 5,525 diagonals |
| [Pooling](Pooling.lean) and [selection](pooling.py) | Two minimal zeros force a first axis, cardinality at the first permitted point, three permitted products, interval of interference, error absorption | 49,989 families with overlap budgets, 1,968 grouped constructions, all 980 antichains on three ternary coordinates |
| [Leakage](Leakage.lean) and [thresholds](leakage.py) | A column of hits charged to the candidate, moment estimate, failure step limit, grouped Cauchy-Schwarz inequality | 286,300 assignments of permitted minima and hit subsets, 122,472 split comparisons, 69,904 group sizes, 357,904 threshold trials |

The finite controls work on reduced alphabets, order grids or scores. They do not instantiate the asymptotic ordered graph or enumerate general circuits. The socket placements, hard-law existence, conditioning, gate ledger, dependence on scale and application to the complete decision are hand arguments. In particular no Lean file claims to formalize the three lower inputs, the entire receiver or either endpoint.

## Comparison to prior work

* The law, two charges, threshold folding and final receiver use the [relative comparison](../../reports/2026-12-29-014629-two-laws.md) at `286ea4a5045cc5bb4b229b3f4002f02ecc89fc5b`. The previous [control and parity law](../l3-weak-guards/law.md) and [computed-bin test](../l3-weak-guards/computed.md) are fixed at `f66132a6eb37430e34608bad61d558f500c8b1bb`. That construction held a large combined count fixed. [The new alternative](dimensions.md) projects the payload before testing affine dimensions. [The two-sequence comparison](crossings.md) uses the *intersection* of veto changes forced by two failure substitutions, then tests sensitivity to alternative raw counts. There is no reduction to communication or a restriction on signs of literals in a continuation.
* [Mackworth, 1977, pp. 104–106](https://www.cs.ubc.ca/`mack/Publications/AI77.pdf#page=6) gives the revision and iteration principle for arc consistency. [Bessiere, Katsirelos, Narodytska and Walsh, IJCAI 2009, Theorem 2](https://ijcai.org/proceedings/2009/0076.pdf#page=4) and [the arXiv text](https://arxiv.org/pdf/0905.3757#page=4) relate decompositions of a consistency checker to monotone circuits. The positive support rounds here are elementary unrollings. Their exact effect on the data layouts and their possible loss for cancelling marginal coefficients require separate proofs.
* [Kardeş v1, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) give a positive clipped interval construction with an exponent depending on width and a fixed saving for total increasing functions. The [regional calculation](../../reports/2026-12-29-013129-game.md#why-changing-the-sweep-alone-cannot-improve-this-test) at `50c4c316df3d81fbb0cbc62e5b0a60cdf82dd815` applies the recursion on logarithmically many local variables. The [rank construction](../l3-merge/gates.md#local-lists-ranks-and-signed-consistency) at `27896986554cbc30c260a9548d2489eaf730a204` supplies the affine dimension precedent. Keep the [prior source audit](../l3-prior/sources.md) at `95936cd9c54e2411219628f3c54511442cc9fa6c` for inversion complexity, clipping and lifting. The required output never drops from a forced one to a forced zero on an increasing chain of these closures. Equation (16) instead concerns the actual NOT-input words on descending sequences.
* The optional second internal sweep uses [Chuzhoy and Nimavat v2, Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=3) with four copies in the [reviewed sparse placement](../l3-review-band/placement.md) at `eaf79faedb8adf3edb909bf08cb5a9e0538ff0e5`. This is a fixed-degree, fixed-expansion application of the stated minor theorem. The main equal-length pooling experiments do not use that extra placement.
* Coloring by longest chain is [Mirsky's dual decomposition, 1971, pp. 876–877](https://daiwz.net/course/disc_math/2023/Mirsky.pdf#page=2). The absolute mixed difference sum in (6) is grid variation as in [Aistleitner and Dick, eqs. (15)–(17)](https://arxiv.org/pdf/1406.0230#page=8). The uses here are finite and proved directly. The arm charge in [the masking test](leakage.md) and its [threshold version](thresholds.md) concern the errors of the individual candidates, including errors suppressed by a different veto in the final decision. The comparison requires both the geometric estimate and the directed distributional estimate for each actual positive circuit.

## Search scope

Searched 29 December 2026 UTC. The [shared index](../../../../../../../../graph/knowledge/README.md#academic-graph) reported S2AG CS v2 of 10 November 2026, arXiv metadata through 25 December 2026 and Crossref to arXiv of July 2026. S2AG here is limited to within-subset edges with citing year at least 2020. Used `python3.13 -B graph/ontology.py scholar find` with titles for consistency in networks of relations, circuit complexity and decompositions, inversion complexity monotone circuits, and antichains monotone grids veto. Used `scholar cite` in both directions with a two-result display limit.

* Mackworth's DOI `10.1016/0004-3702(77)90007-8` and arXiv `0905.3757` plus its arXiv DOI resolved. The filtered graph reported 132 and 16 S2AG citing records respectively and no returned S2AG references. Compared the primary texts above.
* Checked `1901.09349` and its arXiv DOI, `1406.0230` and `10.4064/aa167-2-4`. The graph returned 7 and 25 S2AG citing papers respectively and no S2AG references. Neither `10.2307/2316481` nor `10.1080/00029890.1971.11992886` for Mirsky resolved in that subset. Checked the original statement. For `2612.00464` the index resolved arXiv and the 26 December OpenAlex update but no S2AG corpus ID. Used v1 directly. The ECCC download did not yield searchable theorem text here. Alternate versions and full citation coverage remain unresolved.
* Used lexical program and semantic searches on `arc consistency rank monotone`, `positive circuit veto simultaneous descending sweeps` and `matching monotone veto signed continuations`. The program search included the live run. The combined local index warned it was stale and ranked unrelated ancestral veto and arc records. Checked the shared-negation source files directly for rank, positive propagation, changing tests and aggregation. Prior results cited above carry the original costs. The claims about this installation, the sharp thresholds and their limits are deductions here, with priority open.
