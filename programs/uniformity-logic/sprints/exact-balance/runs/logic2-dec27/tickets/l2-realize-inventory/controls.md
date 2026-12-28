# Adverse tests and number of active copies

Use the [uncompensated laws](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/result.md) and the original radius from [the named-ball test](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/graphs.md). We can sum the required equalities over **any** set of unlabelled types. We can also condition on a union of outcomes at the same observed names by taking a weighted average. These two operations allow a test to forget details while the underlying observations still give complete named balls.

In the intended port templates a ball centred at the cell root hub recognizes that role, decodes its full letter and can read the cut flags of its predecessor above. Indeed a hub is degree three with no leaf neighbour. The root has the tail and the two specified arm codes, one variable. The other hubs have different signatures. The [connection and leaf checks](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.md) and at most one vertical step fit well inside the stipulated radius. An observation one step down its tail can also read this information. These are properties of **unlabelled** rooted graphs. No order on vertex names is needed to count the roots.

## The single direct test already fails

Use the first left vertex $u$ in the [original stream schedule](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/streams.md#the-joint-laws-on-actual-cells). It has at least two distinct right neighbours from expansion before adding the separate identity edge, hence at least three incident edges with multiplicity.

Deleting $u$ leaves at most two components. Indeed in any component not containing the identity mate of $u$, the surviving identity matching pairs all vertices perfectly. Thus it has positive left size and would violate expansion if that size were at most $`N/2`$, since no original neighbour of those left vertices was deleted. There can be at most one such component. The component of the mate accounts for the remaining possibility. Some two edges from $u$ consequently lead into the same component and lie on a cycle, possibly a parallel pair. Toggling this cycle preserves the full modified equations and interchanges the two values of either of its incident bits on the observed star. Both values have probability one half.

There is exactly **one** root with column flag $X$ and with row flag $Y$ on the preceding row. It lies at column zero of row one, the first write immediately after Start. Count just such roots whose indexed instruction writes a one on a chosen one of those cycle edges, identified by tape colour. All the relevant unlabelled types together have expected count $`1/2`$. This contradicts integrality even with no conditioning. Conditioning at the first tail position of this cell on the revealed write gives total one or zero. Thus even allowing real inventories would fail the conditional test at level two. All other centres contribute zero to this sum. Randomly permuting names within the role classes cannot cure the unconditional failure.

## A universal example with a fluctuating held buffer

The physical layout has no literal first simulated writer at physical row one. Here is a different test on a concrete instance of the [original single-stream universal construction](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md#one-family-of-rejected-frames). It specifies choices left open by that construction. Keep the layout's padded unary fields, writing symbol index $i$ as $`1^i`$ followed by zeros to the common width. Use symbol indices one and two for the two stored bits respectively. Use a dedicated bit track for symbol fields of a configuration buffer, zero outside those fields. As in the pinned scans, swap and erase the old buffer and hold the final configuration through the unused timer ticks. These details allow a one-letter count. The compensated result does not require this particular bit representation.

For the increasing matchings take two further identity colours in addition to the mandatory identity. These are constant extra lists of the same kind. The original proof requires only a fixed bound on their number and the expansion inequality, so they can be included in choosing its described table. Choose the first mandatory edge $e$. Each two of its three parallel copies form a cycle. For every other edge $f$ there is such a cycle toggling $e$ and avoiding $f$. The uniform laws on the observed pairs therefore give $`x_e`$ fair and independent of $`x_f`$ individually. No joint independence of the whole collection is needed.

In the single-test construction all written bits survive the return and reads. At the final simulated halt, the live buffer therefore has exactly one symbol field per written edge, besides deterministic symbols. Its role after the swaps is fixed by the schedule. Sum the types of root hubs whose letter has the success-holding phase and a one in the indicated symbol track of this live buffer. If the positive number of such holding **rows** is $b$, the sum of centre indicators in expectation is obtained by adding the terms of

```math
b\left(C+\sum_f x_f\right)
```

for a deterministic integer $C$. The phase is common to the full row and every buffer position lies within the square. The strict power-timer reserve gives holding rows for all large indices. The expression here denotes a sum of local contributions, without introducing a joint law on all the bits.

Condition on one named observation revealing $`x_e`$. For example use the root over its distinguishing field bit on a holding row. One can also use the physical instruction writing that bit on the synchronized copy into the final buffer. On the final stationary simulated finish the stored edge symbols lie away from the heads, and the instruction writes exactly the copied bit. Its index determines that bit. On conditioning on one versus zero, the expected sum changes by **exactly** $b$, since every other term has the same mean. This also refutes constancy for the more detailed named outcomes. This example concerns the old one-copy prescription with the indicated conventions. It does not establish impossibility for every representation of these words, and the new universal result uses a different described table.

## A bounded number of active copies for each fixed level

The coarse bound in [the selection lemma](balance.md) suffices for the growing level in [the history construction](episodes.md#price-and-quantifiers). One can also keep the number of **active** copies independent of the side at each fixed level. Here are the details, since a simple repetition of the two-value trick above would ignore the row backgrounds.

Use $B$ for the fixed bit budget of one ball. Let $D$ here denote the dimension of the response vector, $q$ the number of shifts and $m$ the number of candidate slots. Use all dependence sets up to size $B$, so $`1\le D=O(N^B)`$ and $`q=O(N^B)`$. Pointwise estimates below hold uniformly for sufficiently large $H$ and

```math
N_0\le N\le H^{1/(3B+2)}.
```

Take $`n=O(H^{2d})`$, using $`d=1`$ in the direct case. Put $`r=b_0D`$ for an integer $`b_0\gt (2d+1)(3B+2)`$. Then $`m=\Theta(H/N)`$ and for some fixed $`c_0\gt0`$,

```math
\frac{m}{qr^2}\ge c_0\frac{H}{N^{3B+1}}
\ge c_0 H^{1/(3B+2)},\qquad rn+1=O(H^{2d+1}).
```

In particular $`m\ge r`$ eventually. By choice of $`b_0`$ we obtain
```math
\left(\frac{m}{qr^2}\right)^r\gt(rn+1)^D,\qquad
\frac{\binom mr}{(rn+1)^D}\gt r!(q-1)^r.
```
For the second inequality use $`\binom mr\ge(m/r)^r`$. Thus the same sunflower argument works with $`qr=O(N^{2B})`$ active copies. Handle a single shift by one activation. To pass level $k$ choose $N$ above the constant threshold and at least $`16Bk/\epsilon`$, with $`N=O(1+k)`$. Use this same $N$ for all sufficiently large indicated times. The copy bound is then $`O((1+k)^{2B})`$, independent of $H$. The number of available positions and the waiting time grow. All the chosen copies are internal to one history. A bound uniform in the tested level is not asserted.
