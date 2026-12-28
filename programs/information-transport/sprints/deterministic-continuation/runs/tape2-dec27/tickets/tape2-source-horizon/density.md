# Reducing the degree in the ordered graph

**Claim.** Use $`Q=2^q`$, $`l=\lfloor\log_2 q\rfloor`$, $`V=2^{\lfloor9q/16\rfloor}`$ and $`1\le K\le Q`$ as in [the first two phases](centers.md). Set

```math
b=\min\{j\ge0:l\,2^{2j}\ge2^{28}q\},\qquad P=2^b,\qquad p=64P=\Theta(\sqrt{q/l}).
```

Use the increasing injections from the first two phases, then a third sequence of matching lifts with

```math
m=\lfloor l/2\rfloor,\quad J=2^m,\quad R=2^{m+l},\quad
h=\lfloor7q/(5m)\rfloor,\qquad f=\lfloor9m/10\rfloor .
```

Use fresh polynomials exactly as in [phase two](centers.md#initial-graph-and-random-choices). With probability at least $`1-2^{-\Omega(q^2/l)}`$ the final graph has the following property.

> Every nonempty selection of edges with at most $V$ incident vertices has an incident vertex of selected degree at most $p$.

The number of left sites per block $L$ is the product of all left radices. On the right use $`L'`$ given by all right radices. For all sufficiently large $q$,

```math
\frac{\log L}{q}\ \longrightarrow 5+\frac52\frac{257}{256}+\frac75\cdot 3\lt11.72,\qquad
\frac{L'}{L}=(1+2^{-l})^{O(q/l)}=1+o(1).
```

In particular edge names fit in $16q$ bits since there are at most $`K^2L`$ at a depth. Vertex names also fit. The degree parameter above replaces the earlier order $`q/\sqrt l`$. The cost of the larger graph will require different grouping on the work tape.

## Short descriptions of dense sets

Fix the first two phases satisfying their conclusions. Consider the graph at **any** subsequent depth. Every $v$-set inducing minimum degree at least $P$, with $`1\le v\le V`$, has a description given the graph and $v$ of at most

```math
2048\,qv/P+O(v\log q) \quad\text{bits}. \qquad (6)
```

This uses activation by two earlier neighbors. Compare the random-order argument in [Anderson et al., Theorem 1.1 and the discussion on pp. 2–3](https://web.cs.wpi.edu/~gsarkozy/Cikkek/95.pdf#page=2). We need the bits to name **all** activated vertices of a specified induced graph in a larger host. We use simultaneous rounds to avoid paying for the order.

Give the vertices of this set independent uniform times in $`[0,1)`$. Name as initial vertices those arriving before $1/P$. For each interval $`[t,2t)`$ with $`t=2^j/P`$, $`0\le j\lt b`$, name as initial also those arriving there with fewer than two neighbors in the set arriving before $t$. Use any fixed $P$ neighbors to bound this probability. The expected initial fraction is at most

```math
\frac1P+\sum_{j=0}^{b-1}t\big((1-t)^P+Pt(1-t)^{P-1}\big)
\le \frac{1+\sum_{j\ge0}2^j(1+2^{j+1})e^{-2^j}}P\le \frac{64}P .
```

For the last estimate one can sum over all positive integers in place of powers of two, using $`e^{-1}\le1/2`$. Fix an outcome meeting this bound. Record those initial names, at $16q$ bits each with room for the count in (6). Then reconstruct the other arrivals in $b$ successive rounds. Every remaining arrival in a round already has two named neighbors. By [(1)](centers.md#counting-vertices-with-two-neighbors-in-a-small-set), summed over the two sides, the candidate list in the entire host has size at most $`q^{270}v`$. Order it canonically. Specify the subset arriving now, and add it only after that round.

For example, pad each round's list of possible indices to $`q^{270}v`$. The sets of indices together occupy at most $v$ places out of $`bq^{270}v`$. Their subset rank needs only $`O(v\log q)`$ bits by the binomial bound. Actual lists are recomputed from earlier choices. This proves (6) with no restriction on maximum degree. The argument is for counting, with no decoding cost on a reader.

## A restricted union bound

Use ranks for edges. Split the $h$ levels into consecutive runs of $`\lfloor q^{1/3}\rfloor`$ lifts, with a possibly shorter last run. At each run start reset all ranks to $`r_0=\lceil\log q\rceil`$. At every depth including run starts require, for every allowable history and every vertex subset of size $`v\le V`$, at most $`2^k v`$ edges inside of rank at most $k$, for each integer $`k\ge b`$. At a run start this holds by the persistent phase one edge bound and $`r_0\ge b`$ eventually.

At each step allow costs $`0,\ldots,f`$ to children at every vertex on **both** sides, with at most $`2^t`$ of any cost $`t\lt f`$. The proposed update from an old edge to a matched child edge at costs $`t,u`$ is

```math
r'=\max\{b,r+1-f+\min(f,t+u)\}. \qquad (7)
```

Fix the past graph and all past decisions whether to apply updates. A parent edge is eligible at threshold $k$ when at least one child edge has proposed rank at most $k$. If for all costs and parent sets of size $`v\le V`$ the eligible count is at most $`2^k v`$, use the update. Otherwise discard the update on this whole level and simply copy ranks. Keep the actual graph in both cases. The test and all ranks are only in the proof. The required rank invariant follows for any child subset by summing the parent bounds on the sets of vertices with at least $i$ children in the subset, as in [the matching argument](centers.md#initial-graph-and-random-choices). On a discarded update use the parent rank invariant directly.

Suppose the eligibility test fails. Keep its cost assignments. Delete from the violating set a vertex of eligible degree at most $`2^k`$ while one exists. The strict inequality survives, so a nonempty set remains. Its minimum degree in the whole parent graph exceeds $`2^k\ge P`$. The test therefore need only union bound over (6) at the smaller size $v$, necessarily at least $P$. Eligibility here depends only on the projected edge and the specified costs along its paths and at its two endpoints.

For such a fixed set, threshold, extendible past path costs since reset and current child costs, put $`T=2^{k-1}v`$. The edges of old rank at most $k-1$ contribute at most $T$ (none if $k=b$). Let $Y$ count the additional eligible edges. For given costs $`t+u\lt f`$ at most $`2^{k-1+f-t-u}v`$ old edges are in range. On each, at most $`2^{t+u}`$ candidate child pairs each need a particular shift. Thus for $`z=Pv/2\le T`$,

```math
\mathbb E Y\le (f+1)^2 2^{f-m}T,\qquad
\Pr[Y\ge T]\le \big(e(f+1)^2 2^{f-m}\big)^z\le 2^{-mPv/40}.
```

The binomial moment argument of [(5)](centers.md#ranks-for-pairs) applies since these indicators each use one shift and $`z\le k_*`$.

In addition to (6) the test needs at most

```math
O\big(v(q^{1/3}\log(f+1)+(l+m)2^f+\log q)\big)=o(mPv)
```

bits. This gives the path costs since reset, lists of exceptions below $f$ at the current vertices and the threshold (ranks cannot exceed $`r_0+h`$). The discarded levels are fixed by the past. Histories need only be counted when extendible. Long histories without the resets could exceed the available tail estimate. Since $`m\ge l/3`$ eventually and $`lP^2\ge2^{28}q`$, the first term in (6) is at most $mPv/160$. Thus the union bound over $`v\ge P`$ is at most $`2^{-\Omega(mP^2)}=2^{-\Omega(q)}`$. This bound on the conditional probability of discarding a level holds after **every** past given the first two successful phases.

## Using the ranks

The probability of at least $h/32$ discards is at most $`2^h (2^{-\Omega(q)})^{\lceil h/32\rceil}=2^{-\Omega(q^2/l)}`$ by successive conditioning. Assume fewer discards, writing $`h'`$ for the number of updates used and $`a_*`$ for the number of runs.

If the claim fails, choose $p+1$ selected edges per incident vertex and take their union. For the resulting edge count $W$ and incident vertex count $`v_*`$,

```math
(p+1)v_*\le 2W,\qquad W\le(p+1)V .
```

At each vertex of the phase three trees count **final incident vertices** of the selection descending from it on that side. As in [removing the costs](centers.md#removing-the-costs), use the capped rounded-up log of parent count divided by positive child count, and $f$ for unused children. On each used path the costs sum to at most $`\log V+h`$. At any depth at most $`Pv_*`$ final selected edges have an ancestor at rank $b$, by the rank invariant summed over the two sides together at each positive multiplicity, using the matching property.

Sum (7) along each selected edge in each run. A used update increases rank by at most $`1-f+t+u+f\,\mathbf1_{\{r'=b\}}`$. A discarded one costs zero. Every run ends with nonnegative ranks, so

```math
0\le W(a_*r_0+3h-fh'+2\log V)+fhP v_* . \qquad (8)
```

Here $`a_*r_0=o(q)`$, $`h=o(q)`$, $`fh/q\to63/50`$ and $`h'\ge31h/32`$. The coefficient of $W$ divided by $q$ has upper limit at most $`9/8-(31/32)(63/50)=-153/1600`$ and is eventually below $-1/12$. As $`fh\le(7/5)q`$, this forces $`W\le(84/5)P v_*`$, contradicting $`2W\ge(64P+1)v_*`$. Combining with the earlier failure bounds proves the claim.
