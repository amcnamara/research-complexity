# A joint rank charge for interleaved products

TIMING · `rep-dec25/cr-multiply` · 26 December 2026 UTC · [witness](../../../../../../OBLIGATIONS.md) · candidate

The [product construction](block.md) uses separate block subtrees. What can an arbitrary interleaving save? For the graphs of [the rank-three comparison](../cr-rank-three/gap.md#a-hard-cut-at-every-scale) at `b27044fea40b3f781ea15dd55e58df982d42d57f`, the linear rank charges for individual blocks **add on every cut**, up to an absolute constant. Restriction to each block separately would only give their maximum.

Consider any finite real vector with squared length equal to the product of $k$ copies of $`G=g(LD)`$, where $`g(t)=1+8t(t-1)`$. Fix any partition of the bits and choose either side for the rows. Let $r$ be the joint rank of the vector across this cut, with the exterior assignment and output index together as column. For block $j$, write $`c_j`$ for the smaller of its two core counts on the cut. Then

```math
r=\Omega\left(\sum_{j=1}^k c_j\right).
```

There is no assumption on how the amplitudes were found or combined. In particular the vector need not factor across blocks.

## A Cartesian grid of rows

Keep the $s$ blocks with positive $`c_j`$ and set all others to all zeros. Those contribute one. For $`s=0`$ the claim is immediate. In each retained block, [the crossing matching and paired assignments](../cr-rank-three/distance.md#an-integer-distance-matrix-on-every-tree) give a row and column submatrix

```math
M_j(t,z)=g(t-z),\qquad t,z\in T_j,\qquad
|T_j|\ge 2^{c_j/256},\quad T_j\subseteq L\mathbb Z .
```

Here is the count. The larger color class on the smaller side by core count contains at least $`c_j/2`$ vertices. If its size $a$ is at most $`h/2`$, expansion gives at least $`3a/2-(c_j-a)\ge c_j/4`$ neighbors across the cut. Otherwise use $`h/2`$ of its vertices and obtain at least $`3h/4-(c_j-a)\ge h/4`$ such neighbors. A maximal matching has at least $`c_j/256`$ pairs by degree 64. Assign a common bit to each selected pair, other cores zero, both private bits zero on a selected edge, and each private bit elsewhere equal to the opposite core. Each digit cancels on the diagonal. Row partial sums of $`LD`$ are distinct since a differing selected pair changes its digit, and even digit differences of magnitude four cannot cancel the highest differing position in base eight. These partial sums form $`T_j`$.

The simultaneous restriction is the Kronecker product of the matrices $`M_j`$. Each contains an invertible two by two principal minor, since the diagonal is one and both off-diagonal entries exceed one for spacing $`L\ge2`$. Thus the product has ordinary rank at least $`2^s`$. By factoring the restricted amplitude matrix at rank at most $r$, there are real vectors $`a_{\mathbf t}\in\mathbb R^r`$ for the row tuples and linear maps $`B_{\mathbf z}`$ for the column tuples such that

```math
\|B_{\mathbf z} a_{\mathbf t}\|^2=\prod_j g(t_j-z_j).
```

The left side is linear in the $`r^2`$ entries of $`a_{\mathbf t}a_{\mathbf t}^\top`$. Hence $`2^s\le r^2`$ and in particular $`s\le2r`$.

## Vary one column at a time

Fix baseline columns $`z_j^0\in T_j`$. Write $`B_{j,z}`$ for the map when only coordinate $j$ is changed from baseline to $z$. In variables $`a\in\mathbb R^r`$ and $`u,w\in\mathbb R^s`$ impose all the equations

```math
\|B_{j,z}a\|^2=(1+w_j^2)g(u_j-z),
\qquad j=1,\ldots,s,\quad z\in T_j . \qquad (1)
```

One common lift realizes the whole grid. At row $`\mathbf t`$ use $`a=a_{\mathbf t}`$, $`u=\mathbf t`$ and choose

```math
w_j^2=\prod_{\ell\ne j} g(t_\ell-z_\ell^0)-1\ge0 .
```

Allowing this scale separately for each block keeps the degree of (1) at four for every $s$. Its strict positivity even away from the samples is essential. On the entire real solution set, $`u_j=z+1/2`$ is impossible by the equation for $`(j,z)`$. Two distinct lifted tuples thus lie in different connected components. In a coordinate where they differ the projection of a connecting component would include the smaller value plus one half.

By [Milnor, Theorem 2](https://www.math.uchicago.edu/~shmuel/QuantCourse%20/Milnor%2C%20betti%20numbers%20of%20real%20varieties.pdf#page=1), with degree four in $`r+2s`$ variables, the component count obeys

```math
2^{(\sum_j c_j)/256}
\le\prod_j |T_j|
\le 4\cdot 7^{r+2s-1}
\le 7^{5r}.
```

This proves the claim. It is the simultaneous choice of the row vector and the separate positive scales that permit a single component count independent of the number of output coordinates.

## Every tree and the control

Sum the bound over the edges of any binary variable tree. For each block $j$ separately root the undirected tree at a centroid for that block's $`2h`$ marked core leaves. Each edge now has $`c_j`$ marked descendants, even if this count is zero. Their summed counts equal the sum of depths of these marks, at least $`2h\log_3(2h)`$ by the ternary prefix inequality. We may use a different centroid for each summation because the smaller count is independent of orientation. Thus for the original directed tree

```math
\sum_e r_e=\Omega(kn\log n) .
```

Some edge has $`r_e=\Omega(n)`$ by balancing just one block's marks. Under [explicit memoized self-products](../cr-scope/scope.md#edges-and-sharing) at `53fe687748feab72029df70c98ab5ecc5ab58c3d`, the sum lower bound also charges compiled edges. For each nonroot scope the reachable amplitude gates of that scope span its joint columns by expanding sums and stopping at that scope. Gates at distinct scopes are disjoint, and every such gate has a reachable diagonal pair in the unsimplified multiplication. Even one common cache needs at least one incoming use per distinct nonroot pair.

For comparison take $`P_0=1+8(LD)^2`$ in each block. Its product has the same ordinary ranks on **all** partitions as the product of the $G$ tables, by [the single-block comparison](../cr-rank-three/gap.md#a-hard-cut-at-every-scale) and multiplicativity of real matrix rank on Kronecker products. The control has a tree with all joint ranks at most two. Within each block compute one and the local partial sum of $`LD`$ at every node. At each block root use the two components of $`1+\mathrm i\sqrt8\,LD`$, then combine by complex multiplication on the outer tree. Inside a block every column is affine in its partial sum. At an outer edge the two complex components span the columns over the reals. There are constantly many gates of bounded fan-in at each scope, hence constantly many compatible pairs per scope and $`O(kn)`$ edges even after compiling the two squares. The resulting difference in total cost persists under tree redesign for $G$. It is polynomial and does not exclude the affirmative simulation.

## Checks

[Lean](Ranks.lean) proves positivity of the factor in the sign argument, component separation and injectivity for a grid with any number of coordinates under the sign and spacing premises. All three axiom reports at trust zero list `propext`, `Classical.choice` and `Quot.sound`. The component upper bound is external. The rank factorization, polynomial system, matching, tree sum and circuit costs are hand arguments.

[Python](ranks.py) tests three copies of the small graph in [the block test](block.py) for 67 choices of the cut. It checks 67 invertible eight by eight minors by rational elimination, 1,632 row tuples and 15,872 column equations and forbidden values using the exact squared scale. This tests the lifted right sides against the product values. It does not search for optimal vectors or estimate real component counts. Independent verification and priority remain open.

```sh
python3 -B "$T/ranks.py"
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$T/Ranks.lean")
node graph/github_math.cjs "$T/ranks.md"
```
