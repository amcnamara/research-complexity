# The exponential cost of comparing local patterns

The [pivotal proof at fb40f758a](https://github.com/amcnamara/research-complexity/blob/fb40f758acb09298cf37dca563a51f033cdb9dea/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-pivots/entropy.md#one-scale) uses the following comparison after fixing unusually frequent patterns. Let $U$ denote fair bits and $Q$ the uniform law on a family. If for every set $S$ of labels and every word $u$,

```math
2^{|S|}Q[x_S=u]\le\exp(A|S|/k), \qquad (1)
```

then a nonnegative function on at most $k$ labels has expectation at most $`\exp(A)`$ times its uniform expectation. This cost is sharp up to a constant even for the **whole derivative sum** of a required output of a conservative map, on a family where it is always high. The uniform derivative sum can be inverse polynomial. The example does not have many pivots simultaneously.

## A threshold with extra mass at equality

Let $`P=k^2`$. Take an integer $`b\to\infty`$ with $`b=o(\ln k)`$, put $`w=2^b`$, $`A=\ln(2w)`$ and set

```math
t=\lfloor k/2-\sqrt{k\ln k}\rfloor .
```

Sort the first $k$ labels into their positive thresholds, keep every other bit raw and duplicate the vector. This is increasing of arity at most $k$ with $`2P`$ nonconstant coordinates and mass $`2|x|`$ everywhere. Prefix thresholds cost at most $`2k^2`$ binary gates. Require just the rank-$`t`$ output. Write $J$ for the count on the first $k$ labels. Among the remaining labels designate $b$ disjoint groups of size $k$. The uniform family for $Q$ includes all words with $`J=t`$ and all words with $`J\gt t`$ for which each designated group has even parity. These groups specify a probability law for the test. No parity operation is used in the map.

On the main block the density relative to $U$ is

```math
\frac{\mathbf1_{J\gt t}+w\mathbf1_{J=t}}{Z},
\qquad Z=1-U[J\lt t]+(w-1)U[J=t]=1+O(w k^{-2}).
```

The final estimate follows by the binomial tail at distance $`\sqrt{k\ln k}`$. The full family has probability $`Z/w`$ under $U$. Its log deficit is $`\ln w+o(1)`$.

The sum $I$ of the discrete derivatives of the required rank is $t$ on equality and $`k-t+1`$ one layer below. Its value is zero elsewhere. The two nonzero layers contribute equally under $U$, so

```math
\mathbb E_U I=2t\binom{k}{t} 2^{-k},\qquad
\frac{\mathbb E_Q I}{\mathbb E_U I}=\frac{w}{2Z}
=(1+o(1))\frac{\exp(A)}4 . \qquad (2)
```

The point probability is $`\Theta(k^{-5/2})`$ by Stirling's formula, since the quadratic term in the exponent is $`-2\ln k+o(1)`$ and the fourth-order error is $`O((\ln k)^2/k)`$. In particular the denominator in (2) is $`\Theta(k^{-3/2})`$.

## Checking every projection

If at least $k$ bits are fixed, $`w/Z\le2w`$ bounds the density directly. For fewer fixed bits, each parity has a free bit, so only the main block matters. Suppose $r$ of its bits are fixed with $j$ ones, and let $`s=k-r`$, $`i=t-j`$, $`L\sim\mathrm{Bin}(s,1/2)`$. The ratio on this projection is

```math
\frac{1-\Pr[L\lt i]+(w-1)\Pr[L=i]}{Z}. \qquad (3)
```

For $`r=0`$ this is one. When $`s\lt\sqrt k`$, the numerator is at most $w$. The desired bound follows from $`\exp(Ar/k)\ge 2w\exp(-A/\sqrt k)`$.

For $`s\ge\sqrt k`$, either $`i\lt s/2-s/(100w)`$ or $`i\ge s/2-s/(100w)`$. In the first case the mass at $i$ is at most $`\exp(-s/(5000w^2))`$, smaller than every inverse power of $k$. In the second case assume $`i\le s`$, as otherwise the numerator is zero. For each of the $`2w`$ steps down from $i$, the ratio of the next lower mass to the current one is eventually at least

```math
\frac{s/2-s/(100w)-2w}{s/2+s/(100w)+2w+1}
\ge 1-\frac1{8w}
```

uniformly since $`w^2=o(\sqrt k)`$. All these lower layers exist and each has at least $`3/4`$ of the mass at $i$ by Bernoulli's inequality. Their sum absorbs the entire excess in (3). Thus the ratio is at most $`1+o(1/k)`$ in both cases, enough for (1) whenever $`r\ge1`$.

## What this blocks

To reach the proposed deficit by the earlier bookkeeping, $A$ would have to be of order at least $`\sqrt{\ln k/\ln\ln k}`$ to bound loss of fixed inputs using the starting deficit alone. At that scale (2) rules out replacing $`\exp(A)`$ by a polynomial in $A$ in a general comparison using only (1), conservation and acceptance. The same applies if those tests also require inverse-polynomial uniform derivative mass. The construction has at most $k$ pivotal present labels, far fewer than $`P/8`$. A bound using the simultaneous large count or a different choice of exposed bits remains possible.

Run `python3 -B spike.py` here. [The finite check](spike.py) bounds every pattern ratio by grouping by $`r,j`$ and using an integer lower bound for $`2^{(b+1)r/k}`$. It covers 2,797,530 pairs of these counts across six instances with $`64\le k\le2048`$, using the distances and parity counts listed in the script. Reported logarithms are for display only. The proof for growing parameters is by hand.
