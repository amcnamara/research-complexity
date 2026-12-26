# How far a sublinear list gets on the simplex

This sharpness test uses exactly the target and visible quadratic model of [the simplex proof](simplex.md) at `0d9a4bb25aae424787e878254bd6708e5960c621`. It quantifies the obstruction to reusing fewer labels. The assigned error is the left endpoint of the interval below.

Write $`K_n(\epsilon)`$ for the minimum length of one prechosen list at whole-word TV at most $`\epsilon`$. Uniformly for $`1/100\le\epsilon\le1/4`$, including sequences of tolerances depending on $n$,

```math
 \delta=1/4-\epsilon,\qquad K_n(\epsilon)=\Theta\!\left(\sqrt n+n\delta\right). \qquad (6)
```

In particular the best error of lists of length $`o(n)`$ cannot stay below one quarter by a fixed amount. At exactly one quarter, order $`\sqrt n`$ labels suffice with finite coefficients. A gain of $`\delta`$ over that threshold costs order $`n\delta`$ once $`\delta\ge n^{-1/2}`$.

## Lower bound

The [four tests](simplex.md#four-tests-on-one-list) give $`K_n(\epsilon)\ge c n\delta`$ with an absolute $`c\gt0`$. To keep a lower bound as $`\delta`$ vanishes, take the four complementary planes of the table. These require an odd total count or an even count in one of the three blocks. Each contains three vertices of $S$ and one outside cell. Each vertex of $S$ occurs in three planes and each outside cell occurs in one.

Within each weighted component $f$ use the [single-parity estimate](../cr-pairing/review.md) at `25c4fde753344fcd173c3b4d536c6317efa3e761` on each such event. Clip its inside words at $`t=2\cdot 2^{-3n}`$, subtract the full weight outside that event, and use the same cap on every fixing of unused spins. An event on $j$ blocks has bound $`t 2^{(3-j)n} B_{jn}=2 b_{jn}`$. Sum over all components and all four tests. Inside $S$ the positive terms cover at least three times the overlap of $P$ and the proposed law $Q$. Drop any other positive terms. Writing $`Q(S)`$ for the probability of the corresponding words gives

```math
 2K(3 b_n+b_{3n})\ge
 3(1-\epsilon)-Q(S)-3Q(S^c)
 \ge 2-5\epsilon\ge3/4 .
```

This proves the missing $`\sqrt n`$ term. No moment of a marginal quadratic law is assumed.

## Preserve the cell masses under truncation

Consider the equal mixture of the four complementary plane laws. A direct TV approximation with constant error could lose the entire gain near one quarter. Instead, for each plane $F$ impose its defining parity by its one count on $j$ blocks, keep counts within $`4\sqrt n`$ of $`jn/2`$ and renormalize. In the uniform plane law the discarded fraction is at most $`2(3n/4)/(16n)=3/32\lt1/10`$ by its density relative to fair signs and Chebyshev.

Let $`L_F`$ be the linear functional defining $F$. Average this truncated law over the four translations by $`v\in\ker L_F`$. Implement a translation by flipping the first sign in every block where $v$ has a one. This permutes the plane and preserves a visible quadratic score by substitution. Each translation is charged in the list. The average is exactly uniform on the four **parity labels** of $F$, since the translations act transitively. At the word level its density is at most $`10/9`$ times the original plane law. These conclusions hold for ideal count constraints before finite penalties.

Let $B$ be the equal mixture of the four averages. It takes $`O(\sqrt n)`$ labels, one per plane, translation and retained count. Since each supported cell belongs to three of these planes and the original plane laws have the same positive word density as $P$,

```math
 B(S)=3/4,\qquad B(x)\le(3/4)(10/9)P(x)=(5/6)P(x)
 \quad\text{for every word in }S. \qquad (7)
```

Thus the density can vary inside each supported cell while leaving a fixed amount of room under the target **at every word**.

## Use the available room

For $`\delta\ge1/128`$ the original $`O(n)`$ construction already suffices. Otherwise take $`n\ge32`$ and put $`\lambda=4\delta+1/n\le1/16`$. In the pair construction of (1), now with radius $`4\sqrt n`$ for both counts, retain a disjoint family of $`M=O(n)`$ count fibers inside $S$. Their total $P$-mass is at least one half. Indeed within each pair the loss is at most $`4\cdot 2\cdot(3n/4)/(16n)=3/8`$. Order the fibers by decreasing $P$-mass and take the first

```math
 k=\lceil 12\lambda M\rceil\le M .
```

Their union $U$ has $`P(U)\ge k/(2M)\ge6\lambda`$ by averaging. The conditional law $`W=P(\cdot\mid U)`$ uses $k$ ideal labels. Now $`\lambda W(x)\le P(x)/6`$. By (7) the mixture $`Q_*=(1-\lambda)B+\lambda W`$ is at most $P$ pointwise on $S$. Its entire excess is therefore outside $S$, giving

```math
 \mathrm{TV}(P,Q_*)=(1-\lambda)/4=\epsilon-1/(4n).
```

Every ideal label is a uniform law on a nonempty count tuple, possibly after fixed sign flips. Use squared count penalties of strength $`3n\ln 2+\ln(4n)`$ for each. Outside the tuple every word is suppressed by at least this much in log weight. The normalized TV error per label is at most $`1/(4n)`$, so the same holds after mixing. The weights, translations and selected fibers are all prechosen and paid for in the one list. Its total length is $`O(\sqrt n+k)=O(\sqrt n+n\delta)`$. Bounded smaller lengths are covered by (1) with an enlarged absolute constant.

The use of selected high-probability count tuples adapts the [two-block repair](../cr-two-marks/profiles.md#proof-of-7) at `b60c979d73c9a3701a9965e717b77192969cab1a`. The [general affine upper test](../cr-dyadic/boundary.md) at `2175ae04a7ec2e3400d5d4f5dd4463a6f412f637` would give an extra square root of a logarithm at equality. Here (7) permits constant-radius truncation in units of the standard deviation. That step uses a strict density deficit on **all** supported cells and need not hold for an arbitrary profile.
