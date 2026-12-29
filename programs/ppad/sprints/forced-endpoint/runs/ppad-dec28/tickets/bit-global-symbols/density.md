# Exact cost outside a set of logarithmic density zero

For fixed $n\ge3$ let $`\mathcal E_n`$ be the set of positive residual lengths $k$ for which **some** budget $p$ permits a saving in the [global adaptive game](adaptive.md#the-finite-game-at-any-length). Thus membership means

```math
A_n(k+p,p)\lt C_n(k).
```

Then for $K\ge3$,

```math
\sum_{k\le K,\,k\in\mathcal E_n}\frac{\log k}{k}=O_n(\log K),
\qquad
\sum_{k\le K,\,k\in\mathcal E_n}\frac1k=O_n(1+\log\log K).
```

In particular exact equality holds simultaneously for all call budgets on a set of logarithmic density one. This result permits ordinary covering density tending to infinity. It leaves open individual exceptional lengths. For a bounded ordinary density we already have [eventual equality](eventual.md).

The key implication is a necessary increase in ordinary covering density. Put $`\rho=n/(n-1)`$, $`\gamma=1/\rho`$, $`\alpha=\log n/\log\rho`$, $`c_k=C_n(k)/\rho^k`$. For some $`\eta_n\gt0`$, every sufficiently large $`k\in\mathcal E_n`$ has some $`1\le j\lt k`$ with

```math
\log c_k-\log c_j\ \ge\ \eta_n(1+\log k\log(k/j)).\qquad (1)
```

Here and below unmarked logarithms are natural. The proof uses only the necessary count of whole boxes covered by one leaf. The same increase is necessary whenever a list of length below $`C_n(k)`$ covers at least $`n^k`$ whole boxes in any finite dimension.

## Why (1) suffices

The $c_k$ are nondecreasing by [projection](limit.md). Also $`1\le c_k=O_n(k)`$. For the upper bound take $`\lceil\rho^k(1+k\log n)\rceil`$ independent uniform centres. The expected number of uncovered indices is at most $`e^{-1}`$.

Given $K$, take the largest exceptional $k\le K$ above the fixed cutoff, select its interval $`(j,k]`$ in (1) and continue at or below $j$. The intervals are disjoint and their log-density increases sum to at most $`\log c_K`$. The total weight $`\sum_{j\lt i\le k}(\log i)/i`$ in any interval is at most $`\log k\log(k/j)`$. This proves the first bound. Grouping indices by $`2^a\le\log k\lt2^{a+1}`$ gives the second, since each group contributes at most a constant to the harmonic sum.

A further consequence is ordinary density one of the equality lengths **if** $`\log c_k/\log k`$ converges. Indeed (1) and $`c_k=O_n(k)`$ force $`j\ge b_n k`$ for some $b_n\gt0$. On $`K/2\lt k\le K`$, the disjoint intervals then use total log-density increase $`o(\log K)`$ by the convergence assumption. Each exceptional length there has weight at least $`(\log(K/2))/K`$, so there are $o(K)$ of them. Summing over dyadic intervals proves this extra assertion. No convergence assumption is made in (1).

## An influence estimate for whole boxes

Use the [notation for full lines](fibres.md#the-count-with-a-strict-shortfall) in an active dimension $d$ after stripping constants. Write $`s=|X(P)|`$ and $`\delta=s/n^d\gt0`$. Let $`u_i=1-f_i`$ be the fraction of words of $X(P)$ on singleton lines along position $i$, and $`u=\max_i u_i`$. For $d\ge2$,

```math
u\ \ge\ a_n (1-\delta)\frac{\log d}{d}\qquad (2)
```

with $`a_n\gt0`$. This is a specialization of the product-space influence bound of Grimmett, Janson and Norris, [v2, Theorem 2.3, equation (2.3)](https://arxiv.org/pdf/1207.1780v2#page=4), [journal record](https://doi.org/10.1017/apr.2016.46). The probability of a nonconstant fibre is exactly $`n\delta u_i`$, since each such fibre contains one word. Here is a self-contained fourth-moment proof for this use.

Take the uniform product, an orthonormal basis in each position consisting of the constant one and mean-zero functions, and the corresponding product basis. Degree counts nonconstant factors. For any function $G$ of degree at most $L$,

```math
\|G\|_4^2\le(4n)^L\|G\|_2^2.
```

Indeed, on one position write $`G=b+V`$ with $V$ centred and $`\mathbb E V^2=z^2`$. Since $`|V|\le\sqrt n\,z`$, the fourth moment is at most $`b^4+8b^2z^2+3nz^4\le (b^2+4nz^2)^2`$, using $`4|b|\sqrt n\,z^3\le2b^2 z^2+2nz^4`$. In the last coordinate of a product let $b$ and the nonconstant coefficients be functions of the other coordinates. Apply the one-coordinate inequality conditionally, then the triangle inequality in $L^2$ to $b^2$ and the squared coefficients. Induction gives the displayed bound since the nonconstant coefficients have degree at most $L-1$ and their squared norms plus that of $b$ sum to $`\|G\|_2^2`$. Constants give the base case.

Put $`F=1_{X(P)}`$ and let $`G_i=F-\mathbb E_i F`$, where $`\mathbb E_i`$ averages position $i$ alone. Its support has probability $`n\delta u_i`$, and $`\|G_i\|_2^2=\delta(1-1/n)u_i`$. For the orthogonal projection $`\Pi_L`$ onto degrees through $L$, Hölder's inequality applied to $`\langle G_i,\Pi_LG_i\rangle`$ gives

```math
\|\Pi_LG_i\|_2^2\le(4n)^L\sqrt{n\delta u_i}\,\|G_i\|_2^2.
```

Indeed $`\|G_i\|_{4/3}\le(n\delta u_i)^{1/4}\|G_i\|_2`$, and the fourth-moment bound applies to the projection. Each nonconstant coefficient of $F$ occurs in as many $G_i$ as its degree. Splitting the variance at degree $L$ therefore gives

```math
\delta(1-\delta)\le
\left((4n)^L\sqrt{n\delta u}+\frac{1}{L+1}\right)\sum_i\|G_i\|_2^2.
```

If $`u\ge d^{-1/2}`$ the desired bound already holds for an appropriate constant. Otherwise take $`L=\lfloor\log d/(8\log(4n))\rfloor`$. The bracket is $`O_n(1/\log d)`$. The sum is at most $`d\delta u`$, proving (2).

## A local bound on efficiency

Let $`E_m`$ be the maximum of $`e=s/m^\alpha`$ over all dimensions with list size $m$, as in [the limit proof](limit.md#how-efficiently-can-a-list-cover-whole-boxes). We use $`E_m\le1`$ and the replacement bound

```math
e\le\delta^{1-\alpha}c_d^{-\alpha}.
```

Suppose (1) fails in the sense that there are arbitrarily large bad lengths along a sequence for which

```math
b_k=\max_{1\le j\lt k}\frac{\log c_k-\log c_j}{1+\log k\log(k/j)}
\ \longrightarrow\ 0.
```

Such a sequence would exist if no fixed positive $`\eta_n`$ worked eventually. Along this sequence, for every fixed $B\gt0$ we claim

```math
E_m\le(1+o(1))c_k^{-\alpha}
\quad\text{uniformly for }\ |\log m-k\log\rho|\le B k/\log k.\qquad (3)
```

Take $`\lambda=\max\{\sqrt{\log k},\alpha b_k\log k\}=o(\log k)`$. It suffices to consider $`E_m\ge c_k^{-\alpha}`$. Choose $r\le m$ maximizing $`E_r\log(r+1)^\lambda`$. Then

```math
\log(r+1)\ge c_k^{-\alpha/\lambda}\log(m+1)=k^{1-o(1)}.
```

Also $`E_r\ge E_m\ge c_k^{-\alpha}`$. Choose a maximizing list at size $r$ and let $D$ be its varying dimension. The power bound and $`c_k=O_n(k)`$ give $`D\ge\log_n(E_r r^\alpha)\ge\log_\rho r-O_n(\log k)`$.

Every varying column of this list has digit frequencies within $`O_n(\lambda/\log r)`$ of uniform and its singleton fraction is $`O_n(\lambda/\log r)`$. We give the details since the exponent now grows with $k$. At child size $`1\le v\lt r`$ the count relative to the parent's is bounded by

```math
(v/r)^\alpha\left(\frac{\log(r+1)}{\log(v+1)}\right)^\lambda.
```

For any fixed small $`\xi\gt0`$ this is at most $`(v/r)^{\alpha-\xi}`$ for large $k$. For $`v\ge\sqrt r`$ use the derivative of $`\lambda\log\log(v+1)`$ with respect to $`\log v`$, at most $`2\lambda/\log r=o(1)`$. For smaller $v$, the logarithm of the correction is at most $`O(\lambda\log\log r)=o(\log r)`$ whereas $`\log(r/v)\gt(\log r)/2`$.

For largest multiplicity $H$ in a varying column put $`x=1-H/r`$. The [section bound](capacity.md#counting-in-any-dimension) now gives $`1\le\Phi_{\alpha-\xi}(x)`$ with $`\Phi_a(x)=(n-1)x^a+(1-x/(n-1))^a`$. Choose $`\xi`$ small enough that $`\alpha-\xi\gt1`$ and $`\Phi_{\alpha-\xi}(\gamma/2)\lt1`$. Strict convexity gives $`x\gt\gamma/2`$. Every deletion thus retains at least $`\gamma r/2`$ rows, and the logarithmic correction is at most $`1+O_n(\lambda/\log r)`$. Reapplying the section bound at exponent $`\alpha`$ and using the chord of $`\Phi_\alpha`$ on $`[\gamma/2,\gamma]`$ gives $`\gamma-x=O_n(\lambda/\log r)`$. This bounds all digit deviations by summing the frequencies. The projected counts after the $n$ deletions sum to at most $`(1+O_n(\lambda/\log r))s`$ because $`\gamma^\alpha=1/n`$. The line count gives at least $`s(1+(n-2)u_i)`$, proving the singleton claim.

By [conditional entropy](fibres.md#the-count-with-a-strict-shortfall) we have $`D(1-O_n(\lambda/\log r))\le\log_n s\le\log_\rho r`$. Together with the lower bound on $D$, this gives $`D=\log_\rho r+O_n(\lambda+\log k)`$ and $`\log D\sim\log k`$. Now (2) implies $`1-\delta=O_n(\lambda/\log D)=o(1)`$. Random replacement yields $`E_r\le(1+o(1))c_D^{-\alpha}`$.

By the choice of $r$,

```math
E_m\le(1+o(1))c_D^{-\alpha}\left(\frac{\log(r+1)}{\log(m+1)}\right)^\lambda.
```

If $D\ge k$ this suffices by monotonicity. If $D\lt k$, the ratio to the power $`\lambda`$ is $`(1+o(1))(D/k)^\lambda`$. Indeed the relative errors in replacing the two logarithms by $`D\log\rho`$ and $`k\log\rho`$ are $`O_n((\lambda+\log k)/D)`$ and $`O_{n,B}(1/\log k)`$, both $`o(1/\lambda)`$. Finally

```math
(c_k/c_D)^\alpha\le \exp(\alpha b_k)(k/D)^{\alpha b_k\log k}.
```

Since $`\lambda\ge\alpha b_k\log k`$, this proves (3).

## A contradiction in a short sequence of projections

At a bad length choose a list of least size $`m\lt C_n(k)`$ violating $`s\le n^k m/C_n(k)`$. Such a list exists by the [fixed-witness necessity](capacity.md#a-necessary-covering-by-lists). Its dimension after stripping constants is $`d\ge k+1`$ by replacement. The power bound gives $`m^{\alpha-1}\gt n^k/C_n(k)`$, hence $`\log m=k\log\rho+O_n(\log k)`$. Its efficiency is at least $`c_k^{-\alpha}`$.

Every varying column leaves at least a fixed fraction of the rows on deleting its most frequent digit. Indeed, write $a$ for the remaining size, so the second most frequent digit has count at least $`a/(n-1)`$. By minimality on that second deletion and the section formula,

```math
(n-1)^2 E_a a^{\alpha-1}\gt n^k/C_n(k).
```

First use $`E_a\le1`$ to get $`\log a=k\log\rho+O_n(\log k)`$. Then apply (3) to get $`(a/m)^{\alpha-1}\ge (1-o(1))/(n-1)^2`$. Thus we can fix $`\epsilon\gt0`$ as in the [balanced projection argument](eventual.md#one-step-preserving-all-other-positions).

Take $`T=\lfloor k/\log k\rfloor`$ steps. At each step use the least full position and the child of largest efficiency. Throughout this interval all lists reached, and their projected children, are in (3) for a fixed large $B$. More explicitly, start with the exclusion of frequencies above $`1-\epsilon`$. While it holds, a step retains at least $`\epsilon`$ of the rows, which gives the requisite logarithm window even after $T$ steps. In the balanced projection argument divide all efficiencies by $`c_k^{-\alpha}`$. The current scaled efficiency is at least one and (3) bounds child efficiencies by $`1+o(1)`$. Exactly the same convexity estimate thus forces uniform frequencies up to $o(1)$ at **every** varying position. The exclusion passes to each child, since its maximum frequency is at most $`1/(n-1)+o(1)`$. No other varying position is lost.

For clarity, with $`\Delta_i`$ the greatest frequency minus $1/n$ at the selected position and $`u_i`$ the largest singleton fraction at step $i$, the [one-step inequality](eventual.md#one-step-preserving-all-other-positions) gives

```math
\sum_{i=0}^{T-1}(\Delta_i+u_i)\le K_n\log(e_T/e_0)=o(1).
```

It uses only the chord bound and counts at the same step, so normalization does not change it. Since $`m_{i+1}\le(\gamma+(n-1)\Delta_i)m_i`$, summing log corrections gives $`m_i\le(1+o(1))c_k\rho^{k-i}`$. By (3), $`s_i\le(1+o(1))n^{k-i}`$. But $`d_i\ge k+1-i`$, so $`\delta_i\le(1+o(1))/n`$. Also $`d_i(1-u_i)\le\log_n s_i`$ by entropy, hence $`d_i\sim k`$ uniformly. Now (2) gives $`u_i\ge c'_n\log k/k`$ for some $`c'_n\gt0`$. The sum over $T$ steps cannot tend to zero. This contradiction proves (1) and both weight bounds.

The record comparison and projection argument are hand proofs. Neither the initial list nor its projected descendants have to be optimal ordinary covers. This distinction is essential when $`c_k`$ may diverge.
