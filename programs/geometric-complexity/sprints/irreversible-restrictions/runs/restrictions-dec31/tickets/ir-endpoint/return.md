# One joint deletion can be large. A second can change the answer.

**Open for both $G$ and $V$ on [faces](../../../../../../OBLIGATIONS.md).** These are author arguments. The [sprint](../../../../SPRINT.md) rate remains $`\Omega(D_n\log D_n)`$. No matching upper construction or class conclusion follows.

The exact endpoint count can be arbitrarily large on a line. But there is no general guarantee of even a $`1/m`$ fraction for supplied lifts. The obstruction below survives arbitrary short exposures, projections and reselection of the table. It fails on the **second** endpoint after rebuilding the slack equations. The distinction matters even for one physical path and one set of final prices.

| Operation | Finding | Proof |
| --- | --- | --- |
| Optimize one nonnegative vector of weights on one table after stripping forced rows | Count labels with positive maximum on one exposed face of the restricted coordinate functionals. A one-dimensional space can lose $`2h`$ nonzero products for unbounded $h$. | [Exact count and inherited example](endpoint.md) |
| Reselect all preimages and all support multipliers on a given pair | A change of presentation by four inequalities above the sum of the two ordinary minima can bound the loss by four, except for homothetic copies of the target. On an explicit family a product permits $`2h`$ deletions while a different lift gives zero for every table. | [One positive slack at a vertex](vertex.md) |
| Choose all exposures and maps adaptively and make one simultaneous change on the inherited systems | For some supplied pairs at most a $`1/(2m^2)`$ fraction can be lost. Even a change before choosing the remaining steps can be protected. The lifts need not minimize the pair. | [Adaptive construction](adaptive.md), [earlier endpoint](sequence.md#moving-one-endpoint-earlier) |
| Repeat after reconstructing the slack equations | A second choice of preimages removes the entire added summand. In a variant the first endpoint halves that summand and deletes a nonzero product. Full redesign can omit the summand from the start. | [Two endpoints](sequence.md#how-reconstruction-defeats-the-obstruction) |
| Use a signed derivative circuit or its triangular representation | One endpoint with temporary splits paid back gives a pair of cost at most $`4g-L`$ for $g$ surviving intervals and $L$ whole rows satisfying (17). Every terminal gate contributes at least two. | [Width test](triangular.md) |

## Model and cost test

For $m$ binary labels take the hull $`C_m`$ of all singles and pair products in $`D_m=m(m+1)/2`$ coordinates. Compute $`h_m(w)=\max_{c\in C_m}w\cdot c`$ on every real price. There is no approximation, randomization, bit bound or uniformity assumption. A uniform bounded error on the entire space gives exact homogeneous computation by feeding $`tw`$, dividing every signal by $t$ and taking $`t\to\infty`$. Affine biases vanish and binary maximum is continuous. $`G(m)`$ counts each physical maximum once across all consumers with free signed real affine maps, arbitrary depth, sharing and raw bypasses. $`V(m)`$ minimizes the **sum** of the inequality counts for any nonempty $`Q,R=C_m+Q`$ with affine maps, free equations and possibly unbounded fibers. The [reviewed comparison](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-triangular/review.md) gives $`V(m)\le4(G(m)+1)`$. The reverse transfer is open. Changes of representation are allowed in both minima.

At a strict record for $`M=V(m)`$ relative to $f$, take one exact path to $`n=m-k`$, with $`1\le k\le c\log_2 m`$. Work first with a presentation costing $`M+e`$. Let $b$ be its distinct forced rows, $\tau$ the endpoint count on the remaining slots and $r$ any additional cost not yet charged in these two counts. Then
```math
 b+\tau-e-r\ \le\ M-V(n)\ \lt\ M\big(1-f(n)/f(m)\big).
```
When a temporary split is included among the slots, add its price to the cost side too. All weights, duals and preimages in the count are simultaneous. If there are multiple actual changes use the final cost, or telescope the actual changes. A new lift ends the use of its predecessor's labels.

**Growth test.** At a joint exposure of many blocks on one path, independent product summands with matching payments on both sides can all be erased at once. With costs $`h_i`$ per copy this yields $`2\sum_i h_i`$ in surviving rows, even if each summand contributes just one direction. More generally use (2) of the endpoint proof, counting the entire list on one exposed face, including repetitions. For the [earlier joined blocks](../ir-lift/deletion.md#a-face-offering-many-tests-in-series) with $`p=\Theta(m/\log m)`$ and $`k=O(\log m)`$, the required **average net credit** across those blocks is at most $`AkM/(pm)`$ for each fixed $`A\ge4`$ at $`f(m)=m^A`$, by the power inequality. The same sufficient threshold with $`A=3`$ covers cubic and $`m^3/\log_2^2(2m)`$. A fixed fraction requires $`\delta M/p`$ on average for fixed $`\delta\gt0`$. These are sufficient scales on one joint witness. The product examples begin with the extra cost of both copies.

In the adaptive construction take the original pair cost $`a+b=V(m)`$, using $b$ here for the original positive cost as in that proof. With its overhead $E$ and polygon cost $`H\ge m^2E`$, the supplied parent costs between $`2H`$ and $`2H+E`$. A single allowed endpoint anywhere still costs at least $`2H`$ at the final child. Even before charging the excess, the lost fraction is at most $`1/(2m^2)`$. Every power target above, near cubic and the sample first diverging gain in the brief have eventually increasing $`f(m)/m`$, hence require at least $`k/m`$ in the record test. The obstruction also misses a fixed fractional gain. For the two-extra-row variant replace $E$ by $`E+2`$ in the choice of $H$. At the true parent budget the one-step guarantee has overspent. The two-step escape restores a cost at most $`a+b`$, with no proved gain over that budget.

**First missing implication.** Force a sufficiently large net tie at genuine minimum parents, or after a redesign whose excess is covered by the same deletion. A concrete next test is to take the slack-equation presentation of a minimum parent, choose one exposed descendant and allow a fresh preimage in the nonnegative multiplier cone after the first endpoint. Determine whether there must be many surviving rows that can then be made simultaneously unnecessary, or give an obstruction preserved by this reselection. The union of feasible supports **before** rebuilding is insufficient. The [second endpoint](sequence.md#second-endpoint-on-either-example) newly activates old base slots on apex columns. This is a distinct question from increasing kernel dimension.

## Scope compared with the two earlier barriers

Use [ir-contraction](../ir-contraction/return.md) and [ir-lift](../ir-lift/verification.md) at `19cd08a93472671078e63a78225439d24f1a0d5f`.

* The [fixed-body construction](../ir-lift/polygon.md) allows the two systems to be separately minimized before and after **every** short exposure and projection. It retains the prescribed bodies at the child. A product presentation can drop its added term in one change of bodies.
* The [pyramid construction](../ir-contraction/menus.md) protects compact sets of prices exposing a preselected list of faces with affordable tests, and specified projections sending every vertex to a displayed word, with the stated extensions for other maps. For those choices the **entire** negative term is a pyramid. Its coarsenings with any exact positive partner cost at least $`\min(2H,\mathrm{xc}(C_n))`$. The positive-scale case also tolerates arbitrary further summands. The point case can be defeated by adding a new term. Prices approaching a boundary can evade the original list.
* Here the pyramid occurs in a projected face selected **after** the path. The proof of (11) prevents scale zero under all allowed old positive duals and preimages, even without a lower bound on the ordinary cost of the target. No menu, price margin, fixed projection or word-preserving map is required. In exchange the proof uses a specific positive presentation. Its obstruction does not survive a fresh choice of the entire lift. Neither this example nor the two- or four-row construction gives an obstruction at $`V(m)`$.

## Prior work and attribution

[Golovnev, Hirsch, Knop and Kulikov, original TR16-119, Definitions 1–2 and Theorems 1–2](https://eccc.weizmann.ac.il/report/2016/119/download/#page=8) use a Boolean composition on disjoint blocks. For up to $r$ substituted bits weak stability permits outside fixings forcing either output. Strong stability isolates any specified bit up to negation in every set of at most $`r+1`$ by fixing its complement. For a gadget $g$ the decrease in gates plus $\alpha$ times the essential input count is at most $`r(\mathrm{gates}(g)+\alpha)`$ for $`\alpha\ge0`$. Arbitrary functions of remaining inputs are already allowed. The numbering refers to the original report, also indexed via the [conference](https://doi.org/10.4230/LIPIcs.MFCS.2016.46) and [journal](https://doi.org/10.1016/j.jcss.2018.04.005) records.

Here the omitted bits label maximizing words. The actual inputs are real prices, and a global completion of the words does not give a disjoint composition of those inputs or an essential-input charge. The transferable step is recovery. A projected exposed face recovers the costly polygon after the one change, with no inequality charge. The slot tests needed for recovery can fail after rebuilding. No Boolean barrier is inferred.

* [Hertrich and Loho, v4, Theorem 4.1 and Lemma 4.4](https://arxiv.org/pdf/2411.03006v4#page=12) give the network comparison and common-face property. See the [journal version](https://doi.org/10.1137/25M180130X). The shared signed circuit convention here uses the checkout review. The [earlier slack argument](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-matrix/proof.md) and [fixed multiplier cones](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-normalize/normalization.md) provide the setting for (1) and (13).
* [Wang and Yost, v4, Theorem 1.1(1)](https://arxiv.org/pdf/2102.10868v4#page=2) record pyramid indecomposability, also in the [journal article](https://doi.org/10.1515/advgeom-2026-0006). [Padrol and Poullot, v5, Lemma 2.1.2](https://arxiv.org/pdf/2512.05307v5#page=6) use edge scales and cycle relations for deformations. [Krone and Kubjas, v3, introduction](https://arxiv.org/pdf/1902.02868v3#page=1) study uniqueness of factorizations of a **fixed** matrix. Here both matrices can move together while the target slack stays fixed.
* The convex hull step uses the Balas formulation as in [Conforti, Di Summa and Faenza, v1, Theorem 1](https://arxiv.org/pdf/1711.00891v1#page=1). The cut in (12) keeps new edge points because the original vertex is reattached. [Angulo, Ahmed, Dey and Kaibel, Section 1](https://optimization-online.org/wp-content/uploads/2013/09/4041.pdf#page=1) ask about the hull of the remaining vertices. For pair-sum collisions compare [Sima, Li, Shomorony and Milenkovic, v1, introduction](https://arxiv.org/pdf/2303.12990v1#page=1). We use only elementary counting. The ordinary correlation lower bound is [Kaibel and Weltge, v6, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3). It applies to the point residual.

For other checkout links use `a0914b44ee47bc9553c7d4aeb79983d46ce681e4`. Searches covered the program, historical, public and papers indexes, including semantic search for joint deletion, deformations, Minkowski sums and slack factorizations. The historical index warned of staleness. Academic coverage reported S2AG CS v2 of 10 November 2026 with citing years from 2020, abstracts from 2018, arXiv through 29 December, the July Crossref mapping and selected updates on 30 December. Reference and citing queries used both preprint and published identifiers where resolved, including the pyramid, union, forbidden-vertex, rigidity, pair-sum, network and correlation results. The two gate-elimination records and the Padrol–Poullot preprint were checked. Some preprints and journal versions lack S2 identifiers or references. The printed comparisons rely on the linked statements. Priority of the new endpoint claims remains open.

## Reproduction and verification scope

Use the repository root, Lean 4.19.0 and the built sibling Mathlib packages.

```sh
set -eo pipefail
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-endpoint
python3 -B "$d/checks.py"
python3 -B "$d/widths.py"
python3 -B "$d/sequence.py"
node graph/github_math.cjs "$d"/*.md
(
    cd lean
    export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Endpoint.lean"
)
```

[Endpoint.lean](Endpoint.lean) checks `tight`, `isolate` and `noCollapse` in the namespace `Endpoint`. Their axioms are `propext`, `Classical.choice` and `Quot.sound`. The input includes nonnegative multipliers and slacks, a zero bill at the base, a single newly positive slot at each test with the stated loss, and positive payment somewhere on the candidate column. The construction of those witnesses, the price identities, geometric recovery, cost and rate comparisons remain hand proofs.

* [checks.py](checks.py) obtained $32$ matched vertices and $34$ facets. The product table loses eight on a line. Three split tables at the two extremes and midpoint of the base transfer each have zero kernel.
* [widths.py](widths.py) checks eight columns, six facet prices and $125$ grid prices with $61$ ties. From $12$ rows it adds four and removes ten in one endpoint, leaving six.
* [sequence.py](sequence.py) checks the two stages of payment algebra on a tetrahedron with one extra nonconstant interval. Both positive scales give $48$ columns and $40$ facets. A deleted slot has $96$ positive entries, and eight apex columns newly use a base coefficient. The constructions cost $33$, $30$ and eight successively. This is a finite test of (18) and reconstruction. It does not simulate the large family of adaptive directions.

No independent review of this ticket is included. The decisive comparison is [the sequence proof](sequence.md) at `6b7f44b394a031097f2f9ab7556214ca2c382f9d` with its pinned inputs.
