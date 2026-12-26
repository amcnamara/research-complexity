# A finite interpolation correction for active rows

[Board model](stars.md) · [Coupling checks](masks.py)

Fix a block of $`h\ge1`$ holes on $m$ rows. No within-row sources in the block are required. Let $r$ be the number of rows meeting these holes, and use the polynomial $`f(t)=t^r`$ with $`0^0=1`$. It has ordinary cost at most one at each $`t\in[0,1]`$. Allow each row independently with probability $t$ and demand that every **other** row miss the block. An ordinary term is a literal cube with no required source.

**Claim.** For $`t_i=i/h`$ let the functional

```math
L(f)=\sum_{i=0}^h\left(\alpha_i f(t_i)+\beta_i f'(t_i)\right)
\qquad (12)
```

vanish on all polynomials of degree at most $h$. Then $`L(t^r)`$ as a function of the board has a finite expansion in refinements of same-hole collisions with charge at most

```math
C^h m^2\sum_i(|\alpha_i|+|\beta_i|) . \qquad (13)
```

The constant $C$ is absolute. The value-only coupling comes from [Tripodo, Lemmas 17–18](https://hexagonmath.org/pdf/2611.01187v1#page=8). We need derivatives because multiplying by $r$ turns a value test into $`t f'(t)`$. We give an exact finite construction including this step.

## A signed sum on a short grid

On an interval $`[a,a+s]\subseteq[0,1]`$ take $`2h+1`$ equally spaced nodes. Suppose $`\rho_z`$, indexed by $`0\le z\le2h`$, annihilates degree through $h$ at the nodes. We first prove collision cost at most

```math
C_0^h m^2 s^2 \sum_z |\rho_z|
\quad\text{for}\quad
\sum_z \rho_z f(a+sz/(2h)). \qquad (14)
```

Independently assign every physical row to the always allowed set with probability $a$, to each of $`2h`$ bins with probability $`s/(2h)`$, and otherwise to the always forbidden set. At node $z$ additionally allow a uniform $z$-subset of bins. For fixed chosen bins, the allowed rows are independent with the desired probability. Now condition instead on all row assignments. A hit in the forbidden set kills every term. Otherwise if $j$ bins have a hit, the conditional probability that all hits are allowed equals $`(z)_{\underline j}/(2h)_{\underline j}`$. For $`j\le h`$ the signed sum is zero. Hence for each assignment we may multiply the signed sum of cost at most $`\sum_z|\rho_z|`$ by the event that at least $`h+1`$ bins have hits.

Partition this event by its first $`h+1`$ active bins in order, imposing earlier required misses by a single negative cube. There are at most $`2^{2h}`$ choices. With maximum bin population $K$, the all-active event for these designated bins costs $`K^2 2^{O(h)}`$ in collisions. Indeed use the [local division into halves](cover.md) on groups of rows in place of single rows. The hit and miss formulas still hold for a group. At one hole and two groups partition each by its first positive row, requiring at most $`K^2`$ actual collision columns. An empty designated group gives zero.

Write $Y$ for the total number of rows in bins. A nonempty case has $`Y\ge2`$, hence $`K^2\le2Y(Y-1)`$. The mean of the latter bound is $`2m(m-1)s^2`$. This proves (14). Simply paying the maximum bin size at every scale would lose the factor $`s^2`$.

## Derivatives by finite extrapolation

At any grid point $`t_i`$ choose $`\sigma=1`$ if $`t_i\le1/2`$, otherwise $`\sigma=-1`$. For $`0\lt s\le1/2`$ let $`D_s f`$ be the derivative at $`t_i`$ of the interpolant on the $`h+1`$ nodes $`t_i+\sigma s j/h`$ for $`0\le j\le h`$. This is a signed sum of values with absolute coefficient sum at most $`C_1^h/s`$. On the unit interval each Lagrange basis derivative at zero has modulus at most $`h\,h^h/(j!(h-j)!)`$, by differentiating its $h$ numerator factors bounded by one. Sum and use $`h!\ge(h/e)^h`$, then rescale.

For a polynomial of degree at most $m$, $`D_s f`$ is a polynomial in $s$ of degree at most $`m-1`$ with constant term $`f'(t_i)`$. Indeed the constant Taylor term is killed, the linear term is evaluated exactly and a term of degree $`j\ge2`$ contributes a multiple of $`s^{j-1}`$. Extrapolate to zero at the $m$ scales $`s_l=2^{-l}`$, $`1\le l\le m`$,

```math
f'(t_i)=\sum_{l=1}^m w_l D_{s_l}f,\qquad
w_l=\prod_{j\ne l}\frac{s_j}{s_j-s_l}. \qquad (15)
```

These weights sum to one and their absolute sum is bounded independently of $m$. For $`p=m-l`$ one has $`|w_l|\le e^4 2^{-p(p+1)/2}`$ by factoring out $`2^{-(j-l)}`$ for $`j\gt l`$ and using $`\prod_{k\ge1}(1-2^{-k})^{-1}\le e^2`$. The product bound follows by $`-\log(1-x)\le2x`$ for $`0\le x\le1/2`$.

In (12) first replace each derivative by $`D_{1/2}`$. The result is a sum on the grid of $`2h+1`$ points of $`[0,1]`$ annihilating degree through $h$. Apply (14). For the difference use (15), writing each $`D_{s_l}-D_{1/2}`$ as a sum of adjacent differences. Each $`D_{s/2}-D_s`$ lies on one $`2h+1`$ point grid of length $s$ and annihilates degree through $h$. Its weight sum in absolute value is at most $`3C_1^h/s`$, so (14) charges at most $`C_2^h m^2 s`$ in collisions. Summing the geometric lengths and then the absolute extrapolation weights proves (13). The construction only uses rational linear operations on the coefficients of $L$. In particular no infinite series of masks is needed.
