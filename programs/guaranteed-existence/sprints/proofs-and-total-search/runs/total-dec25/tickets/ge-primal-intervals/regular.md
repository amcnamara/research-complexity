# How expensive is a repair on regular tournaments?

Fix odd $`n=2r+1\ge3`$. A regular tournament has indegree and outdegree $r$ at every label. The [integer extension](coherent.md) and [older rational lift](../ge-primal-sharing/lift.md) both give zero on these inputs when $`n\ge2K-1`$. Thus the missing triangle value on **every** such input is one.

For $`3\le d\le n`$ let $`M(n,d)`$ be the least absolute mass of a single signed real list of triangle refinements giving one on all regular tournaments, subject to a **minimum** of $d$ fixed comparisons per column. Allow every refinement at or above that minimum, up to the full cube. There is no condition on the list at other inputs for this definition. Then, uniformly in $d$,

```math
M(n,d)=\Theta\left(2^d\sqrt{\frac{n-d+1}{n}}\right). \qquad (7)
```

The lower bound therefore applies also to any exact repair on a larger domain if the added terms have this minimum. At $`d=n`$ it gives $`\Omega(2^n/\sqrt n)`$ even with arbitrary real signs. In particular this rules out extending the bounded-interval list economically by adding only connected spanning triangle terms. A connected graph on all labels containing a cycle needs at least $n$ edges. Even spanning without connectivity costs exponentially, since covering all labels needs at least $`\lceil n/2\rceil`$ edges. This obstruction concerns the **added** columns. If the whole final list consists of such terms the same estimate applies to it. When only the additional list is constrained one must allow for cancellation with the original list in reporting merged costs.

With all degree choices available the regular test alone is cheap. For example at $`d=3`$ the upper bound uses only oriented triangles. Thus it would be invalid to charge every repair the dense price.

## Uniform bound on an arbitrary fixed pattern

Under the uniform distribution on regular tournaments, every specification of $d$ distinct edge directions, whether or not it includes a triangle, has probability at most

```math
C\,2^{-d}\sqrt{\frac{n}{n-d+1}}\quad (0\le d\le n) . \qquad (8)
```

A longer specification can be restricted to any $n$ of its comparisons. Averaging a proposed repair and applying the triangle inequality proves the lower bound in (7). Inconsistent specifications can be discarded. Star columns and all their refinements vanish throughout.

We include a proof of (8). The central enumeration is classical, see [McKay, Theorem 3.1](https://users.cecs.anu.edu.au/~bdm/papers/rt.pdf#page=4). For related subgraph estimates see [Isaev, Iyer and McKay, Theorem 24](https://arxiv.org/pdf/1908.01309#page=21), which uses even degrees for the prescribed subgraph. Here the deleted pattern may be concentrated almost entirely at one vertex and the target residual scores may have any imbalance.

Write $`\beta_m=\sqrt{2/(\pi m)}`$. We need two estimates on independent fair orientations.

1. On $m$ vertices, delete at most $`m+1`$ edges of the complete graph, with maximum deleted degree at most $`(m+2)/2`$. The probability of **any one** outdegree vector for the remaining graph is at most $`C_1 m\beta_m^m`$.
2. With no deletions and $m$ odd, the probability of regularity is at least $`c_1m\beta_m^m`$.

To apply them, first condition on the $d$ prescribed comparisons, of fair probability $`2^{-d}`$. Choose a label $v$ of largest prescribed degree $D$. For its missing comparisons to bring its score to $r$ costs at most $`C_2/\sqrt{n-D}`$ in probability by the maximum binomial atom on $`n-1-D`$ bits. Expose all its comparisons. On $`m=n-1`$ other labels the required scores are now fixed. The second largest prescribed degree was at most $`(d+1)/2`$, since the top two incident edge sets overlap in at most one edge. Estimate 1 therefore applies for every exposure. Divide by estimate 2 at $n$. The ratio $`(n-1)\beta_{n-1}^{n-1}/(n\beta_n^n)`$ is $`O(\sqrt n)`$. Since $`n-D\ge\max(1,n-d)`$, this proves (8).

### Fourier upper estimate

Use independent angles $`\theta_i`$ with normalized uniform measure on the circle, and put $`z_i=\exp(\mathrm i\theta_i)`$. Extracting a score coefficient by integration gives an absolute upper bound by the integral of

```math
\prod_{ij\ {\rm present}}\left|\cos\frac{\theta_i-\theta_j}2\right|
\le \exp\left(-\frac18\sum_{ij\ {\rm present}}|z_i-z_j|^2\right). \qquad (9)
```

Indeed an edge contributes $`(z_i+z_j)/2`$, the target monomial contributes unit modulus, and each unordered edge is counted once. The inequality follows by squaring and using $`1-u\le e^{-u}`$.

Let $`S=\sum_i z_i`$, $`u=m-|S|`$, and choose a unit direction $w$ of $S$, arbitrary at zero. The full squared sum is $`m^2-|S|^2=(2m-u)u`$, and $`\sum_i|z_i-w|^2=2u`$. Below we discretize the direction using a mesh of $m$ points to retain the correct prefactor.

The one-coordinate integral, for $`t\to\infty`$, is

```math
I(t)=\int_{-\pi}^{\pi}e^{-t(1-\cos\theta)}\frac{d\theta}{2\pi}
=\frac{1+O(1/t)}{\sqrt{2\pi t}} .
```

To see this, substitute $`x=2\sin(\theta/2)`$. On $`|x|\le1`$ the Jacobian is $`1+O(x^2)`$, and the remaining original arc is exponentially small. Apply the Gaussian integral and its second moment.

Fix a large absolute constant $A$, say 100. On $`u\gt A`$, the missing edges cost at most $`4(m+1)`$ in the squared sum. The integrand is at most $`\exp((m+1)/2-mA/16-mu/16)`$. With the nearest of $m$ directions, $`\sum_i(1-\Re(z_i\overline{w'}))`$ is at most $`u+O(1/m)`$ by the cosine bound at angle $`\pi/m`$. Summing the resulting upper bounds over the mesh gives at most

```math
O(1)\,m e^{(m+1)/2-mA/16} I(m/16)^m
\le e^{-\Omega(m)}m\beta_m^m.
```

On $`u\le A`$, the full squared sum is at least $`2mu-A^2`$. Call a vertex heavy if its missing degree exceeds $`m/12`$. There are boundedly many heavy vertices by the edge budget. Missing heavy-heavy pairs contribute only $`O(1)`$. Bound a missing pair between two other vertices of low degree by twice each endpoint's squared distance to $w$. For a heavy-light pair use $`5/4`$ times the heavy squared distance plus five times the light one by the weighted square inequality. The resulting missing-edge bound is

```math
O(1)+\sum_i b_i|z_i-w|^2,\qquad
0\le b_i\le 3m/4,\quad \sum_i b_i=O(m)
```

for large $m$. Indeed a heavy vertex pays at most $`5(m+2)/8`$, and a light one at most $`5m/12`$. Thus (9) is bounded by a constant times

```math
\exp\left(-\frac18\sum_i(m-b_i)|z_i-w|^2\right).
```

Replacing $w$ by the nearest of $m$ mesh points changes the common $m$ part by $`O(1)`$ as above. The inhomogeneous part changes by $`O(\sum_i b_i/m)=O(1)`$ as well. Integration and summation give at most

```math
O(1)\,m\prod_i I((m-b_i)/4)
\le O(1)\,m\beta_m^m.
```

Here the relative integration errors multiply to a bounded factor. So does $`\prod_i(1-b_i/m)^{-1/2}`$ since $`b_i/m\le3/4`$ and their sum is bounded. This proves estimate 1, enlarging constants at finitely many small sizes.

### Central lower estimate

For the regular score vector the monomial phase cancels, giving the integral of the product of cosines in (9) without absolute values. It is periodic in each coordinate because $m$ is odd. Where all angles lie within $`\pi/3`$ of some common direction this product is nonnegative, using simultaneous lifts to that arc. The absolute integral on the complement is $`e^{-\Omega(m)}m\beta_m^m`$. Indeed the far-region estimate already suffices there for $`u\gt A`$, while in the near-region mesh sum some coordinate is at least $`\pi/3`$ from the chosen mesh point. Its one-coordinate integral is exponentially small, even after a union bound over the $m$ choices.

By rotation fix the last angle at zero. On the box $`|\theta_i|\le\pi/4`$ the integrand is at least

```math
\exp\left(-\frac18\sum_{i\lt j}(\theta_i-\theta_j)^2
-C_3\sum_{i\lt j}(\theta_i-\theta_j)^4\right)
```

by the Taylor bound for the logarithm of the cosine on a compact subinterval. The quadratic form before the factor $`1/8`$ has matrix $`mI-\mathbf1\mathbf1^\top`$ in the remaining $`m-1`$ coordinates, with determinant $`m^{m-2}`$. The corresponding Gaussian integral on all real coordinates with normalization $`(2\pi)^{1-m}`$ is $`(2/\pi)^{(m-1)/2}m^{-(m-2)/2}`$, a constant times $`m\beta_m^m`$.

Under its normalized Gaussian the covariance matrix is $`(4/m)(I+\mathbf1\mathbf1^\top)`$, so each difference, including a difference with the pinned angle, has variance $`8/m`$. The probability of leaving the box tends to zero by a Gaussian tail bound. The expected sum of fourth powers is at most 96. With probability at least one half for large $m$ the point is in the box and this sum is at most 384. The quartic factor then costs only a constant. Subtracting the possible negative contribution proves estimate 2. Regularity has positive probability at every odd size by the cyclic example.

## A matching rational list at degree exactly $d$

Fix a center $v$ and put $`p=\lfloor(d-1)/2\rfloor`$, $`q=d-1-p`$. Use every pair of disjoint sets $`A,B`$ of other labels with sizes $`p,q`$. Require $v$ to beat $A$ and lose to $B$. For each $`a\in A,b\in B`$ also require $`a\to b`$. These are distinct $d$-edge columns with triangle $`v\to a\to b\to v`$. Their number is

```math
S=\binom{2r}p\binom{2r-p}q pq .
```

In a regular tournament exactly $`r(r+1)/2`$ arrows go from the $r$ outneighbors of $v$ to its $r$ inneighbors. Sum the outdegrees of the former and subtract their $`\binom r2`$ internal edges. Therefore every regular tournament matches exactly

```math
T=\frac{r(r+1)}{2}\binom{r-1}{p-1}\binom{r-1}{q-1}
```

columns. Give each coefficient $`1/T`$, with denominator of $`O(n)`$ bits. Both the largest coefficient and sign are explicit, with no merges. The mass is

```math
S/T=\frac{2r}{r+1}\frac{\binom{2r}r}{\binom{2r-p-q}{r-p}}
=\Theta\left(2^d\sqrt{\frac{n-d+1}{n}}\right).
```

Both binomials are central. The estimate includes zero remaining comparisons by using $`\binom{h}{\lfloor h/2\rfloor}=\Theta(2^h/\sqrt{h+1})`$. This proves (7). Generation takes polynomial time in $n$ per column and $`O(n+d\log n)`$ bits per term. At $`d=3`$ the list uses just $`2r(2r-1)`$ bare triangles and mass less than eight. At $`d=n`$ its cost is within a constant factor of the lower bound for every signed list of that minimum degree. Clearing denominators changes the certified target to $T$. The lower bound holds for integer coefficients as well.

The same calculation applies inside any specified regular leading block of odd order $m$ after fixing the outside tournament and the cut. Count only comparisons internal to the block for a lower bound. All remaining literals are fixed. If the earlier list vanishes there and every surviving repair term has at least $d$ internal comparisons, (8) applies even when the surviving subcubes no longer force an internal violation. This last statement is a condition on the terms after restriction.

## A sharper obstruction for a single class of repairs

Let a repair agree with one on **all** regular tournaments, for instance a correction to the old interval sum for $`n\ge2K-1`$. It may use arbitrary triangle or star refinements. Let $`c_W`$ denote merged coefficients and let $`d_W`$ be the smaller of $n$ and the number of distinct literals of the column. Then

```math
1\le C\sum_W |c_W|\,2^{-d_W}\sqrt{n/(n-d_W+1)} . \qquad (10)
```

In particular a correction competing with cost $`2^{(L^2+L)/2+O(1)}`$, $`L=\log_2 n`$, needs a term with at most $`(L^2+L)/2+O(1)`$ fixed edges. To see this, the bound is decreasing in $`d_W`$. An initial use of the factor $`\sqrt n`$ bounds the minimum by $`O(L^2)`$, where the square-root factor is bounded. A class confined to new terms with minimum degree at least $`(1/2+\epsilon)L^2`$ cannot improve the leading exponent even on this test, for any fixed $`\epsilon\gt0`$. This charges the **correction**. For $`K=O(L)`$ its importance for final mass follows whenever the original list is cheaper than the lower bound by a growing factor, by the reverse triangle inequality.

The regular-only construction does not yet preserve the value on any earlier promised input. The next question is the cost of imposing both requirements on the same list.

[Exact tests](regular.py) check every column in the constructed lists for all admissible thresholds on all 2, 24 and 2,640 labeled regular tournaments of orders three, five and seven. On three and five labels they also count completions of every positive-probability pattern up to the indicated maximum. The Fourier estimates are hand proofs. The construction gives a constant-factor comparison, without asserting exact finite optimality.
