# Counting grid points in thin comparison regions

RED · Finite precision lemma · Uses no coefficient bound

Let $`d\ge1`$ and let $C$ be a closed polytope inside a bounded box in $`\mathbb R^d`$. Coefficients may be real. Fix $`0\lt\alpha\le1`$, and take an integer

```math
H\ \ge\ 64 d^3/\alpha.
```

There is a finite family of slices $`C\cap E`$ by affine flats with the following properties.

1. They cover all integer points of $C$. Each $E$ is spanned by lattice points, and for $`s=\dim E`$ there are at most $`(H+1)^{d-s}`$ such slices of dimension $s$.
2. For **any** $`p\in C\cap E\cap\mathbb Z^d`$ and $`z\in C\cap E`$ there is $`y\in C\cap E`$ with

```math
z'=(1-\alpha)z+\alpha y\in p+2\mathbb Z^d.
```

Thus $p,z'$ and their midpoint are grid points of the same slice, and $z'$ differs from $z$ by at most $`\alpha`$ times the box width in each coordinate.

3. Each $E$ meets any axis-parallel integer cube of side $H$ in at most $`(H+1)^s`$ grid points. Hence for a fixed dimension, the number of slices is paid for by the loss in possible grid points per cube. The slices are fixed for the whole polytope **before** choosing which cubes to count.

In fact if $`s_E=\dim E`$ for the retained leaves, then

```math
\sum_E (H+1)^{s_E}\le (H+1)^d.
```

Assign a node of dimension $s$ capacity $`(H+1)^s`$. Its children have at most that total capacity, by the branching bound below. Induction from the root proves the inequality, including when some grid points are initially absent.

No removal of grid points near cell boundaries is needed. The assertion only counts sections of existing regions. It does not require their effective construction.

## Proof using flatness

Use the classical flatness bound that a compact convex set missing $`\mathbb Z^s`$, $`s\ge1`$, has width at most $`32s^3`$ in some nonzero integer direction. Width is maximum minus minimum of the linear functional. The bound is deliberately loose. For a stronger explicit estimate see [Averkov et al., page 2](https://arxiv.org/pdf/1911.03511#page=2), [published version](https://doi.org/10.1007/s00229-021-01363-x). An elementary proof sufficient here is given below.

Start at $`E=\mathbb R^d`$. Drop any slice without grid points. Identify a current $s$-flat with $`\mathbb R^s`$ in affine lattice coordinates, so its grid is $`\mathbb Z^s`$. This is immediate at the root. Each subsequent cut is by a primitive integer functional at an integer level. Such a functional extends to integer coordinates by the Euclidean algorithm, so the property persists.

Write $K$ for the current section in these coordinates. If $s=0$, stop. Also stop if **every translate** of $`(\alpha/2)K`$ contains a grid point. In this case translate by $`(p+(1-\alpha)z)/2`$ in the current coordinates. The lattice point obtained is the desired midpoint. Affine lattice coordinates preserve the averaging identity, including parity relative to $p$.

Otherwise apply flatness to the missed translate. In the indicated direction $K$ has width at most $`64s^3/\alpha\le H`$. Dividing by the common divisor makes the direction primitive without increasing width. The integer levels meeting $K$ give at most $H+1$ children, each of dimension one less in the ambient affine flat. No new inequalities appear within a child, only an equation. This proves the leaf count by depth. Finally some $s$ original coordinates are injective on $E$ by row rank. This proves the local cube bound, regardless of the slopes of the cuts.

## A direct width estimate

For completeness suppose a nonempty compact convex body $K$ misses the integer lattice and **all** nonzero integer widths exceed $`32s^3`$. If necessary thicken it slightly to make it full dimensional. Compactness and positive distance from the lattice permit this. Choose a simplex of maximum volume in $K$, with base vertex $v$ and matrix $B$ of the other vertices minus $v$. In coordinates $x=v+Bu$ every point of $K$ satisfies $`|u_j|\le1`$, by replacing vertex $j$ and comparing determinants. Therefore for every nonzero $`a\in\mathbb Z^s`$,

```math
32s^3\lt\mathrm{width}_a(K)\le 2s\lVert B^\top a\rVert_\infty .
```

Take $4s$ independent random vectors with independent uniform coordinates on $`[0,1/(4s^2)]`$. Let $U$ be their sum and $X=v+BU$. The coordinates of $U$ are nonnegative with sum at most one, so $X$ stays in the simplex. For $`r=1,2,\ldots`$ group the nonzero frequencies by

```math
16s^2r\le \lVert B^\top a\rVert_\infty\lt16s^2(r+1).
```

Distinct transformed frequencies are separated by more than $`16s^2`$ in maximum norm by the width inequality applied to their difference. Packing disjoint cubes of side $`16s^2`$ about them shows there are at most $`(2r+3)^s`$ in this group.

For one uniform vector, integrate the exponential in a coordinate of maximum frequency. The absolute value is at most $`4s^2/(\pi\lVert B^\top a\rVert_\infty)\le1/(4r)`$. All other factors have magnitude at most one. By independence,

```math
\sum_{a\ne0}\left|\mathbb E e^{2\pi\mathrm i\,a\cdot X}\right|\le\sum_{r\ge1}(2r+3)^s(4r)^{-4s}\le(5/256)^s\sum_{r\ge1}r^{-3s}\lt1/2.
```

To see the contradiction using just finite sums, put

```math
f_L(t)=\left|L^{-1}\sum_{j=0}^{L-1} e^{2\pi\mathrm i jt}\right|^{2s},\qquad c_L=\int_0^1 f_L(t)\,dt.
```

Its constant coefficient $`c_L`$ is the sum of squared probabilities for the sum of $s$ independent uniform indices. There are at most $sL$ possible sums, so $`c_L\ge1/(sL)`$. Every Fourier coefficient of $`f_L/c_L`$ has magnitude at most one by nonnegativity. The product of these normalized functions on the $s$ coordinates of $X$ has expectation greater than $1/2$, by expansion and the preceding frequency bound.

On the other hand, some coordinate of every point of $K$ stays at distance at least a fixed $`\delta\gt0`$ from the integers, with the coordinate allowed to vary. In that coordinate the geometric sum gives $`f_L=O_\delta(L^{-2s})`$, and the other factors before normalization are at most one. The normalized product is uniformly $`O_{s,\delta}(L^{-s})`$. This contradicts the expectation bound. The width estimate and the section argument are hand proofs.
