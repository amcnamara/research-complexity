# Unrestricted strengths can defeat local quadratic closure

MIX · i20-mix-outside · Start `cfab84707` · Counterexample with partial formal checks.

## Answer

**No.** On five positive letters with two real features there is a log table outside the closure of positive semidefinite quadratic scores modulo affine functions, yet polynomially many visible components suffice with vanishing uniform relative error. The construction needs only polynomially growing coefficients. It uses exact algebraic feature values.

Let $`\alpha=2^{1/5}`$, $`t_i=\alpha^i`$ for $`0\le i\le4`$ and set

```math
 W(i)=(t_i,t_i^2),\qquad p_i=e^{-t_i^4}/Z,\qquad Z=\sum_{i=0}^4 e^{-t_i^4}.
```

Use natural logs and repeat the law independently $n$ times. One hidden label selects a visible Gibbs component in advance, with free sampling randomness. The allowed scores have linear fields in $W$ and arbitrary bilinear terms between distinct blocks on the complete graph. There are no additional hidden variables or local scores.

## Strict local separation

The five feature pairs lie on a parabola and affinely span the plane. The top coefficient of the degree-at-most-four polynomial interpolating a table at the five $`t_i`$ is a continuous linear functional. It vanishes on affine functions of $W$. On a quadratic $`W^\mathsf T D W`$ it takes the value $`D_{22}`$, nonnegative when $`D\succeq0`$. On $`\log p`$ it takes the value $`-1`$. This separates even after closure. Explicitly its weights are $`v_i=1/\prod_{j\ne i}(t_i-t_j)`$, so $`\sum_i v_i W(i)W(i)^\mathsf T`$ has just one nonzero entry, a one in the second diagonal position. This gives exactly the sign and positive covariance gain of a local entropy shift.

## An exposed direction records the entire type

For a word $X$ put $`S(X)=\sum_{j=1}^n t_{X_j}`$. Its value determines the five letter counts. Indeed $`x^5-2`$ is irreducible over the rationals by Eisenstein at two, so $`1,\alpha,\ldots,\alpha^4`$ are linearly independent over the rationals. For distinct counts the difference of the two sums is a nonzero algebraic integer. Its norm is a nonzero integer. Each of the other four conjugates has magnitude at most $4n$, since all conjugates of $`t_i`$ have modulus $`t_i\lt2`$ and the count difference has one-norm at most $2n$. Thus the distinct sums have spacing at least $`(4n)^{-4}`$.

Use one label for every count vector $c$ of total $n$, at most $`\binom{n+4}{4}`$ labels. Write $`s_c=\sum_i c_i t_i`$ and $`P_c=\prod_i p_i^{c_i}`$, the probability of a **single** word of this type. At label $c$ take the unnormalized table

```math
 R_c(X)=P_c\exp[-A_n(S(X)-s_c)^2],\qquad
 A_n=(4n)^8(20n+n^2).
```

Apart from constants, the score is

```math
 \sum_j (2A_n s_c t_{X_j}-A_n t_{X_j}^2)
 -2A_n\sum_{j\lt l} t_{X_j} t_{X_l}.
```

All displayed local terms are linear in the given features. Each pair uses the same first-coordinate coefficient $`-2A_n`$ with all other entries zero. The maximum cross strength is $`O(n^{10})`$, and fields are $`O(n^{11})`$.

At the correct count vector the contribution is exactly $`P(X)=p^{\otimes n}(X)`$. For each other one the ratio to $`P(X)`$ is at most $`e^{15n-20n-n^2}`$ by spacing and $`1\le t_i^4\lt16`$. Consequently

```math
 1\le\frac{\sum_c R_c(X)}{P(X)}\le
 1+\binom{n+4}{4}e^{-5n-n^2}.
```

Normalize each table and give it weight proportional to its mass, equivalently normalizing the sum once. This preserves vanishing uniform relative error and gives vanishing global TV. In particular the count works for any fixed positive tolerance below one at all sufficiently large lengths.

## Why the terminal test does not extend

The upper spectrum diverges even after extensive conditioning. On a remaining set of size at least two, the first-coordinate score matrix has eigenvalue $`2A_n`$ in every direction orthogonal to the constant vector. In fixed orthonormal feature coordinates this is changed by only a fixed positive factor. Every block can therefore escape the bounded terminal regime of [`61285a5ec`](i20-mix-blockcaps.md), using the comparison checked at [`8d33ab1f2`](i20-check-blockgram.md). The quadratic of the expensive first coordinate is itself an allowed field, and the separating covariance gain in that coordinate is zero. Preserving a sum of this coordinate exactly fixes even those empirical counts that the shift would have to change.

The [fixed-cap polynomial criterion](i20-mix-featurecap.md) still rules out polynomial count at any fixed finite cap. The [integer-feature sufficiency result](i20-mix-closure.md) at `cfab84707` uses a different premise and direction. This example does not settle necessity for rational features or under a fixed cap. For instance replacing the $`t_i`$ by five distinct rational numbers gives collisions between types at large lengths, since the two rational equations of equal count and equal sum have a nonzero integer null vector. Its positive and negative parts give distinct types and can be padded identically.

## Checks

The [Python checks](i20-mix-outside.py) run with `python3.13 -B`. At length five they evaluate all 7,875 distinct type-pair norms by exact integer determinants. They verify the separation, spacing and 15,876 type-label score equalities with 90-digit arithmetic. [Lean](i20-mix-outside.lean) checks the score expansion and summing a uniform excess bound with the matched label. Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero with standard axioms only. The number-field, separation and limiting arguments are handwritten. Independent verification and priority remain open.
