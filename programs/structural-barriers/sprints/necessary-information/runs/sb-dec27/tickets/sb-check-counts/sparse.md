# A separate check for small subsets and arbitrarily many receivers

I derived this control from the isolated question and the [four-position test](control.md), before reviewing the parent's proof. It handles arbitrary unequal sizes in a restricted range. Its purpose is to test the order of averaging and the dependence on the number of receivers.

**Claim.** In the notation of the [exact comparison](control.md), write $`M=\max_i m_i`$. If $`N\ge16384 M^2`$, then $`A\ge B`$. In this range the inequality is strict for $`L\ge3`$ and all $`m_i\ge K`$. There is no upper bound on $L$.

Use the boundary cases in [control.md](control.md) and henceforth assume $`K\le m_1\le\cdots\le m_L`$ and $`L\ge3`$. For a uniformly random original array $V$, let $`p_m(V)`$ be its fraction of spanning $m$-subsets. Set

```math
\begin{aligned}
P(k,s)&=2^{-ks}F(k,s),\qquad a_m=P(K,m),\qquad X_m=p_m(V)/a_m,\\[0pt]
b_m&=\frac{m}{2^m-1},\qquad
e_{ij}=\frac{2^K-1}{N}b_{m_i}b_{m_j},\qquad
\delta=M^2/N .
\end{aligned}
```

Here $`F(k,s)`$ is the count from [control.md](control.md). Each $`X_m`$ has mean one. Independent subset draws conditional on $V$ give $`A/\prod_i a_{m_i}=\mathbb E\prod_i X_{m_i}`$. Notice that $`a_m\ge1/4`$ and $`a_m\ge1/2`$ when $`m\gt K`$. In the product of the full rank factors, those of the form $`1-2^{-h}`$ for $`h\ge2`$ have product at least $`1-\sum_{h\ge2}2^{-h}=1/2`$. At most one extra factor of $1/2$ is present.

## Two receivers and a random intersection

For $c$ common positions of rank $r$, put

```math
u_m(c,r)=P(K-r,m-c)/a_m .
```

For fixed $c$, this is the normalized conditional probability of success when the other positions are private. Its mean over the common array is one, and it is increasing in $r$. For $`c=1`$ and common vector $v$ the product formula gives

```math
u_m(1,r)=1+\frac{1-2^K\mathbf 1_{\{v=0\}}}{2^m-1}.
```

For any $c$ the random variable $`2^{c-r}-1`$ counts nonempty subsets of the common vectors with sum zero. Two distinct nonempty subsets have linearly independent binary indicator vectors. Hence their zero-sum indicators are pairwise independent, giving variance $`(2^c-1)(2^K-1)2^{-2K}`$. Increasing $r$ by one changes $`u_m`$ by

```math
\frac{P(K-r-1,m-c)}{a_m}\,2^{K-r-1-(m-c)}
\ \le\ 4\cdot 2^{K-m}\,2^{c-r-1}.
```

The last factor is the decrement of $`2^{c-r}-1`$. Comparing two independent copies and using half the mean squared difference for variance gives

```math
\mathop{\mathrm{Var}}\nolimits_r u_m(c,r)
\le16(2^c-1)(2^K-1)2^{-2m}.
\qquad (1)
```

For any independent uniform subsets with sizes $`s_1,\ldots,s_\ell`$, let $C$ be the size of their intersection and $`\mu=N\prod_h(s_h/N)`$. Counting $d$-sets in the intersection gives

```math
\mathbb E\binom{C}{d}=\binom{N}{d}\prod_h
  \frac{\binom{s_h}{d}}{\binom{N}{d}}\le\frac{\mu^d}{d!}
\qquad (0\le d\le N).
```

For $`\mu\le\delta`$, we have $`\Pr[C=1]\ge\mu-\mu^2`$ by subtracting the second factorial moment from the mean. Also $`\mathbb E(2^C-1)\le\mu+\mu^2`$ by summing the display, using $`\sum_{d\ge2}1/d!\le1`$.

Apply this first to two receivers, drawing independent subsets even for the variance at a single size. Given the intersection, the remaining positions are disjoint. Their normalized joint probability is the expectation of the product of their two $u$ values. These are increasing functions of the same rank, hence nonnegatively correlated by pairing two independent ranks. Retaining only $`C=1`$ for a lower bound and using (1) for the upper tail $`C\ge2`$ gives

```math
\begin{aligned}
\mathop{\mathrm{Cov}}\nolimits(X_{m_i},X_{m_j})&\ge(1-\delta)e_{ij},\\[0pt]
\mathop{\mathrm{Var}}\nolimits X_{m_j}&\le(1+32\delta)e_{jj}.
\end{aligned}
\qquad (2)
```

Indeed the contribution at one uses variance $`2^K-1`$ of the numerator in the one-vector formula. The expected weight $`2^C-1`$ on the upper tail is at most $`2\mu^2`$.

## A lower bound using the smallest receiver

Let $`x=X_{m_1}`$ and $`y=X_{m_j}`$ for $`j\gt1`$. A uniform smaller set extends to a uniform larger set by adding positions without replacement. Spanning survives this operation. Thus $`x\le d y`$ for $`d=a_{m_j}/a_{m_1}`$. Set the weighted logarithm $`x\log y`$ to zero when $`x=0`$, using natural logs throughout.

Write $`h(z)=z\log z-z+1`$ with $`h(0)=1`$. Since $`h''(z)=1/z`$ and $`h(1)=h'(1)=0`$, we have $`h(z)\ge(z-1)^2/9`$ on $`[0,4]`$ and $`h(z)\ge(z-1)^2/5`$ on $`[0,2]`$, including zero by continuity. For equal sizes the first inequality gives $`\mathbb E[x\log y]\ge(1-\delta)e_{1j}/9`$ by (2).

For unequal sizes $`0\le y\le2`$. The second inequality and $`x\le d y`$ give

```math
x\log y\ge x(y-1)-\tfrac45 d(y-1)^2.
\qquad (3)
```

Indeed $`y(y-1-\log y)=(y-1)^2-h(y)`$ for positive $y$. When $`y=0`$ the left side of (3) is zero by convention.

For $`m\ge K`$ the adjacent ratio is

```math
\frac{a_m b_m}{a_{m+1} b_{m+1}}
=\frac{2m(1-2^{K-m-1})}{(m+1)(1-2^{-m})}.
```

This is at least $5/6$ at $`m=K`$ by direct substitution through four and $`m/(m+1)\ge5/6`$ afterward. It is at least one at $`m\gt K`$ since then $`m\ge2`$. Consequently $`d e_{jj}\le(6/5)e_{1j}`$. By (2) and (3),

```math
\mathbb E[x\log y]\ge
(1-\delta-(24/25)(1+32\delta))e_{1j}\ge e_{1j}/32.
```

The same last bound holds for equal sizes. On the support of $x$ all later factors are positive. Apply $`z\ge1+\log z`$ to their product, multiply by $x$ and average. Thus

```math
A/\prod_i a_{m_i}\ \ge\ 1+\frac1{32}\sum_{j=2}^L e_{1j}.
\qquad (4)
```

## An upper bound using the total intersection

Fix its size $c$ and write $`u_i=u_{m_i}(c,r)`$ for the common rank $r$. Only in this section the subscript $i$ denotes a receiver. The normalized conditional product has the expansion

```math
\prod_i u_i=1+\sum_i(u_i-1)
 +\sum_{i\lt j}(u_i-1)(u_j-1)\prod_{h\gt j}u_h.
```

Group the terms by the first two indices carrying a deviation. Each $`u_i`$ lies in $`[0,4]`$ and has mean one. Cauchy–Schwarz and (1) bound the expectation over rank of each summand for $`i\lt j`$ by

```math
16\cdot4^{L-2}(2^c-1)(2^K-1)2^{-m_i-m_j}.
```

Now $`\mu=N\prod_h(m_h/N)\le(m_i m_j/N)(M/N)^{L-2}\le\delta`$. Average over $C$ using $`\mathbb E(2^C-1)\le2\mu`$. Since $`b_m`$ is decreasing,

```math
\begin{aligned}
B/\prod_i a_{m_i}-1
 &\le 32(4M/N)^{L-2}\sum_{i\lt j}e_{ij}\\[0pt]
 &\le 32(L-1)(4M/N)^{L-2}\sum_{j=2}^L e_{1j}\\[0pt]
 &\le \frac1{64}\sum_{j=2}^L e_{1j}.
\end{aligned}
```

The last coefficient is largest at $`L=3`$ because $`4M/N\le1/4096`$. This is strictly smaller than (4).

## Limits of this control

[Tilt.lean](Tilt.lean) checks the two scalar lower bounds on $h$ by the identity $`h(t^2)=(t-1)^2+2t h(t)`$, then (3) including zero and the finite sum step of (4). The rank law, intersection estimates, adjacent ratio and final comparison above are hand deductions. The proof does not establish the dense case. In particular, discarding intersections of size at least two for the lower bound can lose most of the available covariance when the two sample sizes have product much larger than $N$.
