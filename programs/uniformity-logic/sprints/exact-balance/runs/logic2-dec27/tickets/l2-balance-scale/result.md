# A sharp tolerance threshold for one fixed rescaled clock

BALANCE · [Realization](../../../../../../OBLIGATIONS.md) · candidate for independent review

**Yes.** One change to the machine suffices. With the resulting cell parameter $c$, every qualifying graph through tolerance $c-2$ at a scheduled order already balances. At tolerance $c-1$ **every** scheduled order admits a witness with shortfall exactly $c-1$, including the smallest order and all rejections. The two tests use the same sentence and the same order. This solves the threshold question for the rescaled machine. [Sharpness for the untouched CLOCK](https://github.com/amcnamara/research-complexity/blob/849eff792ce6774bce58349cb271bc1eb1e2d469/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-threshold/evidence.md) remains open.

## Exact statement

Take the [fixed universal blank machine](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md) with the [reviewed time layout](https://github.com/amcnamara/research-complexity/blob/3d7716e17bb40eb0935bfe503e2a9d3b9e0b287c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-layout/review.md). Index every binary word $y$ by the positive integer $j$ with canonical numeral $1y$. Its universal predicate $U(y)$ rejects all malformed words. The old accepting times are precisely the values of $`T(j)=2j+3+(j+2)^d`$ at accepting indices, for one fixed exponent $d$.

Apply the [reset block](block.md) once and then the [one-isolate compiler](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md). This fixes a stretch $L$, a cell parameter $c$ and one ordinary two-variable sentence $`\theta(E,F)`$. Write

```math
W_j=L T(j)+1,\qquad K_j=W_j^2,\qquad n_j=2cK_j .
```

For an even positive order $n$ write $N=n/2$. Use one simple undirected graph of maximum degree at most three on those $n$ vertices. Count as $b$ the vertices whose singleton interpretation of $F$ makes $`\theta`$ true, keeping the same edges. Define $`\delta=N-b`$. The question at integer tolerance $`D\ge0`$ asks whether any such graph has $`|2b-n|\le2D`$. Only the order is supplied.

At $n=n_j$ the possible shortfalls **up to and including** $c-1$ are exactly

| Index | Shortfalls |
|---|---|
| $U(y)=1$ | $`\{0,c-1\}`$ |
| $U(y)=0$ | $`\{c-1\}`$ |

No graph has excess. In particular the minimum tolerance at **each** rejection is $c-1$. Rejections are unbounded even among valid frames. Use a nonaccepting dead start with two states, one tape, three symbols and zero rows, and increase the deadline exponent.

There is also a sharp distinction from other orders. Fix any $`1\le h\lt c`$. At $`n=n_j+2h`$ the shortfalls through $c-1$ are empty on rejection. On acceptance they are exactly $h$ and, when $`h+1\le c-1`$, also $h+1$. These are separate families of orders. Each family uses its own fixed order at every tolerance.

## Why the stretch beats the cell cost

The [earlier stretch criterion](https://github.com/amcnamara/research-complexity/blob/7dd0aeb3ebb08e11392df2d8456c9b9c50000512/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance/squares.md) excludes sums of $2$ through $D+1$ accepted areas if they and the target are one modulo a fixed integer larger than $D$. To reach the actual $c-2$ one must price the new machine. Encoding a separate instruction tag for every tick of a long chain would already make $c$ too large.

The [block calculation](block.md) uses a single extra ternary tape and $k$ bits. One old indexed transition and the entire deterministic reset cost $`L=4\cdot2^k+2k+1`$ ticks. The complete product alphabet grows at most quadratically in $k$ even charging a separate state field for each tag. The explicit choice there gives

```math
q(k+5)\le c,\qquad 4c\lt L ,
```

where $q$ counts old control states. No parameter depends on the input word or on the tolerance. Genuine accepting paths, including multiplicities by instruction index, correspond at times $t$ and $Lt$. Nothing accepts at an intervening tick. The accepting row comes after all $Lt$ transitions. Thus the set of possible accepted square areas is

```math
S=\{(Lt+1)^2:t\in A_M\}.
```

Here $A_M$ is the old set of accepting times. Every element of $S$ and every $K_j$ is one modulo $L$. Injectivity gives $`K_j\in S\iff U(y)=1`$. This applies also to the empty word, leading zeros inside $y$, invalid tables and failed frame parses.

## What almost half the votes force

We prove the two assertions together. Fix $`K=K_j`$ and $`N=cK+h`$ with $`0\le h\lt c`$. Suppose $`b\ge N-(c-1)`$. Since $`K\gt1`$, this requires more than one success. The global guard holds and at least one nonisolated start succeeds.

Use the parser facts of [the corner construction](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md) and [its review](https://github.com/amcnamara/research-complexity/blob/fc49d11bdf3fbabbffe70ac59fdcfda44104bbb5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-squares/review.md). As in the [small-shortfall proof](https://github.com/amcnamara/research-complexity/blob/7dd0aeb3ebb08e11392df2d8456c9b9c50000512/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance/squares.md), count **all** distinct checked cells, even ones with no successful start. Let $m$ count cells, $a$ corners, $z$ isolates, $r$ uncovered nonisolated vertices and $f$ missing successes among eligible tails. Let $`s=[z=1]`$. The guard implies $`z\ge1`$. The checked cells are disjoint, their corners lose one vertex and one eligible position each, and only the eligible tails and the unique isolate can vote. Thus

```math
2N+a=2cm+z+r,\qquad b+a+f=cm+s,\qquad 2\delta=z+r+a+2f-2s . \qquad (1)
```

Since $`z-2s\ge-1`$ and $`\delta`$ is integral, $`0\le f\le\delta\le c-1`$. This also rules out excess.

**A whole tail is silent.** A noncorner costs $c$ successes, so only a corner could be silent. Then $`f=c-1`$ and $`a\ge1`$. Equation (1) forces $`z=s=a=1`$, $r=0$ and $`\delta=c-1`$. Hence $N=cm$, so $h=0$ and $m=K$. This conclusion needs no geometric correctness at the failed corner.

**Every tail has a success.** A successful position checks the rule at its own cell and requires checked neighbors in all four directions. Reciprocal joins give inverse permutations with the required commuting walks. All cells now pass, so every eligible tail position succeeds and $f=0$. The [cut argument](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.md), including the multiplier rule on uncut cycles, partitions the cells into one legal history square per corner. Thus $`a\ge1`$ and $`m\in aS`$, where sums have exactly $a$ terms with repetition. These are the same structural implications used below tolerance $c-1$ in the earlier proof. Here we have separated off the one new failure case first.

Equation (1) now gives

```math
\delta+(N-cm)=z+r-s,\qquad \delta-(N-cm)=a-s .
```

Both right sides are nonnegative. Hence $`|N-cm|\le c-1`$ and $`1\le a\le 2c-1`$. Since $`0\le h\lt c`$, either $m=K$ or $m=K+1$. But $`m\equiv a\pmod L`$ and $`2c\lt L`$.

* For $m=K+1$ the residue forces $a=2$. Then $`z+r=2+2h-2c\le0`$, impossible.
* For $m=K$ it forces $a=1$. Thus $`K\in S`$, $`z+r=1+2h`$ and $`\delta=h+1-s`$. When $h=0$, the graph itself balances.

Conversely for $`K\in S`$ take the accepted square and a single isolate. At $h=0$ this gives exact balance. For $`h\ge1`$ add a separate path on $2h$ vertices. It has no degree-three hubs and supplies no votes, giving shortfall $h$. Alternatively use $1+2h$ isolates in total and no path. No isolate then votes, giving shortfall $h+1$. This proves the asserted possibilities except for existence of the silent corner.

## A projected walk at every required length

Project the old joint table onto its control graph, retaining indexed edges but dropping read feasibility. The old start and accepting halt are distinct and some accepting run exists. For example the one-state inner table with zero rows accepts immediately after validation. Delete cycles from an old accepting walk to get a projected path of length $`1\le t_0\le q`$.

In the [actual expanded table](block.md#the-complete-change-to-the-instruction-table), each projected edge can be traversed in $k+5$ ticks. Take the old edge, the $k$ forward skips, the right marker write, then the marker rows of $R$, $C$ and $E$ in succession. This last sequence is possible in the projection because only control incidence matters. Before leaving $C$ one may repeat the row on a one that returns to $C$ as often as desired. The table contains each required interior edge for every old scan tuple. Therefore **every** integer length at least $`t_0(k+5)`$ reaches the new accepting boundary state in the projection. In particular

```math
L T(j)\ge L\gt c\ge t_0(k+5).
```

This proves the walk claim for every index without a guess-loop assumption. A genuine run has heads, so the incompatible scans in a projected shortcut cannot shorten a legal block.

Put these $LT(j)$ row instructions and the accepting stop on a modular square of side $W_j$. Keep the standard cuts, signs, digits and carries. Put blanks and zero head bits everywhere, including on the new tape. By the [local audit](https://github.com/amcnamara/research-complexity/blob/d7797b5d7c0f32a83450ee869a32e83fdced2ed0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-original/local.md), reads and forbidden boundary moves are tested at heads, blank symbols copy, and no head can arrive. State comparisons hold by the walk. Only the first corner fails initialization. The all-blank corner letter is in the product alphabet. Visiting it checks the port structure without reapplying its failed letter test at a neighboring start. All $c-1$ positions of its shortened tail are silent.

With one isolate, the order and vote count on this graph are

```math
n=(2cK-1)+1=2cK,\qquad b=c(K-1)+1,\qquad \delta=c-1 .
```

This supplies the missing witness independently of the truth of $U(y)$.

## Cost and decision consequences

Write $`b_0=|y|`$ and let $`\ell`$ denote binary length. Since $`T(j)+1\lt 2^{(b_0+2)d+2}`$ and $`W_j\le L(T(j)+1)`$,

```math
\ell(n_j)\le\ell(2c)+2\big(\ell(L)+(b_0+2)d+2\big).
```

Adding $2h$ in the separate offset families costs at most one further bit. The outer control, counter and sentence are fixed before receiving any input. The map uses ordinary fixed-degree arithmetic on linearly many bits in polynomial time. A unary output would cost $`O_{M_k}((t+1)^2)`$ on an old time $t$, including writing. On a source input for any language in $`\mathrm{NE}`$, the [CLOCK encoding](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md) uses a fixed inner decider and a linear deadline exponent. Composition gives a single many-one query of linear binary length. No input graph, randomness or advice is provided.

Each family of orders is recognizable in binary polynomial time by monotonicity and binary search for $j$, with exact equality checked at the end. This test never evaluates $U$. Membership for the fixed graph test lies in $`\mathrm{NE}`$ by guessing one adjacency table, checking degree and simplicity, and evaluating the sentence on every singleton in time polynomial in $n$. Thus, rejecting inputs outside the named family when a restriction is used,

* On the scheduled family the language is $`\mathrm{NE}`$-complete at every fixed tolerance from zero through $c-2$. At $c-1$ it is just the recognizable family itself.
* On each fixed positive offset family it is empty for $`D\lt h`$ and $`\mathrm{NE}`$-complete for $`h\le D\le c-1`$.
* Over unrestricted positive even orders the fixed language remains $`\mathrm{NE}`$-complete at every tolerance through $c-1$. In particular the sharp change on the schedule gives no unrestricted decision algorithm. For each complete language here, a unary polynomial-time algorithm is equivalent to $`\mathrm E=\mathrm{NE}`$ by the linear output bound and unary expansion.

[Verification and comparisons](evidence.md) separates the arithmetic formalization, graph premises, finite controls and prior results.
