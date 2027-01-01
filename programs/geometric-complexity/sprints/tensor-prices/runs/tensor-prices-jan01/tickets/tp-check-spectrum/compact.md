# Obtaining a single multiplicative function by averaging

This is the independent existence argument for [the spectrum check](review.md). It uses exact additivity of the upper price when constructing the family there. The [published envelope theorem](https://doi.org/10.1007/s00023-024-01486-3) works in a wider setting.

## Compact families

Take a commutative monoid $S$ and a nonempty compact convex set $K$ of real functions on $S$ in the product topology. Each member has $`h(1)=1`$ and $`h(z)\ge1`$ everywhere. Assume that all normalized translates belong to $K$,

```math
(T_xh)(z)=\frac{h(xz)}{h(x)}.
```

Fix $`y\in S`$. There is a single multiplicative $`\phi\in K`$ such that

```math
\phi(y)=\lim_{n\to\infty}\left(\max_{h\in K} h(y^n)\right)^{1/n}.
```

Here $K$ can encode conditions on uncountably many tensors. The proof imposes one multiplier at a time while retaining compactness and convexity. Taking convex combinations of multiplicative functions would generally destroy multiplicativity.

## A weighted average for one multiplier

Write $`G(z)=\max_{h\in K}h(z)`$. Maxima exist by compactness. Since $`h(xz)=h(x)(T_xh)(z)`$, the function $G$ is submultiplicative. Thus $`r=\lim_n G(y^n)^{1/n}=\inf_{n\ge1}G(y^n)^{1/n}\ge1`$ by subadditivity of logarithms. At each power some member attains at least $`r^n`$. For $`n\ge1`$ let

```math
w_j(h)=h(y^j)/r^j,\qquad B_n=\max_{h\in K}\sum_{0\le j\lt n} w_j(h).
```

For every $`t\gt1`$ the ratios $`G(y^j)/r^j`$ are eventually at most $`t^j`$. Absorb the finite prefix in a constant and sum a geometric series to get $`B_n\le C_t t^n`$.

**The denominator grows.** Choose $h$ with $`w_{n-1}(h)\ge1`$. For every $`0\le j\lt n`$,

```math
1\le w_{n-1}(h)=w_j(h)\, w_{n-1-j}(T_{y^j}h)\le w_j(h)B_n.
```

Summation gives $`n\le B_n^2`$. Hence for any $`\epsilon\gt0`$ some $`n\ge1`$ satisfies $`1+B_{n+1}-B_n\le\epsilon B_n`$. Otherwise, once $`B_n\gt2/\epsilon`$, successive ratios exceed $`1+\epsilon/2`$, contradicting the bound for $`t=1+\epsilon/4`$.

**Only two terms remain.** Now take $h$ attaining $`B_n`$, which may differ from the previous choice. Form the member of $K$ given by

```math
H(z)=\frac{1}{B_n}\sum_{j=0}^{n-1}w_j(h)(T_{y^j}h)(z)
=\frac{1}{B_n}\sum_{j=0}^{n-1}\frac{h(y^jz)}{r^j}.
```

The normalized weights sum to one. Shifting and subtracting gives

```math
H(yz)-rH(z)=\frac{r}{B_n}\left(\frac{h(y^nz)}{r^n}-h(z)\right).
```

Its absolute value is at most $`\epsilon rG(z)`$, because $`w_n(h)\le B_{n+1}-B_n`$ and every translate is bounded by $G$. For each positive tolerance this holds for **all** $z$ at once. The corresponding closed subsets of $K$ are nested and nonempty. Compactness gives one member with $`H(yz)=rH(z)`$ for every $z$.

## Retaining every imposed value

The entire subset given by these equations is compact, convex and stable under all $`T_x`$ by commutativity. Its members take the prescribed value $r$ at $y$. Work inside this subset, imposing each additional multiplier in any finite list by the same argument, with its own rate in the current subset. The fixed-rate equations at each step are linear.

For each $x$ the condition $`h(xz)=h(x)h(z)`$ for all $z$ is closed. The finite lists give the finite intersection property inside the original fixed-rate subset. Compactness therefore imposes all these conditions simultaneously. This order of operations selects one function for a given target without claiming that it maximizes every target.

## Formal scope

[Averages.lean](Averages.lean) proves the mass estimate, the slow increment, the boundary estimate, the compactness passage and the one-multiplier result under two growth hypotheses. [Simultaneous.lean](Simultaneous.lean) derives both hypotheses, proves invariance under translation after imposing an equation, and proves `SpectralAverage.realize`. In the formal conclusion every $`t\gt1`$ gives, eventually in $n$ and uniformly for $`g\in K`$,

```math
g(y^n)\le(\phi(y)t)^n.
```

The reverse bound on the maximum follows by using $`g=\phi`$ and multiplying. The application to nonzero tensor classes and the proof that their family satisfies these hypotheses are in the [hand argument](review.md). The formal lemma requires neither a semiring order nor a spectral theorem. See the [replay instructions](review.md#verification).
