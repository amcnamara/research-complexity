# Large overlaps of two polynomial images

Use the [fixed K3 seed](https://github.com/amcnamara/research-complexity/blob/32c46314a1a243d4820e21451c49dafd7e1e00d9/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-mixed/result.md#fixed-family-and-cost) on a prime field $`\mathbb F_m`$. Write $`I=\{1,\ldots,k\}`$, $`k=\Theta(\sqrt m)`$, $`c=\Theta(k/\log m)`$ and $`s=\lceil k/2\rceil`$. Take independent uniform polynomials $`P,Q`$ of degree below $c$, including the zero polynomial. Fix $`\delta\gt0`$. Then

```math
\Pr[|P(I)\cap Q(I)|\ge\delta k]
 \le \left(\frac{2k}{\delta m}\right)^{\lceil6c/5\rceil}
      +m^{4-c}
 \le m^{-3c/5+o(c)}. \qquad (1)
```

All statements are for sufficiently large $m$. The gain over an exponent $`-c/2`$ will matter when we count **all** qualifying witnesses. No ordering of the two sets of values is assumed.

## Rigidity of a matching of small rank

A matching $`\mathcal M\subseteq I\times I`$ has distinct first coordinates and distinct second coordinates. Give a pair $`(x,y)`$ the linear equation $`P(x)=Q(y)`$ on the $`2c`$ coefficients. Suppose $`|\mathcal M|\gt 4c`$ and these equations have rank less than $`6c/5`$. We first show that there is a **fixed nonconstant fractional linear function** $R$ over the field such that every solution of these equations satisfies

```math
P(X)=Q(R(X))\qquad\text{in }\mathbb F_m(X). \qquad (2)
```

On the index set $`\mathcal M`$ let $`V_x,V_y`$ be the spaces of evaluations of degree below $c$ in the first and second arguments respectively. Both have dimension $c$ by the root bound. The image of the difference map on the two coefficient lists is $`V_x+V_y`$. Consequently their intersection $V$ has dimension $`d\gt4c/5`$.

For each integer $`1\le j\le J=\lceil c/2\rceil`$ consider $V$ and $`y^jV`$, with coordinatewise multiplication. No second argument is zero. Each space has dimension $d$ and both lie in the space of polynomials in $y$ of degree below $`c+j`$, of dimension at most $`c+j`$. Since $`2d\gt c+J`$ eventually, the two spaces have a nonzero vector in common. Express it and its preimage under multiplication in the first argument. This gives nonzero polynomials $`A_j,B_j`$ of degree below $c$ with

```math
A_j(x)=y^j B_j(x)\qquad ((x,y)\in\mathcal M).
```

For $`1\le j\lt J`$, the equality

```math
A_{j+1}B_jB_1=A_jA_1B_{j+1}
```

holds at every first argument, even where a denominator vanishes. Since the degrees are at most $`3(c-1)`$ it is a polynomial identity. Thus $`A_j/B_j=R^j`$ for $`R=A_1/B_1`$. Write $`R=U/V_0`$ in lowest terms. Coprimality gives $`U^J\mid A_J`$ and $`V_0^J\mid B_J`$. As $`2J\ge c`$, both $`U,V_0`$ have degree at most one. The function cannot be constant because $`R(x)=y`$ on all but at most $`c-1`$ pairs and these second arguments are distinct.

Now fix any solution $`P,Q`$. On those same pairs $`P(x)=Q(R(x))`$. Clear the denominator by multiplying by $`V_0^{c-1}`$. The resulting difference has degree at most $`2(c-1)`$ and vanishes at more than that many first arguments, proving (2). For each fixed $R$ and each $Q$ there is at most one such $P$. At most $`m^4`$ coefficient quadruples describe the fractional linear functions, so the probability of (2) for **any** such function is at most $`m^{4-c}`$. No union bound over matchings is required here.

## Counting only independent choices

On the event in (1) choose one preimage pair for each common value. This is a matching of at least $`\delta k`$ satisfied equations. Set $`r=\lceil 6c/5\rceil`$. Suppose (2) fails for every nonconstant fractional linear function. After any ordered sequence of fewer than $r$ independent equations from this matching, fewer than $`\delta k/2`$ of the matching's equations lie in their span. Otherwise they would include a submatching of size at least $`\delta k/2\gt4c`$ and rank at most $`r-1\lt6c/5`$, contradicting the rigidity just proved.

Thus there are at least $`(\delta k/2)^r`$ ordered independent sequences of length $r$ satisfied on this event. Over all choices of the polynomials the expected number of such sequences is at most $`k^{2r}m^{-r}`$. Each fixed independent system has probability $`m^{-r}`$. Division gives the first term of (1). The second term was already bounded. Since $`k=\Theta(\sqrt m)`$, the asymptotic form follows.

Counting dependent next pairs by a root bound alone would be insufficient. A bound of $`k(c-1)`$ possibilities for such a pair must be compared with a lower count of order $k$ per step, and a dependent equation has no $`1/m`$ probability cost. The large low-rank submatching is what permits the independent count.
