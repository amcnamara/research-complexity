# Secondary prices and the cost of deletion

**TRANSFER · faces · author handback.** The full secondary test can force extensive changes in a single representation. Those changes give no corresponding fresh charge on descent by the proposed kernel or literal deletion tests. The main constructive conclusion is conditional on **having** a passing pair. It separates the cost of printing the pair from its primary activity even at the full integer grid.

## Decision and budget

Use [the price test (1)](slices.md) with $`u=\lfloor n/5\rfloor`$, $`r=\lceil5\log_2u\rceil`$, $`n/2\le m\le n`$, $d=m-r$. Start with one fixed pair of total printed cost $N$ passing at the canonical primaries for each query, with arbitrary negative optimizers. All secondary directions with arbitrary retained coefficients and **one** register-retained product price, of either sign, are required. Lifts allow free affine equations, arbitrary affine projections and unbounded fibers. A true physical pair for $`C_m`$ suffices as input.

[The full-grid construction](grid.md) uses the given pair **once**. For all sufficiently large sizes the following simultaneous bounds hold. Activity counts the rows tight throughout the two primary optimizer preimages, combined.

| Address input | Printed total for one new pair | Active at every primary |
|---|---|---|
| Reviewed one stage | $`N+O(u^{5/2}\log\log u/\log u)`$ | $`O(u^2\log\log u/\log u)`$ |
| Provisional nested stages | $`N+O(u^{5/2}/\log u)`$ | $`O(u^2/\log u)`$ |

The two marker stages have distinct jobs. An integer parabola selects query digits. A [variable interval radius](reset.md#two-exact-preferences-at-the-secondary-price) lets the secondary objective choose the correct boundary support even at zeros of the primary price, then optimize the original canonical price inside each lift. The two resulting radius contributions cancel because the canonical primary supports agree. The original optimizers themselves may differ on every query. The [outer intersection](stars.md#keeping-the-unused-branches-off-the-active-list) keeps the entire supplied system off the primary active list. At a secondary price the child may be fully active.

[Equations (20) and (21)](grid.md#accounting-on-the-actual-lifts) include every copy on both sides. Any fixed positive fraction of the cubic cap left free eventually suffices. If $`N=u^3`$ the conclusion does not guarantee room. In particular a subcubic family passing the tests would yield a family within the same cap with subquadratic primary activity at **all** the tests. This construction is a limitation on proving a large compulsory active charge. It neither supplies a cheap initial pair nor preserves arbitrary untested physical prices. The existence of a cheap simultaneous pair even given a cheap exact child on just $d$ labels remains unresolved.

## Why the two proposed charges stop

* [Changes across register-product edges](motion.md) follow from one strict Boolean input of weight at least two. At least $`\Omega(d^2\log d)`$ positive rows have a changed slack across the indicated family, even after any affine height subtraction. Independently that many physical maxima have a changed backward coefficient in the derivative graph. At cubic cost the joint span contains $`\Omega(d^2)`$ hidden dimensions in both implementations. A price with that many independent marks exists. The charged secondary face need not retain a large free child. A separate correction by itself already contains a derivative computing a smaller support difference.
* [The supervisor's quotient test](deletion.md#kernel-accounting) shows that forgetting one coordinate can enlarge the kernel by at most one dimension, and the whole deleted display by at most $`r(2d+r+1)/2`$. The increase for the chosen pyramid is zero. Its product is affine on the pyramid. Thus the large kernel is present in the child too.
* [The common certificate test](deletion.md#the-common-set-condition) requires one union of dual supports covering all retained facets in the fixed affine hull. Even if each price has a short certificate, opposite signs can force disjoint halves. The [split construction](deletion.md#making-arbitrary-rows-necessary-at-every-primary-restriction) turns **any** passing pair into one with no additional literal deletion anywhere on these primaries. It adds a common segment and uses at most twice the input inequalities plus four, at most doubling activity. The split alone preserves genuine pairs. Composing with the full-grid reset gives both obstructions at once for any subcubic family, with the precise cap condition in [the budget check](grid.md#accounting-on-the-actual-lifts). The split can be reversed by redesign.
* A fresh loss of $`\Omega(d^2\log d)`$ per register deletion retaining an exact child would have targeted $`\Omega(n^3)`$ along one path. The missing implication is a loss **after** redesign of that child, or a lower bound on the initial printed cost. Neither follows here. For gates, changes of backward coefficients also need not change forward choices. The pair constructions give no corresponding graph implementation.

## What a supplied child can do

1. [Slices](slices.md) records distinct winning differences and an order-sharp copy count for a hull of child images. It prices both lifts and every active tie. At Boolean queries one augmented child on $`d+1+\lceil\log_2(u+2)\rceil`$ labels suffices including the high-bit guard. Independently printing the required order of $u$ unaugmented copies for that hull would already cost $`\Omega(u^3\log u)`$ by [the reviewed prefix bound](https://github.com/amcnamara/research-complexity/blob/7995a80a3cfed3df6e40979c78ce22c4dbd83a79/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md). The copy restriction is essential.
2. [The first shared construction](shared.md) handles all strict unit selectors at full retained prices using one unaugmented child. Its Boolean version realizes the exponential-rank parity endpoint matrix. One retained interaction can defeat its secondary response.
3. [The stronger construction](stars.md) with one unaugmented child handles arbitrary simultaneous retained stars and singleton coefficients across **all** Boolean primaries, any tested product, and arbitrary retained prices when that product is unpriced. It pays $`o(u^{5/2})`$ extra printed and $`O(u^2/\log u)`$ active. Two disjoint equality penalties break it. Each center permits an odd distribution matching its incident data, while every truly optimal word has even count. This failure concerns that construction only.

## The unrestricted query question and both transfers

The [independent review of the one-stage rate](https://github.com/amcnamara/research-complexity/blob/599a7aa90d2d174f714a2add102191ac778323e7/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-check-query/review.md) already refutes the sprint's quadratic query claim. Take $`b=\lfloor n/(2r)\rfloor`$. The [transfer review](https://github.com/amcnamara/research-complexity/blob/bdbe4b7ebf9e985aafd91182e8954164729638d0/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-check/review.md) covers the original two inequalities, with $`u\ge128`$. The positive-only refinement is [the separate author argument](../slq-transfer/transfer.md).

| Model and implication | Reviewed ceiling on the right side | Provisional ceiling on the right side |
|---|---|---|
| Signed affine graph, including uniform bounded error on all prices, $`G(n)\ge bT(u)`$ | $`O(n^3\log\log n/\log^2 n)`$ | $`O(n^3/\log^2 n)`$ |
| Fixed pair, $`V(n)\ge P_+(n)\ge bT(u)`$ with only positive rows charged in $`P_+`$ | $`O(n^3\log\log n/\log^2 n)`$ | $`O(n^3/\log^2 n)`$ |

Both ceilings limit the **method**. Neither is an upper bound on the physical quantity on the left. No unrestricted lower bound for $T$ follows from any of the physical restrictions here. There is no complexity class conclusion.

The sprint controls remain binding. One output uses $u$ coordinates. At most $`u^2`$ entire queries fit by storing $u$ answers each. The independent-list estimate already has $`\binom{u^3}{3u}\ge(u^2/3)^{3u}\gt(u^4)^u`$ eventually. For $`h=\lfloor u/2\rfloor`$ the fraction covered in some column by at most $h$ terms is at most $`u(u^3)^h(u^4)^{h-u}\lt1`$ eventually, by padding and counting pivot coordinates. Incidence then charges $`u(h+1)/q`$ for at most $q$ nonzero columns, allowing $q=u$. A paid common offset after output mixing makes the toy dictionary fully dense. [The unrestricted nested input](https://github.com/amcnamara/research-complexity/blob/52d3832efddadcbab801a26b948cb0cea38712a3/programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-address/proof.md#controls-and-consequence) checks the full asymptotic cap including the offset.

See [sources, formal scope and replay](checks.md) for attribution and verification limits. This handback has no independent review of its own.
