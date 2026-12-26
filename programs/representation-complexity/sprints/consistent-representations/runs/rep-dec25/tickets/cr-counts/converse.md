# Two lower bounds from random groups

I recover [the nonadaptive converse in precision.md](https://github.com/amcnamara/research-complexity/blob/3fadfa61516fcc0cdf6b49c22926f2cd976c7774/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-channel/precision.md#two-lower-bounds) by using random labelled groups twice. Exchangeability of the missing site replaces the fixed-group reciprocal sum. The same experiment handles worst-case success and the stated average-case control.

Fix any partition into $`d\ge2k`$ nonempty cells, and designate one position per cell. Use supports only on those positions. Every row of a general site design induces a binary row there. The design and any extra independent coins are denoted by $A$. Write $Y$ for the full vector of counts. Below $`\theta=1-p`$, $`v=1+kp/\theta`$, $`u=\max(1,\varepsilon k)`$, $`L=\ln(1+k/v)`$, with $`0\lt p\lt1`$ and $`0\le\varepsilon\le1/20`$.

## Common decoding argument

Randomly permute the $d$ designated labels into prescribed groups and any unused positions. Denote this uniform permutation by $G$, independent of the masks. Given $G$, choose an independent uniform symbol in each of $r$ groups of size $b$. In one experiment the symbol selects a mark, in the other it selects a deletion. Each experiment below leaves exactly $k$ marked positions. The resulting support is uniform among the $k$-subsets of the designated labels by permutation invariance. Reveal $G$ as additional side information for decoding only. The original success event still has probability at least $`2/3`$ under the worst-case guarantee, and under the average guarantee for singleton cells at zero tolerance.

Write $U$ for the symbol word. Between two possible words the sup norm of the difference of their vectors of union masses is exactly the Hamming distance divided by $k$. Each changed symbol moves one unit between two different cells in its own group. Take the union of the cells with positive changes. Find a nearest valid word in this sup norm to the actual list of answers. On the original joint success event it has at most $`2\varepsilon k`$ wrong symbols by the triangle inequality. This argument requires no additive consistency of the decoded answers.

In both experiments $`2\varepsilon k/r\le 2/9`$. Therefore the expected error fraction is at most $`1/3+(2/3)(2/9)=13/27`$. With $`a=13/27`$ and binary entropy $h$ in nats, coordinatewise Fano and concavity give

```math
 I(U;Y\mid A,G)\ge r[\ln b-h(a)-a\ln(b-1)]\ge c r\ln b .
```

Indeed the conditional entropy per coordinate is bounded by the entropy of its error indicator plus its error probability times $`\ln(b-1)`$. The bound at the mean error increases up to $`1-1/b`$. The bracket is positive at two, increasing for $`b\ge2`$ and asymptotic to $`(1-a)\ln b`$. For the upper bounds on information, sum over rows by conditional entropy subadditivity and independence given $`A,G,U`$. In particular we do not use a variance bound on a posterior after earlier results.

## One mark in each group

Take $`r=k`$ and $`b=\lfloor d/k\rfloor`$. Place one mark per group, leaving all other positions unused. Then $`\ln b\ge\tfrac12\ln(d/k)`$. Conditional on $`A,G`$, any one row has occupancy $S$ distributed as a sum of independent indicators. Thus $`\mathrm{Var}(S)\le\mu=\mathbb E S`$.

Here is a pointwise verification of [the needed row inequality (1)](https://github.com/amcnamara/research-complexity/blob/f811b73867047803d167a13f3fec04392fc4fefd/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-early/thinning.md#a-row-bound-without-a-lower-occupancy-assumption). It holds for **any** law on $`0,\ldots,k`$ satisfying that variance condition, with a count $`Z\mid S\sim\mathrm{Bin}(S,\theta)`$. For positive integer $s$ and $`0\le y\le s`$ the log likelihood ratio to a Poisson law of mean $`s\theta`$ is

```math
 s(\theta+\ln p)+\sum_{i=0}^{y-1}g(i),\qquad
 g(x)=\ln((1-x/s)/p).
```

Since $g$ decreases to zero at $`s\theta`$ and is negative afterwards, the sum is at most $`g(0)+\int_0^{s\theta}g(x)\,dx=-\ln p-s(\theta+\ln p)`$. For the terms with $`i\ge1`$ and $`g(i)\gt0`$ integrate over the preceding unit intervals. This proves the density-ratio estimate of [Dümbgen and Wellner, Theorem 1](https://arxiv.org/pdf/1910.03444v4#page=2) in the equal-probability case used here. At $`s=0`$ both laws are point masses at zero.

For $`\mu\gt0`$ compare all count laws to the common Poisson reference of mean $`\theta\mu`$. Expected divergence to a common reference dominates mutual information by subtracting the divergence of the mixture. The additional log ratio between the Poisson laws has conditional mean $`\theta(s\ln(s/\mu)-s+\mu)`$, including $`s=0`$ by continuity. Hence

```math
 I(S;Z)\le-\ln p+\theta\mathbb E[S\ln(S/\mu)-S+\mu]
 \le-\ln p+\theta\,\mathrm{Var}(S)/\mu\le-\ln p+\theta .
```

At $`\mu=0`$ there is no information. Cap by $`\ln(1+k)`$ from the count alphabet. Since $`\theta\le-\ln p`$ and $`k/v\ge\tfrac12\min(k,\theta/p)`$, the resulting minimum is at most $`4L`$. The count depends on the support only through $S$. Summation and the common decoding argument force

```math
 m=\Omega\left(k\ln(d/k)/L\right).
```

## One missing mark in each group

For $`k\ge20`$ take $`r=\lfloor10u\rfloor`$ and $`b=1+\lfloor k/r\rfloor`$. Then $`9u\le r\le k/2`$ and $`b\ge3`$. Begin with the first $`k+r`$ designated positions in permuted order. Form $r$ groups there and keep the remainder of these positions always marked. Delete the position selected by each symbol. Leave the other $`d-k-r`$ positions empty.

Fix a row. For information about symbol $`U_j`$, give the decoder all other symbols. By the chain rule and their independence this gives

```math
 I(U;Z\mid A,G)\le\sum_{j=1}^r I(U_j;Z\mid A,G,U_{-j}).
```

Conditional on $`A,G,U_{-j}`$ let $T$ be the set of $`k+1`$ positions before this last deletion and let $s$ of these be in the row. Compare to the count law with all $s$ present. If the row misses the deleted position there is no divergence. On a hit and $`s\ge1`$, the likelihood ratio of the actual law to that reference at $y$ is $`(s-y)/(sp)`$, including zero at $`y=s`$. Its reference variance is $`\theta/(sp)`$, which bounds KL by $`\ln z\le z-1`$ on the positive support. The direction is necessary. Reversing the comparison puts positive mass on an impossible top count.

Now average this bound over the revealed data. **Given only the design and the set $T$, the missing position is uniform in $T$.** Indeed the uniform permutation law and the deletion rule are invariant under every relabelling inside $T$, and the row was chosen independently. This symmetry is used only to average the divergence bound. The information expression still conditions on the full grouping and the other symbols. For $`s\ge1`$ the conditional expected charge is

```math
 \frac{s}{k+1}\frac{\theta}{sp}=\frac{\theta}{(k+1)p}.
```

For $`s=0`$ the charge is zero. Thus the information per row is at most $`r\theta/((k+1)p)`$ even for sparse masks. Fano yields $`m=\Omega((kp/\theta)\ln b)`$. Since $`k/u\ge20`$ and $`b\ge k/(10u)`$, $`\ln b\ge(1-\ln10/\ln20)\ln(k/u)`$. The first lower bound already dominates $`\ln(k/u)`$ for large $k$ because $`L\le\ln(1+k)`$ and $`d\ge2k`$. Taking the larger lower bound proves the claimed order of the sum. All constants are absolute.

## Comparison with the pinned proof

The parent uses a uniform support and a radius-$`k/10`$ exchange ball for the global bound. Its entropy gap is positive even at $`d=2k`$, since $`\ln 4-\tfrac1{10}\ln(200e^2)\gt0`$, and increases by $`0.9\ln(d/(2k))`$ per mark apart from the stated logarithmic prefactors. Its second prior uses $`r=\max(1,\lceil8\varepsilon k\rceil)`$. The successful error fraction is at most one quarter and the unconditional one at most one half. At minimum group size three the Fano bracket is still positive.

For fixed group labels the restored occupancy $`R+H_j`$ is independent of the indicator $`H_j`$ of deleting a tested position in group $j$. Splitting each tested count into survivors and at most one loss gives $`bT_0\le1+T_0`$ for $`T_0=\mathbb E[\sum_jH_j/(R+1)]`$, where $R$ counts survivors. The survivor numerators vanish if $`R=0`$. Thus [the parent's fixed-group bound (3)](https://github.com/amcnamara/research-complexity/blob/3fadfa61516fcc0cdf6b49c22926f2cd976c7774/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-channel/precision.md#charging-a-single-row-even-if-it-can-be-empty) is valid. My $`r/(k+1)`$ coefficient uses averaging over a fresh permutation, which need not hold for a fixed labelled grouping.

The argument depends on nonadaptivity. Choosing a later row using previous counts can destroy both the prior occupancy variance condition and the conditional symmetry used for the deletion charge.
