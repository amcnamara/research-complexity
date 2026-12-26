# Why random shifts cannot supply the required packing

LIFT · candidate obstruction to [condition (15)](rigidity.md)

Suppose we draw any $`J_n=\exp(o(n))`$ shifted products of two central slices, independently and uniformly with the shifts chosen to land in $C$. Even after seeing them one can neither reweight nor select a subcollection to supply the packing in (15), with probability tending to one. Precisely, the estimates below hold on events of probability tending to one, and **no** sequence from those events admits such a packing along any subsequence. The same obstruction holds for deterministic families satisfying the indicated finite intersection estimates.

This differs from [random placement of a deficit](dispersion.md). Here the approximating law and its deficit can be selected after all the shifts. The hypothesis is instead on the possible expensive labels.

## A bounded number of intersection tests

Put $`\tau=N/m=1/T`$. Write $`\Pr_C`$ for uniform probability in $C$. Suppose for $`1\le j\le602`$, uniformly over distinct indices in the family,

```math
 \Pr_C(S_{i_1}\cap\cdots\cap S_{i_j})=(1+o(1))\tau^j.
 \qquad (18)
```

Unused sets may be given zero multiplicity. Assume (15). Write $`p=\sum_i\lambda_i\mathbf1_{S_i}`$. First remove all terms with $`\lambda_i\gt2`$. Their contribution at a word is at most $`2(p-1)_+`$ since if nonzero it exceeds two. By the first moment in (18), this removes only $`o(T)`$ total multiplicity. It can only increase the fraction of zeros and decrease the excess above one.

**Large multiplicities.** There must be $`o(T)`$ indices of remaining weight at least $`1/300`$. Otherwise retain $`\lfloor cT\rfloor`$ such indices for some fixed $`c\gt0`$ along a subsequence. Let $Y$ count their hits on a uniform heavy word, and let $`Z=\binom{Y}{301}`$. Equation (18) gives

```math
 \mathbb E Z\longrightarrow c^{301}/301!,\qquad
 \mathbb E Z^2=O_c(1).
```

Indeed pairs of index sets with union size $j$ contribute at most a constant times $`T^j\tau^j`$ for $`301\le j\le602`$. By Cauchy the probability that $`Z\gt0`$ stays bounded below by a positive constant. On that event $`p\ge301/300`$. This contradicts (15). Remove these remaining large terms too. They cost $`o(T)`$ in multiplicity because each weighs at most two.

**Small multiplicities.** Continue to denote the reduced coverage by $p$. The first two moments from (18) give

```math
 \mathbb E p=\alpha+o(1),\qquad
 \mathbb E p^2\le\alpha^2+\alpha/300+o(1).
```

The diagonal uses $`\lambda_i^2\le\lambda_i/300`$. At least $`4/225-o(1)`$ of the words have zero coverage. Cauchy with the indicator of positive coverage gives $`\alpha^2\le(221/225)(\alpha^2+\alpha/300)`$. This is false, since $`\alpha=14/75`$ and $`4\alpha/221=56/16575\gt1/300`$. The integer $602$ just makes the contradiction explicit.

The proof even allows uniform $`o(N)`$ symmetric differences between the selected sets and prototypes satisfying (18), with the zero-fraction condition replaced on prototypes by $`\mathbb E_C[p\mathbf1_D]=o(1)`$ for some set $D$ of fraction at least $`4/225-o(1)`$. Indeed the total mean change of coverage is at most $`o(N)\sum_i\lambda_i/m=o(1)`$. Excess above one is one-Lipschitz. Removal can only decrease coverage on $D$. Apply the last Cauchy inequality on the complement of $D$.

## Uniform intersections for independent shifts

Here is a direct local limit proof including the lattice factor. Work in one block for fixed $`j\le602`$. A row of signs $`a_i`$ defining a central slice has product $`(-1)^{\lfloor n/2\rfloor}`$. Write $`v_t=(a_{1t},\ldots,a_{jt})`$ for the column at site $t$. Suppose every possible sign column occurs with frequency $`2^{-j}+o(1)`$. With $`c=n-2\lfloor n/2\rfloor`$, the simultaneous central condition on a uniform word of independent signs $x$ is $`\sum_t v_t x_t=c\mathbf1`$. Its probability is

```math
 (2\pi)^{-j}\int_{[-\pi,\pi)^j}e^{-ic\sum_i\theta_i}
 \prod_{t=1}^n\cos(v_t\cdot\theta)\,d\theta .
```

This follows by integrating each integer frequency. On the torus the common peaks in absolute value have $`v\cdot\theta\in\pi\mathbb Z`$ for every possible column $v$. Taking differences in one coordinate and testing the all-positive column gives the equivalent conditions $`\theta_i\in(\pi/2)\mathbb Z`$ and $`\sum_i\theta_i\in\pi\mathbb Z`$. There are $`4^j/2`$ peaks. At each peak $`\theta_0`$ the integrand is one because the phase is $`\exp(i\theta_0\cdot(\sum_t v_t-c\mathbf1))`$ and each coordinate in parentheses is divisible by four by the row product constraint. The integrands in translated neighborhoods are therefore identical.

Outside disjoint fixed small neighborhoods of those peaks, compactness gives at least one column type with cosine bounded away from one in magnitude. Its frequency is bounded below, giving exponentially small integral. Around zero put $`\theta=y/\sqrt n`$. The matrix $`\sum_t v_t v_t^\top/n`$ tends to the identity by the frequency assumption. Taylor expansion of log cosine gives pointwise limit $`e^{-\|y\|^2/2}`$. In a sufficiently small fixed neighborhood every argument is small, and $`|\cos x|\le e^{-x^2/3}`$ there supplies an integrable Gaussian majorant after scaling. The whole probability is therefore

```math
 (1+o(1))\frac{4^j}{2}(2\pi n)^{-j/2}.
```

Any row hit already forces positive parity. Conditioning on it multiplies the probability by two, yielding $`(1+o(1))(2b_n)^j`$ by the central binomial estimate. The second block has the identical argument. Multiply the two conditional probabilities to obtain (18). The argument is uniform under a common frequency tolerance tending to zero, since any violating subsequence would have the same limiting frequencies.

In each block of the proposed random family, before conditioning on the $j$ row products each pattern count is binomial. The exponential estimate used in [the dispersion calculation](dispersion.md) at any fixed positive frequency tolerance beats the union bound over at most $`2\sum_{j=1}^{602}2^j J_n^j`$ pattern tests. Conditioning on the row products of the selected rows increases each failure probability by at most $`2^j`$. Thus all the deviations are simultaneously $`o(1)`$ with probability tending to one, by letting the tolerance tend to zero sufficiently slowly. This proves the stated obstruction. The constants are asymptotic and no practical sample size is claimed.

**Scope check.** Without holes, averaging every translated central product with equal multiplicity gives constant coverage $`\alpha`$ and no excess above one. Conversely one arbitrary central product copied with multiplicity $`\alpha T`$ leaves many holes but violates the excess bound. Neither size nor individual optimality suffices. Families with substantial dependence among directions, and other near-sharp quadratic components, need not satisfy (18).
