# Signed control and the cost of a common addition

**Return on obligation `two`.** Use the graph with all exit labels for comparisons with cancellation. Its numerator has a fixed linear score map before the objective arrives. Each perfect matching recovers an original configuration and one extra independent choice per original bit. This accounts for every tie and charges one cube correction for the whole graph. The signed reduction is exact. The polynomial circuit for the matching primitive depends separately on the external V3 preprint.

| Test | Finding | Consequence |
|---|---|---|
| [Two-port compilation](control.md) | A graph with $`O(m^2)`$ edges and $`O(m^{3/2})`$ vertices, edge inputs copied or zero, and $2m$ binary gates outside perfect matching support | BUILD can price one fixed graph and one subtraction. To get $69m$ vertices instead, charge the ordinary menu maxima. |
| [Matching terminals](directions.md) | With $r$ third products a common linear readout of tied terminal coverage needs $`2m+2r`$ terminals on the face without actual pairs | One new flag per bit is insufficient in this model, even after arbitrary common addition. Free edge labels can bypass it. |
| [Price of all alternative labels](menus.md) | For $m$ an even square and all third products active, polynomially many polynomial-order graphs need $`m(m-1)-O(m^{3/2}\log m)`$ measurements in some graph | REUSE should charge both the direct affine edge map modulo vertex prices and the physical max gates supplying the prices. |
| [Common additions](budget.md) | With polynomial graph and alternative budgets as stated there, a summand with $d\ge1$ inequalities can change the optimized measurement cost by at most $d-1$. Cheap bipartite additions achieve $d-o(d)$ simultaneously on both terms for $`(\log m)^2\ll d\le m(m-1)`$, with $`d/(\log m)^2\to\infty`$. | RED should reject a direct inference from high rank of a supplied numerator to expensive lifts. |
| [One or a bounded number of graphs](endpoints.md) | On the two-branch bipartite example with $g$ blocks of length $k$, one graph saves order $gm$ measurements. Any fixed number at least two saves order $(g+k)m$. | The single-graph estimate and the supervisor's polynomial-list tradeoff describe different regimes. Both already occur on an easy summand. |

The [opening review](../check-boundary/review.md) at `bf4e11d21a9b9b78b14fe65f55f219932a77f82f` covers the earlier scalar control. The results above are candidates. The last three rows use the [shared measurement proof](../../reports/2026-12-29-190616-shared-prices.md) at `6398d231dad91e6669246507f8e01151770ee2cc` as a single internal input. The [branch estimate](../../reports/2026-12-29-190616-branch-prices.md) and the [original path example](../shared-ports/slices.md) are credited at the points of use. There is no priority determination. These are structural tests, with no conclusion on arbitrary lifts or a complexity-class separation.

## Can the cube be dropped?

I tested one sufficient local mechanism. Let three terminals encode the two exit flags and a parity bit by the four possible even deletion sets. Require a perfect matching after each deletion. For each pattern ask for an edge used by some matching there and by **no** matching in any of the other three patterns. Such an edge could get a parallel marked copy contributing the bit and the active products of just that pattern. Leaving the edge unmarked or unused would give bit zero. This would represent both bit choices without paying for an extra cube in this local table.

[Finite search](selector.py) found no such selector on $4,6,8,10$ vertices. Choose one witnessing matching per pattern. Discard every edge outside their union, which cannot destroy privacy. The full-set matching has just two types up to relabeling preserving the terminal set, according to whether two terminals pair. For each type the test enumerates the other three witnesses, requiring each new one to contain an edge outside the previous union. It checks privacy against **all** matchings available in the partial union at every step. Lost privacy cannot be restored by adding edges. Parallel copies cannot help this test because they can replace one another wherever their endpoints survive. This exclusion concerns one marker per pattern and small order only.

A distinct follow-up for BUILD is to decide whether a nonnegative linear labeling on a general matching interface can encode the two-port bit and product readings without compensation. Allow several marked edges per reading, then check whether their joint feasibility imposes a constraint missed by the private-edge test. A direct projection would change the baseline comparison. The existing proof bounds the cost of correcting this particular numerator, leaving other numerators open.

## Replay

```sh
D=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/signed-control
for test in control directions prices pyramids endpoints selector
do
  python3 -B "$D/$test.py" || break
done
(cd lean && ~/.elan/bin/lean "../$D/Ports.lean")
node graph/github_math.cjs "$D"/*.md
```

Python exhausts small matching fibers and checks arithmetic. The selector search is the longest small test at about twenty seconds locally. [Lean](Ports.lean) covers the local choice bijection and labels only. See [the graph note](control.md#reproduction-and-scope) for the reported axioms, exact witnesses, external matching costs and bounds on what the tests verify.
