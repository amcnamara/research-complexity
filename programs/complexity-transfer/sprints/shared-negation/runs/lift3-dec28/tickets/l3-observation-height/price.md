# What every short observation has to detect

This consequence places **no restriction on how the monotone flags are computed** beyond [the assigned model](decoder.md). Use the whole graph with no exterior. Even the [adaptive decoder](changes.md#conditions-on-the-observation) can be used. Assume $`r=o(P)`$ extra vertices on positives. Let $h$ bound the height on either the positive or the negative inputs, chosen in advance.

For port $i$ and weight $w$ take words $x$ of weight $w$ with $`x_i=1`$. Keep only pairs for which $x$ and $`x-e_i`$ are both promised. The two answers may agree. The observable under test is

```math
 B_{i,w}(x)=[H(x)\ne H(x-e_i)].
```

Approximation is pointwise on this paired domain only, by real functions. The spectral norm of a Walsh polynomial $`\sum_A c_A(-1)^{\sum_{j\in A} x_j}`$ is $`\sum_A|c_A|`$. Its values outside the domain are free. The approximate degree uses ordinary multilinear polynomials. For any fixed $`0\lt\eta\lt1/2`$ there are constants $`b,c\gt0`$ depending on the host such that

* either $`h\ge b(1-2\eta)P`$ eventually at the given order,
* or for at least $`bP^2`$ distinct pairs $`(i,w)`$ the error-$`\eta`$ degree exceeds $`cP`$ **and** the error-$`\eta`$ spectral norm exceeds $`2^{cP}`$.

Here the alternative holds at each sufficiently large order. In particular a vector with height $`o(P)`$ even on just one sign requires both costs on a quadratic number of pairs. For the spectral conclusion one may also fix any $`2^{o(P)}`$-valued additional score profile independent of the parameters at each switch set, allowing a separate approximant for each profile. The degree conclusion allows even the full collection of ranks in [the installation](installation.md). In that case for each charged pair there is a hard profile, and the same physical set of ports works throughout. With no extra profile, the hard pairs will occupy nearly an entire rectangle of $m$ ports by $m$ consecutive weights when $`h=o(P)`$. No rational lifting or bounded-independence theorem is needed here.

## Simultaneous choice against cheap approximants

Use the choice of fixed parameter ports in [the parity calculation](parity.md#one-common-choice-of-test). For every pair and allowed additional profile which has an approximant of spectral norm at most $`2^R`$, choose one before the random local equations. Here $R$ is the linearly large number of routed representatives, determined already. This requires no method for finding the approximants. Once restricted to an edge of the installation, each original character gives its fixed frequency on $y$ up to a sign. The sign can depend arbitrarily on the local equations, chosen switches and edge. Only absolute coefficients are counted.

In addition to the small connected word exclusions, bound the sum of absolute coefficients whose restricted frequencies belong to $`C\setminus\{0\}`$. Any such frequency must touch more than $`R/2`$ representatives and pass every original local equation. The expected sum over all candidate frequencies of that support size passing the original equations is at most

```math
 P^2\,2^{o(P)}\, 2^R\,2^{-1022R}.
```

This uses the per-word estimate in (5), even if many terms restrict to the same frequency. Fix equations having total such mass below $`1/P`$ and fewer than $`R/4`$ bad connected words, possible by the expectation bounds. After pinning, only this small total can contribute nonconstant coset means. Thus the approximant of any cheap pair has means differing by at most $`2/P`$ under any two parameter cosets. Each low-degree approximant of degree at most $`\lfloor R/4\rfloor`$ has identical means by the exact marginals on those many raw **parameters** and the literal substitution. Every point in these expectations is in the paired domain.

For either type of cheap approximant the two event probabilities therefore differ by at most $`2\eta+2/P`$. Consequently a discrepancy strictly above this bound forces both costs. This argument prices the Boolean change predicate. It does not infer the same cost for a single output chosen in advance.

## Many distinct physical pairs

Apply the [permutation experiment](changes.md#one-chain-for-all-the-steps) with a uniform step in addition to a uniform permutation. For the moving upper coset let $p$ be the probability of change and for the fixed sign coset let it be $q$. Both are functions of the chosen set and last index. The probe argument and the height definition give

```math
 \mathbb E[1-p+q]\le
 \frac{h+\sum_{j=1}^m\min(1,r/j)}{m}.
```

Let $`w_0`$ be the common zero-switch weight and $I$ the set of switch ports. Each switch raises ordinary weight by exactly one. The step's physical pair is uniform on $`I\times\{w_0+1,\ldots,w_0+m\}`$, since at any specified step the last switch is uniform. The fraction of this rectangle where there is **no** step realization with $`p-q\gt 2\eta+2/P`$ is at most

```math
 \frac{h+\sum_{j=1}^m\min(1,r/j)}{m(1-2\eta-2/P)} .
 \qquad (6)
```

Take $`m\ge c_0P`$ eventually. For example choose $`b\le\min(c_0/8,c_0^2/4)`$ and $`c\le c_0/8`$. If the height is below the stated alternative then the right side of (6) is less than one half eventually. With sublinear height it tends to zero. This proves the assertion.

## Why these costs alone do not count changes

A single monotone gate output of a polynomial DAG can have both costs on quadratically many port-weight pairs and height one. The following control is for an individual flag, **without** a sufficiency claim. Work on the [one-row face](decoder.md#near-the-largest-possible-decoder-cost), where assignments of the free bits are promised. Use $4t$ of them to encode two $t$-bit strings $a,b$ with one high wire per binary pair. Take a further $t$ distinguished bits and leave at least $t$ other bits as padding, with $`t=\Theta(P)`$. On these $5t$ active bits of weight $`2t+1`$ compute the mod-two inner product of the two strings as read from the second wires. Below this weight give zero, above it one. This is monotone and costs $`O(P^3)`$ by omitted-bit thresholds at the slice and a two-sign circuit on the slice.

Turn on just one of the distinguished bits. Removing it leaves the flag zero. On the indicated paired encodings the change predicate is exactly the inner product, at each of $`t+1`$ total weights by padding. Its sign $`(-1)^{a\cdot b}`$ has all Walsh coefficients of magnitude $`2^{-t}`$, by summing over $b$ first. Error $`\eta`$ for the bit gives correlation at least $`1-2\eta`$ for the transformed sign approximant, so the sign approximant has norm at least $`(1-2\eta)2^t`$. Substituting constants and literals cannot raise spectral norm. Setting $b$ to all ones gives parity of $t$ bits, whose sign is orthogonal to every lower-degree polynomial, giving degree at least $t$. The flag can nevertheless rise only once. A proof using (6) to exclude all low-height observations must exploit the joint requirements across the installations or an additional property of sufficient observations.
