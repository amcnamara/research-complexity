# Charging a parity defect through a greedy forest

FACE · `alg-dec27/bt-even` · [previous full-matrix bound](../bt-face/boundary.md) · candidate hand proof

Take all simple graphs on $n$ labeled vertices, even $`n\ge 6`$, with $`N=\binom n2`$ input bits. The rows are all graphs $x$ in which every component has even order. The columns are **all** other graphs $y$. Let $E$ be the complete edge set. Set $`L=\lfloor\log_2 n\rfloor`$. The ordinary matrix satisfies

```math
\mathrm{rank}_+\left((|x\setminus y|+|y\setminus x|-t)_{x,y}\right)
=O(N^2)\qquad\left(0\lt t\le\frac{1}{1+2L}\right).
```

The [lift](#one-witness-per-row) below gives one boxed real extension at this margin. For forest columns alone it gives unit margin. The earlier $`O(n^3)`$ bound still applies through $`1/(n-1)`$. The change is in the shift, at a cost in size. The argument charges missing edges of the rejecting graph, so it gives no corresponding statement for the oriented distance $`|x\setminus y|`$.

## One witness per row

Fix any ordering of $E$ before seeing either graph. For any graph $w$, let $`F_w`$ consist of the edges in $w$ that merge two current components when scanning in that order. These edges form a spanning forest, also at every prefix. For a vector $z$, write $`z(A)=\sum_{e\in A}z_e`$.

Use the following linear constraints, called $G$, with free equations and real variables.

1. Use $`0\le p_e\le h_e\le z_e\le1`$ for every edge. The input is $z$. The intended forest is $h$, with an odd factor $p$ inside it.
2. At each vertex the incident $p$ vector belongs to the convex hull of odd words. Use unit flow on a two-state layered parity computation, from even at the start to odd at the end. Read one incident coordinate per layer as the total on the one-arcs. Path decomposition gives precisely this local hull.
3. Impose $`h(E(U))\le |U|-1`$ for all nonempty vertex sets $U$, writing $E(U)$ for the internal edges. A compact implementation suffices. For every possible root $r$, split each $h_e$ between its endpoints as nonnegative incoming weights. Give $r$ zero total and every other vertex total at most one. Summing over $U$ with $`r\in U`$ gives the claimed inequality. Every forest works by directing each tree outwards from a root, using $r$ in its tree.
4. For each edge $`e=uv`$, route $`z_e-h_e`$ units from $u$ to $v$ on earlier edges. Each earlier edge $j$ carries two nonnegative arc flows with sum at most $h_j$. Capacity is **separate** for each $e$.
5. For each $`e=uv`$ also require vertex potentials with $`q^e_u=0`$, $`q^e_v=h_e`$ and $`|q^e_i-q^e_j|\le1-z_{ij}`$ on earlier edges $ij$. This optional strengthening will exclude a false positive when no edge of $y$ is missing.

At a yes vertex use $`z=x`$ and $`h=F_x`$, identifying a graph with its incidence vector. Obtain $p$ by selecting each forest edge whose lower subtree has odd size, with arbitrary fixed roots. The child subtree sizes sum to one less than the size of the parent subtree. Thus all degrees in $p$ are odd, including at the root of every even tree. Equivalently, one can pair incident selected edges at each vertex leaving one endpoint there. The forest then gives edge-disjoint paths pairing all vertices. Every skipped present edge uses its unique earlier forest path. A selected edge has endpoints in different prefix components, so its potential can indicate the component of $v$. Otherwise take zero. **These witnesses never depend on the column.**

For instance, an upper count on inequalities is

```math
4N+8N+2nN+n^2+5\binom N2 .
```

The terms cover coordinate bounds, parity arcs, incoming weights and vertex budgets, then flows and potential differences. There are $`O(N^2)`$ variables and equations, with small integral coefficients.

## What local parity certifies on any forest

For any rejecting $y$ and feasible lift,

```math
p(E\setminus F_y)\ge1 .
```

Indeed, on one odd component $U$ of $y$, glue the star distributions along its tree in $`F_y`$. Start at a root and sample each next star conditionally on its parent edge. The shared one-bit marginal is the same at both ends. Zero-probability cases are never needed. The tree edges now occur twice in the degree sum, with matching values. All other incidences remain local copies. Each sampled star is odd, so at least one of those other incidences must be one. Its expected count, summed over stars in $U$, is at least one.

There are at least two odd components since $n$ is even. Summing, any edge outside the forest can be charged at most twice. This proves the bound. When $y$ is itself a forest it gives $`z(E\setminus y)\ge1`$. More generally, when $`z_e=1`$ on every edge in $y$, constraint 5 forces $`h_e=0`$ on $`y\setminus F_y`$ by the earlier path. Then again $`z(E\setminus y)\ge1`$. In particular the [two odd cliques and fractional bridge](../bt-face/boundary.md#a-full-ordinary-separator-at-an-explicit-positive-margin) require a full unit bridge here.

## Charging the skipped edges

Fix $y$ and put $`a=\sum_{e\in y}(1-z_e)`$ and $`b=z(E\setminus y)`$. The forest bounds on the components of $y$ give $`h(y)\le |F_y|`$. Thus

```math
\begin{aligned}
1&\le h(E\setminus F_y)\\[0pt]
 &\le b+|F_y|-h(F_y)\\[0pt]
 &\le b+a+\sum_{e\in F_y}(z_e-h_e).
\end{aligned}
```

Just before $`e\in F_y`$ is scanned take the smaller $A_e$ of its two merging components in the **column** forest, breaking ties deterministically. The flow in constraint 4 crosses its cut. Every earlier edge across this cut lies outside $y$. Consequently

```math
z_e-h_e\le\sum_{\substack{j\lt e\\j\in\delta(A_e)}}h_j.
```

A vertex occurs on this smaller side at most $L$ times. At each occurrence its component at least doubles and never shrinks between occurrences. An edge has two endpoints, so the sum over all skips is at most $`2L b`$. This proves

```math
1\le a+(1+2L)b\le(1+2L)(a+b).
```

All choices after fixing $y$ were proof choices. For each $y$ the ordinary distance minus $t$ is an affine nonnegative function of the lift. Farkas writes it as a nonnegative combination of the displayed system's inequality slacks plus a nonnegative constant, modulo equations. Evaluating on the common lifts gives the claimed nonnegative rank bound with at most one extra factor. This is the forward slack comparison of [Hrubeš, 2020, Lemmas 3.3–3.4](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=12).

The loss above bounds the number of independent flows that may use a single absent edge. On actual integral inputs even the greedy comparison $`|F_x\setminus F_y|\le |x\mathbin{\triangle} y|`$ holds. Adding one edge introduces at most that edge into the greedy forest, displacing at most one old edge, since it connects two prefix components until the old scan first joins them. Deletion reverses this update. Summation along single changes proves the comparison. This entrywise fact alone does not give a small nonnegative factorization of the difference of the two sides.
