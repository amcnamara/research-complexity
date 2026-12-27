# A common change of measure for repeated scores

This is a sufficient condition for the [one-row comparison](moment.md#one-exposure-in-characters). It is useful when powers are available. The tilt can combine portions of several scores. No individual score has to dominate the others.

Let $y$ be uniform on a binary space of dimension $k$. Write $\chi_v(y)=(-1)^{v\cdot y}$. Suppose the normalized scores have the form

```math
f_i=1-U_i,\qquad U_i=\sum_{v\ne0}F_i(v)\chi_v,\qquad F_i(v)\ge0,\qquad s_i=\sum_v F_i(v)\lt1 .
```

Choose $0\lt\lambda_i\le1$. Let $Z(v)=\max_i \lambda_i F_i(v)$ and $M=\sum_v Z(v)\chi_v$. Suppose $\sum_v Z(v)\le1$. Use $q=1-M$ as a probability density relative to the uniform row. Write $V_i=\mathbb E U_i^2$, $V=\mathbb E M^2$ and adopt $0\log 0=0$ throughout.

## The cost

```math
D=\mathbb E q\log q\le c_k V,\qquad
 c_k=(2^k-1)\log(1+1/(2^k-1)),\qquad
 V\le\sum_i\lambda_i^2 V_i. \qquad (1)
```

The last bound is Parseval and the maximum of squares is at most the sum. For the first, let $S=\sum_v Z(v)$ and take $S\gt0$. The series

```math
\mathbb E(1-M)\log(1-M)=\sum_{j\ge2}\frac{\mathbb E M^j}{j(j-1)}
```

converges absolutely even at the endpoints. Every moment is nonnegative, since expansion in characters retains only products with zero total frequency. Thus the ratio to $V$ cannot decrease on scaling $M$ up by $1/S$. In this new normalization $M(0)=1$ and $\mathbb E M=0$, so $V\ge1/(2^k-1)$ by Cauchy. Jensen under $q$ bounds the entropy by $\log\mathbb E q^2=\log(1+V)$. Now $\log(1+x)/x$ decreases for positive $x$. This proves (1) including the original normalization. For zero $S$ the cost is zero. One can always substitute $c_k=1$ as an upper bound.

## The return on one score

Expand the logarithm. All inner products of functions with nonnegative Fourier coefficients are nonnegative. Since $M-\lambda_i U_i$ has these coefficients,

```math
\mathbb E q\log f_i\ge\mathbb E(1-\lambda_i U_i)\log(1-U_i)
=\sum_{j\ge2}\left(\frac{\lambda_i}{j-1}-\frac1j\right)\mathbb E U_i^j. \qquad (2)
```

For all $\lambda_i$ use the always valid lower bound

```math
\mathbb E q\log f_i\ \ge\ V_i\,B(\lambda_i,s_i),\qquad
 B(\lambda,s)=\lambda-\frac12+\sum_{j\ge3}\min(0,\lambda/(j-1)-1/j)s^{j-2}. \qquad (3)
```

Indeed nonnegative moments allow every positive term after the second to be discarded, while $\mathbb E U_i^j\le s_i^{j-2}V_i$. This proof works also at $s_i=0$.

## Conclusion

For multiplicities $n_i$ it suffices that

```math
n_i B(\lambda_i,s_i)\ge c_k \lambda_i^2\quad\text{for every } i. \qquad (4)
```

Use (1) and (3), then Jensen under $q$ on the support of that density to obtain

```math
\log\mathbb E\prod_i f_i^{n_i}
\ \ge\ \sum_i n_i\mathbb E q\log f_i-D\ \ge\ 0 .
```

The first inequality only omits a nonnegative contribution where $q$ vanishes. This argument uses exponents directly, so a failure of the comparison at exponent one for three distinct functions need not decide the desired sign.
