# A consequence for approximation by projections

Use the [finite labeling bound](cutoff.md#a-counting-bound-with-no-positive-margin-assumption) from the correction problem. Fix integers $a\ge1$, $C\ge2$. For every sufficiently large $p$ there is an unconditional polytope $K$ in $`\mathbb R^p`$ for which the best dilation at **every** linear extension budget $`2p\le s\le Cp^a`$ is exactly

```math
 \lambda_*=\frac{q}{D}\gt\frac{\sqrt p}{12a},
 \qquad D=6a,\qquad \sqrt p/2\lt q\le\sqrt p .
```

Unconditional means invariant under independent sign changes of the coordinates. Here a dilation $\lambda\ge1$ is feasible if some projected polyhedron $P$ with at most $s$ scalar inequalities has

```math
 K\subseteq P\subseteq z+\lambda K \qquad (z\in\mathbb R^p).
```

Real auxiliary variables, affine images and equations are free. Affine changes of coordinates of an approximant can be absorbed in its projection. Even with arbitrary translation $z$ the answer is the same. The body may depend on the polynomial budget. The proof is by existence and supplies no uniform membership procedure.

## Lower bound

Take the [polynomial graph vectors](cutoff.md#graphs-and-anchors) $v_i$ and the missed labeling $S$ of the counting argument, with the counting budget increased to $`w=2Cp^a`$. Thus **no** square matrix $H$ with $p+1+w$ columns gives the test

```math
 i\in S \quad\Longleftrightarrow\quad
 \exists u\in\mathbb R^w_{\ge0}:\ H(1,v_i,u)^\top=0 .
```

This uses the actual missed labeling in the proof, which rules out every such test. Define

```math
 K=\mathop{\mathrm{conv}}\left(\{\pm D e_j:1\le j\le p\}\ \cup\space
   \{\xi\odot v_i: i\in S,\ \xi\in\{-1,1\}^p\}\right)
```

where $\odot$ is coordinatewise multiplication. The axes ensure full dimension. Write $B_1$ for the unit ball of the coordinate sum norm $`\lVert x\rVert_1=\sum_j |x_j|`$. Then

```math
 D B_1\subseteq K\subseteq q B_1 .
```

For each $j\notin S$ the support of $K$ in direction $v_j$ is exactly $D$. Each selected graph meets that graph in at most $D$ positions, and changing coordinate signs cannot increase the inner product. An axis from the support of $v_j$ attains $D$.

If $`K\subseteq P\subseteq z+\lambda K`$, take $`Q=(P-P)/2`$. This uses two independent copies of the previous formulation, with their half-difference as output. It has at most $2s$ inequalities. Central symmetry gives $`K\subseteq Q\subseteq\lambda K`$. Indeed, for every $x\in K$ both $x$ and $-x$ belong to $P$, and $(K-K)/2=K$ by symmetry and convexity. For $\lambda D\lt q$ the trace of $Q$ on the test vectors is exactly $S$ since each omitted vector has self-evaluation $q$. Equivalently, the two points $\pm v_j$ cannot both lie in $z+\lambda K$ for an omitted index.

Any projection using at most $w$ inequalities has a test of the displayed kind. Introduce at most $w$ nonnegative slack variables and write the projection equations together with the slack equations. Eliminate **unrestricted** auxiliary variables by linear elimination, testing that the right side belongs to the image of their coefficient matrix. The remaining homogeneous equations on $(1,x,u)$ have a spanning subset of at most $p+1+w$ rows. Pad variables and rows by zeros as needed. This gives the forbidden $H$ for $Q$ and proves the lower bound.

## Equality and comparison

Take $P=q B_1$. This is the convex hull of $2p$ points, hence an affine image of the probability simplex with $2p$ nonnegativity constraints and one equation. The two containments above give the dilation $q/D$.

The matching worst-case order at budget $2p$ follows also from the [paired selection proof](transfer.md#upper-bounds). For any origin-symmetric convex body choose $`m=\lfloor4p/3\rfloor`$ vectors in it maximizing the Gram determinant in (5). Compactness gives an optimizer, and the same deletion proof bounds the coefficient sum in absolute value by $`2\sqrt p`$ for **every** point of the body. Use $u,v,-(u+v)/2$ per pair and both signs on a singleton, all in the body. The paired identity without the added constant puts the body in $`6\sqrt p`$ times the convex hull of these at most $2p$ points. That dilated hull gives the required projection. The approximating hull here need not be symmetric.

The following comparisons concern distinct ranges of the parameters.

* [Litvak, Rudelson and Tomczak-Jaegermann, v1, Theorem 1.1](https://arxiv.org/pdf/1209.6281v1#page=3) bound the distance from some centrally symmetric bodies to projections of sections of an $n$-dimensional simplex from below by a constant times $`\sqrt{p/\log(2n\log(2n)/p)}`$. Their estimate applies over a wide range of sizes. For $`n=p^a`$ with $a\gt1$ it yields order $`\sqrt{p/\log p}`$.
* [Rudelson, v2, Corollary 1.2](https://arxiv.org/pdf/1410.0092v2#page=3) gives unconditional bodies with a lower estimate proportional to $`(p/\log n)^{1/4}/\log(p/\log n)`$ in its nontrivial range, again including much larger sizes. Litvak et al. define distance with translations on [page 5](https://arxiv.org/pdf/1209.6281v1#page=5). Adding $u$ to their inclusion $`K-u\subseteq T(B-v)\subseteq\lambda(K-u)`$ gives the form here with $`z=(1-\lambda)u`$. Rudelson [page 2](https://arxiv.org/pdf/1410.0092v2#page=2) uses the linear convention for symmetric bodies. Our obstruction also applies with $z=0$.
* A section of an $n$-dimensional simplex has a description using at most $n+1$ inequalities with free equations. Our result applies when this is within the fixed polynomial budget and yields the square-root scale even for unconditional bodies. No improvement across the full range up to exponential size is asserted.
* [Barvinok, Theorem 1.1](https://arxiv.org/pdf/1204.0471v2#page=1) allows an arbitrarily small fixed multiple of $\sqrt p$ by increasing the polynomial degree. The same qualification applies to the [error bound](transfer.md#the-strict-shift-test). [Averkov, Kaibel and Weltge, v1, Theorem 1](https://arxiv.org/pdf/1605.08538v1#page=3) count separated families with prescribed Hausdorff gaps. The trace argument here uses strict separation at every smaller dilation, without fixing a numerical gap.

This consequence uses an established finite-set separation method on a family with small intersections. The exact dilation and its proof above are a candidate deduction. Independent review and priority are open.
