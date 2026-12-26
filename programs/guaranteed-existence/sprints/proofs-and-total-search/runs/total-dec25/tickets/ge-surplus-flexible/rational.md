# Rational coefficients and evaluation on one map

The [bound on every column](flexible.md) is a real argument. Here is a rational witness with the same asymptotic guarantee, exact tight projections and a deterministic polynomial-time rule for the weight of each map. The rule does not list the $`n^m`$ atoms or evaluate arbitrary column sums in polynomial time.

## Computing the coefficients

Write $`q=u/\sqrt n`$. In $`Q(\sqrt n q)`$ the coefficient of $`q^k`$ is

```math
Q_k=\frac1n\sum_{a=1}^n h_a^{k+s} v^{d-s} e_{n-k}(h),
\qquad 0\le k\le n,\qquad s=2+(k\bmod 2).
```

In particular even large $k$ leave the centered order exactly $`n+s`$. The integral in (2) assigns $`Q_k`$ the common scalar

```math
\theta_k=\mathbb E_Z\int_0^{(d+\sqrt n Z)/n} d\,e^{-d q}q^k\,dq.
```

For this variant set $`J=\lfloor\log_2\lfloor\log_2 d\rfloor\rfloor`$ and $`K=\lfloor\sqrt{nJ}\rfloor`$. Change the cutoff for the variance-three normal to $`W=K/\sqrt n`$. The proof still works whenever $`W\to\infty`$, $`W=o(L)`$ and $`(W+\lambda)e^{W^2/2}\mathbb E_a p_a=o(1)`$. These hold since $`W^2=O(\log\log d)`$ and $`\mathbb E_a p_a=O(L^2/d)`$ in the large case. In particular the factor written as $L$ for $`e^{W^2/2}`$ after (7) is now at most a fixed power of $L$.

Change variables to $`z=Z/W`$ in $`[-1,1]`$. The unnormalized density is $`\exp(-K^2z^2/(6n))`$, and the integration endpoint in $q$ is $`(d+Kz)/n`$. Replace both exponentials, including the density in the normalizing denominator, by $`\sum_{j=0}^m x^j/j!`$ at their respective arguments $x$. The arguments have magnitude $`O(\log d)`$ over the whole domain by $`d^2/n=O(\log d)`$. Thus the absolute error in each exponential is eventually below $`2^{-12m}`$ by the remainder bound $`e^{|x|}|x|^{m+1}/(m+1)!`$. The density integral is at least $`2e^{-W^2/6}`$, all exponentials are polynomially bounded and $`|q|\le1`$ for large sizes. Consequently the errors in the normalized moments are below $`2^{-8m}`$ for all sufficiently large $d$, uniformly in $k$. Negative integration limits use the same estimates. Round each resulting rational to the nearest multiple of $`2^{-4m}`$. The final error per moment is at most $`2^{-4m}`$.

On any product of row indicators the symmetric evaluation of $`Q_k`$ has magnitude at most $`\binom nk`$. Each linear factor $v$ or $`h_a`$ on such a test has magnitude at most one. Therefore the uniform change on any collision column in the original mass-one normalization is at most

```math
2^{-4m}\binom mn \sum_{k=0}^n\binom nk
\le 2^{-2m}=o(\beta).
```

Mass one and every prescribed marginal remain exact because each $`Q_k`$ vanishes upon projection. The $`n+1`$ rounded moments require $`O(nm)`$ bits in total. All intermediate integrations are polynomial operations followed by division by a single positive rational for large sizes. Expanding powers of the affine endpoint requires degrees $`O(m)`$ in two variables. There are polynomially many rational terms of polynomial bit length from powers, factorials and divisions by integers of order $m$. Even multiplying all these term denominators gives polynomial bit length. Thus exact evaluation and rounding take polynomial bit time in $m$.

## Computing an atom

Let $c$ be the vector of counts of holes in a specified word on the $m$ rows. Write $`\mathbf e_a`$ for the unit vector at $a$ and $`(c_a)_b`$ for the falling factorial. The coefficient polynomial above uses the identities

```math
e_{n-k}(h)=\sum_{r=0}^{n-k}\binom{n-r}{k}e_r(f)(-v)^{n-k-r},
\qquad
h_a^{k+s}=\sum_{b=0}^{k+s}\binom{k+s}{b}f(a)^b(-v)^{k+s-b}.
```

The first chooses the $r$ actual coordinates before placing the $`n-k-r`$ mean factors. The symmetric evaluation of $`e_r(f) f(a)^b v^{m-r-b}`$ on the singleton tests for the word is zero for $`b\gt c_a`$. Otherwise it equals

```math
\frac{(c_a)_b\, e_r(c-b\mathbf e_a)\,(m-r-b)!}{m!\,n^{m-r-b}}. \qquad (13)
```

Indeed assign $b$ distinct ordered rows to the repeated copies first. For the next $r$ distinct holes, choosing one row for each gives the elementary symmetric function of the remaining counts. The remaining bijections carry just the means. Compute all elementary functions by the successive coefficient recurrence for $`\prod_i(1+c_i z)`$. The [centered term](../ge-surplus/check.py) uses the same recurrence on the original counts.

This yields polynomial-time evaluation per map from the compact rule. Each reduced denominator divides $`2^{4m}n^{m+1}m!`$ since the centered term has denominator dividing $`n^m n!`$. Atom magnitudes are at most $`2^{O(m)}`$ by the indicator bounds and the binomial sum for $`P_0`$. Thus $`O(m\log m)`$ bits suffice per atom. See [rational.py](rational.py) for an implementation and comparison to the full expansion.
