# One common replay fails at a shorter horizon

**Candidate for [source](../../../../../../OBLIGATIONS.md).** Under the exact hypotheses of the [preparation result](https://github.com/amcnamara/research-complexity/blob/a3330eeb4984b63c9bb9c0255b7796420b84218b/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-preparation/uniform.md), a fixed finite list of uniform exact readers suffices at the following cost per reader on **every** target word, counted in steps from blank through the last prescribed report.

```math
O_\mu\!\left(\frac{BQ}{n^{1/4}(\log n)^{1/8}}\right)
=o_\mu(BQ/n^{1/4}). \qquad (9)
```

For these readers the original seed mass admitting even one jointly matching genuine NO in the allowed radius is

```math
2^{-\Theta_\mu(q^2/\log q)} . \qquad (10)
```

The upper bound excludes all nonidentity changes on the complementary references. The lower bound gives genuine opposite verdicts. We keep the charged time through an actual decision separate.

## Model and event

Use [the sprint machine](../../../../SPRINT.md) and binary logs. The one work head starts on a blank two-way line. The input is one-way with holds and a permanent endmarker. There is no clock, advice, random tape, reset or supplied length. Keep fixed rational $`0\lt\mu\lt1/8`$, sufficiently large even $n$, and

```math
\begin{aligned}
N&=2^n,\qquad B=N/2,\qquad F=0^B,\qquad S=\lfloor N^\mu\rfloor,\qquad Z=S\lceil\log S\rceil,\\[0pt]
q&=\lfloor(\log Z)/2\rfloor-8,\quad Q=2^q,\quad D=Q^2,\quad 2^{16}D\le Z\lt2^{18}D,\quad l=\lfloor\log q\rfloor .
\end{aligned}
```

Use the [original source and gate counts](https://github.com/amcnamara/research-complexity/blob/a25fd2cd27d2204b2334b5d75a723386275c0356/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-check-trade/review.md#source-histories-and-replay). The planted suffix $y$ uses consecutive chunks of $Q$ bits with the same address polynomials as there. Argument $x$ in the field of size $Q$ selects coordinate $`(x,P_{\rm addr}(x))`$ of the original $D$ independent fair bits. Each chunk uses distinct coordinates. Every $Fy$ is YES by the size $`S/4096+o(S)`$ construction. The total YES catalogue has size at most $`2^{8Z}`$ for binary AND and OR, unary NOT, free inputs, fan-out and output selection, and free or unit-cost constants.

Choose the readers before all fixed time coefficients $`c_i\gt0`$ and width coefficients $`w_i\ge1`$. Observe each execution through $`\lfloor c_i BQ/n^{1/4}\rfloor`$ steps from blank or earlier halt. Equally one can use that many work-head displacements from the suffix cut, or observe through halt. Run on $`Fy,Fz`$ using within each pair and reader a common partition of the work line into intervals of at most $`w_iD`$ cells. Partitions may depend on both words. Match only

1. the tile of the scanned work cell **departed** at each suffix advance, including work stays, and
2. at each tile boundary the ordered list of marker-phase rightward crossing states filtered to two dedicated states.

All readers advance off $F$ before inspecting the suffix. They see neither the stop nor the tiling. Define $E$ to mean there exists a NO $Fz$ with $`\mathrm{dist}(y,z)\le33Z`$ matching both records on all readers for some allowed partitions. Equation (10) concerns $`\Pr(E)`$. Consequently every joint law with the given planted marginal and supported on such nearby opposite labels has sum of individual mismatch probabilities at least $`1-2^{-\Omega_\mu(q^2/\log q)}`$. This also applies to longer lists containing the fixed readers. The guarantee does not require donors, a bound on changed tiles or independence among the mismatches.

## Grouping the rows without a second large coordinate

Use the graph of [the degree reduction](density.md), with $`P,p,V`$ there. For a fixed power of two $`A\ge64\lceil4/\mu\rceil`$ let

```math
g=2^{\lfloor(\log l)/8\rfloor},\quad
s=2^{\lfloor(\log(ql))/4\rfloor},\quad
H=Qs,\quad U=D/A,\quad K=U/H,\quad a=\lfloor Q/q^{12}\rfloor .
```

These are integer operations by exponent comparisons, and eventually $K$ is a power of two with $`p\le q\lt K`$. Let $M=KL$ and $`M'=KL'`$ be the site counts per copy, so $`M\le Q^{12.72}`$ and $`M'\le 2M`$. Each traversal $t$ takes left block $u$ to right block $`u+t\bmod K`$ by the increasing injection of that pair. Write $`\phi_t(x)`$ for the right site of left site $x$. Index edges by $`e=(t,x)`$. Each vertex is on at most one edge per traversal.

Use $Q$ copies of the graph per group. With $`[a_0]=\{0,\ldots,a_0-1\}`$, enumerate rows of $H$ consecutive bits lexicographically on

```math
(t,x,i)\in[K]\times[M]\times[Q],\qquad T=KMQH=MQU\le Q^{15.72}.
```

Here $T$ is the group length. It is a power of two. Since $`Q^{16}\,\mathrm{poly}(n)=o(B)`$, there is an even number $B/T$ of groups eventually. Using an entire second site axis as in [the previous two groupings](https://github.com/amcnamara/research-complexity/blob/a3330eeb4984b63c9bb9c0255b7796420b84218b/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-preparation/uniform.md#two-ways-of-grouping-the-same-rows) could exceed the length budget.

Use the zero map $`d_0`$ and $32$ maps $`d_j:[K]\times[M]\to[Q]`$. In assignment $j$ the row goes to copy

```math
i'=i+d_j(e)\pmod Q
```

at left site $x$ and right site $`\phi_t(x)`$. Each copy receives every edge exactly once. Use one reader per assignment, side and group parity, hence $132$ readers. This constant is for convenience. A single traversal within a strip for a vertex will use a cyclic rotation of its copy indices. The rotation **depends on the edge**.

For the nonzero-indexed maps take separate fresh polynomial descriptions as in [phase two](centers.md#initial-graph-and-random-choices), using the low $q$ bits of each evaluation. Distinct edge names fit since $`KM\le Q^{13.72}`$. Put $`v_0=V/2`$ and $`Y_0=2^{\lfloor q/2\rfloor}`$. Except with probability $`2^{-\Omega(qV)}`$, every $`v_0`$-set of edges has image of size greater than $`Y_0`$ under at least one map. Indeed for a fixed set the evaluations are independent as $`v_0\le k_*`$. The failure probability after taking the union is at most

```math
(KM)^{v_0}\left(\binom{Q}{Y_0}(Y_0/Q)^{v_0}\right)^{32}
\le 2^{(13.72-16+o(1))qv_0} .
```

Here $`Y_0=o(v_0)`$. The maps use only the edge name, even for a graph with bad expansion.

## What agreement forces

Obtain all coefficients of the three graph phases and the maps from a single string of $`\lambda`$ initial suffix letters. With one polynomial per lift and one per additional map the string has $`16q k_*(h_{\rm total}+32)`$ bits, with $`k_*=2^{300l}V`$. Thus $`\lambda=Q^{9/16}\mathrm{poly}(n)=o(Q)`$. Use the same string in every group. It lies in the first field chunk, hence is exactly uniform. No other suffix randomness is needed. As detailed in [the schedule](schedule.md), the marker record forces these letters to agree before any graph comparison. Save them and use zeros for their raw positions in all checks. On agreement this loses no difference.

At every site of every checked copy use both sets of moments in the [priced construction](https://github.com/amcnamara/research-complexity/blob/a3330eeb4984b63c9bb9c0255b7796420b84218b/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-preparation/cost.md#exposing-two-kinds-of-checks). At that site there are $K$ rows of $H$ bits, including zeros for missing rows. In each column of $q$-bit symbols padded at row end, report the first $p$ moments over the field of size $Q$ on distinct traversal points. Also report the first $a$ moments of the individual raw bits on $U$ distinct points in the field of size $D$. Both lists start with power zero, equal to one everywhere. The schedule enforces equality of all these checks from the two records. The square Vandermonde matrix on any positive number of changed positions up to the moment count is invertible. So at an affected site **at least** $p+1$ incident rows and $a+1$ actual bits change. For the row assertion take any changed symbol column.

Suppose the graph and map properties hold. Every affected copy in any assignment has more than $V$ incident sites across the two sides. Thus it has at least $V/2$ changed edges and at least $`V(a+1)/2`$ changed bits, allowing both ends to count a bit. Take an affected copy of assignment zero, fixing $i$. From its changed edges choose $`v_0`$ and use a map giving more than $`Y_0`$ different values there. Adding the fixed $i$ preserves distinct values. Consequently more than $`Y_0`$ copies of **one** other assignment are affected. These copies partition the rows in the group. The distance in that group alone exceeds

```math
Y_0 V(a+1)/2\ge Q^{33/16}/(8q^{12})\gt33Z
```

eventually. This proves exclusion. Only original input differences were counted. Costs on different executions were never added. The graph and map failure bounds, paid just once, give the upper bound in (10). See [exceptional references](exceptions.md) for the converse.
