# How much of the ordinary matrix escapes the matching example?

Use [the graph predicates and notation](matching.md). The second predicate $g$ accepts all graphs on even $`n\ge6`$ vertices whose components have even order. Its minimal yes inputs are among the graphs with every degree odd. Its maximal no inputs are the unions of two odd cliques. Both statements include isolated singleton shores where applicable.

## The oriented matrix reduces to the extreme inputs

For **any** increasing predicate, choose a minimal accepted subset $`p(x)\subseteq x`$ and a maximal rejected superset $`q(y)\supseteq y`$. At any one shift $t$,

```math
M_t^+(x,y)= M_t^+(p(x),q(y))
+\sum_e(x_e-p_e(x))(1-y_e)
+\sum_e p_e(x)(q_e(y)-y_e).
```

Thus passage from the extreme submatrix to the full matrix costs at most $2N$ nonnegative factors, since repeating rows and columns costs nothing. Restriction gives the other inequality. For $g$ one may equally keep **all** odd factors on the yes side. The smaller matrix has the exact overlap entries for odd factors against odd cuts, shifted by $t$. A perfect matching restriction alone gives only the lower direction.

## Ordinary distance is cheap if even one side is extreme

Here is a useful test for two disjoint families of Boolean strings. Let every row pass every test in a fixed list. Every column must fail at least one. A test is a deterministic layered computation on a fixed ordered subset of the bits, reading each of those bits once. The list can reuse bits across tests. Write $`w_{ji}`$ for the number of possible states just before step $i$ of test $j$. Then the ordinary matrix on these families satisfies

```math
\mathrm{rank}_+(M_t)\le 2N+1+2\sum_{j,i}w_{ji}\qquad(0\lt t\le1).
```

Select one failing test by the column alone. Run it on both strings. Let $`D_i`$ be the indicator of different states after step $i$, and $`h_i`$ the mismatch indicator at the bit read. The charge

```math
h_i+D_{i-1}-D_i
```

is nonnegative by determinism. It sums to the distance on the tested coordinates minus one, since $`D_0=0`$ and $`D_{\rm last}=1`$. For each step split the rows by their entering state and current bit. On each class the charge depends only on the column. Zero that column factor if this test was not selected. Pay at most two more factors per coordinate for mismatches on untested bits (also masked by the column) and one for $1-t$. The nonnegative identities telescope with arbitrary state spaces. The rank count uses finite widths and the common order within each test. Repeated reads in one test could charge a mismatch twice.

**Relation to the prior trace construction.** The supervisor pointed to [`EditedTrees.shifted` and `telescope`](https://github.com/amcnamara/research-complexity/blob/5f06a0e730b43a2d141e75dead024d5f45c34505/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-target/Factor.lean) from `mag-dec27/mag-target` after our transition calculation. At edit radius zero, the shared-price method applies. A row cannot pick its trace by looking at the column. Instead, put **every** test in the row trace and use the following single set of price functions.

1. For test $j$ multiply both leaf losses and prefix prices by the column indicator that selects $j$. Each bit leaf has loss equal to masked mismatch, and price equal to loss. Begin the prefix at a zero leaf. The prefix state records test, layer and row state. Its price is masked state disagreement with the column run. Forking the previous prefix and the next bit has exactly the charge above with the mask. A common terminal state for passing rows is obtained by collapsing the final states to the output bit.
2. Add a leaf for each coordinate omitted by the selected test, implemented with **all** coordinates in the trace and a column mask for omission. These leaves have price zero and pay their masked mismatch. Combine completed tests and extra leaves in a fixed tree by summing child prices, with zero charge at each joining fork. Zero charges can share a single action. Total loss is ordinary distance and the common root price is exactly one.
3. Thus the factorization is an instance of the same reduced-cost identity. Counting only nonzero actions and adding $1-t$ gives the displayed width. The more general edited theorem additionally budgets repair factors and requires the root price to exceed the edit radius by at least one. A price of one gives no positive edit tolerance by that argument. The [Lean calculation here](Transition.lean) checks the local arithmetic directly. The map to the trace theorem is a hand comparison.

Apply the bound twice.

* For all odd factors against all rejects, test odd parity on each star. The total number of reads across tests is $2N$ and each test has width at most two. Every reject fails a test. The bound is $10N+1$.
* For all yes inputs against maximal rejects, transpose the ordinary matrix. Recognize the two-clique masks by fixing a root $r$ and testing $`y_{ij}\oplus y_{ri}\oplus y_{rj}=1`$ for each pair away from $r$, and even parity on the root star. The first tests make $`y_{ij}`$ indicate agreement of the two side labels, with the root on side one. The last makes the root shore odd, hence both shores odd. Every yes input fails some test. There are $`3\binom{n-1}{2}+n-1\le3N`$ reads, giving $14N+1$.

For any fixed $`k\ge0`$ this also removes a band of input pairs around the two families. If $`x=J\cup R`$ with odd factor $J$ disjoint from $R$, group rows by a chosen such $R$ of size at most $k$. Against $y$ use $J$ versus $`y\setminus R`$ and add $`|R\setminus y|`$. The smaller column is still rejected. Dually if $`y=Y\setminus R`$ for maximal reject $Y$ and $`R\subseteq Y`$, group columns by $R$ and compare $`x\cup R`$ to $Y$, adding $`|x\cap R|`$. The larger row is still accepted. Each correction merges with the one-sided $1-t$ factor in its block. Cover all near rows first, then near columns only on the remaining rows, extending factors by zero. If $`T_k`$ is the remaining matrix with both sides outside these bands, then

```math
\mathrm{rank}_+(T_k)\le \mathrm{rank}_+(M_t)
\le\mathrm{rank}_+(T_k)+(24N+2)\sum_{i=0}^{\min(k,N)}\binom Ni .
```

In particular, for each fixed $k$ a superpolynomial ordinary obstruction must survive on the remaining rows **and** columns. All these comparisons use the same shift. The statement has no premise about the circuit used to recognize the boundary.

## A full ordinary separator at an explicit positive margin

For the same $g$, the following real extension gives

```math
\mathrm{rank}_+(M_t)=O(n^3)\qquad\text{for }0\lt t\le1/(n-1).
```

Use the $N$ boxed edge coordinates $z$. For each root $i$, use variables $`r_{ij}`$ including $`r_{ii}=1`$. Impose three requirements.

1. The row is a convex combination of even-weight bit strings. Use a layered graph with two parity states per layer and bit-labeled arcs updating parity. Send a nonnegative unit flow from even at layer zero to even at layer $n$ and read each coordinate as flow on that layer's one-arcs. Path decomposition proves the claim in both directions. This costs at most $4n$ inequalities per root.
2. For each edge $ab$ require $`|r_{ia}-r_{ib}|\le1-z_{ab}`$. Pay two inequalities per edge per root.
3. Send a single flow from $i$ with net receipt $`r_{ij}`$ at each $`j\ne i`$. Opposite arcs on each edge are nonnegative and their sum is at most $`(n-1)z_{ab}`$. This costs three inequalities per edge per root. Flows for different roots have separate capacities.

Every yes vertex works. Take the row to indicate the root component and route one unit to each other component member inside it. For a no graph $y$, choose an odd component $U$ and root $`i\in U`$. Put $`a=\sum_{e\in y}(1-z_e)`$ and $`b=\sum_{e\notin y}z_e`$. Paths inside the component give $`1-r_{ij}\le a`$ for $`j\in U`$. All flow delivered outside crosses the cut, so $`\sum_{j\notin U}r_{ij}\le(n-1)b`$. The odd indicator of $U$ has ordinary distance at least one from every even word, hence also from the convex row by affinity. Consequently

```math
1\le\sum_{j\in U}(1-r_{ij})+\sum_{j\notin U}r_{ij}
\le (|U|-1)a+(n-1)b\le (n-1)d_y(z).
```

This proves the ordinary margin. There are at most $2N+n(4n+5N)$ inequalities, plus free equations. The witnesses and coefficients have polynomial description length. Farkas at the shared yes lifts yields the rank bound with at most one further summand.

**Sharp for this formulation on infinitely many lengths.** For $n=2s$ with $`s\ge3`$ odd, take disjoint cliques of size $s$ and add a single bridge of weight $1/(n-1)$. For each root use the entire home shore plus a uniformly chosen opposite vertex. This gives an even mixture with opposite marginals $1/s$. Differences across the bridge are at most $1-1/(n-1)$. Route one unit in total across the bridge, distributed equally to the opposite vertices, and one to each other home vertex. Every edge respects capacity. This point is exactly $1/(n-1)$ away from the rejecting pair of cliques. The witness works even with symmetric reachability rows. It says nothing about the best possible margin of a different extension.

The formulation uses both missing-edge and present-edge information. In particular it does not supply a monotone separator bound. The two margins on the full predicate must be kept distinct from the ordinary all-shifts bound on its extreme inputs.
