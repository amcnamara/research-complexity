# Reversal counts on adjacent walls cannot be added

**Decision for `signed` · REUSE · author candidate.** A comparison that changes its strict choice on one open wall can serve many incident walls through the same limiting prices. The same phenomenon persists when a long route feeds a comparison with negative influence. Charging each physical maximum once gives **no diverging factor over $`D\log D`$ from these observations alone**. The unrestricted cost of the correlation support remains open.

| Test | Finding | Limitation |
|---|---|---|
| [Prescribe the walls](common.md) | At any three specified incident edges of $`C_n`$, one set of $`\Omega(D\log D)`$ IDs reverses through their common triangle seams in every locally exact graph of size $`O(D\log D)`$. One exposed join works for a much larger star. | These IDs can include comparisons that do not affect the edge jump. |
| [Keep a large endpoint face](reserve.md) | The work strictly separating records and the work still tied inside the endpoint face have complementary leading counts. At hypothetical near-equality the same two outer records can serve every short request with nearly all gates reversing after inner perturbations. | The near-equality hypothesis is unproved. Inner perturbations may vary with the request. |
| [Require deep paths](deep.md) | For polynomial size, one pair reverses $`\Omega_p(n/\log n)`$ common IDs, each with this many preceding and following maxima along paths to actual negative influence. | Path lengths can overlap. Negative probes can differ by gate. |
| [Test arbitrary redesign and a real pivot](routes.md) | A binary cardinality join forces order $`d\log d`$ shared reversals even at minimum cost of the same order. A projected matching graph has nonzero summed path coefficients at one genuine pivot across all the spokes. | The coefficient statement is for that implementation. The [long-chain variant](deep.md#a-long-path-still-need-not-be-paid-per-wall) even admits one common center-winning negative probe. |

All proofs use one fixed deterministic graph for each size, all real prices under the indicated local or global hypotheses, signed affine operations, arbitrary sharing and one unit per physical binary maximum. The choice of witnesses may follow the graph. No oracle, auxiliary randomness or adaptive comparison queries are part of the cost. Random choices in the proofs establish existence. Under uniform finite absolute error on all prices, the local statements concern the homogeneous graph. Strict signs transfer to the original graph on sufficiently distant rays. There is no claim on an arbitrary finite approximation box.

**First missing implication.** No argument forces the intervening paths to use sufficiently many different gates after reconvergence and redesign. As a distinct next test, bound the rank of the joint changes transmitted through *successive cuts of the same graph* when both the input and the output comparison rows vary across a family of walls. Track direct affine bypasses. A cut that sees one common scalar chain can have rank one even when many individual path coefficients are nonzero. A useful lower bound must force disjoint paid labels across the cuts or bound how often a label can supply independent changes. Test against the marked sorter in [the control](deep.md) before adding any ranks.

## Where this changes the existing arguments

* [FAN's strict oppositions](../merged-fan/reversals.md) at `42e6ad27fc609c811288e93dcfa5b6c69aaf32fa` are the immediate parent. Using different prices and limits per edge does not decide intersection. [The earlier path comparison](../path-overlap/paths.md) at `d595ed4ce80757cff5f9c23e3901fcc1180b1510` requires changes of independent tied rows. The strict comparisons here can recur even at a single unchanged receiving slot.
* [The weighted orders](../scalar-records/blocks.md) at `9f502ec5368aaa2bdb8b3c03918d33f8b8bcf59e` supply the leading count. The two tail counters preserve it outside an entire endpoint face. [The cardinality projection](../../reports/2026-12-30-045327-startup.md) at `a87172cab578d9420cabbd9796f929329804ba3e` already uses sorting and squared size. We encode the height in binary and use the join to make large shared reversals necessary under redesign.
* [The record estimates](../finite-reversal/records.md) at `d695eebc7040c9d1398bb9eda75d984de7c96303` and [simultaneous masks](../../reports/2026-12-30-060827-wall-cost.md) at `729aa48d4576ab3ba5e43497f0b6244b46152ebc` are inputs, including the bounded differences argument. The latter permits unrelated lists. The stronger restriction here fixes two outer records for all subsequent wall requests. [The integer wall result](../finite-reversal/wall.md) at `e91f87a55d1f24518afcc3ce6e1be9ac4420c209` has the different advantage of a finite error domain.
* [The partial padding and square method](../uniform-cost/sensitivities.md) and [finite menu test](../uniform-cost/finite.md) at `4448b49025b64b90868e8493df51e546f64e0346` precede [the proper ancestor bound](../negative-ancestors/correlation.md) at `843d0341ae2f8f07409ac326cd3ef5f4eb6196c0`. The latter obtains larger rank over a union of tests. Our finite list only needs pointwise agreement by one shallow graph. Repeated independent trials let exponentially many such graphs become linear at once. This gives a single reversing pair on every chosen wall. [The related control](../negative-ancestors/coupled.md) at `ffd22137fa1b7a29b4ae83b0640fb5c6c6c8c846` addresses many base faces at one edge under a matching premise. Our controls address many edges and use ordinary sorting networks.

## Primary comparisons and coverage

* Deza, Laurent and Poljak, [The Cut Cone III, Corollary 2.5](https://pure.uvt.nl/ws/portalfiles/portal/1216097/ConeIII.pdf#page=5), give three-neighborliness of the cut polytope. With a root, its cut coordinates are singles and $`x_i+x_j-2x_ix_j`$. We also give the direct triangle proof. Three-neighborliness alone provides no comparison assignments.
* Alon, [Theorem 1.1(ii) and Proposition 1.2](https://web.math.princeton.edu/~nalon/PDFS/gp.pdf#page=2), and Alon, Grytczuk, Kisielewicz and Przesławski, [v4, Corollary 1](https://arxiv.org/pdf/2212.05133v4#page=2) ([journal](https://doi.org/10.1016/j.ejc.2023.103797)), bound complete bounded-multiplicity biclique covers. The geometric step supplies opposition on actual shared labels despite ties. The [later near-dimension construction](https://arxiv.org/abs/2508.20648) concerns the extremal string problem.
* Hertrich and Loho, [v4, Theorem 4.1](https://arxiv.org/pdf/2411.03006v4#page=12) ([journal](https://doi.org/10.1137/25M180130X)), compare neural and virtual extension complexity. Our use requires a negative support confined to specified ancestors and derives that padding directly. [Kaibel and Weltge, v6, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3) ([journal](https://doi.org/10.1007/s00454-014-9655-9)) supply the ordinary lower bound only after intersecting the translated slices. A large positive summand alone need not have large residual cost.
* [Ajtai, Komlós and Szemerédi](https://doi.org/10.1145/800061.808726) supply the sorting bound. The comparator count was checked in [Goemans, pages 3–4](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=3) ([journal](https://doi.org/10.1007/s10107-014-0757-1)). His Theorem 3 concerns a lift from a sorting network. The signed coefficient test here uses the two actual wires at each comparator.

On 30 December 2026 UTC, local semantic searches in programs and the full research history used strict comparison reversals, adjacent walls, shared comparisons, tied pivots, cardinality sorting and square restrictions. The academic graph used arXiv snapshot 316 with updates through 29 December, S2AG CS release 10 November 2026 with restricted fields and citation years, and July 2026 Crossref links to arXiv. Title and both citation directions were checked for the above box, lift and sorting sources by available identifiers, including arXiv `2212.05133`, `2301.06485`, `2402.02199`, `2508.20648`, `1307.3543`, `2411.03006` and the corresponding known journal identifiers. Searches also used `10.1007/BF02350631` and `10.1007/978-1-4614-7254-4_2`. The offline results are partial. Some older papers returned no indexed references, the SIAM DOI used OpenAlex for citing works, and shared requests for box papers were pending during the check. External searches and the cited texts supplied the statement locators. Journal numbering was not checked against every preprint, and the original AKS proof was not audited. Literature priority is unresolved.

## Replay

From the repository root use the following commands. The named Markdown files separate theorem inputs, finite experiments and Lean coverage. The result has no independent verdict.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/wall-reversals
for name in join routes tail deep; do python3 -B "$d/$name.py" || exit 1; done
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for name in Join Guard Budget Residual; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$name.lean" || exit 1
  done
)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
