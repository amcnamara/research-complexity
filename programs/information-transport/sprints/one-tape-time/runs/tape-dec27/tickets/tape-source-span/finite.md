# The rank comparison at finite lengths

This sharpens the length qualification of [the independent rank proof](rank.md) at `7027337e75c2dd9f1fcd282f9551e9cc644edf20`. The [main affine bound](affine.md) already holds at every admissible dyadic length and is independent of this comparison.

For every $`n,S`$ in the [window](span.md), a prior space $T$ of field dimension at most $`4H/n`$ admits an additional donor space with expected rank increment at least $`2^{\ell-5}\gt K/64`$ under a uniform basis. For $`n\ge512`$ the previous $`2^{\ell-2}\gt K/8`$ holds. The associated [odd-sum argument](rank.md#an-odd-sum-fixed-before-the-schedule-law) works at every such length with the corresponding block dimension. The proof of the finite cutoffs uses the integer checks below.

## Why the constant matters

Take $`n=64`$, $`S=N/(64n)=2^{52}`$, $`d=58`$. Then $`K=2^{39}+2^{35}=584115552256`$ and $`H=495395959010754614`$. The prior space $`T=V_{23}`$ has field dimension $`21329883812874736\le4H/n`$. For every basis, **all** powers of binary weight at most 23 vanish modulo this space. Of the exponents below $K$, the number of heavier ones is

```math
\sum_{s=24}^{39}\binom{39}s + \sum_{s=23}^{35}\binom{35}s
=56401251968\lt K/8 .
```

The second term counts exponents with bit 39 set and an arbitrary low 35-bit part. This bounds the rank increment from above for every change. It rules out extending the larger constant to every prior space at the first length.

## A bound that keeps the degree weights

Let $k$ be maximal with $`nB(d,k)\le4H`$. For the cases below needing this argument, $`0\le k`$ and $`k+1\lt\ell`$. Write $`D_s=\binom ds`$, $`c_s=\binom\ell s`$, $`\lambda_s=c_s/D_s`$ and $`t_s=\dim T_s`$ for the portion in degree $s$ from [the filtration](rank.md#the-contribution-from-the-high-degrees). In degrees $`1,\ldots,\ell`$ the total expected loss to $T$ is at most $`\sum_s\lambda_s t_s`$ by (2) there. The weights decrease, $`t_s\le D_s`$ and

```math
\sum_{s=1}^\ell t_s\le\lfloor 4H/n\rfloor\le B(d,k+1)-1=\sum_{s=1}^{k+1}D_s .
```

The terms beyond $`k+1`$ therefore cost at most $`\lambda_{k+1}\sum_{s\le k+1,\ s\ge1}(D_s-t_s)`$. Filling this much unused capacity at the earlier, larger weights only increases the bound on the loss. Subtracting the resulting bound $`\sum_{s=1}^{k+1} c_s`$ from $`\sum_{s=1}^\ell c_s`$ gives the lower bound

```math
\mathbb E_v[\dim(W_v+T)-\dim T]\ge \sum_{s=k+2}^{\ell}\binom\ell s .
\qquad (1)
```

The integer $k$ is calculated from the budget, regardless of the actual degrees used by $T$. No constant direction is counted.

## Explicit large-length cutoff

For $`p\ge13`$, write $`z=d-\ell`$, $`a=\lceil\ell/2\rceil`$ and $`\lambda=\lambda_a`$. We show $`16 H\lambda\le n2^\ell`$, exactly the sufficient estimate in (3) of [the rank proof](rank.md#the-contribution-from-the-high-degrees). Use $`H\le(2f+7)S\le 2nS\le N/32`$. By induction from $`p=13`$ we have $`32p^2\le d`$, $`8p/d\le1/32`$ and $`6p/d\le1/64`$.

* If $`z\le4p`$, then $`\lambda\le2^{-z}(1+z/d)^z`$. Bernoulli's inequality gives $`(1+z/d)^{-z}\ge1-z^2/(d+z)\ge1/2`$. Thus $`\lambda\le2^{1-z}`$, enough by $`H\le N/32`$.
* If $`4p\lt z\le8p`$, then $`\lambda\le(33/64)^{4p}\le n^{-3}`$. For $`z\gt8p`$ and $`\ell\ge d/2`$, use $`(3/4)^{8p}\le n^{-3}`$.
* For $`\ell\lt d/2`$ and $`\ell\ge6p`$, use $`\lambda\le(\ell/d)^a\le 2^{-3p}`$. For $`p\le\ell\lt6p`$, use $`(1/64)^{p/2}=n^{-3}`$.

In the last two bullets $`16H\lambda/(n2^\ell)\le 36864/n^2\lt1`$, since $`H/(nK)\le1152 n`$ and $`K\lt 2^{\ell+1}`$.

## Remaining lengths and controls

Run `python3 -B controls.py` here. [The check](controls.py) uses integer arithmetic. For $`6\le p\le12`$ it partitions all integer thresholds into intervals of constant $`f,\ell`$. In one interval of constant $f$, the value $`g=f-2p-6`$ is fixed. The next threshold raising $`\ell`$ within that interval is $`64n^2\lceil 2^{\ell+1}/g\rceil`$. The generator takes the earliest of that change, the next power of two and the end of the window plus one. It advances by consecutive intervals without gaps.

At each upper endpoint $H$ is largest for its $`f,\ell`$ interval. Check $`16H\binom\ell a\le n2^\ell\binom da`$. If this fails, compute (1) at the endpoint and check it is at least $`2^{\ell-5}`$. The same prior dimension budget covers every smaller threshold in this interval. The directions counted use only exponents below $`2^\ell`$, present throughout that interval.

| $n$ | Intervals | Used (1) |
|---|---:|---:|
| 64 | 26 | 22 |
| 128 | 145 | 5 |
| 256 | 392 | 2 |
| 512 | 895 | 0 |
| 1024 | 1910 | 0 |
| 2048 | 3949 | 0 |
| 4096 | 8036 | 0 |

All 15,353 intervals passed. Failure of the first estimate alone does not prove an obstruction. The example at 64 uses an independent upper bound. Additional controls checked 60,277 exponent assignments through $`d=6`$, 4,692 projection cases through $`d=7`$ and 21,632 ordered pairs of affine events under punctured uniform laws on three bits. The last test uses every nonzero parity having absolute bias $`1/7`$ and checks the single event, disjoint union and arbitrary two-event inequalities. These are finite controls separate from the [formal transfer](verification.md).
