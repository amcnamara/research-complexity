# How much does a determined linear measurement change?

**PRODUCT · circuit · candidate.** A proposed acceleration of the [joined prefix tables](../l3-joined-weights/supplier.md#the-true-sets-for-the-analysis) at `bef9da7ab8d39e91a80e31a690f671b8fd67a8e5` would do a batch of row evaluations by a fast matrix product. There is a problem even before one prices the circuits for the input linear forms. A scalar form mixing many names may be ambiguous. A form which remains unambiguous may only repeat a publicly predictable function of the names. We quantify both effects, then use them in [the batching test](batch.md).

## A prefix law

Use the very same bottom and top laws of [the experiment](fresh.md#experiment) with $`k=g-1`$. In this note $`N=M`$ denotes the number of positions in the first half. On the high law let $s$ be its weight in this half. Except on mass $`2^{-\Omega(N)}`$, $`|s-N/2|\le .005N`$, by sampling without replacement on the full layer and the $`2^{16g^2}`$ conditioning bound. In fact at every such weight the conditional law of the first half is within $`2^{-\Omega(N)}`$ in total variation of a uniform $s$-set $T$, on typical fixed matrices. The assertion holds also on the bottom law with its own conditional weights.

For clarity, fix $s$ and a uniform first-half pattern. Its enabled columns and the mark are independent except with probability $`2^{-\Omega(N)}`$ over the matrix. Conditional on independence, the chance $p$ over random remaining columns of achieving the required rank and sign is again at least $`2^{-12g^2}`$ by the growth calculation in [the common-base proof](fresh.md#proof-of-the-uniform-estimates). The fraction of uniform completions with that sign and rank has variance $`2^{-\Omega(N)}`$ over the remaining matrix. Indeed two completions share at most $`.4N`$ further columns except with exponentially small probability, by the ordinary hypergeometric tail about a mean at most $`.27N`$. Independence of their common columns with the given first part and mark fails with exponentially small probability. Apply the identical change-of-basis covariance argument. Thus the expectation over matrices and patterns of the absolute discrepancy from $p$ is exponentially small. Markov and normalization give the total variation assertion simultaneously for all these $s$ and both signs. Throughout this note hypergeometric tails at a linear displacement can also be obtained by conditioning independent fair bits on their total, or directly by the ratio of consecutive hypergeometric masses.

Take $`w=s-k`$ random projected equations on the first half, with matrix $D$ of shape $`w\times N`$. In the notation of the joined construction this is a live count at bottom anchor $M$ on the high mask, using the full surplus in the prefix. The two inequalities are $`s\ge w`$ and $`M+k-s=M-w`$. The first $N$ ordinary columns of the fixed matrix have rank at least $`N-.001N`$ typically. To obtain an exactly uniform projection in this calculation, one may condition them to be independent. They are independent with probability at least $`1-2^{-2g}`$ by a union bound. Thus there are matrices with **all** the preceding properties, including the three global promises and [the dispersion conclusion](dispersion.md), and with independent first half. Fix one. With a fresh uniform row projection, $D$ has independent fair entries, independent of the law of $T$. We consider the real columns with auxiliary coefficients fixed at zero. Additional auxiliary variables allowed to vary only increase the homogeneous space. No actual test is given $s$ or $`D_T`$ as advice.

## The estimate

Let $`\mathcal D`$ denote the row space of $D$. Take an arbitrary $`N\times b`$ matrix $W$, chosen even after $D$ and the laws. On $b$ solution columns $X$ supported on $T$ with $`D X=R`$, consider the one bit

```math
        \langle W,X\rangle=\sum_{i,j} W_{ij} X_{ij}\pmod 2.
```

For $`\mathrm{rank}(D_T)=w`$, this is determined by $R$ for every $R$ precisely if the kernel supported on $T$ is orthogonal to every column of $W$. Equivalently, $`W_T=D_T^{\mathsf t} L_T`$ for a unique $`w\times b`$ matrix $`L_T`$, with $`W_T`$ denoting restriction to **rows** in $T$. The bit is then $`\langle L_T,R\rangle`$. In all expectations below a term involving $`L_T`$ contributes zero if the full rank or determinacy condition fails.

**Claim.** With probability $`1-2^{-\Omega(N)}`$ over $D$, the following holds for every $`b,W`$. There is a baseline $`L_*`$ depending only on $`D,W`$ such that

```math
  \mathbb E_T\left[\mathbf 1_{\mathrm{determined,\ full}}
       \ \mathrm{rank}(L_T-L_*)\right]\le C\,2^{-c k} .                 \qquad (9)
```

The constants $`c,C\gt0`$ are absolute. One can use either the uniform $s$-set or the actual law conditioned on $s$. We prove this simultaneously for all $W$, without enumerating bases supplied to a circuit.

Put $`u=\dim((\mathcal D+\mathrm{col}(W))/\mathcal D)`$. Use $u$ columns of $W$ forming a basis modulo $`\mathcal D`$. For each choose the unique lift from the row space differing from it on fewer than $`.02N`$ positions, if one exists, and otherwise use zero. Minimum nonzero row weight greater than $`.08N`$ holds except with probability $`2^{-\Omega(N)}`$ by the binomial bound, so uniqueness holds. Extend the lifts to the other columns using the same linear relations, adding the corresponding public row-space terms. This defines $`D^{\mathsf t}L_*`$. Then $`\mathrm{rank}(L_T-L_*)\le u`$ whenever defined. If the difference is nonzero, some column of $`W-D^{\mathsf t}L_T`$ has weight at least $`.02N`$.

First expose $`w+\lfloor k/2\rfloor`$ uniformly chosen positions in $T$. Except with probability $`O(2^{-k/2})`$ over this exposure they already give full row rank, on typical $D$. Indeed the mean failure over $D$ is at most $`2^{-\lfloor k/2\rfloor}`$ by a union over row combinations. The variance of the failure fraction is exponentially small. Two such sets have intersection at most $`.4N`$ except with exponentially small probability. Given that those common columns are independent, both rank probabilities are constant at that overlap size and the remaining randomness is disjoint. This proves the assertion by the same covariance estimate and Chebyshev. On full rank the candidate $`L_T`$ is now forced for **all** the columns. If different from the baseline, avoiding the indicated support on the remaining $`\lceil k/2\rceil`$ draws costs at most $`.98^{\lceil k/2\rceil}`$. This proves a bound $`O(2^{-c_1 k})`$ on the probability of any change. The factor $u$ could still be large. The next estimate removes it.

## A bound uniform in the rank of a mixed form

Let $`C=\ker D`$ and $`H=C\cap\ker W^{\mathsf t}`$. Thus $H$ has codimension $u$ in $C$. We prove that

```math
 \Pr_T[C\cap\mathbb F_2^T\subseteq H]
       \le O(2^{-\min(u,\lceil1000\log_2 N\rceil)/32}) .                \qquad (10)
```

Here $`\mathbb F_2^T`$ is embedded by zeros. The claim is uniform over **all** such subspaces. The proof uses the weight distribution of a random dependence without presuming that the short vectors in $C$ are uniformly distributed over this subspace.

Choose $x$ uniformly among all subsets of a uniform $T$ as a binary vector. Its weight $Z$ has the binomial law on $s$ fair bits. If the event in (10) holds, at least $`2^{k-1}-1`$ nonzero **even** vectors supported on $T$ belong to $H$, since the supported kernel has dimension at least $k$. Thus the left side is at most $`4\cdot 2^w`$ times the probability that $x$ is nonzero, even and in $H$. The contribution from weights outside $`[.24N,.26N]`$ is exponentially small for typical $D$, uniformly in $H$. Indeed for nonzero fixed $x$ the probability over $D$ of belonging to $C$ is $`2^{-w}`$. Use the binomial tail and Markov. Excluding zero at this step matters.

### Smoothing by two equal weights

For $`a\in[.13N,.17N]`$ an integer, let $`P_a`$ be the law of the XOR of two independent uniform $a$-sets. On the central even weights, the distribution of $x$ is bounded by an absolute constant times a subprobability mixture of these $`P_a`$. To see this, for each integer $`z'`$ in $`[.235N,.265N]`$ choose $a$ nearest the smaller real root of $`2a(1-a/N)=z'`$. This lies in the allowed range eventually. Give that $`P_a`$ mixing mass $`\Pr[Z=z']`$. For any central even $z$ and $`|z'-z|\le\sqrt N`$, the probability it assigns to weight $z$ is at least $`c_2/\sqrt N`$ for an absolute $`c_2\gt0`$. It is

```math
      \binom{a}{z/2}\binom{N-a}{z/2}\bigg/\binom Na .
```

In fact $`z/2`$ differs from $`a(N-a)/N`$ by $`O(\sqrt N)`$. Stirling gives the bound since both fractions in the numerator stay away from zero and one, and in the entropy exponent
$`a H_2(y/a)+(N-a)H_2(y/(N-a))-N H_2(a/N)`$
the value and derivative vanish at $`y=a(N-a)/N`$ and the second derivative is $`O(1/N)`$ throughout this range. Here $`H_2`$ is binary entropy. At least a constant times $`\sqrt N`$ of these $`z'`$ have $`\Pr[Z=z']\ge c_3\Pr[Z=z]`$. Move toward the binomial mode, or when within $`\sqrt N`$ of it use the central Stirling bound. This proves domination by summing, since each law is uniform at fixed weight.

### Fourier mass in every translate

Write $`\phi_a(v)=\mathbb E(-1)^{v\cdot y}`$ for $y$ a uniform $a$-set. Then the transform of $`P_a`$ is $`\phi_a^2`$. Orthogonality of the binary characters gives

```math
 \sum_v \phi_a(v)^2=2^N/\binom Na,\qquad
 2^w P_a[H]=2^{-u}\sum_{v\in H^\perp}\phi_a(v)^2 .                        \qquad (11)
```

Two elementary uniform estimates suffice.

1. For every $v$, put $`l=\min(|v|,N-|v|,\lfloor .02N\rfloor)`$. Then $`|\phi_a(v)|\le .9^l`$. Choose $l$ disjoint pairs, each meeting the support once. Cancellation under swaps leaves only outcomes splitting no pair. Revealing successive pairs, even after any earlier values, the conditional probability of a split is at least $`.1`$ for large $N$ by the numbers of ones and zeros still available.
2. With probability $`1-2^{-\Omega(N)}`$ over $D$, every translate of $`\mathcal D`$ has at most $`2^{\epsilon N}(1+2^{w-N}\binom Nj)`$ points of weight $j$, where $`\epsilon=10^{-5}`$. Indeed for a fixed translation and $j$, count ordered independent tuples of $`l_0=\lceil4/\epsilon\rceil`$ row selectors whose translated outputs all have that weight. The expectation is at most $`(2^{w-N}\binom Nj)^{l_0}`$ by independence. If the bound fails then at least the claimed bound divided by two choices remain at every step, since only $`2^{l_0}`$ selectors can lie in the previous span. Markov and a union over $`2^N(N+1)`$ cases prove the estimate.

By these estimates the squared Fourier mass in any translate contributed by $`.02N\le |v|\le .98N`$ is at most

```math
  (N+1)2^{\epsilon N}.9^{2\lfloor .02N\rfloor}
    +2^{\epsilon N+w}/\binom Na
       =2^{-\Omega(N)} .
```

Here $`H_2(.13)\gt .55`$ and $`w\le .505N`$. For the remaining weights let $`\mathcal D'=\mathcal D+\langle\mathbf1\rangle`$. Except with exponentially small probability it has minimum nonzero weight greater than $`.08N`$, by the same binomial bound including translations by $`\mathbf1`$. Every coset modulo $`\mathcal D'`$ has at most one representative of weight below $`.02N`$. Thus in a translate of $`\mathcal D`$ the remaining mass is bounded by twice $`.9^{2d}`$ for $d$ the distance to $`\mathcal D'`$ of its translating vector, with zero contribution when $`d\ge .02N`$.

Average over a uniform element of $`H^\perp/\mathcal D`$ as in (11). Its image modulo $`\mathcal D'`$ is uniform on a subspace of dimension at least $`u-1`$. Restrict (10) in advance to $`u_0=\min(u,\lceil1000\log_2 N\rceil)`$ independent constraints modulo $`\mathcal D`$, discarding the others. This can only enlarge its probability. The image dimension $j$ for this enlarged $H$ lies between $`u_0-1`$ and $`u_0`$. Put $`h=\lfloor j/4\rfloor`$. The number of these image classes of distance at most $h$ is at most $`\sum_{i=0}^h\binom ji`$. Indeed choose a maximal independent subfamily of such classes with representatives of weight at most $h$. Every other such representative is an actual sum of those representatives. The difference has weight at most $`(j+1)h=o(N)`$ and belongs to $`\mathcal D'`$. Project the span of the chosen representatives onto an information set, meaning coordinates giving an injective projection of size equal to the dimension. Weight cannot increase. This proves the count.

The fraction just counted is at most $`2^{-(1-H_2(1/4))j}`$. All other classes cost at most $`2\cdot .9^{2h}`$ each apart from the exponentially small term. Consequently (11), the mixture bound and the discarded tail prove (10), including for bounded $u$ by enlarging the constant. All the matrix estimates were simultaneous over the choices of the subspace.

Finally use the smaller of (10) and the change probability to bound (9) by

```math
 O\left(u\min(2^{-c_1 k},2^{-u_0/32})\right).
```

For $`u=u_0`$ take the geometric mean, using boundedness of $`u 2^{-u/64}`$. Otherwise use $`u\le N`$ and the logarithmic cutoff. Restoring the actual law costs at most $`N2^{-\Omega(N)}`$. This proves (9). The estimates can be imposed simultaneously at all the indicated weights with the respective prefix projections by a polynomial union bound.
