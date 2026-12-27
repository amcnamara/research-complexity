# Does the hidden supplier label cost the reader extra bits?

**MINIMALITY · sb-array · candidate for [decoder](../../../../../../OBLIGATIONS.md).** Some prescribed partitions incur an extra bit. After optimizing over all partitions, **the costs coincide for every two-coordinate table**, even with nondivisible block sizes. They also coincide in growing dimension near the label budget, including the first case where insisting on cyclic intervals provably overcharges. For a fixed supplier bit budget, any discrepancy as the alphabet grows is eventually periodic and vanishes on an infinite arithmetic progression. A strict gap between the two optimized costs remains open.

## What the reader gets

The [model and reduction](square.md#costs-and-the-box-formulation) use arbitrary positive $t,h,b$, exact fixed lengths, free public maps, no coins and no transcript. The observer sees the label, one coordinate and the table. Only the reader is directly given the index in that coordinate and the queried bit. Let $M=2^p$ for a nonnegative integer budget $p$. The individual cost is $bK$ for minimum maximum projection size $K$. The common cost $Q$ takes the ceiling of the binary logarithm of the largest required array size over coordinates, then minimizes over partitions. Taking a maximum over cell-specific arrays would silently give the reader the supplier's label.

| Range | Conclusion |
|---|---|
| $t=1$ | $Q=bK=b\lceil h/M\rceil$ by balanced blocks and the maximum block size. |
| [Two coordinates](square.md) | $Q=bK$. A width $k$ requires precisely $`\lceil (h/k)\lceil h/k\rceil\rceil`$ labels, before converting labels to bits. |
| [Long words](triangles.md) with $t\ge M$ | $Q=bK=bh$. |
| [Near the label budget](triangles.md) with $M=t+s$, $s\ge1$, $t\ge2s-1$ and $t\ge4$ if $s=2$ | Put $`R=\lfloor 2h/(2M-3(s-1))\rfloor`$. If $`h\ge MR-(s-1)\lfloor 3R/2\rfloor`$, then $Q=bK=b(h-R)$. This always holds for $s\le2$ or even $R$. Else the bounds differ by at most one entry. The [stronger converse](crossings.md) proves $Q=bK$ throughout $s=3$ as well. |
| $b\ge p$ | $Q=bK$ for every $t,h$. See the field-size argument below. |

In particular **all budgets through two supplier bits** give equality. For $M=4$, the cases $t=1,2,3$ use the first, second and fourth lines, and $t\ge4$ uses the third. With three bits only $t=3,4$ and $b=1,2$ remain as possible sources of a gap from these tests. At $M=8,t=6,h=13$ a common decoder costs $11b$ bits. Restricting all projections to fit cyclic intervals of the priced width in a single cyclic order per coordinate would require $12b$.

The [triangle proof](triangles.md#scope-comparison-and-checks) with the [extended range](crossings.md) also determines the minimum largest one-dimensional projection of a continuous cube cover by $t+s$ parts with measurable projections. In the fourth line of the table it is $1-2/(2M-3(s-1))$. This goes beyond the direct iterated rounding test at $t=6,s=2$. No inference about unrestricted computation or the project class objective is made.

## Exact comparison at fixed supplier budget

The structural ingredient is [equation (1)](local.md#statement). For at most $M$ edges of arbitrary sizes, the exact array size is the maximum, over certain subfamilies, of a common-column factor times the residual array optimum. It suffices to use subfamilies varying on at most $B(M)$ columns. This works for arbitrary finite common alphabets, including nonlinear arrays, without padding widths or assuming balanced occurrences of patterns.

**Field-size control.** For any family of at most $M$ edges of size at most $k\ge1$ and any finite field of order $v\ge M$, a single list of $v^k$ words suffices. Choose a column of height $k$ at each position in turn, keeping all chosen columns independent within each edge. Each incident edge forbids a proper subspace spanned by its previously chosen columns. Their union contains at most $1+M(v^{k-1}-1)\lt v^k$ vectors because they share zero. Take all row combinations of the matrix. This is the usual multicast choice of a vector outside the forbidden spans, as in [Jaggi et al., 2005, Theorem 3, deterministic case](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/JaggiSCEEJT05.pdf#page=3). We give the argument to specify the case of equality in the field-size threshold. Using $v=2^b$ proves the last line of the table.

**Types of symbols.** Fix $p,t,b$ and vary $h$. Duplicate boxes as necessary to use $M$ labels. In coordinate $u$ the type of a symbol is the subset $S$ of labels whose sides contain it. Let $n_{u,S}$ count those symbols. Nonnegative integer counts with sum $h$ in each coordinate specify sides up to independent permutations. Such permutations preserve both costs because only one coordinate is queried and arrays for different coordinates may use different columns under the same row numbers. These sides cover if and only if every tuple of positive-count types, one in each coordinate, has nonempty intersection. This is a finite disjunction over possible supports for fixed $p,t$. The widths are sums of the counts.

For a nonempty set $J$ of labels in a fixed coordinate, the core size is

```math
a_J=\sum_{S\supseteq J}n_{u,S}.
```

The residual columns are precisely the types with $`\varnothing\ne S\cap J\ne J`$. When their total count is at most $B(M)$ there are only finitely many possibilities for their multiplicities and incidences. For each possibility the residual array bit cost $c_J$ is a constant at fixed $b$. The exact test for a common $q$-bit report on these sides is

```math
b a_J+c_J\le q
```

for every such $J$ in every coordinate. This follows from (1) since the core factor is $2^{b a_J}$. For residual size above the threshold the test is omitted. This condition uses only finite alternatives and integer linear relations on the counts and $q$. For individual cost use the same box constraints with the width test alone. In particular this characterization optimizes **one shared family of boxes**, with separate minima for the two costs.

**Periodicity.** The graphs of both minima are definable in Presburger arithmetic by feasibility and absence of a smaller feasible budget. By [Ginsburg and Spanier, 1966, Theorem 1.3, p. 288](https://www.csa.iisc.ac.in/~deepakd/atc-common/ginsburg-spanier-PJM-1966.pdf#page=4), a definable set of natural numbers is semilinear, hence ultimately periodic. Indeed, in one linear set with a positive generator, the smallest member in each attained residue class modulo that generator starts a full progression. For each $z=0,\ldots,p$ apply this to the $h$ with $Q-bK=z$. These exhaust the possibilities by the header bound. Taking a common period and a common onset works **simultaneously for all** $t,b$ at fixed $p$, since outside $t\lt M$, $b\lt p$ the difference is zero. The proof gives no small numerical period.

**A progression with equality.** In a feasible support pattern replace counts by masses summing to one per coordinate. Minimize the maximum side mass and allow zero weights within the pattern. There are finitely many patterns, each giving a compact rational linear optimization after restricting the objective variable to $[0,1]$. A minimum occurs at a rational vertex. Write $\lambda$ for the best such value and $h_0$ for a common denominator of an attaining pattern. Deleting zero-mass types preserves covering. Every discrete solution scales to feasible masses, so $K\ge\lambda h$.

At $h=d h_0$ with integer $d\ge1$, repeat every base symbol $d$ times. This realizes width $d\lambda h_0$. Treat the $d$ table entries in a group as a single field element with $bd$ bits. Every side is a union of whole groups. The field-size control gives a single decoder in each coordinate with $bd\lambda h_0$ bits whenever $bd\ge p$, proving $Q=bK$ there. This repeats column types within one table. There is no change to the answer relation or the number of queries. Taking a common multiple of the finitely many relevant denominators and scaling by $\max(1,p)$ gives a progression of exact equality for all $t,b$ at a fixed $p$.

## Evidence and decision

* [Square proof](square.md), [Lean](Square.lean), [replay](square.py) · The machine checks cover slicing and cyclic placement. The first publication is `d66fd65a43d4248c4d6b3ee8bc7f433d00b64a0a` with a citation label repaired in `a87caf7ee98aebfdc62e8fd6b661089fa8d87982`.
* [Near-budget proof](triangles.md) and [replay](triangles.py) · Hand theorem using multigraph edge coloring and rainbow matchings. The common construction pays the odd rounding cost separately. Published in `a87caf7ee98aebfdc62e8fd6b661089fa8d87982`.
* [Stronger converse](crossings.md), [Lean](Crossings.lean), [replay](exchange.py) · Two conditional steps of the crossing count are machine checked. The exchange test covers the local construction with three outside colors through omission size five. Published in `9808603e11e828bf7ec2a9460d8b4c237547bcc3`.
* [Array localization](local.md), [Lean](Glue.lean), [replay](glue.py) · Lean checks assembly assuming the simultaneous lift and local data. The random subspace argument, arithmetic consequences and universal lower bounds outside the named Lean results remain hand deductions. The array proof was published in `f6cc9cf4094501fb535315d299f773147843afcf`.
* [Prior coverage](prior.md) · Ingredient overlap is substantial. Independent verification and priority remain open. Replays use only Python's standard library and the stated pinned Lean build.

A next discriminating test is $p=3$, $`t\in\{3,4\}`$, $b=1$. Try forcing an incompatible bounded residual in every width-optimal cover at a **single** $h$ or construct compatible covers throughout those dimensions. The [20-row control](local.md#adverse-test-for-the-lifting-hypothesis) alone cannot do this. Independent review of the triangle converse and the simultaneous lift would test different claims.
