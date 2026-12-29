# A matching range bound up to constants under a sink cap

The [lower bound](proof.md) uses only graphs with at most $`n=\lfloor m/2\rfloor`$ sinks. On that domain the cost of keeping a real answer in the interval $`[0,1]`$ has order $`\sqrt n`$. This section gives the upper bound. It holds for any positive sink cap $n$, all component structures and all localities. It uses fractional answers on mixed inputs.

Let $k$ count all sinks, $r$ red sinks, and $s$ red sources other than the origin. These are linear in the specified indicators. There are $`k-1`$ non-origin sources by balance. Let $`z=2k-1`$ count all eligible endpoints, so $`1\le z\le L=2n-1`$. The signed red value $`r-s`$ gives the bit on agreement but may leave the unit interval. The fraction $`(r+s)/z`$ stays in the interval and agrees with the bit, but contains a division. We choose polynomial weights to interpolate between the two.

## Construction

Fix an integer degree budget $`d\ge1`$. Use the [first-kind Chebyshev polynomial](https://dlmf.nist.gov/18.5.E1) $`T_d(\cos\theta)=\cos(d\theta)`$. Set

```math
f(z)=\frac{1-T_d(1-2z/L)}{2d^2z/L},
\qquad g(z)=\frac{1-f(z)}{z},
\qquad F=f(z)(r-s)+g(z)(r+s).
```

These are polynomial divisions with zero remainder. The cosine addition law gives the recurrence $`T_{j+1}(x)=2xT_j(x)-T_{j-1}(x)`$ with $`T_0=1`$, $`T_1=x`$. At one, all the values equal one and differentiation gives $`T_j'(1)=j^2`$ by induction. The first quotient therefore has degree at most $`d-1`$ and constant term one. The second has degree at most $`d-2`$, or is zero at $`d=1`$. Thus $F$ has degree at most $d$, including after multilinearization.

For $`1\le z\le L`$, choose $`\theta\in(0,\pi]`$ with $`\cos\theta=1-2z/L`$. Then

```math
f(z)=\frac{\sin^2(d\theta/2)}{d^2\sin^2(\theta/2)}
\quad\Longrightarrow\quad
0\le f(z)\le\min\left\{1,\frac{L}{d^2 z}\right\}.
```

The two bounds use $`\lvert\sin(du)\rvert\le d\lvert\sin u\rvert`$ by addition and induction, and $`\sin^2(du)\le1`$, respectively. In particular $`g\ge0`$.

## Exact promises, controlled mixed values

The blue corner $`(r,s)=(0,0)`$ gives zero. The red corner $`(k,k-1)`$ gives $`f+zg=1`$. For every other colouring,

```math
F=(g+f)r+(g-f)s\ \ge\ -(k-1)f\ \ge\ -\frac{L}{2d^2}.
```

Replacing $`(r,s)`$ by $`(k-r,k-1-s)`$ gives $`1-F`$, so the same bound holds on the upper excess. The complement argument is an algebraic identity on the count rectangle and requires no relabelling of a graph.

If $`d^2\ge2L`$, then $`f\le1/(2z)\le1/(z+1)`$, which gives $`g\ge f`$. Both coefficients are nonnegative, so the entire count rectangle maps into $`[0,1]`$. For example, at $`n=k=2`$, $`d=3`$, $`r=2`$ and $`s=0`$, the answer is $`22/27`$. Such a row has one extra blue source and two red sinks. Fractionality is genuine.

Write $`B_d`$ for the infimum of the maximum distance to $`[0,1]`$ on mixed inputs over real polynomials of degree at most $d$ satisfying agreement. Take the locality-two domain with $`m\ge4`$ and cap $`n=\lfloor m/2\rfloor`$ again. Combining both arguments gives

```math
\max\left\{1,\frac{n}{2d^2}\right\}\le 1+B_d
\le 1+\frac{2n-1}{2d^2},
\qquad B_d=0\quad\text{if }d^2\ge4n-2.
```

The upper bound concerns the indicated cap. A general source-valid description can have many more sinks. The degree lower bound still applies to that larger domain by restriction.
