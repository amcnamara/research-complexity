# A width bound for individual dense cuts

Use the [individual predicate model](limits.md), and let $`\rho=|X|/2^N`$ be its yes density. The following estimates hold already for the ordinary rank of any real approximation $B$ of width $r$.

```math
 \begin{aligned}
 r&\ge N-16(\alpha\epsilon)^2-64\ln\frac1{\rho(1-\rho)},\\[0pt]
 r&\ge N-2-4(\alpha\epsilon)^2\quad\text{if }\rho=1/2.
 \end{aligned} \qquad (8)
```

In particular the linear lower scale holds for both classes of density at least $`2^{-o(N)}`$, uniformly even as $\alpha$ tends to one. A predicate with a single yes word need only pay one term. This argument does not require a common approximant or any hardness hypothesis.

## Complementary second moments

Let $m=2^N$. Make a matrix $S$ with row $x$ given by

```math
 m^{-1/2}(1,(-1)^{x_1},\ldots,(-1)^{x_N}).
```

Write $S_X,S_Y$ for its restrictions. By orthogonality the Gram matrices are $`Q=S_X^\top S_X`$ and $`I-Q=S_Y^\top S_Y`$. Each eigenvalue $\lambda_i$ of $Q$ belongs to the unit interval. Now

```math
 (M-\epsilon J)/m
 = \left((N+1)/2-\epsilon\right)J/m-S_X S_Y^\top/2 .
```

After subtracting the displayed constant term from $B/m$, we get an approximation of rank at most $r+1$ to the last term, with squared Frobenius error at most $`(\alpha\epsilon)^2\rho(1-\rho)`$. The squared singular values of that term are $`\lambda_i(1-\lambda_i)/4`$, ignoring zeros. Indeed an orthonormal eigenbasis mapped by $S_X$ and by $S_Y$ gives orthogonal families on each side, with squared norms $\lambda_i$ and $1-\lambda_i$.

If $g$ eigenvalues satisfy $`\lambda_i\ge\rho/2`$ and $`1-\lambda_i\ge(1-\rho)/2`$, each corresponding squared singular value is at least $`\rho(1-\rho)/16`$. On their right singular subspace at least $g-r-1$ directions are lost by the approximating map. Summing the squared loss on an orthonormal basis of that kernel shows $`r\ge g-1-16(\alpha\epsilon)^2`$.

## Bounding the exceptional dimensions

For independent uniform signs $\xi$ and an orthogonal projection $P$ of rank $k$, we will use the estimate

```math
 \mathbb E\exp(-t\xi^\top P\xi)\le
 \exp((-t+4t^2)k),\qquad t=1/16 . \qquad (9)
```

Here is the argument, using the decoupling and Gaussian comparison from [Rudelson and Vershynin, v3, proof of Theorem 1.1](https://arxiv.org/pdf/1306.2872v3#page=3). The diagonal contribution is exactly $k$. Write the off-diagonal sum as four times the expectation of $`\xi_A^\top D\xi_{A^c}`$ over a uniform subset $A$, where $D=P_{A,A^c}$. Each ordered cross pair has inclusion probability $1/4$. Apply Jensen to the exponential and fix $A$. Averaging first over $\xi_A$ via $`\cosh u\le\exp(u^2/2)`$ gives an upper bound on the off-diagonal exponential moment of

```math
 \mathbb E\exp(8t^2\lVert D\xi_{A^c}\rVert_2^2)
 =\mathbb E\exp(4t z^\top D\xi_{A^c})
 \le \mathbb E\exp(8t^2\lVert D^\top z\rVert_2^2),
```

where $z$ is an independent standard Gaussian vector on $A$. The final inequality averages over the remaining signs. The Gaussian integral equals $`\prod_j(1-16t^2s_j^2)^{-1/2}`$ for singular values $s_j$ of $D$. Since $P^2=P$,

```math
 DD^\top=P_{A,A}-P_{A,A}^2 .
```

This positive semidefinite matrix has at most $k$ nonzero eigenvalues, all at most $1/4$. Hence the logarithm of the product is at most $`16t^2\sum_j s_j^2\le4t^2 k`$ by $`-\ln(1-u)\le2u`$ for $`0\le u\le1/2`$. This proves (9).

Take a uniform cube word and multiply its entire unscaled sign row by an additional independent uniform sign. The result is uniform on all $N+1$ signs and its outer square is unchanged. Conditioning on a yes word, the second moment is $Q/\rho$. Take $P$ to project onto the $k$ directions with $\lambda_i\lt\rho/2$. Conditional mean of $\xi^\top P\xi$ is at most $k/2$. Jensen and (9) give

```math
 \rho\exp(-tk/2)\le\exp((-t+4t^2)k),
 \qquad k\le64\ln(1/\rho).
```

Apply the same argument to the no words with $I-Q$. This gives $`g\ge N+1-64\ln(1/(\rho(1-\rho)))`$ and proves the first bound in (8).

## Balanced case

The diagonal of $Q$ is $\rho$. Its off-diagonal entries are the Walsh coefficients of the yes indicator on singletons and pairs, each counted twice. Parseval gives

```math
 \sum_i(\lambda_i-\rho)^2=\lVert Q-\rho I\rVert_F^2
 \le 2\rho(1-\rho).
```

At $\rho=1/2$ each product $`\lambda_i(1-\lambda_i)`$ equals $`1/4-(\lambda_i-1/2)^2`$. Thus removing at most $r+1$ singular directions leaves squared Frobenius mass at least $`(N-r)/16-1/8`$. A rank at most $r+1$ approximation loses at least this much by the singular value bound for Frobenius approximation. Comparing with $`(\alpha\epsilon)^2/4`$ gives the second bound in (8).
