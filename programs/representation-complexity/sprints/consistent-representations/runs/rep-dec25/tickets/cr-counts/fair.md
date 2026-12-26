# Independent fair rows suffice uniformly

I checked [the general upper bound](https://github.com/amcnamara/research-complexity/blob/3fadfa61516fcc0cdf6b49c22926f2cd976c7774/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-channel/precision.md#matching-upper-bound), including [both affinity estimates (2)](https://github.com/amcnamara/research-complexity/blob/f811b73867047803d167a13f3fec04392fc4fefd/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-early/thinning.md#what-one-random-row-separates). Here is a derivation using a variance inequality, Fourier inversion and only one grouping of competitors.

## The observation and the loss

Let $x$ be the integer vector of counts in the known cells, with total $k$. Independently for each row and cell draw a fair bit and test every site of that cell when the bit is one. Write $A$ for a row of these bits. The count is binomial with size $`Ax`$ and success probability $`\theta=1-p`$ given the row. Optimize likelihood over feasible histograms and return the normalized union sums of one maximizer. Only competitors $`x'`$ with $`\|x'-x\|_1/2\gt\varepsilon k`$ can cause error, since the largest absolute difference in union totals equals the sum of the positive coordinate differences.

Set $`u=\max(1,\varepsilon k)`$, $`v=1+kp/\theta`$ and $`w=x'-x`$. Put $`s=|\{i:w_i\ne0\}|`$, $`R=\sum_i w_i^2`$, $`D=Aw`$. For a harmful rival,

```math
 2\le s\le 2k,\qquad R\ge s,\qquad R\ge4u^2/s .
```

The last assertion uses integrality of the exchange count and Cauchy–Schwarz. It is important when two cells exchange many marks.

## One-row separation with arbitrary capacities

Let $`r_A`$ be the affinity of the two count laws at the same row, and $`\rho=\mathbb E_A r_A`$. This is the joint affinity including the design. For two finite laws with square-root vectors $`a,b`$, affinity $r$, observable $Z$, means $`\mu_a,\mu_b`$ and variances bounded by $V$, put $`C=\sum_i Z_i a_i b_i`$. Orthogonality gives

```math
 C-\mu_a r=\langle(Z-\mu_a)a,b-ra\rangle,\qquad
 (C-\mu_a r)^2\le V(1-r^2).
```

Exchange the laws and subtract the two centered quantities. Thus $`(\mu_a-\mu_b)^2r^2\le4V(1-r^2)`$. This is the common variance bound from [Nishiyama, version 2, Theorem 1 (8) and Remark 1](https://arxiv.org/pdf/2010.13548v2#page=2). [CountAffinity.separation](Affinity.lean) proves the finite step. Here $`V=k\theta p`$, the mean gap has magnitude $`\theta|D|`$, and therefore

```math
 1-r_A^2\ge\frac{D^2}{4v+D^2}.
```

This holds for zero counts and unequal supports. Since $`\sum_i w_i=0`$, $D$ is a sum of independent signs times $`w_i/2`$. Put $`\mu=R/4`$. Then $`\mathbb E D^2=\mu`$ and $`\mathbb E D^4=3\mu^2-\sum_i w_i^4/8\le3\mu^2`$. For $`z\ge0`$,

```math
 \frac{z}{4v+z}\ge\frac{(4v+6\mu)z-z^2}{(4v+3\mu)^2},
```

by $`z(z-3\mu)^2\ge0`$ after clearing denominators. Average at $`z=D^2`$ as in [CountAffinity.average](Affinity.lean). It follows that

```math
 -\ln\rho\ge (1-\rho^2)/2\ge\frac{1-\mathbb E r_A^2}{2}
 \ge \frac{R}{32v+6R}.
```

To see the improvement for many changed cells, use Fourier inversion on the integer $D$. For each integer $j$, Hölder gives

```math
 \Pr(D=j)
 \le\int_{-\pi}^{\pi}\prod_{w_i\ne0}|\cos(w_i t/2)|\,\frac{dt}{2\pi}
 \le\frac2\pi\int_0^{\pi/2}(\cos t)^s\,dt\le C_1/\sqrt{s}.
```

Each absolute factor to power $s$ integrates over whole periods since $`w_i`$ is a nonzero integer. For the last estimate use $`\cos t\le e^{-t^2/2}`$ on this interval by $`\tan t\ge t`$. Consequently,

```math
 \rho^2\le\mathbb E r_A^2
 \le\frac{C_1}{\sqrt s}\sum_{j\in\mathbb Z}\frac{4v}{4v+j^2}
 \le\frac{C_1(1+2\pi\sqrt v)}{\sqrt s}.
```

Taking logs for sufficiently large $`s/v`$ and using the preceding moment bound on the remaining fixed range proves, for some absolute $c$,

```math
 -\ln\rho\ge c\max\{\min(1,R/v),\ \ln(1+s/v)\}.
```

These input estimates require just the count model, independent fair choices on the changed coordinates, equal totals and integer entries. They hold for any number of cells and for singleton cells in particular. For $m$ rows the probability that this rival ties or beats the truth is at most $`\rho^m`$. On this event the true joint density is bounded by the geometric mean of the two densities. Integrating and using the product structure proves the claim without dividing by a zero likelihood.

## Paying for all rivals with $s$ changes

Define $`L=\ln(1+k/v)`$, $`B=\ln(d/k)`$ and $`H=\ln(k/u)`$. For $`k\ge20`$ we have $`B\ge\ln2`$ and $`H\ge\ln20`$. Set $`M=kB/L+vH`$. Let $`z=\max(0,\ln(k/s))`$. The number of competitors at this value of $s$ is at most

```math
 \binom ds 2^s\binom{2k}s\le\exp(C_2 s(B+z)).
```

Indeed the positive magnitudes sum to at most $`2k`$ and their partial sums form a subset of that size range. Enforcing capacity or the correct signs can only reduce this count.

* If $`R\ge v`$, the exponent per row dominates $`1+\ln(1+s/v)`$. Since $`L\le z+\ln(1+s/v)`$, $`M(-\ln\rho)`$ dominates $`kB/(1+z)`$. This dominates $`s(B+z)`$ uniformly, using $`k/s\ge e^z/2`$ and boundedness of $`(1+z)^2e^{-z}`$.
* If $`R\lt v`$, use $`L\le k/v`$ and the moment bound. Then $`M(-\ln\rho)`$ dominates $`(B+H)R`$. This covers $`s(B+z)`$ since $`z\le H+\max(0,\ln(u/s))`$ and $`R/s\ge\max(1,4u^2/s^2)`$.

Taking $`m=\lceil C_3 M\rceil`$ for a sufficiently large absolute constant leaves failure at most $`\exp(-4s(B+z))`$ per group. For $`s\le\sqrt k`$ this is at most $`k^{-2s}`$, and for $`s\gt\sqrt k`$ it is at most $`2^{-4\sqrt k}`$. Summing gives vanishing failure uniformly over all admissible parameters, supports and partitions. The probability includes the random design. A single fixed realization working for all supports at once is a different requirement.

The pinned proof groups first by the number of exchanges when that number is at most $v$. Its two-multiset count and $`v\le k/L`$ give the requisite bound there. Otherwise it groups by changed cells and splits at $`\sqrt{kv}`$. Above that point the log exponent is at least a constant times $L$, and below it the count divided by $`kB/L`$ stays bounded by a constant times $`(1+\ln(k/v))L/\sqrt{k/v}`$. The count majorants have at least logarithmic slack in $k$ after increasing the row constant. I find no gap in that summation either.
