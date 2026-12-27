# An obstruction to using only short output tests

It is tempting to replace the coefficient cost in [the score argument](scores.md) by a polynomial in $w$ using only the number of possible accepted images. This fails even for the following weaker task on **distributions of output strings**. The example does not construct a local map.

Take $`L=2^n=m^{1+o(1)}`$, $`b=2w`$, $`H=8b`$ and
```math
 u=\left\lfloor\sqrt{(L-b)/H}\right\rfloor,\qquad
 V=\{0,1,\ldots,b\}\cup\{b+Hi^2:1\le i\le u\}.
```
Let $A$ consist of the strings of odd weight at most $b$. Then $`\log_2 |A|\le b\log_2(L+1)=O(w^2)`$. There are two distributions $`P,Q`$ on the strings such that

* $`P(A)=0`$ and $`Q(A)\ge1-m^{-5}`$ for large $w$.
* Every test reading at most $`b+u-1`$ output bits has identical expectations on $P$ and $Q$, even adaptively.

In particular this is within the question's **arbitrary** decoder capacity. The size also fits the order allowed by the circuit count, but the specified set is not the MCSP decoder.

## Signed weights

Use weights
```math
 \lambda_s=\prod_{r\in V,\ r\ne s}\frac{1}{s-r},
 \qquad a_s=\lambda_s/\lambda_0 .
```
They annihilate polynomials of degree at most $`|V|-2`$ by comparison of leading coefficients in Lagrange interpolation on $V$. The signs alternate in increasing order starting positive at zero. Let $P$ use the positive masses and $Q$ the absolute negative masses, normalized by their common total, which is at least one. Within each chosen weight layer take a uniform string. Up to $b$, the positive layers have even weight and the negative ones have odd weight. No further layer belongs to $A$.

On a layer of weight $s$, a fixed prescription on $p$ different positions including $j$ ones has probability
```math
 \frac{(s)_{j}(L-s)_{p-j}}{(L)_p},
```
using falling factorials. This is a polynomial in $s$ of degree at most $p$. Summing the signed masses proves agreement on every allowed prescription. Each adaptive leaf is one such prescription after removing repetitions and impossible paths. See [sources](checks.md) for the connection to dual polynomials.

## Mass off the short initial segment

At $`s=b+Hi^2`$, cancellation of the factor for $`r=0`$ against the omitted factor in the denominator gives
```math
 |a_s|
 =\prod_{j=1}^{b}\frac{j}{b+Hi^2-j}
   \prod_{\substack{1\le j\le u\\j\ne i}}
             \frac{b+Hj^2}{H|i^2-j^2|}
 \ \le\ \frac{b!}{(Hi^2)^b}\exp(2b/H)
         \frac{2(u!)^2}{(u-i)!(u+i)!}.
```
Indeed $`\prod_{j\ne i}(1+b/(Hj^2))\le \exp(2b/H)`$ since $`\sum_{j\ge1}1/j^2\le2`$. Factoring the differences of squares gives the factorial ratio, at most two. Thus
```math
 \sum_{s\in V,\ s\gt b}|a_s|
 \le 4\exp(1/4)\,8^{-b}\lt m^{-5}
```
for large $w$. This bounds the missed mass even before normalization.

## What this rules out

For any nonnegative score vanishing on $A$ and at least one everywhere else, the expectations on $`P,Q`$ would be at least one and at most $`m^{-5}\sup S`$, respectively. A score in the span of the short tests therefore has $`\sup S\ge m^5`$. More strongly, increasing $b$ to $Cw$ for any fixed even integer $C$ makes the required growth arbitrarily large in polynomial order while $`\log_2 |A|`$ remains $`O(w^2)`$.

Giving the zero-plant case law $P$ and **every** positive plant count law $Q$ thus passes all the short-test comparisons at once. Even exact equality of those marginals cannot by itself rule out the requested error. A proof using them needs a further constraint on their realization by the same family of local functions, or additional structure of the exact decoder. The example does not address tests allowed to inspect raw input bits.

## Scaling up to the logarithm of the image cap

For $`k/w\to\infty`$ with $k$ polynomial in $w$, fix $`0\lt\alpha\lt1`$. Take $b$ to be the largest even integer at most $`k/\log_2(L+1)`$ and now take $`H=\lceil m^{1-\alpha/2}\rceil`$. The formulas for $`u,V`$ and the two laws are unchanged. The accepted set has size at most $`2^k`$. All tests using up to $`b+u-1=m^{\alpha/4+o(1)}`$ reads still agree. Yet
```math
 Q(A^c)\le4\exp(2b/H)(b/H)^b
       \le 2^{-(1-\alpha)k}
```
for sufficiently large $w$, since $`b=(1+o(1))k/w`$ and $`\log_2 b=o(w)`$. In particular the agreement can persist for all tests of $`m^{o(1)}`$ reads even when the log of the inverse miss rate is almost $k$. The [sufficient condition](scores.md) for exponent one uses a ratio tending to infinity instead. These statements concern the power and limitation of the short-test method. A local realization of these laws is not supplied.
