# Precision of the strict test

For [indicator labels](transport.md), let $z_x$ be the unscaled one-hot concatenation in $D$ coordinates. Thus $`u_x=z_x/\sqrt L`$, $`\|z_x\|_2^2=L`$ and the second moments have entries zero or $1/L$. Let $k$ denote the dimension of the span of the moment matrices over all words, so $`1\le k\le D(D+1)/2`$. Assume the two [moment hulls](gram.md) are disjoint. One can append **rational factors** for $`(1-\delta)J-C`$ at

```math
 \mu=\frac1{Lk\,k!},\qquad
 \delta=\frac{\mu^2}{16},\qquad
 \text{width } O\!\left(D\big(\log(2L)+k\log(2k)\big)\right). \qquad (5)
```

Individual coefficients have polynomial bit length in $D$. To append to the supplied product multiply one side by $\epsilon$. This adds its bit cost for rational $\epsilon$. For a real starting shift the rational assertion applies to the normalized correction only. No efficient search through the exponentially many words or bound on the total number of stored entries is asserted.

## A margin with finitely many bits

Use the upper triangular entries of $`z_xz_x^\top`$ as a row of zeros and ones. Keep $k$ independent columns. Their span contains every possible vector of quadratic scores on the words. Sign each row positively on yes inputs and negatively on no inputs. A separator exists precisely when one can make every signed score at least one by scaling the coefficients.

The signed rows span dimension $k$. There is a solution tight on $k$ independent rows. Otherwise move from a feasible solution orthogonally to its tight rows, choosing a direction and sign that decreases at least one remaining score. Move until the first new tight constraint. It is independent of the old ones, so this process stops in at most $k$ steps. Invert the resulting integer system with right side all ones. Multiplying the solution by the absolute determinant gives integer coefficients of magnitude at most $k!$ by determinant expansion, with signed scores still at least one.

Represent these coefficients by a symmetric matrix, splitting off-diagonal coefficients equally in two. Its operator norm is bounded by its entrywise absolute sum, at most $`k\,k!`$. Divide by this bound to obtain a rational symmetric $W$ of operator norm at most one with

```math
 u_x^\top W u_x\ge\mu\quad(x\in X),\qquad
 u_y^\top W u_y\le-\mu\quad(y\in Y).
```

In particular $d\ge\mu$ in [equation (2)](gram.md), so $`1-g\ge\mu^2/2`$. The converse certificate, an intersection, also has rational witnesses. Solve for nonnegative mixture weights with two sums equal to one and all $k$ moments equal. Any minimum-support solution uses independent columns by eliminating dependencies. It has at most $k+2$ nonzeros with numerators and denominator bounded by $(k+2)!$ by the same argument.

For general rational **moments** of unit vectors, if each row can be cleared by a positive integer at most $B$, the separator argument gives $`\mu\ge1/(Bk\,k!B^k)`$ in place of the indicator bound. Here the signed system uses the cleared rows with right side one, and returning to the original row costs at most another $B$. This gives a polynomial logarithmic gap bound for bounded-bit moments. Rational moments alone need not make all cross inner products rational.

## Rational inner products with slack

We now use the one-hot model again. Set $`s=\mu/8`$, $`e=\mu^2/8`$, $`T=I-sW`$. The rational vectors

```math
 a_x=Tz_x,\qquad b_y=T^{-1}z_y/L
```

preserve $`a_x^\top b_y=C_{xy}`$. The inverse exists since the spectrum of $T$ lies in $[7/8,9/8]$. We have

```math
 \|a_x\|_2^2\le L(1-e),\qquad
 \|b_y\|_2^2\le(1-e)/L .
```

Indeed for $`|v|\le1/8`$,

```math
 (1-v)^{-2}\le1+2v+4v^2,\qquad
 (1+2v+4v^2)(1-v)^2-1=v^2(1-6v+4v^2)\ge0.
```

Diagonalize $W$ and apply the inequality to $v$ equal to $s$ times each eigenvalue for the inverse side. For the direct side use $`(1-v)^2=1-2v+v^2`$. Both normalized squared lengths are at most $`1-2s\mu+4s^2\le1-e`$.

Choose a dyadic height $h$ in the interval

```math
 \left[\sqrt{L(1-e)},(1+e/8)\sqrt{L(1-e)}\right].
```

The interval has length at least $e/16$, so $`O(\log(2L/e))`$ bits suffice. With $`\rho=e/8`$, $`\delta=e/2`$ the left side of [equation (4)](gram.md) is at most $`(1+e/8)^2(1-e)\le1-\delta`$. This gives (5) by that argument once the cone lift and the Farkas combinations are rational with controlled precision.

## Rational cone lift at the same asymptotic width

We give details to avoid assuming the rotations in the real lift have rational entries. Use the two-coordinate construction of [Kocuk, v2, system (1) and Proposition 1](https://arxiv.org/pdf/1912.00256v2#page=3), with a simple geometric sequence of rational half-angle tangents. Compare his [Propositions 3 and 4](https://arxiv.org/pdf/1912.00256v2#page=9) for a closer optimization of the number of steps.

For two input coordinates start with $r_0,s_0$ at least their absolute values. Define $`v_j=(2/3)^{j-1}/2`$, $`\theta_j=2\arctan v_j`$, $`c_j=(1-v_j^2)/(1+v_j^2)`$, $`b_j=2v_j/(1+v_j^2)`$. Impose

```math
 r_j=c_j r_{j-1}+b_j s_{j-1},\qquad
 s_j\ge|-b_j r_{j-1}+c_j s_{j-1}|,\qquad
 r_\nu\le t,\quad c_\nu s_\nu\le b_\nu r_\nu .
```

There is one update for each $j$ from one to $\nu$, and two final bounds. The angles satisfy $`\theta_{j-1}/2\le\theta_j\le\theta_{j-1}`$ starting with $`\theta_0=\pi/2`$. For the first angle use $b_1=4/5\gt c_1=3/5$. Afterwards use monotonicity and concavity of arctangent on the positive half-line. With all absolute values taken exactly the angle folds to at most $\theta_j$ after each step, so every point in the true cone lifts. Zero input lifts with all auxiliary values zero. Conversely the norm of the two coordinates can only increase since the rotation is orthogonal and both current coordinates are nonnegative. The final norm is at most $t/c_\nu$.

For desired error $0\lt a\le1$, choose $`\nu=1+\lceil\log_2(1/a)\rceil`$. Since $`1/c_\nu-1=2v_\nu^2/(1-v_\nu^2)\le2^{1-\nu}\le a`$, this costs $`O(\log(2/a))`$ constraints with that many bits per coefficient. Absolute-value bounds and equalities use two inequalities each.

For $D$ coordinates pad by zeros to the next power of two and use a balanced binary tree of these systems. At level $j$ from the leaves, starting at one, take $`a_j=\rho/2^{j+1}`$. Feed the outgoing height to the parent. True partial norms give lifts. Inductively the full norm is at most the root height times $`\prod_j(1+a_j)\le\exp(\rho/2)\le1+\rho`$ for $0\lt\rho\le1$. There are at most $`2D/2^j`$ merges on that level, so both the inequality count and auxiliary dimension are $`O(D\log(2/\rho))`$. Coefficients have $`O(\log(2D/\rho))`$ bits. For $D=1$ use $`t\ge|z|`$.

Finally $T^{-1}$ has polynomial-bit rational entries by clearing denominators and using determinants. Each row lifting system with its fixed rational coordinates, and each column system for the nonnegative combinations in (4), has polynomial dimension and polynomial-bit data. Split free coordinates into positive and negative parts and add nonnegative slacks. In a feasible equality system with nonnegative variables, a solution with minimum support uses independent columns, as above. Clearing denominators and using determinants again gives polynomial bit lengths for the solutions and hence for every factor entry. No rounding of a matrix entry occurs.
