# A sufficient level using the scanned tape intervals

The [time calculation](timer.md) gives a direct bound that preserves all branches. Its cost is sensitive to the frame. Write the binary numeral of $j$ as $1y$ with $`b=|y|`$. On a legal frame write

```math
 y=f(e)f(x)1^a,\quad f(z)=1^{|z|}0z,\quad H=2^a,\quad
 m=|e|+|x|,\quad b=2m+2+a .
```

Here $e$ is the inner table, $x$ its input and $H$ its move limit. Write $q$ for its number of tapes, $`q\le |e|`$. Use [the actual fields and scan passes](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md#fixing-the-universal-scans). For these scans a sufficient level for the equivalence with existence is

```math
 \min\{n,C(j+1+Hq(b+2))\}. \qquad (4)
```

Take the last summand zero for a failed parse. This is a sufficient bound, with no necessity assertion. On every frame it is $`O((j+1)\log(j+2))`$. It is **linear** when $`(b+2)q\le 4^{m+1}`$, including all sufficiently long inputs of each [standard complete reduction](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#uniform-simulation-cost). The remaining frame lengths are sparse in each binary length band. Neither sparsity nor completeness on a subfamily settles the required implication at every scheduled size.

## Why the scan width is enough

A useful more general parameter is $D$, a strict upper bound on every physical head position, with the leftmost cell numbered zero, in a genuine prefix on guess $j$. Include all legal choices, failed branches up to failure, the timers and the hold. A level $`C_0(j+1+D)`$ suffices if $`D\lt s`$, for an effective constant depending only on the physical implementation. This statement only needs the bound on the **comparison run**, with no spatial hypothesis imposed on the laws.

Retain the setup path from the time proof. There are no horizontal returns in at most $D$ steps at $X$ by the same closed-list test, allowing two paths of length $D$ in that proof. Put $`F=\max(D,j+3)`$ and similarly exclude returns before position $F$. For large schedules here $`F\lt s`$. For each time use a measured first column and read the horizontal prefix of $F$ cells, including the tag and every tape field. Every such reading has a positive extension to the corresponding prefix at the next time until the last row. Indeed its named vertical neighbours may be requested, their ties are preserved, and their horizontal joins agree by commutation. Alternatively take the successor first and read its prefix. Each individual update can be tested with both prefixes retained. The time index increases by exactly one. Projection leaves a positive next reading with the original setup retained.

Start with the blank prefix and follow these extensions, forgetting each old prefix once the new one has been obtained. Inductively the chosen tag gives an enabled joint instruction of a real comparison configuration. All its actual heads are in the prefix and their symbols are tested. The bound on genuine prefixes puts the resulting heads there too. Each tape has at most one observed head in the row by the distinct-pair argument in [the time proof](timer.md#time-on-an-ordinary-first-column). The new head at its true destination is forced by the local arrival. No unobserved incoming head can add another in the prefix. Only the old heads write, and no cell outside the prefix has been visited by this genuine branch. Thus the comparison configurations, completed by blanks, follow **one** path from the initial state. In particular one does not splice two choices just because their measured times agree. At the end the stop must be accepting. The [square compiler](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md#transition-counts-including-zero) gives a balanced graph at the specified size.

This argument takes a path through finite supports. At each step only two prefixes, the setup list, auxiliary time readings and the local tests are live. It does not retain all names of a path or use a joint distribution over its time steps. The calculation also works at full level by taking one full answer and its graph extension. Conversely the actual square yields the laws under its real row ties and histogram at every level. Name the isolate first and distribute the remaining winner and loser names in their respective classes.

## Width of the fixed scans

Use the [counts of fields](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/clock.md#a-bound-on-actual-markers) and the [specific passes](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md#fixing-the-universal-scans). The bound here uses the extent of the scanned intervals. A bound on the number of nonblanks alone would not suffice.

* The guess, data and timers stay within $`j+2`$ cells apiece in setup. Unary conversion scans the delimited input with binary increment and reversal on counters of length $`O(b+2)`$. Copies of the unary input cost $`O(j+2)`$. Parsing and validation take polynomially many steps in $`b+2`$ after conversion. Even that full travel allowance fits $`O(j+1)`$ since $`2^b\le j`$. This includes failed parses.
* On a valid input the doubled tally and step counter occupy $`O(H+1)`$ cells. The two buffers have $q$ tape blocks each of $`b+H+2`$ slots. Each slot has a head field, a padded field of width $`b+1`$ and fixed delimiters or tracks. Their total length is $`O(q(b+H+2)(b+2))`$. Each of at most $b$ expanded records has two state fields and $q$ triples of padded fields with fixed markers. The list, one-record scratch and work for offsets have length polynomial in $`b+2`$.
* In these routines head travel is by passes on those intervals, with loops to field, slot and tape markers, bounded lookahead, resets to origins, copying, erasure and role swaps. The buffers are reused on every move. The hold does not allocate a new region. Thus even summing the lengths of the intervals, allowing constant margins and the polynomial validation allowance, gives $`D=O(j+1+Hq(b+2))`$. This uses the stated scans on the fields themselves. Additional long sweeps through unmarked space in a different implementation would require a separate travel bound.

This proves (4), with the finite initial segment covered by increasing $C$ to reach $n$. Effective constants follow by counting the fixed tracks and routine bounds and using exponential domination of each fixed polynomial in $b$.

## Location of the remaining logarithm

By the binary frame formula,

```math
 \frac{Hq(b+2)}{j}\le \frac{q(b+2)}{4^{m+1}}\le\frac{m(b+2)}{4^{m+1}} .
```

In particular $`m\ge\lceil\log_2(b+2)\rceil`$ suffices for the linear conclusion since $`m\le b`$. For the standard reduction the table is fixed, the input length grows and $a$ is linear in that length up to fixed constants. The condition therefore holds eventually. There are fewer than $`\sum_{m=0}^{\lceil\log_2(b+2)\rceil}(m+1)2^m`$ exceptional frames per band, counting even invalid choices of the binary strings and allowing at most one suffix length for each pair. This is $`O((b+2)\log(b+2))`$.

For a **fixed** small table and fixed input with suffix length tending to infinity, $`H=\Theta(j)`$ and the specified padded buffer alone has $`\Theta(j\log j)`$ positions. Equation (4) therefore leaves a genuine difference of hypotheses on this family. It gives no observation lower bound. Deterministic continuations on such frames are already covered at linear level by the [measured stack proof](timer.md#what-can-now-be-simulated).
