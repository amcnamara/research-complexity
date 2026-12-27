# How much spare capacity suffices?

Keep the fixed-prefix experiment and notation of [the compiler](compiler.md). The basic list there uses $N d_u$ slots. Here is a strengthening that brings this down to $(1+\eta)N$ for **every fixed rational** $0\lt\eta\le1$, at all sufficiently large sizes. It uses just two fixed queries per slot. For any integer number $M\ge (1+\eta)N$ of equally likely ranks, the comparison probability satisfies

```math
\frac{\eta}{864D^2B^2}\,\delta \le p\le (4+12D)\,\delta. \qquad (4)
```

The constants $D,B\ge1$ come from [the indexed lists](generators.md). All work to recover a single test is polynomial in $u$. The fractional margin is a parameter of a fixed compiler. For example use $\eta=1/2$ for all sizes, choosing $k+2$ whenever the following construction applies with $M=k!$ and the [simple compiler](compiler.md) at $k+3$ otherwise. Equation (4) holds on the fallback sizes too, and [strict size increase](compiler.md#inclusive-bounds-and-the-clock) preserves both directions at every inclusive unary bound.

## Two overlapping sets of permutations

Choose $`T=\lceil8D/\eta\rceil`$ and let $\ell$ be the least positive integer with $`(\ell+1)T\le 2^\ell`$. Assume $u\ge3\ell$. Fix two disjoint blocks $I_1,I_2$ of $\ell$ consecutive labels each, leaving at least $\ell$ more. For $i=1,2$ let $H_i$ permute the complement of $I_i$, fixing $I_i$ pointwise. Put the list $L_{u-\ell}$ there, giving $\mathcal L_i$. Denote the sum of full-table displacements for these two lists by $F$.

Every permutation is a product of three factors in $H_1,H_2,H_1$. Think of moving distinct tokens to target positions. First move every token in $I_2$ destined for $I_1$ to the buffer outside both blocks, exchanging with tokens not destined for $I_1$. There is room since at most $\ell$ tokens in all are destined for $I_1$. The second factor fills $I_1$ in order, fixing $I_2$. The last places all remaining tokens. By subadditivity and (2) of [the list bound](generators.md), each factor costs at most $BF$ displacements. Averaging over the full group gives

```math
N\delta\le 3BF. \qquad (5)
```

## Partition by loop patterns

For each of the two blocks separately, group its diagonal bit patterns by the number $j$ of ones. Rank the $j$-subsets lexicographically and divide the ranks into consecutive batches of at most $T$ (full except possibly the last at each weight). The number of batches is

```math
h=\sum_{j=0}^{\ell}\left\lceil\binom{\ell}{j}/T\right\rceil
 \le 2^\ell/T+\ell+1\le 2\cdot 2^\ell/T .
```

To move a graph to any other pattern in the same batch, relabel the entire matrix within that block. Match the old ones in order to the new ones in order, and likewise the zeros. Outside labels stay fixed. These bijections compose exactly within a batch since they preserve the two internal orders. Moves in the two blocks commute. For block $i$ let $R_i$ move to rank zero **within** the batch. It commutes with every element of $H_i$, which changes neither the loop pattern nor the within-block permutation implementing $R_i$.

The common fibres of the composed map $R_1R_2$ are rectangular grids of isomorphic graphs. Given the normalized graph, choose any pair $(x,y)$ of positions within its two batches, of lengths $a,b\le T$. The inverse stable moves produce a unique graph at that position. Conversely normalizing any graph and restoring its positions returns it. Different positions differ on the diagonal, even in the presence of automorphisms.

Mark all graphs with $x=0$ or $y=0$. The two sets are the images of $R_1,R_2$. Each has exactly $P=hN/2^\ell\le2N/T$ graphs because all remaining $u^2-\ell$ bits are free. In a grid the union has $a+b-1$ points.

## Slot layout and upper bound

Use the following three parts. All active tests return XOR, and unused slots return zero by a self-comparison. Let $A_0,A_1,A_2$ be the respective numbers of unequal pairs and $A$ their sum.

| Part | Reserved slots | Tests |
|---|---|---|
| Chains | $N$ | For each graph with $x,y\gt0$ compare with $(x-1,y)$ in its grid. |
| Marked points | $2DP$ | At each marked point of each grid compare with its images under $L_{a+b-1}$ acting on the marked points of that grid. |
| Outside permutations | $2DP$ | On the image of each $R_i$ compare each graph with its images under $\mathcal L_i$. |

For the marked tests order the $x=0$ row first and then the $y=0$ column omitting the common corner. Skip the second copy of the corner for those tests only. Each pair lies in the same orbit, even though the permutation used to move between two marked graphs may depend on the starting graph. The outside tests use both lists at the common corner. The total is

```math
S=N+4DP\le(1+8D/T)N\le(1+\eta)N.
```

Each chain vertex has degree at most two. In the marked tests there are at most $D$ outgoing and $D$ incoming comparisons at any vertex, since each list acts by permutations on the marked set of that grid. In the outside tests each of the two lists acts by permutations on its own representative set, so the combined bound is $4D$. Count repeated comparisons separately and ignore inactive slots. Each unequal pair has a minority endpoint under any fixed tie convention per orbit. This gives $`A\le(2+6D)N\delta`$.

## Lower bound by tracking disagreements

For each graph $z$ let $q(z)$ be itself when marked and otherwise $(0,y)$ in its grid. Following a chain to $q(z)$ charges each chain comparison at most $T$ times. Consequently

```math
\sum_z |f(z)-f(q(z))|\le T A_0 .
```

Choose one majority bit among the marked points **of each grid**. By the minority estimate from (2) for the natural action on those points, at most $BA_1$ marked graphs in total disagree with the chosen bits. Each of the maps $q,R_1,R_2$ has at most $T$ preimages at every point. Indeed the maps $R_i$ collapse one coordinate, and $q$ collapses only the chains, fixing the $y=0$ column. The two marked points $q(z),R_i z$ belong to the same grid. Comparing both to its chosen bit gives

```math
W_i=\sum_z |f(z)-f(R_i z)|\le T A_0+2TB A_1 .
```

For $\sigma\in\mathcal L_i$ compare $z$ to $\sigma z$ via $R_i z$ and $\sigma R_i z=R_i\sigma z$. The two end segments together cost $2W_i$ by reindexing. Each middle comparison on the representative set is charged at most $T$ times. Summing over at most $D$ entries in each list gives

```math
F\le 4DT A_0+8DBT A_1+T A_2\le 8DBT A.
```

Combine (5) with this bound to get $`N\delta\le24DB^2T A`$. Since $`N\le S\le2N`$, the balanced multiplicity estimate (3) of [the compiler](compiler.md#comparisons-and-their-multiplicity) yields

```math
\frac{\delta}{96DB^2T}\le p\le (4+12D)\delta .
```

Using $T\le9D/\eta$ proves (4). The expansion on marked points keeps the loss linear in $T$ even though a grid can have $T^2$ graphs.

## Exact threshold for a set of sizes

Let $U$ be any unbounded set of input sizes. There is a uniform compiler with fixed positive two-sided constants for all sizes which uses $k+2$ eventually on $U$ and at most $k+3$ everywhere **if and only if**

```math
\liminf_{\substack{u\to\infty\\ u\in U}}\frac{k(u)!}{2^{u^2}}\gt 1 .
```

Necessity follows from (1) of [the cut argument](necessity.md). For sufficiency choose any fixed rational $\eta\in(0,1]$ strictly below the excess of this lower limit over one. The compiler simply checks the size and capacity inequalities. It needs no membership test for $U$. For $k!/N\to1+\eta$ with $0\lt\eta\le1$, (1) also gives $`a\le2\eta/(1+\eta)`$ for any fixed upper constant $b$ and lower constant $a$ on that sequence. Taking a rational margin between $\eta/2$ and $\eta$ in (4) attains linear order in $\eta$, with an absolute upper constant. This last assertion compares fixed margins as they decrease to zero.

## Indexing and controls

[slack.py](slack.py) uses `mixed` as the layout in [compiler.py](compiler.py). The chain index is a graph. Each of the other four regions is indexed by a partial representative and a number below $D$. To select a representative, divide its index by $2^{u^2-\ell}$. Interpret the quotient as one of the $h$ batch starts and fill the remaining bits with the remainder. Find a weight and a batch by summing the counts in the formula for $h$. Subset ranks and their inverses use counts of completions by binomial coefficients, as in [groups.py](../logic-path/groups.py) at `07a08d8508a93024be3a53e7e99bbe3aa02a86b1`. From the two coordinates recover $a,b$ and the marked position if needed. A single [generator image](generators.md#computation-and-checks) selects a new marked point without listing the grid. Stable moves permute entire rows and columns, and each outside permutation fixes the specified block. These operations have polynomial bit cost, with no enumeration of relabelling orbits, grids, tables or the $D$ indices.

Run `python3 -B slack_checks.py`. [The controls](slack_checks.py) check the nine shapes through three by three on 240 sample grids including incomplete batches, projection commutation, representative indexing, and the chain and marked charges for all 682 local Boolean assignments. With reduced parameters $\ell=T=D=2$, all 32,768 assignments on the 15-element orbit of two pure loops at $u=6$ give a positive raw cut exactly for nonconstant assignments. Singleton cuts range from 1 to 12. This tests the routing with small lists, outside the fractional budget theorem.

For the actual constants and $\eta=1/2$ the code picks $\ell=59$. At $u=177$ it uses $v=3089$ and $S/N$ about $1.378506$. Seven full suffix ranks and mates test all regions, reduction modulo $S$ and the last rank. At $u=401$ the code uses $k+3$. The proofs of the grid partition and uniform estimates are mathematical arguments. The checks exercise the indexing at selected instances.

**Formal coverage.** [Cuts.lean](Cuts.lean) checks `PathDensity.pullback` for arbitrary finite lists with a bound on fibre counts, `PathDensity.projection_cost` for the two maps into marked points with a common grid bit, and `PathDensity.outside_cost` for a commuting permutation and representatives. All three report only `propext` and `Quot.sound` under pinned Lean 4.19.0. Use the [same command](necessity.md#adverse-cases-and-verification) as for the cut lemmas. The hypotheses include the fibre counts, chain and marked minority costs, and commutation and permutation conditions. Their instantiation, (5), summation and constants are hand deductions.
