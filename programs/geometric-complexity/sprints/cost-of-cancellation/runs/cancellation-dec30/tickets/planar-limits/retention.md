# How much of the limiting sign information can one lift keep?

The [sum obstruction](shadow.md) asked for all limiting heights together. Here the lift can choose **different** pieces to keep at each price and change their weights freely. We give a necessary count intrinsic to one positive lift and a control matching its order. The qualification is the sign information retained, with no assumption that the originally supplied addition survives.

## A local version of the normal cone test

On the cube $`Y=[-1,1]^d`$ of prices annihilating the plane, let $\phi$ be the support of one positive lift with $l$ inequalities, evaluated at the affine price $w(y)$ from the example. Assume finite attained values throughout this cube. There may be free equations and unbounded fibers. Write $F(y)$ for the full maximizing face in the lift. For $x$ interior to $Y$ put

```math
 C_x=\{y\in Y:F(x)\subseteq F(y)\}.
```

This is the slice of the normal cone. We use a finite list of affine forms $f$ on $Y$. Say the lift retains their signs at $x$ if for some affine $a$ and some positive numbers $`\gamma_f`$,

```math
 \phi(y)\ge a(y)+\sum_f\gamma_f |f(y)|\quad(y\in Y),
 \qquad \text{with equality at }x .                                  \qquad (25)
```

The coefficients, list and affine term may depend on $x$. For example a maximum of sums retains all terms with positive weight in a branch winning at $x$. An extra convex polyhedral summand in that branch is harmless by using one of its supporting planes.

**Exact criterion.** For forms nonzero at $x$, (25) is equivalent to each form keeping its weak sign on $`C_x`$. Thus even different active branches or separate certificates for the individual forms imply a simultaneous certificate for their union. This is the [normal cone idea (17)](../dense-mixtures/walls.md) applied on the observed affine slice, with a separate positive scale permitted at each price.

To prove it, write the support as a maximum of finitely many affine functions on $Y$ using a finite point and ray description of the lifted polyhedron modulo lineality. Recession evaluations are nonpositive on $Y$. Any vanishing at the interior point $x$ vanishes identically there. Thus $`C_x`$ is precisely where all pieces active at $x$ are still active. The inactive comparisons are strict at $x$, so $x$ is in the relative interior of $`C_x`$. On this cell $\phi$ is affine. A convex minorant touching there at $x$ agrees throughout $`C_x`$, by extending segments through $x$ inside the cell. A sign reversal would give a strict midpoint gap for the corresponding absolute value, impossible with positive weight.

Conversely let $`a_0`$ be the average of the affine pieces active at $x$. Then $`\phi-a_0`$ is nonnegative and vanishes precisely on $`C_x`$. Under the sign condition the nonnegative function

```math
 g(y)=\sum_f\big(|f(y)|-\mathrm{sign}(f(x)) f(y)\big)
```

vanishes there too. Some $\epsilon\gt0$ has $`\epsilon g\le\phi-a_0`$, by comparing at vertices of the common finite piecewise affine subdivision. Expanding this inequality gives (25) with all weights $\epsilon$.

## A quantitative necessary resource after redesign

Put $`N=2^b`$. In the [two-scale construction](shadow.md#counting-the-necessary-inequalities-on-one-lift) use the $dN$ forms $`f_{ij}`$ inside (15) with first $d$ bits the unit vector at index $i$ and last $b$ bits encoding $0\le j\lt N$. They obey

```math
 |f_{ij}(y)-(y_i-j/N)|\le1/(8N)\quad(y\in Y).
```

Use grid points $x(k)$ with coordinates $`(k_i-1/2)/N`$, $`0\le k_i\le N`$. Here $`f_{ij}`$ is positive exactly when $`k_i\gt j`$, and never zero. For each $x=x(k)$ retain any signs allowed by (25). Let $`g_i(x)`$ count how many candidate indices in $`\{0,\ldots,N\}`$ for coordinate $i$ agree with all its retained thresholds. They form a consecutive interval containing $`k_i`$. If at most $u$ thresholds are omitted in that coordinate, $`g_i(x)\le u+1`$.

A grid point with the same optimizer face belongs to $`C_x`$. Hence the number of points sharing that face is at most $`\prod_i g_i(x)`$. Summing reciprocal bounds over each face and using the tight sets of its inequalities gives

```math
 \sum_{x\ \mathrm{on\ grid}}\frac{1}{\prod_i g_i(x)}\le 2^l,\qquad
 \mathbb E_x 2^{\sum_i\log_2((N+1)/g_i(x))}\le 2^l                     \qquad (26)
```

for a uniform grid point. In particular if at most $u$ signs are omitted per coordinate at every grid point then

```math
 l\ge d\log_2\frac{N+1}{u+1}.                                         \qquad (27)
```

No locations of the omissions have to be common across grid points. The same bound holds for an average of at most $u$ omissions over coordinates and grid points by Jensen's inequality applied to (26) and then to the logarithm. Keeping all signs gives the quadratic example at $b=d$. At $l=O(d)$ one has to omit a constant fraction on average. More precisely the remaining interval lengths in (26), rather than just the number omitted, control the cost.

## An upper bound of the same order

Choose $`M=2^a`$ with $0\le a\le b$. For each coordinate use the polygon with support on the slice

```math
 \max_{0\le j\le M}\{2s_j y_i-s_j^2\},
 \qquad s_j=-1+2j/M,\qquad j\text{ integral}.                           \qquad (28)
```

Its readout on the original prices uses $`y_i=\xi_i`$ and the scale $\lambda$ for the constant. A lift costs $2a+2$ inequalities by the cyclic polygon construction of [Bogomolov, Fiorini, Maksimenko and Pashkovich, v2, Lemma 1](https://arxiv.org/pdf/1401.8138v2#page=3) ([journal](https://doi.org/10.1007/s00454-015-9682-1)). Concretely use the [folded lift](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/deep-summand/depth.md#a-folded-lift) at `d9683e56eef3fdfbee96a6a52d56f30192899aff`. Start with $(z,z)$ for $0\le z\le1$. Map $(v,w)$ to $(v/2+t,w/4+t)$ for $0\le t\le1-v$. The two endpoints on a parabola vertex produce the left and reflected right halves of the next dyadic grid on the parabola. Both maps are affine and intermediate points lie on their segment, proving the hull equality inductively. Rescale the final grid affinely on the parabola coordinates to give (28).

Take the sum of the $d$ polygons as the new addition. For the whole fractional box add the ordinary loss factors of (12) and the polygon lift slacks, once per visible sum. Equivalently take the product of the ordinary positive outer lift and these polygon lifts, with sum output. The total positive cost is at most

```math
 2tpq+pq+t(p+q)+2+d(2a+2).                                             \qquad (29)
```

At every grid point the maximizing indices in (28) are the nearest grid sites, including both at ties. Therefore coordinate $i$ ranges over an interval of length at most $2/M$ in $`C_x`$. Indeed keeping a product optimizer requires keeping each of its maximizing sites. Only thresholds $j/N$ in that interval enlarged by $1/(8N)$ at each end can change sign. At most $2N/M+1$ thresholds per coordinate lie there, since the enlarged length in grid units is at most $2N/M+1/4$ and $N/M$ is integral. The criterion proves simultaneous retention of all other signs with positive weights at this price.

For $t=1$, $p=q$ growing, $b=d=pq-2$ and growing $a\le b$, the allowance $u=2N/M+1$ makes (27) at least $d(a-2)$, while (29) is $O(d(a+1))$. This gives the sharp order for this retention requirement. The upper bound changes the addition freely and works over the entire test, though sign retention is measured on the slice. Neither (25) nor a bound on the omissions is required for unrestricted paired width. In fact the ordinary outer lift alone has constant support on this slice and can drop every one of these thresholds.
