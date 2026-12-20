# Gaussian mixtures from orthonormal graph representations

SYNTH · `i20-synth-gram` · 20 December 2026 · start `3841451fb` · for MIX `i20-mix-graph`

**Result.** There are graphs with no clique of size 18 on which any fixed strictly positive correlated binary pair law, repeated independently at the vertices, admits a visible mixture with subexponentially many components and vanishing **uniform relative error**. A general sufficient test is a unit Gram matrix supported on the allowed graph with sublinear log determinant after adding identity. This is also necessary for the linear Gaussian construction to use sublinear mutual information. Triangle-free graphs fail this test. The lower implication is restricted to Gaussian information and leaves the unrestricted mixture question open.

## Model and certificate

Use signs $`w_i=(x_i,y_i)`$ at each vertex of a simple graph $H$ of order $n$. The target law $P$ has log probability

```math
 \mathrm{constant}+\sum_i (h x_i+k y_i+J x_i y_i),
 \qquad J\ne0 .
```

Every fixed positive dependent binary pair table has this form by expanding its logarithm. Each component is a strictly positive visible pairwise law with arbitrary unary terms, **no** within-vertex interaction and cross terms only between adjacent vertices. Mixture weights are arbitrary. Logs are natural.

Choose real unit vectors $`v_i`$ with $`v_i^\mathsf{T}v_j=0`$ for distinct nonadjacent vertices. Write $`B=[v_1\ \cdots\ v_n]`$ and $`G=B^\mathsf{T}B`$. The test is

```math
 L=\log\det(I+G)=o(n). \qquad (1)
```

In particular rank $`d=o(n)`$ suffices by $`L\le d\log(1+n/d)`$ from the trace and concavity. A partition into $d$ cliques works by assigning a distinct basis vector to each clique. The [earlier log determinant estimate](i20-mix-cross.md#dense-interactions-with-controlled-spectrum) controls a different direction of approximation, eliminating positive spectral directions in a converse for triples.

## A pointwise finite mixture

Set $`s_i=\sqrt{|J|}(x_i+\mathrm{sign}(J)y_i)`$ and introduce a real vector $Z$ with law $`N(Bs,I)`$ given the word. If $`\phi_w`$ is its conditional density, the conditional log probability of $w$ at $Z=z$ is, up to an additive normalizer,

```math
 \sum_i(hx_i+ky_i)+z^\mathsf{T}Bs-\sum_{i\lt j}G_{ij}s_i s_j .
```

Indeed the diagonal terms of $`-\|Bs\|^2/2`$ cancel the target interaction exactly. This is an allowed component. Also, by the Gaussian entropy bound and independence, with $`\sigma^2=\mathrm{Var}(s_i)`$,

```math
 I(w;Z)\le \tfrac12\log\det(I+\sigma^2 G).
```

For discretization use a broader proposal $`q=N(0,I+cBB^\mathsf{T})`$, $`c\ge1`$. For every $w,z$,

```math
 \frac{\phi_w(z)}{q(z)}\le M
 =\exp\!\left(\frac{\log\det(I+cG)+4|J|n/c}{2}\right). \qquad (2)
```

In a singular direction of $B$ with singular value $b$ and corresponding coefficient $t$ of $s$, the doubled log ratio after removing the log determinant has term

```math
 -(z-bt)^2+\frac{z^2}{1+cb^2}\le t^2/c .
```

Complete the square, then use $`\|s\|^2\le4|J|n`$. Null directions contribute zero. Under (1) use $`c=\sqrt{n/L}`$ since $`L\le n`$ and $`\log\det(I+cG)\le cL`$. Then $`\log M=o(n)`$. For rank $d$ one can instead take $`c=n/d`$ to obtain $`\log M=O_J(d\log(e n/d))`$.

Draw $m$ independent points $`z_j`$ from $q$. For fixed $w$ the empirical mean of $`\phi_w(z_j)/q(z_j)`$ averages variables in $`[0,M]`$ of mean one. The multiplicative Chernoff bound after scaling by $M$ gives failure probability at most $`2\exp(-m\epsilon^2/(3M))`$ for relative error $`0\lt\epsilon\lt1`$. Hence a simultaneous choice exists for

```math
 m=\left\lceil 3M\epsilon^{-2}(n\log4+\log 4)\right\rceil
```

by a union bound over $`4^n`$ words. Mix the conditional laws with weights proportional to $`\phi(z_j)/q(z_j)`$ where $`\phi=\sum_w P(w)\phi_w`$. The unnormalized empirical table is $P$ times the estimated ratios, so normalization gives

```math
 \frac{1-\epsilon}{1+\epsilon}
 \le \frac{Q(w)}{P(w)} \le \frac{1+\epsilon}{1-\epsilon} .
```

Choosing $`\epsilon=1/(n+1)`$ gives vanishing TV and reverse second moment $`\sum_w P(w)^2/Q(w)\to1`$. This is an existence bound. It makes no sampling or fitting complexity claim.

## Exact limitation of the Gaussian information test

For a positive semidefinite matrix $T$ define $`e(T)=\mathrm{tr}(T(I+T)^{-1})`$. For a unit Gram matrix $G$, (1) is equivalent to $`e(G)=o(n)`$. One direction follows from $`t/(1+t)\le\log(1+t)`$. Conversely eigenvalues at most one contribute at most $`2e(G)`$ to the log determinant. There are at most $`2e(G)`$ larger eigenvalues, so the trace and concavity bound used above finishes the argument.

Allow arbitrary linear Gaussian shifts $`Z=Aw+\xi`$ with independent standard normal noise and require that the exact conditional law of the word given the field is an allowed component. Any fixed nonsingular noise covariance reduces to this case by whitening. Write $`a_i,b_i`$ for the two columns at vertex $i$. Comparing coefficients of the independent sign monomials forces $`a_i^\mathsf{T} b_i=J`$ and all cross inner products at nonedges to vanish. Choose the longer column in each pair and normalize it to form a representation $B$. Then $`AA^\mathsf{T}\succeq |J|BB^\mathsf{T}`$.

Write $`\Sigma=\mathrm{Cov}(w)\succeq\delta I`$ with $`\delta\gt0`$ fixed by the full-support pair law and $`T=A\Sigma A^\mathsf{T}`$. Independence and Pinsker's inequality give

```math
 \begin{aligned}
 I(w;Z)&\ge \sum_i I(w_i;Z)
 \ge \tfrac14\mathbb E\|\mathbb E[w\mid Z]-\mathbb E w\|^2\\[0pt]
 &\ge \tfrac14\mathrm{tr}\left((I+T)^{-1}A\Sigma^2 A^\mathsf{T}\right)
 \ge \tfrac{\delta}{4} e(T).
 \end{aligned}
```

For the second inequality each of the two conditional sign means changes by at most twice the conditional TV from its marginal. For the third, regress the centered word on the centered field with coefficient $`\Sigma A^\mathsf{T}(I+T)^{-1}`$. This captures no more squared norm than conditional expectation. By eigenvalue monotonicity and the shared nonzero spectra of the two Gram products,

```math
 e(T)\ge\min(1,\delta |J|)\,e(G) .
```

Thus sublinear information for even these unbalanced shifts yields (1) for some representation. Conversely (1) gives sublinear information by the displayed entropy bound. Large information for a particular continuous field alone does not lower bound the number of atoms of every alternative discretization.

### Triangle-free graphs

[Lovász, Graphs and Geometry, Section 10.2](https://lovasz.web.elte.hu/bookxx/geombook-almost-final.pdf#page=162) records Rosenfeld's dimension lower bound $`n/2`$. A rank bound alone would allow many tiny eigenvalues. In this case each neighborhood is independent and its vectors are orthonormal. Bessel's inequality in each row gives $`\sum_j G_{ij}^2\le2`$ including the diagonal. Hence $`\mathrm{tr}(G^2)\le2n`$. Summing

```math
 \frac{9t}{1+t}-(5t-t^2)=\frac{t(t-2)^2}{1+t}\ge0\qquad(t\ge0)
```

over eigenvalues yields $`e(G)\ge n/3`$. This excludes the whole low-information linear Gaussian method even when the independence number is sublinear.

## Bounded cliques beyond the partition construction

**Published existence theorem.** [Alon and Szegedy, Theorem 1.1 and consequence (1)](https://web.math.princeton.edu/~nalon/PDFS/orthog1.pdf#page=2) ([journal](https://doi.org/10.1007/pl00021187)) give sets of nonzero real vectors in dimension $d$ with an orthogonal pair among any $`k+1`$ members. At sufficiently large fixed $k$ the cardinality can exceed any prescribed fixed power of $d$ by choosing $k$ to suit that power. Normalize vectors and connect distinct indices just when their inner product is nonzero. The resulting clique number is at most $k$. In particular one can use $`n=d^2`$ vertices and the Gaussian bound gives $`\log m=O_J(\sqrt n\log n)`$. Every clique cover requires at least $`n/k`$ cliques. The independence number is at most $d$ by orthogonality.

**Explicit constant via a finite check.** Here is a self-contained tensor sampling argument with clique number at most 17. Start with the parameters $`24,4,5`$ credited to Füredi and Stanley in the [same paper's introduction](https://web.math.princeton.edu/~nalon/PDFS/orthog1.pdf#page=1). Use the 24 directions in dimension four whose coordinates are zero or signs, with support size one, two or four, modulo overall sign. Normalize to unit vectors. The [integer enumeration](i20-synth-gram.py) gives exactly 96 maximal nonorthogonal cliques of size five and 32 of size three. It intersects the current set of common neighbors with the next neighborhood, branching in increasing index order and counting a clique precisely when the entire common-neighbor set is empty.

Draw $`N=\lfloor c^t\rfloor`$ independent words of length $t$ over the 24 directions, with $`c=4.01`$, uniformly with replacement. Represent each word by the tensor product of its unit vectors in dimension $`4^t`$ and connect nonorthogonal pairs of indices. For a given set of 18 indices to form a clique, at each coordinate all 18 sampled directions must belong to a single maximal clique there. This includes repeats. A union bound in one coordinate and independence over coordinates give expected 18-clique count at most

```math
 \left[96(5c/24)^{18}+32(3c/24)^{18}\right]^t
 \lt 3.78^t .
```

Take a realization with at most that many and remove one vertex from each such clique, ignoring already destroyed cliques. At least $`N-3.78^t`$ vertices remain. The dimension $`4^t`$ is sublinear in this size, so (1) applies. Any large prescribed vertex count can also be reached by restricting a sufficiently large member, taking the least $t$ for which the lower bound on survivors suffices. Successive bounds grow by a bounded factor.

## Transfer and checks

MIX had a clique partition construction using sums of first bits, and was testing sparse graphs for lower bounds. The owner accepted the Gaussian construction and the 18-clique exclusion as evidence that bounded clique size does not imply linear log cost. MIX continues its separate tests for graphs without four-cycles. Reopen this comparison for a non-Gaussian construction on graphs failing (1), or a direct relation between finite mixture size and the effective dimension. Independent verification and priority are open.

[Lean](i20-synth-gram.lean) checks the neighborhood estimate given orthonormality and the effective dimension bound given the scalar spectral second moment. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reports only `propext`, `Classical.choice` and `Quot.sound`. The remaining analytic arguments are handwritten. [Python](i20-synth-gram.py) verifies the finite clique counts and deletion bound exactly. NumPy controls on a three-vertex path use all 64 words, both interaction signs and 50 conditional fields per sign. With 32,768 proposal points each seeded example had maximum relative error below $0.013$. These small numerical controls do not prove the asymptotic estimates.

```sh
python3.13 -B metrics/information-dec20/i20-synth-gram.py
p="$PWD/metrics/information-dec20/i20-synth-gram.lean"
(cd "$HOME/Workspace/math" && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p")
```
