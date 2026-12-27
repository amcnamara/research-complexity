# A bounded list of reusable rows

Use $`L(n)=\lceil\log_2(n+2)\rceil`$ and $`g(n)=L(n)^3`$. The [supplied-word criteria](https://github.com/amcnamara/research-complexity/blob/eaf16b5b2cb201a035b41449038415792a0fe5f8/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-length/data.md#one-word-versus-every-word) have an exact interpretation in the [forward interface](interface.md). A **fixed number of different rows** suffices to describe the supplied information, even when the schedule of row choices is arbitrarily long.

## Raw queries and fixed tests

A blank nondeterministic machine $M$ has one extra marked, two-way, read-only binary word $x$. It does **not** see $n$. Use the one-sided unit-step work tapes and joint transitions of the [length comparison](https://github.com/amcnamara/research-complexity/blob/eaf16b5b2cb201a035b41449038415792a0fe5f8/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-length/bounds.md#statements). Write $B(x,n)$, suppressing $M,c$, for absence of an accepting halt on $x$ at any actual time $`s\le n`$ with at most $`cL(s)^2`$ visited cells per work tape on that run. Charge origins and final moves. The read-only word is exempt. Only query $`|x|\le g(n)`$.

* $A(g)$ requires one nondeterministic recognizer of $B$ on every legal query, with polynomial shortest accepting time per $M,c$ uniformly over words at clean bounds.
* $J(g)$ requires one such recognizer of cleanliness itself, namely $`\forall |x|\le g(n),\ B(x,n)`$, fast whenever that statement holds.

The bound is unary. As before, the first bad bound persists because the work test uses $s$, and the permitted lengths grow. A description with any failure has only finitely many clean queries. Both definitions require correctness at all bounds.

In the [short-row format](https://github.com/amcnamara/research-complexity/blob/307447e38aa18fbffe76052aee14587989f7acb9/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-onesided/guards.md#two-tests-using-disjoint-pairs-of-bits) take

```math
t\ge1,\qquad w(t)=\max(1,\lfloor L(t)^3/8\rfloor),\qquad N(t)=2t w(t).
```

From rows $`r_0,\ldots,r_t`$ of $w(t)$ bits each, form $t$ blocks. In block $i$, output for each column the bit of $`r_i`$ then that of $`r_{i+1}`$. The test $`D_{\rm short}`$ requires this form, including equality between the new bits in one block and the old bits of the next. Views of the same row must agree. Lengths are strictly increasing. Untyped lengths including zero fail. For a fixed positive integer $k$ let $`D_k`$ additionally require at most $k$ **distinct** rows among the $`t+1`$ rows. The test is polynomial by direct comparison. In particular $`D_1`$ adds just equality within each bit pair. At $k=2$ there can already be $`2^{t+1}`$ schedules on two fixed distinct rows.

**Exact result.** For each fixed $`k\ge1`$,

```math
\begin{aligned}
 A(g)&\iff\mathcal A_{D_k}\iff O(F[D_k])\iff\mathcal U_{D_k},\\[0pt]
 J(g)&\iff\mathcal J_{D_k}\iff S_N(F[D_k]).
\end{aligned}
```

Thus a polynomial length statement for one word does not require that every whole stream fit in that word. The following proofs keep the same role for the recognizer, and all conversions of descriptions are independent of the query.

## From an immutable word to a repeated stream

To recognize raw absence with the interface, compile $M,c$ into one forward error tester. At bound $n$ choose

```math
 t=(n+2)^8,\qquad m=N(t).
```

Both maps are strictly increasing and polynomial on unary arguments. Since $`L(n)\le 2\log_2(n+2)`$, $`L(t)\ge4L(n)`$ and $`w(t)\ge8g(n)\ge2g(n)+1`$. Use the **same** row throughout, namely $`1^{|x|}0x`$ padded with zeros to width $w(t)$. The stream belongs to every $`D_k`$.

The tester inverts the length map on the binary length track by bounded counters, rejecting off-image lengths. It checks the row code including the supplied length limit and spare bits. It also checks equality within **every** pair, including after a simulated stop. Only on $`D_k`$ do these local equalities imply the stream really carries a single immutable row. Indeed, the between-block equalities chain all the copies. No comparison against forgotten data is assumed.

Keep the simulated word-head address, initially the left marker. In each block recover the symbol at the requested address by scanning the old bits once. Markers are determined by the encoded length. Then take at most one actual joint transition, updating the address with the original boundary convention. This permits arbitrarily many return traversals of the same word within $n$ steps. Keep the simulated work prefixes through $`cL(n)^2`$ and the visited extents. Exceeding this allocation precludes an eligible halt through $n$. On an accepting halt at $s$ require $`s\le n`$ and test the extents against **$`cL(s)^2`$**. Include a possible initial halt at $s=0$. After that halt just complete validation. Never let padding increase the simulated time allowance. There are at least $n$ blocks and all counters and tapes fit $`O_{M,c}(L(m)^2)`$ visited cells per work tape. The loops have effective polynomial time bounds.

On a supplied code this gives an accepting error precisely on failure of $B(x,n)$. Jointly, every admissible accepting error through length $N(t)$ comes from a legal pair at some earlier or equal bound, which still witnesses failure at $n$. Conversely every failure at $n$ can be encoded at $N(t)$. Thus a clean raw query maps to a clean stream bound. The one-word and joint reductions both preserve the required times. This direction works also for unrestricted $`D_{\rm short}`$.

## From a stream to one word describing a group

Conversely, fix a forward error tester $E$ for $`D_k`$. Describe a group by a word $z$ containing $t$ in a canonical self-delimited binary field followed by **exactly** $k$ rows of width $w(t)$, allowing duplicates. For instance encode $`t+1`$ in $L(t)$ bits preceded by $`1^{L(t)}0`$. Use no other data. A group contains all streams whose rows can be chosen from this list. These groups cover exactly the admissible streams, without requiring a unique group for any stream.

Build one raw error machine with the supplied read-only word $z$. It guesses $t$ by synchronized increments, rejecting zero. Check the encoded scale, length and endmarkers by a bounded scan. Choose the first row index, then choose just the next index per block and carry it as the old index of the following block. Fetch bits from the list by repeated scans with binary addresses, generating the interleaved word directly to $E$. The latter gets the original binary length $N(t)$ and its own time and work limits. During stays retain the current bit. Supply both markers correctly. An early halt can be saved and the schedule completed arbitrarily, since a chosen list is nonempty. This simulation uses $`O_{E,k}(L(t)^2)`$ visited cells per work tape and polynomial time in $`t+1`$. It never stores an entire cubic row. A new guess of an old index **without** carrying the preceding choice could simulate streams outside $`D_k`$.

Use the [increasing parallel timer](https://github.com/amcnamara/research-complexity/blob/7be3c90d3bfa98fcb51e232a3c2546e0284ea21c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-space/windows.md#exact-synchronization-with-a-unary-query). Its increment prefix $P(t)$ is strictly increasing and at least $t$. The test runs in parallel with a counter having $L(t)$ digits of $e$ bits each, with a full sweep and return per increment. Freeze a completed result until the actual halt at

```math
T(t)=P(t)+(2L(t)+1)2^{eL(t)}.
```

Choose $e$ effectively to dominate the simulated clock, including initialization and all list scans, and take $`e\ge k+4`$. A bad length can be detected at the first excess bit. Then $`L(T(t))\ge e L(t)`$ implies

```math
2L(t)+1+k w(t)\ \le\ g(T(t)).
```

An effective fixed work coefficient covers all extents at that actual halt. The timer uses reusable prefixes and never walks through a tape of length $T(t)$. Its strict increase survives plateaus of $L$. It and its unary query can be computed in polynomial time per description since $`2^{L(t)}\lt 2(t+2)`$.

**Joint use.** Given a horizon $h$, choose the largest $t$ with $`N(t)\le h`$, answering clean immediately if none exists. Ask the joint raw question through $T(t)$. Every earlier error has a list fitting this budget. Any qualifying raw acceptance must be on a correctly typed list for some $`j\le t`$, hence yields an admissible erroneous stream through $h$. No nondeterministic answers are complemented.

**Pointwise use.** Accept failed $`D_k`$ directly. On a valid stream take a list of its distinct rows, repeating entries to fill $k$ slots. The unrestricted recognizer can do this deterministically in polynomial time. Check membership in the group and ask for absence on that list $z$ through $T(t)$. The scale field excludes other scales for this word. A positive answer guarantees the individual stream is good. At a clean stream bound every earlier group is good too, so the queried raw bound is clean. The short accepting branch therefore suffices, with a polynomial uniform over all schedules at the given scale.

Always permit another branch that checks the individual stream exhaustively. At a mixed bound a good stream need not belong to any entirely good group. For $t=k=2$ the rows have width one. Put an error only on row sequence $000$ and query $010$. Every two-entry list generating the latter also generates the former. The group test alone is incomplete. No polynomial time on this exceptional branch is claimed.

The group argument uses only a cover by **safe generators of admissible inputs**, a polynomial witness of membership in the chosen group, and a squared-work nondeterministic test for an error anywhere in one group with the stated scale control. Selecting schedules is internal to that test. [Groups.lean](Groups.lean) checks the logical cover implications and the finite-prefix maximum. The clocked simulations are hand arguments.

## Controls

[dictionary.py](dictionary.py) checked all 262,164 streams for $t=1,2,3$. Exactly 4,108 passed the between-block tests. Lists with one or two entries covered precisely the corresponding restrictions. It also checked 258 address requests including a full traversal and return on a 120-bit supplied word, a changed bit, nonzero spare padding and an actual-time test. A stop at time 30 visiting 26 cells exceeds $`L(30)^2=25`$, even at horizon 1,024. There were 65,536 scale checks, 262,144 list-length checks and 7,168 inclusive horizon comparisons. Large repeated streams were represented by their rows for the address checks.
