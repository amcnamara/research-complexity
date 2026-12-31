# Verification of the nested charge obstruction

[Chain](chain.md) · [Numerical extension](weights.md) · [Earlier raw loss test](loss.md). All conclusions are author results. No verdict from an independent reviewer is assumed.

## Coverage

The unrestricted order of $`V(n)`$ is unchanged. The proof tests whether a **lower-bound certificate** can get its cubic total specifically by successive tightness on all later tested points. The argument permits all real coefficients, affine outputs, unbounded fibers, and arbitrary separate choices of the two lifts. All products in (7) are tested against the same block including the nonwinning translated points selected for it. No identity of physical rows between the two lifts is needed. Padding to $`(Q+R,2R)`$ uses the new negative count of at most $a+b$, still subcubic under the hypothesis. The same argument then applies to every new factorization and every allowed ordered test.

A way to falsify applicability is to produce an earlier price with positive slack on a later point. For example a raw mask charging cell $11$ at a mixed position excludes a column realizing that cell. A later price at another position can tie on this same column. Regardless of translation the earlier positive slack is at least the earlier raw gap. The rectangular argument in [the reviewed calculation](../../../../../mixed-faces/runs/mixed-faces-dec30/tickets/mf-check-motion/review.md) at `51e6e77b0b2c627ae057b44989fa2db1a1259c69` allows such overlap. Conversely equalities only on selected preimages of a hidden row, with no price reading, give no triangular minor of the raw matrix. The [first obstruction](loss.md) at `29b2db345cf8324df8792b8e6fdc860aa4c20dd3` separately tests common translations without requiring triangularity.

## Arithmetic and formal checks

[charge.py](charge.py) uses exact integers and rational numbers. It checks 112 vanishing cross entries against disjointness, 3,000 sampling probabilities against the rectangle argument, and 73,728 product entries in the signed test. The latter uses six columns with successively separated positive coordinate ratios and 32 real linear readings, including negative coefficients. All 64 subsets and six choices of test are checked for each reading. There are up to two exceptional entries per row, 16 exceptional zeros and five near cancellations. The checks include domination, the ratio estimate on other selected columns, and the exact mean on exceptional entries. These finite cases do not test the length threshold of the external theorem.

[Charge.lean](Charge.lean) checks disjointness from a cross zero, the contradiction at the sampling threshold, uniqueness of a comparable pair, the product comparison after eliminating the coefficient magnitudes, the effect of signed weights and the final averaging contradiction. The six `#print axioms` lists contain only `propext`, `Classical.choice` and `Quot.sound` in Lean 4.19.0 with trust zero and warnings fatal. The LP argument, rank sum, subspace selection, interpretation of these scalar inequalities, the external theorem and the asymptotic conclusions remain outside the formal checks.

```sh
t=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-transfer
python3 -B "$t/charge.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Charge.lean")
node graph/github_math.cjs "$t/chain.md" "$t/weights.md" "$t/verification.md"
node --test graph/test_markdown_math.cjs
```

## Attribution

The [first source record](checks.md) covers the earlier mixed test, support bounds and offline snapshots. [The numerical source record](weights.md#source-and-status) states the two primary comparisons and the exact external dependency P1. P1 is used **only** for the general numerical claim. This work asks how many raw columns can receive substantial signed weight at fixed rank, and then uses the triangular rank sum across the same physical lifts.

Additional semantic and lexical searches included `fractional rectangle support rank`, `dominated rank one` and `pseudo-geometric subsequence`. The offline scholar index was queried for rectangle covering, self-scaled bounds and universality of vector sequences. For Fawzi and Parrilo, both the preprint and journal identifiers resolved to the same S2AG item, with eight incoming and no outgoing matches in that slice. Crossref had four incoming and one outgoing. Both citation directions for Pór's preprint found four incoming Crossref matches, no outgoing matches and no S2AG identifier. No corresponding journal identifier surfaced. Public searches covered fixed rank, signed separation, rectangle covers, Pór's theorem and potential corrections. I checked [the primary weight test](https://arxiv.org/pdf/1404.3240v1#page=6) and [the vector theorem](https://arxiv.org/pdf/1805.07197v1#page=2). The source comparison is incomplete, especially outside computer science. No priority conclusion follows.
