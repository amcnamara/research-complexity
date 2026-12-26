# Three averages on sets of fixed size

A random outside bijection and random pairs inside a chosen core occur in different parts of the transfer. The estimates below apply even to events chosen by a circuit with no symmetry. They also give the small-event bound needed when two plants share an intersection size. This is standard Johnson scheme linear algebra. Compare [Filmus, An Orthogonal Basis for Functions over a Slice of the Boolean Hypercube, 2016](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v23i1p23). Here are direct proofs including the two sampling laws.

## Matching two overlaps

Use uniform inner products. Let $X$ consist of the $k$-subsets of $n$ points, $`1\le k\lt n`$. The kernel $K_t$ sends a set to a uniform set with overlap $t$ for each possible $t$. The overlap of two independent uniform sets has probabilities

```math
\mu_t=\binom kt\binom{n-k}{k-t}/\binom nk.
```

There are orthogonal spaces $U_j$, $`0\le j\le m=\min(k,n-k)`$, on which each $K_t$ acts by a scalar $`\lambda_j(t)`$. With $U_0$ the constants,

```math
d_j=\dim U_j=\binom nj-\binom n{j-1},\qquad
\sum_t\mu_t\lambda_i(t)\lambda_j(t)=\frac{{\bf1}_{i=j}}{d_i}. \qquad (5)
```

Indeed the indicators that specified $j$ points are all present span nested spaces $V_j$ by summing over extensions. They are linearly independent for $`j\le m`$. In a vanishing combination, compare two $k$-sets differing by swapping two distinguished points. This gives a vanishing combination for $j-1$ on the $(k-1)$-slice of the other $n-2$ points, with coefficients the differences for the two possible extensions. By induction from $`j=0`$ these differences vanish. All $j$-subsets connect by swaps, so their common coefficient is zero as well. Thus $V_m$ is full and $`U_j=V_j\ominus V_{j-1}`$ has the stated dimension for $j\ge1$.

Applying $K_t$ to a spanning indicator gives a function of the number of its specified points in the argument. Expand in the binomial polynomial basis in that number. Modulo $V_{j-1}$ only the coefficient at degree $j$ remains, independent of the specified points. Self-adjointness gives the scalar action. Finally $`\mathrm{tr}(K_t K_s)={\bf1}_{s=t}/\mu_t`$ by counting the return step. Thus the square matrix with entries $`\sqrt{\mu_t d_j}\lambda_j(t)`$ has orthonormal rows and columns, proving (5).

Set $`D=\sum_t\mu_t K_t\otimes K_t`$ on $`X\times X`$. Given a pair of sets it picks a second pair with the **same random overlap on both sides**, independently conditional on that overlap. By (5) it kills $`U_i\otimes U_j`$ for distinct indices and acts by $`1/d_j`$ on $`U_j\otimes U_j`$. Here $`d_1=n-1`$ and $`d_j=\Omega(n^2)`$ uniformly for $`j\ge2`$. For the latter use the exact formula for $`j=2`$ and for $`j\ge3`$ use $`d_j=\binom nj(n-2j+1)/(n-j+1)\ge\binom n3/n`$.

For any indicator $F$ of density $x$ on the product,

```math
\langle F,DF\rangle\le x^2+
\min\big\{x/(n-1),(n-1)x^2\big\}+O(x/n^2). \qquad (6)
```

In fact the squared projection on $`U_1\otimes U_1`$ is at most $x$ and also at most $`(n-1)^2 x^2`$. For the second bound, in any orthonormal basis of this space the vector of basis values at a point has squared length equal to the dimension, by transitivity and averaging. Apply the triangle inequality to its integral against $F$.

## Conditioning a bijection

For a uniform bijection $`\pi`$ between copies of the ground set put

```math
TF(\pi)=\mathbb E_{I\in X}F(I,\pi I),\qquad
T^*G(I,J)=\mathbb E[G(\pi)\mid\pi I=J].
```

These are adjoints. Given $`\pi I=J`$, a second independent uniform row set has overlap $t$ with $I$ according to $`\mu_t`$. Its image is uniform at overlap $t$ with $J$, independently of which row set at that overlap was sampled. Hence $`T^*T=D`$. Both maps preserve means, so on centered functions their squared norms are at most $`1/(n-1)`$ for large $n$. In particular

```math
\mathrm{Var}(TF)\le\frac{\mathrm{Var}(F)}{n-1},\qquad
\mathrm{Var}(T^*G)\le\frac{\mathrm{Var}(G)}{n-1}. \qquad (7)
```

At $`n=2k`$, replacing $`\pi I`$ by its complement in $TF$ preserves (7) by changing $F$. Thus a dense family of pairs of outside sets is usually seen at close to its actual density when one chooses one endpoint on each matched pair, exactly $k$ on each side. The second inequality controls a different sampling step, the fraction of a family of permutations left by fixing which sets are mapped onto which.

## One from each pair

Take $`n=2k-1`$. Choose a uniform partition into one singleton and $k-1$ pairs. From it choose the singleton and one fair element of each pair independently. The resulting $k$-set is uniform. For any indicator $F$ on **two** such slices choose independent partitions. Let $W$ be its conditional density using independent choices from these partitions. Then uniformly in $F$,

```math
\mathbb E W=\mathbb E F,\qquad \mathrm{Var}(W)=O(k^{-1/4}). \qquad (8)
```

Indeed two samples using the same partition have overlap law $`p_t=2^{1-k}\binom{k-1}{t-1}`$ and are uniform conditional on overlap by symmetry. Their kernel $`B=\sum_t p_t K_t`$ has eigenvalues off constants bounded in absolute value, by (5) and Cauchy–Schwarz, by

```math
\left(\frac1{d_j}\sum_t\frac{p_t^2}{\mu_t}\right)^{1/2}
=\left(\frac{\binom{2k-1}k(k+1)}{2d_j\,4^{k-1}}\right)^{1/2}
=O(k^{-1/4}).
```

Here the ratio of binomial coefficients in each summand simplifies to $t/k$ and we used the central binomial estimate. The two-slice second moment is $`\langle F,(B\otimes B)F\rangle`$. Subtract the constants to obtain (8). This argument does not assume that a fixed partition represents a typical family well.

## Reproduction

Run `python3 -B slices.py` in this directory. [Exact rational checks](slices.py) compare 10,234 entries of (5) through ground size 24 and check the sum in (8). An independent enumeration of 1,262 conditional image counts through size six tests the transition in (7). The general linear algebra and estimates are hand proofs.
