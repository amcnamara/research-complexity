# Dependencies, comparisons and replay

## Local proof dependencies

* [Hidden payments, equations (2)–(4)](../../reports/2026-12-30-093827-hidden-payments.md) at `1c7abd7e9dd893c5ed20c993b38329caf076f9e7` assumes a table at every completion. [The split test](../payload-parts/splits.md) at `5e5b8a309cc519c5654923cc491c9f79b0e37a88` compares minima of two summands over a lifted set with a minimum over legal splits. [The selection lower bound (15)](../payload-parts/selection.md) at `bc3232d0799bc571b3c1b7b582ca565d66afaa3c` prices a relation required to give **only legal splits**. Our implication needs just one retained minimizing completion per price. The obstruction to this implication's premise uses the actual checked gates.
* The direct new comparison combines [the checked height](../paired-slack/mixtures.md#a-linear-test-at-exact-evaluations-of-maxima) at `78a4dee43789f983ea8a8558456de85fb10e7b5c`, [the clipped decisions](../dense-mixtures/thresholds.md#a-short-certificate-for-all-selectors-together) at `663628d156324a360a8616f0441af114a80999f9` and [the wing](../overlapping-columns/ties.md) and [phase rule](../overlapping-columns/chords.md) at `d7fe044e5952f3a7bb0bf08daf3a3dd2079c81f5`. The direct diagonal proof rederives the gate estimate and the wing construction. It only needs the margin and payment assumptions. The **upper** comparisons for unrestricted redesign take the long chord property as given and specialize [the previous gluing proof](../overlapping-columns/overlap.md).
* The change of embedding in [the record test](records.md) also uses [contraction](../dense-mixtures/contraction.md) and [the bare consequence of (20)](../dense-mixtures/contrast.md) at `663628d156324a360a8616f0441af114a80999f9`. Compare the scoped [finite-menu review](../check-finite-box/review.md) at `e5ed1e52779830593c1ee3ad8331f7b0903cd0c5` and [dense review](../check-dense/review.md) at `4db23f33a857f0f106d51c23b520aa7f1006587b`. Those reviews do not cover the present deductions.
* [Conditional means](means.md) uses the previous **candidate** [fiber](../overlapping-columns/fiber.md), [numerical estimate](../overlapping-columns/rank.md) and [label refinement](../overlapping-columns/adaptive.md) at `d7fe044e5952f3a7bb0bf08daf3a3dd2079c81f5`. The prior [finite weak-order review](../check-weak-orders/proof.md) at `710d22e34ad66c3e29647e178080609295ce4cae` concerns the earlier finite whole-assignment case. The mixture identity has a local precursor in [the preceding sprint](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/small-defect/mixtures.md#why-integer-averages-are-sufficient) at `452cfbe541bef72b3225ee5e2f5cf9a73078505a`. Equations (24)–(27) use one prescribed test law, its conditional means and convexity of the legal relation to isolate the source width. The diagonal obstruction and the sandwich (20) do not need the fiber lower bound.

## Closest public statements

* Hertrich and Loho, [v4, Theorem 4.1 and Proposition 4.2](https://arxiv.org/pdf/2411.03006v4#page=12), [published version](https://doi.org/10.1137/25M180130X), give a network conversion for a whole support with virtual size at most four times network size. Here the signed switches perform a specific test at accepted heights on a partial family. We use the **drop** in that height along hidden fibers. Black, Hertrich, Kober and Loho, [v1, Theorem 1.1](https://arxiv.org/pdf/2610.15909v1#page=2), exhibit exponential ordinary size and polynomial virtual size for the odd-component family. Thus resorting to an ordinary lower bound requires a separate reduction such as (14).
* Braun, Fiorini, Pokutta and Steurer, [v3, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7), [published version](https://doi.org/10.1287/moor.2014.0694), give the nested-pair comparison with nonnegative rank up to one. Here the equality and column conventions make it necessary to carry every translated loss through the operation. The LP argument in (10)–(12) does this explicitly.
* Spjøtvold, Tøndel and Johansen, [IFAC 2005, Theorem 11](https://torarnj.folk.ntnu.no/Spjotvold_Tondel_Johansen_IFAC_2005.pdf), [publication](https://doi.org/10.3182/20050703-6-CZ-1902.00903), establish continuity of the optimizer selected by their Algorithm 3 for a multiparametric LP. Their selection has no requirement to lie in an additional closed union of retained pieces. Our free-segment example has continuous optima and no continuous selection of good ones.
* The closed cover facts are classical. Compare [Komiya, 1994](https://doi.org/10.1007/BF01215383) via Frick and Zerbib, [v2, Theorem 1.1](https://arxiv.org/pdf/1710.07722v2#page=2), [publication](https://doi.org/10.1007/s00493-018-3891-1), and the Lebesgue covering theorem stated by Vander Woude, Dixon, Pavan, Radcliffe and Vinodchandran, [v1, Theorem 1.6](https://arxiv.org/pdf/2306.12593v1#page=4). The translated cube uses identical covers in each color. The step particular to this test is forcing all prefix patterns in each prescribed order among **minimizing completions**, then comparing their supports. The single common-phase diagonal proof needs only connectedness.

## Search limits

Compared the [program source register](../../../../../../LITERATURE.md), [sprint comparison](../../../../PRIOR-ART.md) at `d4db31edbfa303d83a1a78e3e0998a5a488641fb`, [hour-five report](../../reports/2026-12-30-095327-hour-05.md) at `6666dd56874e61832f1ba4fcb2b5dfb761a42e2e`, published research history and the academic graph on 2026-12-30. Used literal and semantic retrieval across the program and public indexes, title and abstract discovery, online primary statements and searches for subsequent work. Terms included optimizing hidden payments, multiparametric linear programming, continuous selection, tied rounding, virtual extension complexity, translated slacks, common point, Jensen gap, polytopal KKMS and cube covering dimension. Semantic results were noisy. Priority is open.

The local snapshot reported S2AG CS v2 2026-11-10, citing years from 2020, abstracts from 2018, Crossref to arXiv through 2026-07, and 316 arXiv updates with a metadata window through 2026-12-29. Local incoming and outgoing counts from `scholar cite --all` follow. A dash means no resolved count. Matching identifiers and providers can overlap.

| Preprint | DOI checked | S2AG in / out | Crossref in / out |
|---|---|---|---|
| 2411.03006 | 10.1137/25M180130X | 12 / 45 preprint, DOI unresolved | 4 / 0 preprint, — / 0 DOI |
| 2610.15909 | — | 0 / 20 | 0 / — |
| 1204.0957 | 10.1287/moor.2014.0694 | 17 / 0 | 1 / 0 |
| — | 10.3182/20050703-6-CZ-1902.00903 | — / — | — / 0 |
| — | 10.1007/BF01215383 | — / — | — / 0 |
| 1710.07722 | 10.1007/s00493-018-3891-1 | 4 / 0 | 0 / 1 |
| 2306.12593 | — | — / — | 0 / — |

The two virtual network identifiers also had supplemental S2 and OpenAlex records, including 23 incoming OpenAlex records on the DOI. Braun and coauthors had 66 incoming OpenAlex records. At the coverage check, refresh or retrieval requests for the IFAC publication, 2306.12593 and 1710.07722 remained pending. The cited results were checked online in the linked texts, with Komiya's antecedent identified through Frick and Zerbib. Equivalence of versions has not been independently checked.

## Replay

From the checkout root with the pinned Lean 4.19.0 and Mathlib cache,

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/minimizing-completions
python3 -B "$d/tables.py"
python3 -B "$d/rounding.py"
python3 -B "$d/means.py"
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

* [Tables](tables.py) passed 204800 translated entries on the reset example, including 102400 with a tied segment and 81920 losing evaluations. Two distinct presentations give one repeated sum per column grid and use a single fixed column. It also checked 5120 active embeddings, and 2970 primal and dual pairings on a separate two-box example with a free equation. Of these 2929 translations lose. Nine of the 17 sampled parameters admit multiple sampled minimizing completions and two admit multiple optimal dual presentations.
* [Rounding](rounding.py) checked the actual reverse gate costs of 3952 pairs of binary searches with 7456 first-gate charges, using exact arithmetic. It checked 204 zero cut losses and 234 admissible **initial** phase readings on a tied diagonal, and the prefix mixture calculation for 873 orderings through dimension six. The phase test is local to the free coordinates. It does not test retention of all other raw expressions.
* [Means](means.py) checked 429 choices maximizing at conditional means, including 54 groups with positive completion excess and 104 with a positive separately paid term. An early test let integer division introduce floating-point values. The corrected test starts sums and box endpoints with rational values and checks the type of each hidden variable.
* [Height](Height.lean) proves the weighted check inequality, its finite sum, the support gap bookkeeping, the two possible indices, the abstract diagonal obstruction on a preconnected set with closed sublevel projections, and the clipping slack bound. [Transfer](Transfer.lean) verifies the dual contraction and column identities, common-winner implication, reset payment and chord inequalities. [Means](Means.lean) verifies the conditional sum comparison given mean optimality and legality, the offset subtraction and the scalar midpoint estimate. All 15 lemmas passed and their `#print axioms` reported only `propext`, `Classical.choice` and `Quot.sound`.

These are author checks. In particular there is no full formalization of the polyhedral and topological reductions, contraction analysis, entropy estimates or asymptotic conclusions.
