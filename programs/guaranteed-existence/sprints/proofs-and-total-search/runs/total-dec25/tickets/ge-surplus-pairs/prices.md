# Two separately necessary charges

[Upper construction](upper.md) · [Deletion test](blocks.md) · [Collision test](lift.md)

In any identity for $`T(n,b)`$ label each term by one of the original sources it refines. Ties are arbitrary. Let $E$ and $X$ be its sums of absolute coefficients labeled by empty rows and same-hole collisions respectively. Charge no other terms to these quantities. Write $`E_*,X_*`$ for their separate infima, each allowing unlimited payment to all other sources.

**Claim.** Uniformly for even $n$ and $`0\le b\le n/2`$,

```math
\begin{aligned}
\log E_*&=\tfrac12\log n+4b^2/n+O(1+b^3/n^2),\\[0pt]
\log X_*&=\tfrac52\log n+4b^2/n+O(1+b^3/n^2).
\end{aligned}\qquad (23)
```

For all $b$ both logs have order $`\log n+b^2/n`$ as $n$ grows. For $`b=O(n^{2/3})`$ one identity achieves both separate prices and the optimal total cost within constant factors.

**Upper prices.** In (3) reserve the original labels through every multiplication. Only the $m$ empty-row terms in $B$ contribute to $E$, so $`E\le m\int_0^1 W_b(v)\,dv=O(\sqrt n)\exp(4b^2/n)`$. For $X$ use (1) in the same construction. Merging terms of equal label can only reduce the respective payments.

**Collision price.** For $`b\le n/16`$, (17) and (22) give the lower side of (23) for $X$ since every empty-row and every retained within-row column vanishes. For $`b\ge n/16`$ use a submatching of size $`\lfloor\delta n\rfloor`$ with $`\delta\gt0`$ sufficiently small. Its support respects all retained within-row constraints. Indeed a uniform lower estimate of $`4a^2/n-C(1+a^3/n^2)`$ beyond the log baseline at size $a$ gives at least $`2a^2/n-C`$ if $`C\delta\le2`$. Thus $X$ grows exponentially throughout this range. The contribution of $`4b^2/n`$ in (23) is itself $`O(b^3/n^2)`$ here.

**Empty price.** Equation (11) lower bounds $E$ by itself, since all other sources vanish there. To sharpen it for $`1\le b\le n/16`$ use all $b$ pairs and replace four by $`R=\lfloor(n+2b-2)/b\rfloor`$ labels per pair. Write $`h=n-2b`$. The private injections still fit since

```math
m-1-bR\ge h+1.
```

Thus every denominator factor for positive singleton pins is still at least two even after conditioning on all the pair labels. The same calibrated table (8) and deletion argument apply. With $`v=1-x`$ the factor $`x^2 H_R(1/x)`$ is $`(1+v)^2+(4-8/R)v`$. Hence

```math
E\ge m\int_0^1(1+v)(1-v^2)^{n-1}
 \left(1+\frac{(4-8/R)v}{(1+v)^2}\right)^b\,dv. \qquad (24)
```

For $`b=0`$ use just the singleton factors. Restrict to $`2b/n\le v\le2b/n+1/\sqrt n`$. For sufficiently large $n$ this is contained in $`[0,1/2]`$. The log integrand without $m$ equals

```math
-nv^2+4bv+O(v+nv^4+bv^2+bv/R)
=4b^2/n-n(v-2b/n)^2+O(1+b^3/n^2).
```

Here $`1/R\le2b/n`$ for positive $b$. The length of the interval supplies the required factor $`1/\sqrt n`$. For larger $b$ use (12) and the same observation about the error scale as for $X$. This proves (23) and the asserted orders.

The two tests have disjoint supports and different purposes. In particular, even an identity on just the nonempty support of the collision test has the lower bound on $X$. Allowing arbitrary behavior on boards with empty rows does not suffice to remove the exponential cost at a perfect matching.

## The leading empty-row charge

For $`b=o(n^{2/3})`$ the two estimates on $`E_*`$ give a relative asymptotic. Write $`\Phi`$ for the standard normal distribution function. Then

```math
E_*\sim 2\sqrt{\pi n}\,\exp(4b^2/n)\,
            \Phi(2\sqrt{2}\,b/\sqrt n). \qquad (25)
```

Indeed both the upper integral in (6) for this charge alone and the lower integral (24) have log integrand, omitting $m$, equal to $`4b^2/n-y^2+o(1)`$ on bounded intervals of $`y=\sqrt n(v-2b/n)`$ in the common range. The displayed error below (24) tends to zero uniformly there for both choices of coefficient. After removal of $`\exp(4b^2/n)`$ both integrands are bounded by $`2e\exp(-y^2)`$ by the inequality following (6), since $`v^2\le1`$. The lower endpoint is $`-2b/\sqrt n`$ and the upper one tends to infinity. Truncating the two tails first gives additive error $`o(1)`$ in the scaled integral compared with the integral of $`\exp(-y^2)`$ from the lower endpoint to infinity. That integral is at least $`\sqrt\pi/2`$. Restoring $`m/\sqrt n`$ proves (25). At $`b=0`$ the two original integrals agree exactly.
