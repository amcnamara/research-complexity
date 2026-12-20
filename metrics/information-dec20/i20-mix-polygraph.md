# Polynomial mixture cost on prescribed graphs

MIX · i20-mix-polygraph · Start `61285a5ec` · Hand proof with partial formal checks.

## Results

A fixed strictly positive dependent sign-pair law $p$ is repeated independently at $n$ vertices of a prescribed graph $F$. A single label selects the law of all visible signs before sampling. Components $Q$ have arbitrary unary fields and arbitrary quadratic terms between signs at adjacent vertices, with no within-pair terms or other hidden variables. Sampling randomness is free. All labels use the same graph. Use natural logs and a fixed global TV tolerance $`0\lt\epsilon\lt1`$. Write $`M(F)`$ for the least label count, $`\omega(F)`$ for clique number, and

```math
 L(F)=\min\{\log\det(I+G):G\succeq0,\ G_{ii}=1,\ G_{ij}=0\space
 \ \text{on distinct nonedges}\}.
```

* $`\log M(F)\le C_{p,\epsilon}(1+L(F))`$. Thus $`L(F)=O(\log n)`$ suffices for polynomial count.
* For $`n/\omega(F)\to\infty`$ we have, uniformly over all strengths,

```math
 \frac{\inf_Q[-\log\mathcal A(p^{\otimes n},Q)]}{\log(n/\omega(F))}
 \longrightarrow\infty . \qquad (1)
```

Here $`\mathcal A`$ is affinity, the sum of square roots of products of corresponding probabilities. Consequently if for some fixed $`\delta\gt0`$ the clique number is at most $`n^{1-\delta}`$, the required count is superpolynomial. More generally, for polynomial count every induced set of size $m$ must have clique number at least $`m/n^{o(1)}`$, uniformly. Indeed condition on the exterior to retain at least the original component affinity, and use (1) on any violating subsequence.

* A weighted clique partition cannot replace $`L(F)`$ in a polynomial criterion. We give graph sequences mixing different scales where every partition costs more than logarithmic but $`L(F)`$ and $`\log M(F)`$ are both logarithmic.

These results do not show that $`L(F)=O(\log n)`$ is necessary in general. The [sublinear criterion](i20-mix-gram-full.md) at `942dfa98f`, checked at [`cf6ba9129`](i20-check-completion.md), and [its capped form](i20-mix-cappedgraph.md), checked at [`f7febcdde`](i20-check-cappedgraph.md), leave this quantitative question open.

## Sufficiency at determinant cost

Use [SYNTH's field](i20-synth-gram.md) at `3230bd9e5` with a minimizing unit Gram $G$. Conditional on a word of pairs $`(x_i,y_i)`$ take a standard-covariance Gaussian with mean $Bs$, where $`B^\mathsf T B=G`$ and $`s_i=\sqrt{|J|}(x_i+\mathrm{sign}(J)y_i)`$ for the nonzero coefficient $J$ of $xy$ in $`\log p`$. Given this field the word has an allowed component law $`Q_z`$, since completing squares cancels all matched terms. The Gaussian entropy bound gives

```math
 I(X;Z)\le\tfrac12\log\det(I+\mathrm{Var}(s_1)G)\le C_p L(F).
```

Here $X$ is the whole word and $Z$ the field. We use average information instead of a pointwise likelihood envelope. For information density $`Y=\log(Q_Z(X)/P(X))`$ with $`P=p^{\otimes n}`$, we have $`\mathbb E e^{-Y}=1`$, hence $`\mathbb E Y_+\le I(X;Z)+1`$. Truncate the ratios to zero above $`e^b`$ where $`b=4(I(X;Z)+1)/\epsilon`$. Lost joint mass is at most $`\epsilon/4`$. For each fixed word, truncated ratios at independent marginal field samples have mean at most one and second moment at most $`e^b`$. For $M$ samples, integrating their mean absolute deviation against $P$ costs at most $`\sqrt{e^b/M}`$. Restoring the tail and its expectation costs at most $`\epsilon/2`$ in expected absolute deviation. Take $`M=\lceil4e^b/\epsilon^2\rceil`$ to get some finite mixture within tolerance, proving the bound.

## A section with uniformly small information at each vertex

Assume (1) fails along a subsequence. Put $`r=n/\omega(F)\to\infty`$. Approximate any components in the closure by positive ones, losing at most a factor two in affinity. Take $`\nu`$ proportional to $`\sqrt{PQ}`$. Its divergences to the two parents sum to $`O(\log r)`$. In a section with $m$ remaining pairs write $`u,q`$ for the conditional laws under $`\nu,Q`$. Consider the potential from [CHECK's induction](i20-check-strength.md) at `757dd72ae`,

```math
 \Phi=D(u\Vert p^{\otimes m})+D(u\Vert q)+\sum_i H(u_i)-H(u).
```

Here $`u_i`$ are the individual pair laws. The initial potential is at most $`C\log r`$ since total correlation is at most divergence to the product. On revealing vertex $j$ under $u$ the expected drop is at least

```math
 d_j=D(u_j\Vert p)+\sum_{i\ne j}I_u(X_i;X_j).
```

In fact the additional term is $`D(u_j\Vert q_j)`$ by the chain rule. Fix $`K\gt4C+4`$. Whenever some $`d_j\gt K/m`$ choose such a vertex and a positive conditional outcome achieving at least the expected drop. The process stops with $`m\ge n/\sqrt r`$ for large $r$, since deleting past that size would cost at least $`(K/2)\log r-O(K)`$ by the harmonic sum. Hence $`\omega(F)=o(m)`$, $`\Phi=o(m)`$, and all $`d_j\le K/m`$.

Write $`\mu`$ for the vector of sign means under $u$ and $`\Sigma=D+E`$ for the covariance, with $D$ its block diagonal part. By Pinsker every pair law is uniformly close to $p$, so $`D\succeq c I`$ for a fixed $`c\gt0`$. Each covariance of signs in distinct pairs is at most $`\sqrt{2I_u(X_i;X_j)}`$ in magnitude. Thus

```math
 \|E\|_F=O(1),\qquad\space
 \max_i\|E_{i,*}\|_2=O(m^{-1/2}). \qquad (2)
```

The latter refers to individual scalar rows. Denote the symmetric matrix of remaining log coefficients by $A$ in the convention $`w^\mathsf T A w/2`$, with $w$ the vector of signs. It has zero blocks on the diagonal and on distinct nonedges.

For every trial law $v$ with the same sign means and covariance $`\Gamma`$, the gain in entropy plus expected log $q$ cannot exceed $`D(u\Vert q)`$, so

```math
 H(v)-H(u)+\tfrac12\mathrm{tr}(A(\Gamma-\Sigma))\le o(m). \qquad (3)
```

Pass to a subsequence where either the nuclear norm $`\|A\|_*`$ is $`O(m)`$ or $`\|A\|_*/m\to\infty`$. The first argument actually works for Frobenius norm $`O(m)`$.

## Bounded score norm per vertex

Suppose $`\|A\|_F\le C_1m`$. We modify the [small-mode argument for fixed caps](i20-mix-polynomial.md#grouping-by-the-small-eigenvectors) at `381c41ef3`, [independently checked](i20-check-polynomial.md) at `3f2bfc436`. Here there is no bound on individual coefficients. We pair vertices on **nonedges** and realize their joint updates as single sites.

Write $`\xi=\mathrm{sign}(J)`$. Choose small fixed $`t\gt0`$ with $`4t\le c`$. On every matched vertex change its table to $`u_i(x,y)-\xi t xy/4`$. The sign means stay fixed and its covariance changes by the matrix $`\Delta`$ with zero diagonal and both off-diagonals $`-\xi t`$. The entropy derivative at $p$ is $`|J|`$, so each change gains at least $`|J|t/2`$ for small $t$ and large $m$. All tables have a uniform positive floor.

Fix $`0\lt\lambda\lt1`$ so small that $`\lambda C_1\|E\|_F\le |J|t/16`$ uniformly. Let $U$ have orthonormal columns spanning eigenvectors of $`\Sigma`$ with eigenvalues below $`c/2`$. There are $`O(1)`$ columns since $`\|Ez\|\ge c/2`$ for each such unit eigenvector and (2) bounds the squared sum. Their entries are $`O(m^{-1/2})`$ by the equation $`(D_i-\gamma I)z_i=-(Ez)_i`$ on each pair for eigenvalue $`\gamma\lt c/2`$ and (2).

The block rows of $`\sqrt m\,U`$ therefore lie in a bounded set in fixed dimension. Partition them into boundedly many cells of diameter at most $`\eta`$, with $`8t\eta\le\lambda c`$. Within each cell greedily match disjoint pairs of nonadjacent vertices until the unmatched vertices form a clique. Thus only $`o(m)`$ stay unmatched. With no columns use one cell. Form $`F_0`$ block diagonal with $`\Delta`$ on matched vertices only, and $`F_1`$ with $`-\Delta`$ between matched partners only. Then $`F_*=F_0+F_1`$ has norm at most $2t$ and kills vectors constant within each match. Replacing the grouped rows in $U$ by representatives divided by $`\sqrt m`$ changes it by at most $`\eta`$ in Frobenius norm. Hence $`\|F_*U\|\le 2t\eta=e`$.

For any vector of projected lengths $`x,y`$ in the column space of $U$ and its orthogonal complement, the quadratic form of $`\Sigma+F_*`$ is at least $`(c/2-2t)y^2-e(x^2+2xy)\ge-2e(x^2+y^2)`$. As $`D+F_0\succeq(c/2)I`$, this proves

```math
 S=(1-\lambda)(\Sigma+F_*)+\lambda(D+F_0)\succeq0 .
```

Each matched pair of vertices is now a single site of four signs. Use the product of its two changed pair tables plus

```math
 2^{-4}\sum_{a,b=1}^2 R_{ab} w_{ia}w_{jb},\qquad\space
 R=(1-\lambda)(E_{ij}-\Delta).
```

This realizes its desired joint covariance block in $S$ by sign orthogonality, with unchanged marginals. It has a uniform floor for small enough $t$, since $`E_{ij}=O(m^{-1/2})`$. The entropy loss relative to the two changed tables is the divergence to their product, at most $`O(t^2)+O(1/m)`$ by the floor and the quadratic divergence bound. Use original tables at unmatched sites. Taking $t$ small before $`\lambda`$ and the partition leaves total entropy gain at least $`|J|tm/4`$ over $`H(u)`$ by subadditivity.

Across these merged sites, $S$ has bounded off-site Frobenius norm and uniformly vanishing maximum off-site row norm by (2). Apply [the Frobenius refresh calculation](i20-mix-featurecap.md#turning-the-matrix-into-a-law) in `125367664` with the two or four physical signs and the displayed full-site tables. Its inputs hold because alphabet and dimension are bounded, the site covariances are bounded below by the floor, and $S$ is positive with these diagonal blocks. It gives the prescribed site laws with additional entropy loss $`o(m)`$ and covariance error $`o(1)`$ in Frobenius norm. Thus the score error is $`o(m)`$. The matrices $`F_0,F_1`$ cost exactly zero in score because all their blocks are forbidden. Damping the remaining old covariances costs at most $`\lambda C_1m\|E\|_F/2`$. The resulting trial contradicts (3).


## Unbounded nuclear norm per vertex

Write $`b=\|A\|_*`$, $`K_0=A/b`$ and suppose $`b/m\to\infty`$. Entropies lie between zero and $`m\log4`$. By (3), every trial with means $`\mu`$ satisfies

```math
 \mathrm{tr}(K_0\Gamma)\le\mathrm{tr}(K_0\Sigma)+o(1)
 =\mathrm{tr}(K_0 E)+o(1)=O(1).\qquad (4)
```

We need the [signed covariance test](i20-mix-gram.md#small-signed-tests-of-all-scalar-entries) at `cf52d0f8f`, checked at [`cf6ba9129`](i20-check-completion.md). Write $`B=I-\Pi`$ for any orthogonal projection complement with $`\max_i \Pi_{ii}=o(1)`$. For a symmetric contraction $R$ with zero pair blocks on the diagonal and small fixed $`s\gt0`$, we can test (4) with

```math
 \|\Gamma-B(D+sR)B\|_{\rm op}\le C_2s^2+o(1). \qquad (5)
```

Indeed clip a centered Gaussian of covariance $`s B(I+R)B`$ to a small fixed coordinate interval symmetric about zero. The clipped shift $V$ remains centered with operator covariance error $`O(s^2)`$ by the Gaussian rotation estimate in the linked proof. Add $`(xV_{i1}+yV_{i2})/4`$ to the table $`u_i(x,y)`$, keeping a uniform floor. The resulting diagonal covariance blocks $`D_V`$ have expectation $`D-sI+O(s^2)+o(1)`$ since their raw second moments average to the old ones and each diagonal block of $`B(I+R)B`$ is $`I+o(1)`$. Conditional on $V$, use [SYNTH (1)](i20-synth-round.md) at `f033a1203` with the whitened target $`D_V^{-1/2} B D_V B D_V^{-1/2}`$. Its norm is bounded and its row differences from identity tend to zero uniformly, by bounded local inverses and the vanishing row lengths of $`\Pi`$. This realizes the shifted tables exactly with covariance $`B D_V B+o(1)`$ in operator norm. Averaging and adding the covariance of $V$ gives (5). No entropy control is needed here.

Write $`\mathcal O`$ for erasure of the diagonal pair blocks. First take $`\Pi=0`$ and $`R=\mathcal O(\mathrm{sign}(K_0))/2`$, using the spectral sign. This is a contraction since taking diagonal blocks is contractive. As $`K_0=\mathcal O(K_0)`$, $`\mathrm{tr}(K_0 R)=1/2`$. Equations (4) and (5) give

```math
 \mathrm{tr}(K_0 E)\ge s/2-C_2s^2-o(1)\ge c_0\gt0
```

for one sufficiently small fixed $s$.

Delete pairs with any scalar row of $`K_0`$ longer than $`m^{-1/4}`$. There are $`O(\sqrt m)`$ since $`\|K_0\|_F\le1`$. Use the same symbols for principal restrictions, retaining the original $m$ in estimates. By (2) the lost part of $E$ has vanishing Frobenius norm, so $`\mathrm{tr}(K_0 E)\ge c_0/2`$. The nuclear norm stays at most one. Equation (4) still holds by extending trials with independent original pair tables at deleted vertices.

The largest eigenvalue of $`K_0`$ is $`o(1)`$. Otherwise a unit eigenvector $v$ of eigenvalue bounded below by a positive constant has all entries $`O(m^{-1/4})`$ by the row bound. Use independent signs given a common fair choice of means $`\mu\pm m^{1/8}v`$, feasible by the floor. Its trial score in (4) is $`m^{1/4} v^\mathsf T K_0 v`$, a contradiction.

Take $`\Pi`$ projecting onto eigenvalues below $`-m^{-1/8}`$. Its maximum diagonal is $`O(m^{-1/4})`$ by squaring the row bound and dividing by the squared threshold. Write

```math
 K_0=L-H,\quad L=B K_0 B,\quad H=-\Pi K_0\Pi\succeq0,\quad W=\mathcal O(L).
```

Then $`\|L\|_{\rm op}=o(1)`$ and $`\|L\|_*\le1`$, so $`\|L\|_F=o(1)`$. Thus $`\mathrm{tr}(K_0\Sigma)=\mathrm{tr}(LD)-\mathrm{tr}(H\Sigma)+o(1)`$. Test (5) with $`R=\mathcal O(\mathrm{sign}(W))/2`$. The trial trace is at least $`\mathrm{tr}(LD)+s\|W\|_*/2-C_2s^2-o(1)`$. Hence

```math
 s\|W\|_*/2+\mathrm{tr}(H\Sigma)\le C_2s^2+o(1).
```

Both terms are nonnegative. Sending $m$ to infinity then $s$ to zero shows $`\|W\|_*=o(1)`$ and $`\mathrm{tr}(H\Sigma)=o(1)`$. Meanwhile $`\mathrm{tr}(H)`$ stays bounded away from zero since $`\mathrm{tr}(K_0 E)=-\mathrm{tr}(HE)+o(1)`$ and $`\|E\|_{\rm op}=O(1)`$.

Let $`P_0`$ be the projection onto eigenvalues of $`\Sigma`$ below $`c/2`$. As in the bounded branch it has bounded rank and diagonal $`O(1/m)`$ by (2). Set $`Z=P_0 H P_0`$. Since $`\mathrm{tr}((I-P_0)H)\le2\mathrm{tr}(H\Sigma)/c=o(1)`$, we have $`\|Z-H\|_*=o(1)`$ by factoring through $`H^{1/2}`$ and applying Frobenius Cauchy–Schwarz to the two discarded terms. Thus $Z$ is a positive Gram of bounded rank with trace bounded below and diagonal entries $`O(1/m)`$. On distinct pairs,

```math
 (K_0)_{ia,jb}=-Z_{ia,jb}+R'_{ia,jb},\qquad
 R'=W+Z-H,\qquad \|R'\|_*=o(1).
```

For some fixed $`h\gt0`$, a positive fraction of vertices each have a coordinate with diagonal of $Z$ at least $`h/m`$. Choose one such coordinate per vertex. Discard those where the diagonal of the matrix absolute value $`|R'|`$ exceeds $`h/(4m)`$, losing $`o(m)`$ vertices. By spectral Cauchy–Schwarz every remaining entry of $`R'`$ among the chosen coordinates has magnitude at most $`h/(4m)`$. Their Gram vectors for $mZ$ have bounded lengths in bounded dimension. Cover them by boundedly many cells of diameter at most $`\sqrt h`$. Within each cell their inner products are at least $`h/2`$, hence all distinct vertices there have a nonzero cross coefficient. This gives a clique of size $`\Omega(m)`$, contradicting the stopping condition. This completes (1).

## Conditioning, graph tests and a partition obstruction

If the mixture is within tolerance, its affinity is at least its overlap $`1-\epsilon`$ and at most $`\sqrt M`$ times the maximum component affinity, by subadditivity of the square root and Cauchy–Schwarz. For a single component, decomposition by exterior values gives an average of section affinities with nonnegative weights summing to at most one. Thus some positive section retains at least the original affinity. Its conditional graph is induced and the new fields are unrestricted. This proves the stated mixture consequences.

For instance, some graphs have both clique number and independence number at most $`4\log_2 n`$. Indeed on independent fair edges the expected number of cliques or independent sets of size $`k=\lceil4\log_2 n\rceil`$ is at most $`2 n^k 2^{-k(k-1)/2}=o(1)`$. The independent set alone gives at most a logarithmic test on this family. Equation (1) rules out any polynomial count.

For any induced set $U$, let $C$ run over the connected components of $`F[U]`$. Then

```math
 -\log\mathcal A(P,Q)\ge c_p\sum_C\log(1+|C|),\qquad
 L(F)\ge\sum_C\log(1+|C|).
```

For the former, condition as above, multiply affinities across components and apply [the uncapped case of (2)](i20-mix-strength.md) at `0b69a5f69` checked at [`757dd72ae`](i20-check-strength.md). For the latter use principal interlacing and determinant at least one plus trace for identity plus a positive matrix. Conversely every partition into cliques of sizes $`t_i`$ gives $`L(F)\le\sum_i\log(1+t_i)`$ by all-ones blocks. This prices disjoint unions of cliques up to constants in log count.

But cheap partitions need not exist at polynomial count. Take an $m$-vertex graph with clique number at most 17 admitting a unit Gram in dimension $`d=\lceil C m^\alpha\rceil`$, $`\alpha=\log 4/\log 4.01\lt1`$. Use the [24-direction tensor argument](i20-synth-gram.md#bounded-cliques-beyond-the-partition-construction) at `3230bd9e5`. This is a finite-parameter version of the phenomenon in [Alon and Szegedy, Theorem 1.1](https://web.math.princeton.edu/~nalon/PDFS/orthog1.pdf#page=2). Append $d$ isolated vertices and replace each vertex by a clique of $m$ copies, making every base edge complete between its two clouds. Append a disjoint clique of size $`(m+1)^d`$. Now $`\log n=\Theta(d\log m)`$.

Use repeated Gram columns, $d$ new orthogonal directions and one more for the final clique. The pre-filler part has rank at most $2d$ and trace $`m(m+d)`$, so its determinant price is $`O(d\log m)`$. The last clique adds $`O(d\log m)`$. The $d$ isolated clouds force matching lower bounds by the induced test. Hence both $`\log M`$ and $L$ are $`\Theta(\log n)`$. But the original $`m^2`$ vertices have clique number at most $17m$, so every clique partition costs at least $`(m/17)\log(1+17m)`$ on them alone by monotonicity of $`\log(1+x)/x`$. The ratio to $`\log n`$ diverges.

## Scope and checks

[SYNTH's approximate zeros](i20-synth-leakage.md) at `592e3f24a` provide a different sufficient condition using squared mass on forbidden entries and an absolute operator bound. An unbounded gap between its cost and the minimum exact determinant cost could matter for the converse. None of the examples above gives such a gap.

The [Python controls](i20-mix-polygraph.py) run with `python3.13 -B` and NumPy on 48 merged-site updates with both signs of dependence and skew cross blocks. They check the joint table, entropy gain, covariance, positivity after damping and score change. Another 36 cases use one to three disjoint balanced clouds with signed first-coordinate modes to check trace normalization, null projection, residual nuclear norm and clique extraction. These are finite algebra tests, with no search over mixture labels.

The [Lean checks](i20-mix-polygraph.lean) cover summation of the potential charges, the scalar spectral inequality and the nonzero coefficient from the packing step. They pass Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero with only standard axioms. The covariance constructions, limiting comparisons and graph implications remain hand arguments. Independent verification of this note and priority are open.
