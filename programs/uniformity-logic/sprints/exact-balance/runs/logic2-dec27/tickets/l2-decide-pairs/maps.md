# A uniform family for the total collision bound

DECIDE · [Recovery from total collisions](protocol.md#one-residual-layout-with-an-average-over-maps) · candidate for independent review

Use [Guruswami, Umans and Vadhan, JACM 2009, Theorem 3.3 and Remark 3.4](https://salil.seas.harvard.edu/sites/g/files/omnuum4266/files/salil/files/acm2009.pdf#page=10) on a prescribed subset of a prime field whose size is a power of two. The maps used here are their construction. The application needs their sum of losses, with a different cost for singleton reports and residual votes. The inequality in [equation (11)](protocol.md#one-residual-layout-with-an-average-over-maps) is what makes those parameters sufficient.

## Choice of exponents

Retain (1) with fixed positive rational parameters. Choose an integer $`L\ge1`$ and rationals $a,u,v$ satisfying

```math
 \frac{\chi}{L}\lt a\lt\min\!\left\{\sigma,\frac12,
                  \frac{\sigma+\gamma}{L+1}\right\},
 \qquad
 \chi\lt\kappa\lt\frac{L}{L+1}(\chi+a), \qquad (15)
```

```math
 1-\gamma\lt u\lt\min\{1,1+\sigma-(L+1)a\},\qquad
 \max\{\sigma,\kappa+\kappa/L-a\}\lt v\lt\chi . \qquad (16)
```

These intervals exist. Since $`\chi\lt\sigma+\gamma`$, take $L$ large enough first, then choose $a$ and then $\kappa$. Indeed $`La\gt\chi`$ and $`\chi\lt1`$ with $`\sigma\lt\chi`$. The upper endpoint for $\kappa$ is smaller than $`La\lt\sigma+\gamma`$. The last interval in (16) is then nonempty by rearranging (15). Put

```math
 h=2^{\lceil an\rceil},\quad r=\lceil1/a\rceil,\quad
 J=2^{\lceil\kappa n/L\rceil},\quad
 h\lt p\le 2h,\quad B=p^L . \qquad (17)
```

Take the first prime $p$ above $h$ and the first prime $q$ above $`2^{\lceil vn\rceil}`$. The two upper bounds from Bertrand's theorem apply even if an endpoint is a prime. We have $`p^r\ge N`$, $`d\le J^L`$, $`r\ge2`$ and $`J/h=O(N^{\kappa/L-a})=o(1)`$.

For a concrete interval take

```math
 \frac{12}{25}\lt\gamma\lt\frac12,\quad \sigma=\frac18,\quad
 L=24,\quad a=\frac3{125},\quad u=\frac{13}{25},\quad
 \frac9{16}\lt\kappa\lt\frac{3519}{6250}. \qquad (18)
```

Here $`(L+1)a=3/5`$, $`\chi=9/16`$ and $`3519/6250=0.56304`$. Choose $v$ anywhere in (16). The gain is small but has a fixed positive exponent. No logarithmic saving is being counted as a power.

## Maps and proof of the expansion estimate

Take the lexicographically first monic irreducible $`F(X)`$ of degree $r$ over the field of order $p$, ordering by coefficient tuples from the constant term upward. Encode $`0\le i\lt N`$ by its $r$ digits in base $p$ as the coefficients of $`f_i(X)`$, units first. For $`0\le y\lt h`$ use

```math
 f_{i,j}=f_i^{J^j}\bmod F,\qquad
 g_y(i)=\big(f_{i,0}(y),\ldots,f_{i,L-1}(y)\big). \qquad (19)
```

The residues are the polynomial representatives of degree below $r$. Identify each tuple with one of $B$ buckets using the digits in base $p$. Map indices remain distinct even if two partitions agree. Write $`\Delta=(r-1)(J-1)L`$, so $`\Delta\lt h`$ eventually. For every support of size $`k\le d`$,

```math
 \sum_{y=0}^{h-1}|g_y(S)|\ge k(h-\Delta),
 \qquad
 C=\sum_{y=0}^{h-1}|Y_{g_y}|\le 2k\Delta. \qquad (20)
```

Here is the polynomial argument for the precise parameters of (20). The empty set is immediate. Suppose the first inequality fails. Introduce one variable $Z_j$ for each of the $L$ components. For $`0\le b\lt k`$, let $`M_b`$ be the monomial whose exponents are the $L$ digits of $b$ in base $J$, units first. These monomials are distinct since $`k\le J^L`$. There are $`k(h-\Delta)`$ coefficients in

```math
 Q(X,Z)=\sum_{b=0}^{k-1}c_b(X)M_b(Z),\qquad
 \deg c_b\lt h-\Delta .
```

Vanishing on all $`(y,g_y(i))`$ with $`i\in S`$ imposes fewer homogeneous equations. Choose a nonzero solution of least degree in $X$. At least one coefficient polynomial is nonzero modulo $F$. Otherwise divide out $F$, which is nonvanishing at all the chosen field elements since $`r\ge2`$. This would give a solution of smaller degree.

For each member of $S$, substituting the $`f_{i,j}(X)`$ into $Q$ gives degree below $`h-\Delta+(r-1)(J-1)L=h`$ and at least $h$ roots. The result vanishes identically. In the field modulo $F$, the monomial $`M_b`$ now evaluates to $`f_i^b`$ by its chosen digits. Thus the nonzero univariate polynomial with coefficients $`c_b\bmod F`$ has $k$ different roots, the residues of the $`f_i`$, and degree below $k$. This is impossible. Finally a bucket of load $`s\ge2`$ contributes $`s\le2(s-1)`$ colliding members. Sum that inequality using $`k-|g_y(S)|`$ repeats at point $y$. This proves both parts of (20) without assumptions on the distribution of the individual map loads.

## Resources

* For the singleton reports $`hB=O(N^{(L+1)a})`$ and $`T=2^{\lfloor un\rfloor}`$. Hence $`2nhBT=o(mW)`$ by (16). As $`u\gt 1-\gamma`$, (4) and the repetition bound hold.
* For the residual layout use $`D=\lceil1/v\rceil`$, $`M=m/2`$, and $q$ from above. Then $`q/M\to\infty`$, $`q^2=o(MW)`$, and $`w\ge MW/(4q)`$ eventually by (6). The exponent $`1+\sigma-v`$ is strictly larger than $`1-\gamma`$, so $`w\ge8E`$ eventually with any fixed coefficient. From (16) and (20),

```math
 \frac{32DC}{hq}
 \le \frac{64D(r-1)L\,dJ}{hq}
 =O\!\left(N^{\kappa+\kappa/L-a-v}\right)=o(1). \qquad (21)
```

This gives (11). A bound $`C/h`$ on the smallest load is enough for the adaptive Boolean alternative too.

**Why a direct substitution in (10) is insufficient.** If we pay for a separate residual group for every map, the square-root exponent per group is $`\chi-a/2`$. Guaranteeing a small enough best-map load by (20) and that group size with power slack would require $`\kappa+\kappa/L-a\lt\chi-a/2`$. This fails even at $`\kappa=\chi`$, since $`La\lt\sigma+\gamma\lt1\lt2\chi`$. The estimate on total collisions genuinely needs the changed use in (14), or the extra round. This comparison leaves open whether a lighter map always exists.

## Deterministic tape construction

The published construction is explicit. We give a slower elementary cost to avoid any reliance on a particular arithmetic implementation. All exponents and $`r,L,D`$ are fixed. The parameter fields and polynomial coefficients have $`O(\log N)`$ bits, and ordinary field operations on a fixed number of these registers use $`(\log N)^{O(1)}`$ ticks on a fixed number of tapes.

1. Find $p,q$ by enumerating consecutive candidates and trial divisors up to the candidate itself. This costs $`O((h^2+N^{2v})(\log N)^{O(1)})`$ ticks. The latter term must be charged when $`v\gt1/2`$.
2. Enumerate monic polynomials of degree $r$ in the specified order. Test that the greatest common divisor with $`X^{p^j}-X`$ is constant for each $`1\le j\le\lfloor r/2\rfloor`$. Every reducible polynomial has an irreducible factor of some degree $j$ in this range, which divides the indicated polynomial because each element of the field of order $`p^j`$ satisfies that identity. Conversely an irreducible of degree $r$ cannot divide it, since a root generates $`p^r`$ elements over the prime field while the roots of the identity form a field of at most $`p^j`$ elements. Existence of an irreducible in each degree follows from elementary finite field theory. Compute remainders by binary powering and use the polynomial Euclidean algorithm. Only a polynomial in the bit width is spent per candidate. Total cost is $`O(p^r(\log N)^{O(1)})`$, with $`ar\le1+a`$.
3. Given an index and label, (19) now costs only $`(\log N)^{O(1)}`$ ticks by binary powering on bounded degree residues and evaluation after reduction. Computing a residual bucket and an address in (4) or (6) has the same bound. The deterministic outer computation can list every incidence, or recompute it. Even enumerating all ordered label pairs at every cell costs polynomial time in $N$.

Since $`2v\lt1+\sigma`$ and $`a\lt\sigma`$, the total setup and the bounded number of evaluations needed in one table branch are $`o(N^{1+\sigma})`$. The table never enumerates supports, searches for a family that works for them all, or reads any map supplied as advice.
