# How many parity checks can certify each answer?

**MOTION · candidate · [update](../../../../../../OBLIGATIONS.md).** Keep the payload, pad count and selector of the [actual repeated row](switch.md) fixed. Allow the whole page on which the core walk made its changes to vary. Even a certificate made of **arbitrary parities** of the full input must get substantial information from that page. The orders for the two outcomes differ. This tests reliance on a short list of observations. It does not convert the cost of a parity into work-head motion.

Use the compact representation of [layout.md](layout.md#input-and-compact-instance). Write $`M=2^j=D_0/2`$, and write $`G=(V,U)`$ in table order. The leading page bit is SOURCE's fresh bit for the walk, separate from the switched pair. The page $U$ at one has **never** been changed. It is the original payload table ignoring four high coordinates. Only $V$ at zero was changed. Use binary logs throughout. Write

```math
\ell=\lfloor\log c\rfloor,\qquad J=\lceil\log\ell\rceil,\qquad
16m\le M\lt32m.
```

Fix $`0\lt\eta\lt1`$. For sufficiently large lengths, take an actual row. A certificate for one verdict is a list of affine binary equations on $V$ satisfied there, sufficient for that verdict for **every** page satisfying them with $G$ nonconstant. We charge the rank of the coefficient matrix. This gives the certifier $U$, the pad count $p$ and the entire remaining layout for free. Each bit of the actual expanded word is a fixed bit or a copy of one bit of $V$ on this slice. Thus full-input parity checks restrict to just such equations, including adaptive checks along one fixed decision path.

* On the switched **NO**, rank at least $`(2-\eta)SJ`$ is necessary on **every** row. Except for at most $`2^{-\Omega_\eta(SJ)}`$ of uniform payloads there exist certificates of rank at most $`(4+\eta)SJ`$.
* On the matching **YES**, rank at least $`M-S\log S-O(S)`$ is necessary on every row. Off the same exception it is at least $`M-(4+\eta)SJ`$. Reading all $M$ bits is the trivial certificate. For typical payloads even joint certification therefore fixes all but $`O(SJ)`$ dimensions.
* A single exception works for every selector, legal padding and walk yielding the given payload. The upper certificate for NO is existential. Its soundness may cost a great deal to discover or verify.

In particular neither verdict follows solely from the prescribed selector and the intact payload page, even if the work for recognizing the format is already done. The alternatives here alter earlier copies too. They challenge full-domain correctness and are **not** continuations from the unchanged prefix.

## A cheaper circuit for the unchanged page

Reproduce [SOURCE's parameters](https://github.com/amcnamara/research-complexity/blob/c84c83f65b2f928ee26f1b5ff192483c34b193fa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source/crossed.md#many-exact-cores-with-a-prescribed-ending), renaming the original group length $`v_0`$ so $p$ still denotes the number of padding variables.

```math
\begin{aligned}
r&=\lceil\log(\ell^2)\rceil,\quad w=2^r,\quad v_0=\ell-4J,\quad B=\lceil w/v_0\rceil,\\[0pt]
t&=\lfloor c/(B+4)\rfloor,\quad a=\lceil\log t\rceil,\quad m=tw,\quad j=a+r+4.
\end{aligned}
```

Since $`\ell^2\le w\lt2\ell^2`$, we have $`w/(B+4)=v_0+O(1)`$. The floor for $t$ costs at most $w$ in $m$. Also $`c=S-O_\mu(\ell)`$. Hence

```math
m=S\ell-4SJ+O_\mu(S).
\qquad (3)
```

Rebuild the **same** last $t$ rows of width $w$ with group size $`v_1=\ell-2J`$ and $`B_1=\lceil w/v_1\rceil`$. Reuse equality indicators for the columns and a shared trie for the suffix of rows. Make all subset ORs within each column group. For each occupied row OR one selected wire per group, mask by the row indicator, then OR the row contributions. As in SOURCE, the price including a zero wire is bounded by

```math
\begin{aligned}
C(U)&\le t(B_1+3)+2w+2a+r+B_1 2^{v_1}+1\\[0pt]
&\le m/v_1+O(S/\ell)
= S-2SJ/\ell+O_\mu(S/\ell).
\end{aligned}
```

Indeed $`B_1=O(\ell)`$ and $`2^{v_1}\le c/\ell^2`$. This saves many more than the $`O_\mu(\ell)`$ gates needed for the high selector, fresh variables and page selection. In particular the other page of **every** switched NO on this slice satisfies

```math
C(V)\ \ge\ 2SJ/\ell-O_\mu(S/\ell).
```

Otherwise combine the two pages with a four-gate multiplexer. The switch requires $`C(G)\ge c-p-2`$ by [the exact cost](switch.md#the-exact-test).

## Extending arbitrary parities cheaply

Here is a synthesis bound for consistent rank $q$ binary affine equations on the $M$ output bits of a truth table on $j$ variables. It is uniform over the equations. There is **some** completion $W$ with

```math
C(W)\le q/(\ell-20J)+O(S/\ell^2).
\qquad (4)
```

The circuit need only compute this one truth table. It does not receive the matrix as an input. For $`q=\Theta(SJ)`$ the leading coefficient in (4) is sharp in the worst right-hand side for each fixed map of rank $q. Indeed $`2^q`$ different attainable values must be represented. The reachable-circuit count below at budget $`(1-\epsilon)q/\ell`$ gives fewer possibilities for each fixed $`0\lt\epsilon\lt1`$.

**A dictionary.** Take $`b=\ell-20J`$ and $`w_*=2^{4J}`$. Eventually $`w_*`$ divides $M$. For every interval of the $`w_*`$ column positions of one row, prepare a list of binary patterns on that interval, zero elsewhere. Require this list to realize all attainable values under **every** linear map on its coordinates of rank at most $b$. It suffices to consider surjections to $`\mathbb F_2^i`$ with $`0\le i\le b`$, by choosing coordinates in the image. A uniformly random pattern realizes any particular target with probability $`2^{-i}`$. For each interval, $`\lceil 4\cdot 2^b(b+1)(w_*+1)\rceil`$ independent patterns suffice by a union bound over at most $`(b+1)2^{b(w_*+1)}`$ map-target pairs. The bound on failure is less than one by $`1-x\le e^{-x}`$. Fix one such list separately for each interval. This is an existence argument for circuits with free choice of wiring.

**Intervals of new independent columns.** Use $`M/w_*`$ rows in table order. Scan the columns of the equation matrix in that order. Mark a column if it increases the span of **all** previous columns. Exactly $q$ are marked. Within each row partition into intervals, cutting just before a new mark would exceed $b$ marks in the current interval. There are at most $`q/b+M/w_*`$ intervals in total, allowing a last interval even on a row without marks.

For one interval let $P$ be the span before it and $T$ the span through it. The map from a pattern on this interval to its contribution modulo $P$ has image $`T/P`$ of dimension the number of new marks. Choose patterns in **reverse** order. The remaining required vector begins in the total span by consistency. Whenever it lies in $T$, select a dictionary pattern with precisely its image in $`T/P`$. Subtract the contribution. The remainder now belongs to $P$. At the end the remainder is zero. This explains why neither nonlocal linear tests nor dependencies between rows invalidate the construction.

**Gate bill.** Make all column indicators and all row indicators with shared conjunctions and literal complements. Cost is $`O(w_*+M/w_*+j)`$. Build each dictionary wire as an OR of at most $`w_*`$ column indicators, with one shared zero if needed. Across all possible intervals this costs

```math
O\big(2^b(b+1)w_*^4\big)=O(S/\ell^3).
```

OR the selected interval wires within each row. They vanish off their intervals, so this gives exactly the chosen pattern. Mask by the row indicator and OR across rows. This takes at most one gate per chosen interval plus $`O(M/w_*)`$. As $`M=O(S\ell)`$ this proves (4). No linear algebra is performed by the circuit whose size is bounded.

**Applying the bound.** Suppose a switched NO certificate has rank at most $`(2-\eta)SJ`$. If $U$ is constant, pin one more position of $V$ to a bit opposite that constant, possible on the actual nonconstant row. Consistency is preserved and rank increases by at most one. By (4) there is a page realizing the equations at cost at most $`(2-\eta+o(1))SJ/\ell`$. Its pair with $U$ has a nonconstant table of cost at most

```math
S-(\eta-o(1))SJ/\ell\ \le\ c-p-3.
```

This is an actual YES after switching, a contradiction. The same argument works for coordinate pins and for any adaptive parity transcript whose terminal verdict must be correct throughout its fiber.

## Counting the competitors

Let $`\mathcal B_u`$ be the set of all $V$ with $`C((V,U))\le c+h`$, using the fixed $U$ for payload $u$. This includes every valid matching YES and every switched YES, simultaneously for all allowed $p$. The map $`(u,V)\mapsto(V,U)`$ is injective by the last $m$ bits of $U$.

Use the [reachable-output count](https://github.com/amcnamara/research-complexity/blob/d039e72cc56489a162e496f167801fe140780bdb/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout/isolate.md#parameters-and-decision). Visit gates starting at the output, taking input pins in order. Record types, arities and which pins first discover a gate. Name each new gate by its discovery number. Of at most $`2s`$ pins in a nonempty reachable circuit with $s$ gates, $`s-1`$ discover a new gate. At most $`s+1`$ remaining pins specify one of $`s+j+3`$ names including inputs and constants. For $`s\le S`$, summing over sizes, allowing a raw output and paying $`O(s)`$ for types and flags, this gives

```math
\log\sum_u|\mathcal B_u|\le S\log S+O(S).
\qquad (5)
```

This bound for the output cone also follows from the [more general count with multiple sinks](https://github.com/amcnamara/research-complexity/blob/7f79c32da9408d24f357920d8e017032abf8665e/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-price/names.md#merging-gate-sets). No counting gain from repetitions is assumed. By (3) and (5), $`\mathbb E_u|\mathcal B_u|\le2^{4SJ+O_\mu(S)}`$. Hence except with probability $`2^{-\Omega_\eta(SJ)}`$ we have $`|\mathcal B_u|\le2^{(4+\eta/2)SJ}`$.

A rank $q$ certificate for accepting the match leaves $`2^{M-q}`$ possible pages. All but at most one must be in $`\mathcal B_u`$, since only one can make the joint output constant. This proves both matching bounds.

For a switched NO on a typical $u$, list the competing pages yielding switched YES, excluding the page under test. There are at most $`2^{(4+\eta/2)SJ}`$. Take $`\lceil(4+3\eta/4)SJ\rceil`$ independent uniform parity vectors. For each competitor separately the probability of preserving every answer is two to the negative of that number. A union bound is below one. Some list with the actual answers is therefore a sound NO certificate of the claimed rank. The list may depend on the whole tested row.

## A necessary polynomial-time property

There is also a consequence with no restriction to linear observations. If the two full runs are jointly fast on mass $`\rho_n`$ as in [the timed reduction](layout.md#what-the-cost-decision-buys), then a **single deterministic polynomial-time predicate** on $`(n,G)`$ alone has the following properties.

1. It selects only nonconstant tables in the band $`c-j-4\le C(G)\le c+h`$.
2. At each such length it selects at least $`\rho_n 2^m`$ distinct tables of the actual walk, and at most $`2^{S\log S+O(S)}`$ tables overall. For $`\rho_n=2^{-o(S\log S)}`$ these have the same leading logarithm.

For each legal $`0\le p\le j+2`$ and each of the $`2^k`$ selectors run the bounded tester from the reduction and take the OR of its certificates. Check the dimension and nonconstancy first. For malformed short inputs reject out-of-range $n$ using $`n=O_\mu(\log D_0)`$ before doing length-dependent work. There are only polynomially many trials in $`D_0`$, with time $`O((j+3)2^k N)`$ on a fixed number of tapes after validation. This deliberately spends more than the linear allowance. It removes the selector and padding without advice. The interval follows by taking the union of (2). Projecting the fast mass onto payloads retains at least that fraction, and different payloads give different $G$. Bound the other side by the same output-cone count as (5).

This is a necessary property at a weaker time scale. It allows calibrated abstention and is sparse among all tables of the compact length. It supplies neither a way to recognize the walk nor the one-head sufficient test. A general machine can read all $M$ compact bits within the layout bill. The parity bounds do not preclude its computing a nonlinear test of them.
