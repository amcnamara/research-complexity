# When can a decision use fewer transcript values?

**Lift3 · lift3-dec28 · supervisor calculation · 28 December 2026 UTC.** Candidate for [reuse and circuit](../../../../../OBLIGATIONS.md). I used the [brief](../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. This compares a single implementation with a redesign. It gives no improvement yet to either endpoint of the fixed-family comparison.

## Count changes of the required answer

Fix any exact Boolean separator $C$ of size $s$ with $k$ NOT gates in the brief's physical model. Choose a topological order and let $t$ be the integer whose digits are its actual NOT **inputs**, first bit most significant. On the promised inputs sort the distinct integers

```math
R(x)=2t(x)+C(x).
```

Read their last bits in this order. Let $B$ equal one plus the number of adjacent changes from one to zero. Omit absent integers. Count both answers separately if they occur at a common transcript. The empty promise is trivial. Set $`h=\lceil\log_2 B\rceil`$. There are at most $`2^k-1`$ falls since every fall crosses a strict transcript increase.

**Claim.** A circuit with $h$ NOT gates gives every required answer at total size at most

```math
(h+1)(s+3k+4)+h+(k+1)(2^{h+1}-1)+2(2^h-1). \qquad (1)
```

Only constants depending on the given circuit and the promise are selected off line. Building a table of every input or every transcript is unnecessary.

**One comparison.** Suppose wires give the complements of the $k+1$ proposed bits of $a$. Cut the original NOT gates, feeding the first $k$ of these wires into their uses. Retain the shared cut producers in order and append the cut output. Fold these $k+1$ bits backwards, beginning at one. For cut bit $c$, complemented proposed bit $b$ and running value $z$, return

```math
(c\land b)\lor((c\lor b)\land z).
```

The cut bits are exact through the first disagreement. At that disagreement both wires equal the correct comparison bit, erasing any later error. All earlier matches pass the result, as does a full tie with terminal one. This implements $`[R\ge a]`$ using $s-k$ old binary gates and at most $4(k+1)$ new ones. The argument includes a final output that is a negated wire. The complemented proposal wires will be computed from earlier decisions alone.

**Selection.** Split just before each fall. Within each resulting segment the answers are zeros followed by ones, either part possibly empty. Use zero as the first start and the first attained integer in each subsequent segment as its start. In each segment store its first positive integer, meaning the first rank with answer one. If none exists store $`2^{k+1}-1`$, larger than every negative rank. Pad to $`2^h`$ entries by repeating the final pair.

Use binary search for the last start at most $R$. At each depth exactly one node has an active flag. Compute each complemented midpoint bit by OR of the active flags whose stored bit is zero. Use one shared comparison, negate it once and AND its two signs with the parent flags to form the two children per node. Repeated starts send ties right and carry the same stored pair. At the leaves do one more comparison, this time with the selected first positive rank. Its value is the answer. There is no need for a NOT there. The root flag is constant one. All node and leaf lookups together use at most $`(k+1)(2^{h+1}-1)`$ binary ORs. Two ANDs per internal node and $h$ physical NOTs give (1). This also works at $h=0$.

This partition is optimal **for splitting this ordered list into contiguous segments with a single increasing threshold in each**. Every fall forces a split. A new decision circuit need not use the list.

## What this would buy

* For $`k\le\lceil\ell\rceil`$ and $`s\le P^8/(2(\ell+2))`$, (1) fits $`P^8`$ eventually. At saturation use (1) itself. Applying a factor of order $`\ell`$ to two already saturated costs would lose the cap.
* At any fixed polynomial size, even with polynomially many original NOT gates, $B=o(P)$ would give a growing saving at some fixed degree. Indeed (1) is polynomial for $B\le P$ since $k\le s$. Conversely, a growing saving gives $`B\le 2^k=o(P)`$ directly. The equivalence is at the level of existence over fixed degrees. It preserves an all-orders or a subsequence qualifier.
* Thus on the fixed family the [conditional Lift2 lower bound](../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) forces $`B=\Omega_a(P/\ell)`$ in every order for every separator of size at most $`P^a`$. If $B\le P$, apply that bound to (1) at degree $a+2$ for sufficiently large orders. Larger $B$ already suffices.
* On a single product satisfying the [counting hypotheses](../../../CONTROL.md), the stronger direct statement is $B\ge m+1$. With the notation of the [descending sequence](../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-shallow/accounting.md#a-descending-sequence), the interval from the odd integer $`2a_i+1`$ to the even integer $`2b_i`$ contains a fall. These intervals are disjoint since $`a_i\lt b_i\le a_{i-1}`$. Additional falls outside this list would also count. This argument neither supplies a larger product nor proves that more falls occur in general.

## A limit on the reviewed construction

Take the [ordered split grouping](../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/independent.md) with $D$ crossing incidences. Keep [one shared selector](../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-27-170342-rank-budget.md#select-once-and-share-the-computation) for the sum of local affine dimensions $r$, with fixed width $w$. Use its padded balanced implementation. Its only NOT inputs are the successive bits of $`\lfloor r/w\rfloor`$. Then

```math
\lfloor (D-2)/w\rfloor+1\le B\le\lfloor D/w\rfloor+1.
```

To see the lower estimate, first allow exactly the tuples fixing any chosen crossing incidences to zero, leaving other bits free. The all-zero row remains. Each group has the full subcube of its free boundary bits, since the internal bits have no constraints. This realizes every positive rank from zero through $D$.

For negatives take one crossing edge with ends $u,v'$. Start with constant table bits given by the indicator of a path from the charged vertex to $u$, empty if they coincide. On the crossing edge alone toggle the entry at address one. The vertex equations now require one on that incidence at $u$ and zero at $v'$. All other vertex equations hold identically. Both endpoints belong to different groups. Keep these two requirements and arbitrarily fix further crossing incidences to zero. This only deletes tuples from one legal column, and the nonempty boundary subcubes realize every negative rank from zero through $D-2$. For every selector value from one through $`\lfloor(D-2)/w\rfloor`$ the preceding value has a positive and the current one a negative. Each such boundary forces a fall. The number of selector values gives the upper estimate.

For the fixed expanding host, bounded group order gives $`D=\Theta(P)`$ by summing expansion over groups once each is smaller than half the graph. Thus even this optimized partition of the selector order has linear length at width four. This is a limitation of the proposed compression on a specific correct $`O(P^6)`$ implementation. It says nothing against changing the order information, increasing width or discarding the selector.

## Attribution and checks

The [earlier interval test](../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-support/rank.md) uses a comparable negative below a positive and forces constancy on a projected cube. Here the lower transcript is positive, the higher one negative, and no port comparability is assumed. The [fixed guard](../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-shallow/accounting.md) and the variable comparison in [the historical account](https://github.com/amcnamara/research-complexity/blob/376173076427d400927457c27e42f0d2fa67efbf/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-two-streams/comparison.md) supply the comparison ideas. The [rank review](../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-cap/review.md) already notes attainment of all positive ranks. The proposed use of the ordered signs and the negative rank test have no independent verdict or priority claim. The two-output review does not cover them.

Run `python3 -B ordered_signs.py` here. The [finite replay](ordered_signs.py) checks 37,448 comparisons with arbitrary tails, 525,348 rank evaluations over all nonempty support sets through $k=3$, and 800 choices of a negative rank, conflicting edge and two-group cut of the complete graph on five vertices. These are local tests. The size estimate, asymptotic consequence and extension to every partition are by hand.
