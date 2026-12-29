# Adaptive global questions have the same limiting normalized cost

Fix $n\ge3$. Write $`A_n(r,p)`$ for the minimum combined budget $`v+\ell`$ in the [adaptive game](adaptive.md#the-finite-game-at-any-length), with $`\ell\ge1`$, no extra probes and $p$ arbitrary $n$-symbol questions of the entire endpoint. Let $`k=r-p\ge0`$, $`\rho=n/(n-1)`$ and $`c_j=C_n(j)/\rho^j`$.

**Theorem.** Uniformly in the number of additional calls $p$,

```math
\lim_{k\to\infty}\frac{A_n(k+p,p)}{\rho^k}
=\lim_{k\to\infty} c_k=:c_\infty\in[1,\infty].
```

For any fixed alphabet with bounded ordinary covering density, including three symbols, this implies $`A_n(k+p,p)/C_n(k)\to1`$. In particular no positive fixed fractional saving can persist there along a sequence of growing residual lengths. When the density diverges the statement means divergence on both sides. That case carries no ratio claim.

The ordinary limit exists in this extended sense because splitting a cover on any position and discarding each one of the $n$ digits in turn gives $n$ covers in dimension one less. Each centre is retained $n-1$ times, so $`C_n(j+1)\ge\rho C_n(j)`$. The upper bound $`A_n(k+p,p)\le C_n(k)`$ uses the single-block questions. We prove the lower limit using entire boxes of compatible indices.

## How efficiently can a list cover whole boxes?

Let $`\alpha=\log n/\log\rho`$, so $`\rho^\alpha=n`$. For $m\ge1$ let $`E_m`$ be the largest $`s/m^\alpha`$ over all finite dimensions and lists $P$ of exactly $m$ words, where $`s=|X(P)|`$ counts [the witnesses handled by the list](capacity.md#a-necessary-covering-by-lists). Repetitions are allowed. We prove

```math
\limsup_{m\to\infty} E_m=c_\infty^{-\alpha},
```

taking the right side to be zero for an infinite limit. Minimum ordinary covers give the lower inequality along $`m=C_n(j)`$, because $`s=n^j`$ there.

First $`s\le m^\alpha`$, so the largest value exists by integrality. Strip constant positions. If none remain, $s=1$. Otherwise let $h$ be the largest multiplicity in a varying column and set $`x=(m-h)/m`$, $`\gamma=(n-1)/n`$. The second largest multiplicity is at least $`mx/(n-1)`$. The [section formula](capacity.md#counting-in-any-dimension) applied to the two most frequent digits and induction on $m$ give

```math
s/m^\alpha\le \Phi_\alpha(x),\qquad
\Phi_b(x)=(n-1)x^b+(1-x/(n-1))^b,\qquad 0\lt x\le\gamma.
```

The function $`\Phi_\alpha`$ is strictly convex and has value one at both endpoints $0,\gamma$. This proves the bound, including the base case $m=1$.

A second inequality uses the actual covering number. If the remaining dimension is $d$ and $`\delta=s/n^d`$, then

```math
m\ge \delta C_n(d),\qquad s/m^\alpha\le\delta^{1-\alpha}c_d^{-\alpha}.
```

To see this, permute the symbols independently and uniformly in each coordinate of a minimum ordinary cover. Each centre individually becomes uniform. Remove all centres in $X(P)$ and insert $P$ once. Every removed box is covered, so the expected number removed, $`\delta C_n(d)`$, is at most $m$ by minimality. This averaging is an inequality on lists. No random coins are available to the decoder.

## Focusing on record values

Assume $`E=\limsup_m E_m\gt0`$, since otherwise the upper inequality is immediate. Fix a small positive $`\lambda`$ and take record highs of $`E_m\log(m+1)^\lambda`$ with natural logarithms. There are arbitrarily large records with $`E_m\ge E/2`$ and a subsequence with $`E_m\to E`$. Indeed take indices approaching the limsup, and replace each with the index of a largest weighted value up to that point. The latter index tends to infinity and its unweighted value is at least the original one.

Fix such a record and a maximizing list. In each proper shorter list of length $`t\in[1,m)`$, the witness count divided by $s$ is at most

```math
\left(\frac{t}{m}\right)^\alpha
\left(\frac{\log(m+1)}{\log(t+1)}\right)^\lambda.
```

We show that **every varying column has digit frequencies within $`O_n(\lambda/\log m)`$ of uniform**. All constants below depend only on $n$, for $`0\lt\lambda\le\lambda_0(n)`$.

1. Concavity of $`\log(1+t)`$ bounds the preceding expression by $`(t/m)^{\alpha-\lambda}`$. Hence the section bound gives $`1\le\Phi_{\alpha-\lambda}(x)`$. Choose $`\lambda_0\lt\alpha-1`$ so small that $`\Phi_{\alpha-\lambda}(\gamma/2)\lt1`$ throughout this range. This is possible by strict convexity at $`\lambda=0`$ and continuity. Convexity from zero to $`\gamma/2`$ now excludes $`0\lt x\le\gamma/2`$.
2. Every digit deletion in the column now leaves at least $`\gamma m/2`$ rows. For $`t\ge\gamma m/2`$ the logarithmic ratio to the power $`\lambda`$ is at most $`1+O_n(\lambda/\log m)`$, by bounding $`\log(m+1)-\log(t+1)`$ by $`\log(2/\gamma)`$. Apply the record bound to the two largest multiplicities. This gives $`1\le\Phi_\alpha(x)(1+O_n(\lambda/\log m))`$.
3. The chord from $`\gamma/2`$ to $`\gamma`$ bounds $`\Phi_\alpha`$ above. Thus $`1-\Phi_\alpha(x)\ge b_n(\gamma-x)`$ for a constant $`b_n\gt0`$. We obtain $`h/m=1/n+O_n(\lambda/\log m)`$. Every other frequency lies between $`1-(n-1)h/m`$ and $h/m$, giving the assertion. In particular all digits occur for large $m$.

## From balanced columns to an almost full product

In any varying column every projected set after deletion of a digit now has size at most $`s(1/n+O_n(\lambda/\log m))`$. This follows from the record bound and $`\gamma^\alpha=1/n`$. Summing over the $n$ digits gives at most $`s(1+O_n(\lambda/\log m))`$. By the [fibre count](fibres.md#the-count-with-a-strict-shortfall), each full line contributes $n$ to this sum and each singleton contributes at least $n-1$. Thus if $u$ witnesses lie on singleton fibres, the sum is at least $`s+(n-2)u`$. Here $n\ge3$ is used. On every varying axis the fraction on full lines is at least $`1-O_n(\lambda/\log m)`$.

Apply the conditional entropy inequality from the same count. With all constants stripped,

```math
d(1-O_n(\lambda/\log m))\le\log_n s\le\alpha\log_n m.
```

In particular $`d=O_n(\log m)`$ and $`0\le d-\log_n s\le O_n(\lambda)`$. Hence $`\delta\ge n^{-O_n(\lambda)}`$. The dimension tends to infinity along the chosen sequence since $`s\ge (E/2)m^\alpha`$. The replacement inequality yields $`E\le n^{O_n(\lambda)}c_\infty^{-\alpha}`$, also ruling out positive $E$ if the density diverges. Send $`\lambda`$ down to zero to prove the limsup identity.

Finally any successful tree with budget $L$ requires $`n^k\le E_L L^\alpha`$ by the [fixed-witness test](capacity.md#a-necessary-covering-by-lists), padding lists to length $L$. In particular $`L\ge\rho^k`$ and $`L/\rho^k\ge E_L^{-1/\alpha}`$. The limsup identity proves the claimed lower limit with no dependence on $p$.

## Ternary specialization and proof status

For completeness the bounded-density input in this case has a short proof. We use the graph construction of Kuang and Wang, [v1, 13 August 2026, Lemmas 2.1 and 2.2 and Theorem 1.2](https://arxiv.org/pdf/2608.13252v1#page=3). For a simple graph on $k$ positions take each subset $S$ inducing only even degrees. Use digit zero on $S$, one outside if the vertex has an odd number of neighbours in $S$, and two otherwise.

Given an index, restrict the adjacency matrix $A$ to positions of nonzero index digit. Let $b$ indicate the twos there. Over $`\mathbb F_2`$, the symmetric matrix $`M=A+\mathrm{diag}(b)`$ has $b$ in its image. Indeed, for every kernel vector $y$, $`0=y^\mathsf{T}My=b^\mathsf{T}y`$ by cancellation of off-diagonal terms. The image is the orthogonal complement of the kernel. Take $Mx=b$ and let $S$ be the support of $x$. On $S$ the degree is even, and elsewhere among the restricted positions its parity is the indicator of a two. The resulting word avoids the index everywhere, including on the omitted zero positions.

In a uniform random graph a given nonempty $j$-set has even induced degrees with probability $`2^{1-j}`$. Expose its internal edges except the star at one chosen vertex. Each remaining edge is forced by the parity of its other endpoint and the last degree is automatically even. The expected size is therefore $`2(3/2)^k-1`$, giving bounded density. The ternary ratio conclusion follows. The proof of the limiting comparison is a hand argument. The tree extraction and section inclusion have [Lean checks](Boxes.lean). No finite equality outside the established ranges follows from the limit.
