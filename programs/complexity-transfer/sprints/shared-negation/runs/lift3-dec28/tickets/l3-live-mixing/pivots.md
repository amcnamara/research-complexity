# A small set of actual digits must see almost every switch

Keep the [fixed Lift2 host and gate convention](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds). Its split trees, labels, request order, matching, first-core singleton charge and $P=16v$ ports are fixed before the circuit. Accept every superset in $U$ of a coherent binary edge row and reject every subset in $V$ of a common two-entry edge table word obeying the charge. The decision is deterministic nonuniform, exact on both closures. Count each binary AND, binary OR and unary NOT once with free constants, inputs, depth and fan-out. Write $`\ell=\log_2 P`$ and $`L=\log_2\ell`$. The comparison is at $`P^8`$, also at $`P^a`$ for any fixed $`a\ge1`$ with the hard block constant adjusted for the degree.

Use the [same regional pair](https://github.com/amcnamara/research-complexity/blob/a28c612daef12123ac142ebc156a7bee07499fa1/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md) with disagreement $Z$, and $`X=U\cap Z`$, $`Y=V\cap Z`$. The lower inputs are [induced packing, fixed-alphabet Index lifting and connected rational Tseitin degree](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing). This first argument is combinatorial once a cube with changing labels has been supplied.

## Actual settings

Fix the circuit with $k$ NOTs. Denote the vector of their **inputs** by $p$, interpreted in any permitted topological order with the first digit most significant. It is weakly increasing on every comparable pair in this order, by positivity at the first differing digit. For each NOT $i$ let $`A_i`$ consist of the earlier NOTs whose outputs have a path to its input without going through a further NOT. For any proposed actual vector $w$, take the single producer of $i$ and replace each such output by the complement of the corresponding digit of $w$. Denote that positive computation by $`F_{i,w}`$. It uses only preceding outputs. No subsequent gate is clamped or queried. Its value need not agree with the true digit away from its prefix.

Consider a cube of $n$ binary switches. Each raw input is a constant or a copy of one switch. This includes a simultaneous change of many raw permissions at a switch. Let $`x^{(j)}`$ toggle switch $j$ at $x$. For the pair $`x,x^{(j)}`$ with different vectors, take **all minimal differing NOTs** under circuit ancestry. Each has unchanged earlier ancestors. It can be first in some allowed order by putting its ancestors first and then this NOT. Every actual first difference is in this set. At $w=p(x)$ each such $i$ has
```math
                    F_{i,w}(x)\ne F_{i,w}(x^{(j)}).
                    \qquad (1)
```
The input rises from the smaller endpoint to the larger one. This uses a single circuit regardless of which order is used.

For each $w$ mark some of its $k$ producers as small. Give each marked producer a set $`S_{i,w}\subseteq[n]`$ such that the clamped function on the cube depends only on those coordinates. The circuit and sets are fixed before sampling the center $x$. Say an edge is covered by a small producer if its vector changes and at least one minimal differing NOT is marked. Thus even a different choice of order on every edge is allowed.

## Conditioning on supports, without conditioning on the word

Let $t$ be a positive integer. Suppose for every proposed vector the union of any at most $t-1$ marked supports leaves at least $`R\gt0`$ coordinates untouched. With $x$ uniform on the whole switch cube,
```math
 \Pr[\text{fewer than }R/2\text{ edges at }x
                   \text{ are not covered by small producers}]
           \le 2^k\left(\frac{2 k^2\sqrt n}{R}\right)^t .
           \qquad (2)
```
The assertion for $k=0$ is immediate. For positive $k$ we give the argument.

For a positive bit $f$ on $u$ independent fair bits let $`s_f`$ count its incident changing edges. Conditional on the other bits the difference of its two values at a coordinate is zero or one. Thus with $H$ the sum of the bits,
```math
               \mathbb E s_f=4\,\mathrm{Cov}(H,f)
               \le 4\sqrt{(u/4)(1/4)}=\sqrt u .
               \qquad (3)
```
This applies unchanged after freezing **any** previously exposed coordinates.

Fix $w$ for the moment. At a center in the event on the left with $p(x)=w$, after any fewer than $t$ selections there are at least $R/2$ edges outside the union of the selected supports covered by marked producers. By (1) some one of the $k$ clamped functions changes on at least $R/(2k)$ of these outside coordinates. Select it and add its entire support. None can be selected twice. This yields a sequence of length $t$.

For a **fixed** sequence, at each selection reveal the bits on its support not yet seen. Whether the function has enough outside pivots is determined by the bits revealed so far including this selection. Conditional on the earlier exposures, (3) and Markov bound the probability of this event by $`2k\sqrt n/R`$. Multiply the bounds and union over at most $`k^t`$ sequences and $`2^k`$ vectors. We never condition the remaining random bits on attaining $w$. This proves (2). Paying $k!$ for alternative topological orders is unnecessary.

In particular let $`k\le C\ell`$ for a fixed $`C\ge1`$, $`n=P^{1-o(1)}`$, $`R\ge P^{3/4}`$ and take any fixed $`t\gt4C`$, for example $t=5$ at $`k\le\lceil\ell\rceil`$ using $`2^k\le2P`$. The right side is $`P^{C-t/4+o(1)}=o(1)`$ or smaller. If the number of equal-vector neighbors is below $R/4$ with high probability, almost every center has at least $R/4$ changing edges for which **every** possible first difference is unmarked. Equivalently, if all actual first differences could be made small, some $t-1$ of the clamped supports at a common vector would have to cover all but fewer than $R$ switches. This last necessity also follows with an **attained** vector by omitting unattained ones in the union bound.

## How to obtain actual changes

Use the [product hypotheses](https://github.com/amcnamara/research-complexity/blob/c545f8ada7c3ae80576603428485c9fcdda0ae6f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-order-mixing/orders.md#one-cube-before-the-orders) with $n$ separate hard tasks. Each has a top dominating the donors and failures. All donor and top combinations lie in $X$, and a failure with successful background lies in $Y$. No positive circuit of price $`P^{a+6}`$ separates donors from failures in any task. All maps below have at most $`2^P`$ donors per task.

For one order of the NOTs let $D$ be the maximum number of disjoint nonempty integer intervals $(l,r]$ with $`0\le l\lt r\lt2^k`$ where no positive gate budget $`P^a`$ suffices on $`X_{p\ge l},Y_{p\le r}`$. As in [the certified test](https://github.com/amcnamara/research-complexity/blob/a28c612daef12123ac142ebc156a7bee07499fa1/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-certified-windows/plateaus.md) and [the packing rule](https://github.com/amcnamara/research-complexity/blob/a28c612daef12123ac142ebc156a7bee07499fa1/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-packed-drops/packing.md#minimum-rule), greedily hit the hard intervals at the earliest remaining right endpoint. Cutting before each hit gives $D+1$ bins with a positive comparison of that price on each corresponding pair of tails. For a singleton clamp to its word and fold the clamped digits backwards from the answer, AND at a proposed one and OR at a proposed zero. The first mismatch decides, and the answer is correct on ties. This uses at most the original gate count. In particular $`D+1\le 2^k`$.

For each task take a law under which a positive test of size $`P^a`$ rejecting all failures accepts less than $`P^{-4}`$ donor mass. If one could repeatedly remove at least this fraction, the OR of $`O(P^5)`$ tests would exhaust the donors in violation of the price. Use the uniform law on the nonempty remainder. Draw independently. At a given switch, conditional on every other donor, its top endpoint fixes a bin. A failure has word at most the top word by monotonicity. The bin comparison therefore rejects all failures, and accepts any donor in the same bin. So each cube edge has probability below $`P^{-4}`$ of no bin change. The same holds for any step of any fixed restoration order.

For $`n\le P`$ there is a single donor choice with both a fraction $`1-O(nP^{-4})`$ of centers having **all** neighbors in different bins and a fraction $`1-O(nP^{-4})`$ of orders having a bin change at every step. Average the sum of the two bad fractions. In particular the underlying vector changes on those edges irrespective of a subsequent change of the NOT order. No claim of the same **bins** after reordering is needed.

## Direct consequence on the very restoration cube

On **any** such cube with $`n=\Theta_a(P/\ell)`$, propagate constants in each single clamped producer, contract identities and delete all paths that no longer feed it. Color each remaining input by its task. If $b$ original binary gates with at least two colors survive, the function depends on at most $b+1$ tasks. Indeed contract each pure input region to one input name per color. When the root is mixed, the subgraph of its mixed gates is connected to that root, so at least $b-1$ of the $2b$ input occurrences come from mixed gates. There are at most $b+1$ occurrences left. A pure or constant root uses at most one task.

Mark the producers with $`b\lt n/(2t)`$, taking those colors as their support. The union condition holds with $R=n/2$ for large $n$. Using (2) with $`t\gt2C`$ now suffices. Thus almost every center has $`\Omega(n)`$ neighbors for which **every** actual first difference has $`\Omega(n)`$ surviving mixed gates in its own cone, for any allowed order. The lower bound here is on the literal binary restoration cube. It needs no extra product structure. It can also be witnessed on good orders. Under the uniform center and uniform neighbor law each directed edge starting at layer $j$ has probability $`1/(2^n n)`$. Under a uniform restoration order and a uniform step its probability for an upward edge is $`1/(n\binom n j(n-j))`$, at least $`1/(2^n n^2)`$. Thus any constant mass of successful upward or downward edges, oriented upwards, has at least inverse-linear mass in this latter experiment. This exceeds the fraction of bad orders. For a downward edge apply this comparison after reversing its orientation.

The factor from number of tasks to number of raw ports needs more than the last support bound. We next use many independent positions within each task to limit the supports of small cones on another cube of the same installation.
