# What extra degree buys in the column tests

Use [the independent rectangular model, (1)–(8)](compositions.md). Write $h=a-2$, $m=a-1$, $`N=\binom{b+h-1}{h}`$ and $`D_0=2b+h`$. We count after merging identical sets of fixed cells **and their values**. In the next calculation a mask means only the positions, omitting their values.

## The exact cost at the largest degree when the sides differ

At cap $`D_0`$, over all outputs together the terms with exactly $`D_0`$ cells have support and absolute mass at least $2N$ each. For $`a\lt b`$ both minima in this layer are exactly $2N$, simultaneously attained by the positive partition. This assertion uses equality on all Boolean matrices.

Fix a composition $u$ from (1). By (4)–(7), among row terms with $`2+u_j`$ cells per column, the ones with nonzero test value obey
```math
\sum_{W\ \mathrm{responding}} c_W(-1)^{q(W)}=(-1)^{a+1},
\qquad (9)
```
where $q(W)$ counts negative cells in the whole term. The removed row had no negatives. On the other hand, for each fixed mask $E$ of size $`D_0`$, the coefficient of the positive monomial $`x_E`$ in the original Boolean identity is zero. The only possible contributions are from that exact mask, each equal to $`c_W(-1)^{q(W)}`$. Sum this cancellation over all masks in the same column class. The products **outside** (9) in the class have total of the opposite sign. Each group therefore needs support and mass at least one. The classes are disjoint.

For attainment use [the deletion words from the two queues](../ge-order-joint/proof.md#degree-and-count) at `c1507a07aa1b869743f6d0d11779198f17f96f99`. A column root has degree at most $`2a+b-2\lt D_0`$ when $`a\lt b`$. A row root reaches $`D_0`$ precisely if all $a-1$ other rows were deleted, its run of direct wins has length one, and every missing comparison is tested. The last two deletions must therefore be a row and then a column. Before them there were $a-2$ row deletions and $b-1$ column deletions in arbitrary order. There are $N$ such words. Each has $`b-1\ge1`$ missing checks and exactly two outcomes using all the checks, success and failure on the last check. Thus the upper has $2N$ terms of degree $`D_0`$, with one successful row term for each composition. On a square the column side adds another $2N$ in this construction.

## Real mass above the cap

For maximum degree at most $`D_0+s`$ with integral $`s\ge0`$, the row sublist obeys
```math
|\mathcal R|\ge\frac{N}{\binom{h+s}{h}},
\qquad
\sum_{W\in\mathcal R}|c_W|
\ge\frac{N}{16^m\binom{h+s}{h}} .
\qquad (10)
```
The first claim is (8) and also suffices for integer mass. At $s=0$ use (1) instead for real mass. At $`b=a^2`$ every $s=o(b)$ still forces both costs to exceed $`2^{Ca}b^K`$ for any fixed constants $C,K$ as $a$ tends to infinity. Indeed $b/(h+s)$ tends to infinity, and $h=a-2$. The conclusion also holds for $b/a$ tending to infinity with $`\log b=O(a)`$. In particular an upper of the requested form at $`b=a^2`$ needs at least a constant times $b$ extra degree for large $a$.

To prove the mass claim one needs a bound on **one** response (4) independent of $b$. Put $`J=\{j:u_j\gt0\}`$ and $`t=|J|\le h`$. Condition (3) factors into its restriction to $J$ times a separate requirement of at least one edge for each column outside $J$. Indeed a set meeting $J$ has the same demand as its intersection with $J$ and at least as many neighbors.

Consequently the alternating sum (4) factors as well. Each outside column contributes at most one in absolute value. Its function on edge sets is the indicator of a nonempty set. If any edge is forced present, summing over optional edges gives one when there are none and zero otherwise. If no edge is forced present the answer is minus one for nonempty optional set and zero otherwise. This finishes the case $t=0$.

### The small transportation problem

On the $m$ by $t$ graph of the remaining columns use row totals one and column totals $`u_j+1/t`$. The totals on each side sum to $m$. Condition (3) on these columns is equivalent to a feasible array of nonnegative real entries with these margins supported on the graph. Necessity follows from summing the column demands in any nonempty subset and rounding up its required number of neighbors. For sufficiency make $t$ copies of every row and $`tu_j+1`$ of column $j$, using all copies of an allowed edge. The parts have the same size. Any subset of column copies meeting the original columns $U$ has size at most $`tu(U)+|U|`$ and for nonempty $U$ sees at least $t(u(U)+1)$ row copies. Hall's theorem gives a perfect matching. Divide the collapsed counts by $t$.

We give the cost of applying the [mixed coefficient argument, (16)–(17)](../ge-order-rectangles/matching.md#the-mixed-coefficient-lemma) at `5a2aeca486130796e2b1f137203e01d8fac027d5` with these different margins. The [review of the earlier matching test](../ge-check-fifteen/review.md) at `4715b6c06a007799cd3e000b13932157c4961b6e` was for the square case. The following rectangular application is a new deduction.

For each edge $e$ write $`v_e`$ for its row and column incidence vector, and let $r$ be the vector of both requested margins. For fixed positive edges $P$ and optional edges $Q$ in these columns, let $`C_P`$ be the nonnegative cone generated by the positive edge vectors. For $`B\subseteq Q`$ consider the polytope
```math
Z_B=\left\{z\in\mathbb R_{\ge0}^{Q}:
  z_e=0\ (e\notin B),\quad
  r-\sum_{e\in Q}z_e v_e\in C_P\right\}.
```
All coordinates are bounded by one by the row totals. Nonemptiness gives exactly the feasibility test on $`P\cup B`$.

Slice $`C_P`$ by total row coordinate one. For nonempty $P$ the result is the convex hull of its incidence vectors, of dimension $`d\le m+t-2`$. Triangulate using its vertices. One can recursively cone from the first vertex to the facets omitting it, with a common vertex order on faces. Project to $d$ coordinates independent on the direction space. The projection is injective on the affine span. If $k$ coordinates are row coordinates, the projected volume is at most $1/(k!(d-k)!)$ by containment in a product of unit simplices. A maximal simplex has volume at least $1/d!$ by integrality. Thus at most $`\binom dk`$ maximal simplices suffice. Taking cones over relative interiors of all their nonempty faces and including the origin partitions $`C_P`$ into at most $`2^{2d+1}\le16^m`$ relatively open parts. The count includes dimension zero. When $P$ is empty the origin alone suffices.

For a bounded relatively open polyhedral cell use signed count $`(-1)^{\dim}`$ and add over cells. Hyperplane cuts preserve this sum, as a genuine cut gives two pieces of the original dimension and one of dimension one lower. Taking common refinements makes the count independent of the decomposition. A nonempty compact polytope counts as one by pairing each relatively open proper face with the open segments to a chosen relative interior point, leaving the point. The empty set counts as zero.

Partition $`Z_Q`$ by the exact support $L$ of $z$ and the cone part containing the residual. Each nonempty part is one relatively open bounded cell by linear equalities and strict inequalities. Its contribution to the signed sum for (4) includes the factor $`\sum_{L\subseteq B\subseteq Q}(-1)^{|B|}`$, since these are exactly the sets for which the cell lies in $`Z_B`$. Only $L=Q$ survives. Each cone part therefore contributes at most one in absolute value. This proves the response bound $`16^m`$. Sum the absolute inequalities from (7) over compositions and use the per-term multiplicity bound $`\binom{h+s}{h}`$ from (8) to get (10).

## Two limits to compression

* **Full degree.** The [signed first-zero construction](../ge-order-local/cycles.md#an-upper-construction-and-a-failure-case) at `a9f569f7f83eeba01539fb01ba79940da86c8333` has support and integer mass at most $`O(a^2 b^2 2^a)`$. After merging its degree is exactly $ab$. The term fixing the whole matrix to ones occurs once, with sign $`(-1)^{a-1}`$, from selecting the last row and taking all prior exclusions. The remaining cases all specify a zero. This term alone has nonzero response to every composition since the residual graph is complete. The degree premise in the counting argument cannot be dropped.
* **A source and a rectangle together.** Try replacing the deletion partition's successful row outputs by the prefix construction's OR of full rows and leaving its rectangle and zero-column corrections unchanged. Take row one all ones except at column two, row two all ones except at column one, and row three all ones. Extra rows may be zero. In deletion, row one eliminates column one and loses to column two. Row two eliminates every remaining column, then loses its missing test at column one. The rectangle gets weight one. The compressed source part also gives one from row three, so the proposed sum is two. This failure changes even the unique-source case. At the target degree (1) already rules out a uniformly cheap repair, including a redesigned list which drops this priority.

The stronger degree tradeoff (10) leaves open which larger degree suffices for the requested cost. In particular these bounds alone do not exclude an additive linear allowance in $b$ with fixed positive slope.
