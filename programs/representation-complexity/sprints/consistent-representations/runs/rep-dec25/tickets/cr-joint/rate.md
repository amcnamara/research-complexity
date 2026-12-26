# The number of width-one terms on the reserved blocks

**VALUE · cr-joint · complement to [the receiving test](receiving.md).** Hand derivation, 26 December 2026 UTC. Count the number of scalar squared amplitudes of **individual** tree width one. Allow a different arbitrary tree for each term, arbitrary supports, weights and no precision bound. Joint width of the stacked vector is a different resource. All trains here are static representations. The result gives neither a sample bound nor an efficient search for the shortest list.

A nonzero scalar of width one is a product of single-site functions. Its normalized square is a product law, on any tree. Conversely every product law has such an amplitude. Thus the cost $`M(r,h,\varepsilon)`$ is the minimum number of product components for $r$ independent hidden blocks of length $h$ at whole-word TV at most $`\varepsilon`$. Each term uses $`O(rh)`$ edges including the square. One weight per term suffices, with no further common random variable free.

For $`h\ge2`$ the exact answer is $`2^r`$. The hidden strings suffice. Across the cut taking the first bit of each block versus all remaining bits, each block has probability rank two by nonzero pair covariance. Product rank multiplies and every component contributes at most one.

Fix $`0\lt\varepsilon\lt1`$ and $`h\ge3`$. Then with base-two entropies and the conditional laws in [the block definition](receiving.md#source-and-successful-prediction),

```math
\lim_{r\to\infty}\frac{\log_2 M(r,h,\varepsilon)}{r}
= I(Z;X_1,\ldots,X_h)
= H(P_h)-\lceil h/2\rceil H_2(1/3)-\lfloor h/2\rfloor H_2(1/5). \qquad (1)
```

Here $`H_2`$ is binary entropy. The rate is strictly between zero and one, because the two channels differ and both have full support. For $`h=2`$, replace both crossovers in the conditional entropy by $`(1-1/\sqrt5)/2`$. A fair sign through these two equal channels gives the same unbiased pair of correlation $`1/5`$. For $`h=1`$ one product suffices. If $h$ tends to infinity with $r$ at any speed, the rate tends to one. Indeed projection onto any fixed initial block length per copy preserves product components, and the information in (1) tends to one with that length. Majority guesses the hidden bit with vanishing error by independence given the bit and the uniform positive bias. The binary conditional entropy is bounded by the entropy of the error indicator. The exact construction supplies the upper bound.

## Entropy certificate for unequal channels

Use signs for the observed bits, with conditional means $`\pm a_i`$ according to the fair hidden sign. For $`h\ge3`$ the reliabilities $`a_i`$ are $`1/3`$ and $`3/5`$ on the two types of sites. For $`h=2`$ use $`1/\sqrt5`$ twice. Write

```math
G(t)=H_2((1+\sqrt t)/2),\qquad
c_i=-G'(a_i^2)=\frac{\log_2((1+a_i)/(1-a_i))}{4a_i}.
```

This function is concave and decreasing on the unit interval. In the open interval the magnitude of the derivative increases by the positive series for $`\mathop{\mathrm{arctanh}}(z)/z`$ at $`z=\sqrt t`$, and the function is continuous at the endpoints.

We need the following quadratic form in the real means $`x_i`$ of a candidate product on one block,

```math
L(x)=\sum_i c_i x_i^2+\sum_{i\lt j} b_{ij}x_i x_j\ \ge 0,\qquad L(a)=0 . \qquad (2)
```

For a class of $`k\ge2`$ coordinates of identical reliability with common coefficient $c$, take $`c/(k-1)`$ times the sum of $`(x_i-x_j)^2`$ over unordered pairs in the class. Summing classes works for $`h=2`$ and $`h\ge4`$. For $`h=3`$, the coefficients for the odd and even sites are $`3/4`$ and $`5/6`$. In order $`x,y,z`$ take

```math
120L(x,y,z)=(10y-9(x+z))^2+9(x-z)^2 .
```

This has the prescribed diagonal and vanishes at $`(1/3,3/5,1/3)`$. More generally this proof works for any fair binary source with conditionally independent binary symmetric channels of reliabilities in $`(0,1)`$ admitting (2). One sufficient condition is that vectors of lengths $`a_i\sqrt{c_i}`$ can sum to zero. Dividing those vectors by $`a_i`$ and taking the squared norm of their linear combination with coefficients $`x_i`$ gives (2).

The tangent bounds at $`a_i^2`$ and (2) give a linear certificate involving only pair correlations,

```math
\sum_i G(x_i^2)\le H_*+\sum_{i\lt j} b_{ij}(x_i x_j-a_i a_j),\qquad
H_*=\sum_i G(a_i^2). \qquad (3)
```

Conditional independence turns $`x_i x_j`$ into the corresponding conditional pair moment. Thus no product mixture for the exact block can average more conditional entropy than $`H_*`$, with equality in the displayed latent representation. The same supporting inequality also controls components of a distribution close only in whole-word TV.

## Fixed-error lower bound

For fixed $h$ let $`\eta=r^{-1/4}`$. Take a typical set where the block-average surprise under the target differs from $`H(P_h)`$ by at most $`\eta`$, and every block-average pair product differs from $`a_i a_j`$ by at most $`\eta`$. The target assigns this set mass tending to one by Chebyshev's inequality. Consider any product component on all bits, with site means possibly different in every block. If any expected average pair product differs from the target by more than $`2\eta`$, the component has typical-set probability at most $`1/(r\eta^2)`$. This bound is uniform and survives averaging by mixture weights.

Every remaining component has entropy at most $`r(H_*+2\eta\sum_{i\lt j}|b_{ij}|)`$ by (3). Under its own law its surprise is a sum of independent variables with variance $`O_h(r)`$ uniformly, since $`p\log_2^2 p`$ is bounded on the unit interval with value zero at zero. Therefore a set of size at most $`2^{r(H_*+O_h(\eta))}`$ carries all but $`o(1)`$ of its mass, uniformly. Intersect the union of these sets with the target typical set. On the typical set outside the union the mixture has mass $`o(1)`$, so this intersection must have target mass at least $`1-\varepsilon-o(1)`$. Every word there has target probability at most $`2^{-r(H(P_h)-\eta)}`$. The resulting count proves the lower bound in (1).

## Upper bound by a random list

Independently sample $`M=\lceil 2^{rR}\rceil`$ hidden strings from their fair law with $`R\gt H(P_h)-H_*`$. Average the associated full product laws equally. For a string $z$ denote its conditional word density relative to the target by $`D_z`$. Under the joint channel law the log density divided by $r$ converges in probability to $`H(P_h)-H_*`$. Truncate $`D_z`$ to zero above $`2^{rt}`$ with $`H(P_h)-H_*\lt t\lt R`$. Expected discarded mass is $`o(1)`$. At each word the untruncated expectation is one. The variance of the empirical truncated average is at most $`2^{rt}/M`$ by bounding its second moment. Its expected absolute deviation integrated against the target is at most the square root of this bound. Restoring the two discarded tails, one empirical and one in expectation, gives expected absolute error $`o(1)`$. Some fixed list succeeds. This proves (1).

## Prior comparisons and scope

[Xu, Liu and Chen v1, Proposition 1](https://arxiv.org/pdf/1301.2237v1#page=14) evaluate the common information of repeated observations through identical binary symmetric channels. For groups with at least two copies, applying the equal-channel result to each group already bounds the exact average conditional entropy used here. [Yu and Tan v1, Theorem 4.3.1](https://arxiv.org/pdf/2211.01788v1#page=63) give the two-terminal TV theorem. Compare their [earlier v3, Theorem 3](https://arxiv.org/pdf/1709.02168v3#page=5). No Rényi comparison or correction-sensitive premise enters this proof. Here the cost is the cardinality of an arbitrary-weight list of products over **all** bits. The entropy certificate and elementary strong converse above handle that requirement directly. No priority claim.

[The script](receiving.py) expands the three-site certificate on 9,261 integer triples. Formula (1) gives approximately 0.379435, 0.534591, 0.766257 and 0.936410 bits per block for lengths three, four, eight and sixteen. Those values are numerical illustrations. [Two width-two real outputs](receiving.md) attain zero error for every length and number of blocks. This boundary concerns the reserved source and leaves general growing-width tradeoffs open.
