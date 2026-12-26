# Edges with two degree tests

**Claim.** On native HALF-CLIQUE use $`n=\binom v2`$ labelled edges, $`h=\lceil v/2\rceil`$ and $`u=v-h`$. Take a common pool of $N$ tests. A test thresholds a numerical sum

```math
H(x)=\sum_{\{i,j\}} f_{ij}(d_i(x),d_j(x),x_{ij}).
\qquad (1)
```

Use a fixed endpoint order. The $`d_i`$ are ordinary labelled degrees. The maps into the reals are arbitrary and nondecreasing in all three coordinates. Each test has its own maps, with no symmetry requirement. This includes all nonnegative weighted sums of edges with different lower cutoffs at their two endpoints. For a polynomial pool and at most a fixed $b$ true tests per certificate, linearly many directional ranks are necessary. The number of cutoffs is unrestricted.

## Which implication fails

A nondecreasing rank $R$ has $K$ levels starting at zero. On a yes at its rank $j$ a raw conjunction of present edges enables a name at most the weight. Every enabled name at the actual rank on a no must be at least its weight. Repetitions are allowed. Suppose on each yes at most $`b-1`$ true tests imply $`R\ge j`$ on the cube. Include each possible raw guard as a test, by summing its bits. Count the chosen one in $b$ and the whole list in $N$. A heavier no keeping the chosen tests must then have $`R\gt j`$, since the chosen name would be too small at rank $j$.

More precisely, take

```math
g=2^{30} b^2,\quad t=\lfloor u/(16g)\rfloor,\quad d=gt,\quad
W_0=\binom h2+4d(h-1),\quad L=3g-b.
```

Use $`1\le K\le 2td`$ original pairs and **any nonempty subsequence** of $p$ pairs of weights

```math
(a_i,c_i)=(W_0+iL,W_0+iL+L-1),\qquad 0\le i\lt K .
\qquad (2)
```

Allow a new rank with range from zero to $`p-1`$ and a new pool after the subsequence is given. For a retained original pair $i$ of new index $j$ starting at zero, require only that each yes $x$ of weight $`a_i`$ and rank $j$ have at most $b$ true tests such that every no of weight $`c_i`$ retaining them has rank above $j$.

This is impossible for all large $v$ if $`b^2\ln(Nv)=o(v)`$. In particular, retaining all pairs gives $`K b^2=\Omega(n)`$ for any global representation in this range since $`2td=\Theta(v^2/b^2)`$. No ordinary circuit hypothesis or implementation bound on the tests is used.

## High-degree outsiders without another large clique

Make a clique $C$ of size $h$. Reserve four blockers in $C$ having no outside neighbors. Also choose disjoint sets $`A_0,A_1`$ of $d$ vertices each in the remaining core. Split off four outside sets $`P_0,Q_0,P_1,Q_1`$ of size $d$ each. Call the remaining $`u-4d`$ outsiders helpers. The outside graph will have three independent parts, the union of the two $P$ sets, the union of the two $Q$ sets and the helpers. Thus any clique using outsiders has size at most $`h-4+3`$. This remains true throughout the construction.

Initially each vertex of a $P$ or $Q$ set is joined to all core vertices except the four blockers and the two $A$ sets, and to $`2d+3`$ helpers. No other edges are present outside the core. Each of the six sets starts at degree $`h-1`$. The weight is $`W_0`$, since the four outside sets have no edges to one another. Each vertex in the six sets can still gain at least $d$ new edges to helpers. For each $`s\in\{0,1\}`$ keep the entire rectangle $`P_s\times Q_s`$ available for additions.

The old test [counting edges between high endpoints](https://github.com/amcnamara/research-complexity/blob/870142e1df7268c6eafdf146e6c6f00eb2215fd3/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-stars/degrees.md#a-boundary-test-with-decreasing-indicators) already fails here. Delete an edge within $`A_0`$ and add one edge to a helper at each endpoint. All old core vertices remain high. There are still many edges from high outsiders to high core vertices, so the count exceeds the clique edge count even on the no. Matching the degrees **exactly** will handle arbitrary maps in (1). Making the outsiders strictly higher could have saturated the map before the direct edge was added.

## Which missing edges pay

For each test and integer $`h-1\le D\lt h-1+d`$ sort all labelled edges by decreasing

```math
w_{ij}(D)=f_{ij}(D,D,1)-f_{ij}(D,D,0).
```

Break ties by labels. Put $`k=\lfloor d^2/(64b)\rfloor`$. Choose a single labelling of the construction such that the first $k$ in each order include at least $`d^2/(204800b)`$ edges in **each** of the two rectangles.

Indeed under uniform relabelling the mean count is $`\mu=kd^2/n\ge d^2/(102400b)`$ eventually, since $`d\ge v/40`$, $`n\le800d^2`$ and $`k\ge d^2/(128b)`$. Expose the labels one at a time. For any two choices of the next label, transposing these choices couples the continuations, changing at most $`2v`$ incidences in the count. Each increment of the conditional expectation is bounded in absolute value by $`2v`$. The bounded martingale difference inequality gives probability at most $`\exp(-\mu^2/(32v^3))`$ of falling below half the mean. This also follows by bounding each conditional exponential moment by $`\exp(2v^2\lambda^2)`$ via convexity on $`[-2v,2v]`$ and $`\cosh z\le\exp(z^2/2)`$, then taking $`\lambda=\mu/(8v^3)`$ for the lower tail. A union bound over $`2Nd`$ choices succeeds by the stated growth condition. The labelling is fixed before any choices of certificates.

## Advancing two alternating groups

Use $`2d`$ blocks of $t$ steps. In block $`2r+s`$ for $`0\le r\lt d`$ and $`s=0,1`$, the three sets with index $s$ are active and start at common degree $`D=h-1+r`$. Each step advances two unused vertices in $`A_s`$ by one edge to a helper each. Also add $b$ edges forming a matching in the active rectangle on vertices unused in this block. Each of their endpoints advances by one. The choices at an exact hit will be given below.

After this block, the active group has $`3d-2t-2bt`$ unadvanced vertices. During the following block give each one a new helper edge, taking exactly $`3g-2-2b`$ such vertices per step. Thus the group is uniform again when it is next active. In the first block fill that same number per step using edges from a single otherwise unused nonblocker of the core outside the $A$ sets to distinct helpers. There is room for the total of at most $`3d`$ such edges. Every step adds exactly $`2+b+3g-2-2b=L`$ edges.

At a retained equality choose the tests. More than $`d^2/4`$ edges remain between unused vertices of $`A_s`$ for large $d$, since at most $`2t`$ vertices have advanced. Exclude the first $k$ edges in the order at $D$ of each chosen test. This costs at most $`bk\le d^2/64`$. Pick a remaining edge $e$ as the deletion and use its two endpoints for the active helper additions.

For each chosen test select an available edge in its rectangle prefix. The whole history of the active rectangle used at most $`dbt`$ edges. Its forbidden endpoints this block, including earlier choices in this step, cost at most $`2btd`$ further edges. In total

```math
3btd=3bd^2/g\lt d^2/(204800b).
```

Thus all choices are possible, even sequentially. Fill to $b$ edges by the same rule with an arbitrary order already considered. For an omission or a rank overshoot choose arbitrary unused core endpoints and make the same matching fill.

Let $`x'`$ denote the result of these additions to $x$, and at a hit put $`y=x'\setminus\{e\}`$. All degrees in $y$ dominate their old values. The decrease in a chosen test's summand at $e$ is at most $`w_e(D)`$. Its selected missing edge $z$ gives an increase at least $`w_z(D)\ge w_e(D)`$ because **both** of its endpoints started at $D$. Every remaining summand only increases or ties. Hence the chosen tests stay true on the no $y$ of weight $`c_i`$.

Maintain rank at least the number of retained pairs already processed. At a retained equality, $y$ must have higher rank and $`x'`$ dominates $y$. At every other step monotonicity suffices, including an omission at equality. Every original step consumes the same resources. The final rank is at least $p$, a contradiction.

This proof handles direct edge indicators with arbitrary increasing functions of their endpoints' **ordinary** degrees. A labelled subset count can change while degree stays fixed. Its effect can reach many summands incident with the same vertex. The single payment above therefore requires a separate argument for full star pairs.
