# Which cut must occur in an accessible summand?

**Result.** On the shared pool, require each summand on injective addresses to have a fixed edge table that vanishes if all constraints in its own set of at most $b$ vertices hold. For $`1\le b\lt n`$ and every $`0\lt\epsilon\le1`$, the least possible maximum Fourier degree of these edge tables is

```math
d_b=\max\{\Delta_G,\ \mathrm{cw}_b(G)\}.
\qquad (1)
```

Here $\Delta_G$ is the actual maximum degree and $`\mathrm{cw}_b`$ is the [Fomin–Thilikos cutwidth](https://fedorvf.github.io/articles/2003/2003d.pdf#page=9) with blocks of size at most $b$. At least one **cut coefficient** of an individual summand has edge weight at least $d_b$. In particular,
$`d_b\ge h\lceil(n-b)/2\rceil`$.
For fixed $`0\lt\eta\lt1`$ and $`b=\lfloor(1-\eta)n\rfloor`$, the [bit substitutions](projection.md) then extract a permanent of order $`\Omega_\eta(\sqrt m)`$ from one accessible summand. The manner of extraction depends on its behavior at collisions.

## Setting

Use the [original shared pool and formal polynomial](https://github.com/amcnamara/research-complexity/blob/a9d72b53e57aee7d5900ce9d4f34eee2c1955c91/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-dense/proof.md#family-and-coefficient-model). The graph $`G=(V,E)`$ is connected and simple on $`n\ge4`$ vertices and $m$ edges with bounded degree and edge expansion $`h\gt0`$ up to half the vertices. Vertex charges $c_v$ have odd sum. Each role $`e\in E`$ has its own word of $\ell$ bits selecting one of $`N=\Theta(m^2)`$ data locations, $`N\ge2m^2`$. The two choices are ordinary binary or the specified full-rank linear decoder with $`\ell=8\log_2 N`$. Put $`K=N+m\ell`$.

For a table $F$ on all bits, an accessible output is its **formal** polynomial
$`[F]=\sum_{u\in\{0,1\}^K}F(u)\prod_{i=1}^K X_i^{u_i}`$,
with superscripts indexing pairs of independent variables. Outputs may share the entire arithmetic DAG. Suppose that $`\sum_j [F_j]=[C-\epsilon]`$, where $C$ counts satisfied DNF terms. Zero outputs on injections, including collision-only corrections, are allowed. Nonnegative tables and circuits are the application. The necessity in (1) works even with signed tables.

For an injection, write $x_e$ for the sign at the location selected by $e$. All edge assignments are possible. Put

```math
y_v=(-1)^{c_v}\prod_{e\ni v}x_e,\qquad
B_v=(1-y_v)/2,\qquad
Y_A=\prod_{v\in A}y_v=(-1)^{\sum_{v\in A}c_v}\prod_{e\in\delta(A)}x_e .
```

In particular $`Y_V=-1`$. The hypotheses on injections are

* $`F_j=f_j(x)`$ for one real edge table per output, independent of raw words, locations and all unused data.
* For some fixed $`U_j\subseteq V`$ of size at most $b$, $`f_j(x)=0`$ when $`y_v=1`$ for every $`v\in U_j`$. The table can inspect every edge.

On injections the original pair terms vanish and one vertex term holds at each violation. Therefore
$`\sum_j f_j=\sum_v B_v-\epsilon`$.
The argument below uses this equality on the full edge cube. It imposes no order or given expression for the $f_j$.

## The direct shore bound

Use the signed coefficient $`a_A(f)=\mathbb E_x f(x)Y_A(x)`$ under independent uniform edge signs. Write $`W_j=V\setminus U_j`$. For every $`D\subseteq W_j`$,

```math
\sum_{A\cap W_j=D} a_A(f_j)
=\mathbb E_x f_j(x)Y_D(x)\prod_{v\in U_j}(1+y_v(x))=0.
\qquad (2)
```

At each assignment either a factor vanishes or the summand vanishes. This gives the cancellation on each class of shores that agree off the cluster, including any repeated cut orientations.

Set $`p=n-b`$ and $`s=\lceil p/2\rceil`$. First take $`s\ge2`$. Use the supervisor's proposed signed shore test, with the cutoff on **vertices**. Connectedness makes equal cuts come only from equal or complementary vertex sets. Thus in the sum over $`|A|\lt s`$, one has exactly the empty representative of the constant and one singleton for each star. No complementary star is included. It follows that

```math
\sum_{|A|\lt s} a_A\Big(\sum_v B_v-\epsilon\Big)=-\epsilon.
```

For each $j$ the larger sum over $`|A\cap W_j|\lt s`$ is zero by (2). Subtract the common sum to get the identity

```math
\epsilon=\sum_j\ \sum_{\substack{|A|\ge s\\ |A\cap W_j|\lt s}} a_A(f_j).
\qquad (3)
```

For every term here the opposite shore contains at least $`p-s+1\ge s`$ vertices of $W_j$. So some output has a nonzero coefficient at a cut with **both** shores of size at least $s$. Expansion gives edge weight at least $`hs`$. No estimates on coefficient magnitudes enter the argument. For $`s=1`$, a star of degree $\Delta_G$ has coefficient $`-1/2`$ in the signed convention for the sum. Some output contributes to it.

## Exact degree via ordered partitions

For an ordered partition into nonempty blocks of size at most $b$, take the maximum edge boundary over its prefixes, including the two endpoints. The minimum of this cost is $`\mathrm{cw}_b(G)`$. The next argument adapts [Cullen's reachable cuts, `6, reduced sign encoding](https://prespatial.org/notes/tseitin-nullstellensatz-degree.pdf#page=5) from single-vertex toggles to entire clusters. We include the argument because local vanishing is semantic and degrees are measured on the individual tables.

Let $d$ be the largest $`|\delta(A)|`$ with $`a_A(f_j)\ne0`$ for some $j$. The star observation gives $`d\ge\Delta_G`$. In addition to all the outputs take one auxiliary table $`-B_v`$ per vertex, with its singleton cluster. They introduce no larger cut coefficient. The combined sum is now the constant $`-\epsilon`$.

Keep states $`A\subseteq V`$ with $`|\delta(A)|\le d`$ and connect states if their symmetric difference has size at most $b$. Let $\mathcal R$ be the component of the empty state. Sum the coefficients over $\mathcal R$ for each table. In any class of (2), all kept states are adjacent or equal. Discarded states have zero coefficient. Thus the sum over $\mathcal R$ is zero for each table. On the constant $`-\epsilon`$ only the empty state and $V$ contribute, with values $`-\epsilon`$ and $\epsilon$. Consequently $`V\in\mathcal R`$.

A path found this way is a complete expansion in [Fomin and Thilikos, Lemma 1 and Theorem 6](https://fedorvf.github.io/articles/2003/2003d.pdf#page=4). Here is their monotonicity argument in the form needed. Allow arbitrary deletions, at most $b$ additions per step and the same cut bound. Fix the path length and minimize first the sum of cut sizes and then the sum of set sizes. For neighbors $A,B$ with $`\rho=|\delta(\cdot)|`$, replacing $B$ by $`A\cup B`$ would preserve the addition bounds. Hence $`\rho(A\cup B)\ge\rho(B)`$, since a strict improvement would meet the cut bound as well. Edgewise submodularity gives $`\rho(A\cap B)\le\rho(A)`$. Replacing $A$ by $`A\cap B`$ preserves the bounds, forcing $`A\subseteq B`$ by the second minimization. The endpoints remain fixed in both arguments. Drop repetitions. This proves $`\mathrm{cw}_b(G)\le d`$.

For the converse take an optimal partition $`P_1,\ldots,P_q`$, with prefixes $`A_i=P_1\cup\cdots\cup P_i`$ and $`A_0=\varnothing`$. Use the tables

```math
g_i=\sum_{v\in P_i} B_v
-\frac{\epsilon}{2}(Y_{A_{i-1}}-Y_{A_i}).
\qquad (4)
```

The sign difference vanishes when the block is satisfied. Otherwise the count is at least one and the amount subtracted is at most $\epsilon$. Each table is nonnegative, has the required support and has degree at most $d_b$. The differences telescope to subtract exactly $\epsilon$. These formulas also work when roles collide, interpreting $x_e$ as the data sign at the selected location and extending $B_v$ by the same formula. For the original DNF add the [nonnegative collision-only remainder, equation (6)](https://github.com/amcnamara/research-complexity/blob/fa9bf65cbc28abb4841822cdbb18e275139bb007/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-tiny/proof.md#model-and-local-charge). In detail, disjoint edge pairs contribute their collision indicators. At $v$ with $l_v$ colliding incident pairs add $`l_v-\mathbf1[l_v\gt0]B_v`$. Simplicity makes this a single charge per pair. This attains (1) even with addressed-only behavior on collisions. Nonnegative circuits exist by expanding tables, or by summing the consecutive single-vertex prefix circuits inside each block at the [earlier exponential cost](https://github.com/amcnamara/research-complexity/blob/fa9bf65cbc28abb4841822cdbb18e275139bb007/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-tiny/proof.md#pricing-the-three-cases).

## Almost all vertices

For $`1\le p=n-b\le n/2`$ use successive blocks of sizes $`\lfloor p/2\rfloor,n-p,\lceil p/2\rceil`$, omitting any zero block. Both interior cuts have a shore of size at most $s$. Thus

```math
\max\{\Delta_G,hs\}\le d_b\le\Delta_G s.
```

In particular (3) has the exact worst-case shore threshold. For one or two omitted vertices (1) is exactly $\Delta_G$. Even for $`p=O(\log K)`$, every output of this construction has a **polynomial signed formal circuit**. Each prefix sign uses at most $`\Delta_G s`$ roles after cancellation. Enumerate subsets of these roles disjointly between children in a binary tree on data locations, as in [the subset construction, equation (8)](https://github.com/amcnamara/research-complexity/blob/fa9bf65cbc28abb4841822cdbb18e275139bb007/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-tiny/proof.md#pricing-the-three-cases). This costs $`3^{O(p)}\mathrm{poly}(K)`$ with the local terms and signed combination (4). Subject to the external permanent lower bound, even a polynomial arithmetic reduction from these outputs alone to a permanent of order $`\Omega(\sqrt m)`$ is impossible in this range. This signed price does not bound the size of their nonnegative implementations.
