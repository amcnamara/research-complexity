# A signed estimate after discarding columns

Use $`U,\pi_t,\pi,W,P_d`$ from the [erasure coupling](channel.md). The law $`\nu`$ on full sign words need not be uniform. For constants $`0\lt\delta,\eta\lt1`$ and $`C\ge1`$ take $`K=\lfloor\delta N\rfloor`$ and $`h=\lfloor\eta N\rfloor`$. Assume

```math
\nu[x_I=z]\le C2^{-|I|}\quad(|I|\le K),
\qquad
\mathbb E_\nu x_S=\mathbb E_\nu x_{\gamma S}\quad(|S|\le K)
\qquad (5)
```

for every pattern $z$ and every permutation $`\gamma`$ within each of $`m=o(N)`$ given blocks. Here $`x_S=\prod_{i\in S}x_i`$. The second condition is invariance under the product of the within-block permutation groups.

For some $`d=\lfloor\tau N\rfloor`$ with constant $`\tau\gt0`$, use the signed bilinear form

```math
T(f,g)=\mathbb E_\nu[f P_d Wg].
```

The projection is taken **under the uniform law on full words**, even though the pairing uses $`\nu`$. For all row events $A$ of mass $`\alpha=\nu(A)`$ and column events $F$ of omitted mass $`\epsilon=1-\pi(F)`$,

```math
T(1_A,1_F)\ge
\alpha-\sqrt{\alpha}\left((2C\epsilon)^{1/4}+e^{-\Omega(N)}\right).
\qquad (6)
```

For any $i$ and $`b\in\{-1,1\}`$ and any real $`f,g`$ supported respectively on $`x_i=b`$ and $`y_i=-b`$,

```math
|T(f,g)|\le e^{-\Omega(N)}\|f\|_{2,\nu}\|g\|_{2,\pi}.
\qquad (7)
```

In particular, one can remove a small **constant** mass from both sides, still needing an exponential partition for directional disagreement. The proof uses neither exact pairwise uniformity nor a new row witness. The signed kernel can depend on the block partition. It generally is not diagonal in the sign characters.

## What the orbit estimate gives

Let $`\sigma`$ be the average of $`\nu`$ under the block permutations and $`Q=\prod_j(n_j+1)`$ where $`n_j`$ are block sizes. Then $`\ln Q\le m\ln(1+N/m)=o(N)`$. Symmetrization preserves the cap. Use SYNTH's [orbit calculation at this pin, equation (3)](https://github.com/amcnamara/research-complexity/blob/7816419be568dc73e3548180d1a8a353ef882147/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-comparison/comparison.md#a-sufficient-regime-without-exact-independence). Let $`D_j`$ be the absolute sign sum in block $j$. Keep the submeasure $`\sigma_0`$ on $`\sum_j D_j\le K`$, with density $`a=d\sigma_0/dU`$. The estimates used here are

```math
0\le a\le C Q,\qquad
\|\sigma-\sigma_0\|_1\le C Q e^{-K^2/(4N)} .
\qquad (8)
```

Indeed on a kept type, prescribing $`D_j`$ majority signs per block leaves each remaining count balanced. That type has conditional probability at least $`1/Q`$ under $U$. The cap and uniformity of $`\sigma`$ inside the type give the first bound by conditioning in the other order. On an omitted type prescribe $`t_j\le D_j`$ majority signs in each block, with $`\sum_j t_j=K`$. The likelihood ratio of that pattern given the type against $U$ is at least $`\exp(\sum_j t_j^2/(4n_j))\ge e^{K^2/(4N)}`$, by the product of the successive factors $`1+(D_j-\ell)/(n_j-\ell)`$ for $`0\le\ell\lt t_j`$. The cap bounds each type mass and there are at most $Q$ types.

Choose $`0\lt2\tau\lt\delta`$ small enough that $`M=\sum_{i\le d+1}\binom Ni\le e^{\delta^2 N/8}`$ for large $N$. Every polynomial $H$ of sign degree at most $`d+1`$ satisfies

```math
\|H\|_{2,\nu}^2=\|H\|_{2,\sigma}^2
\le \left(CQ+MCQe^{-K^2/(4N)}\right)\|H\|_{2,U}^2.
\qquad (9)
```

The equality uses (5) through degree $`2d+2`$. On omitted types use $`\|H\|_\infty^2\le M\|H\|_{2,U}^2`$ by expansion in the orthonormal sign characters. In particular the contribution of the omitted types to the square is exponentially small for bounded uniform norm. The subexponential factor in (9) alone could swamp a constant trimming error. The next step avoids it.

## Sending the symmetric submeasure through two steps

Let $b$ be the density relative to $`\pi_q`$ after the first **two** steps of $W$ starting from $`\sigma_0`$. We claim

```math
\|b\|_{2,\pi_q}^2\le 2C+e^{-\Omega(N)} .
\qquad (10)
```

Expand the count function $a$ orthogonally under $U$ as $`\sum_{S\subseteq[m]}a_S`$, using constants outside $S$ and centered count functions in each block of $S$. This is the product of the constant and mean-zero decompositions in the separate blocks. Write $`E_S=\|a_S\|_2^2`$ and $`n(S)=\sum_{j\in S} n_j`$. Two properties will be used.

* $`\sum_S E_S=\|a\|_2^2\le CQ`$ by (8) and mass at most one.
* For every block collection $J$ with $`n(J)\le K`$, we have $`\sum_{S\subseteq J}E_S\le C`$. Indeed averaging over the other blocks leaves precisely the terms supported on $J$. The resulting density on the **whole words in those blocks** is at most $C$ because $`\sigma_0\le\sigma`$ and (5) holds for every pattern on their union. Its mean is at most one.

Under the two steps the summands still lie in mutually orthogonal count spaces indexed by $S$. The square norm of each image is at most $`E_S\prod_{j\in S}\lambda_{n_j}^2`$. For example expand in orthonormal bases on the other blocks and apply the one-block norm bound to each coefficient before moving to the next block.

Fix $`\theta=\delta/32`$. By (1) choose a constant $`n_*`$ so that $`n\ge n_*`$ implies $`\lambda_n^2\le\min(\theta,e^{-2a_0 n})`$ for some $`a_0\gt0`$. Include all smaller blocks deterministically in a random collection $J$. They contain at most $`n_*m=o(N)`$ sites. Include other blocks independently with probability $`\theta`$.

For $`n(S)\le K/2`$, conditional on $`S\subseteq J`$ the expected added size from other large blocks is at most $`\theta N`$. For large $N$ the small blocks contribute at most $`K/4`$, and Markov's inequality gives conditional probability at least $`1/2`$ of $`n(J)\le K`$. Therefore

```math
\prod_{j\in S}\lambda_{n_j}^2
\le 2\Pr[S\subseteq J,\ n(J)\le K].
```

Multiply by $`E_S`$ and sum. The second property bounds this part by $2C$ after averaging. For $`n(S)\gt K/2`$ the large blocks in $S$ have total length greater than $`K/4`$. Their product of squared contractions is at most $`e^{-a_0 K/2}`$. The first property bounds this part by $`CQe^{-a_0 K/2}`$. This proves (10). No regularity of the sequence of block lengths is required.

## Transferring the error on trimmed columns

Take $`H=1-P_dW1_F`$ and $`Z=1-W1_F`$. Then $`0\le Z\le1`$ since a dropped outcome counts as a failure. Under $`\sigma_0`$, (4) and (8) give

```math
\|H-Z\|_{2,\sigma_0}
\le\sqrt{CQ}(1-p)^{(d+1)/2}=e^{-\Omega(N)}.
```

Under $`\pi_q`$ the conditional probability of failure at step 3, including an output outside $F$, has mean $`1-r\pi(F)\le\epsilon+e^{-\Omega(N)}`$. Its square is at most itself. Integrating it against $b$ and using (10) now gives

```math
\|Z\|_{2,\sigma_0}^2
\le\mathbb E_{\sigma_0} Z
\le\sqrt{2C\epsilon}+e^{-\Omega(N)}.
```

Here the expectation denotes integration against the submeasure without renormalizing. The omitted-type contribution to $`\|H\|_{2,\sigma}^2`$ is exponentially small by (9), since $`\|H\|_{2,U}\le2`$. Consequently

```math
\|1-P_dW1_F\|_{2,\nu}
=\|H\|_{2,\sigma}\le(2C\epsilon)^{1/4}+e^{-\Omega(N)} .
```

Cauchy–Schwarz against $`1_A`$ proves (6). It is the square of the **projected error** that moves between the two laws. We have made no invariance assumption on $A$, on $F$, or on any private list. In particular $`\sigma`$ need not be supported on the original rows.

## Directional cancellation

Suppose $g$ is supported on $`y_i=-b`$. At every full word offering $`x_i=b`$, the function $Wg$ vanishes by compatibility. Hence

```math
\|\mathbf1_{x_i=b}P_d Wg\|_{2,U}
\le\|(P_d-1)Wg\|_{2,U}
\le (1-p)^{(d+1)/2}\|g\|_{2,\pi}.
```

The restricted projection on the left has sign degree at most $`d+1`$. Apply (9) and Cauchy–Schwarz against $f$ to prove (7). This uses the preliminary independent erasures on arbitrary functions. Only the estimate for the signed mass after trimming needed the additional mixing of the count functions.

The same argument permits an exponentially small bound on each moment difference between $`\nu`$ and $`\sigma`$ through degree $`2d+2`$, with the cap unchanged. Reduce $`\tau`$ so that the product of this bound and $M$ is exponentially small. Indeed the error in a squared polynomial integral is at most that moment bound times the square of the coefficient one-norm, at most $M$ times the uniform squared norm times the bound. This affects (6) by exponentially small terms and preserves the exponential estimate in (7).
