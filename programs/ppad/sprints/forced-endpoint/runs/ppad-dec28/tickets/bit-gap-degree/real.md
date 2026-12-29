# The real degree with an unknown population

Use the [four counts and observed lists](profiles.md#setting). Suppose first that the seam budget leaves $`C\ge 2n-1`$, which includes no reads. For $`t=0,1`$ set

```math
 d_k=2\ell_k+1-t,\qquad \ell_k=\left\lfloor\frac{2k-1}{3}\right\rfloor .
```

**Claim.** The exact real degree is $`d_n`$. This holds for every feasible supplied count vector, with worst-case addresses. Constraining the polynomial to use just the total number of one votes and the population raises its optimum to $`d_n+1`$ precisely when $`3\mid n`$. In this comparison the latter polynomial is an ordinary real polynomial in the two integer counts, charged total degree.

## A symmetric test entirely inside the margin

Write $u$ for the supplied one votes, $v$ for the supplied positives. At population $k$ let $a,b$ be the residual counts of ones in the positive and negative groups respectively. Put

```math
 p=k-v,\quad q=k-1-t+v,\quad m=p+q,\quad w=a+b=s-u.
```

Use only populations with $`p,q\ge0`$. The forced values at that population lie on

```math
 W_k=\{0,\ldots,\ell_k-u\}\ \cup\ \{m-\ell_k+t-u,\ldots,m\}.
```

The first interval forces zero, the second one. An empty interval contributes no nodes. There are $`d_k+1`$ nodes, including the singleton case $`k=t=1`$. Use all $m$ remaining slots as independent votes at a fixed population. A positive goes right for one, a negative goes left for one. Place the two choices of each vote at distinct positions from their respective pools, with all supplied addresses fixed. This uses the [common transcript](profiles.md#independent-positions-for-the-lower-bound) for $`I=[1-n,n]`$. Every signed indicator restricts to a constant or a literal. Only assignments at the forced levels are used.

For an assignment of weight $`w\in W_k`$ put real weight

```math
 \frac{1}{\binom{m}{w}}\prod_{z\in W_k\setminus\{w\}}\frac{1}{w-z},
```

and put zero elsewhere. Averaging any monomial of order $j$ within a level gives $`\binom{w}{j}/\binom{m}{j}`$ after multilinearization, with complemented literals first expanded. The weights extract the coefficient of degree $`d_k`$ of the Lagrange interpolant. They annihilate every lower degree, including polynomials with independent coefficients at all positions. They can be cleared to integers.

When both intervals are present the pairing $`c_k`$ with the target is nonzero. More precisely, with $l$ zero nodes followed by $h$ one nodes the leading coefficient has sign $`(-1)^{h-1}`$, and its magnitude strictly decreases when the block of one nodes is shifted to the right. For two nodes this is the reciprocal of their distance. In the divided-difference recurrence subtract the value dropping the last node from the value dropping the first, and divide by the distance of the extreme nodes. With more than two nodes, a constant block has zero divided difference. The two nonconstant terms, when both present, have opposite signs by induction. Their magnitudes add, and the denominator strictly increases under a positive shift. This proves both assertions. Taking $`k=n`$ gives the lower bound. If $`n=t=1`$ the answer is already known.

## The obstruction using just two totals

At each population, arbitrary values on $`W_k`$ can be interpolated by a polynomial in $w$ of degree $`d_k`$. Process populations downwards. To correct at $k$ without changing earlier values multiply an interpolant of the residual, rescaled by the nonzero multiplier at $k$, by

```math
 B_k(K)=\prod_{i=k+1}^n(K-i),
```

where $K$ denotes the variable population. This costs at most $`n-k+d_k`$. Substitution of $`k=3j,3j+1,3j+2`$ gives $`d_k=4j-1-t,4j+1-t,4j+3-t`$ respectively. Thus $`n-k+d_k\le d_n`$ except at $`3\mid n`$ and $`k=n-1`$, where it equals $`d_n+1`$.

In the exception, put $`d=d_n=d_{n-1}`$. The two node sets have equal block sizes, with the high block two steps farther right at population $n$. Hence $`c_n\ne c_{n-1}`$. Every polynomial in $`(w,K)`$ of total degree at most $d$ has **the same** coefficient of $`w^d`$ at both populations. This proves sharpness of the two-total bound. It is also a signed test using the difference of two level tests. Extending that last obstruction to labelled indicators would give a false result.

## Saving the degree at multiples of three

Suppose $`3\mid n`$. Keep the same $d$. We give a polynomial

```math
 P(w,K)+Z\,G(w,K),\qquad \deg P\le d,\qquad \deg G\le d-e,
```

where $Z$ costs $e$ degrees. All counts are affine in the remaining indicators. Use one of two choices.

* If $`p\ne q`$ take $`e=1`$ and $`Z=a`$. At $`w=0,m`$ its value is $`R_k(w)=pw/m`$. Here $`m\gt0`$ for every feasible population.
* For a supplied positive, $`p=q=k-1`$. Take $`e=2`$ and $`Z=(a-b)^2`$. At $`w=0,1,m-1,m`$ its value is $`R_k(w)=w(m-w)/(m-1)`$ for $`m\ge2`$. Indeed the difference of the group counts is zero at the extremes and has magnitude one at their neighbours. For $`m=0`$ use zero.

In both cases the leading coefficients $`\rho_k=[w^e]R_k`$ are distinct at $`k=n,n-1`$. In the first case $`p-q`$ is a fixed positive integer and $`p/m=(1+(p-q)/m)/2`$. In the second the coefficient is $`-1/(m-1)`$.

Choose $`g=(c_n-c_{n-1})/(\rho_n-\rho_{n-1})`$. Start $G$ with $`g w^{d-e}`$. Require $G$ to vanish at each forced node with $`e\le w\le m-e`$. This suffices to make $`ZG=R_kG`$ at **all** forced inputs. We can impose these zeros without changing the starting coefficient.

In detail, at $`k\ge2`$ the low and high blocks have sizes $`\ell_k+1-u`$ and $`\ell_k+1-t+u`$. For $`e=1`$ there are $`d_k-1`$ required zeros. For $`e=2`$ there are $`\max(0,d_k-3)`$, since the two block sizes are $`\ell_k,\ell_k+1`$. At $`k=1`$ there are none. For each population with a positive number $z$ of required zeros correct the values of $G$ there using $`B_k(K)`$ times a polynomial of degree at most $`z-1`$ in $w$. At $`k=n`$ we have $`z-1\lt d-e`$. At $`k=n-1`$ we have $`1+z-1\le d-e`$. Elsewhere $`n-k+d_k\le d`$ suffices. The added terms preserve the coefficient of $`w^{d-e}`$ and meet the total degree limit.

It remains to interpolate the target minus $`R_kG`$ by $P$. At the two top populations the required coefficient of $`w^d`$ is $`c_k-\rho_k g`$, now identical. Set $`P(w,n)`$ by interpolation at the top population. At $`n-1`$ the residual interpolant has degree at most $`d-1`$ because these coefficients agree. The multiplier $`K-n`$ therefore fits. At each lower population use the ordinary correction above, including the singleton if needed. This proves the sharp labelled degree on every allowed population, with no restriction on the interpolated middle.

For example at $`n=6`$ the real degrees with zero and one supplied faces are seven and six. Restricting to the two totals would give eight and seven. The lower test on the top population and the correction on the **whole** promised family together quantify exactly what ordinary symmetric signed weights can certify here.
