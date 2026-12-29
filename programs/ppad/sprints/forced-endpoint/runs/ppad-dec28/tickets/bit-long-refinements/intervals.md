# One register setting can handle many exact totals

Let $`K=\lceil\log_2 n\rceil`$ and $`k=\lfloor\log_2 K\rfloor`$. We will have an odd integer $D$ with $`|D|\lt b`$ for $`b=2^\ell`$. Its value is the signed change of a selected part of the first link. The register will encode its sign $`\sigma`$ and an interval of possible magnitudes. Ordinary literals can supply powers of $D$ after that setting is fixed.

## Coding intervals

For sufficiently large $K$ take

```math
\ell=k+\lfloor\log_2 k\rfloor-5,\qquad
b=2^\ell=\Theta(K\log_2 K),\qquad
21b/\ell\le 2^k .
\qquad (1)
```

Indeed for $`k\ge32`$ we have $`\ell\ge k`$ and $`b\le 2^k k/32`$. Let $`J=\lceil\log_2\ell\rceil`$ and $`T_j=b/2^j`$ for $`1\le j\le J`$. In band $j$ take the odd integers in $`[T_j,2T_j)`$ in increasing order, grouped in intervals of $`s_j`$ consecutive odd integers, where

```math
s_j=2^{\lfloor\log_2(\ell/(2(j+3)))\rfloor},\qquad
R_j=\frac{T_j}{2s_j}.
\qquad (2)
```

There are $`R_j`$ intervals. For $`\ell\ge32`$, $`2(J+3)\le\ell`$ and $`s_j\le\ell/8\le T_J/2`$, so these are positive integer powers of two. Use band zero for the remaining odd integers below $`T_J`$, with $`s_0=1`$ and $`R_0=T_J/2`$. The total number of codes including both signs is

```math
2\sum_{j=0}^J R_j
=T_J+\sum_{j=1}^J T_j/s_j
\le \frac b\ell\left(1+4\sum_{j\ge1}\frac{j+3}{2^j}\right)
=\frac{21b}{\ell}\le 2^k\le K .
\qquad (3)
```

This uses $`s_j\gt\ell/(4(j+3))`$. One sign bit suffices. In the other $`k-1`$ bits, allocate aligned blocks of $`R_j`$ indices in nonincreasing order of size, starting at zero. Every earlier block has length a multiple of the current one, so the higher bits are a fixed prefix per band and the remaining $`\log_2 R_j`$ low bits give the index $v$ of the interval. Distinct bands have disjoint prefixes. No separate band bits need to be appended.

Within a band write $`L=T_j`$ for $`j\ge1`$ and $`L=0`$ in band zero. Put $`s=s_j`$ and $`R=R_j`$. The possible magnitudes at index $`0\le v\lt R`$ are

```math
d_i(v)=L+1+2i+2s v,\qquad 0\le i\lt s.
\qquad (4)
```

## Polynomial for one interval

For $`1\le a\le s`$ let $`E_a(v)`$ be the elementary symmetric sum of order $a$ of the $s$ positive reciprocals $`1/d_i(v)`$. The following identity holds for every real $x$.

```math
H_v(x)=1-\prod_{i=0}^{s-1}\left(1-\frac{x}{d_i(v)}\right)
=\sum_{a=1}^s(-1)^{a+1} E_a(v) x^a .
\qquad (5)
```

In particular $`H_v(0)=0`$ and $`H_v(d_i(v))=1`$ for **every** magnitude in the interval. With $`x=\sigma D`$ one factor of $D$ can come from the signed sum of actual forbidden patterns. The other $`a-1`$ factors come from the ordinary literals. Fixing the register leaves a polynomial in the input. Its multiplier of $D$ need not be a scalar determined just by the readings and register.

## Share each coefficient over all intervals in the band

For a set $U$ of bit positions of $v$, let $`Z_U(v)=\prod_{h\in U}(1-v_h)`$. There are rational coefficients $`c_{a,U}\ge0`$ such that

```math
E_a(v)=\sum_U c_{a,U} Z_U(v),\qquad
\sum_U c_{a,U}=E_a(0).
\qquad (6)
```

To prove this first handle one factor $`1/d_i(v)`$. Use $`L+1+2i`$ base tokens, including one distinguished token, and a disjoint block of $`2s\cdot2^h`$ further tokens for each index bit $h$. In a uniformly ordered permutation keep only outcomes where the distinguished token precedes every other base token. Record in $U$ the blocks having a token earlier than the distinguished one. Give each $U$ its fraction of **all** permutations, with no renormalization. The test $`Z_U(v)=1`$ on kept outcomes says the distinguished token comes first among the base tokens and every block of a set bit of $v$. There are exactly $`d_i(v)`$ tokens in this comparison. Symmetry gives the reciprocal. The weights sum to $`1/d_i(0)`$.

Now $`Z_U Z_W=Z_{U\cup W}`$, including when a bit is tested many times. Nonnegative sums and products of these expansions keep all coefficients nonnegative after grouping. Apply this to the elementary symmetric sums. Evaluate at zero, where every mask holds, to obtain the total in (6). This extends the [single-magnitude masks](../bit-logarithmic-helpers/normalize.md#one-shared-output-and-one-reciprocal-expansion) at `f1042abec81a545675a1af3423c3d1340807ba59`. These permutation counts define constants. Evaluation uses no random bits.

The coefficients are easy to print exactly. For each zero-bit set $T$ evaluate $`E_a(v)`$ at the index whose zeros are exactly $T$. This gives $`\sum_{U\subseteq T}c_{a,U}`$. Subtract already computed proper-subset entries in increasing cardinality. The symmetric sums can be computed by multiplying the linear factors in (5). Each product of distinct $`d_i(v)`$ divides $`b!`$ because the integers are distinct and between one and $b$. Thus $`b!`$ is a common denominator, also after subset subtraction. Since $`c_{a,U}\le\binom{s}{a}\le2^s`$, $`O(b\log_2 b)`$ bits suffice per rational. In each band the subtractions take at most $`s\,3^{\log_2 R}`$ operations in addition to the polynomial products.

## The mass calculation

Suppose the ordinary expansion of a remaining factor $D$ costs at most $`4b`$ in absolute coefficient sum, as it will for two lifted boundary words. Per sign, per unit absolute source change and per band, the full charge from (5) and (6) is bounded by

```math
Q_j=\sum_{a=1}^{s_j}(4b)^{a-1}E_a(0)
=\frac{\prod_{i=0}^{s_j-1}(1+4b/d_i(0))-1}{4b}.
\qquad (7)
```

In the small band $`Q_0=1`$. For $`j\ge1`$,

```math
Q_j\le\frac{(1+4b/T_j)^{s_j}-1}{4b}
\le\frac{2^{(j+3)s_j}}{4b}
\le\frac1{4\sqrt b}.
\qquad (8)
```

Thus $`\sum_j Q_j\le1+J/(4\sqrt b)\le2`$. Larger magnitudes pay for larger powers in (5). Equation (6) is essential to this charge. The number of distinct interval indices does not multiply (7), since the same zero-mask literals can be satisfied by many indices.
