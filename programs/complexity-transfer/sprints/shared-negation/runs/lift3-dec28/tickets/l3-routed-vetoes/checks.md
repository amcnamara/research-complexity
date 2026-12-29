# Verification and source record

## Reproduction

From the checkout root, with the sibling installation of Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, run

```sh
set -e
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-routed-vetoes
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
for name in Route Persistence Branches Regions
do
    (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$name.lean")
done
for name in switches persistence branches regions
do
    python3 -B "$d/$name.py"
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

All four proof files passed. The 21 `#print axioms` reports contain only subsets of `propext`, `Classical.choice` and `Quot.sound`. All Python assertions passed.

| Files | What Lean checks | Finite controls |
|---|---|---|
| [Route](Route.lean), [switches](switches.py) | State updates, odd projection and the three indispensable coefficients | 2,048 projections, 12,800 route changes preserving local counts, 1,793 packet witnesses |
| [Persistence](Persistence.lean), [stride controls](persistence.py) | Persistent hit identity, strict rise, multiplicity at arbitrary levels, error absorption, sharp bin shift, one row of the doubled array and a real Cauchy–Schwarz step | 55,986 threshold choices, 28,017 monotone sequences with strides, 247,884 grid cells, 4,096 adaptive input and restriction pairs, 5,456 cube rows |
| [Branches](Branches.lean), [path controls](branches.py) | Sparse selection, simultaneous repair, local induction, forced parity and omission | 307 spaces, 13,120 path cases, 3,072 graphs with 172 directed returns, 16,384 single-edge additions, 196,608 selector cases, 324,408 interval cuts |
| [Regions](Regions.lean), [overlap controls](regions.py) | Monotone survival, serial deletion of eligible overlaps, projection by cardinality and branch price inequalities | 6,144 graph cases, 29,696 additions, 32 chains or cycles of dense blocks, 24,867 membership flags |

These are local proofs and finite tests. The placements, probability laws, full complex averaging, determinant and Fourier estimates, formula extension, residual receiver, graph decompositions and physical gate counts remain hand arguments. No numerical calculation samples the actual astronomical alphabet. No test constitutes an independent review of the derived theorems.

## Related work and limits of the search

The starting [two-grid result](../l3-independent-bins/result.md) at `c80a2355b02ae48f859d9c97c5b211158f274afb` established the old one- and two-generator restrictions and the escapes through three minimal cells or AND. The [relative receiver](../../reports/2026-12-29-014629-two-laws.md) and [fusion](../l3-moving-schedules/fusion.md) precede this work. The local clipping step is inherited from [the reviewed implementation](../l3-review-projections/review.md) of the [Kardeş recursion](https://arxiv.org/pdf/2612.00464v1#page=10). The [earlier joint control](../l3-weak-guards/law.md), [physical product](../l3-product/product.md) and [regional scale calculation](../l3-projected-budget/scales.md) supply the layouts or comparisons identified at their uses. Claims here concern actual veto levels, including all overlap, with a single fixed experiment for all tested banks. They neither charge a pointwise fraction of individual hits nor posit a cut inside the implementation.

The [published PRODUCT files](../l3-local-orders/cylinders.md) at `0022db2f6dd2118d215ad79b062e39f49abddaf0` contain the same classical product estimate and a threshold expansion. Their [formula argument](../l3-local-orders/formulas.md) supplies the approximation used only in the extension. The distinct steps here include a fresh restriction after adaptive term reads, the binary sign in a route carrying whole groups, and the conversion from persistent hits to a sharp veto-level bound. The proof of the basic estimate does not use the formula extension.

For primary statements and distinctions see [the correlation comparison](probes.md#relationship-to-known-estimates) and [the consistency and kernel comparison](branches.md#provenance-and-coverage). The [conference account of generalized inner product](https://doi.org/10.1145/73007.73008) and [journal record](https://doi.org/10.1016/0022-0000(92)90047-M) are antecedents of the cube bound. The latter's accessible record here was partial. The argument used in this ticket is written out. The reachability rule is a computation on functions of the given raw ports. Its observational hypothesis in (4) is specific to the random switch experiment. No imported communication theorem is assumed for arbitrary small physical gates.

Searched on 29 December 2026 UTC. The [offline index](../../../../../../../../graph/knowledge/README.md#academic-graph) reported S2AG CS v2 dated 10 November 2026, arXiv metadata through 25 December 2026, and Crossref to arXiv of July 2026. S2AG is restricted to within-subset edges with citing year at least 2020 and abstracts from 2018. Internal searches for veto counts, routed persistent hits, first vetoes, homogeneous ambiguity, unit closure and support returned leads including the earlier weak guards and coupled marginals. The legacy search shard warned it was stale. Original proofs and the published programs tree take precedence.

Used `python3.13 -B graph/ontology.py scholar find` for titles and identifiers and `scholar cite` in both directions, with one or two displayed records per source. Searched for generalized inner product, multiparty protocols, correlation bounds, singleton arc consistency, cores and leaf removal. Relevant checks included the following.

* The filtered citations for `10.1145/73007.73008` and `10.1016/0022-0000(92)90047-M` numbered 16 and 43 respectively. The index resolved `1803.04553` and its arXiv DOI, with 11 S2AG citations. The proceedings DOI `10.4230/LIPIcs.APPROX-RANDOM.2018.56` failed local resolution. The primary proceedings page and Section 4 of the preprint were checked directly.
* `2501.02653` and `10.4230/LIPIcs.ITCS.2025.68` resolved to six citing and 27 referenced S2AG papers. Checked Theorem 21 and Remark 28 in the proceedings text. Also traced `2002.08533` and `10.1007/978-3-642-22935-0_54` as neighboring comparisons. No priority inference follows from their citation coverage.
* `10.1016/0004-3702(77)90007-8`, `10.1016/j.artint.2007.09.001`, `1704.06215` with `10.1007/s00453-018-0498-2`, and `1202.6112` with `10.1016/j.ejc.2013.06.004` returned 132, 7, 4 and 19 S2AG citations respectively. No S2AG references returned for these records. Some hosted copies of singleton consistency papers were inaccessible directly. Used the primary definition in `1704.06215` and the kernel definition in Section 2.1 of `1202.6112`.

The searches are partial, including variant editions and citation trails. Priority remains open. The cited counts describe index coverage only.
