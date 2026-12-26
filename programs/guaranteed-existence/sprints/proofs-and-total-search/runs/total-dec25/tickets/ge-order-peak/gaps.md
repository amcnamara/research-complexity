# A rank law with a bound in successive differences

The [earlier interpolation](../ge-order-growth/ranks.md) at `34295c8d76d51498e16d900390eeff5eacdbf030` controls individual entries rather coarsely. Here we change the completion. We need the absolute coefficients of the **gap polynomial in successive differences**, evaluated on a simplex. The parameter $m$ can now be much larger than $\log n$ in the application.

## Statement

Let $d\ge1$, $`m=2^d`$, $`b_t=2^{d-t}`$ for $0\le t\le d$. For each $t$ there is an integer array $`w_t`$ on increasing lists of $t$ ranks in $`\{0,\ldots,m-1\}`$. Write $`g_0,\ldots,g_t`$ for the numbers of remaining ranks in the gaps, including the two extremes. Their sum is $m-t$. The list and gap vector determine one another. We obtain the following properties.

* The empty weight is one. Each nonempty list with first rank below $`b_t`$ has zero weight.
* For any increasing list $S$ of $t-1$ ranks, any full gap $I$ of that list and every polynomial $f$ of degree less than $`b_t`$,

```math
\sum_{x\in I}w_t(S\cup\{x\})f(x)=w_{t-1}(S)\sum_{x\in I}f(x).
\qquad (1)
```

* Define homogeneous polynomials of degree $m-t$ by

```math
P_t(z)=\sum_g w_t(g)\prod_{j=0}^t z_j^{g_j},
\qquad Q_t(y)=P_t(y_0,y_0+y_1,\ldots,y_0+\cdots+y_t).
```

For $`Q^\#`$ replace every coefficient in the displayed $y$ coordinates by its absolute value. Then

```math
Q_t^\#(y)\le C_t=(6m)^t t!
\quad\text{if } y_j\ge0,\ \sum_j y_j\le1.
\qquad (2)
```

This estimate is for the whole polynomial, including coefficients of either sign.

## Construction by low powers

Start with $`P_0=z_0^m`$. For $i=1,\ldots,t$ let

```math
B_i(z)=
\frac{P_{t-1}(z\text{ omitting }z_{i-1})-
      P_{t-1}(z\text{ omitting }z_i)}{z_i-z_{i-1}}.
```

A power of the split variable of exponent $g$ gives the sum of the $g$ consecutive monomials $`z_{i-1}^a z_i^{g-1-a}`$, $0\le a\lt g$. Thus (1) is equivalent to requiring

```math
P_t-B_i\equiv0\pmod{(z_i-z_{i-1})^{b_t}}.
\qquad (3)
```

Indeed, hold the other gap exponents fixed. The total of the two split exponents is fixed by homogeneity. Differentiating in $`z_{i-1}`$ through order $`b_t-1`$ and setting $`z_{i-1}=z_i`$ tests exactly the falling factorials of the first split exponent. The inserted rank is this exponent plus the fixed starting rank of the gap. These tests span all the required polynomials. An empty gap has no insertion.

Put $`y_0=z_0`$ and $`y_j=z_j-z_{j-1}`$ for $j\ge1$. For every monomial having exponent below $`b_t`$ on some $`y_i`$ with $i\ge1$, use its coefficient in $`B_i`$ in these coordinates. Set all other coefficients to zero. This defines $`Q_t`$ provided the prescriptions agree on overlaps.

### Compatibility

For two split positions $i\lt j$ compare $`B_i,B_j`$ modulo the ideal $`(y_i^{b_t},y_j^{b_t})`$. When the pairs of variables are disjoint, first apply (3) at the previous level for the other pair. In both orders the result is the two commuting divided differences of $`P_{t-2}`$. The error is divisible by the other difference to power $`b_{t-1}=2b_t`$, since that difference is unchanged by splitting this pair. The quotient remaining after extracting the power is a polynomial by the divided difference formula.

For adjacent positions write the three variables as $A,B,C$ in order. Modulo the errors from the previous level, splitting twice gives the complete three-variable divided difference in either order. On a power $`x^g`$ this is the sum of all monomials in $A,B,C$ of degree $g-2$, zero for $g\lt2$. For the first split the error has the form

```math
\frac{(C-B)^{2b_t}H(B,C)-(C-A)^{2b_t}H(A,C)}{B-A}
```

with untouched variables suppressed. This is a polynomial. Its numerator has total degree at least $`2b_t`$ in $B-A,C-B$ when expanded with $A$ and the remaining differences fixed. The quotient has total degree at least $`2b_t-1`$ in those two differences. Thus every monomial has at least one exponent at least $`b_t`$. The other order has the same property, with the denominator $C-B$. This proves compatibility. There is no overlap condition at $t=1$.

The substitutions and the difference quotient preserve integrality. All earlier monomials contain $`y_0`$ to power at least $`2b_t`$. Splitting at $i\gt 1$ leaves this factor. At $i=1$, retaining a power $`y_1^j`$ after division removes at most $`j+1\le b_t`$ powers of $`y_0`$. Hence $`Q_t`$ is divisible by $`y_0^{b_t}`$, proving the first-rank cutoff in $`P_t`$.

## Bounding absolute coefficients on the simplex

For a split at $i$ abbreviate $`L=y_{i-1}`$, $`u=y_i`$ and $`R=y_{i+1}`$. For the last split use a dummy $R$ with exponent zero. A previous monomial with adjacent powers $a,b$ gives the factor

```math
\frac{(L+u)^a R^b-L^a(R+u)^b}{u}
=
\frac{(L+u)^a-L^a}{u}R^b
-L^a\frac{(R+u)^b-R^b}{u}.
```

The constant terms cancel before division. At nonnegative arguments the absolute coefficient sum evaluated on this monomial is bounded using the two nonnegative differences on the right. The first is bounded by $`a(L+u)^{a-1}R^b`$ and the second by $`bL^a(R+u)^{b-1}`$, with a zero term for exponent zero. The inequalities hold at $u=0$ by polynomial evaluation. On summing, each part is bounded by one partial derivative of $`Q_{t-1}^\#`$ at a vector of sum at most one, combining $u$ with the corresponding neighbor.

Any such derivative at $v$ is at most $`m Q_{t-1}^\#(v+e_j/m)`$ by nonnegativity of coefficients, where $`e_j`$ is the coordinate vector for the derivative. This is at most $`em C_{t-1}`$ by homogeneity, since the degree is at most $m$. Taking the prescribed coefficients from the $t$ splits costs at most their sum, so $`C_t=6mt C_{t-1}`$ works. This proves (2).

For later use even a crude individual bound follows. Replacing each $`y_i`$ by a difference has absolute coefficient cost at most two per factor, so the sum of the absolute coefficients in $`P_t`$ is at most $`(2(t+1))^{m-t} C_t`$. In particular it is at most $`m^{6m}`$ for $m\ge 4$.

[Exact replay](gaps.py) builds the prescriptions directly, including zero checks on their overlaps, converts back to ordinary gap coefficients, and tests every power in (1) at depths one through four. For sixteen ranks it checks 3,096 moment equations. The simplex estimate for general $y$ is proved above. Run `python3 -B gaps.py` in this directory.
