# Transferring a vector of observations between nearby slices

**Candidate lemma, independent of the count construction.** Write $[M]$ for the coordinates and identify a Boolean word with its set of ones. A homogeneous harmonic of degree $j$ is a multilinear polynomial

```math
 f_j(x)=\sum_{|S|=j} a_S x_S,\qquad
 \sum_{S\supset I,\,|S|=j} a_S=0\quad(|I|=j-1),
```

where $`x_S`$ is the product on $S$. Coefficients can belong to any finite-dimensional real normed space. Let $`F=\sum_{j=0}^L f_j`$ and let $`\|F\|_u`$ be the maximum of its norm over weight-$`u`$ words. Here is the estimate used below. Take integers

```math
 M\ge8n,\quad n/2\le u,v\le M/4,\quad
 |u-v|\le 2^{-160}n,\quad 1\le L\le 2^{-200}n .
```

For any multiset $I$ of at most $`2^{-160}n`$ numbers $`r\ge n/2`$, define $`b_j=\prod_{r\in I}(1-j/r)^{-1}`$. Then

```math
 \left\|\sum_{j=0}^L b_j f_j\right\|_u
 \le \exp(2^{-37}L)\,\|F\|_u .
 \qquad (1)
```

In particular $`\|F\|_v\le \exp(2^{-37}L)\|F\|_u`$. We need the vector form with the sum-of-absolute-values norm. This charges all cells simultaneously, even as their number grows exponentially with the observation count.

## Why these multipliers

If $`u\le v`$, average $`f_j`$ over a uniform $`u`$-subset of a given $`v`$-set. The result is $`f_j`$ there times $`(u)_{\underline j}/(v)_{\underline j}`$, using falling products. The inverse factor equals $`b_j`$ for $`I=\{u+1,\ldots,v\}`$. Apply (1) before averaging. If $`v\lt u`$, take a uniform $`u`$-superset and use $`I=\{M-u+1,\ldots,M-v\}`$. Indeed $`f_j(1-x)=(-1)^j f_j(x)`$, since the coefficient sums vanish also at all lower levels by iteration. This proves the stated consequence. We will also use (1) directly when a normalization change cancels part of the inverse.

## A rough bound on each component

Let $P$ stay put with probability one half, and otherwise swap two independent uniform positions, allowing coincidence. This is a contraction on the slice in the maximum norm. On degree $j$ harmonics it acts by $`1-\lambda_j/M`$ with

```math
 \lambda_j=j(M+1-j)/M .
 \qquad (2)
```

For fixed $S$ the sum of coefficients over sets differing by one exchange is $`-j a_S`$ by the $j$ immediate down equations. There are $j(M-j)$ possible exchanges and each has probability $`1/M^2`$. This proves (2). Compare the slice eigenspaces in [Filmus v2, Lemmas 4.3 and 5.5](https://arxiv.org/pdf/1406.0142v2#page=12) and the coupling of nested slices in [Filmus and Mossel v5, §4](https://arxiv.org/pdf/1507.02713v5#page=15). Our estimate is a pointwise norm bound on the entire transported vector.

Take $`d=\lfloor M/(4L)\rfloor`$. The eigenvalues of $`P^d`$ through $L$ have consecutive gaps at least $`1/(32L)`$. Indeed the rate gaps are at least $`1/2`$, $`d\ge M/(8L)`$, and $`(1-L/M)^d\ge 3/4`$. Factor the difference of powers. The degree-$`L`$ Lagrange polynomial selecting the eigenvalue at index $j$ has sum of absolute coefficients at most

```math
 \frac{2^L (32L)^L}{j!(L-j)!}\le (128e)^L\le 2^{9L}.
```

Every node is in $[0,1]$, giving the numerator bound, and the gaps give the factorials. Applying that polynomial in $`P^d`$ to $F$ gives $`\|f_j\|_u\le2^{9L}\|F\|_u`$. This rough estimate will be used only for tails. If $`\|F\|_u=0`$, it already proves (1). Normalize to $`\|F\|_u=1`$ below.

## Recovering the early powers of the rates

Let $p=128L$. The polynomial with values in functions on the slice

```math
 H(t)=((1-t)\mathrm{Id}+tP)^M F
 =\sum_{j=0}^L (1-t\lambda_j/M)^M f_j
```

has norm at most one for $`0\le t\le1`$. Its Taylor truncation $`H_0(t)=\sum_{m=0}^p c_m t^m`$ has norm at most $`1+2^{-500L}`$ there. Indeed the omitted absolute tail is bounded by

```math
 (L+1)2^{9L}\sum_{m\gt p}(eL/m)^m
 \le (L+1)2^{9L}\sum_{m\gt p}2^{-5m}
 \le 2^{-500L}.
```

Since $`\binom Mm\ge(M/m)^m`$ for positive $`m\le M`$, the coefficient identity gives

```math
 \left\|\sum_j\lambda_j^m f_j\right\|_u
 = \frac{M^m}{\binom Mm}\|c_m\|_u
 \le p^m\|c_m\|_u\qquad (0\le m\le p).
 \qquad (3)
```

For every $`a\ge0`$ the polynomial coefficients satisfy

```math
 \sum_{m=0}^p \|c_m\|_u a^m
 \le (1+2^{-500L}) T_p(1+2a)
 \le (1+2^{-500L}) \exp(2p\sqrt a).
 \qquad (4)
```

To see this interpolate at $`t_i=(1-\cos(i\pi/p))/2`$, $`0\le i\le p`$. Each Lagrange basis polynomial has all roots nonnegative, so its absolute coefficient sum weighted by $`a^m`$ equals the absolute value at $-a$. The signs there are $`(-1)^i`$ for $`a\gt0`$. These are exactly the nodal values of $`T_p(1-2t)`$, where $`T_p`$ is the Chebyshev polynomial of the first kind. Sum and apply triangle inequality. The final inequality follows from $`\cosh(2\sqrt a)\ge1+2a`$ and $`T_p(\cosh x)=\cosh(px)`$. Continuity covers $a=0$.

## Reinserting the inverse factors

Put $`R=2^{100} L`$. The small solution $J$ of $`(M+1)J=Mx+J^2`$ has a power series with nonnegative coefficients on $[0,R]$. Indeed the quadratic formula gives radius $`(M+1)^2/(4M)\gt R`$, the constant term is zero and the coefficient recursion preserves nonnegativity. Also $`J(\lambda_j)=j`$ and $`J(R)\le 2R`$ by rationalizing the small root. Thus

```math
 B(x)=\prod_{r\in I}(1-J(x)/r)^{-1}=\sum_{m\ge0}\beta_m x^m,
 \qquad \beta_m\ge0,\qquad B(\lambda_j)=b_j .
```

All geometric series converge at $R$, since $`4R/n\lt1/2`$. Using $`-\log(1-y)\le2y`$ there,

```math
 B(R)\le\exp(8|I|R/n)\le\exp(2^{-57} L).
```

For $`m\le p`$ use $`\beta_m\le B(R)R^{-m}`$ in (3) and (4), with $`a=p/R`$. For the remaining powers in $`B(\lambda_j)`$ use the positive series tail bound $`B(R)(L/R)^{p+1}`$ on each component. Together these give

```math
 \left\|\sum_j b_j f_j\right\|_u
 \le B(R)\left[(1+2^{-500L})\exp(2p\sqrt{p/R})
      +(L+1)2^{9L}(L/R)^{p+1}\right].
```

Here $`2p\sqrt{p/R}\le2^{-38}L`$ and the second summand in brackets is at most $`2^{-500L}`$. This proves (1). The small loss comes from bounding the early powers as a single coefficient sum. Taking absolute values of all harmonic projections at the outset would spend $`2^{9L}`$.

## Checks

[across.py](across.py) uses products of disjoint pair differences as harmonics. It verifies the swap action, 24,554 exact subset and superset reconstructions and the failure of the uncorrected averaging step. At $M=64$ it tests the gaps, positive inverse series through order 24, its remainder estimate and recovery of the powers for several signed combinations. These test the identities at small sizes. [Across.lean](Across.lean) verifies the small-root identification, rate gap, the finite weighted moment estimate for scalar evaluations, and the coefficient interpolation triangle inequality. All four print `propext`, `Classical.choice` and `Quot.sound`. The uniform slice proof, including the extrapolation estimate, is by hand.

```sh
python3 -B across.py
file="$PWD/Across.lean"
cd "$(git rev-parse --show-toplevel)/lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```
