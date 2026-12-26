# What a local test can certify on one middle layer

Fix the [actual seed](../lb-host/family.md#the-fixed-output) $h$ of the two K3 branches, including the prime $m$, $`k=\Theta(\sqrt m)`$, degree cutoff $`c=\Theta(k/\log m)`$ and margin $`\Delta=k/2-c\log_2 m\ge\gamma k`$ for a fixed $`\gamma\gt0`$. Use the inclusive tie. Write $`\tau=k/m`$. The probability estimates below use no ordinary size hypothesis.

Let $S$ be any set of $`s=o(k)`$ positions and put $`M=m-s`$. Work on subsets $X$ of the other positions of **one fixed weight** $`v\in[m/4,m/3]`$. Consider **any** bit $G$ satisfying just

```math
h(X)\le G(X)\le h(X\cup S). \qquad (1)
```

There exist constants $`\eta,\delta\gt0`$ with the following property. Give a test the weight for free. It reads up to $`\lfloor\eta c m/k\rfloor`$ individual positions adaptively. From their transcript it may choose **one further batch** of up to $`\lfloor\delta m\rfloor`$ positions. It can compute an arbitrary bit from everything read. Grant unbounded description size, different tests for each weight, both signs and no charge for shared work.

* An OR of such tests computing $G$ on the layer needs $`2^{\Omega(c)}`$ tests.
* An AND needs $`2^{\Omega(k)}`$ tests.

These are counts of distinct test outputs. In a binary DAG only $`m+2`$ different signals can be free. A single test can inspect far more positions than a witness contains. In particular the first statement includes covers by arbitrary functions each seeing a fixed small **constant fraction** of the coordinates. It does not require monotone tests. It cannot cover general alternating compositions of tests, since even one-bit tests already supply signed inputs.

## The two measures

Let $N$ be uniform on this layer. A particular qualifying support needs at least $`k/2-s`$ further positions. Sampling without replacement gives

```math
\Pr[h(N\cup S)=1]\le m^c(v/M)^{k/2-s}\le 2^{-\Delta+s}. \qquad (2)
```

For a positive sample first take the image $Y$ of a uniform polynomial of degree below $c$ on the prescribed $k$ points, conditioned on avoiding $S$ and having more than $`k/2`$ values. The event has probability $`1-o(1)`$. Hitting $S$ costs at most $`ks/m=o(1)`$ and the expected number of collisions is $`\binom{k}{2}/m=O(1)`$. Any $`r\le c`$ specified values occur with probability at most $`2\tau^r`$ after conditioning, by assigning them to distinct evaluation points and using interpolation **before** conditioning. Draw $P$ uniformly on the layer subject to containing $Y$. This is a mixture over supports, not a uniform law on accepted inputs.

## The OR bound

For a fixed $Y$ of size $l$, a transcript reading $q$ distinct coordinates with $b$ ones meets $t$ elements of $Y$. Ignore repeated probes. The transcript event is one cylinder, also for a variable stopping time determined by the replies and the fixed $Y$. If it reads any planted position as zero its planted probability is zero. Otherwise Bayes' rule gives the ratio of its probability under $P$ given $Y$ to that under $N$. With falling factorials and $`d=l-t`$,

```math
\frac{(v-b)_d(M)_l}{(M-q)_d(v)_l}
\le 8^t \left(\frac M{M-q-k}\right)^d
\le 8^t\exp(4k(q+k)/m). \qquad (3)
```

Indeed the first $d$ numerator factors from $`v-b`$ cancel against larger factors from $v$. The other $t$ denominators from $v$ are at least $`v-k\ge M/8`$. Use $`q+k\le M/2`$ and $`M\ge m/2`$ for the exponential bound. [Lean](Exposure.lean) checks the first inequality after cross multiplication and the addition of cell bounds. Only transcripts of positive unplanted probability matter because the planted law is conditional on an event of positive probability.

Use $`R=\lfloor c/4\rfloor`$. For any fixed query set $U$ and integer $`J\ge R`$, counting $R$-subsets gives

```math
\Pr[|U\cap Y|\ge J]\le
2\frac{\binom{|U|}{R}}{\binom JR}\tau^R
\le 2(|U|\tau/J)^R \qquad (4)
```

when $`|U|\ge J`$, and the event is impossible otherwise. We will use (4) only with the query set fixed independently of $Y$.

1. Stop the adaptive phase upon the $R$-th hit of $Y$, or when that phase ends. This stopping rule is for analysis. At each stopped cell (3) is at most $`2^{2c}`$ for sufficiently small $`\eta`$ and large $m$, since $`k^2/m=O(1)`$. Under independent $`N,Y`$ the **unstopped** adaptive queries depend only on $N$. By (4) with $`J=R`$, their chance to hit $R$ elements is at most $`2^{-4c}`$ for small enough $`\eta`$. Thus the planted chance to reach the stop by hits is at most $`2^{-2c}`$.
2. Fix a small constant $`\lambda\gt0`$. On adaptive transcripts with fewer than $R$ hits use the same $`2^{2c}`$ bound **before reading the batch**. Under independent $`N,Y`$, once the transcript of $N$ is fixed, its union of proposed queries has size at most $`2\delta m`$ eventually. By (4) with $`J=\lceil\lambda k\rceil`$ the chance that this union meets at least $J$ planted positions is at most $`2^{-4c}`$ for sufficiently small $`\delta`$ relative to $`\lambda`$. The planted probability of this second exception with fewer than $R$ earlier hits is at most $`2^{-2c}`$. Choosing the batch from the transcript therefore does not require a union bound over its possible addresses.
3. On all remaining complete cells (3) is at most $`2^{\gamma k/2}`$ by taking $`\lambda`$ small relative to $`\gamma`$ and then $`\delta`$ small enough. Each OR test that accepts must imply $`h(X\cup S)=1`$. By (2), under the planted law its chance to accept on these cells is at most $`2^{-\gamma k/2+s}`$. This use of (3) first sums over cells at fixed $Y$ and then averages.

The OR must accept every planted draw. Each term accepts with probability at most $`2^{1-2c}+2^{-\gamma k/2+s}`$, proving the first claim.

## The AND bound

I use two hand lemmas from this run. In [RESIDUAL, (2)–(3)](https://github.com/amcnamara/research-complexity/blob/a9d9396ec32f6161ac736b03d9070f8dd0169a2f/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual/seed.md#avoiding-the-fixed-zeros), avoidance of at most $`\alpha m/\log m`$ prescribed zeros leaves the conditional inclusion estimates through $`u/2=\Theta(c)`$ and almost all draws have more than $`k/2`$ distinct values. In [COPY, (5)](https://github.com/amcnamara/research-complexity/blob/8e774c5693cd437ae8c149778039ce9f8ec733ba/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy/sampling.md#longer-terms-with-only-partial-spread), fix the product density $`p\le1/8`$ sufficiently small as there. Choose the small width constant in that proof so its $`r=512w`$ is at most $`u/2`$. There are constants $`\rho,\sigma\gt0`$ such that any law on sets of size at most $`\rho k`$, with containment of each prescribed $i$-set at most $`(64\tau)^i`$ for $`1\le i\le r`$, has the following property. A product sample of density $p$ contains some member of its support except with probability at most $`2^{-\sigma k}`$. This is the longer-term statement there since its $`B,L`$ are both of order $k$.

Take a single AND test on $N$. Fix any first transcript of positive probability, with $q$ queries and $b$ ones, and hence its further batch $U$ of fresh positions. Use a fresh polynomial image avoiding $S$ and the first transcript's zeros, conditioned also on more than $`k/2`$ values. These pins fit the avoidance bound by decreasing $`\eta`$. The cited estimate gives inclusion probabilities at most $`(4\tau)^i`$ up to $r$ for large $m$. The expected size of the trace $`Y\cap U`$ is at most $`4\delta k`$. Condition also on this size being at most $`\rho k`$, an event of probability at least half for sufficiently small $`\delta`$. Its law still satisfies the required bound $`(64\tau)^i`$.

Conditional on the first transcript, $N$ on the unread coordinates is a uniform $`(v-b)`$-set. In their random permutation couple this set to the initial segment of independent binomial length with parameters $`M-q,p`$. The latter sample has product law. It lies inside the former except with probability $`\exp(-\Omega(m))`$, by the binomial upper tail since $`v-b\ge m/5`$ eventually. The trace hit event depends only on $U$. Thus except with probability $`2^{-\Omega(k)}`$ the batch ones contain some possible trace.

On a hit, complete the transcript to a positive word. Keep the queried bits and add all missing positions of the corresponding $Y$. No queried zero conflicts. There is room to fill to weight $v$ since $`q+|U|+k\lt v`$ and fewer than $`M-v`$ zeros were prescribed. The test must accept that completion by (1), so it accepts the observed transcript. Averaging, each AND test rejects with probability at most $`2^{-\Omega(k)}`$ on $N$. By (2) the AND must reject with probability $`1-o(1)`$. This proves the second claim.

## Scope and checks

The seed and its interpolation estimate come from [Kardeş v1, §3](https://arxiv.org/pdf/2612.00464v1#page=6) and [Cavalar, Kumar and Rossman v2, §2](https://arxiv.org/pdf/2012.03883v2#page=6). COPY adapts [Nunley v1, §3](https://hexagonmath.org/pdf/2612.04373v1#page=6) to the limited independence of this seed. The new use here is a single **common weight** on both sides, adaptive transcripts followed by a chosen large batch, and allowance for any intermediate answer (1). The two counts do not invoke a monotone lower bound on a layer. One layer admits cheap positive complements of input literals, and a small ordinary seed would give a small unrestricted positive circuit there.

[Exposure.lean](Exposure.lean) uses Lean 4.19.0 with trust zero. The printed dependencies of `transcript` are `propext` and `Quot.sound`, those of `cells` only `propext`. The probability interpretation, conditioning, support estimates and cover conclusions are hand arguments. [Finite checks](layer.py) test the exact likelihood and stopping identities on small fixed-weight populations, independent of any asymptotic choice of prime.
