# A lift for the graph of a matroid rank function

For the [entire request and value hull](proof.md) of *any* directed unit vertex cut graph with $k$ deletable terminals, a value sparsifier with $n$ vertices and $a$ arcs gives a lift with $O(n+a)$ inequalities. Hence [Capello, Theorem 1](https://hexagonmath.org/pdf/2612.09890v1#page=1) gives $O(k^4)$ nonuniformly. This deduction does not require retaining any particular minimizer. The special family of Theorem 12 admits the stronger linear bound from [the explicit calculation](proof.md).

## A general comparison

Let $I$ be the independence polytope of a matroid on a ground set $E$ of size $d$ and rank function $r$. Write $x(S)=\sum_{i\in S}x_i$. Define $W_r$ as the convex hull of all $(\mathbf1_X,r(X))$ for $X\subseteq E$. Then

```math
W_r=\left\{(x,z):0\le x\le1,\quad h_I(x)\le z\le\max_{y\in I,\ y\le x}y(E)\right\}.
\qquad (7)
```

For necessity at a binary point, $h_I(\mathbf1_X)=r(X)$, and the indicator of a basis of $X$ witnesses the other inequality. Both conditions are convex, the upper one by using a shared auxiliary $y$.

For the lower endpoint take one uniform threshold in $[0,1]$ and include every coordinate above it. The mean indicator is $x$. The expected rank equals $h_I(x)$ by the matroid greedy formula. Explicitly, order by decreasing coordinate and greedily retain independent elements. At each prefix the retained set has its rank. Write the weights as a sum of prefix indicators with successive weight gaps as coefficients, ending at zero. This independent set attains the sum of gaps times prefix ranks, and no independent set exceeds it. Tied coordinates contribute no intervening gap.

For the upper endpoint take an optimal $y$. Express it as a distribution of independent sets $J$ with marginals $y$. Enlarge $J$ by adding absent elements with conditional probabilities $(x_i-y_i)/(1-y_i)$ when $y_i\lt1$, independently given $J$. A coordinate with $y_i=1$ needs no action. The new marginals are $x$ and the expected rank is at least $y(E)$ by inclusion of $J$. Necessity forces equality. These distributions prove convex containment only. The vertical segment between the two endpoints proves (7).

The face $z=x(E)$ projects to $I$. Conversely use one lift of $I$ for $y$, and LP duality on another copy for $h_I(x)\le z$. The latter uses one nonnegative multiplier per inequality, free multipliers for equations, stationarity equations and one objective bound. Strong duality applies because $I$ is nonempty and compact and every point has a preimage. In particular, for ordinary real lifts with free equations,

```math
\mathrm{xc}(I)\le\mathrm{xc}(W_r)\le2\mathrm{xc}(I)+3d+1.
```

## Applying it to the cut table

Take disjoint copies of the terminals as low and high coordinates. Append a private sink to each terminal by a single arc. Low starts are the original terminals, high starts the new sinks. Sets linkable by vertex-disjoint directed paths to distinct new sinks are independent in a gammoid, using length-zero paths as well. This is the standard gammoid theorem, or equivalently apply the common-source convention in the reversed graph.

Use low starts $A$ and high starts $C=Y\setminus B$. For their union $X$, the rank satisfies

```math
r(X)=\lvert C\rvert+\lambda(A,B).
```

All high starts can be included in a maximum linkage. For each missed one either add its trivial path or replace the path ending there by that trivial path. The remaining paths are precisely a maximum disjoint linkage from $A$ to $B$, by removing or appending the sink arcs. Vertex capacities include the endpoints. Directed Menger with shared endpoints follows here from unit vertex splitting and integral max flow, including a zero-step path for each common label. Thus (7) applies by the same affine recoding as (2).

The polytope $I$ has a standard flow lift. Split each vertex by a unit arc, add a common source with one unit arc to each possible start, connect each new sink to a common drain, and use the source-arc flows as marginals. Bound other arcs by one as well. Add a drain-to-source arc of capacity $k$. Integral circulation decomposition gives exactly the desired convex hull, ignoring cycles. This has $O(n+a)$ variables, inequalities and sparse entries. The dualized copy is equally sparse, with coefficient lengths $O(\log(2k))$. The bottom and top of a fiber in (7) can come from **different** distributions with the same coordinate means. No equality of the distributions is claimed.

**Consequence for the transfer test.** If a face of this table projected affinely onto the correlation polytope $C_j$, then [Kaibel and Weltge, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=2) would require $(3/2)^j\le O(k^4)$ under the sparsifier premise. The singles and products identify the upper triangle of their symmetric matrix. Face equations and projection are free. This rules out a polynomial-terminal direct face encoding under these hypotheses. A difference of supports and a price on extra internal observables escape that inference.

## All-real scalar cost

Write $F(w,t)=\max_X(w(X)+t r(X))$. We price both signs in one signed circuit using the [fixed-graph maximum flow bound](traces.md). An inequality count alone would not supply this circuit.

* For $t\le0$, use the order variables of [the separation lift](traces.md) on the original sparsifier. Add binary request indicators $x_i$ low and $x'_i$ high with $x_i\le l_i$ and $h_i\le x'_i$. These impose exactly the source and target restrictions, since high means absence from $B$. Maximize the membership score plus $t$ times $\sum_i x'_i+\sum_v(l_v-h_v)$. At every request a cheapest cut maximizes the cost term. All constraints are order bounds, so the same threshold argument and one maximum closure evaluation suffice.
* For $t\ge0$, first choose an independent subset of the request and then take all profitable remaining coordinates. This gives

```math
F(w,t)=\sum_i\max(w_i,0)+h_I(v),\qquad v_i=\max(0,t+\min(0,w_i)).
```

The positive part in $v$ is valid by heredity. Sort the $d=2k$ weights to obtain $s_1\ge\cdots\ge s_d\ge s_{d+1}=0$. For each gap $g_j=s_j-s_{j+1}$ put capacities $\min(g_j,\max(0,v_i-s_{j+1}))$ on the start arcs of the linkage network. Give the other arcs capacity $g_j$, without the circulation return arc. At positive gaps the start capacities are exactly $g_j$ on the corresponding prefix and zero elsewhere. Thus the flow value equals $g_j$ times prefix rank by scaling. At zero gaps it vanishes automatically. Summing these values gives $h_I(v)$ by the same greedy formula. The graph uses no sorting permutation as a discrete output.
* Add the two evaluations at $\min(t,0)$ and $\max(t,0)$ and subtract $\sum_i\max(w_i,0)$ once. This identity avoids branching at zero. Conversion to the original prices is the affine score conversion after (5).

With [Hertrich and Sering, Theorem 2](https://arxiv.org/pdf/2102.06635v5) this uses $O(k n^2(n+a)^2)$ binary maxima and wires, at most $O(k^{13})$ given the quadratic vertex count. All $2k$ flow copies are paid separately and can run in parallel at $O(k^{12})$ depth including preparation and summation. Sparse coefficient and index encoding takes $O(k^{13}\log(2k))$ bits. The real gate count assumes the selected graph is supplied. The topology is fixed before prices and the formulas give the exact value at ties, hence the support of the same polytope for every direction. They do not output witnesses. The exponent is an upper bound for the comparison, with no claim of optimality.

[rank.py](rank.py) uses [traces.py](traces.py) to enumerate separations on $24$ small digraphs. It compares the two-sign formula against all table entries on $2{,}592$ signed inputs and checks (6) on $1{,}536$ requests with secondary scores. It uses ranks from enumeration, testing the scaled prefix choices and formulas, without implementing the external flow network. Run `python3 -B` on the file directly. Equation (7) and the reductions are hand proofs. The greedy identity, gammoids, network integrality, min-cut duality and LP duality are established background. Priority for the combined comparison is open.
