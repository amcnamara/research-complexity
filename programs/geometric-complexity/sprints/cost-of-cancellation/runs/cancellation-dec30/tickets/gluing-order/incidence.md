# One price for the number of selected rims

COARSE · Author proof · [Three-disk family and circuit model](orders.md)

**Adverse test.** Identify **all** $m$ rim prices with one real number $t$. This keeps the three disk prices per rim independent. The one scalar answer becomes

```math
K(x,t)=\sum_{i=1}^m \max\{h_0(x_i), h_1(x_i)+t\}.
```

With $`t=0`$ the target is a sum of $`3m`$ positive parts. Each maximum is necessary by pointedness. With variable $t$ the minimum $G$ satisfies

```math
G=3m+s,\qquad
5^m\le 2^s\sum_{j=0}^{\min(s,m)}\binom mj 3^j,
\qquad \frac{7m}{2}\lt G\le 5m . \qquad (1)
```

Thus **one extra priced coordinate** forces more than half a maximum per rim beyond the unpriced optimum. The slopes span $`3m+1`$ dimensions, since the parity sum is not affine in the bits. This is an excess over the dimensional bound for growing $m$. The exact cost with one common price remains open.

Use arbitrary signed affine gates and count physical binary maxima under arbitrary sharing, depth and changes of decomposition. Uniformly bounded error at each length on all real prices is allowed. Homogenize as in [the direct sum proof](orders.md#charging-a-strict-comparison-only-once) **before** setting $`t=1`$. The proof on this slice alone requires exact values. The upper bound plugs the same wire into the local comparisons of the earlier construction. The aggregate has range $`0,\ldots,m`$ on configurations. Its affine lift readout sums $m$ bits, and the earlier linear wiring and bit estimates suffice. No enumeration or extra nonlinear gate is used for this summation.

## An incidence bound using path slacks

Let $f$ on $`\mathbb R^d`$ be the maximum of finitely many affine functions. Suppose $X$ is a nonempty finite set of points where the slopes of the maximizing forms affinely span $`\mathbb R^d`$. For each of the original forms $a$ put

```math
X_a=\{x\in X:f(x)=a(x)\}.
```

For a finite set $Y$ write $`H_s(Y)`$ for the dimension of the restrictions to $Y$ of polynomials of total degree at most $s$. Every binary affine decision tree of depth at most $G$ computing $f$ by affine readouts on the full-dimensional open leaves satisfies

```math
G\ge d,\qquad
|X|\le 2^{G-d}\max_a H_{G-d}(X_a). \qquad (2)
```

The tree may test arbitrary linear combinations with biases. A signed graph yields such a tree by resolving each physical comparison once in topological order. Skip identities and tests with only one open outcome. Each remaining split cuts an open convex region into two nonempty open regions. Leaf closures are their weak path halfspace intersections, by interpolation with a strictly feasible point.

**How many leaves touch a test point?** A leaf readout agrees identically with an original form $a$ since an open region cannot be covered by finitely many proper hyperplanes. By continuity its closure $C$ satisfies $`f=a`$. At $`x\in C\cap X`$ the active path normals must span dimension $d$. Otherwise a short line segment through $x$ in a common null direction stays in $C$. Every form maximizing at $x$ is bounded by $a$ on the segment with equality at its midpoint, so their slopes all agree along this nonzero direction, a contradiction.

Keep tree nodes whose closures contain $x$. A strict comparison at $x$ keeps just its chosen child. An equality keeps both, by interpolation toward either child's interior point. Thus after contracting unary nodes every path to a retained leaf has at least $d$ binary splits. At least $`2^d`$ leaves touch $x$. This reasoning counts distinct full-dimensional leaves even if the circuit ties identically on an entire branch.

**How many test points touch a leaf?** At $`x\in C\cap X`$ at most $`G-d`$ path inequalities have positive slack. Multiply their affine slacks, taking an empty product as one. This polynomial is positive at $x$. At another $`y\in C\cap X`$ at least one factor must vanish. Otherwise all path equalities at $y$ also hold at $x$, and those equalities have full rank. Hence these polynomials interpolate the individual points on $`C\cap X`$. Their number is at most $`H_{G-d}(X_a)`$ since $`C\cap X\subseteq X_a`$. The argument allows redundant inequalities, nonsimple vertices and unbounded leaves.

Double-count incidences using at most $`2^G`$ leaves to obtain (2). Merely specifying $d$ tight positions along the path would give $`\binom Gd`$ in place of the polynomial dimension. Here the geometry of the test set gives a smaller bound.

## Five ties per rim

On $`t=1`$ a triple $`b\in\{0,1\}^3`$ has score $`x_i\cdot b`$ plus its parity. Use the origin and the four sign vectors $`2b-1`$ for **even** triples $b$.

* At the origin the four odd triples win. They form a tetrahedron.
* At $`2b-1`$, the even triple $b$ and its three single-bit flips win. A flip loses one in the dot product and gains one in parity. Every larger change loses strictly. These four slopes also form a tetrahedron.

Every odd triple wins at four of the five points and every even triple at one. Taking the product gives $`|X|=5^m`$ full-dimensional ties for $`d=3m`$, because maximizing slopes are Cartesian products. Each global affine form wins on a product of local sets of size at most four. On each local set all functions are spanned by one constant and at most three additional functions. A monomial of degree at most $s$ touches at most $s$ rims. Expanding in those local bases gives

```math
H_s(X_a)\le\sum_{j=0}^{\min(s,m)}\binom mj 3^j .
```

Equation (2) proves the first inequality in (1). If $`s\le m/2`$, its right hand side is at most $`2^m6^{m/2}=(\sqrt{24})^m\lt5^m`$. This proves the strict gap without asymptotics.

The same argument applies to the homogeneous decision depth before the price is fixed. A nonzero homogeneous linear comparison cannot be identically zero on $`t=1`$. Thus for disjoint groups of rims, each with its own common price, the [direct sum](orders.md#charging-a-strict-comparison-only-once) adds the local depth bounds from (1), using five for a singleton. Applying the independent-block sum within a group would have assumed independent copies of $t$. Equation (2) avoids that assumption.

## Sharper constant using the upper bound theorem

For this particular product one can improve the asymptotic constant in (1) with a classical external result. The incidence argument through the $`2^d`$ lower bound still applies. Replace the polynomial dimension estimate by an upper bound on **all** vertices of one leaf.

**Established input.** [McMullen, Mathematika 17 (1970), upper bound theorem](https://doi.org/10.1112/S0025579300002850) bounds the number of facets of a $d$-polytope on $F$ vertices by that of the cyclic polytope. Use polarity and the cyclic facet count. Only this sharpening uses that theorem. The [prior lift calculation](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/sparse-count/regions.md) at `b63ca8dd2a97f3987d300b82608e3486eb0328af` already applies it to a capped polyhedron. Here the polyhedron is one decision leaf in the space of prices.

A leaf touching $X$ has slack map with injective linear part by the active rank argument. Impose one upper bound on the sum of its nonnegative slacks, large enough to keep all tested vertices and one interior point strictly below the cap. This bounds the polyhedron and preserves dimension $`d=3m`$. It has at most $`F=d+s+1`$ facets. For $`b=\lfloor d/2\rfloor`$ the cyclic count is $`\binom{F-b}b+\binom{F-b-1}{b-1}`$ in even dimension, $`2\binom{F-b-1}b`$ in odd dimension. In either case there are at most $`2\binom{b+s+1}{b}`$ vertices. Thus

```math
5^m\le 2^{s+1}\binom{b+s+1}{b}.
```

With $`c=\liminf s/m`$, taking roots along a realizing subsequence and using the binomial theorem gives

```math
5\le 2^c\frac{(3/2+c)^{3/2+c}}{(3/2)^{3/2}c^c}.
```

Here one may take $G$ minimal, so $`1/2\le c\le2`$. The right side increases strictly since its logarithmic derivative is $`\log(2(3/2+c)/c)`$. At $`c=71/125`$ it is strictly less than five, equivalently $`2^{142}517^{517}\lt 5^{250}142^{142}375^{375}`$. Consequently **$`\liminf G/m\gt 3.568`$**. The polynomial variant (2) remains useful when the tested points have additional low-degree relations.

## Limits, verification and comparison

Identifying **also** every triple of disk prices with the same triple collapses $K$ to a multiple of one four-input support, hence just five maxima. The independence of the disk inputs matters. These tests constrain value circuits after redesign. They supply no obstruction to a pair of cheap ordinary lifts or to a general compression theorem. The weighted family is a tractable control.

[Yao and Rivest, Theorem 1](https://people.csail.mit.edu/rivest/pubs/YR80.pdf#page=2) use a face adversary for deciding membership in a given polyhedron. Products of nonincident linear forms occur in [Kohn and Ranestad, arXiv:1904.02123v3, (1.4) and Section 3](https://arxiv.org/pdf/1904.02123v3#page=4) as Wachspress numerators on simple polytopes. We use only the elementary point separation property of a product on a path. The step to compare for priority is (2), combining the number of incident leaves with the polynomial dimension on the tested winning set, and its application after identifying the prices. Neither external result is a premise.

Run `python3 -B incidence.py` in this directory. [The finite check](incidence.py) verifies the five slope spans and the incidence multiplicities, checks slack separation on the five-gate single-rim readout, evaluates (1) with integers and checks the strict numerical comparison in the sharpening. For 64 rims (1) gives at least 34 extra gates. The check includes possible degenerate weak records and does not infer a full-dimensional leaf count from them. The proof of (2) and its application are hand arguments.
