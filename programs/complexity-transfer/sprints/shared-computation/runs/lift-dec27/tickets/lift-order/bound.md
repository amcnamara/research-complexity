# Reserving fewer coordinates for the next request

**Universal lower bound.** Write $`m=\lceil(\log n)^3\rceil`$, $`k=\lceil m/\log m\rceil`$. Use base-two logs. Suppose a nonempty $`A\subseteq[m]^n`$ obeys, for every pattern on any $`j\le k`$ named positions,

```math
\Pr_{x\in A}[x_I=\sigma]\le C m^{-j}
```

for a fixed $`C\ge 1`$. In particular $C=1$ covers the exact condition with multiplicities. For all sufficiently large $n$, every unsatisfiable Boolean CNF $F$ of subcube width at least $k$ satisfies

```math
\log D_A(F)\ge k\bigl(\log\log m-\log\log\log m-O_C(1)\bigr). \qquad (1)
```

This applies in particular to bounded arity and width at least $`\gamma n`$ for fixed $`\gamma\gt0`$. No arity bound is required.

Alice holds an index into the public $A$ or the $`n\lceil\log m\rceil`$ raw address bits. Bob holds all $nm$ table bits, independently unrestricted. The word is $`z_i=y_i[x_i]`$. All false input clause occurrences are legal. One fixed answer must work throughout each sink, with $`\lceil\log p\rceil`$ bits sufficient for a label among $p$ occurrences. The root covers the entire product. Every internal rectangle is contained in the union of its two children, with no disjointness or nesting condition. $`D_A`$ minimizes the total number of physical vertices, including sinks, with arbitrary reuse. Source width minimizes the maximum number of bits fixed on any node of the analogous binary subcube DAG on the entire Boolean cube, including sinks.

The previous [order test, equation (1)](https://github.com/amcnamara/research-complexity/blob/151d41e3f1d019c5b9806af7c352762ab8c7d56a/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-sparse/spread.md) used $`2t\le k`$. At this scale its best leading coefficient of $`k\log\log m`$ is one half. Indeed $`d\le t\log(m/t)+O(t)`$ there, increasing in the relevant range up to the linear error, and taking $`t=\lfloor k/2\rfloor`$ reaches the coefficient after allowing the next logarithm. Here the coefficient becomes one. The comparison is between sufficient conditions. The separate long-request observation in that same record is an ingredient of this improvement.

## Two budgets

Let $d,t,l$ be positive integers with $`l\le t\le w(F)`$ and $`t+l-1\le k`$. Choose $r$ and put $`\eta=2^{-4t-2d-6}`$. Sufficient conditions for $`D_A(F)\gt 2^d`$ are

```math
\begin{aligned}
2Cr &\le m, \qquad C(r/m)^t\le 2^{-d-2},\\[0pt]
r/2 &\ge 12K\log(8(l+1)/\eta),\\[0pt]
2\cdot 4^t\binom tl (r/2)^{-l} &\le \eta/8.
\end{aligned} \qquad (2)
```

Here $K$ is the absolute constant in [de Rezende and Vinyals, CCC 2025, Lemma 13](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/LIPIcs.CCC.2025.36/LIPIcs.CCC.2025.36.pdf#page=7), enlarged for binary logarithms.

**Rows.** Spread through order $l$ off $J$ means that every pattern on $`i\le l`$ positions outside $J$ has probability at most $`r^{-i}`$. In any row side $U$ of mass greater than $`C(r/m)^t`$ in the original row law, choose a pattern on $J$ of maximum possible size **through order** $k$ with conditional mass at least $`r^{-|J|}`$. The empty pattern qualifies. Its fiber in $U$ has ambient mass at most $`C m^{-|J|}`$, so $`|J|\lt t`$. The conditional law on that fiber has spread $r$ through order $l$ off $J$. A violation extends the pattern by at most $l$ coordinates, hence to at most $`t-1+l`$, contradicting maximality. Extract such fibers successively until the unassigned residue has mass at most $`2^{-d-2}`$. Equivalently, delete rows admitting no such support and assign any qualifying support to each remaining row. [Cap.lean](Cap.lean) checks the latter formulation.

**Range.** Take a row group with fixed addresses on $J$ and spread $`r/2`$ through $l$ off $J$. In any set of tables of ambient density at least $`\eta/2`$, some one row realizes every bit pattern on its own prescribed request of size at most $t$ outside $J$. The request may be different for every row.

Here are details of the [shortening estimate, equation (3)](https://github.com/amcnamara/research-complexity/blob/151d41e3f1d019c5b9806af7c352762ab8c7d56a/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-sparse/spread.md). Otherwise each row has a missing signed pattern. Align all signs to one, which can only shrink their union by considering one cell at a time. Let $S$ be the cells of a random row's request. They have spread $`r/2`$ through order $l$, since compatible requirements force the corresponding addresses. Draw an independent subset $W$ of cells at rate one quarter. For each possible $`Q=W\cup S`$ fix one supported demand $`T(Q)\subseteq Q`$ using only $Q$. The remainder $`T(Q)\setminus W`$ lies inside $S$.

For each fixed $S$, the probability of a particular $Q$ is at most $`4^t\Pr[W=Q]`$. A remainder of size at least $l$ requires $`|S\cap T(Q)|\ge l`$. Sum the preceding bound against the original demand law for each fixed $Q$. The union bound on its $l$-subsets shows that the joint probability of a large remainder is at most $`4^t\binom tl(r/2)^{-l}`$. Except for at most twice that mass of $W$, at least half of the original row weight has remainders of size below $l$.

Condition on these rows at a fixed good $W$. The remainders now have spread $`r/4`$ at **all** orders. To get distinct sets, take the list of remainders indexed by these rows, replicate every entry $`\lceil r/4\rceil`$ times and adjoin a fresh private element to each replica. One tag and $j$ real elements cost at most $`(r/4)^{-j-1}`$ since any attainable real pattern has probability at least the inverse list length before replication. Two tags never occur together. Lemma 13 at probability one third and error $`\eta/8`$ applies by (2). The second independent draw therefore completes a demand with the first draw except for total error at most $`\eta/4`$, including bad first draws. Their union is independent fair bits. This contradicts the original avoidance. Thus the range test uses only $l$ fresh address positions of spread even when asking for $t$ bits.

## Cover and reuse

Use [the per-vertex deletion proof](https://github.com/amcnamara/research-complexity/blob/48b9a1ba46f191c0d22847420851adaa68f4d7a7/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-localize/bound.md) with the two changes above. Assume at most $`2^d`$ vertices. Process children before parents and keep global live sides, initially full. At each vertex take the intersections $U,V$ of its sides with the live sets just before processing it. Delete the unsupported rows from the row step globally. Delete from the columns the union of $`V\cap P`$ over table cylinders $P$ of width at most $t$ with ambient intersection density at most $`\eta`$. The [first-hit calculation checked at 4b97a4a](https://github.com/amcnamara/research-complexity/blob/4b97a4a662721f65f5d7e658a887d7d958346c74/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-localize/checks.md) gives cost at most $`4^t\sqrt{\eta}=2^{-d-3}`$. This is one charge for **all** groups at the vertex. Each surviving pair has a row support independent of its column, and its decoded pattern at the fixed addresses selects a cell of $V$ of density greater than $`\eta`$.

Start at the root with the final live product and empty memory. Both sides retain at least three quarters. The original pattern bound and $`2Cr\le m`$ imply spread $r$ through $l$ for these rows. A subsequent state uses a row support and a stored column cell from just before processing its vertex. The addresses and bits on its memory $J$ are fixed, rows have spread $r$ through $l$ outside $J$, and column density exceeds $`\eta`$. The intended source state is the entire subcube fixing exactly the remembered bits.

One original child contains a subrectangle retaining half of each current side. If the first misses more than half of either side, cross the missed part with the whole other side and use the second child. Otherwise take the first child's intersections. All retained pairs were live just after that child. The retained rows have spread $`r/2`$ through $l$, since every nonempty pattern loses at most a factor two. Request, for each retained row, the fixed positions of its assigned child support outside $J$. The range step gives one row $x$ on which every branch has a retained witnessing column. With $I$ the child's assigned set at $x$, forget $`J\setminus I`$ and query $`I\setminus J`$. Every resulting pattern on $I$ agreeing on the overlap selects a stored cell because its witness survived. Pass to the entire support and cell with that memory.

At a sink, any true literal contradicting the answer on a source completion is either already fixed or witnessed by requesting its single free position. Thus every sink label works on the whole source subcube. The transitions cover the old cube by the new ones. One-child enlargements can be bypassed. The source construction may duplicate derivations as its only charge is width. The maximum width is below $t$, a contradiction. No loss was charged per incoming history in the original graph.

## Evaluate the parameters

Let $`a=\log m`$, $`b=\log a`$, $`L=\lceil 20kb/a\rceil`$, $`t=k-L`$, $`l=L`$, and $`r=Rkb`$ for a sufficiently large absolute $R$. Take

```math
d=\left\lfloor k(b-\log b-c_0)\right\rfloor
```

with $`c_0\gt\log R+3`$ fixed. For large $m$ we have $`1\le l\le t`$, $`t\le w(F)`$, and $`r/m=o(1)`$. Also

```math
t\log(m/r)=k(b-\log b-\log R-o(1))
```

since $`Lb=o(k)`$. This pays for $`d+2+\log C`$. The logarithm in the second line of (2) is at most $`4kb`$ eventually, so $`R\ge 96K`$ suffices. Finally $`l\log(r/2)\ge 10kb`$ while $`7t+2d+10\le 10kb`$ eventually. Using $`\binom tl\le 2^t`$ verifies the last line of (2). This gives (1).

The exponent remains $`o(m)`$. The limited step is now the price of the fixed address pattern, even when singleton range tests alone force spread of order $d$. At $`d=\Omega(m)`$ the second line of (2) would require $`r=\Omega(m)`$, while the first with $`t\le k`$ permits only $`d=O(k)`$ at that spread. [The clustered domains](clusters.md) obstruct retaining this requirement outside even $`O(m)`$ remembered coordinates. This is a limitation of the test.
