# Work after an unseen choice of rows

**UPDATE · candidate hand proof.** The last part of an exact MCSP input can force more work-head travel than its own length, even if all preparation on the prefix is free. Each new row can be any of many old rows. A machine that stays near the head while reading it can still compare it later. The proof bounds how many choices can use that option with few later crossings.

## Statement

Use binary logarithms. Write $`N=2^n`$, take any integer threshold $`S\ge n^2`$ with $`S\log S=o(N)`$, and put

```math
\begin{aligned}
L&=\lfloor\log S\rfloor,& H&=\lceil\log L\rceil,\\[0pt]
R&=2^{\lceil\log(1024SH)\rceil},&
1\le k&\le\min\left(\frac{SH}{64L},\frac{N}{2R}\right).
\end{aligned}
```

Choose any such integer $k$ per length. There is a distribution on **accepted** tables in increasing binary address order, specified below independently of the machine. For each fixed deterministic exact decider $M$, for all sufficiently large $n$, let $T$ count only work-head moves from arrival on the first of the final $`kR`$ symbols through the answer. Then for some $`c_M\gt0`$,

```math
\Pr[T\lt c_M k S L]
\ \le\ 2^{-\Omega(R)}+(\sqrt{3}/2)^k . \qquad (1)
```

The distribution samples row indices with replacement. The probability is over this procedure, with multiplicities. The first term can depend on the fixed machine. The preparation before the suffix can take arbitrary time and use arbitrary space. In particular, for every fixed $`0\lt\mu\le1/2`$ and $`S=\lfloor N^\mu\rfloor`$, the largest admissible $k$ gives $`\Omega_M(S^2\log\log S)`$ moves on a suffix of length $`\Theta(S^2(\log\log S)^2/\log S)`$ with probability tending to one. The same calculation applies to $`S=n^2`$. This locates work in time. It leaves the [total-time target](../../../../../../STATE.md) open.

**Model.** One blank two-way tape with finite alphabet $`\Gamma`$, one head moving by at most one, fixed finite control, separate read-only input with stay or advance, and a stationary right endmarker. One bit at halt. Transitions see the current symbols before moving. No absolute work coordinates, clock, oracle or resets. Any supplied length may be used in preprocessing. In fact at the suffix cut allow any initial control, head position and tape chosen from the prefix alone. Require correctness on **every** suffix for that prefix. This grants length knowledge as well as arbitrary coding, duplication and temporary storage. If a machine returns early, retain the bit and drain to the endmarker with no work motion. This normalization preserves the move count and allows all cuts below. A machine that already halted before the suffix has zero suffix moves.

## A prefix and its possible continuations

Use binary AND and OR, unary NOT, unrestricted fan-out, free inputs and output wire. The argument covers either free constants or charged constant gates separately. The upper count allows both constants for free. The witnesses below pay for a zero gate, which can alternatively be synthesized with a negation and conjunction.

Let $Y$ be the whole YES catalogue. Set

```math
u=L-6H,\qquad w=2^{3H},\qquad
D=w\left\lfloor\frac{S(L-10H)}{w}\right\rfloor,\qquad d=\lfloor D/R\rfloor .
```

Thus $`D\sim SL`$, $`d\to\infty`$, $`dR\sim D`$, and eventually $w$ divides $R$. Choose $X$ uniformly from $D$ bits, split off the first $d$ full rows $`X_1,\ldots,X_d`$ of length $R$, and **keep** the independent remainder. Write $`P_X=X0^{N-kR-D}`$. Append $k$ rows $`X_{J_1},\ldots,X_{J_k}`$, where the indices are independent uniform in $`\{1,\ldots,d\}`$ and independent of $X$. The indices are hidden. All the machine sees is a truth table.

**All choices fit the exact threshold.** Inside a row use the low $`\log w`$ address bits as a column and the next $`\log(R/w)`$ as a subrow. The remaining high bits select the row. Form all $w$ column indicators. Partition them into groups of at most $u$ and compute every subset OR within each group by adding one term to a smaller subset. This costs at most $`\lceil w/u\rceil 2^u`$ gates beyond the indicators and shared zero. Each stored subrow function now needs at most $`\lceil w/u\rceil-1`$ gates to OR the chosen outputs. The $`D/w`$ functions together cost at most $`D/u`$.

Mask these functions by the subrow indicators and OR them within each row. Absent subrows of the last partial row are zero. Use the resulting **same row wires** again at the last $k$ row addresses, one wire as specified by each $`J_i`$. There is no runtime selection by the inner circuit. Zero elsewhere follows by masking and OR over active high addresses. For a first or last interval of $b$ addresses, round its size up to a power of two, test the common high bits, then generate the binary indicator tree on the remaining bits. Shared negations and high tests cost $`O(n)`$ overall, and each such tree uses fewer than $`4b`$ AND gates. Hence row selection including masks and final OR costs at most $`6(d+1+k)+O(n)`$. The total is at most

```math
D/u + \lceil w/u\rceil 2^u+6(d+1+k)+O(n+w+R/w+D/w)\ \le\ S .
```

Indeed $`S-D/u\ge 4SH/u`$, $`6k\le 6SH/(64L)`$, and all remaining overhead is $`o(SH/L)`$ using $`S\ge n^2`$. Positions align since $R$ divides $N$ and both ends use complete rows with zero padding in the middle. The unused random remainder avoids a rounding loss as large as the row we want to distinguish.

**Most prefixes allow few suffixes.** Discard unreachable gates and traverse backward from the output. If the output reaches $`j\ge 1`$ gates there are at most $`2j`$ predecessor slots, of which $`j-1`$ discover a new gate in depth-first order. Types and discovery flags cost $`O(S)`$ bits. The at most $`j+1`$ remaining references each cost $`\lceil\log(S+n+2)\rceil`$ bits. Direct outputs and the gate count fit in the overhead. Thus

```math
\log |Y|\le SL+O(S)\le D+R/64
```

eventually, since $`SL-D\le 10SH+w`$. Call $X$ good if there are at most $`2^{R/32}`$ strings $z$ of length $`kR`$ with $`P_X z\in Y`$. Distinct $X$ give disjoint sets of full inputs, so the probability of a bad $X$ is at most $`2^{-R/64}`$. This counts **all** accepting completions, including those outside the sampling procedure.

## A short trip leaves only a short list of possible rows

Set $`a=\max(1,\lceil\log|\Gamma|\rceil)`$ and $`W=\lfloor D/(128a)\rfloor`$. Round $i$ starts on arrival at its first symbol, **before testing it**, and ends on arrival just past its last symbol. Charge moves of the transitions in this half-open interval. All subsequent motions including those on the endmarker still count in $T$.

At this cut the view $v$ is the state and the cells from $`-2W`$ through $`2W`$ relative to the current head. It excludes the unread symbol. The absolute position need never be transmitted since both sides of any tape interval can be translated together. There are at most $`2^{D/32+O_M(1)}`$ views.

For each $`i,v`$, form a list $`A_{i,v}`$ of all current row strings occurring in sampled runs with good $X$ and this view, subject to both of these tests.

1. Fewer than $W$ work moves occur during round $i$.
2. For some integer $`W\le r\lt 2W`$, there are at most $k$ crossings between the interval $`[-r,r]`$ and its exterior, **from this cut through halt**. Both ends are counted together. The interval stays fixed at the cut position.

We will show that

```math
|A_{i,v}|\le 2^{R/8}. \qquad (2)
```

Group the runs by a qualifying radius and ordered crossing record. At each crossing record the side, direction, new control, new input index relative to the start of the suffix, and input symbol at that new index, including the endmarker. The new work position relative to the interval is determined. The number of records including radius is bounded by

```math
W(k+1)\big(C_M(kR+1)\big)^k\le 2^{R/32}
```

for a fixed constant $`C_M`$. Indeed $`\log(C_M(kR+1))\le 3L`$ eventually, $`3kL\le 3SH/64`$ and $`\log(W(k+1))=O(L)`$. Repeated crossings on a paused symbol are included.

**Splice.** In one group choose a reference run. Keep its prefix until round $i$ as well as its exterior work cells and exterior segments of the later run. Substitute the inside segments of any donor in the group, translating its work coordinates. The common initial view gives the donor's exact inside tape and starting state. A crossing transition belongs to the departing side and writes only its departing cell. On each arrival the state, entering position and input index agree, and the arriving side has kept all changes from its own preceding visits.

For each segment take the intervening input positions advanced over from that segment's owner. This defines disjoint consecutive pieces. If a segment also tested its exit index without advancing past it, the recorded symbol at that index agrees across the two sources. This includes segments advancing over no positions at all. At the endmarker all remaining tests see the same marker. The initial cut has no constraint on the new symbol since it has never been read. Induction over segments now gives a valid accepting computation, ending on the side specified by the parity of the number of crossings. No matching of elapsed times is needed.

The current row comes entirely from the donor by test 1. Its whole value therefore occurs at position $i$ in an accepted suffix of the **same reference prefix** $`P_X`$. Goodness bounds their number by $`2^{R/32}`$ per record. The record count proves (2), even with slack. This is why the later visits matter. Matching the local view alone would permit uncharged comparisons after the input ends.

## From one deterministic configuration to many paid intervals

For any fixed list as in (2), independence of the first $d$ rows of uniform $X$ gives

```math
\Pr_X\!\left[\#\{j:X_j\in A_{i,v}\}\ge d/4\right]
\le 2^d 2^{-(7R/8)\lceil d/4\rceil}.
```

The lists are fixed once the machine and length are fixed, by ranging over the entire source. They may depend on the prefix encoding rule. Union bound over $k$ rounds and all views. Since $`dR\sim D`$ and $`\log k=O(L)`$, the probability is $`2^{-\Omega(D)}`$ that **any** such list covers at least a quarter of this payload's indices. Exclude these payloads and the bad ones.

Fix a remaining $X$. Given the earlier indices, the whole configuration before reading row $i$ is common to all its possible continuations. This is the indispensable deterministic step. Its view $`v_i`$ is fixed before $`J_i`$ is chosen. Therefore the indicator $`B_i`$ of $`X_{J_i}\in A_{i,v_i}`$ has conditional probability at most $`1/4`$. The short-trip event itself could depend on the entire future. It is the **list hit** that can be tested immediately. Iterated conditioning gives

```math
\mathbb E[3^{\sum_i B_i}\mid X]\le (3/2)^k,\qquad
\Pr[\textstyle\sum_i B_i\ge k/2\mid X]\le(\sqrt{3}/2)^k .
```

On a run with $`T\lt kW/2`$, more than half the rounds cost fewer than $W$ moves by disjointness. For each such round, sum its later crossing counts over the $W$ candidate radii. Each later unit move crosses at most one of those boundaries, so the sum is at most $T$. Some radius qualifies for test 2. Thus every one of these short rounds gives a hit. We used the same upper bound on future motion repeatedly to find a radius, and **only summed disjoint round costs**. This proves (1), since $`W=\Theta_M(SL)`$.

More precisely, except on the stated small set, either at least half the rounds cost $W$ moves apiece, or some round with fewer moves has more than $k$ subsequent crossings at **every** candidate radius. The second case alone forces more than $`kW`$ moves. This counts actual transport even when all decisions are postponed.

## Boundaries and reuse

* **Guessed circuit.** A branch can depend on the whole future. In the free preparation test a nondeterministic branch can have a prevalidated suffix already laid out for a forward comparison costing $`O(kR)`$ moves. A correct accepting branch for each completion need not choose one common view. See [Thistlethwaite's research note, firewall 2](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/RESEARCH_NOTE.md) for the separate total-time objection.
* **Free trie.** A node can encode the whole prefix and take one transition per bit. Its unbounded control violates the view count. A free lookup from outside the interval violates the splice. Merely recording that two residuals differ would cover both shortcuts.
* **Reused row.** In the [alternating control](../../../../../../BASELINE.md) at `799d9e9d8cf77f11fb5fb9f94508e085781276d3` the next row on a legal input is prescribed by the past. A one-element list can hit with certainty on every round. In the present source even many repeats are allowed, but the next independent choice is still uniform.
* **Postponed choice.** The proof never requires an answer per row, a reset, recovery of an index or an explicit rewrite. The paid event is motion while processing a row or a later crossing. It does not force any particular representation to be discarded.

The [isolated quadratic comparison](https://github.com/amcnamara/research-complexity/blob/a9cd91032731962ef6b95e59ead42905e0f9f3d1/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-035444-prefix.md) assumes a block message sufficient for arbitrary outside completions and charges ordinary gates. My pre-disclosure prediction was that distinguishability alone would give a message bound and no additive movement charge. A later tape view can mix in earlier rows and can interact again. Here a **record of actual crossings** is what supplies a limited list. No gate-to-step translation or isolated message assumption is used.

**Scale.** This application gives a ratio of order $`L/H`$ to suffix length. Its charge is at most of order $`S^2H`$, and also $`O(NL/H)`$. In particular it does not improve the known total-time scale or give a uniform exponent gain. A way to force expensive computation on the same information, beyond the motion certified here, remains open.

## Closest comparisons

* [Li, v3, 8 November 2026, section 1 and Propositions 1–2](https://rstation.ai/problems/computer_science/papers/2) treats ordered width at the middle cut and gives the trie and sharp circuit count. The [packed table in MERGE](https://github.com/amcnamara/research-complexity/blob/9556fa27c22bbd34ba6f0ed909e70d0e94fcf758/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge/common.md) and [DFS count in FIBER](https://github.com/amcnamara/research-complexity/blob/6834c6d366f40fe5f3cc71faa2977f30c83aca84/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-fiber/rows.md) are local precedents. Here shared row wires give many independent choices on the far side of a late cut. The position of that cut and the requirement of a single deterministic view before each choice are essential.
* [Thistlethwaite, December 2026, sections 2–4](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex) and [Khanukov, v1.0.1, 14 December 2026](https://github.com/khanukov/mcsp-adaptive-splicing/blob/v1.0.1/paper.tex) splice compatible runs and account for a stationary input. Their total-time results cover local nondeterminism. Here one reference per local record bounds a list of future choices across **different** initial encodings. The counting argument then tests this list on many possible futures of **one** encoding.

These are priority leads and precedents for the methods. The proof above uses no external lower bound or class premise. Independent review and novelty are open.
