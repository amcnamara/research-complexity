# Resolving much smaller distances

The [single count lemma](projection.md) uses polynomial resolution. To cover a wide central band of even sizes within the same budget as the sign changes, we will need exponentially finer resolution. Here is the strengthened form used below. The key is to keep independent signs at several scales, so every high frequency has one component in the range of the earlier moment proof.

## Statement

Write $`s=n^{1/80}`$. In [the sampling setup](projection.md#statement) use the new parameters

```math
 k=\lfloor s^{22}\rfloor,\qquad T=\lceil n/k\rceil,\qquad
 d=\lceil 6k/\ln n\rceil,\qquad a_j=n^{-j}\quad(0\le j\le d).
```

Use **the same selected tags** in all blocks. Give each block a separate list of signs. Let $`Z_j=S_j/\sqrt{N_X}`$ be the single counts and set

```math
 Z=\sum_{j=0}^d a_j Z_j,\qquad
 \tau=e^{-4k},\qquad v^2=\tau^2+\sum_{j=0}^d a_j^2 .
```

There is polynomial-length advice, fixed before choosing any restrictions, such that the following hold simultaneously. Use either law, any fixed margin $`\delta`$ as before, and any membership monomial $m$ with or without the odd-size mask. Write $`\phi_b`$ for the normal density of standard deviation $b$. For some $`c_\delta\gt0`$ there is a real polynomial $`p_m`$ of degree at most $`4T`$ with

```math
 \sup_{y\in\mathbb R}
 \left|\mathbb E_\pi m(X)\phi_\tau(y-Z_X)-\phi_v(y)p_m(y)\right|
 \le e^{-c_\delta n}.                                      \qquad (1)
```

For the unmasked constant, $`p_1=1+O(e^{-\Omega_\delta(k)})`$ on $`[-n,n]`$. Also $`|Z_j|\le n^2`$ and $`\mathbb E_\pi Z^{2b}\le (32b)^b`$ for every integer $`1\le b\le n^{2/3}`$. In particular (1) extends to any real multiplier of coefficient norm $M$ with error at most $`M e^{-c_\delta n}`$, keeping the optional mask. Corrections and representatives can depend on every advice bit.

## What remains valid for a single block

The [selection, overlap and private sign estimates](projection.md#preparing-the-sample) use $`\ln n=o(k)`$, $`T\ln n=o(n)`$, $`kT\ge n`$ and $`k=o(n)`$, all valid here. Take $`p=2n^2`$ and independent blocks of $`2pn^{24}`$-wise independent signs. The [moment transfer and union bounds](projection.md#polynomial-advice-and-simultaneous-control) give the simultaneous individual bounds even after a union over all blocks. The moment claim for $Z$ follows by the triangle inequality since $`\sum_j a_j\le 2`$.

In particular for any fixed complex mask of modulus at most one, the average of the high part at a **fixed** frequency of modulus at most $`n^7`$ has sign-space $`p`$-norm $`e^{-\Omega_\delta(n)}`$. The proof of (5) there used only the modulus of the mask. This estimate is prior to the union bound. It does not give simultaneous control over arbitrary masks.

## High frequencies

For $`n^7\lt |t|\le e^{5k}`$, take the first $j$ with $`|a_jt|\le n^7`$, so $`|a_jt|\gt n^6`$. Condition on all **other** sign lists. The phase from the other blocks times $m$ is a fixed mask of modulus at most one. Apply the preceding high-part estimate to block $j$ and then remove the conditioning. At this frequency the low parts of that block are negligible pointwise on the event $`|Z_j|\le n^2`$. In the [sine and cosine formula](projection.md#polynomial-advice-and-simultaneous-control), $`|\cos(a_jt/\sqrt{N_X})|^{N_X-r}\le e^{-(a_jt)^2/4}`$ for $`r\lt T`$ and large $n$. The other factors together cost at most $`e^{O(T\ln n)}`$. Thus at each tested frequency the full masked characteristic function is exponentially small, except for the large-count event and failure probability $`e^{-\Omega_\delta(np)}`$ from Markov.

## Low frequencies

For $`|t|\le n^7`$ expand the product of the block exponentials under fully independent signs and keep **total** degree below $T$. A homogeneous part of degree $r$ is $`i^r`$ times a real polynomial and has second norm at most one. For each vector of block degrees $`(r_0,\ldots,r_d)`$ its coefficients have equal modulus across the supports with these degrees. For an isolated point in a tuple the shared fraction is at most $`\eta=p e^{-\Omega_\delta(k)}`$ in every block. Projecting onto the shared signs retains at most the fraction

```math
 \prod_j\eta^{r_j}=\eta^r
```

of the squared second norm. This proves the same (3) and (4) as [for one block](projection.md#high-sign-degrees). Applying the identical isolated-point and forest estimates proves (5) for total degree at least $T$.

The Taylor replacement there applies to the full exponential of the sum. Indeed at $`J=n^{24}`$ the sign-space norm $`\|Z\|_{Jp}`$ is at most $`2\sqrt{Jp}`$ by the individual bounds. The new remainder costs at most $`(2e n^7\sqrt{p/J})^J`$. The replacement is polynomial of total degree below $J$ and the required moments agree by independence across blocks and the stated independence within each block.

Let $`N=N_X`$ and use the normalized elementary symmetric coefficients $`E_{j,r}`$ of [the single-block expansion](projection.md#polynomial-advice-and-simultaneous-control). Multiply the low sum by $`\exp(t^2\sum_j a_j^2/2)`$. The result is

```math
 \exp\left(\sum_j ((a_j t)^2/2+N\log\cos(a_jt/\sqrt N))\right)
 \sum_{\sum r_j\lt T}
 \prod_j E_{j,r_j}(X)(i\sqrt N\tan(a_jt/\sqrt N))^{r_j}.
```

On $`|t|\le R_0=2^{k/16}`$ the exponential has modulus at most two, since $`\sum_j a_j^4\le 2`$. For total degree $r$ there are at most $`(d+1)^r`$ vectors of degrees, and $`\prod_j |E_{j,r_j}(X)|\le(e^2 n^2)^r`$ using the bound for the nonzero degrees alone. Hence the supremum is at most $`2T(2(d+1)e^2 n^2R_0)^T`$. Taylor truncation at $`4T`$ again costs $`e^{-\Omega(n)}`$ for $`|t|\le n^7`$.

## Simultaneity and inversion

Use the same mesh of spacing at most $`e^{-2n}`$, now on $`[-e^{5k},e^{5k}]`$, including the frequency boundaries. The count of tests remains $`\exp(O(n^2))`$. The union bound, extension from endpoint biases and slow diagonal choice of margins are as [in the single-block proof](projection.md#polynomial-advice-and-simultaneous-control). The derivative of the true characteristic function is bounded by $`2n^2`$ on the large-count complement. On the low-frequency interval the approximating polynomial times its Gaussian has derivative bounded by $`e^{o(n)}`$ there. Indeed for its degree $l$ coefficient before the Gaussian the terms of total sign degree $r$ vanish unless $`r\le l`$ and after summing over vectors cost at most $`2(2(d+1)e^2 n^2)^r R_0^{r-l}`$ by Cauchy. Thus both estimates extend from the mesh. On the high-frequency interval use just the bound on the true function and the negligible Gaussian polynomial tail.

Multiplication by $`e^{-\tau^2t^2/2}`$ makes the integral outside this range negligible, since $`\tau e^{5k}=e^k`$. The length of the range is $`e^{o(n)}`$. Inverting as [before](projection.md#a-polynomial-times-a-normal-density) gives (1) with the stated $v$.

Finally repeat the [unmasked coefficient test](projection.md#relative-estimate-for-the-unmasked-density) for each degree vector. Products of the $`E_{j,r_j}`$ have second norms at most one and cross moments bounded by normalized overlap to the power $`\sum r_j`$ by independence. The bound on the analytic factor is again $`2^{r+1}R_0^{r-l}`$. There are at most $`(d+1)^r`$ vectors, costing $`e^{O(r\ln n)}`$ in summation. This is absorbed in $`e^{-\Omega_\delta(\min(kr,n))}`$ for $`1\le r\lt T`$. The constant vector gives constant coefficient one and the same decaying tail. This proves the relative statement.
