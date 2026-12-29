# One matrix before any exterior is chosen

**GUARD · reuse · candidate.** Use exactly [the sufficient statement (1)](../../reports/2026-12-29-044629-masks.md#the-sufficient-statement) at `1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2`. Put $`P=16v`$, $`\ell=\log_2 P`$, $`L=\log_2\ell`$, $`M=16P`$, $`h=g`$, $`16\le g\le\ell`$, $`m=M+2g`$ and $`N=2M`$. Use $g$ integral, growing arbitrarily slowly or up to the full indicated logarithm. All ranks and spans are binary. Only the ordinary mask is an input. All other choices are made before evaluation.

Fix $`d=g-1`$. For a fixed $`m\times N`$ matrix $B$ and a further column $t$, the two laws are as follows.

* Draw a uniform mask of size $M$ conditioned on $`t\in\mathrm{span}(B_T)`$ and nullity $`|T|-\mathrm{rank}(B_T)=g`$. Call its law $\mu$.
* Draw a uniform mask of size $`M+d`$ conditioned on nonmembership and the same nullity. Call its law $\nu$.

We can instead condition separately on any nonempty subsets of $`\{g,\ldots,7g\}`$ of allowed nullities, including the full range. The following conclusions hold simultaneously. The final estimates use one pair of laws before all choices of counts, orders, blocks, cutoff levels and completions. The choices may know the matrix and both laws. Neither word carries a validity flag.

## Uniformity after partial assignments

Set $`c=2^{-16}`$. For every sufficiently large order a uniformly random augmented matrix $`[B\mid t]`$ satisfies all three demands in (1) and the following property with probability $`1-2^{-\Omega(M)}`$. For either weight $k$, either sign and each nullity $j$ in the indicated range, let $p$ denote the probability of that sign and nullity on **one fixed** $k$-set for the random augmented matrix. On a single good matrix, among uniform $k$-sets extending **any** assignment to at most $`cM`$ ordinary positions, the fraction with that sign and nullity is

```math
            p(1+\theta),\qquad |\theta|\le 2^{-M/50},
       \qquad p\ge 2^{-O(g^2)}. \qquad (3)
```

The same statement for a union of nullities follows by summing. To see the lower estimate on $p$, take the first $`k-j`$ random columns on that set independent, an event of probability at least $`1/4`$ by sequential exposure. Put the last $j$ in their span, at cost $`2^{-j(m-k+j)}`$ in probability. The conditional chance of either target answer is at least $`2^{-(m-k+j)}`$.

Here is the concentration argument. With the assignment fixed, take two independent uniform completions $U,V$ to $k$-sets. The conditional density in (3), viewed as a random variable of the matrix, has variance equal to the expected covariance of the two indicators on these sets. For a pair with $`|U\cap V|\le7M/8`$ expose the shared columns **including the target**. Except with probability at most $`2^{|U\cap V|+1-m}`$ they are independent as vectors, by the union bound over nonzero combinations. Given them, the remaining draws in the two masks are independent. On the good event each conditional sign-and-nullity probability is constant by transitivity of invertible row operations on independent lists. Thus the absolute covariance is at most three times the exceptional probability, by comparing both the product mean and the product of the two means to the same constant squared.

The chance of larger overlap is exponentially small. There are at least $`2^{1.9M}`$ completions, since the binomial coefficient on the unset positions is within $`cM+g`$ steps of its middle, with consecutive ratios between $`1/2`$ and $2$ throughout. Given $U$ there are at most

```math
       \sum_{i\le M/8+g}
              \binom{k}{i}\binom{N-k}{i}\le 2^{1.2M}
```

such $V$ for large orders, by $`\binom{a}{i}\le(ea/i)^i`$. This counts even sets violating the assignment. The variance is therefore below $`2^{-M/10}`$. Chebyshev gives error at most $`2^{-M/40}`$ outside an event of probability $`2^{-M/20}`$. This is enough for (3), since $`g^2=o(M)`$. The number of assignments is bounded by

```math
                 \sum_{i\le cM}2^i\binom{N}{i}\lt 2^{M/100}.
```

The two weights, both signs and all nullities fit the same union bound. In particular both laws exist. The conditioning signs need not have constant probabilities for this argument.

**Admissibility.** A fixed nonzero row combination has uniformly random output on $`N+1`$ bits, and any fixed nonempty column sum vanishes with probability $`2^{-m}`$. There are fewer than $`2^{M/3}`$ patterns through weight $`M/32`$ at these lengths. Union over row choices for the former test and short sums for the latter gives exponentially small failure, including rank failure. For an $`a\times b`$ uniform rectangle with $`a\le b`$, a loss of $u$ from full rank requires a $u$-space in the left kernel. For $`u\le a`$ there are at most $`4\cdot2^{u(a-u)}`$ such spaces by counting ordered bases and using $`\prod_{i=1}^u(1-2^{-i})\ge1/4`$. Each vanishes with probability $`2^{-bu}`$. Use transposition for the other shape and take $`u=\lceil3\sqrt M\rceil`$. Even summing over $`2^{N+1}`$ column subsets, the error is at most $`4\cdot2^{N+1-u^2}`$. This supplies the demanded rank $`\min(m,|J|)-P-3g-\lceil3\sqrt M\rceil`$ or better for every subset of the **augmented** matrix. These estimates specialize the [padding estimates](../../reports/2026-12-29-044629-masks.md#uniform-properties-of-a-chosen-matrix) to independent columns. No random matrix or column is given to the circuit as input. Fix one realization throughout.

## Three consequences of (3)

Write $`\lambda`$ for either sign law and $`\sigma`$ for the uniform unconditioned slice of that weight. After a partial assignment to $a$ positions, add a prime to each conditional law. As long as $`a+b\le cM`$, the probabilities under $`\lambda',\sigma'`$ of **any pattern** on $b$ additional positions agree to relative error at most $`\epsilon=2^{-M/60}`$ by taking the ratio in (3). The same holds for every event determined by those positions, by disjoint summation. This includes fixed transcripts in an adaptive exposure. It is a property of the laws. Computing the tests still costs gates.

Second, for $`a\le cM/2`$, every Fourier character on at most $`cM/2`$ further positions has its mean changed by at most $\epsilon$. For a count $X$ of any remaining set, the moments of $`X/M-1`$ through order $`cM/2`$ are close as well. Expand a power of order $j$ in the original bits. Its sum of absolute coefficients is at most $`3^j`$, since there are at most $`2M`$ positions. If $`C_j`$ is the Chebyshev polynomial with $`C_j(\cos\theta)=\cos(j\theta)`$, the absolute coefficient sum after substituting $`X/M-1`$ is at most $`7^j`$ by the two-term recurrence. Hence **any even trigonometric polynomial** $H$ bounded by one and of degree at most $`cM/2`$ gives

```math
   \left|\mathbb E_{\lambda'}H(\arccos(X/M-1))
      -\mathbb E_{\sigma'}H(\arccos(X/M-1))\right|
           \le 2^{-M/70}. \qquad (4)
```

Indeed each cosine coefficient has absolute value at most two by integration. This bound avoids a union over all possible exterior sets.

Third, on the entire remaining slice the density of $`\lambda'`$ relative to $`\sigma'`$ is at most $`2^{O(g^2)}`$, since it is the restriction to an event of conditional probability bounded below by (3). This is useful when a proposed positive completion has an accurate real polynomial approximation under an appropriate product law. None of these three comparisons requires the test designer to pick a block before seeing the laws.
