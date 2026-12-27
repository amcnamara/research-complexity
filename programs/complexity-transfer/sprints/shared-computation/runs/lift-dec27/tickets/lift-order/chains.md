# A constraint on how the exceptional vertices can be nested

Use the exact graph, the fixed upper factor $C$ on Alice's projections, and the parameters $m,k$ of [the universal bound](bound.md). Suppose $`w(F)\ge k`$. In particular the claim applies at linear width without any arity restriction. All logs are binary.

Here is a necessary condition for a graph of size $`D\le 2^d`$ in the range of the remaining gap. It counts how the two sides of its rectangles can be arranged. A sequence is decreasing on one side if those **original** sides are nested by inclusion, earlier containing later. Fix any order with children before parents and use subsequences of that order. The tests below inspect only Bob's sides. No inspection of row supports or proof histories is needed to mark the vertices.

There are absolute constants $`R\ge1`$ sufficiently large and $`c\gt0`$ sufficiently small. Choose integers $`k\le u\le d\le cm`$. Put

```math
\begin{aligned}
g&=\left\lceil\frac{4000(d+k+\log C+5)}{\log m}\right\rceil,\qquad
t=k-g,\qquad h=\lceil m^{0.78}\rceil,\\[0pt]
\eta_0&=2^{-4t-2d-8},\qquad \eta_1=2^{-4t-2u-8}.
\end{aligned}
```

Choose $c$ so that $`g\le k/3`$ and $`2R(k+u)\le m`$ for large $m$.

## Marking by a column sweep

Start with all tables live. At each vertex take its column side intersected with the then live tables, obtaining $V$. Mark the vertex if the following test succeeds.

* There is a table cylinder $P$ of width at most $g$ with $`\nu(V\cap P)\gt\eta_0`$, using ambient uniform measure.
* Some union of at most $`2^{0.99995 h}`$ cylinders, each specifying exactly $h$ cells **outside** those fixed in $P$, covers at least a quarter of $`V\cap P`$.

The last union has ambient density at most $`2^{-0.00005h}`$. Its terms may use different sets of cells. Delete globally the union of $`V\cap Q`$ over all table cylinders $Q$ of width at most $t$ whose intersection has ambient density at most $`\eta_1`$ at a marked vertex or $`\eta_0`$ otherwise. This defines the marks deterministically for the chosen parameters and order, even if many columns are deleted.

Let $`A_*`$ and $`B_*`$ be the minimum numbers of decreasing subsequences partitioning the marked vertices on Alice's and Bob's side respectively. Use zero for an empty list. The two partitions may differ.

**Tradeoff.** For all sufficiently large $m$, every such graph satisfies at least one of

```math
B_*\gt 2^u,\qquad
A_*\gt \frac{1}{8C}\left(\frac{m}{R(k+u)}\right)^t. \qquad (1)
```

In particular the conclusion with $`u=d`$ forces many marked row sides. Merely creating more incoming histories, more copies of a fixed rectangle, or longer decreasing sequences cannot supply the required count.

## Why the signed test applies at an unmarked vertex

Take any cell $`V\cap P`$ as in the first part of the test and any subset of it retaining at least half its mass. Work on the cells not fixed by $P$. Repeatedly remove a pattern on $h$ cells with relative probability greater than $`2^{-0.9999h}`$ in the current subset. Before the mass drops below a quarter of the original cell, each removal costs more than $`2^{-0.9999h}/4`$ of the cell. Crossing that threshold would cover at least one quarter of the cell in at most $`4\cdot2^{0.9999h}+1\le2^{0.99995h}`$ steps. This is excluded by the test. So a subset of density at least $`\eta_0/4`$ remains, measured even before freeing the fixed cells, with the desired pattern bound on every set of size exactly $h$.

Only this one size is needed in [the stability proof](stability.md). Its first part uses the hypothesis for $`h=\lceil m^{0.78}\rceil`$ alone, the remaining argument uses the density, and [the signed spread proof](signed.md) uses the projection condition solely through stability. The remaining ground set has logarithm $`O(m^{1/3})`$. The subset therefore gives the range assertion for all requests of size at most $t$ with spread $`m^{0.999}`$ through that order. The same conclusion holds at a starting state with at least three quarters of the full cube, even after a further factor two loss, by the same single-size bound.

## Deletions cost once per decreasing subsequence

Suppose both inequalities in (1) fail. For the unmarked vertices the total column deletion is at most $`2^d4^t\sqrt{\eta_0}=1/16`$ by [the first-hit estimate](https://github.com/amcnamara/research-complexity/blob/4b97a4a662721f65f5d7e658a887d7d958346c74/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-localize/checks.md). On each decreasing column subsequence of marked vertices the live intersections also decrease. Concatenate their lists in that order. A first hit earlier on the list is still in its surrounding set, so the very same estimate charges at most $`4^t\sqrt{\eta_1}`$ for that subsequence. The total marked column deletion is at most $`1/16`$.

On the row side choose the following support parameters. A support is a subset of the row side just before processing its vertex, intersected with the then live rows. It fixes the indicated memory's addresses, and the uniform law on the support has the indicated spread through the stated order on the remaining coordinates.

| Vertex | Memory size | Spread | Order |
|---|---:|---:|---:|
| Unmarked | $`\lt g`$ | $`2m^{0.999}`$ | $t$ |
| Marked | $`\lt t`$ | $`r=R(k+u)`$ | $`l=\lceil32(k+u)/\log m\rceil`$ |

Delete globally all rows in the live side having no such support, assigning one support to each remaining row there. The order cap applies since $`g+t=k`$ and $`l\le g`$. The total loss at unmarked vertices is at most

```math
2^d C(2m^{-0.001})^g\le 1/8
```

by the choice of $g$ for large $m$. On one decreasing marked row subsequence, consider the union of all its deleted rows. If its mass were larger than $`C(r/m)^t`$, [the extraction lemma](Cap.lean) would supply a support inside this union with the marked parameters. At the **first deletion of a member of that support** every member was still live. Each belonged to the original side there by nesting and its later or simultaneous deletion on this subsequence. This contradicts the definition of deletion. [Chains.lean](Chains.lean) checks this deduction using decreasing live intersections. This argument also works when other vertices intervene. The marked loss is thus at most $`A_* C(r/m)^t\le1/8`$.

## Transfer

Use the state and transition proof of [the universal bound](bound.md). Start with final live sets and empty memory at the root. The initial rows have spread $`2m^{0.999}`$ through $t$ for large $m$ by the fixed $C$ and the retained fraction. At every subsequent state use the assigned support and a stored column cell, taken just before processing that vertex. Each surviving pair selects such a cell by its bits at the fixed addresses. Its density exceeds the applicable threshold.

At an internal state a child retains at least half of each side on a subrectangle. It had already been processed. Request the positions of the row's assigned child memory not in the current memory. At an unmarked state the signed test above works for the retained rows after the factor two loss in spread. At a marked state use the shortening estimate of [the universal bound](bound.md) for the same maximum request length $t$. Indeed for a large absolute $R$,

```math
r/2\ge12K\log(8(l+1)/\eta_1),\qquad
2\cdot 4^t\binom tl(r/2)^{-l}\le\eta_1/8 .
```

The logarithm in the first inequality is $`O(k+u)`$. In the second, $`l\log(r/2)\ge16(k+u)`$ for large $m$, exceeding $`7t+2u+12`$. The initial state uses the unmarked test irrespective of its mark. In every case one row realizes all branches of the request. Free obsolete bits, query the new ones, and enlarge to the stored child states. At sinks request just a single free literal if the answer could fail. This gives a source subcube DAG of width below $t$, a contradiction. The tests did not restrict the set of false clauses, the cover overlap, or the reuse of any vertex.

## Consequences in the exponent gap

* For $`d=\lfloor cm\rfloor`$, taking $`u=d`$ forces $`A_*\ge2^{\Omega(k)}`$. In particular, if the sweep admits only $`2^{o(k)}`$ decreasing marked row subsequences, the full linear exponent follows. This is a condition on a graph and its swept column sides.
* More precisely, put $`a=\log m`$, $`b=\log a`$ and suppose $`k\le d\le 2kb`$. Then $`g=O(kb/a)`$ and $`gb=o(k)`$. Whenever $`B_*\le2^u`$, (1) gives

```math
\log D\ge \log A_*\ge k\bigl(b-\log(1+u/k)-O_C(1)\bigr).
```

For example $`u=k`$ removes the triple-logarithm subtraction in the universal estimate when the marked column sides can be arranged in at most $`2^k`$ decreasing subsequences. Taking $`u=d`$ recovers that estimate without a nesting assumption. More generally, if $`d\le k(b-\lambda\log b)`$ for fixed $`0\lt\lambda\le1`$, then $`B_*\gt2^u`$ for $`u=\lfloor c' k b^\lambda\rfloor`$ with a sufficiently small fixed $`c'\gt0`$ whenever $`u\le d`$. The sweep is run with the specified $u$ each time. Its marks can change.

This identifies an obstruction that must recur at many nonnested sides for a small graph. The argument places no independent upper bound on their number, so it does not give the linear exponent for arbitrary graphs.
