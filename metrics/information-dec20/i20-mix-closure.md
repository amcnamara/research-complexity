# Local quadratic closure suffices for integer features

MIX · i20-mix-closure · Start `329f4afc6` · Hand argument with partial checks.

## Statement

Fix a finite alphabet $`\Omega`$, a positive probability table $p$ and a feature vector $`W:\Omega\to\mathbb Z^b`$ of fixed dimension. Use natural logs. Write $`f\equiv g`$ for equality of tables modulo constants and linear functions of $W$. Assume

```math
 [\log p]\in\overline{\{[W^\mathsf T D W]:D\succeq0\}}. \qquad (1)
```

The closure is in a finite-dimensional quotient. No exact completion, rank assumption, absence of feature redundancy or rationality of the log table is required.

For **every** fixed $`0\lt\beta\lt1/2`$ there are mixtures of positive laws on $n$ visible letters with

```math
 \log M=O(n/\log n),\qquad
 \max_{i\lt j}\|A_{ij}\|_{\rm entry}\le n^{-\beta},\qquad
 \mathrm{TV}(p^{\otimes n},Q_*)\to0. \qquad (2)
```

One hidden label selects the entire law in advance. Each component has arbitrary linear fields in the given features and terms $`W_i^\mathsf T A_{ij} W_j`$ on the complete graph. The norm is maximum absolute entry of each combined matrix. There are no other local scores or hidden variables. Sampling randomness is free. The estimates concern large lengths and place no computational cost on constructing a finite label list.

* This proves sufficiency on the original integer alphabet even if a null quadratic has only irrational directions and several successive reductions are needed. It also covers rational features by a fixed scaling and slack in $`\beta`$.
* For the [six-letter example](i20-mix-blockcaps.md#six-letters-and-an-unbounded-local-price), (1) holds by the diverging first diagonal. This gives the **power boundary** on that example. For $`\beta\ge1/2`$ the [lower bound checked at `43d276c7a`](i20-check-blockcaps.md) gives exponential count at every fixed TV tolerance below one. For $`0\lt\beta\lt1/2`$ the cost is subexponential, yet superpolynomial by [`d6579429e`](i20-check-featurecap.md). We do not determine its precise order.
* With an exact completion only the last Gaussian step is needed. The [earlier vanishing-cap construction](i20-mix-weakcap.md) at `329f4afc6`, checked at [`2785bb593`](i20-check-weakcap.md), gives a separate elementary route for six letters at logarithmically shrinking caps. Here we need much smaller penalties. We use an established Gaussian mass theorem and a new estimate for the volume of the signed-line sums.

The proof separates a local identity, an estimate on wrong integer sums and the construction of the actual mixture.

## Reduction through all faces

For a direction $u$ abbreviate $`u^\mathsf T W`$ to $`u(W)`$. We claim there are finitely many layers of nonzero **real algebraic** directions $u$, a positive semidefinite matrix $D$ and fixed linear forms $`a_u,a_{iu}`$ such that

```math
 \log p\equiv W^\mathsf T D W+\sum_u u(W)a_u(W),\qquad
 \sum_{u\text{ in layer }i}u(W)^2
 \equiv \sum_{u\text{ in earlier layers}}u(W)a_{iu}(W).
 \qquad (3)
```

Take the span $S$ of the directions already found, initially zero. In addition to affine functions, quotient out every product $`u(W)v(W)`$ with $`u\in S`$ and arbitrary $v$. In this quotient only the compression of a quadratic to $`S^\perp`$ matters. Every positive semidefinite compression lifts by zero extension, so the target is still in the closure of the image of the positive semidefinite cone on $`S^\perp`$.

If the kernel of that map has no nonzero positive semidefinite matrix, the image of the cone is closed. Indeed compactness of its trace-one section gives a positive lower bound on the image norm, so representatives of a converging sequence have bounded trace. The zero-dimensional domain is immediate. We can choose $D$ and recover the first identity by undoing the quotient.

Otherwise there is a trace-one positive semidefinite matrix in the kernel. Take an algebraic such matrix. All constraints here are over the real algebraic numbers, since the feature entries are integers and earlier directions are algebraic. The existence statement includes the unknown affine and removed product coefficients but never the target log table. It transfers from the reals to the real closed field of real algebraic numbers by [Tarski–Seidenberg quantifier elimination](https://www.math.uni-konstanz.de/~kuhlmann/Lehre/WS18-19-ReelleAlgGeo/Scripts/Notes11-181129.pdf). Factor the matrix into a sum of outer products of algebraic vectors in $`S^\perp`$, for instance by spectral decomposition. Take them as the next layer. The kernel equation gives exactly the second identity. Each step increases dimension, so there are at most $b$ layers.

## An integer basis near an algebraic direction

Fix one such direction $u$. Let $H$ be the smallest rational subspace containing $u$, that is, the common kernel of the rational linear functionals vanishing on $u$. Write $`u=P a`$ for an integer basis matrix $P$ of $H$ over the reals, of column count $h$. The coordinates of $a$ are algebraic and linearly independent over the rationals. Otherwise a rational relation in these coordinates would shrink $H$.

For every sufficiently large real $R$ there exist a basis $`v_1,\ldots,v_h`$ of $H$ consisting of integer vectors and numbers $`t_j\in[R,2R]`$ such that

```math
 v_j=t_j u+e_j,\qquad \|e_j\|=O(R^{-\delta}),\qquad
 u=\sum_j \lambda_j v_j,\quad |\lambda_j|=O(1/R). \qquad (4)
```

Here $`0\lt\delta\le1`$ can be common to all the finitely many directions. In particular every $`e_j`$ is a combination of the $`v_l`$ with bounded coefficients, by subtraction. This is a basis over the reals. No assertion of an integer change of basis is needed.

To prove (4), let $`D_0`$ be the degree of a fixed number field containing $a$. For nonzero integer $m$ of maximum norm at most $N$,

```math
 |m\cdot a|\ge c\,N^{-(D_0-1)}.
```

Multiply $a$ by a fixed integer making all entries algebraic integers. The product over embeddings of the resulting nonzero linear combination is a nonzero integer and every other factor is $`O(N)`$.

Put $`\rho=R^{-\delta}`$ and $`N=\lceil\rho^{-3}\rceil`$. For any fixed offset $`b_0\in\mathbb R^h`$ there is $`t\in[R,2R]`$ for which $`t a+\rho b_0`$ lies within $`\eta\rho`$ in maximum norm of an integer vector, for any fixed $`\eta\gt0`$ and large $R$. To see this, average

```math
 \prod_{\ell=1}^h\cos^{2N}(\pi(t a_\ell+\rho (b_0)_\ell))
```

on that interval. The constant Fourier coefficient is at least $`(2N+1)^{-h}`$ by the largest binomial coefficient. The sum of absolute coefficients is one. The other terms together average in magnitude at most $`O(N^{D_0-1}/R)`$ by integration and the preceding bound. Choose $`3\delta(D_0+h)\lt1`$. If the claimed proximity failed, the product would everywhere be at most $`\exp(-c_\eta N\rho^2)`$, contradicting this polynomial lower bound.

Use offsets zero and an orthonormal basis of $`a^\perp`$, one offset per column. Map the nearby integer vectors through $P$. In coordinates before applying $P$, divide the longitudinal coordinate along $a$ by $R$ and the transverse coordinates by $`\rho`$. The resulting matrix has first column longitudinal entry at least $`\|a\|`$ up to $`O(\eta)`$, bounded longitudinal entries, and transverse block within $`O(\eta)`$ of a zero column followed by the identity. Its inverse is bounded for sufficiently small fixed $`\eta`$. The scaled coordinates of $a$ have size $`O(1/R)`$, proving the representation in (4). The same proof covers $`h=1`$.

## Exact local identity at different scales

Take an arbitrarily small fixed $`0\lt r\lt1/4`$. The parameter $q$ tends to infinity below. For layer $`i\ge1`$ use

```math
 R_i=q^{r/4^{i-1}},\qquad
 T_i=R_i^{\delta/2},\qquad S_i=T_i R_i^2 .
```

For each $u$ in layer $i$ use (4) at $`R_i`$, and for its basis vectors give each square the same positive coefficient

```math
 b_u=S_i/\sum_j t_j^2=\Theta(T_i).
```

For this direction

```math
 \sum_j b_u v_j(W)^2-S_i u(W)^2
 = b_u\sum_j \big(2v_j(W)e_j(W)-e_j(W)^2\big).
```

By (4) the right side is a sum of products of $`v_j(W)`$ with linear forms of coefficient norm $`O(T_i R_i^{-\delta})`$. The entire basis accounts for the quadratic error exactly.

Sum over all directions. The $`S_i`$ terms become earlier mixed products by (3). Rewrite their earlier directions by (4) and do the same for the mixed terms already present in $`\log p`$. Index the finitely many new vectors by $`\ell`$, write $`g_\ell(W)=v_\ell^\mathsf T W`$, and denote the corresponding coefficient $`b_u`$ by $`b_\ell`$. We obtain

```math
 \log p\equiv W^\mathsf T D W+
 \sum_\ell\big(b_\ell g_\ell(W)^2+g_\ell(W)h_\ell(W)\big).
 \qquad (5)
```

The mixed factors $`h_\ell`$ can be centered at their $p$ expectations since this changes only an affine function. For a vector in layer $i$ their linear coefficient norms are at most a fixed multiple of

```math
 T_iR_i^{-\delta}+\frac{1+\sum_{j\gt i} S_j}{R_i}=o(1).
```

In fact every term vanishes as a fixed negative power of $q$, since $`S_{i+1}\le R_i^{5/8}`$. Thus all $`h_\ell`$ are uniformly bounded on the fixed alphabet. The $`b_\ell`$ all grow at least as a fixed positive power of $q$ if there are any. All $`v_\ell`$ have norm $`O(q^r)`$.

## The integer sums can be held with a small penalty

Take $`q=2^k`$ the greatest power of two at most $`\sqrt n/\log n`$ and $`d=q^2`$. Use $`L=\lceil n/d\rceil=O(k^2)`$ slopes from the [signed lines](i20-mix-sixletters.md#signed-lines-and-integer-labels) on the affine plane over the field of $q$ elements. At each slope $a$, take all $d$ columns

```math
 (x,y)\longmapsto\mathbf1_{\{y=ax+b\}}(-1)^{h\cdot x}
```

indexed by intercept $b$ and binary character $h$ of the $k$ coordinates. They constitute a basis with squared lengths $q$, orthogonal by summing characters on disjoint or identical lines. Different slopes intersect once. Take any $n$ of the columns for $B$. Then

```math
 B B^\mathsf T\preceq Lq I,\quad
 (B^\mathsf T B)_{ii}=q,\quad |(B^\mathsf T B)_{ij}|\le1\ (i\ne j).
```

Use the integer span $`\Lambda`$ of **all** $Ld$ columns for the following upper bound, valid for every fixed $`\tau\gt0`$,

```math
 \sum_{0\ne z\in\Lambda}\exp(-q^{-1+\tau}\|z\|^2)=o(1).
 \qquad (6)
```

### Volume

One slope is a direct sum on the $q$ lines of binary Walsh matrices of size $q$. A Walsh matrix is the $k$-fold tensor power of the two-by-two sign matrix with rows $`(1,1)`$ and $`(1,-1)`$. Integer row and column operations of determinant $`\pm1`$ reduce the latter to diagonal $`(1,2)`$. Tensoring these operations shows the diagonal entries at size $q$ are $`2^j`$ with multiplicities $`\binom kj`$. In particular $`2^k\mathbb Z^d\subseteq\Lambda`$.

For $`0\le j\lt k`$, let $`r_j`$ be the number of Smith diagonal entries of $`\Lambda`$ dividing $`2^j`$. All entries are powers of two. Equivalently $`r_j`$ is the minimum number of generators of its image in $`(\mathbb Z/2^{j+1})^d`$. Indeed in Smith coordinates the image has that many nontrivial cyclic factors, and its quotient by twice itself has binary dimension $`r_j`$. Taking the union of generator sets over slopes gives

```math
 r_j/d\le L\,2^{-k}\sum_{i\le j}\binom ki.
```

For $`j\le k/2-k^{2/3}`$ this is $`o(1)`$ uniformly by the binomial tail bound. Thus the covolume per dimension satisfies

```math
 \log_2(\det\Lambda)/d
 =\sum_{j=0}^{k-1}(1-r_j/d)\ge k/2-o(k).
 \qquad (7)
```

### Sublattices

Translations of the affine plane and multiplication by all binary sign characters of the plane act orthogonally and preserve the span over the integers. On a line every such character restricts to a signed character of $x$. These actions have no common nonzero proper invariant real subspace. Averaging character multiplications against the value at one position gives the projection onto that coordinate, and translations permute the positions transitively.

Scale to $`\Lambda_0=(\det\Lambda)^{-1/d}\Lambda`$. Every sublattice of $`\Lambda_0`$ has covolume at least one in its own span. Here is a proof. A minimum covolume over all ranks exists by discreteness of the exterior powers of the lattice, including rank zero with covolume one. For two minimizers $`A,C`$,

```math
 \det(A+C)\det(A\cap C)\le\det A\det C.
```

Indeed minimizers already equal the intersections of their real spans with $`\Lambda_0`$, as saturation would otherwise strictly decrease covolume. Their common intersection is primitive in each and spans the intersection of their real spans by rational linear algebra in lattice coordinates. Extend its basis in each. The combined basis with the common part included once spans the sum and is independent. Projecting off the common span, the volume of the combined remaining columns is bounded by the product of the two projected volumes. This proves the inequality in the case needed here.

A minimizer of largest rank is consequently invariant under each symmetry, by applying the inequality to it and its image. A minimum below one would have positive rank strictly less than $d$ and would contradict irreducibility. Thus every sublattice has covolume at least one.

### Gaussian mass

Apply [Regev and Stephens-Davidowitz, *A Reverse Minkowski Theorem*, Theorem 1.2, arXiv:1611.05979v6](https://arxiv.org/pdf/1611.05979v6#page=2) ([published version](https://annals.math.princeton.edu/2024/199-1/p01/)). For this normalized lattice the sum of $`\exp(-\pi t^2\|x\|^2)`$ over all its points is at most $`3/2`$ at $`t=10(\log d+2)`$. Every nonzero vector has length at least one by the rank-one condition. By (7), the exponent coefficient in (6) on normalized vectors is $`q^{-1+\tau}(\det\Lambda)^{2/d}\ge q^{\tau-o(1)}`$. It exceeds $`\pi t^2`$ by a quantity tending to infinity, proving (6). This application uses only the Gaussian mass inequality.

## Mixture construction and error

For a word write $`g_\ell,h_\ell`$ also for the vectors of $n$ evaluations in (5). For each $`\ell`$ take all distinct labels $`s_\ell`$ in the image of $`B g_\ell`$ over words. For a tuple of labels multiply the target table by

```math
 \prod_\ell \exp\left(
  -\frac{b_\ell}{q}\|s_\ell-Bg_\ell\|^2+
  \frac1q\langle s_\ell-Bg_\ell,B h_\ell\rangle
 \right). \qquad (8)
```

Each label set has at most $`(1+O(n q^r))^d`$ elements since $W$ and $`v_\ell`$ are integer and have the stated bounds. There are a fixed number of sets. Distinctness prevents extra multiplicities for matched tuples.

For each word one tuple gives factor one. All other tuples correspond injectively to nonzero tuples $`z_\ell=s_\ell-Bg_\ell`$ in $`\Lambda`$. Enlarge to all such tuples before averaging against $P$. For fixed errors the linear part of the exponent has independent centered contributions over sites. Hoeffding's bound, bounded $`h_\ell`$ and the fixed number of terms give

```math
 \log\mathbb E_P\exp\left(\frac1q\sum_\ell
       \langle B^\mathsf T z_\ell,h_\ell\rangle\right)
 \le \frac{C}{q^2}\sum_\ell\|B^\mathsf T z_\ell\|^2
 \le \frac{CL}{q}\sum_\ell\|z_\ell\|^2 .
```

Within a site, dependence among different $`h_\ell`$ is harmless by the squared bound on their linear combination. Since $`L=O(k^2)`$, every $`(b_\ell-CL)/q`$ is at least $`q^{-1+\tau}`$ for some common fixed $`\tau\gt0`$ eventually. By (6) the total excess mass is at most $`(1+o(1))^{\#\{\ell\}}-1=o(1)`$. The sum of the unnormalized tables is pointwise at least $P$. When there are no layers this sum is just $P$.

The diagonal terms in (8) cancel the corresponding parts of (5) exactly, since every column has squared norm $q$. The cross coefficients contributed by (8) are bounded entrywise by

```math
 O\left(\frac1q\sum_\ell
  (b_\ell\|v_\ell\|^2+\|v_\ell\|\,\|\mathrm{linear}(h_\ell)\|)\right)
   = O(q^{-1+5r/2}).
```

Here $`\mathrm{linear}(h_\ell)`$ denotes the coefficient vector of the centered form. All other terms are constants or free linear fields, except for the remaining $`W^\mathsf T D W`$.

### Removing the last positive quadratic

Write $`2D=F^\mathsf T F`$ and take $Y$ with rows $`(F W_i)^\mathsf T`$. Use the Gaussian of identity covariance and mean $`m_X=B Y/\sqrt q`$ flattened into dimension $`O(d)`$. Multiply each previous table by its density at a common field value. The log density includes $`-\|m_X\|^2/2`$, which cancels the remaining diagonal quadratic and adds cross entries $`O(1/q)`$. Its term linear in the mean is an allowed field.

To implement this with finitely many labels use independent proposals from a centered Gaussian of covariance $`(1+n^2)I`$. The density ratio for any word is bounded by

```math
 (1+n^2)^{O(d)}\exp(\|m_X\|^2/(2n^2))\le H=\exp(O(d\log n))
```

by completing squares, since $`\|m_X\|^2\le O(Ln)`$. Its expectation under the proposal is one. With $`\lceil H^2 n^5\rceil`$ draws, Hoeffding and a union bound over $`|\Omega|^n`$ words give some common list with averages within $`1/n`$ of one simultaneously. If $`D=0`$ omit this step. Thus summing the previous tables times the averaged ratios changes them pointwise by relative error at most $`1/n`$. The total absolute deviation from $P$ stays $`o(1)`$.

Use the whole tuple and the draw index as one label, normalize each resulting positive table, and weight by its mass divided by the sum of masses. This is exactly global normalization of the sum. Total variation tends to zero, and no latent variable remains inside a component. The product of all label counts costs $`O(d\log n)=O(n/\log n)`$ in natural logarithms. Taking $r$ sufficiently small that $`(1-5r/2)/2\gt\beta`$ gives the asserted combined entry cap for all large $n$, since $`q=\Theta(\sqrt n/\log n)`$. This proves (2).

## Stress tests and scope

A genuine two-layer control uses integer features $`W=(x,y,z,w)`$ on 30 letters with $`x=\pm1`$, $`y\in\{-2,-1,0,1,2\}`$, $`z=xy^2`$, $`w\in\{-1,0,1\}`$ and $`\log p=yw+\mathrm{constant}`$. There is no exact positive completion because the $`w^2`$ coefficient must vanish, forcing its entire row to vanish. For fixed $`\epsilon\gt0`$ take

```math
 a x^2 + t(y^2-xz)+yw+\epsilon(z^2+w^2).
```

It is positive semidefinite for $`t\ge1/(4\epsilon)`$ and $`a\ge t^2/(4\epsilon)`$ by separate two-by-two blocks. Since $`x^2=1`$ and $`y^2=xz`$ it converges modulo affine terms to the desired table. Initially every positive semidefinite null quadratic uses only $x$. Indeed the second difference in $w$ removes its row and the fourth difference in $y$ removes the $z$ row. Averaging over $x$ then forces the $`y^2`$ coefficient to vanish. After exposing $x$, the $`y^2`$ term vanishes in the next quotient because it equals $xz$. The second direction really requires a later layer. In (5) the extra term $`t y^2`$ is paid by $`x(-t z)`$.

[Python](i20-mix-closure.py) with `python3.13 -B` checks 324,000 exact joint score identities on this control and 34 binary Smith levels of the signed-line systems for field sizes two, four and eight. It also checks 784 corrections for the algebraic direction $`(1,\sqrt2)`$ using two adjacent approximants and 120-digit decimal arithmetic. This tests the direction calculation in isolation. It does not assert that this direction is forced by a particular alphabet.

[Lean](i20-mix-closure.lean) verifies the exact basis correction assuming (4), the scalar implication for minimum covolumes and the two-layer cancellation. Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero with only standard axioms. The reductions, approximation lemma, volume arguments, external results, Gaussian estimates, count bounds and asymptotics are hand arguments. Independent verification and priority are open.

The integer assumption is used in passing from the forms $`g_\ell`$ to separated error sums in $`\Lambda`$. The argument does not decide sufficiency for unrestricted real features or necessity of (1) for arbitrary mixtures.
