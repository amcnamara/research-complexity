# Uniform control of the shifted collision matrices

This proves [the estimates leading to (4) and (6)](flexible.md). All asymptotic constants are independent of the outside sets, including empty or full sets. Keep $`d\to\infty`$, $`d^2\le(3-\epsilon)n\log n`$, $`0\lt\epsilon\lt3`$, $`t=d-1`$, $`N=n+d-2`$, $`\lambda=d/\sqrt n`$, $`L=\sqrt{\log d}`$ and $`W=\sqrt{\log\log d}`$. In particular

```math
\lambda=O(L),\qquad
\lambda^2/6\le (1-\epsilon/3)\log d+O(1).
```

For $`d\ge\sqrt n`$ use $`\log n\le2\log d`$ and for smaller $d$ use $`\lambda\le1`$.

For each fixed box let $`z_{i\ell}\in\{-1,1\}`$ be its $N$ by $n$ sign array. Write $`x_i=\mathbb E_\ell z_{i\ell}`$, $`v_i=1+x_i`$ and $`h_{i\ell}=z_{i\ell}-x_i`$. Throughout, averages over a finite index set are uniform. Use normalized permanent $`P(V)=\mathrm{per}(V)/q!`$ in dimension $q$. The full matrices have $`q=N`$ rows and columns. Include all but at most ten hole columns with entries

```math
z_{i\ell}-b_i,\qquad b_i=x_i-r_i/\sqrt n,\qquad
r_i=\eta u h_{ia}+w v_i,
\quad -W\le u\le\lambda+W,\quad \eta=\pm1,\quad |w|\le1.
```

Use column $v$ in the remaining slots, allowing at most ten substitutions by $`\pm h_a`$. The hole $a$ is arbitrary and $w$ can be complex. Weight each value by $`e^{-\lambda u}`$. If **every** full weighted value has modulus below $`d^{-2}`$ then Cauchy's formula on $`|w|=1`$ immediately bounds the weighted derivatives of order $`k=1,2`$ at zero by $`k!d^{-2}`$.

Otherwise we first use **one** large full value to learn about the original, unshifted sign array. We then bound **all** values in this family, including all single-row, single-column minors normalized by $`(N-1)!`$, even at other parameters.

## Large values force most hole columns to be nearly constant

Use the normalized permanent inequality of [Carlen–Lieb–Loss, Theorem 1.1](https://arxiv.org/abs/math/0508096v1) and the pair case of [Roos, Theorem 1.2 (19)](https://arxiv.org/pdf/1906.06176v2#page=7). A [smoothing proof](../ge-surplus/proof.md) and [block convolution proof](../ge-surplus-range/rate.md) are available in the parent results. The former extends to complex entries by taking moduli and the latter uses only triangle and Cauchy–Schwarz on block norms.

In detail let $`c_j`$ be the mean squared modulus of column $j$ of a square matrix. A zero column makes its permanent zero. For disjoint pairs of columns $`(j,k)`$ let $`\rho_{jk}`$ be their Hermitian inner product after normalization in uniform mean square. Then

```math
2\log|P(V)|\le\sum_j(c_j-1)+O(1)
                       -\frac12\sum_{\text{pairs}}(1-|\rho_{jk}|^2). \qquad (9)
```

Indeed the squared normalized permanent after column scaling is at most the product of the squared block norms. For two unit columns $`a,b`$ that norm squared is the mean of $`|(a_i b_s+a_s b_i)/2|^2`$ on distinct rows. Independent rows give $`(1+|\rho|^2)/2`$ and conditioning costs at most $`q/(q-1)`$. Singleton blocks cost one, so the combined conditioning costs $`O(1)`$ in the logarithm. Use $`\log x\le x-1`$ on the remaining factors. We will also use the sharper unpaired bound $`2\log|P(V)|\le\sum_j\log c_j`$.

For the large matrix put $`S=\mathbb E_i x_i^2`$. Since the centered entries sum to zero across all holes, the sum of squared moduli there in row $i$ is $`n(1-x_i^2)+|r_i|^2`$. Omitted and exceptional columns change the total per row by $`O(1)`$. Thus

```math
\sum_j(c_j-1)=-(n-t)S+2t\mathbb E_i x_i+O(L^2).
```

The large weighted value implies $`\log|P(V)|\ge-O(L^2)`$. Using $`\mathbb E_i x_i\le\sqrt S`$ in (9), or completing the square, gives $`S=O(L^2/n)`$. The sum of penalties for **any** pairing is therefore $`O(L^2)`$.

Pair each ordinary $v$ slot with a distinct uniformly sampled surviving hole column. There are $`d+O(1)`$ such slots, fewer than the surviving holes for large $n$. Averaging (9) gives mean $`1-|\rho|^2`$ of order at most $`L^2/d`$ over surviving holes. In mean-square norm $v$ differs from the all-ones vector by $`\sqrt S`$. Each hole column differs from its original sign column by at most $`O(L/\sqrt n)`$ in the same norm. Normalization at most doubles these distances. Hence the absolute correlation differs from $`|\mathbb E_i z_{i\ell}|`$ by $`O(L/\sqrt n)`$, uniformly. With $`p_\ell=(1-|\mathbb E_i z_{i\ell}|)/2`$ and majority signs $`\sigma_\ell`$ we have

```math
\mathbb E_\ell p_\ell=O(L^2/d),\qquad
\mathbb E_a\mathbb E_i|h_{ia}-\sigma_a v_i|
\le 2\mathbb E_a p_a+2\sqrt S=O(L^2/d). \qquad (10)
```

Here restoring the omitted holes costs $`O(1/n)`$ and $`L/\sqrt n=L\lambda/d`$. There is no assumption on the signs or balance of any individual row.


## Column norms keep a quadratic penalty under shifts

Consider any matrix in the family or a minor of the specified kind. Average over its actual rows in this section. The estimates $`S=O(L^2/n)`$ and (10) persist, using the original signs $`\sigma_\ell`$ and counting mismatches on the retained rows. Write $`y=\sqrt n\,\mathbb E_i x_i`$ and $`c=\eta\mathbb E_i z_{ia}`$. Thus $`|y|=O(L)`$ and $`|c|\le1`$.

Set $`A=\mathbb E_i|b_i|^2=O(L^2/n)`$ and $`Y_\ell=\mathbb E_i z_{i\ell}\Re b_i`$. On all holes the column mean squares are $`1+A-2Y_\ell`$. Since $`|Y_\ell|\le\sqrt A`$, restoring any bounded number of omitted holes costs $`o(1)`$ in the sum of logarithms. Taylor expansion gives

```math
\begin{aligned}
\frac12\sum_{\ell=1}^n\log(1+A-2Y_\ell)
&=\frac n2 A-n\mathbb E_i x_i\Re b_i-n\mathbb E_\ell Y_\ell^2
    +O(n A^{3/2})\\[0pt]
&=-\frac n2 S+\frac12\mathbb E_i|r_i|^2
     -n\mathbb E_\ell Y_\ell^2+o(1).
\end{aligned} \qquad (11)
```

The second line uses the exact cancellation in $`|x-r/\sqrt n|^2-2x\Re(x-r/\sqrt n)`$. The $`d+O(1)`$ ordinary slots contribute

```math
\frac{d+O(1)}2\log(1+2y/\sqrt n+S)=\lambda y+o(1)
```

and each exceptional slot has mean square $`1+O(\sqrt S)`$, hence negligible log contribution. All cubic remainders vanish since $`L^3/\sqrt n=o(1)`$.

For the quadratic penalty, apply Cauchy–Schwarz in $i$ and (10) to get

```math
\left|\mathbb E_\ell\sigma_\ell Y_\ell-\mathbb E_i\Re b_i\right|
\le2\sqrt{A\mathbb E_\ell p_\ell}.
```

Here $`p_\ell`$ counts mismatches with the original sign as above. Jensen's inequality yields $`n\mathbb E_\ell Y_\ell^2\ge n(\mathbb E_i\Re b_i)^2-o(1)`$, since $`n A\sqrt{\mathbb E p_\ell}=O(L^3/\sqrt d)`$. Now

```math
\sqrt n\,\mathbb E_i\Re b_i=y-uc-\Re w+O(L^2/\sqrt n),\qquad
\mathbb E_i|r_i|^2=u^2+O(L|w|)+o(1).
```

For the last identity use $`\mathbb E_i h_{ia}^2=1+O(\sqrt S)`$ and bounded $`v_i`$. Applying the unpaired column bound to (11) and using $`nS\ge y^2`$ gives

```math
\log\left(e^{-\lambda u}|P(V)|\right)
\le\frac{(u-\lambda)^2}2-\frac{(y-\lambda)^2}2
                 -(y-uc)^2+O(L|w|)+o(1). \qquad (12)
```

When $`w=0`$ and $`\eta=\sigma_a`$ on the full matrix, $`c=1-2p_a`$. This proves (4). In particular no constant is lost in the endpoint estimate.

## Integrating without paying for the peak twice

Completing the square in (12) gives

```math
\frac{(y-\lambda)^2}2+(y-uc)^2
=\frac{(\lambda-uc)^2}3+\frac32\left(y-\frac{\lambda+2uc}3\right)^2.
```

For $`0\le u\le\lambda`$, the weighted logarithm is at most $`(\lambda-u)^2/6+O(L)+o(1)`$ since $`c\le1`$. On $`[-W,0]`$ bound the quadratic expression by its value at zero plus $`O(LW+W^2)`$ using $`|y|=O(L)`$. On $`[\lambda,\lambda+W]`$ discard the two nonpositive terms. Thus in all cases, including the coefficient circles and the single deletions, the logarithm is at most

```math
\lambda^2/6+o(\log d)\le(1-\epsilon/3+o(1))\log d.
```

For example $`\delta=\epsilon/6`$ gives the asserted $`K=d^{1-\delta}`$ for sufficiently large $d$. The savings against $d$ pays for averaging the slot exchanges in (10). At $`d^2`$ near $`3n\log n`$ the present estimates cease to guarantee this saving. They supply no obstruction to better witnesses.
