# Comparisons and verification

All principal statements here are author arguments pending independent review. Priority is unresolved. In particular the sampling approximation, entropy inequalities and seven-product identity are established tools. The new claims concern what they imply for the same paired factors and what survives changing both terms.

## Closest comparisons

| Input | What was checked | Difference in this test |
|---|---|---|
| [Brugger v2, §4.2 (7)–(9) and Theorem 3](https://arxiv.org/pdf/1911.01541v2#page=7), [journal identifier](https://doi.org/10.1016/j.orl.2021.11.006) | A matrix of edge weights determines one graphical zonotope. The hyperplane separation bound on the canonical matrix is at most four. | The simultaneous coefficient tests change all edge weights at once and reuse each matrix at every selector. The [positive representation](contrast.md) bounds width via conditioned sign variation. No claim of a larger hyperplane separation bound. |
| [Goemans, Theorem 3 and following paragraph](https://math.mit.edu/%7Egoemans/PAPERS/permutahedron.pdf#page=4), [published identifier](https://doi.org/10.1007/s10107-014-0757-1) | Sorting networks give short permutahedron lifts. The article cites the linear times logarithmic sorting bound. | [Three variable permutation relations](uniform.md) and [histogram aggregation](histogram.md) use these comparisons for fractional payments, also when the ordering of equally weighted labels is arbitrary. |
| [Bollobás, Theorem 3.1.2](https://www.math.ucdavis.edu/%7Edeloera/MISC/LA-BIBLIO/trunk/Bollobas/Bollobas.pdf#page=21) | Random permutation proof of the set-pairs bound in the scanned text. | [Directional test](directions.md) allows crossed orthogonality by a rank bound on the successful labels. An incidence count allows reuse. |
| [Clifford, Grønlund and Larsen v1, static result and §3](https://arxiv.org/pdf/1504.01836v1#page=5), [FOCS identifier](https://doi.org/10.1109/FOCS.2015.71) | Matrix-vector data structures over finite fields count cells of bounded bit size. | The real functions in (21) have unrestricted precision. The lower proof here uses nonnegativity, many independent inputs on a sign cell and a common column over the rows. No cell bound is transferred. |
| [Matoušek, IPL 38 (1991), 277–278](https://doi.org/10.1016/0020-0190(91)90071-O), [Gold and Sharir v2, §4, Theorem 14](https://arxiv.org/pdf/1605.08107v2#page=9), [ISAAC identifier](https://doi.org/10.4230/LIPIcs.ISAAC.2017.39) | Checked the blocking proof in Gold and Sharir's exposition. Only bibliographic coverage of the original two-page communication. | [Prefix sums](thresholds.md) insert a shared real matrix and pay for the access patterns. [Corrected scores](contraction.md) use repeated applications to a simultaneous cut comparison with a fixed relative coefficient range. |
| [Strassen, 1969, pp. 354–355](https://deltadbu.github.io/UCAS_algorithm_course/Lectures/Lec5-Matrix-Multiplication-Strassen1969.pdf#page=1), [journal identifier](https://doi.org/10.1007/BF02165411) | Seven products of signed forms in the two input blocks. | Each scalar product has one bounded integer input. The clipping implementation charges its bit tests and real tag switches in actual binary maxima. |

The reduction to a price cone at exact gate values, the scale lemma and the rules for stacking families come from [the parent](../paired-slack/result.md) at `78a4dee43789f983ea8a8558456de85fb10e7b5c`. That comparison includes [Hertrich and Loho v4, Theorem 4.1](https://arxiv.org/pdf/2411.03006v4#page=12) and the [Braun, Fiorini, Pokutta and Steurer sandwich theorem](https://arxiv.org/pdf/1204.0957#page=7). Those comparisons are inherited. The positive-only [wall](walls.md) and [compactness](limits.md) criteria here are separate derivations. The [spanning-tree control](../subtour-neighborhoods/complement.md) at `8a7a6032af3a6525bcbbbe82d976a85bda0f529a` and [incidence control](../merged-fan/incidence.md) at `22cc23392be8a8e262e0ec59a5f2b373c78cb35a` are comparisons with other author candidates. Their new conclusions are unnecessary for the proofs here.

## Search coverage

Local public, program and research-history searches included paired slack, simultaneous weights, graphical zonotopes, assignment margins, matrix-vector lower bounds, dominance product, and sign and sorting controls. Lexical and semantic retrieval are leads. The offline citation layer reported S2AG CS v2 of 2026-11-10, CS to CS from citing year 2020 with abstracts from 2018, arXiv 316 with updates through 2026-12-29, and Crossref to arXiv 2026-07. Some broader title retrieval was resource limited. Identifier checks and primary pages were used separately.

* Brugger's DOI did not resolve locally. The preprint search had two citing records and no outgoing coverage supporting a priority verdict. Goemans' DOI had 35 incoming S2AG records and two Crossref links, with no S2AG outgoing links returned. No distinct Goemans preprint identifier was established.
* Matoušek's DOI had 20 incoming S2AG records and the ISAAC DOI two. The separate arXiv identifier `1605.08107` had no local citation links in either direction. These records had no outgoing coverage in the checked layer. The Strassen DOI was unresolved there. The scanned set-pairs text has no unambiguous matching local identifier from the search.
* The FOCS and preprint records for `1504.01836` led to 16 citing records and no outgoing S2AG or Crossref links. Checking the model in the primary text is decisive for excluding a direct transfer.
* Pending requested arXiv pages at handback preparation were `1911.01541`, `1504.01836` and `1605.08107`. Pending citation requests were the Brugger, Strassen, Matoušek and ISAAC identifiers linked above. The queue is for ingestion and citation checking. The cited pages available publicly were checked independently of that ingestion. Missing links, later editions and name variants leave priority open.

## Reproduction

Run from the checkout root with `d` set as below. The Lean files are standalone checks against the pinned Lean 4.19.0 and local Mathlib build. They do not add a library target.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/dense-mixtures
for file in "$d"/*.py; do python3 -B "$file" || exit 1; done
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  for file in ../"$d"/*.lean; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$file" || exit 1
  done
)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

| Evidence | Author coverage |
|---|---|
| [Variation.lean](Variation.lean), [Histogram.lean](Histogram.lean) and [checks.py](checks.py) | Vanishing and mixed differences, tag and transfer lemmas. 5,760 adjacent differences, 24 permutations, 86,393 histogram cases, 5,953 admissible exchanges and 1,728 assignment checks. |
| [marker_check.py](marker_check.py) | Three two-phase enumerations. The perturbed images distinguish 64, 729 and 256 orders against 16, 100 and 100 uniform images. Exact projected ranks 12, 20 and 24. |
| [Thresholds.lean](Thresholds.lean) and [threshold_check.py](threshold_check.py) | Outside-pair inequality and a clipped term at its exact rank. 14,561 comparisons including exact grid ties, 6,172 positive deficits and 4,096 seven-product blocks. |
| [Contrast.lean](Contrast.lean) and [contrast_check.py](contrast_check.py) | Reverse triangular determination and the signed shift after clipping. 144 correlated sign prefixes and 2,048 reverse decodings, three order families with 1,024 tuples each, 4,096 split payments, 54 parameter choices for constants. |
| [Contraction.lean](Contraction.lean) and [contraction_check.py](contraction_check.py) | Pair inversion inequality, charge on one shore, disappearance of the large-gap term and the two-sided contraction. 3,280 exact comparisons, 6,960 maximizing cuts monitored during updates and 1,357 positive deficits. |

All 13 axiom lists contain only `propext`, `Classical.choice` and `Quot.sound`. The numerical checks use integer or rational arithmetic for the combinatorial identities, with floating-point checks of selected scalar estimates. They exercise feasible and infeasible totals. They do not construct the full lifts. The probability and entropy arguments, factor and LP conversions, network cost bounds, quantification over all real points, and assembly of the main theorems remain hand proofs.
