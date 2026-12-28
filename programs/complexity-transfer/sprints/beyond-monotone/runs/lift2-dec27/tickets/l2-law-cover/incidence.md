# Concentration for all small observations and all large blocks

**SUPPORT · circuit · hand proof for the auxiliary matrix.** Use [the notation and paired score estimate](matrix.md#the-endpoint-construction) with $`r=k+g`$, $`N=2k+g`$ and $`k=P/2`$. This supplies the same auxiliary columns for both assertions there. The only test properties needed here are bounded range, monotonicity on a specified set, or dependence on few positions.

Choose the $N$ labelled auxiliary columns and the $g$ designated vectors $F'$ independently and uniformly in binary dimension $r$. Write $`p_i=\prod_{\ell=1}^i(1-2^{-\ell})`$ for the probability of full rank of a uniform square binary matrix, by successive independence. We have $`p_i\ge1/4`$ by retaining the first factor and bounding the remaining product below by one minus the sum of the omitted powers of two.

## Statistics that concentrate simultaneously

Initially draw $I$ uniformly among **all** $k$-sets, or uniformly among **all** $r$-sets. Goodness means respectively that $`I\cup F'`$ is a basis, treating the designated labels as disjoint from the variables, or that $I$ is a basis. For fixed columns, consider these probabilities over $I$.

1. The set $I$ is good, optionally with any specified inclusion and exclusion pattern on at most $`k/4096`$ positions.
2. The set $I$ is good and each of one or two specified $g$-subsets of variable labels gives a valid move from it. For a $k$-set this means adding the specified disjoint set to get a good $r$-set. For an $r$-set it means removing the specified contained set to get a good $k$-set. The two moves are both from the original center. Their labels may overlap.

Every such statistic differs from its expectation over the random columns by at most $`\epsilon=2^{-k/100}`$ for one simultaneous choice at all sufficiently large orders.

Indeed, expand the variance as the average covariance of two indicators indexed by independent sets $`I,I'`$ of the same size. The fraction of pairs with intersection of size at least $`a=\lfloor0.9k\rfloor`$ is at most

```math
 \binom{r}{a}(r/N)^a\le 2^{-k/5}
```

eventually, by choosing the common indices in $I$ and using $`\binom{r}{a}\le(er/(r-a))^{r-a}`$. For a remaining pair expose all common columns, the designated columns and all marked move columns, counting repeats just once. The pattern restrictions in item 1 depend only on the index set, so no pattern columns outside the intersection need exposure. There are at most $`0.9k+3g`$ exposed vectors. The chance of dependence is at most $`2^{0.9k+3g-r}`$ by successive exposure.

Conditional on the exposed vectors, the two indicators use disjoint remaining random columns. On independent exposed vectors each conditional probability is constant over the exposed values. An invertible map takes any ordered independent tuple to any other and preserves both the uniform distribution of the remaining columns and every basis event at issue. The conditional probabilities need not be equal to each other. The absolute covariance is therefore at most three times the exceptional probability, by comparing the joint probability and each marginal with their values on independent exposed vectors. The total variance is at most $`2^{-k/16}`$ eventually.

The number of statistics is at most

```math
 2\sum_{h\le k/4096}\binom Nh 2^h
 +2\binom Ng+2\binom Ng^2
 \ \le\ 2^{k/100}
```

eventually, by $`\binom Nh\le(eN/h)^h`$ for positive $h$ and $`g=O(\lg\lg P)`$. Chebyshev and a union bound give the claim. Fix a successful matrix. Both good densities are $`p_r\pm\epsilon`$, so both sides exist and $F'$ is independent.

## Degrees after restricting the moves

Take $W$ uniform on good $k$-sets and $Y$ uniform on good $r$-sets, separately. Fix **any** set $J$ of $`j\ge g`$ auxiliary positions. For either type of center define $D$ as the fraction of $g$-subsets of $J$ giving a valid move. Set

```math
 u_i=\frac{(r)_i}{(N)_i},\qquad \lambda=p_g u_g,
```

with falling factorials. For a fixed $g$-set the expected good-center-and-move density in the random matrix is $`p_r p_g u_g`$ on both sides.

* A uniform $k$-set avoids it with probability $`u_g`$. Conditional on goodness, projecting the added columns modulo the center gives $g$ independent uniform draws in dimension $g$.
* A uniform $r$-set contains it with the same probability. Conditional on the center basis, the coordinates of $F'$ at the deleted indices are a uniform square binary matrix.

For two disjoint moves the joint density is $`p_r p_g^2 u_{2g}`$. In the first calculation the two projected lists are independent. In the second, the two row sets of the coordinate matrix of $F'$ are disjoint and independent. Dividing the simultaneous estimates by the good density changes the corresponding conditional means from these expressions divided by $`p_r`$ by at most $`O(\epsilon)`$.

In particular **every** $g$-set admits an edge somewhere, since $`u_g\ge 2^{-g}`$ and the good-and-move density is positive. For the bound on $`u_g`$, each factor $`(r-i)/(N-i)`$ is at least one half for $`0\le i\lt g`$. This proves the selectable gap property in [the construction](matrix.md).

Averaging over moves in $J$ gives $`\mathbb E D=\lambda+O(\epsilon)`$ under either good-center law. Two independent uniform moves in $J$ overlap with probability at most $`g^2/j`$. Bound their joint success in that case by one. Since $`u_{2g}\le u_g^2`$,

```math
 \mathbb E D^2\le \lambda^2+g^2/j+O(\epsilon),\qquad
 \mathbb E|D-\lambda|\le g/\sqrt j+O(\sqrt\epsilon).
```

These estimates hold for every $J$ on the fixed matrix. We took a union bound over individual moves and pairs of moves, never over all choices of $J$.

## Use the inclusion edges

For any function $`h\in[-1,1]`$ monotone on $J$, sample uniformly an edge $`W\subset Y`$ of good endpoints differing only in $J$. Its endpoints have the original good-center laws reweighted by $`D/\mathbb E D`$, separately on their respective sides, because each center has degree $`\binom jg D`$. The edge exists by the preceding estimates. Its contribution $`h(W)-h(Y)`$ is nonpositive. Passing back to the original marginals on either side costs at most

```math
 \mathbb E\left|D/\mathbb E D-1\right|
 \le \frac{2\mathbb E|D-\lambda|}{\mathbb E D}
 \le O(2^g g/\sqrt j)+2^{-\Omega(k)}.
```

Use this separately for each fixed pair of data inputs in [equation (2)](matrix.md#a-common-estimate-for-signed-tests). The two good-center laws are fixed before choosing the block. Only this comparison of expectations uses a block-dependent edge law. This establishes the diffuse-law bound for large blocks.

## Few observed positions

For any $`h\le k/4096`$ fixed positions, item 1 above gives each pattern probability under the good law within $`O(\epsilon)`$ of its probability for the corresponding uniform layer. Indeed each deterministic index set has goodness probability $`p_r`$. Summing over $`2^h`$ patterns costs only $`2^{-\Omega(k)}`$. The estimate holds simultaneously for every such fixed observation set.

Now compare the uniform $k$- and $r$-layers. Reveal the $h$ positions in a fixed order. Given the same prefix of length $i$, the conditional probabilities of a one are $p$ and $`p'=p+g/(N-i)`$, with $`1/4\le p\le3/4`$ eventually. Under the first law, the conditional second moment of the next likelihood factor is

```math
 \frac{(p')^2}{p}+\frac{(1-p')^2}{1-p}
 =1+\frac{(p'-p)^2}{p(1-p)}
 \le 1+O(g^2/N^2).
```

Iterate to get second moment at most $`1+O(hg^2/N^2)`$ for the whole likelihood ratio, since $`hg^2/N^2=o(1)`$. Its mean is one, so the expected absolute difference from one is $`O(g\sqrt h/N)`$. This controls the expectation difference of every function with absolute value at most one on the observed positions. The case $`h=0`$ is immediate. Apply this comparison to the two good-center distributions and then to [equation (2)](matrix.md#a-common-estimate-for-signed-tests). Complementing the input in that equation reads the same positions. The claim requires no monotonicity for this last estimate.
