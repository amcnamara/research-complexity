# The exponent of a binary history clock

CLOCK · candidate for [clock](../../../../../../OBLIGATIONS.md) · 27 December 2026 UTC

**Yes, for each fixed rational exponent in the question.** The compiler takes the machine $M$, a positive integer $c$ and the rational $`\rho`$. It returns one verifier and one length function for all source times and inspection horizons. The verifier may depend on $`\rho`$. The price of the tape contents is their joint binary information per column. Pay the extra fields once per group of columns and use the final time digit to determine exactly how many columns in the outer part of the square are live.

## Claim and model

Let $M$ be nondeterministic with $k$ blank one-sided tapes, alphabets $`\Gamma_a`$ and one head per tape starting at zero. Each joint read, write and unit move or stay costs one step. Use the given origin and halting rules. For $`t\ge0`$ put

```math
L(t)=\lceil\log_2(t+2)\rceil=1+\lfloor\log_2(t+1)\rfloor,\qquad
Z=\prod_{a=1}^k |\Gamma_a|,\qquad
\sigma=c\log_2 Z.
```

Write $S$ for the set of times $t$ of legal accepting runs visiting at most $`cL(t)^2`$ distinct cells **on each tape**. Include the initial heads and every move, including the move into a halting state. The budget for every row comes from the actual final time of this run.

For any fixed rational $`\rho\gt\max(1,\sqrt{\sigma})`$ there is an effective binary deterministic one-way two-head finite automaton $A$ with a strictly increasing integer map $G$ satisfying

```math
\begin{aligned}
\{\,|v|:A\text{ accepts }v\,\}&=\{G(t):t\in S\},\\[0pt]
\max_{\text{configurations on }v}|x_1-x_2|&\le L(|v|)^2\quad\text{for every binary word }v,\\[0pt]
G(t),\quad\text{time to output }1^{G(t)}\text{ from }1^t
&=O_{M,c,\rho}\big((t+2)^\rho\big).
\end{aligned}
```

The two named heads start on the left marker, read simultaneously and each stays or advances right one bit, never past the right marker. Include both markers and halts in the position bound. The machine cannot test positions or coincidence and has no extra storage, clock or knowledge of length. All runs halt. This extends the [previous square construction](../logic-clock-square/square.md) at `3352be8b3eb7c38c18ca76192e0b9983cd5e2000`. Its [independent review](../logic-check-square/review.md) at `08c0f3efc94db0961a5bb56e0cf6101767e47172` covered the earlier map only.

## Finite table and exact cost per block

Write $`B(z)=\lceil\log_2 z\rceil`$ for positive integers, including $`B(1)=0`$. Fix the finite list of tags giving a source state with a joint outgoing instruction or a legal accepting stop, and let $`\tau`$ be its fixed bit cost using at least one possible code. Invalid combinations reject. For a positive integer $q$ take $`w=cq^2`$ columns per block. Each column has one symbol on each tape. A history block has the following payload.

| Item | Bits | Rule |
|---|---|---|
| All symbols | $`B(Z^w)`$ | Encode the rank of the entire array, in column order, with the blank tuple of rank zero. Reject out-of-range ranks. |
| Head offsets | $`k B(w+1)`$ | On each tape use zero for no mark here and offsets one through $w$ otherwise. |
| Joint tag | $`\tau`$ | Repeated throughout this row. |
| Residual | $`B(q)`$ | Repeat $`r-1`$ throughout the history with $`1\le r\le q`$. |
| Time | $q$ | One digit at selected positions, zero elsewhere. |

Every block also has **three header bits**, one bit for timer or history and two for its role. Timer and history payloads occupy the same space. Timer digits use $p$ bits at selected blocks and are zero elsewhere. All unused bits are zero. Enforce these conventions and reject all unused codes. Define

```math
\begin{aligned}
H(q)&=B(Z^w)+kB(w+1)+\tau+B(q)+q,\\[0pt]
p&=\max\{q,3,\lceil\sqrt{H(q)+3}\rceil\},\qquad D=2^p,\\[0pt]
b&=3+\max\{p,H(q)\}\le p^2 .
\end{aligned}
```

Thus every insertion, delimiter and repeated field is charged at the full block width $b$. The last inequality uses $`p+3\le p^2`$. Since the symbols are ranked jointly even for alphabets of non-power-of-two size,

```math
H(q)=\sigma q^2+q+O_{M,c}(\log(q+1)),\qquad
\lim_{q\to\infty}\frac pq=\max(1,\sqrt{\sigma}).
```

Search positive $q$ in order until $`p/q\lt\rho`$. All comparisons can be exact. For $`\rho=a/d\gt1`$ with positive integer numerator and denominator the other strict input test is $`2^{a^2}\gt Z^{cd^2}`$. Take the bit length of $`z-1`$ for $`B(z)`$ and use integer square roots. A one-symbol alphabet contributes no symbol bits. The table can be very large and compilation time is unrestricted. No integer that varies with the inspection horizon enters this table.

## Growth and timers

Use the following four roles. The selected blocks, in left-to-right order, carry digits from least to most significant.

| Role | Selected | Meaning |
|---|---|---|
| O | No | Older block |
| U | Yes | Older block |
| F | No | Newly inserted side block |
| E | Yes | New corner and sole end flag |

Move together off the left marker. Check $D$ zero **bits** together, then read one zero-digit timer block of role E with the leader alone. This starts level one. At every completed row the trailer is at its beginning and the leader immediately beyond it. The trailer can therefore supply the validated roles for the next row, including where it must end.

* At fixed level read pairs of blocks in lockstep and preserve every role, including F. Require one common new kind. The old E determines the end of the comparison.
* To grow, pair each old block with a new timer block. Map U and E to U, and O and F to O. After each selected old block read exactly two F blocks with the leader alone. After processing the old E including its two inserts, read one E with the leader alone. Require the all-zero timer in this new row.

In both cases the trailer advances the width of the validated row and the leader advances exactly the new width. At level $j$ there are $`j^2`$ blocks and $j$ selected. Indeed growth adds $`2j+1`$ blocks and one selected block. In particular level $`i+1`$ has $`i^2`$ older blocks, $`2i`$ fresh sides and one corner. All same-level pairs preserve this partition until the next growth. There is no additional delimiter.

The timer starts at zero at each level. Check successive additions of one with a single carry in base $D$ on the $j$ selected blocks. Track whether the validated row is all maximal on these digits. Use $D$ laps, with a finite lap index advanced on each wrap. Require exit exactly at the last all-maximal row of the last lap, giving $`D^{j+1}`$ timer rows **including** the zero row brought in at entry. At exit read the first pair as usual. Its new kind selects either growth or the initial history at this same level. Enforce the respective role and payload checks on this first pair too. All earlier timer pairs must be timer continuations. Thus missing input or an early kind change never authorizes growth.

All block operations above expand to fixed sequences of simultaneous bit steps or leader-only bit steps. A block can be buffered in finite control. Reject a premature right marker in place. Each complete iteration consumes input and all intervening stationary work is bounded by the fixed table. This also proves halting on malformed inputs.

## Exact capacity on one shared history

Suppose entry to history is at level $`h=i+1`$. Learn $r$ on the first history block and enforce it on every history block, including the first and last. At level one the sole block is E. Use these live prefix lengths **per tape**.

```math
\begin{array}{c|c|c}
\text{role} & \text{number of blocks} & \text{live columns per block}\\[0pt]\hline
\text{O or U}&i^2&cq^2\\[0pt]
\text{F}&2i&cqr\\[0pt]
\text{E}&1&cr^2
\end{array}
\qquad
c\big(i^2q^2+2iqr+r^2\big)=c(qi+r)^2 .
```

All inactive tails are blank and unmarked. Concatenate only live prefixes, so the neighbor of the last live cell of a nonfinal block is the first live cell of the next. Enforce one mark per tape across the whole row. In finite control the block rank and offsets expand to all its individual cells. There is no need to store $i$ or a global address.

1. The initial history row must have all cells blank, heads at zero, the initial state and time value **one**. Enforce a common tag per row. On each continuation validate the joint instruction against the state, all scanned symbols and any origin tests. The alphabet and the tuple of information accumulated across the row are fixed. Omit outgoing instructions at forced halts. A stop needs a legal accepting state.
2. Check that the next row has the specified state and writes exactly at the old heads, with all other symbols unchanged. Each new mark must be explained exactly by the old mark here with a stay or by an adjacent old mark moving here. Use the same instruction throughout. Check this with one cell of delay across the concatenated live tape, including across a skipped inactive tail. Handle a prohibited or clamped left step by the source convention at the first cell. Flush the last check at E and reject any right exit there, even on a terminal move. This includes a single live cell.
3. On every such pair add one in base $`2^q`$ at selected blocks, rejecting carry out of E. Require a stop row to be followed immediately by the right marker at the leader. Its digit $z$ at E must satisfy $`2^{r-1}\le z\lt 2^r`$. Halt in place. No suffix can pay for a wrong choice of width.

After exactly $t$ source transitions, the history holds $`t+1`$ in $h$ digits. The last test, with no wrap, is equivalent to

```math
2^{qi+r-1}\le t+1\lt 2^{qi+r}
\quad\Longleftrightarrow\quad
L(t)=qi+r,\quad 1\le r\le q
```

where the range check on $r$ is imposed throughout. Thus $`i=\lfloor (L(t)-1)/q\rfloor`$, $`h=i+1`$ and $`r=L(t)-qi`$ are forced. Either end of the interval matters. The lower bound prevents inflation of the budget and the upper bound fixes the exact residual even within a level. A stop on the initial row gives $`h=r=1`$. Timer and comparison steps never count toward $t$.

Unit moves from zero make the visited cells a prefix. The initial row and all compared rows therefore certify the budget $`cL(t)^2`$ on every tape. Conversely for any qualifying run take the forced level and residual, encode all timers through this level and its $`t+1`$ configurations with the actual instructions and time digits. The largest count fits, all visited cells fit, and every test passes. There is room to use the entire final budget early in the run.

## Distance paid before every attempt

Let $`P_i`$ count bits through the first $i$ complete timer phases, including the header. Then

```math
P_i=D+b\sum_{j=1}^i j^2D^{j+1}\ge D^{i+1}.
```

Use the header for $`i=0`$ and the last phase otherwise. For actual word length $m$, the header has distance zero. Before any leader-only move toward level $`i+1`$, necessarily $`m\ge P_i`$. The old gap is $`bi^2`$, zero for the first block. Only validated old selections and the one corner permit up to $`2i+1`$ extra blocks. Reading a pair preserves the gap even partway through the pair. A partial insert can add at most its charged size. Hence the gap in this attempt, the ensuing phase and any history there satisfies

```math
|x_1-x_2|\le b(i+1)^2\le \big(p(i+1)\big)^2\le L(m)^2.
```

This includes early rejection, the step onto a marker and a wrong kind or role anywhere in the first pair. A correct growth prefix cut one bit before its first peak has gap $`b(i+1)^2-1`$ on reaching the marker. The bound was already earned at $`P_i`$. On a successful word the maximum is exactly $`bh^2`$.

## Exponent and unary cost

The forced length at every time is

```math
G(t)=P_h+bh^2(t+1),\qquad
h=1+\left\lfloor\frac{L(t)-1}{q}\right\rfloor,\qquad
G(0)=D+bD^2+b.
```

There is no extra row to announce $r$. The first term is nondecreasing and the second strictly increasing even at a change of level. The preceding two directions therefore give equality of raw length sets. Use $`t+1\le 2^{qh}\le D^{h+1}`$ and bound the sum by the geometric series backwards from level $h$ to get

```math
\begin{aligned}
G(t)&\le (1+3bh^2)D^{h+1},\\[0pt]
D^{h+1}&=D^2\big(2^{q(h-1)}\big)^{p/q}\le D^2(t+1)^{p/q}.
\end{aligned}
```

In particular the former polynomial estimate in [the square result](../logic-clock-square/square.md) can be sharpened without charging the number of levels as a power of time. The improvement to the leading exponent comes from advancing by $q$ time bits per level and paying $`B(Z^{cq^2})`$ for the entire symbol array. Here $`h\le L(t)`$ and $`p/q\lt\rho`$, so even a fixed extra power of $`\log(t+2)`$ is absorbed by the slack.

On a deterministic multitape machine, count the unary input in binary in $`O((t+1)L(t))`$ time, including returns to the low end. Compute the level and the sum in time polynomial in $`L(t)`$ by successive shifts, multiplication and addition on $`O_{M,c,\rho}(L(t))`$-bit integers. Write all $`G(t)`$ unary symbols, allowing a full counter decrement and return per symbol in $`O(G(t)L(t))`$ total time. These three costs fit the requested exponent. All constants here can depend on the fixed compilation parameters.

An exact query at $`G(n)`$ tests membership of $n$ in $S$. An inclusive query through $`G(n)`$ tests whether some qualifying time is at most $n$, and complementing it once tests absence. This holds also at zero. The corresponding [enabled path](../../../../../../TWO-HEADS.md) has vertex bound $`2(1+G(n))`$ for either comparison, with the disabled labelling providing zero. A polynomial-per-description inspector would be applied to one fixed description. Its own unknown polynomial composes with this map. This places no degree bound on that inspector and requires no effective extraction of its exponent.

## Scope of evidence

[Holzer, Kutrib and Malcher, Example 9](https://arxiv.org/pdf/0906.3051v1#page=5) give the adjacent-configuration check with two one-way heads. I use the [joint row rules](../logic-syntax/rows.md) at `8fbddf57e266da9570d301865d710ef3ff69ec3d`. The earlier [transfer comparison](../logic-clock-square/transfer.md) discusses constant synchronization and the change to a length-dependent cap. The addition here is the exponent calculation with joint binary ranks, forced residual and partial sides, while retaining that cap even on rejection. Priority is open.

* From `lean/` run `~/.elan/bin/lean -t0 -DwarningAsError=true` on [Packing.lean](Packing.lean) using its repository path prefixed by `../`. Lean 4.19 checks the terminal quotient and residual, exact cell count, strictness, paid prefix inequality, geometric sum and the integer bound $`G(t)^q\le ((1+3bh^2)D^2)^q(t+1)^p`$. Printed axioms are subsets of `propext`, `Classical.choice` and `Quot.sound`. The [prior schedule](../logic-clock-square/Schedule.lean) applies to the selection projection of the four roles and the [prior counter](../logic-clock/Counter.lean) at `1adb9660b57cfce23be8cfee0a02012f03d060d9` supplies the lap arithmetic. The new role checks, concrete finite control, link to the movement hypotheses, source semantics and asymptotic estimates are hand arguments.
* From this directory run `python3 -B tests.py` with assertions enabled. The [binary control](packing.py) specializes to independent stay or right moves and arbitrary joint writes from any read tuple, plus a legal stop. Only the driver indexes the word. It checks the gap at each chunk end against the length consumed **before** the chunk. The [encoder and tests](tests.py) use absolute head positions, whole tapes and selected offsets $`a(2h-a)`$ for $`0\le a\lt h`$, since growth shifts each selected block by twice the number of its selected predecessors.
* The checks passed 252 arithmetic endpoints for six descriptions, including singleton and mixed nonbinary alphabets. For one binary tape, $`c=1`$, $`\rho=101/100`$, the search returns $`q=101`$, $`p=102`$, $`b=10329`$. This case uses integer arithmetic only. Full binary tests use smaller parameters. For $`q=2`$, one binary tape and $`c=1`$, $`p=4`$ and $`b=16`$. The tests cover all 4,128 proper prefixes and all single-bit flips at time zero, 227 cuts through growth at levels one through three, mutations of inserts, unused cells and row fields, plus time overflow and a leading zero. A mixed binary and ternary pair tests the symbol rank.
* In the binary one-tape test with $q=2$, $`t=30`$ gives $`h=3`$, $`r=1`$ and 25 live cells. A run that writes all 25 cells then idles has the same accepted length as a run that stays at the origin throughout. Four different contents give 16 joins after the first 26 history rows, with precisely the four matching joins accepted. At time 25 the 25th right move fails even as a terminal move. At time 30 claiming $`r=2`$ to accommodate that move fails the final digit test. At time 31 the same level really has 36 cells, 31 right moves succeed and a false $`r=1`$ fails even on an idle trace. A separate one-symbol source idling for 62 steps still pays for the elapsed time.

This is a candidate for fresh review. In particular, try to cross a skipped tail with a left move, change the residual at a boundary, or switch phase with an incomplete last pair. The construction gives a family indexed by fixed rational exponents. It leaves individual endpoint attainment and the cost of other encodings open.
