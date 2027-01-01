# A guarantee for unchanged bodies from chains of faces

TUPLE · [pin](../../../../../../OBLIGATIONS.md) · [test (2)](../../../../TRANSFER.md#6-coordinated-recovery) · author argument, 1 January 2027.

Fix **any** nonempty real added polytope $Q$ of lift cost $a$ in the [direct model](../../../../../objective-mixtures/MODEL.md). Keep this very body, with all its true columns. For $`r=\lfloor n/12\rfloor\ge3`$, put

```math
 N=\binom{2r+2}2,\qquad
 L=\frac{N(N+1)}{2N+2(a+N)\log_2(N+1)}.
```

**There are at least $L$ rows and as many columns giving a diagonal submatrix with strictly positive diagonal, with the rows in one common winning region.** No perturbation of the body or factorization of the target is required. Any integer $`\ell\ge1`$ with $`2^\ell\le L`$ gives

```math
 \tau_m(Q)\le\lceil m/\ell\rceil                                             \qquad (4)
```

in the notation of [the matching construction](threshold.md). In particular for every fixed $`\delta\gt0`$ and $`a=O(n^{4-\delta})`$, this is $`O_\delta(1+m/\log n)`$. For $`m=\Theta(n)`$ the length has the same order as the obstruction on a chosen polynomial family. The budget exponents in the two results **need not overlap**. No upper bound of this order for every polynomial budget follows here.

## 1. An ordinary polytope fact

Let $P$ have dimension $`N-1\ge1`$ and an extension with $p$ inequalities. A collection of vertices $`x_1,\ldots,x_b`$ is shattered if every subcollection is its intersection with a face of $P$, allowing the empty and full faces. Let $b$ be the maximum size. Equivalently there are facets $`H_1,\ldots,H_b`$ with

```math
 x_i\in H_j\quad\Longleftrightarrow\quad i\ne j .
```

Indeed separate the omitted vertex by a containing facet of a face realizing all the others, and conversely intersect the corresponding facets. In the empty-face case any facet missing that vertex suffices. Let $G$ be the number of complete flags, meaning chains with one face of each rank from zero (empty) to $N$ (full). Then

```math
 2^{N(N+1)/2}\ \le\ (2^N G)^b,\qquad G\ \le\ (N+1)^p .                       \qquad (5)
```

This gives the claimed lower bound on $b$ with $p$ replacing $`a+N`$.

**Why every interval branches.** In any face interval $`[D,E]`$ of rank difference $s$, call the faces immediately above $D$ its atoms. Each member $F$ of the interval is the join of some atoms, with empty join $D$. These elementary facts also follow by passing to the face figure of $D$ in $E$. An interval of positive length is the face lattice of a polytope of dimension $`s-1`$. One construction for nonempty $D$ takes the cone of feasible directions at a relative interior point of $D$ within $E$, quotients by the directions of $D$ and slices at unit height by a functional strictly positive away from zero. The tight inequalities at the point give exactly the faces containing $D$. For the empty lower face use $E$ itself.

A minimal set of generating atoms $`A_1,\ldots,A_q`$ for $F$ has $`q\le b`$. Choose an original vertex in each $`A_j`$ outside $D$. It generates $`A_j`$ together with $D$. The join of all the other atoms with $D$ contains all the other chosen vertices and misses this one by minimality. Intersect such faces to shatter the chosen vertices in the **original** polytope. Thus with $v$ atoms the interval has at most $`(v+1)^b`$ members, by recording a list padded with blanks. This works even when the face figure has many vertices.

There are at least $`2^s`$ members. Induct from length zero. For positive length, the upper interval of one atom and the lower interval of a coatom missing it are disjoint and each has length $`s-1`$. At length one use the two endpoints. Consequently $`2^s\le(2v)^b`$ for $`s\ge1`$. This bound is uniform in the lower face already chosen. Partition all flags by their next atom and apply the bound successively for $`s=N,\ldots,1`$. Equivalently, at each stage multiply the lower bound on the number of continuations by $v$ and then take the $b$-th power. This proves the first inequality of (5).

**Why shared extensions still pay.** Pull every nonempty face back to its full inverse image in the extension. It is an exposed face there. Distinct faces have distinct preimages by surjectivity. Each preimage is determined by the subset of the $p$ inequalities tight everywhere on it. At a relative interior point all other inequalities have strict slack and impose no further affine equalities locally. This argument allows redundant inequalities, unbounded fibers and free equations. Along the $N$ nonempty faces of a flag a fixed inequality is tight on an initial segment of length between zero and $N$. Those $p$ lengths reconstruct the flag, proving the second inequality. Merely bounding the number of faces by $`2^p`$ would lose a factor of order $`N/\log N`$ in this argument.

## 2. An actual price for each facet

Fix $`r-2`$ filler labels. On the remaining $`2r+2`$ labels take one mask per pair, consisting of that pair and all fillers. Use their probability simplex $`\lambda\in\Delta_{N-1}`$. With $`s=t=0`$ and just the pair $i$ selected in the word, the expected word loss is exactly $`\lambda_i`$, since it counts pairs of hits. Let $`u_\lambda`$ be the physical mixture objective.

Pick any vertex $z$ of $Q$ whose closed winning region $P$ has full relative dimension $`N-1`$ on the simplex. Such a vertex exists since finitely many closed regions cover it. Every facet of $P$ is supported by some nontrivial inequality in the following description.

```math
 \lambda_i\ge0,\qquad \sum_i\lambda_i=1,\qquad
 u_\lambda(z)-u_\lambda(y)\ge0\quad (y\text{ a vertex of }Q).
```

In particular the inequalities tight everywhere because two readings are identical can be ignored. The slack of a coordinate inequality on $P$ is the actual entry for the corresponding word paired with $z$. For a comparison it is the actual entry for the zero word paired with $y$. This uses every tie exactly as given.

The region has an extension with at most $`p=a+N`$ inequalities. In a minimal extension of $Q$ impose dual feasibility for maximizing the reading at $`u_\lambda`$ with dual value $`u_\lambda(z)`$. The only additional inequalities beyond the simplex are nonnegativity of $a$ dual variables. Stationarity and equality of values are linear, including the constant term of an affine projection. The maximum is attained with finite value, so linear programming duality gives precisely $P$. This prices the shared lift once even if the displayed description is huge.

Apply (5). Choose the $b$ vertices of $P$ and for each corresponding facet the column just described. The resulting submatrix is diagonal with entries $`c_j\gt0`$. Moreover each chosen column is **affine throughout $P$**, since $z$ wins throughout. In general $P$ may be a very small part of the simplex. Its own vertices are legal mixtures, with no precision charge.

## 3. The separate maps

Index $`2^\ell`$ selected columns and their matching mixtures by $`B\subseteq[\ell]`$. At $A$ take the convex combination of those mixtures with $`B\cap A=\varnothing`$, with weights proportional to $`1/c_B`$. The empty subset is always present. The row rule uses only $A$ and the fixed menu, summing over **all** qualifying indices. At the queried subset $B$ return its fixed column. By affinity the entry is

```math
 \frac{\mathbf1_{A\cap B=\varnothing}}
      {\sum_{J:\,J\cap A=\varnothing}1/c_J}.
```

Thus every nonempty intersection vanishes and every disjoint pair pays the same positive amount within each row. The same construction realizes any nonnegative table on up to $b$ columns with no zero rows, up to positive row scaling. Reuse this one menu on blocks exactly as in [the sharpness proof](threshold.md#reuse-and-leading-constant) to get (4). If $`a=O(n^{4-\delta})`$, the bound on $L$ is $`\Omega(n^{\min(2,\delta)}/\log n)`$, so an admissible block length grows logarithmically.

Conversely if some unchanged $Q$ fails (4) for a given $`\ell`$, then

```math
 a\gt \frac{N(N+1)/2^{\ell+1}-N}{\log_2(N+1)}-N .
```

In particular a sequence requiring $`\tau_m(Q)=\omega(m/\log n)`$ at $`m=\Theta(n)`$ needs at least $`n^{4-o(1)}`$ inequalities. This applies to such a failure of recovery only. It supplies no unconditional lower bound of that size for the [program objective](../../../../../../OBLIGATIONS.md). The first missing step for the universal logarithmic block length at higher exponents is a stronger shattering bound or a test using different incidences. The [earlier obstruction](tuple.md) already rules out universally larger orders of block length.

## Comparison and limits

Here $b$ is the VC dimension of the family of faces on the vertices. [Chen, Eur, Yang and Zhang, v2, Corollary 5.18](https://arxiv.org/pdf/1909.02159v2#page=13) give a dimension upper bound and a lower bound one smaller than the rank in the presence of a simple vertex or simplex facet. On those cells their conclusion is stronger. In general, counting all faces by $`(v+1)^b`$ directly gives $`b\ge N/\log_2(v+1)`$ if $P$ has $v$ vertices, or the same bound with the number of facets by polarity. But a small extension may have a projection with many vertices and many facets. Inequality (5) uses all ranks, gives a bound in terms of the extension alone and needs neither incidence assumption. The conversion from those incidences to actual columns of one unchanged body is specific to the present model.

I searched the [same snapshots](checks.md#sources-and-priority) for induced matchings, slack matrices, shattering, complete flags and polytope face lattices, and checked the source above. The stale semantic index did not identify a direct predecessor for (5). The arXiv ID and arXiv DOI of `1909.02159` had one S2AG citation and no indexed references. The [journal DOI](https://doi.org/10.1016/j.aam.2020.102074) did not resolve there. I used the authors' final version on arXiv. These searches leave priority open.
