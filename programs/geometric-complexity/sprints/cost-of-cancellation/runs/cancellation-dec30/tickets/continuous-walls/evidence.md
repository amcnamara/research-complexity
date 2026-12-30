# Evidence and scope of the continuous contact tests

These are author deductions for the [slack obligation](../../../../../../OBLIGATIONS.md) in [the assigned sprint](../../../../SPRINT.md). Parent revision `663628d156324a360a8616f0441af114a80999f9`. The claims concern one positive lift on the whole fractional assignment family at one split, exact supports, unrestricted real coefficients, equations free, an arbitrary common addition and all fixed word and translation columns. No bit cost, error allowance or verification procedure is part of the lower bound. Random choices are counting measures on exact test prices and queries. The positive lift, its projection and column preimages are fixed over these prices. Patch and multiplier choices may be adaptive at ties. Formal checks and finite experiments below do not give independent review.

## Internal dependencies and differences

* [Continuous wall criterion (17)–(19)](../dense-mixtures/walls.md) at the parent supplies the comparison to minimum all-column width up to $O(D)$ inequalities. The direct [contact argument](contact.md) also treats the unbounded outer lift without truncation. The full-price lifting of a translated sum implies the restricted test. The converse in the parent gives containment and exact tested supports. It need not give a global identity or a small negative lift.
* [Directional incidences](../dense-mixtures/directions.md) and [hidden dimension from markers](../dense-mixtures/markers.md) at the parent are comparisons. The new arguments treat rows leaving the tight set on compatible flags, a fixed map shared by all child patches, and dependencies lost on those rows. The predecessor marker count is on the **column** side. [Equations (19)–(23)](coordinates.md) use changes of **row** multipliers and their joint span over a parent, even on a fixed slice.
* The numerical results use [the conditioned positive representation argument](../dense-mixtures/contrast.md) at the parent. Its per-cell steps (21)–(24) explain the large-sign-cell bound. [The multilevel proof](levels.md) supplies the median, entropy, recovery and almost-everywhere steps, with explicit changed parameters. Conditioning is on the actual positive wall certificates. The [finite menu ceiling](../dense-mixtures/contraction.md) and [tiny contrast threshold example](../dense-mixtures/thresholds.md) do not provide one full continuous representation. No compactness of redesigns is assumed. [The compatible neighborhood](compatible.md) uses ordinary cone duality as in [the earlier paired test](../paired-slack/cone.md) at `78a4dee43789f983ea8a8558456de85fb10e7b5c`.
* [Local incidence (4)](../merged-fan/incidence.md) at `22cc23392be8a8e262e0ec59a5f2b373c78cb35a` charges complete bases over an edge of the full binary hull. [The basis-cover result](../wall-bases/result.md) at `a2a8a71b338d3bbf07d7e7921c1cef3a39d51ec0` treats block separation with exceptional rows and dimensions. Their models and exponents differ. Neither result is an input to the new inequalities.

## Primary comparisons

| Source and locator | What it establishes and what changes here |
|---|---|
| [Fiorini, Kaibel, Pashkovich and Theis v2, Theorem 2.12](https://arxiv.org/pdf/1111.0444v2#page=10), [journal record](https://doi.org/10.1016/j.disc.2012.09.015) | For dimension above one the rectangle covering number is the smallest Boolean lattice size parameter for embedding the face lattice. The explicit [product realization](incidence.md) retains this order information and also retains linear comparison data separately on each compatible family. The incompatible changes of coordinates do not combine. |
| [Grande, Padrol and Sanyal v2, Theorem 1.1](https://arxiv.org/pdf/1601.02416v2#page=1), [journal record](https://doi.org/10.1007/s00454-017-9925-4) | The ordinary hypersimplex has extension complexity $2n$ for $n\ge6$ and $2\le k\le n-2$. Their realization questions concern that family. No value for the independent box follows. |
| [Goemans, Theorem 3](https://math.mit.edu/%7Egoemans/PAPERS/permutahedron.pdf#page=4), [journal record](https://doi.org/10.1007/s10107-014-0757-1) | Sorting networks give permutahedron lifts. The [uniform comparison](incidence.md) uses variable sorted outputs and three such relations as in the parent's [uniform proof](../dense-mixtures/uniform.md). The sorting network size theorem is an external premise for the counting-order upper bound there. |
| [Brugger v2, §4.2, Theorem 3](https://arxiv.org/pdf/1911.01541v2#page=7), [journal record](https://doi.org/10.1016/j.orl.2021.11.006) | For one graphic zonotope and the specified slack matrix the hyperplane separation bound is at most four. The estimates here concern common representations as the weights vary and separate the simultaneous selectors. No improvement to that separation bound is claimed. |
| [Clifford, Grønlund and Larsen v1, Theorem 3](https://arxiv.org/pdf/1504.01836v1#page=8), [FOCS record](https://doi.org/10.1109/FOCS.2015.71) | The online matrix-vector lower bound uses finite fields and storage cells of bounded bits. Our dictionaries are arbitrary real functions, but nonnegative representations with zero losses at simultaneous ties are required. No probe bound is imported. |
| [Kaibel and Pashkovich, Proposition 2 and Corollary 1](https://arxiv.org/pdf/1011.3597#page=5), [IPCO record](https://doi.org/10.1007/978-3-642-20807-2_23), [later chapter](https://doi.org/10.1007/978-3-642-38189-8_4) and [Bogomolov, Fiorini, Maksimenko and Pashkovich v2, Lemma 1](https://arxiv.org/pdf/1401.8138v2#page=3), [journal record](https://doi.org/10.1007/s00454-015-9682-1) | Reflection relations and the logarithmic lift of the consecutive-integer parabola polygon are prior. [The subdivision control](refinement.md) uses their construction per weight and separately distinguishes the fractional selector choices. |
| [Black, Hertrich, Kober and Loho v1, Theorems 1.1–1.3](https://arxiv.org/pdf/2610.15909v1#page=2) | The ordinary versus virtual separation uses an odd-component family. The existence and polygon bounds do not specify this continuous family of contacts or the unrestricted positive-side cost on them. |

## Search limitations

Searched the program, cumulative history, public semantic index and offline academic graph with combinations of face lattices, graphical zonotopes, realization, extension complexity, contact incidence, normal cones, nonnegative rank, entropy and reflection relations. Followed the program's [citation comparison](../../../../PRIOR-ART.md) and the parent's [source checks](../dense-mixtures/evidence.md). Public search and primary pages were checked separately for recent or missing work. These are leads and model comparisons. Priority remains open.

The local [academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph) reported S2AG CS v2 dated 2026-11-10 with abstract coverage from 2018, citing years from 2020 and CS endpoints, arXiv 316 with local updates through 2026-12-29, and Crossref to arXiv 2026-07. The following are counts obtained under both preprint and DOI identifiers where resolved. They overlap across providers and editions. A dash means no resolved record in that layer.

| Work | S2AG citations / references | Crossref citations / references |
|---|---|---|
| `1111.0444` | 20 / 0 | 7 / 8 |
| `1601.02416` | 2 / 0 | 0 / 3 |
| Goemans journal DOI | 35 / 0 | — / 2 |
| `1911.01541` | 2 / 0 | 0 / 0 |
| `1504.01836` | 16 / 0 | 0 / 0 |
| `1011.3597` and IPCO | 8 / 0 | 0 / 0 |
| `1401.8138` | 2 / 0 | 0 / 0 |
| `2610.15909` | 0 / 20 | 0 / — |

The later reflection chapter had one outgoing Crossref match and no resolved S2AG record. The Brugger DOI did not resolve in the checked graph. A separate Goemans preprint and later edition of the Black et al. work were not established. The local OpenAlex supplement had twelve incoming links on the cyclic polytope paper. At the time of checking, the shared index still had pending PDF requests for `1111.0444`, `1011.3597` and `1504.01836`, an OpenAlex request for `1111.0444` and an S2 request for `1011.3597`. An S2 refresh for `1401.8138` showed failure. Preprint texts on the public site were available for the primary checks. Missing editions and links preclude an absence claim.

## Replay

From the repository root use the pinned Lean 4.19.0 installation and the local Mathlib build.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/continuous-walls
for f in "$`d"/*.py; do python3 -B "`$f" || exit 1; done
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  for f in ../"$d"/*.lean; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$f" || exit 1
  done
)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

* [Flag.lean](Flag.lean) checks removal of zero terms, disjoint releases and the large-step averaging implication. [Median.lean](Median.lean) checks existence of the balancing value at a positive-mass median and the finite weighted covariance bound at a fixed past. All five `#print axioms` results contain only `propext`, `Classical.choice` and `Quot.sound`. Neither the polyhedral reductions, existence of the orders, volume estimates, entropy arguments, support recovery nor asymptotic claims have been fully formalized.
* [flag_check.py](flag_check.py) checks 1,080 step and edge evaluations and 1,536 ideals. On 24 orders the two minimum miss counts are both **8**. An earlier elimination loop at `f18f0a0935f035dfb5eb7fb167458b0a09fea114` read the old row after replacement and reported 12. The new split test caught this. The correction at `67724f57c77c81eab109310b64b59830d2b0bf93` also checks the corrected answer against integer determinants independently. The analytic argument uses neither computed number.
* [splits.py](splits.py) uses exact rational rank on nine sizes and 592 connected splits. The biased split in (17) retained full rank in all nine cases. Half-split losses in lexicographic order on $2\le p,q\le4$ were $2,2,3,2,0,0,3,0,0$.
* [templates.py](templates.py) checks three templates of sizes $6,8,6$, with $25,34,64$ possible ideals and $28,56,230$ deepest orientations respectively.
* [fractional.py](fractional.py) checks 2,592 guarded losses at contrasts $1/2$ and $`10^{-20}`$, with the selector-separating segment tests. Its five partitions of a four-level grid give 306 cells and 430 nonzero median corrections. The triangular covariance checks use fractions. The scalar entropy comparison alone uses floating logarithms and exponentials with tolerance $`10^{-12}`$.

These tests check arithmetic and examples only. The primary falsification cases are the [compatible control](compatible.md), [equal-incidence realization](incidence.md), [ordinary assignment lift](cycles.md) and [irrelevant refinement](refinement.md). The best grouped certificates, over every redesign, remain the first uncontrolled resource.
