# CHECK · The price of keeping the listed changes in one table

The scope is [changing-splits, statement §3](../changing-splits/statement.md#3-cost-of-a-further-addition-on-that-list) in the real model of the assignment. Prices and finite signed coefficients are unrestricted. One column is chosen per distinct sum across all prices. The two verdicts are independent of the existence of a cheap starting identity.

| Claim | Verdict | What was checked |
|---|---|---|
| (i) Inverse slack versus motion | **Confirmed** | [Information proof](information.md). For every common table, arbitrary addition and fixed optimizer choices, $`\mathbb E[\lvert y\rvert/(k(1+\lambda_y))]\le 4\ln(B+1)/t+t\,\mathbb E[\sum_j d_j/k]`$ for each integer $`1\le t\le k`$. |
| (ii) One further addition | **Confirmed** | [Construction and audit](addition.md). One $`O(D)`$ addition gives $`\lambda_y=O(n/\log n)`$ uniformly and a common all-price table of width $`b+O(D)`$ with the exact signed rule on the listed translated changes, for every choice in the question. |

One detail matters in using the interval proof. Keep the lower-to-upper order inequalities after eliminating the point and assign their multipliers to separate fixed slacks. These cost at most $D$ extra slots. The [failure control](addition.md#audit-of-the-pinned-interval-proof) shows what happens if order is lost. The independent construction uses explicit nonnegative capacities and fits the same budgets.

## Pin, inputs and exposure

I used the unique published [parent](../changing-splits/result.md) at `08de8e0e83ea4a07980b7536e2396b2e87ec15d0` linked by the supervisor and cited in [the run comparison](../../reports/2026-12-30-181502-two-banks.md). I compared the full file list with `git ls-tree` and the SHA-256 of each `git show` stream with the immutable default pin. All 24 directory files and the [result record](../../results/changing-splits.json) matched. The verdict applies only to the assigned statements.

* **Shared.** [Components §1](../changing-splits/components.md#1-setup) gives the table convention. [Neutral §§1–2 and (4)](../changing-splits/neutral.md) gives the support, marked sums, box calculation and payment totals. The two proofs here derive the needed formulas from the definitions. Binary labels start at one. The extra label keeps $Y$ nonempty and the disjoint core keeps it proper.
* **(i).** [Repair §§1–3, (1), (2) and (4)](../changing-splits/repair.md) uses finite conditional information and nonnegative products. The independent check uses the entropy chain rule, subadditivity, the entropy upper bound by log alphabet size, convexity of the sum norm and elementary real inequalities. The selected old and new optimizers are held fixed across rows. Changing them per price would invalidate the product argument.
* **(ii).** [Repair §4, (5)–(6)](../changing-splits/repair.md#4-a-matching-repair-with-one-addition-for-every-anchor) uses the interval pricing also seen in [Neutral §3](../changing-splits/neutral.md#3-one-split-at-a-time-on-this-same-body). The needed outside facts are support addition for Minkowski sums and ordinary finite-dimensional LP strong duality with attained optima. Only the supplied positive lift is required. No bound on the heights of $M$ or other real coefficients is charged. No negative lift or converse factorization theorem is assumed.

I was a returning reviewer after eighteen earlier checks through `check-modes`. These included common columns, disjointness, signed payments, entropy and fixed optimizer hypotheses. Prior program documents and related reports were familiar. The published freeze records that exposure and the adverse test before new evidence. Before opening the parent proof I recorded the single-endpoint comparison, the block moments and the use of the all-ones display for a unique anchor optimum. They are checks of validity, with no priority claim.

## Coverage of the independent checks

* [Corners.lean](Corners.lean) handles the scalar entropy estimate including zero entries, the per-slot and summed product inequalities, and the last implication for the tuning parameter. Its `corners` assumes averaged entries, their product equations and prescribed masses. The table normalization, probabilistic conditioning and passage to global information are proved by hand.
* [Blocks.lean](Blocks.lean) checks the local moment inequality, the directed cut bound using those block bounds, decoding under a separation assumption, and the sum norm after mixing arbitrary real coefficients. The formulation, separation hypothesis, cost, LP prices and assignments of all preimages are hand arguments. Both files passed Lean 4.19.0 at trust zero with warnings fatal. The eleven printed declarations report only `propext`, `Classical.choice` and `Quot.sound`.
* [stress.py](stress.py) constructs common nonnegative factors for the finite tested submatrices at $`k=3,4`$ with nonconstant slack. It uses the binary hull as $`R_0`$, zero old summand and segments on the pairs between the anchor and first labels for the added body. All 44 conditioned corner tests preserved the product identities. All seven versions averaging without the other selectors failed those identities. There were 2,376 checks on the column minima. Logarithmic information comparisons use floating arithmetic with tolerance $`10^{-12}`$. All other comparisons use integers or rationals.
* At $`n=25,33,41`$ the same script varied the anchor, pool and old point on a segment in one pair coordinate. It tested 648 presentations, including repetitions across anchors for the independent addition, 6,672 subset bounds, 30 fractional cuts and 18 signed mixtures. Six mixtures cancel exactly. The interval control at $`n=25`$ admitted $46$ instead of at most $7$ in normalized units when the order constraint was omitted. The tests cover finite data and selected payments. The full all-price table follows from the proof.

The author's tests in [repair §5](../changing-splits/repair.md#5-verification-and-comparison) are separate. None of their run counts or formal declarations is included in the independent totals.

## Comparison and limits

[Outside switches, §§4–5](../outside-switches/absorption.md#4-one-preimage-per-distinct-sum) at `7a9cbc9d6caf8092e0927421b75843deb5023e85` uses one preimage and two bound slacks for a given split. Here overlapping splits must share choices on the listed sums. [Small defect](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/small-defect/result.md) at `fda31633227b3e9164f7121e13aa9cded62c1014` tests loss above a fixed point. The additional quantity here is the change of individual payments between several columns.

I checked Braun and Pokutta's [ECCC revision 5](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/), Lemmas 2.4 and 3.5 and Theorems 4.1 and 4.4, against the [formalization in nats](https://lemmata.iol.berlin/common-information-unique-disjointness/) and the [journal record](https://link.springer.com/article/10.1007/s00453-016-0132-0). The fixed-shift rank conclusion concerns one matrix with a prescribed singleton gap. Our test has a row-dependent gap and measures movement from one center to different endpoint columns. The proof uses the information method and verifies the constants directly. [Braun, Fiorini, Pokutta and Steurer, v3, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7) relates nonnegative rank and extension size for a polyhedral pair. A width result alone leaves the pattern of moving slacks unspecified.

Program and cumulative semantic searches covered common columns, conditional information, varying slack, block constraints and signed payments. I searched the academic index for unique disjointness, Hellinger and Jensen-Shannon inequalities and lift factorizations, including both citation directions under `10.1007/s00453-016-0132-0`, `10.1109/18.850703`, `arxiv:1204.0957` and `10.1287/moor.2014.0694`. Snapshots were S2AG CS v2 of 10 November 2026 (CS to CS, citing years from 2020, abstracts from 2018), arXiv 316 through 29 December 2026, Crossref to arXiv of July 2026 and selected updates. Local outgoing references were sparse. The shared queue had pending citation requests and a pending preprint request for the approximation paper, with an incomplete OpenAlex refresh. I used the cited full versions. I did not reconcile every edition or exhaust later work.

No verdict on other parent statements, priority, all separated changes, or a lower bound on arbitrary lifts follows. The next distinction for a broader claim is whether the same column remains feasible for all **new** changes introduced by an addition. This review covers only the explicitly translated list.

## Replay

From the checkout root with the adjacent math build, run

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/check-repair
python3 -B "$d/stress.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for file in Corners Blocks; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$file.lean" || exit 1
  done
)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
