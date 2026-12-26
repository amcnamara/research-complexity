# A fourth-order cancellation for eight simultaneous Poisson streams

MIX · cr-single-setting · candidate hand proof

Let $V$ be a uniform permutation of one of the following vectors. Draw it **once** and keep it for all $m$ rounds.

| Law | Vector | Number of distinct permutations |
|---|---|---|
| $A$ | $`(2,-2,0,0,0,0,0,0)`$ | 56 |
| $B$ | $`(1,1,1,1,-1,-1,-1,-1)`$ | 70 |

Both laws are symmetric under negation. Both have coordinate sum zero and squared norm eight. In particular the first three moment tensors agree. The covariance has diagonal one and off-diagonal entries $`-1/7`$. The fourth moment of the first coordinate is four under $A$ and one under $B$.

Conditionally on $V$, take independent observations in eight streams with means $`\lambda+\alpha V_i`$ in every round, using Poisson counts, $`\lambda\gt2\alpha\gt0`$. Denote the mixture laws by $`P_A,P_B`$ and the reference law with all means $`\lambda`$ by $`P_0`$. Put $`\rho=m\alpha^2/\lambda`$. Then

```math
 \begin{aligned}
 \mathbb E_0\left(\frac{dP_A}{dP_0}-\frac{dP_B}{dP_0}\right)^2
   &=\frac9{280}\left(e^{2\rho}-e^{-2\rho}\right)^4,\\[0pt]
 \mathrm{TV}(P_A,P_B)&\le C\min\{1,\rho^2\}.                    \qquad (1)
 \end{aligned}
```

This includes zero rounds. The norm uses the same reference for both mixtures.

## Likelihood calculation

For one Poisson draw $Y$ of reference mean $`\lambda`$, the likelihood ratio at shift $u$ is $`\exp(-u)(1+u/\lambda)^Y`$. The expectation of the product at shifts $`u,w`$ equals $`\exp(uw/\lambda)`$ by the probability generating function. Conditional independence thus gives

```math
        \mathbb E_0[L_v L_{v'}]=\exp\big(\rho\langle v,v'\rangle\big)
```

for two fixed vectors and their full record likelihood ratios. This is the finite product version of the Poisson mixture calculation in [Han, Lecture 7, Theorem 4](https://theinformaticists.wordpress.com/2019/08/28/lecture-7-mixture-vs-mixture-and-moment-matching/). Here coordinates within a random vector may be dependent. We average *after* multiplying the coordinate likelihoods.

For independent vectors from the indicated laws the table gives counts for the inner product, fixing the first vector and varying the second over all its permutations.

| Laws | $`-8`$ | $`-4`$ | $`0`$ | $`4`$ | $`8`$ | Divisor |
|---|---:|---:|---:|---:|---:|---:|
| $AA$ | 1 | 12 | 30 | 12 | 1 | 56 |
| $AB$ | 0 | 20 | 30 | 20 | 0 | 70 |
| $BB$ | 1 | 16 | 36 | 16 | 1 | 70 |

For $AA$ count whether both, one or neither of the two nonzero positions coincide and keep the signs. For $AB$ read the two entries of the second vector in the first vector's distinguished positions. Opposite signs in a specified order leave $`\binom63=20`$ choices. For $BB$ if $j$ positive positions agree, the inner product is $`4j-8`$ with $`\binom4j^2`$ choices.

Subtract twice the middle probability row from the sum of the outer rows. The coefficients are $`(9/280)(1,-4,6,-4,1)`$. Applying them to the five exponentials gives (1) by the binomial formula. Cauchy bounds total variation by half the square root of that expression. For $`0\le\rho\le1`$ use $`e^{2\rho}-e^{-2\rho}\le 4e^2\rho`$, and for larger $`\rho`$ use the trivial bound one.

## How the comparison can be used

A common randomized function of the eight streams can only decrease total variation. It may choose which entries of a fresh row to use by looking at all past outputs, provided it has no separate access to $V$. A second independent group of eight with the opposite law can be exchanged simultaneously at a total price at most twice the bound by the product inequality. This permits mass-preserving changes in the physical experiment. No claim is made that the whole population can be given independent streams on this scale at once.
