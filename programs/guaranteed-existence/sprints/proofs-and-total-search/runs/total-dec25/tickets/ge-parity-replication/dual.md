# A dual proof of the real comparison

This reconstruction follows the [statement-only tests](independent.md) and the subsequent reading of the designated source. It uses the source's matching, chain and leaf ideas. Here a degree-capped test descends to **one** smaller size and is extended back to all columns. Centering the test pays for constant terms before any estimate. The source comparison is recorded separately.

## Claim and dual formulation

Use one orientation bit per pair on $`N\ge3`$ labels. Legal columns are consistent conjunctions containing all wins of some label or the three edges of a directed triangle, plus any comparisons of either polarity. Repeated literals have no effect. Discard contradictions. Merge equal columns before charging absolute mass. For an arbitrary finite real identity $`\sum_W c_W W=1`$ on all tournaments, write $`M=\sum_W|c_W|`$. Let $`C_N`$ be the minimum such mass, and $`D_N`$ the minimum with at most $N$ fixed pairs per column.

For large $N$ use

```math
\begin{aligned}
L&=\lceil\log_2 N\rceil,\quad K=L^2,\quad B=(8(K+1))^8,\quad m=\left\lfloor\frac{N}{64B}\right\rfloor\ge4,\\[0pt]
t&=\left\lceil\log_2\frac{N-2}{m-2}\right\rceil,\quad \rho=\frac{1089}{2048}.
\end{aligned}
```

Assign a column forcing both violations to just one kind. For each assigned triangle choose a maximal matching of size $`q_W`$ in the graph of **all** fixed pairs. I get

```math
D_N\le N+(2N)^t(N+1)\sum_{W\ \mathrm{assigned\ triangle}} |c_W|\rho^{q_W}. \qquad (A)
```

Fix a real linear functional $`\lambda`$ on functions of all tournaments, satisfying $`|\lambda(W)|\le1`$ on every legal column of degree at most $N$. These are the dual constraints because each coefficient may have either sign. To prove (A) it suffices to bound $`|\lambda(1)|`$ uniformly. Indeed the absolute convex hull of the capped columns is compact, and its span contains one by the block construction. Its gauge at one is the minimum mass. A supporting hyperplane at the radial boundary point in that span gives a functional attaining the gauge, which extends linearly to the full space. The hull contains a neighborhood of zero relative to the span, as seen by taking a basis of columns. The same reasoning gives attainment without a cap.

## Descend only where the test is large

Recall $`F(V)=1-\sum_{i\in V} S_V(i)`$ from the [block calculation](independent.md). Subtracting the bare stars costs at most $N$ in the dual bound. From this point we require the test to be bounded only on **triangle columns** of degree at most the current size.

For a set of size $`n\gt m`$ use the balanced split there. Expand the product $`F(A)F(B')`$ as $`F(A)`$ times one minus the sum of stars of the second block $`B'`$. Each signed child has a smaller deficit times a multiplier equal to one or a star. For each child, test a function of its internal comparisons by multiplying it by that multiplier and applying the parent test. On a child of size $r$ at most $`n-r`$ extra pairs are added. Thus every triangle column with at most $r$ pairs still has absolute test value at most one.

The number of signed children is $`1+n+\lceil n/2\rceil\le2n`$. Keep one with largest absolute deficit value. After at most $t$ decisions the size is $`s\le m`$, since size minus two at most halves with upward rounding. If the original deficit value was zero, (A) already follows. Otherwise $`s\ge3`$ since the deficit vanishes on smaller sets. The retained test $`\eta`$ satisfies

```math
|\lambda(1)|\le N+(2N)^t|\eta(F([s]))|.
```

Symmetrize $`\eta`$ over all permutations to get $`\bar\eta`$. Subtract $`\bar\eta(1)`$ times expectation under a uniform transitive order. Denote the result by $`\mu`$. This operation fixes the deficit value and retains the triangle bounds. The resulting test is invariant under relabeling and satisfies $`\mu(1)=0`$. Its total variation on arbitrary functions need not be small.

## Which forest moments are controlled

Set $`H=2(3m)^{\lceil\log_2 m\rceil}`$. On any nonempty subset of the $s$ labels, its deficit has an expansion in triangle columns of degree at most the subset size and mass at most $H$. This follows directly from the [block recurrence](independent.md) with at most $`3m`$ branches per level and base mass two. For any product $R$ of other comparisons, it follows that

```math
|\mu(R F(D))|\le H\quad\text{if}\quad \deg R+|D|\le s.
```

For every forest $G$ oriented away from its component roots, including isolated labels, let $`X_G`$ be the product of its directed edges. I claim $`|\mu(X_G)|\le2H`$. The empty product has value zero. Choose a deepest vertex $j$ with children in some nontrivial component. All its children are leaves. Let $D$ consist of $j$ and those children, with $`d=|D|\ge2`$. Let $R$ be the remaining product after deleting every edge touching $D$, and $e$ the original edge count.

If $j$ has a parent $i$, swap $j$ with each possible choice of root in $D$. Each swap fixes $R$ and $i$, and preserves $`\mu`$. Thus

```math
\begin{aligned}
d\,\mu(X_G)
&=\mu\left(R\sum_{v\in D} x_{iv} S_D(v)\right)\\[0pt]
&=\mu(R S_{D+i}(i))+\mu(R F(D+i))-\mu(R F(D)).
\end{aligned}
```

The second equality expands the two deficits using $`x_{iv}+x_{vi}=1`$. Here $`\deg R=e-d`$, so even the larger deficit stays within $`e+1\le s`$. In the first term $i$ gains all of $D$ as leaves and $j$ ceases to have children. If $j$ is itself a root, the same swaps give

```math
d\,\mu(X_G)=\mu(R)-\mu(R F(D)),\qquad \deg R=e-d+1.
```

Again the cap holds. In each case there is just one smaller forest by number of vertices with children. Induction bounds its value by $`2H`$. At most two corrections cost $H$ each. Division by $`d\ge2`$ proves the claim. No bound on individual constants from an uncentered test is needed.

## Define a single test on unrestricted products of the smaller cube

The problem is that the bound on $`\mu`$ concerns at most $s$ comparisons. We will change the test linearly, preserving its value on all functions of one row, so that a triangle with a small vertex cover has a controlled value even if its degree is large.

**Evaluation from a set of rows.** For a set $C$ of $k$ labels and a function $g$ of edges touching $C$, define $`P_C g`$ on the same cube. For each ordered listing $`a_1,\ldots,a_k`$ of $C$, put its centers in that order for the input to $g$. Place each outside vertex $v$ after $j$ centers with formal weight $`b_j-b_{j+1}`$ where

```math
b_0=1,\qquad b_\ell=x_{a_\ell v}\ (1\le\ell\le k),\qquad b_{k+1}=0.
```

Sum over all placements with product weights, multiply by the path product $`\prod_{\ell=1}^{k-1}x_{a_\ell a_{\ell+1}}`$, and sum over listings. There is no factorial divisor. The weights are evaluated in the output tournament and may be negative. Within a slot the order is irrelevant. Every evaluated input extends to a transitive order. In particular $`P_C`$ kills any conjunction covered by $C$ and forcing a triangle. With $C$ empty it fixes constants.

For a product of literals and signs $`2x_{ij}-1`$, center comparisons reduce to scalars of magnitude at most one in each listing. At each outside vertex let $`f_j`$ be its local product in slot $j$. Its total factor is

```math
f_0+\sum_{\ell=1}^k (f_\ell-f_{\ell-1})x_{a_\ell v}.
```

This has coefficient mass at most $`2k+1`$. With only literal constraints, the allowed slots form an interval, possibly empty. The factor then costs at most two, and at most one if no constraint asks $v$ to beat a center. Each expanded monomial is the directed path with at most one edge from a center to each outside label, hence an outward forest.

**A linear recursion on functions.** Fix one ordering of the pairs. At a pair $e$ whose endpoints are both unused, write $`g_1,g_0`$ for the two slices fixing a reference orientation bit $`x_e`$. Split the current function exactly into

```math
g=\frac{g_1+g_0}{2}+(2x_e-1)\frac{g_1-g_0}{2}.
```

The first branch leaves both endpoints available. The second marks them both used. Skip pairs with a used endpoint. Return zero on branches marking more than $K$ pairs. At the end let $D$ be the marked endpoints and $f$ the resulting branch function, including any coefficient. Every pair not touching $D$ has been averaged out. Return $`\mu(P_D f)`$ and sum the branches. Call this scalar functional $`\Phi`$. Its tree depends on the fixed pair order and branch choices alone. Both child operations are linear and even a zero branch can be retained. This establishes linearity on arbitrary functions without any choice of a cover depending on the representation.

A function of just the edges incident to $a$ can have at most one nonzero marking step along a branch. It either ends constant or has $`D=\{a,b\}`$. In the second case the two possible center listings have weights $`x_{ab}`$ and $`x_{ba}`$. In each listing the sum of slot weights at which $a$ beats a particular outside $v$ telescopes to $`x_{av}`$, and the complementary sum is $`1-x_{av}`$. Slots are summed independently. Thus each row assignment is reproduced, including the edge between the centers. It follows that $`\Phi(g)=\mu(g)`$ on row functions, hence also on the deficit by linearity.

**Tracking a conjunction.** At a queried pair absent from a conjunction there is only the first nonzero child. At a present literal the two children have the literal replaced by one and by its required sign, respectively, each with factor $`1/2`$. An opposite orientation reverses that sign. No marked sign is queried again. Thus in estimating a column we may remove the numerical factors and use a convex mixture of products of marked signs and unqueried literals, with weight at most one after rejection. The unweighted products below are denoted by $f$.

## Bounds for every refined triangle

Suppose $W$ forces a triangle and is covered by a supplied set $S$ with $`h=|S|`$. Count by $u$ the vertices outside $S$ required to beat at least one member of $S$. We show

```math
|\Phi(W)|\le B^h 2^u. \qquad (B)
```

**Many retained endpoints.** For any accepted branch all marked signs are internal to $D$. At a vertex outside $D$ a remaining literal asking it to beat a center either starts in $S$ or ends in $S$, and in the latter case its start, if outside $S$, counts toward $u$. Thus at most $`h+u`$ vertices need the two-unit interval price. Applying the forest bound and summing over the listings gives at most

```math
(2K)!\,2^{h+u}\,2H.
```

For $`h\gt K`$ this suffices. Indeed $`\log_2(2H)\le 2+L(L+\log_2 3)\le3K`$ and $`(2K)!\le(2K)^{2K}`$, so the part after removing $`2^u`$ is at most $`(16(2K)^2)^h\le B^h`$. The estimate allows arbitrary rejected branches and uses no triangle assumption on a surviving branch product.

**Few retained endpoints.** If $`h\le K`$, every marked edge needs a distinct element of $S$. Thus no nonzero branch is lost and $`|D|\le2h`$. Both $S$ and $D$ cover the branch product. Since the full weighted sum of the products equals $W$ and $`P_S W=0`$, it suffices to bound $`\mu((P_D-P_S)f)`$ for each branch. This subtraction would generally be invalid after rejection.

Insert centers one at a time along each of $`S\subseteq S\cup D`$ and $`D\subseteq S\cup D`$, and subtract the two changes. Here is the cost of one insertion into a listing of $k$ centers. The old cover already covers $f$, so the new center $z$ has no factor with any other outside vertex. At those other vertices the old slot is split into two with the same local value and weights adding to the old one. The factors of $z$ become exactly their old slot values. The two end insertions reproduce the old endpoint weights times the path. For an internal gap with consecutive centers $a,b$, remove the old path edge and use

```math
x_{az}x_{zb}-x_{ab}(x_{az}-x_{bz})
=x_{ab}x_{bz}x_{za}+x_{ba}x_{az}x_{zb}.
```

Checking the cases $`x_{ab}=1`$ and $`x_{ab}=0`$ leaves respectively $`x_{bz}x_{za}`$ and $`x_{az}x_{zb}`$ on both sides. Each correction contains a directed triangle. The remaining path has $`k-2`$ edges and the other $`s-k-1`$ outside vertices add at most one edge each. Including all three triangle edges gives at most $s$. The absolute test value per expanded correction is therefore at most one.

There are at most $`3h`$ insertions, $`k\le3h`$ centers, at most $`k!`$ listings, and at most $`2k`$ directed triangle contributions per listing. At most $`3h`$ other outside factors belong to $`S\cup D`$ and may involve signs. Beyond this union, all literals touch $S$, and at most $u$ factors cost two. So the absolute value is at most

```math
18h^2 (3h)!\,(6h+1)^{3h}2^u\le B^h 2^u.
```

Indeed $`h\ge2`$, the factorial and last power together cost at most $`(8(K+1))^{6h}`$ and $`18h^2\le (8(K+1))^{2h}`$. This proves (B), including arbitrary orientations and overlaps.

## Return the test to the original cube

For a uniform permutation $`\sigma`$ of the $N$ labels let $`R_\sigma`$ leave the first $s$ positions free and attach the rest below them in rank order. Identify the free positions with $`[s]`$ in that same order. Define one linear functional on arbitrary original functions by

```math
\nu(g)=\mathbb E_\sigma\,\Phi(R_\sigma(F([N])\,g)).
```

It kills every star refinement identically, even when its multiplier fixes every other edge. Since $`R_\sigma F([N])=F([s])`$, we have $`\nu(1)=\mu(F([s]))=\eta(F([s]))`$. In particular the choice of a terminal size has been made once for the whole test.

For a triangle column $W$, expand $`F([N])W`$ into at most $`N+1`$ signed conjunctions. Each nonzero one retains its triangle and original matching. Extend that matching to a maximal one of size $`q\ge q_W`$ for the enlarged conjunction. Any surviving directed triangle is entirely on the leaders since no tail vertex beats a leader and the tail is transitive. With $S$ the retained endpoints, the surviving free comparisons are covered by $S$. The outside vertices charging the factor $`2^u`$ in (B) are exactly the compulsory labels $`U(S)`$ in the [sampling lemma](sampling.md). An endpoint outside $S$ cannot be free, and each required incoming neighbor outside the original endpoint set must be free on survival. Thus (B) applies to the restriction. The sampling lemma applies since $`s/N\le1/(64B)`$. It bounds each occurrence in absolute expectation by $`\rho^q\le \rho^{q_W}`$. Consequently

```math
|\nu(W)|\le (N+1)\rho^{q_W}.
```

This includes a fully fixed tournament, for which keeping all required pair directions in the tail can be particularly restrictive. The enlarged terms need no degree bound on the original cube. Applying this single test to the supplied pointwise identity, taking absolute values and using the descent proves (A).

## Overhead and rational output

Every exact input has $`M\ge N`$. Test one transitive tournament for each choice of winner. Only star columns with that winner can contribute, and the $N$ groups are disjoint. Since $`m\ge N/(128B)`$ when $`m\ge4`$ and $`m-2\ge m/2`$, we have $`t\le\lceil\log_2(256B)\rceil=O(\log L)`$. Inequality (A) bounds the capped optimum by $`[1+(2N)^t(N+1)]M`$. For the finitely many smaller sizes use the block construction and increase the absolute constant in the exponent. Taking the optimum input gives

```math
1\le D_N/C_N\le 2^{O(\log N\,\log\log N)}.
```

The first inequality uses inclusion of the capped family. The logarithms of the two optima differ by a lower-order term on the squared-logarithm scale, whether or not the normalized values converge.

One can also select a rational output without trusting any numerical optimizer. Use columns with either sign and nonnegative weights. Choose a mass minimizer with least positive support. Its active signed columns are independent. Otherwise move the weights along a nonzero linear dependence. Both directions are initially feasible. A nonzero sum of the entries of the dependence would improve the objective in one direction. With sum zero, move to the first vanishing weight without changing the objective, contradicting the choice of support. The independent system has integer entries and a target of ones, hence rational weights by an invertible minor. There are finitely many independent sublists, so choosing the best feasible one is a finite conversion for rational input using its label count alone. The source also gives a direct list transformation. Neither proof here requires bounds on support, denominator size or work, and the rational argument does not ensure integral weights.
