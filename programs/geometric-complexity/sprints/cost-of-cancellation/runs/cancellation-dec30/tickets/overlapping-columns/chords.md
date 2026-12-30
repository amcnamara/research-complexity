# A single subcubic table on almost all of every long chord

Use the full balanced fractional assignment family $K$ of [the model](split.md) on the unit slice. The independent weight interval is $[1-\delta,1+\delta]$ with fixed $0\lt\delta\le1/128$. Use ordinary Euclidean distance on the visible coordinates of weights and all selector totals. This is the ambient distance on prices since the other entries are fixed or zero. Put $\omega=\log_2 7$ and $\nu=(3+\omega)/2\lt2.904$.

**Author control.** For any $0\lt\epsilon,\rho\le 1/2$ and any finite $F\subset K$, there is a single closed subfamily $K'\subseteq K$ with the following properties.

1. It contains $F$ and relative neighborhoods of $F$. On **every** straight segment contained in $K$ of length at least $\rho$, the relative length in $K'$ is at least $1-\epsilon$. Directions can be chosen after the representation. This holds on all faces, at fixed nonuniform weights, and on intersections of tied contacts.
2. One common addition and one common table over $K'$ work at costs
```math
       O\left(n^\nu\log^2(2n)+\space
                  n^2\log\frac{2n}{\rho\epsilon}\right)               \qquad (12)
```
for the added lift and for the positive width separately. All translated word columns are fixed across the entire subfamily, including the losing columns. Costs count inequalities, with unrestricted coefficients. There is no error in support, slack or ties on the subfamily.
3. For example take $`\rho=\epsilon=\exp(-n^{4/5})`$ for large $n$. The second term is then of smaller order. One may retain every vertex of $K$, so the convex hull can be all of $K$.

The control extends [the finite-menu contraction (28)](../dense-mixtures/contraction.md) at `663628d156324a360a8616f0441af114a80999f9`. Its new ingredient is a **continuous common shift depending only on visible prices**. A fixed grid can lose an entire long segment of legal inputs at one of its boundaries. We make the shift vary faster than the potential rounding inputs along most of every such segment. The shift is only used to obtain small errors in a preliminary estimate. All the final cut comparisons remain exact.

## Simultaneous separation along every segment

Let $x$ be the vector of visible coordinates of dimension $m_0\le n^2$ in $`[-2n,2n]^{m_0}`$. Write $\eta=1/(4096n)$. Consider the finite list $\mathcal L$ of affine functions
```math
    b_{iv}-\sum_{u\in B}(X_{vu}-1)
```
for every selector, vertex and subset of the opposite part, including the empty subset. Every member is $B_0$-Lipschitz with $B_0=n+1$. Set $a=\epsilon\rho/8$, $`G=5n\sqrt{m_0}`$ and $M=4(B_0+1)/a$.

Form $Q(x)$ by summing the linear interpolants of the scalar square on a common dyadic subdivision of $[-2n,2n]$ of mesh $`\Delta\le a/(2\sqrt{m_0})`$, taking the first such depth. This auxiliary scalar is unrelated to the earlier addition denoted by $Q$. Choose $\sigma\in[0,2\eta]$ and set
```math
              \theta(x)=\mathrm{dist}(M Q(x)+\sigma,\,2\eta\mathbb Z).
                                                                         \qquad (13)
```
It ranges from zero to $\eta$. Retain exactly the prices of $K$ where every $l\in\mathcal L$ has
```math
              \mathrm{dist}(l(x)-\theta(x),\,\eta\mathbb Z)\ge\mu      \qquad (14)
```
for a common $\mu\gt0$ to be set. This is a closed, finite union of polyhedral regions. At each prescribed price the unsafe equalities at zero margin exclude only finitely many $\sigma$ since the distance wave has slopes of magnitude one between its turns. Avoid them all. Taking $\mu$ strictly below the remaining finite margins gives the neighborhood assertion. It can always be decreased further.

To prove the uniform length assertion consider any unit-speed line $x(s)=x_0+sv$ and an interval of length $\ell\ge\rho$ in the box. Let $s_0=-\langle x_0,v\rangle$. Where the derivative exists,
```math
   \left|\frac{dQ}{ds}-2(s-s_0)\right|\le\space
                 \Delta\sum_k|v_k|\le a/2,\qquad |dQ/ds|\le G .       \qquad (15)
```
Indeed the slope on each scalar piece equals twice the midpoint, and constant coordinates need no derivative. Remove the central interval $`|s-s_0|\lt a`$ at cost at most $2a$. On each of the remaining two intervals $Q$ is strictly monotone and $`M|dQ/ds|\ge6(B_0+1)`$ almost everywhere.

Split these two intervals at turns of (13). Their total number of resulting pieces is at most $4+M G\ell/\eta$ by monotonicity and the derivative bound. On each piece $l-\theta$ is monotone for every $l$, with slope of constant sign and magnitude at least one wherever differentiable, even across the interpolation knots. Its range has length at most $B_0\ell+\eta$. At $\mu\lt\eta/4$ it thus spends length at most $2\mu(4+B_0\ell/\eta)$ within $\mu$ of the grid. This follows by pulling back each interval of length $2\mu$ under a map expanding distances by at least one.

The box diameter is at most $G$. In addition to the finite requirements choose $\mu$ so small that
```math
   2\mu|\mathcal L|(4+M G^2/\eta)(4+B_0G/\eta)\space
                           \le\epsilon\rho/2 .                        \qquad (16)
```
A union bound over functions and pieces gives lost length at most $2a+\epsilon\rho/2\le\epsilon\ell$. This is a deterministic assertion over **all** segments, with no union bound over directions. The length of the grid list enters a coefficient bound only. The table will not enumerate that list.

## Charging the visible shift

The interpolant costs $O(m_0\log(2n/(\epsilon\rho)))$ binary maxima. To see this, on $[0,1]$ the dyadic interpolant to the square at depth $k$ is
```math
       t-\sum_{i=1}^k 4^{-i} T^{\circ i}(t),\qquad\space
       T(t)=\min(2t,2-2t).
```
At each step the tent iterate is zero on the old knots and one at their midpoints, where the old interpolation error is exactly $`4^{-i}`$. This is the construction in [Yarotsky, Proposition 2](https://arxiv.org/pdf/1610.01145#page=7). Rescale the interval and add the required affine terms. A distance wave on $[0,2^k\eta]$ is $`\eta T^{\circ k}(t/(2^k\eta))`$ for $k\ge1$. Choose that interval to cover $M Q+\sigma$, which is nonnegative and at most $4M m_0 n^2+2\eta$. This charges $O(\log(2n/(\epsilon\rho)))$ further maxima. The interpolant itself is used **exactly**. Its difference from a square affects only the length argument.

## Exact column certification

In the contraction proof replace each preliminary rounding of a raw estimate $l$, including the initial totals, by
```math
               z=\eta\left\lfloor (l-\theta)/\eta\right\rfloor .
                                                                         \qquad (17)
```
At every retained price this is read by binary search with the common margin $\mu$. The integer is in a range of $O(n^2)$ positions. Test each integer decision by a clipped ramp and require that decision to be a bit at exact height. Check $z+\mu\le l-\theta\le z+\eta-\mu$. This is [the separated integer rule](../dense-mixtures/thresholds.md#a-short-certificate-for-all-selectors-together). Output the **unshifted** index times $\eta$, so comparisons to nearest integers and sorting of estimates use fixed integer keys, even at ties. Its absolute error from $l$ is at most $2\eta\le1/(1024n)$. Negative indices are allowed.

For clarity the only inherited requirements on preliminary estimates in [(29)–(31)](../dense-mixtures/contraction.md) are a uniform error bound and a common old list at every simultaneous update. For a maximizing shore, write $r_v$ for its opposite count, $g_v$ for total minus the weight to that opposite set and
```math
             E=\sum_v (|z_v-r_v-g_v|-|g_v|/4)_+ .
```
The two-set cut inequality (29) and the prefix error estimate (31) give $E'\le E/8+2n\eta$ here. They use the triangle inequality for the raw rounding error and require no independence of that error. Initially $E\le n(\delta n+2\eta)$. The same $2\lceil\log_2(2n)\rceil+3$ rounds give $E\lt1/16$. Consequently one side of a maximizing shore is a prefix of the final order and the other side is allowed by the nearest-integer restrictions in [the final comparison](../dense-mixtures/contraction.md#a-final-exact-comparison). Each candidate value is a true cut value. Requiring them all nonpositive with the original balance and price conditions is sound, also at exact ties.

The blocked weighted sums in [(15)–(16)](../dense-mixtures/thresholds.md) therefore cost the same $O(n^\nu\log^2(2n))$ total over all rounds and selectors. Only the **realized** preliminary roundings incur margin checks. They all belong to $\mathcal L$, regardless of the path taken. The exact-height and [scale rules](../paired-slack/cone.md) with [the maximum gates](../paired-slack/mixtures.md#a-linear-test-at-exact-evaluations-of-maxima) at `78a4dee43789f983ea8a8558456de85fb10e7b5c` give (12) after homogenizing by $\lambda$, bounding prices and imposing zero prices at zero scale. The cone accepts every retained price at the support height of one polytope. Every accepted price at that height has valid word bounds, even if an unvisited raw expression misses the margin. A single finite scale then suffices for the factorization at all translations, with one dual vector per column across all retained prices. Neither tiny margins nor the number of contacts change the inequality count. The scale and coefficient sizes need not be uniform as the omitted regions shrink.
