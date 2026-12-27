# Where the counting and reciprocal arguments stop

The [rank-two counting lemma](promotion.md) gives the erasure theorem in dimension three. Its coefficientwise and ordinary polynomial extensions both fail in rank three. In dimension five even the proposed monotonicity of normalized Fourier magnitudes and the reciprocal test fail at an attainable step. Here the required conditional product comparison still holds for **every** set of counts. These are obstructions to the stronger arguments.

## Counting failures

In dimension three use $n$ copies of each of the three basis vectors, no compulsory rows, and the extra vector $v=(1,1,1)$. At $n=2$ consider just the monomial using each of the six positions once. For the balanced split the first side must see one copy of each direction, giving eight choices. For sizes four and two the first side gets one direction twice and the others once, giving twelve choices. The complement with $v$ spans in both cases. This disproves the coefficientwise step beyond planes.

Set all weights to one and let $W=(1+x)^n-1$. The two polynomials of the counting lemma are

```math
A=W^3,\qquad B=W^3+3W^2.
```

Indeed the extra vector permits one missing direction. At $n=4$ we have $A_3=64$, $A_4=288$, $B_2=48$, $B_3=208$. Hence $A_3 B_3-A_4 B_2=-512$. Even the sign after summing the monomials is wrong.

## A failure at an actual row exposure

Take $K=d+1$ with $d\ge2$. Fix $n$ copies of each of the first $d$ basis vectors and two more vectors $p=e_{d+1}$ and $q=e_1+\cdots+e_{d+1}$. Only the last uniform row $y$ remains unknown, so $N=dn+3$. This prefix contains a basis. It can occur with positive probability after fixing a successful center of size $K$ and then exposing all but one of the other rows. Given any interior reception probabilities, the count and center conditions can have positive probability too.

Let $D_m$ be the expected number of spanning $m$-subsets when $y$ is one of the available positions. Define $A=W^d$, $B=W^{d-1}$, $C=W^{d-2}$ with the same $W$ as above. Then

```math
2D(x)=5xA+x^2(6A+4dB)+x^3\left(2A+2dB+\binom d2 C\right). \qquad (1)
```

To count without $y$, choosing one of $p,q$ requires all axes and choosing both permits one missing axis. For sets using $y$ alone among the three special positions, all axes are needed and $y$ has to complete one dimension. With $y$ and exactly one of $p,q$, one missing axis can be filled with probability $1/2$. With all three, two missing axes can be completed with probability $1/2$. These cases yield (1).

Write $f_m$ for the fraction of spanning $m$-subsets as a function of $y$, divided by its mean. Its nonconstant Fourier coefficients are negative or zero as in [the one-row comparison](responses.md#two-different-counts-suffice-for-the-covariance-step). The only possible nonzero magnitudes are

| Normal | Magnitude |
|---|---|
| $p$ | $a_m=[x^{m-1}]A/(2D_m)$ |
| $e_i$ and $e_i+p$ for $i\le d$ | $b_m=[x^{m-2}]B/(2D_m)$ |
| $e_i+e_j$ for $i\lt j\le d$ | $c_m=[x^{m-3}]C/(2D_m)$ |

A selected set without $y$ contributing to a magnitude must span exactly the corresponding hyperplane. If the normal uses one of the first $d$ coordinates, exactly one of $p,q$ lies in the hyperplane and the other $d-1$ axes are required. If the normal uses two such coordinates, both extra vectors must belong, so the last coordinate of the normal must be zero. More than two missing axes leave insufficient rank. This proves the table, including the first case of all axes and neither extra vector.

For $(d,n)=(4,17)$ the two triples at counts five and six are

```math
(a_5,b_5,c_5)=\frac{(289,17,1)}{1723},\qquad (a_6,b_6,c_6)=\frac{(4624,204,8)}{27367}.
```

In particular $a_5\lt a_6$. Even discounting this individual coefficient, the expected reciprocal inequality fails. Let $\sigma=(-1)^{p\cdot y}$ and $s=\sum_{i=1}^d(-1)^{e_i\cdot y}$. The table gives

```math
f_m=1-a_m\sigma-b_m(1+\sigma)s-c_m(s^2-d)/2 . \qquad (2)
```

The two signs for $\sigma$ are independent of $s$, and $s=d-2j$ with probability $2^{-d}\binom dj$. Summing (2) gives

```math
\mathbb E[f_5/f_6]-1=\frac{3909671294981643800453243552}{853100131835665820497875291893547}\gt0,\qquad \mathbb E[f_5 f_6]=\frac{48517469}{47153341}\gt1 .
```

## A direct product proof for this family

For **all** $n\ge d$ and all counts in the family, one has $a_m\ge n b_m$, since one may select just one copy of the first axis in the numerator for $a_m$. Therefore $a_m+b_m s\ge0$ for every $s$. At fixed $s$ all functions (2) are nonincreasing in $\sigma$. Apply the product comparison for a common order conditional on $s$. The separate conditional means are $1-c_m(s^2-d)/2$, all nonincreasing in $s^2$. Apply the same comparison again. Thus $\mathbb E\prod_m f_m^{r_m}\ge1$ for arbitrary nonnegative integer multiplicities $r_m$. This establishes the desired local step even in the example defeating the reciprocal proof. It uses the same spectrum with two successive scalar comparisons.

[obstruction.py](obstruction.py) checks the two counting failures, compares the entire table to direct subset enumeration on three smaller examples, and computes the stated coefficients and expectations exactly. This family gives no negative example to the averaged inequality or even to its sufficient local product test.
