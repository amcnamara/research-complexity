# Which costs survive changing the order?

COARSE · [Boundary compression](../../../../../../OBLIGATIONS.md) · Candidate, no independent verdict

**Decision.** Keep the strict comparison argument for scalar lower bounds. A prescribed interface or an affine map between two witnesses can be drastically more expensive than answering the question. On three disks per rim a price on the boundary still forces extra work after arbitrary regrouping. The price inputs that remain independent determine which charges can be added.

| What the same three pieces must supply | Finding |
|---|---|
| [Fixed, shared or priced boundaries](orders.md) | With $m$ rims and independent disk prices, the exact minima are $`3m`$ physical binary maxima for one fixed request, $`3m+r`$ for an affine menu varying in $r$ coordinates, and $`5m`$ for one scalar including independent rim prices. Both gluing orders and a regrouping by rim retain the full tied labels. |
| [One aggregate price](incidence.md) | Sharing just one price for the number of selected rims still forces $`G>7m/2`$. The classical upper bound theorem improves this to $`\liminf G/m>3.568`$. The upper bound is $`5m`$. |
| [Repeated disk prices](merged.md) | On an $`n\times n`$ array with $`2n+1`$ price inputs a shared affine readout for zero boundary and all single changes needs $`\Omega(n^2)`$ maxima. Any one of these requests costs $`\Theta(n\log(2n))`$. After sorting, a separate readout needs at most two more maxima for a specified change. |
| [Converting supplied witnesses](witness.md) | On all fractional inputs the two natural marginal lifts require exactly $`4^m`$ joint affine formulas or exactly $`2m`$ maxima for exact conversion. Total error $`o(m)`$ in the observed means still needs $`2^{2m-o(m)}`$ formulas. At a prescribed rim word relabeling is linear. |

These are structural results for a tractable product. The scalar lower bounds allow arbitrary real signed affine gates, biases, unrestricted sharing and finite uniform absolute error on the entire real price space. Costs of the two virtual terms separately are irrelevant to a graph computing just their difference. The claims do not price a general pair of linear programs. The input family here varies signed scores on fixed disks. The unweighted minimum filling problem and the general correlation family remain open in their respective models.

## First missing implication

A common computation for each price need not expose affine readings of other boundary answers or convert an optimizer. With a single priced aggregate one cannot introduce independent copies of that price when passing to residual inputs. For a transfer to another scalar problem, exhibit **one** restriction with simultaneous independent prices or a tested set of full-rank ties with controlled polynomial dimension on each winning set. Counting the same blocks on separate inputs would charge the same physical gate repeatedly.

A next test on this family is to close the common-price interval. Bound how many of the five-per-rim contact points can share a single full-dimensional affine leaf cut by the actual comparison count. Compare that estimate with the cap by the cyclic polytope in [the incidence argument](incidence.md#sharper-constant-using-the-upper-bound-theorem). A successful sharpening would need more than the number of tied completions. In particular it must allow the single-rim collapse when the disk prices themselves are identified. The linear scale here gives no improvement over a dimension-times-logarithm benchmark on a different family.

## Dependencies and priority

The [sprint brief](../../../../SPRINT.md), [comparison](../../../../PRIOR-ART.md), [marked-cover closeout](../../../../../marked-covers/runs/marked-covers-dec29/reports/2026-12-29-183405-closeout.md) and [cancellation closeout](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-040616-closeout.md) are read at `d4db31edbfa303d83a1a78e3e0998a5a488641fb`. Neither a host theorem nor a complexity-class equivalence is used. The first proof and its check, before a citation formatting correction, are pinned at `92e3301dc3552dc1979d7e31dc22c76e97f83666`.

* [Orders](orders.md#comparison-and-checks) gives the exact derivative precedents and the Kashyap, bounded-chain and polyhedral decision comparisons. [Witnesses](witness.md#scope-and-verification) credits the earlier matching construction and separate-feature collision method. The tests change the prescribed observation and the input domain. They do not revise those verdicts.
* [Merger](merged.md#prior-work-and-checks) and [incidence](incidence.md#limits-verification-and-comparison) compare two-layer parity, sorting, face counting and interpolation. Only the logarithmic sorting upper bound needs the established Ajtai–Komlós–Szemerédi size theorem. Only the improved common-price constant needs McMullen's established upper bound theorem. The other lower bounds are direct arguments. No priority conclusion follows from the searches.
* Searched the published program and historical indexes, including semantic retrieval, for boundary gluing, affine witnesses, shared policies, odd ReLU outputs, direct sums of decision trees, sorting networks and interpolation on polytope vertices. The local academic graph used arXiv release 316 with changes through 29 December 2026, S2AG CS v2 of 10 November 2026 (both endpoints filtered, citing year from 2020), July 2026 Crossref-to-arXiv links and selected OpenAlex updates.
* Checked available incoming and outgoing matches for the linked editions, including the preprint and DOI records for Kashyap, the bounded-chain comparison, the policy and section comparisons and Kohn–Ranestad. The OpenAlex updates for Yao–Rivest and Kashyap supplied 39 and 26 incoming records respectively on 30 December despite the outgoing lookup failing. The McMullen DOI had no local S2AG match. The shared queue has requests for missing text and citation coverage including arXiv:2406.12615, arXiv:1904.02123 and the McMullen and sorting records. The Zhang text request required a retry. Primary statements were checked separately. Older decision-tree and interpolation work, journal revisions, uncached references and later corrections remain coverage gaps.

## Replay and formal scope

From the repository root run

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/gluing-order
for name in orders witness incidence merged; do python3 -B "$d/$name.py" || exit 1; done
node graph/github_math.cjs "$d"/*.md
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Residual.lean")
```

[Residual.lean](Residual.lean) uses a shared real register space. Linear updates are free. A hinge adds the positive part of one linear form times a fixed vector. A fresh zero coordinate stores each physical hinge once, and later linear maps may reuse every coordinate. Subtracting the two arguments of a maximum and adding the second back implements a binary maximum with one hinge. This translation is by hand.

Lean 4.19.0 checks `account` (strict charges plus residual size), `variation` (exact behavior for sufficiently small positive steps along each ray) and `independentCharge` (one strict lower bound plus one residual size bound). All three report only `propext`, `Classical.choice` and `Quot.sound`. The last theorem assumes a strict charge on the first restriction and a size lower bound on the second. The open-cell arguments supplying those charges, homogenization, induction over blocks, all geometry and other claims remain hand proofs. The Python tests check the finite cases specified beside each proof. They supply no independent verdict.
