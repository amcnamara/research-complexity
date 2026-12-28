# The last seed changes the optimal size

[REDESIGN](../../../../../../OBLIGATIONS.md) · Candidate proof

Fix an integer $`t\ge2`$. For every pair of $n$-bit addresses $x,i$ and every binary table $V$ of length $h$, compute $`[x=i]V_i`$. Set

```math
n=2^{4t},\qquad h=2^n,\qquad B=2^{n-t},\qquad s=B-1,\qquad
\varepsilon=\frac{t^2}{n^2},\qquad M=\left\lceil\frac{n^2}{t^2}\right\rceil .
```

After the input is fixed, an independent public seed of arbitrary law selects a finite acyclic binary branching program. Each nonterminal tests one wire. There is no other state. Each path reads every address wire once and at least $h-s$ distinct table wires without repeats. Order, runs and layers are unrestricted. Descriptions are free. Count all gates including terminals in the worst seed. Let $`N(k)`$ be the minimum of this cost at pointwise error at most $`\varepsilon`$ with at most $k$ seeds of positive mass.

**The cap suffices.** With absolute constants,

```math
N(k)=
\begin{cases}
\Theta(ht) & 1\le k\lt M,\\[0pt]
\Theta(ht/\log t) & k\ge M .
\end{cases}
\qquad (1)
```

The new step is an upper bound at $k=M$. We give each seed several disjoint groups of address positions. No nonempty set of differences can lie inside two seeds' samples and meet every group of both seeds evenly.

## What the weights force

Any seed with mass greater than $`\varepsilon`$ computes the function exactly. An input witnessing even one error for that seed would violate the pointwise bound. If $`k\lt M`$, such an atom exists since $`(M-1)\varepsilon\lt1`$. More generally, any exact atom incurs the [exact optimum, equation (1)](https://github.com/amcnamara/research-complexity/blob/a66bf941472ee92715a34b725cf758d95d13d45d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-missing-wires/proof.md), of order $ht$ here because $`s+1=2^{n-t}`$. A single [exact scan](https://github.com/amcnamara/research-complexity/blob/a66bf941472ee92715a34b725cf758d95d13d45d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-missing-wires/upper.md#exact-construction) attains at most $`(8+2t)h-4`$ gates.

With at most $M$ seeds and no exact atom, the support therefore has size $M$. Each mass is at most $`\varepsilon`$, and **every two** have combined mass at least $`1-(M-2)\varepsilon\gt\varepsilon`$. Consequently their sets of erroneous inputs must be disjoint. Conversely, disjointness suffices for any such law. Uniform weights work since $`1/M\le\varepsilon`$, with no loss from rounding. For $t$ a power of two, the weights in this case are forced to be uniform.

## The deterministic part of the construction

Write $`r=\lfloor\log_2 t\rfloor`$. For $`r\lt12`$ use the exact scan above. This finite range satisfies the bound $`200ht/(1+r)`$. Otherwise use the [parity scan](https://github.com/amcnamara/research-complexity/blob/405505dbf09fdd1993ba1d7d326b677ab5fa2197/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-critical-error/upper.md#program-on-one-seed) with

```math
q=\lfloor r/6\rfloor,\qquad T=q2^q,\qquad
g=qT,\qquad p=\lceil t/q\rceil,\qquad c=pg.
\qquad (2)
```

Take any ordered list of $p$ disjoint groups of $g$ positions, in any fixed order within groups, with $`2c\le n`$. Denote their union by $S$. The scan uses at most $`(3p+20)h`$ gates per seed. It returns $`V_i`$ on equal addresses. An error on unequal addresses requires the nonempty difference set $`D=\{u:x_u\ne i_u\}`$ to satisfy

```math
D\subseteq S,\qquad
\lvert D\cap H\rvert\equiv0\pmod 2\quad\text{for every group } H .
\qquad (3)
```

Here is why the scan has these properties without any distribution on orders.

1. Partition table indices in $p$ levels, one group per level. Split each parent by the first all-zero chunk of $q$ bits among the $T$ consecutive chunks, with a final class for no hit. Split each class by whole-group parity, even first. Remove empty parts. Each hit fixes $q$ fresh bits. The last class takes fraction $`(1-2^{-q})^T\le e^{-q}\le2^{-q}`$ of the parent. Thus every leaf contains at most $`h2^{-pq}\le B`$ cells.
2. Follow $x$ through these splits, keeping parity while testing its chunks. For each failed chunk scan and discard its entire class. After a hit finish the group for parity. For the selected class, including the no-hit case, discard its even part if the parity is odd. Only earlier siblings have been read. On arrival at a leaf precisely the earlier leaves have been scanned.
3. Read the sampled bits of $i$ in a tree for this leaf. A prefix outside the leaf clears the agreement flag and redirects to a fixed allowed prefix. Read the remaining bits of $i,x$ in pairs, extending the retained prefix by the actual suffix of $i$ and clearing agreement on any mismatch. Read the resulting representative cell, conjoin its value with agreement and discard all later leaves by a shared chain for this answer. Only the other cells in the selected leaf are omitted, at most $s$, even on a redirected path. The forward tests and scans repeat no wire. Every flag and every prefix is represented by gate identity. On a true flag the representative is $i$, and membership in the same leaf enforces all parity comparisons. This proves (3).
4. Failed classes use at most $2h$ gates per level for the two running parities, skipped even parts at most $h$ more. With $`L\le2^c`$ leaves there are fewer than $L$ internal nodes and fewer than $2L$ edges. The chunk tests use at most $4g$ gates per internal node and at most $2g$ more per successful class to finish parity, hence at most $`8gL\le8h`$. The prefix trees cost at most $`L2^c\le h`$. For the remaining pairs, valid prefixes belong to unique leaves, so there are at most $`6\cdot2^c(2^{n-c}-1)\le6h`$ tests, allowing both flags. Targets and final chains with terminals cost at most $`4h+2`$. These estimates give $`(3p+20)h\le200ht/(1+r)`$ using $`q\ge r/12`$ and $`p\le2t/q`$.

## Why packing pairs alone fails

Represent a shared position by an edge from its group in the first seed to its group in the second. A nonempty common solution of (3) is a nonempty subgraph with every degree even. Such a subgraph exists exactly when the multigraph has a cycle. Indeed one can follow unused edges until a vertex repeats, and conversely take just the edges of a cycle. Forbidding any pair in a common group twice eliminates parallel edges. A four-cycle survives.

This obstruction can produce **actual errors**. Use four positions $`v_1,v_2,v_3,v_4`$ after the first chunk of their respective groups. In two groups of the first seed place the pairs $`\{v_1,v_2\},\{v_3,v_4\}`$. In two groups of the second place $`\{v_1,v_3\},\{v_2,v_4\}`$. Fill every other slot privately, possible since $`2c\le n`$. Take $x$ all zero, flip just those four positions in $i$ and set every table bit to one. Both seeds see first-chunk hits and even parities throughout, agree off the sample and return one. Thus even the extra chunk tests do not rescue this pair packing.

## Coupling the group slopes to graph coefficients

Use two finite fields of orders $P,Q$ and a row set of size $G$, where

```math
P=2^r,\qquad G=2^{\lfloor r/2\rfloor},\qquad
Q=2^{4t-r-\lfloor r/2\rfloor}=\frac n{PG}.
\qquad (4)
```

Indeed $`g=q^2 2^q\le2^{3q}\le G\le P`$, and $`p\le P`$ since $`q\ge2`$ and $`t\lt2P`$. Also $`PG\le t^2\le2^{2t}`$, so $`Q\ge PG`$ and $`2c\le2PG\le n`$. Identify the positions with

```math
R\times\mathbb F_P\times\mathbb F_Q,\qquad
R\subseteq\mathbb F_P,\qquad |R|=G .
```

Choose injections $`\phi:R\times\mathbb F_P\to\mathbb F_Q`$ and $`\iota:\mathbb F_P\to\mathbb F_Q`$. They need only be injections of sets. Fix ordered subsets $`X\subseteq R`$ of size $g$ and $`J\subseteq\mathbb F_P`$ of size $p$.

A seed $`\sigma=(a,b,d)\in\mathbb F_P\times\mathbb F_Q^2`$ determines the polynomial and groups

```math
f_\sigma(z)=\iota(a)z^2+bz+d,\qquad
H_{\sigma,j}=\{(u,y,f_\sigma(\phi(u,y))):u\in X,\ y=au+j\},\qquad j\in J .
\qquad (5)
```

The first two coordinates lie on parallel lines, one per group. Rows distinguish all $g$ members of a group, and $`y-au`$ recovers its intercept. Thus the groups are disjoint. Order them by $J$, use row order within each and append unused positions in any fixed order. These choices assign wires in the free description.

Suppose a nonempty $D$ satisfies (3) for two distinct seeds.

* Their polynomials are distinct by injectivity of $`\iota`$. Every shared position gives a root of their difference. Different shared positions have different first two coordinates because the last coordinate is determined, and so have different arguments by injectivity of $`\phi`$. A nonzero polynomial of degree at most two has at most two roots.
* Thus $D$ consists of exactly two positions, since it is nonempty and has even size. These positions must lie together in a group of each seed. Their rows are distinct. Subtracting their two line equations gives $`y-y'=a(u-u')`$ for both slopes. Hence the slopes coincide.
* The quadratic terms now cancel. An affine difference with two distinct roots vanishes identically, so both $b$ and $d$ coincide as well. This contradicts distinctness.

The number of available triples is

```math
PQ^2=\frac{n^2}{PG^2}\ge\frac{n^2}{t^2},
\qquad\text{since }G^2\le P\le t.
\qquad (6)
```

The left side is integral, hence at least $M$. Use any $M$ distinct triples uniformly. For each fixed input at most one of them can err, proving the upper bound. In this range every chosen program has an error on some input. Flip two positions past the first chunk of one group from the all-zero address, with the all-one table. Thus $`1/M`$ is also the exact worst error of this construction and the smallest possible with at most $M$ seeds if all are inexact.

Finally the [unrestricted-support lower bound, equation (4)](https://github.com/amcnamara/research-complexity/blob/405505dbf09fdd1993ba1d7d326b677ab5fa2197/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-critical-error/lower.md) gives $`ht/(18000(1+r))`$ at this error for any law. Together with the weight obstruction and the two scans this proves (1), using the cited candidate converses. The construction and the weight obstruction stand independently of those converses.
