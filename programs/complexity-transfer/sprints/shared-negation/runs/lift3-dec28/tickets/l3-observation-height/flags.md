# What the comparison forces on individual coordinates

Let $w$ now denote the number of distinct observed bits and $r$ the upper raw **weight** in a [charged pair](price.md) with port $i$. On its paired domain use

```math
 b_j(x)=H_j(x)-H_j(x-e_i),\qquad j=1,\ldots,w.
```

These differences are bits by monotonicity. Their OR is the change event. Give arbitrary nonnegative real weights $\alpha_j$ to them, requiring $`Z=\sum_j\alpha_j b_j`$ to lie in $`[1,A]`$ whenever the event occurs. Take $`1\le A\le w`$. Every weight can be capped at $A$ since a larger weight can only occur on an unused bit. For unit weights $A$ is just the largest number of simultaneous changes at this physical pair. Repeated flags can be ignored.

Apply [the quadratic conclusion](price.md) at error $`1/4`$. On each charged pair and for **every** such choice of weights, one has the two implications below. Take polynomial approximants of the individual differences, at uniform error $`1/(10000wA)`$ on the paired domain only.

* If their degrees are at most $t$, then $`t\sqrt A=\Omega(P)`$.
* If their spectral norms are at most $N$, then $`\sqrt A\log_2(5+2wN)=\Omega(P)`$.

The constants are common to the rectangle. These force a hard flag for each price, possibly different flags on different pairs or between prices. Bounds on the two individual **output** restrictions at their respective weights imply bounds on the difference by subtraction, doubling the error and norm and taking the larger degree.

## Combining the approximations

Let $F$ be the weighted sum of the chosen approximants, put $`u=F+10^{-4}`$, $`D=\lceil4\sqrt A\rceil`$ and use the Chebyshev polynomial given by $`T_0=1,T_1(z)=z,T_{l+1}=2zT_l-T_{l-1}`$. Approximate the change bit by

```math
 1-\frac{T_D(1+(1-u)/A)}{T_D(1+1/A)} .
```

On a change, $`1\le u\le A+2/10000`$ so the numerator has absolute value at most one by the cosine recurrence. The denominator is at least $`\cosh(4)`$ because $`\cosh(1/\sqrt A)\le1+1/A`$ by the power series and $`T_D(\cosh s)=\cosh(Ds)`$. On no change, $`0\le u\le 2/10000`$. Between the two arguments the derivative of $T_D$ has magnitude at most $`D^2 T_D(1+1/A)`$ by differentiating the hyperbolic identity and using $`\tanh(Ds)\le Ds\le D\sinh s`$, including the limit at zero. Hence the approximation error there is at most $`2D^2/(10000A)\le1/200`$.

The degree is at most $Dt$ even after multilinearization. The spectral norm of the numerator argument is at most $`2+wN`$. The norm is submultiplicative since products of Walsh characters are characters. The recurrence then bounds the norm of the final approximation by $`1+(5+2wN)^D`$. The lower bounds on the event give both implications.

**Without external fooling results.** An exact degree bound $t$ per bit after conditioning on raw weight, even allowing different representations for different bits, suffices to force linear height if $`t\sqrt A\le cP`$ uniformly for a sufficiently small constant $c$. The same holds with all the small-group rank data, using the degree argument on each installed edge with that data fixed separately at the two endpoints. In this last statement weights may be chosen anew on each such restricted domain. The spectral conclusion requires the profile count in [the cost proof](price.md). A constant bound on simultaneous changes per pair would force linear degree and exponential norm up to the stated weight factor. The physical gate cap by itself does not give that overlap bound.
