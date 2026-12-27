# A matching face and two Boolean predicates

FACE · `alg-dec27/bt-face` · [common faces](faces.md) · [fixed auxiliary dimension](auxiliary.md) · [tests and sources](checks.md)

**Decision.** The exponential cost of the perfect matching face cannot give a general Boolean lower bound by retaining its matching rows. For **any** predicate accepting every perfect matching, those rows against **all** rejecting columns have ordinary shifted nonnegative rank at most the number of edges, at every legal shift. Even a family of valid inequalities chosen after seeing a redesigned ordinary extension has this obstruction on a common choice of matching lifts. The oriented calculation on exactly the same Boolean pairs can have exponential rank at every fixed positive shift.

Use the complete graph on even $`n\ge6`$ vertices with edge set $E$, $`N=\binom n2`$ bits, cube $`B=[0,1]^E`$ and $`z(S)=\sum_{e\in S}z_e`$. Let $`S_v`$ denote the star at vertex $v$. Write $x$ for a yes row and $y$ for a no column. We transpose both matrix layouts of [Hrubeš, pp. 6 and 21](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=6), keeping the forward direction unchanged. For $`0\lt t\le1`$ the entries are

```math
M_t^+(x,y)=|x\setminus y|-t,\qquad
M_t(x,y)=M_t^+(x,y)+|y\setminus x|.
```

Here sets and incidence vectors are identified. Width counts nonnegative rank-one summands over the reals. A boxed separator with the corresponding margin $t$ and an extension of size $s$ gives width at most $s+1$ by Farkas applied to these rows of inequalities at shared lifts. Equations are free. A lower bound on unrestricted ordinary separation has to survive **all** positive shifts.

## A cheap separator at unit margin

Let $f$ test edge covers, accepting precisely graphs with no isolated vertices. A binary monotone circuit takes an OR of each star, then their AND, in $n(n-2)+n-1$ gates. The inequality $`z(E)\ge n/2`$ on the exact yes hull exposes precisely the perfect matching polytope $F$ at equality since the sum of the degrees is twice the number of edges. Thus the hull has extension complexity $`2^{\Omega(n)}`$ by [Rothvoß, Theorem 1](https://arxiv.org/pdf/1311.2369v4#page=3).

The $n$ inequalities $`z(S_v)\ge1`$ already separate, even as an upward polyhedron. After boxing, a rejecting graph misses a whole star. This gives unit oriented and ordinary margins. The exposed minimum now equals

```math
Q=\{z\ge0:z(S_v)=1\ \text{for every }v\}.
```

The upper bounds by one are automatic. Take two disjoint triangles with every edge at weight one half and pair off the other vertices at weight one. The resulting point belongs to $Q$ but misses an odd cut, so it is outside $F$. The average of all perfect matchings has every entry $1/(n-1)$ and is relatively interior to $Q$. Therefore $F$ cannot even be a different face of this separator. Such a face would also be a face of $Q$ containing its relative interior. The Boolean trace of the minimum still consists exactly of perfect matchings.

Pick a missing star $`S_{v(y)}`$ deterministically for every reject. Then

```math
M_t^+(x,y)
=\sum_v (x(S_v)-t)[v=v(y)]
+\sum_{e\in E}x_e[\,e\notin S_{v(y)},\ y_e=0\,].
```

Each term factors nonnegatively. Width is at most $n+N$ forward and $n+2N$ ordinary on the **full** predicate. Both are at least $N+1$ by ordinary rank. The yes rows affinely span space (take the complete graph and every one-edge deletion). Against the empty column and singletons, column differences are $`-x_e`$ forward or $`1-2x_e`$ ordinary. Together with $x(E)-t$ these span all affine forms since $`t\gt0`$ and $`t\ne N/2`$.

## Every ordinary separator can accommodate the relaxation

Let the predicate now be arbitrary subject to accepting all perfect matchings. Each reject $y$ has some star of integer weight $`k\ne1`$. For every $`z\in Q`$ the sum of absolute differences on that star is at least $`|k-1|\ge1`$. Hence **all** $Q$ lies inside the largest ordinary unit-margin body. In particular its slacks $d_y(z)-t$ are nonnegative there.

For an explicit factorization of width $N$ take the edge incidences of a matching as the left factor. On the chosen star let $a$ count the matching edges also in $y$. The star distance minus one is zero for $k=0$ and $k-2+2(1-a)$ for $`k\ge2`$. Outside it, sum the individual mismatches. Each complement $`1-x_e`$ is a sum of the other matching bits at either endpoint. The constant, including $1-t$, can use the sum of any star. Thus each column has nonnegative coefficients on the same $N$ features, for arbitrary choices of rejecting graphs.

**Extension to signed inequalities.** More generally, suppose a subset of yes rows satisfies $m$ inequalities with coefficients in $`\{-1,0,1\}`$ and integral right sides, and every no column violates at least one of them. Intersect them with $B$. Every point in this intersection has ordinary distance at least one to each no column by the violated inequality. Farkas gives width at most $m+2N+1$ on those rows for every shift. Any such inequalities used for the row restriction alone must therefore be priced before transferring a hard exact hull.

**Adaptive choice of inequalities.** Given any boxed ordinary separator $P$ at margin $t$, replace it by $`\mathrm{conv}(P\cup Q)`$. The margin does not decrease. If the lift of $P$ is $`Az+Cu\le b`$ with possible equations, use an output $z$ and witnesses $`w,\lambda,u`$ subject to

```math
0\le\lambda\le1,\qquad
w\ge0,\qquad w(S_v)=\lambda,\qquad
A(z-w)+Cu\le(1-\lambda)b .
```

Scale equations in the same way. At $`\lambda=1`$ the old block has only recession directions whose projected part is zero because $P$ is bounded. This proves the convex hull description even with unbounded lifts. It costs $N+2$ inequalities and $N+1$ additional variables. For a previously unboxed formulation, first add at most $2N$ box rows. This construction allows an increase in auxiliary dimension. The [perturbation result](auxiliary.md) preserves that dimension at a loss of margin.

For every $`z\in Q`$ use the simultaneous lifts $`w=z,\lambda=1,u=0`$. The restriction to these lifts of **any** affine slack valid on the new extension is affine and nonnegative on $Q$. By Farkas it equals a nonnegative combination of the $`z_e`$ plus a nonnegative constant on $Q$. Absorb the constant using one star. Therefore even a collection of inequalities using auxiliary coordinates, chosen after the redesign, has width at most $N$ on these matching lifts. The same conclusion applies to restrictions and nonnegative combinations. This suffices against a method requiring hardness on those inputs for every valid realization and lift choice. It makes no assertion for arbitrary choices of different witnesses.

## An oriented positive control

Let $g$ accept when every connected component has even order. This increasing full-cube predicate takes $`O(n^3)`$ ordinary binary gates by transitive closure followed by parity of each reachability row, including the diagonal. It is equivalent to containing an **odd factor**, a spanning subgraph with every degree odd. Necessity of even component sizes follows by summing degrees. For sufficiency in each even component choose a spanning tree and select parent edges from leaves upwards to make each nonroot degree odd. The root then has odd degree too. Thus all odd factors are accepted, all accepted graphs are covers and the same minimum face $F$ occurs.

The maximal rejects of $g$ are $`y_U=E\setminus\delta(U)`$ for odd vertex sets $U$, where $`\delta(U)`$ consists of the crossing edges. Indeed a reject misses the cut of one odd component. The two cliques on the shores of any odd cut are rejecting and adding any crossing edge makes them connected. The nontrivial two-clique masks with both shores of size at least three were **yes** inputs for the edge-cover predicate.

* Every boxed monotone separator for $g$ has some oriented margin $`t\gt0`$, hence satisfies $`z(\delta(U))\ge t`$ for all these cuts. Even a vanishing positive shift excludes the two-triangle point of $Q$.
* At oriented unit margin these rows force the entire yes hull. By the [standard join dominant, equation (1)](https://arxiv.org/pdf/1805.10325v1#page=4) with terminal set all vertices, nonnegative points hitting every odd cut to extent one are the odd-factor hull plus the nonnegative orthant. Inside the box every such point is a mean of supersets of odd factors, by increasing zero bits of the random witness to meet each marginal. More generally the largest boxed oriented body at $t$ is $`B\cap(t\,\mathrm{conv}(g^{-1}(1))+\mathbb R_{\ge0}^E)`$. For $`t\lt1`$ the [common-face test](faces.md) still removes the exact matching face.
* For a perfect matching $x$ the oriented entry against $`y_U`$ is $`|x\cap\delta(U)|-t`$. Repeating a column for complementary shores does not change nonnegative rank. This matrix has width $`2^{\Omega_t(n)}`$ for every **fixed** $`0\lt t\le1`$ by [Braun and Pokutta, pp. 9–11](https://arxiv.org/pdf/1403.6710v6#page=9) with perturbation $1-t$ and scale two, using Rothvoß at the endpoint. Indeed the unit-shift matrix needs only the $N$ nonnegativity rows added to obtain a full slack description of the perfect matching polytope, with degree equations free.

The ordinary entries on these pairs are

```math
|y_U|-n/2+2|x\cap\delta(U)|-t .
```

The reverse disagreements change the problem. The proof of width $N$ above even permits every other rejecting column. Dropping the reverse terms or subtracting a column constant need not preserve nonnegative rank. Fixed positive shifts do not settle the minimum over shifts for $g$ in the monotone model.

[Boundary and flow calculations](boundary.md) extend the ordinary obstruction to all odd factors against all rejects and to all yes inputs against maximal rejects. They also give an explicit ordinary margin for the full predicate. No claimed priority or general Boolean lower bound follows.
