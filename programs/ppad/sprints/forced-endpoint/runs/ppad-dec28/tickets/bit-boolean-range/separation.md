# Coefficient separation before any symmetry assumptions

Use the [source-only equations](negative.md) on a pool of size at least $`4d`$ and put $`C=\binom{3d}d`$. Any two different real solutions $b,c$ of (2), even omitting the pure conditions, satisfy

```math
\max_{|A|=d}|b_A-c_A|\ \ge\ 2^{-d/2} C^{-2}.
```

The same bound applies on any selected subpool of at least $`4d`$ names on which the restrictions differ. Thus the system has no nonconstant continuous path of solutions. No integrality or a priori norm bound on the coefficients is needed.

## Recovering a coefficient from larger sets

Write $w$ for source weight in this argument. Congruence at degree $r$ means equality modulo $`(w+1)Q`$ with $`\deg Q\le r-1`$. For a degree at most $d$ polynomial $h$, put $`h_A=\lambda_A(h)`$ for $`|A|=d`$. Its normal form gives

```math
\lambda_T(h)=\frac1C\sum_{A\subseteq T,\ |A|=d}h_A,\qquad |T|=3d.
```

Fix one set $D$ of size $d$ and enlarge it to $U$ of size $`4d`$. Let $`a_i`$ be the mean of $`h_A`$ over $d$-element subsets of $U$ with $`|A\cap D|=i`$. For each $`j=0,\ldots,d`$ the mean of $`\lambda_T(h)`$ over the $`3d`$-element subsets having $`|T\cap D|=j`$ is

```math
p(j)=\frac1C\sum_{i=0}^d\binom{j}i\binom{3d-j}{d-i}a_i.
```

This is just sampling a uniform $A$ within $T$ and counting how many names came from $D$. The polynomial has degree at most $d$, and its formal value at $`3d`$ is $`h_D`$. In Lagrange interpolation from the given integers the absolute coefficient of $`p(j)`$ at $`3d`$ is

```math
\frac{\prod_{0\le l\le d,\ l\ne j}(3d-l)}{j!(d-j)!}
\ \le\ C\binom dj.
```

In particular $`|h_D|\le 2^d C\max_{T\subseteq U,\ |T|=3d}|\lambda_T(h)|`$.

## Applying the cube of the difference

Take $B,E$ to be the degree $d$ normal forms of $b,c$ and set $`h=B-E`$. By (2), $`B^2-B`$ and $`E^2-E`$ are congruent to zero at degree $`2d`$. Hence $`h^3-h`$ is congruent to zero at degree $`3d`$, by

```math
h^3-h=(B^2-B)(B+1-3E)-(E^2-E)(E+1-3B).
```

Put $`M=\max_A |h_A|`$. Expand $`\lambda_T(h^3)`$ using the homogeneous normal forms. At most $`C^3`$ ordered triples contribute. Each product of three coefficients has magnitude at most $`M^3`$ and the functional on any monomial has magnitude at most one. Thus $`|\lambda_T(h)|\le C^3M^3`$ for every such $T$. The preceding inversion yields $`M\le2^d C^4M^3`$, proving the claim for $`M\ne0`$.

There is even no nonzero first-order variation in the normal coefficients. A variation $H$ of $B$ must satisfy $`(2B-1)H`$ congruent to zero at degree $`2d`$. Multiplying again by $`2B-1`$ gives $H$ congruent to zero at degree $`3d`$, since $`(2B-1)^2-1=4(B^2-B)`$. Inversion gives all its coefficients zero.

## Additional arithmetic from graph inputs

For an actual degree $d$ completion, a separate bound holds already on every individual set $A$ of size $d$. Choose any $`d+1`$ permitted sink names of the same colour. Let $`m_j`$ be the number of ones on the rows with $j$ selected names of $A$ and $`j+1`$ of these sinks. These counts involve no extrapolated inputs. Then

```math
b_A=\sum_{j=0}^d\frac{(-1)^j m_j}{\binom dj},
\qquad |b_A|\le2^{d+1}-1.
```

Indeed the mean at $j$ is $`m_j/(\binom dj\binom{d+1}{j+1})`$. It has degree at most $d$ by independent inclusion probabilities. Interpolating at $`-1`$ multiplies that mean by $`(-1)^j\binom{d+1}{j+1}`$. Every term containing a sink disappears at the formal weight. The size bound follows by bounding the means by one.

In particular the denominator divides the least common multiple of the $`\binom dj`$. This is a finite list at fixed degree and it is independent of the chosen sink reservoir. Neither discreteness argument forces all mixed coefficients to coincide when $d$ grows.
