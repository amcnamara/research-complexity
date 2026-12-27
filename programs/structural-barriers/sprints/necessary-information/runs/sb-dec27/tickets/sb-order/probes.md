# Exactly how much reader traffic must wait for the whole table?

REDESIGN · Candidate strengthening of [the two-address calculation](order.md). The observer may ask questions after inspecting **any proper subset** of the table. Even with this freedom, those replies buy no improvement over the same number of bits sent before inspection, on the budget grid below.

## Statement

Keep the inputs, promise, private supplier and deterministic exact bit costs of [the contract](order.md#contract-and-exact-optimum). The observer knows $u$ and has free random access to the **individual bits** of $V$. It may choose which bits to inspect and when, privately and adaptively, keep any state, and repeat reads. It has no other information about $V$. Either party may start after supply. There is no prescribed initial hint. On every legal execution charge at most $s$ reader bits in total and at most $r$ **after** the observer has inspected all $h$ different entries. If the observer never does so, no reader bits are late. Turns, termination and any observable control obey the binary tree convention. The final reader output is local.

Let $`h=2^n`$, $`p=2td`$, $`t\ge1`$, $`0\le d\le n-s`$, $`2\le s\le n`$, with $s$ and $`0\le r\le s`$ even. The exact worst-case observer cost is

```math
q_*=1+L,\qquad
e=s-r,\quad D=2^r,\quad K=h2^{-d-e/2},\quad L=K/D.
\qquad (3)
```

In particular, hiding even one arbitrarily chosen entry until the reader is finished gives the fixed-hint cost. For $`n=d+s`$, the optimum is $`1+2^{(s-r)/2}`$. The construction in (1) works. Simply take the first $e$ reader bits before reading the table, then scan, send parity, receive up to $r$ more bits and send the block. The open-access endpoint $`r=s`$ follows from (1). Henceforth $`e\ge2`$, so $`2\le K\le h/2`$.

## Common counting argument

As in (2), fix one supplier message and row with a set $E$ of at least $`h^2 2^{-2d}=2^e K^2`$ possible address pairs, **before** any hint. Every table is legal with each pair for a suitable supplier in that cell. Work uniformly on this product for counting only. Assume $`q\le L`$.

We partition runs into nonempty rectangles $`X\times Y`$, with $X$ a set of tables and $`Y\subseteq E`$. Within each rectangle exactly half the tables have each parity. Write

```math
x=|X|/2^h,\quad A=|Y|,\quad
m=\max(|\pi_0 Y|,|\pi_1 Y|),\quad m'=\min(m,h-1).
```

Here $x$ denotes a fraction, with the supplier already fixed up to its message. A description for each table must determine all its answers on $Y$. If at most $N$ descriptions are available on a rectangle, then

```math
N\ge x2^{m'} .
\qquad (4)
```

Indeed take the parity selecting a projection of size $m$. On the whole parity class any one pattern there occurs at most $`2^{h-1-m'}`$ times. There are $`x2^{h-1}`$ tables of that parity in $X$. Distinct patterns require distinct descriptions. This also treats a projection covering all addresses.

For a positive cost variable $C$ satisfying $`C\ge2^{m'-K}`$ and a weight $`w\ge1`$ define

```math
B=C+\frac K3\left(\frac{wK^2}{A}-1\right).
\qquad (5)
```

We will use $`\mathbb E[w/A]\le1/K^2`$, so $`\mathbb E B\le\mathbb E C`$. Pointwise $`B\ge1`$, with equality requiring $`m=K,\ A=K^2,\ w=C=1`$. In fact $`B\ge7/6`$ whenever $`m\ne K`$. To see this use $`A\le m^2`$ and the tangent inequality $`(K/m)^2\ge1-2(m-K)/K`$.

* At $`m=K-j`$ with $`j\ge1`$, the bound is $`2^{-j}+2j/3\ge7/6`$.
* At $`m=K+j\lt h`$ with $`j\ge1`$, it is $`2^j-2j/3\ge4/3`$.
* At $`m=h`$ use $`B\ge2^{h-1-K}-K/3\ge2^{K-1}-K/3\ge4/3`$.
* At $`m=K`$, both $`C\ge1`$ and $`wK^2/A\ge1`$ hold.

## No reader bit after full inspection

Take $`r=0`$. Group by the transcript **through the last reader bit**, using the root if none is sent. This retrospective cut needs justification since it need not be known during play.

Each root or node just after a reader bit has a rectangle of arriving inputs by determinism. Its table side is balanced in parity. For a reader turn fix any arriving pair and follow the given transcript. All observer behavior required to reach the turn depends on fewer than $h$ distinct bits on each such path. The private inspection histories partition the table side into subcubes with at least one free bit. The reader's bit only restricts the pair side. At the root balance is automatic.

From such a node subtract the table subsets leading to a next reader turn. Up to that turn only the observer speaks, so these subsets are disjoint, balanced by the same argument, and have the **same** pair side as the node. What remains is a rectangle with balanced table side and no later reader bit. These remainders form the asserted partition.

For each remainder let $N$ be the number of different full observer strings padded to $K$ bits. They suffice for (4). For a fixed pair, distinct remainders have disjoint sets of strings, since the pair and observer string reconstruct the entire transcript and its last reader bit. Conversely, at fixed table the padded reader string determines the transcript, hence at most $`2^s`$ remainders occur. Taking $`C=N/(x2^K)`$ and $`w=1`$ gives

```math
C\ge 2^{m'-K},\qquad
\mathbb E C\le1,\qquad
\mathbb E[1/A]\le 2^s/|E|\le 1/K^2 .
```

For the first average fix the pair and sum $`xC`$ over its remainders. For the second fix the table and sum $`(A/|E|)/A`$. Thus (5) forces equality everywhere. Each $Y$ is a full product of two $K$-sets. Within each parity, (4) now requires at least $`x2^K=N`$ distinct answer functions. The two classes must use the same functions, which on a full product can only be constants. But take any pair in $E$ and the table with a **single one at its second address**. It has odd parity and gives a nonconstant function on the full product of its remainder since $`K\ge2`$. This contradiction proves (3) for $`r=0`$.

## Some reader bits can arrive late

Now $`2\le r\lt s`$, so $`D\ge4`$ and $`K\ge8`$. Defer private probes to just before the next observer bit, dropping unused probes. The observer can replay their earlier context, and this can only decrease late reader traffic. This normalization does not alter any visible message or require the reader to know when inspection ends.

Stop for analysis at the first applicable event.

1. **Public cut.** Stop just after $e$ reader bits, or at an earlier leaf.
2. **Private cut.** Before reaching a public cut, stop immediately before the first probe that would complete inspection of all distinct entries. The next visible bit is from the observer.

Group by the transcript at the cut and its kind. No probe history or probe address is made public. Each group is a rectangle. For a transcript the reader imposes only its choices on the pair, and consistency with the observer bits and the private stopping rule imposes only conditions on the table. The table side is balanced by the subcube argument since the last new probe has yet to occur. At either cut at most $r$ reader bits remain. At a private cut there cannot be any intervening reader bit before that probe.

Write $a,b$ for the numbers of reader and observer bits already sent. Put $`w=2^{e-a}`$. For a fixed table the reader prefixes at the cuts are prefix-free, since the observer's stopping rule is determined during replay. Hence their weights sum to at most $`2^e`$ and

```math
\mathbb E[w/A]\le 2^e/|E|\le1/K^2 .
```

Tabulate the continuation as in [the first proof](order.md#why-arbitrary-codes-and-later-turns-cannot-help), using $D$ scripts, each with $`L-b`$ observer slots. Truncate invalid scripts at the remaining caps. At a private cut the first observer bit is identical across all scripts **for a given table**. This saves $`D-1`$ slots, since $`b\lt L`$ there. With $`\eta=1`$ at private cuts and zero otherwise, take

```math
N=2^{K-Db-\eta(D-1)},\qquad
C=\begin{cases}
2^{-b}/x & \text{public},\\[0pt]
2^{-Db-(D-1)}/x & \text{private}.
\end{cases}
```

These are upper budgets for the descriptions and a normalized cost, respectively. By (4), $`C\ge2^{m'-K}`$ everywhere, strengthened by a factor $`2^{(D-1)b}`$ at public cuts.

For a fixed pair the public observer prefixes are prefix-free. They contribute at most one to the sum of $`xC`$. The private ones need not be prefix-free. For each $b$ there are at most $`2^b`$ of them, since those bits and the pair determine the public path until the next observer turn. The saving from the shared bit pays for all these prefixes together.

```math
\mathbb E C\le 1+\sum_{b\ge0}2^{-(D-1)(b+1)}
=1+\frac{1}{2^{D-1}-1}\le\frac87 .
\qquad (6)
```

It remains to prove $`B\ge7/6`$ for $`m=K`$. At a private cut $`w\ge2`$ suffices. At a public cut with positive $b$ the stronger factor suffices. If $`A\le K(K-1)`$ the second term in (5) is at least $`K/(3(K-1))`$. In the remaining case both projections have size $K$, the cut is public with $`b=0`$ and the bipartite graph of $Y$ has fewer than $K$ missing edges in a complete square. It is connected. Indeed a partition of the components into two nonempty groups with a split into $j$ and $`K-j`$ left vertices and $l$ and $`K-l`$ right vertices would miss at least $`j(K-l)+(K-j)l\ge K`$ edges, since both right parts are nonempty.

Only the two constant edge labelings can be read both from the left endpoint alone and from the right endpoint alone. This follows by propagating equalities along paths. Thus at most $`2^K`$ descriptions realize at most $`2^K+2`$ pairs of a parity and a pattern on its projection. Each pair accounts for at most $`2^{h-1-K}`$ tables. Hence $`x\le1/2+2^{-K}`$ and $`C=1/x\ge7/6`$. This proves the missing bound. Now $`7/6\le\mathbb E B\le\mathbb E C\le8/7`$ is impossible.

## Boundary of the inference

The probe order, number of turns and supplier partition are unrestricted within this interface. The proof uses the fact that incomplete coordinate inspection leaves parity balanced. An early free parity observation immediately gives the cheap request even with a single table entry still unread. Likewise, an implementation that can inspect both addresses directly need not solicit them over a charged interface. The theorem concerns exact messages to one final reader. It imposes no storage bound on a local party, no payment for scanning the table and no requirement to report the promise.
