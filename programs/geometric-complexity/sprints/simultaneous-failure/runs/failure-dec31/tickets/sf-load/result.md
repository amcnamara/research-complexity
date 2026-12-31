# What can the same inequality pay across the full tree?

**Open for [cubic cancellation](../../../../SPRINT.md).** The [slack obligation](../../../../../../OBLIGATIONS.md) still lacks a bound on joint reuse. The following candidate lower bound is uniform over actual lifts. It shows how much reuse a cheap pair would require. It gives no improvement to the [reviewed unrestricted bound](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79`.

## Main finding

Let $`C_n`$ be the correlation hull of binary singles and distinct pair products, $`D=n(n+1)/2`$, $Q$ any nonempty real polytope and $`R=C_n+Q`$. Count $a,b$ physical inequalities in their respective real lifts, fixed at all prices. Use $`p=t=m=\lfloor n/3\rfloor`$. Keep every binary history, one terminal negative winner per history, the same translated columns across prices and the same coefficients on the entire root for each cumulative price. Allow arbitrary sharing, free equations, affine outputs and unbounded fibers.

For a positive inequality $i$, order its paying histories by decreasing multiplier. On an interval, take the largest actual payment at the end on a losing word whose control matches at the start. Discard amounts below $`1/(2b)`$. Let $`S_i`$ be the maximum total on disjoint intervals of that list. By [the full tree proof (24), (27), (31)](histories.md) at `0859b73470ad466b65864eccfc9f7b44357b1619`,

```math
 ptm\le64\sum_{i=1}^b(1+\ln(5(1+S_i))),\qquad
 \frac1b\sum_i S_i\ge\frac15\exp\left(\frac{ptm}{64b}-1\right)-1 .
```

Each positive amount forces a negative slack to change from zero to positive. The actual negative payments at that comparison cover the amount. Both the demand and this comparison survive individual rescalings. The lower bound on the sum even holds for every order chosen separately for each positive inequality. The decreasing order supplies the physical comparison.

The proof uses [DUAL's successive calibrated losses](../sf-partners/partners.md) at `685f7000f5c69513b38eae2ef209f0b33ed728cd` and [SYNTH's uniform order tail (5)–(7)](../sf-common/orders.md) at `af75f881c5ebe3983782bccea817ebe97cb6e00b`. For each fixed level, the past matches of a row define a nested family of sets of label and control pairs. The unit cap on each realized payment limits the needed levels to an interval of length one, even when its location depends on the history. Integrating only the excess above a common threshold gives the logarithm of the total disjoint payment. No mask independence across payload positions is used.

The [continuation obstruction, Section 5](../../reports/2026-12-31-094534-continuations.md) at `d453c4d1793ae0287f08516e3f8a0cf7b86f85cc` concerns a prescribed family of paths and face directions. Here every prefix has every continuation. The matching and opposite averages in (29) use simultaneous translated columns on all suffixes, which the obstruction does not supply.

## Where the physical count stops

At $`a+b=O(D\log D)`$, the disjoint demand is at least $`\exp(\Omega(n/\log n))`$. The intervals are disjoint within each positive list. That disjointness permits demands on one negative row from many lists, even from repeated changes on one list. There is no bound here on that joint charge. For example, a polynomial cap per negative row on a split of the maximizing families would suffice for $`\Omega(n^3/\log n)`$, and a constant cap for cubic order. These implications follow by Jensen or $`\ln(1+s)\le s`$ in (24). Neither cap is established.

The missing cap would suffice on one choice of lifts of total cost $`O(a+b)`$ for each starting pair. The proof applies afresh after arbitrary replacements and after [ordinary padding](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md) at `9a6915411e271543cc4797fdfd0969ec83aba1d9` costing at most $`a+2b`$. For the [hour-four binary restriction](../../reports/2026-12-31-103034-hour-04.md) at `5711ac2fc3e7fee6403c263d55c64d3ab7084135`, take all three banks linear in the retained size and recompute the prices, winners and payments. The supervisor's application of [the existing digit lemma (1)–(3)](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-geometry/digits.md) at `0c5da0c71362eec19e213e61e3cb8b878e68005f` gives zero projected output difference on the specified joint spaces while keeping the binary suffixes. It does not control repeated use of individual positions.

**What fails.** Replacing the actual positive payment by the clipped negative loss on a compatible transition permits exponentially many unit charges on one list in every order, already at the first substep. See [Section 4](histories.md#4-what-the-asymptotic-test-now-requires) using [SYNTH's calibrated separation](../sf-common/calibrated.md) at `74a5b3913114bea09d8010bd6587f53b22536986`. The obstruction holds for every new lift of the changed bodies at the tested root, with starting cost plus $`O(D\log D)`$ for the addition. It may disappear under projection. It supplies no common positive row paying at both ends of all those intervals. The actual packing across both lifts remains unresolved. The earlier [local retention test](../sf-partition/result.md) at `4e5f5c1bb32c5e1192715d11a032e6ddd7b97175` also concerns a different inference, forcing a pivot from a disjoint group at a shared preimage.

## What the earlier estimates cover

* [Boundary (1)–(2)](boundary.md) at `1552015e1255257964382ed334058d3121de0278` bounds the mask-averaged number of positions where a fixed translation has loss at most $`1/512`$ by $`2^{24}b/p`$. It uses the physical positive payments at target zeros.
* [Groups (7)](groups.md) and [selection](selection.md) at `4af13978dd7c5cc9b649a908d6d3cabbdbcc7805` allow bounded-dimensional signed groups and nonuniform weights. The supervisor's two-draw complementary test extends to both losses at most $`1/2048`$ with arbitrary dependence and uniform mask marginals. One adaptive translation then retains an expected fraction at most $`\sqrt{2^{24}b/(ptm)}`$. Large scalar losses can persist even after reweighting as in (15).
* [Single prices (19), (23)](switch.md) at `93e74c4481536b0cc4c54fa30d19e85bd386a154` give the linear disjoint payment bound with a fresh winner allowed per word. The logarithmic estimate uses a single terminal winner and its full path.
* For independent masks see the stronger author arguments of [WALL](../sf-alternative/corners.md) at `7aaae282c2e478c20d998702d4d56379bcb2670d` and [MINIMA](../sf-branching/persistence.md) at `49f00ab2410ec4ae835df61cadaee682dc661c1f`. [NORMALIZE](../sf-exchange/exchange.md) at `8fcb9e6eb12f1945536f3ef691aa597b08c5f916` obtains $`1/4-o(1)`$ mean cancellation on target zeros for signed columns with nonnegative multipliers. These estimates address persistence and magnitude. The disjoint charge needs actual co-occurrence across histories.

## Verification and attribution

Hand proofs by the author, with the inherited inputs identified above. No independent verdict on this result. [Clipping.lean](Clipping.lean), [Switch.lean](Switch.lean) and [Windows.lean](Windows.lean) check 19 local deductions including the interval inequalities, crossed payment, moving window and averaging. All report only `propext`, `Classical.choice` and `Quot.sound`. The lift identities, probability estimates, geometric application and asymptotic conclusions remain on paper.

[The first exact check](audit.py) covered 40,320 orders, 729 payment arrays, 134,586 level checks, 216 rescalings and 22,278 ordered mask pairs. [The full history check](levels.py) covered 1,536 history events, 157,401 nested level sets and 6,144 pathwise integral inequalities. These finite tests check the deductions at their stated inputs. Replay from the repository root with the checkout's Lean dependencies available.

```sh
t=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-load
python3 -B "$t/audit.py"
python3 -B "$t/levels.py"
node graph/github_math.cjs "$t"/*.md
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Clipping Switch Windows
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/$f.lean" || exit 1
  done
)
```

**Priority remains open.** [Braun, Fiorini, Pokutta and Steurer, v3, Lemma 4, p. 10](https://arxiv.org/pdf/1204.0957v3#page=10) compare two intersection laws with an error scaled by the supremum of the product. The boundary experiment here clips actual contributions under a selector law. [Fulkerson and Gross, opening problem](https://msp.org/pjm/1965/15-3/pjm-v15-n3-p11-s.pdf#page=2) discuss consecutive ones. The interval equality here is proved directly. Neither comparison verifies the physical application.

I searched the program and semantic history indexes and the offline graph for rectangle corruption, nonnegative rank and interval packing. The history index was flagged stale. The graph covered arXiv 316 through 29 December 2026, S2AG CS v2 of 10 November 2026 with internal CS citations from 2020 and abstracts from 2018, and partial July 2026 Crossref matches. Reference and citation checks on `arXiv:1204.0957` and `doi:10.1287/moor.2014.0694` were incomplete, including missing backward S2AG coverage. The local graph did not resolve `doi:10.2140/pjm.1965.15.835` or a matching preprint. Published editions and priority have not been reconciled exhaustively.
