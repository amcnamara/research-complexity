# A cover at exactly half a bit per ladder

Let $`n=8b`$, $`a=n/2`$ and $M$ be a uniform perfect matching of the $n$ ladders. A **half** is a subset of size $a$. A matching edge crosses the half if it has exactly one endpoint in it. A half is closed if no edge crosses it.

At the boundary $`r=1/2`$ the [two budgets](prediction.md) are $a$ and $`T-a`$ bits, with $`T=2\lfloor b\log_2 n\rfloor\ge a`$. We will give the first design a half $U$. At selection we will supply every edge of $M$ that touches $U$. This suffices even if $U$ is not closed.

## The probability of closure

Fix a half $U$. The probability that it is closed equals the fraction of all halves that are closed for any fixed matching, by permutation symmetry. Each closed half consists of $`a/2`$ of the $a$ pairs. Thus

```math
p_0=\frac{\binom{a}{a/2}}{\binom{2a}{a}},
\qquad
2^{-a}\le p_0\lt 2^{1-a}. \qquad (1)
```

For the bounds, define $`R_j=4^j\binom{2j}j/\binom{4j}{2j}`$. Cancelling factorials gives $`R_0=1`$ and

```math
\frac{R_{j+1}}{R_j}
=\frac{4(2j+1)^2}{(4j+1)(4j+3)}
=1+\frac1{(4j+1)(4j+3)}. \qquad (2)
```

In particular $`R_j\ge1`$. The logarithm of the product is at most the sum of the last fractions. Each is half the difference between $`1/(4j+1)`$ and $`1/(4j+3)`$. Replacing the latter by $`1/(4j+5)`$ increases the bound and the sum telescopes to at most $`1/2`$. Thus $`R_j\le\exp(1/2)\lt2`$. Take $`j=a/2`$.

## Allow two crossings

For even $g$ put $`P_g=(g-1)!!`$, the number of perfect matchings on $g$ vertices, with $`P_0=1`$. There are $`P_a^2`$ matchings closing a fixed half. Exactly two crossing edges can be made by choosing two vertices on each side, joining them across in either order and matching both remainders internally. The probability $`p_{\le2}`$ of at most two crossings therefore satisfies

```math
\frac{p_{\le2}}{p_0}
=1+\frac{2\binom a2^2P_{a-2}^2}{P_a^2}
=1+\frac{a^2}{2}
=1+\frac{n^2}{8}. \qquad (3)
```

The same fraction works for uniform halves against every fixed matching. Parity excludes a single crossing. Draw $`2^a`$ independent uniform halves with replacement. By (1) and (3), for every fixed matching the probability of missing it is at most $`\exp(-1-n^2/8)`$. The expected number missed is bounded by

```math
P_n\exp(-1-n^2/8)
\le\exp\!\left(\tfrac n2\ln n-1-\tfrac{n^2}8\right)\lt1
\qquad(n\ge16). \qquad (4)
```

Here $`\ln n\lt n/4`$ from $16$ onward. Fix a family missing no matching. Its description is free. Send the index of the first suitable half using $a$ bits. This is a deterministic function of $M$. The random draws are only an existence argument. The code has no exceptional matching and consumes no protocol randomness.

A random family of this same size restricted to *closed* halves has only $`2^a p_0\lt2`$ expected hits per matching. In fact the miss probability $`(1-p_0)^{2^a}`$ stays bounded away from zero by (1). This is a failure of that sampling rule. The proof needs no impossibility claim about optimally designed families of closed halves.

## Describe all incident edges within the second floor

For a fixed $U$, the number of records of all incident edges, restricted to zero or two crossings, is

```math
J=P_a+\binom a2 a(a-1)P_{a-2}
=P_a\left(1+\frac{a^2(a-1)}{2}\right). \qquad (5)
```

In the two-crossing term, order the two vertices of $U$ canonically and give the ordered pair of distinct partners outside it. List the internal pairs of the remaining $`a-2`$ vertices. There is **no** factor for a matching on the unused outside vertices. Both cases are indexed together, including the case indicator. At most $`a/2+1`$ pairs are specified. A fixed index can be reused after every first message.

To check the floor, partition the $`2b`$ odd factors of $`P_a`$ into consecutive halves of $b$ terms with arithmetic means $b$ and $`3b`$. By the arithmetic-geometric mean inequality,

```math
\begin{aligned}
P_a&\le (3b^2)^b
=(n/4)^{n/4}(3/4)^b,\\[0pt]
2^{T-a}&\gt n^{n/4}2^{-a-2}=(n/4)^{n/4}/4,\\[0pt]
\frac{J}{2^{T-a}}&\lt 4(1+32b^3)(3/4)^b .
\end{aligned} \qquad (6)
```

At $`b=64`$ the last expression is less than $`0.34`$. From there each successive ratio is at most $`(3/4)(65/64)^3\lt1`$. Thus the second message fits for all $`n\ge512`$ divisible by eight. The [finite replay](control.py) checks (5) directly at the smaller multiples and extends this sufficient range to $`n\ge176`$. Below that range this full record enumeration is not a lower bound on the optimal code.

## Moving bits earlier

For every $`r\ge1/2`$ we have $`a\le s\le T`$. Pad the late index to exactly $`T-a`$ bits. Send its first $`s-a`$ bits alongside the half index. With the first replies give the remaining $`T-s`$ bits. The first design ignores the additional bits. Even $`s=T`$ is allowed. The resulting two labels are one channel from the matching alone. This shows monotonicity in the early rate without changing the first design, second menu or any other resource.
