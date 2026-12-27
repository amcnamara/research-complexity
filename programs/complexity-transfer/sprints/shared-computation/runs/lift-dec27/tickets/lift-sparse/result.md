# Sparse Alice rows for high-width searches

**TRACE · candidate · exact binary rectangle DAGs.** [Finite transfer](transfer.md) · [Truncated spread](spread.md) · [Formal coverage and comparisons](evidence.md)

**Yes.** Let $`m=\lceil(\log_2 n)^3\rceil`$. There is one nonuniform $`A_n\subseteq[m]^n`$ per sufficiently large $n$ with $`\log_2 |A_n|=m+o(m)`$. For every fixed $`0\lt\gamma\lt1`$, eventually **every** unsatisfiable Boolean CNF $F$ on $n$ variables with subcube DAG width at least $`\gamma n`$ satisfies

```math
D_{A_n}(F)\ge 2^{\Omega(m)}.
```

The conclusion still holds on **any** subset of at least seven eighths of these rows with all Bob tables. The same domain can have exactly uniform singleton marginals and within a factor two of uniform mass on every pattern through $`(1-o(1))m/\log_2 m`$ coordinates. The projections refer to the original domain. All costs count physical nodes including sinks, with arbitrary overlap, enlargement, merging and choice among valid occurrences. There is no distributional error.

## Combine the finite transfer and the full lower bound

Use [GADGET's full-product statement at 48b9a1b, equation (1)](https://github.com/amcnamara/research-complexity/blob/48b9a1ba46f191c0d22847420851adaa68f4d7a7/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-localize/bound.md). Its sufficient condition for $`D_X(F)\gt2^d`$ is

```math
t\le w,\qquad m\ge C_0(\log_2(2n)+t+d)2^{d/t}
```

with absolute $`C_0\ge1`$. Here $`X=[m]^n`$, $w$ is the source width including sinks, and Bob has the entire Boolean table cube. For large $n$, $`t=d=\lfloor m/(8C_0)\rfloor`$ works because $`\log n=o(m)`$ and $`m=o(n)`$. Thus $`D_X(F)\ge2^{cm}`$ for an absolute $`c\gt0`$. For clause search the [truncated-law proof](spread.md) gives the same exponent directly by taking the full row law, $R=m$ and $k=n$. These hand proofs share the published spread and decision-list ingredients.

In the [finite transfer](transfer.md), take any fixed $`\alpha\gt0`$ and $`s=\lceil2^{\alpha m}\rceil`$. Its sample size $N$ and translate count $q$ satisfy

```math
\log_2 N=\alpha m+o(m),\qquad \log_2 q=O(\log n)=o(m).
```

The one sample ensures $`D_A(F)\ge\min\{s+1,(D_X(F)+1)/q-1\}`$. In particular $`\alpha=1`$ proves the stated exponential bound. For $`0\lt\alpha\lt c`$ it even forces $`D_A(F)\gt s`$ eventually. The construction below gives the extra properties and the asserted size. The choice of rows precedes the formula and even the choice of $`\gamma`$.

## Retaining almost as many joint projections as the support allows

Use base-two logs. For the $B,N$ of the finite transfer put

```math
a=\lceil\log m\rceil,\quad b=\lfloor m/a\rfloor,\quad
k=\left\lfloor\frac{\alpha m}{\log m+3\log a}\right\rfloor,\quad
U=64N,\quad V=\lceil U a^{-2k}\rceil .
```

Draw $U$ independent uniform rows from $X$ and $V$ more from $`[b]^n`$ inside $X$, independently. Take all $m$ common cyclic shifts of the two lists, adding the same address offset in each coordinate. We prove that with probability tending to one the union $A$ has all of the following properties.

**No collisions.** The chance that two distinct draws agree up to such a shift is at most $`m(U+V)^2b^{-n}=o(1)`$ by conditioning on one draw. Each orbit has size $m$ since $`n\ge1`$. Therefore $`|A|=m(U+V)`$, $`\log|A|=\alpha m+o(m)`$, and each singleton projection is exactly uniform.

**Robust hitting.** For a coded predicate of density at most one half let $Z$ count hits in the first $U$ draws. Then $`\mathbb E[3^Z]\le2^U`$, so

```math
\Pr[Z\ge 3U/4]\le (2/3^{3/4})^U\le 2^{-U/8}.
```

The $`2^B`$ union bound tends to zero. The same property follows for each common shift because precomposing a predicate by a shift merely permutes the masks in its box records. If at least seven eighths of $A$ remain, some shifted first list retains at least $`(7U-V)/8\ge3U/4`$ rows, since $`V\le U`$. Every coded predicate accepting that many must have density above one half. Thus the same extension and translate proof applies after these erasures. This statement concerns erasure of entire rows with all their columns.

**Low-order frequencies.** For each $`1\le j\le k`$ consider every specified pattern on $j$ coordinates before shifting. Its count in the first list has mean $`U m^{-j}`$. In the second it is either zero identically or has mean $`V b^{-j}`$. Each nonzero mean is at least

```math
U a^{-2k}m^{-k}\ge 2^{k\log a}.
```

A binomial count of mean $`\lambda`$ deviates by more than one quarter of that mean with probability at most $`2\exp(-\lambda/48)`$ by the multiplicative Chernoff bound. There are at most $`2(1+m)^n`$ tests, and $`k\log a\gg\log n`$. Thus all counts are within that tolerance simultaneously with probability tending to one. The largest possible contribution of the second list relative to the first mean is bounded by

```math
(V/U)(m/b)^k\le 2 a^{-2k}(2a)^k=2(2/a)^k=o(1).
```

Division by $U+V$ and averaging over shifts give, on the uniform law of $A$,

```math
\tfrac12 m^{-j}\le\Pr[x_I=\sigma]\le 2m^{-j}
\qquad(1\le j=|I|\le k,\ \sigma\in[m]^I).
```

In particular this is $`(m/2)`$-spread through $k$. All $`m^j`$ patterns occur, the same projection **counts of distinct patterns** as on $X$. Since even one full projection needs $`m^j`$ rows, $`k=(1-o(1))\log_m|A|`$ is asymptotically tight. No exact independence beyond one coordinate is asserted.

## Where conditioning fails

The **same hard set** contains the unshifted second list $H$, a cluster of relative size

```math
|H|/|A|=V/(m(U+V))=2^{-o(m)} .
```

Any law supported in this cluster has, on every single coordinate, some atom of probability at least $`1/b`$. No nonempty part of it has spread parameter $`\Omega(m)`$ even to order one outside a proper set of fixed coordinates. One cannot discard all of $H$ at a vertex for a budget $`2^{-\Omega(m)}`$ applied to ambient rows. This obstructs a proposed cleanup rule that must work on **every** residual side, including $H$. It is also a direct range obstruction. After any proper memory set is chosen, fix a free coordinate and take the columns with zeros on its first $b$ cells. Their density is $`2^{-b}=2^{-o(m)}`$ yet no row in $H$ realizes both bit values there. This explains why the sampling argument tests whole graphs. It gives no easy graph on $A$, and leaves the sharp guarantee from truncated spread alone open.

## Inputs, labels and controls

An index in $A$ uses $`\alpha m+o(m)`$ bits. A public enumeration uses at most $`|A|n\lceil\log_2m\rceil`$ bits. The raw address word costs $`n\lceil\log_2m\rceil`$ bits and Bob retains **all** $nm$ bits even at unused addresses. For $p$ clause occurrences the answer costs $`\lceil\log_2p\rceil`$ bits. Any falsified occurrence is legal. A graph can always split first by row, then by a partition of columns among at most $p$ valid labels at that row, for at most $`2p|A|-1`$ total vertices. Thus $`2^{\Omega(m)}`$ rows are necessary already for a benchmark with polynomially many clauses. When $`\alpha\lt c`$ the logarithms of size and support agree to leading order for **all** such high-width polynomial-length families.

* **Diagonal.** With just the $m$ constant rows all singleton projections are again uniform. Every nonempty projection has only $m$ patterns. The same bound gives at most $`2pm-1`$ vertices.
* **Full product.** It has $`m^n`$ rows, all joint projections uniform and the quoted width lower bound. The transfer pays for $q$ whole copies to compare against this domain.
* **Fixed bounded arity.** Use [WIDTH's original padded family at b17b22d](https://github.com/amcnamara/research-complexity/blob/b17b22d8af279e640c0116c137e3d3ed8b77ec4f/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-width/width.md), written $R(n)$ here. At each sufficiently large multiple of three it has $`4n/3`$ clauses on three distinct variables each, four occurrences per variable, and width at least $`n/6480`$. This uses the cited spectral estimate and the support and copy arguments there. The source width equals resolution width by its binary cube-cover argument. Hence the sparse lower bound applies with every helper and pad and all their tables. At most $`(4n/3)m^3`$ answer rectangles suffice as a **flat cover**, one per occurrence and address triple with Bob forced to the false pattern. The physical lower bound is on organizing a binary cover DAG, even though these flat covers are small.
* **Stronger benchmark comparison.** [WIDTH's later host argument at 76e034c, equation (2)](https://github.com/amcnamara/research-complexity/blob/76e034c471ab67166c79a23d82874e61a1443002/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-regular/proof.md) gives $`2^{\Omega(n)}`$ physical vertices already on two full addresses for this same $R(n)$, under its pinned polynomial calculus lifting, degree and graph premises. Restrict full $m$-address rows to the first two addresses and fill unused table bits by zeros. All answers pull back unchanged. Thus the full $m$-address lower bound has that exponent too. This restriction is made **before** sparse transfer. Since $`m=o(n)`$, the transfer forces $`D_A(R(n))\gt 2^{\alpha m}`$ for every fixed choice of $`\alpha`$ above, including one. Together with the row upper bound this yields $`\log_2 D_A(R(n))=\alpha m+o(m)`$. Only this stronger comparison imports the polynomial calculus premise.
* **Matched narrow control.** At the matched lengths the [width-six refutation in the control comparison](https://github.com/amcnamara/research-complexity/blob/76e034c471ab67166c79a23d82874e61a1443002/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-regular/proof.md#matched-control) has $`O(n^{2/3})`$ used proof nodes. Apply the [checked opening simulation](https://github.com/amcnamara/research-complexity/blob/0e1e260bc135f65c08cc0b1313c2f02e3d499c5e/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/results/lift-check.json) with at most $`m^7`$ patterns including the pivot. This gives $`O(n^{2/3}m^7)`$ vertices even on the full domain and therefore on its restrictions.

The outcome is a claim about exact shared rectangle computations. It supplies no efficient uniform description of $A$, lower bound for a specified unrestricted circuit, or class separation. Independent review and priority remain open.
