# A probability bound for one parabolic inequality

MIX · `j20-mix-parabola-threshold` · start `5f7fea49d` · 21 December 2026 UTC. Hand proof, exact finite tests and partial Lean. Independent review and priority open.

## Decision so far

Let $`X,Y`$ be known real affine forms on $`N\ge1`$ fair independent bits. Signs are equivalent by an affine change of variables. Set $`S=Y-X^2`$, $`F=\{S\ge0\}`$, $`p=\Pr(F)\gt0`$. The request is uniform on $F$. A generator chooses one of $M$ labels before drawing all bits according to that label's visible quadratic Gibbs law. Arbitrary fields, interactions, strengths, precision, computation and private randomness are free. Error is whole-word TV. No auxiliary coordinates. For $`0\lt\eta\lt1/3`$, target error $`3\eta`$, write

```math
 q_0=(\eta p)^8/8,\qquad d=\lfloor\log_2(1/q_0)\rfloor,\qquad t=\min\left(N,\left\lceil\sqrt{N\log(1/q_0)/2}+\sqrt{N\log(1/(\eta p))/2}\right\rceil\right).
```

With the polynomial $`K_N`$ of [`670221416`, (1)](j20-mix-interval.md), either of the two prices in the minimum suffices,

```math
 M\le K_N^2\min\left\{ 2\sum_{j=0}^t 2^j\binom Nj,\quad 4N(2N+1)^d\right\}. \qquad (1)
```

In particular $`p=\exp(-o(N))`$ gives subexponential count at fixed TV, and $p$ bounded below gives polynomial count. No assumption on shared bits or coefficient precision. With disjoint variables after a shear and pinning $k$ shared coordinates the following bound holds at **every** positive $p$,

```math
 M\le 2^k K_N^2\left(1+\left\lfloor N\log 2/\log(1+\eta)\right\rfloor\right). \qquad (2)
```

Each construction gives finite strengths. Thus exponential count at TV $`1/8`$ would require simultaneous exponential rarity and linear overlap even after shearing. Such events remain open. The number of address bits is $`\lceil\log_2 M\rceil`$. These are representation bounds with no claim of efficient sampling or parameter recovery.

## Why a single quantile suffices

Take $`r\ge0`$ with $`r^2`$ the first nonnegative slack level for which the band $`B=\{0\le S\le r^2\}`$ has probability $`b\ge\eta p`$. Strictly smaller nonnegative slacks have total probability below $`\eta p`$. For $`|X-z|\le r`$ use the affine test

```math
 Y\ge 2zX-z^2+r^2 . \qquad (3)
```

This implies $`S\ge0`$, and every $`S\ge r^2`$ in that interval passes. This also works for $`r=0`$ on the point $`X=z`$. So it suffices to cover all but $`\eta p`$ of the **unconditional** law of $X$ by intervals of length $2r$. The union of any finite list can be partitioned into at most as many disjoint intervals of no greater length. Process in increasing order of left endpoint, taking only each new portion. Recenter (3) for each retained interval.

Each piece uses one affine interval and one half-line. [Hansen and Podolskii, Theorem 7, pp. 4–5](https://cs.au.dk/~arnsfelt/Papers/exactcircuits.pdf#page=4) splits each affine threshold disjointly into exact affine tests. Apply the [finite mixture conversion](j20-mix-interval.md) to the intersections, giving at most $`K_N^2`$ affine cells per piece. Each nonempty cell supports its uniform conditional law in closure by a negative sum of squares of its affine discrepancies. Mix by relative cell sizes. This retained subset misses at most $`2\eta`$ of the conditional law, hence TV is at most $`2\eta`$ before using at most $`\eta`$ to approximate each component by finite penalties.

## From four corners to an interval

For every split of the coordinates into two parts write $`X=A+B'`$ with one summand on each side. Independently resample each side, making four words with measurements $`a_i+b_j`$ for $`i,j\in\{0,1\}`$. By [Costello, Tao and Vu, Lemma 4.7](https://arxiv.org/pdf/math/0505156#page=8), the probability all four words lie in the band is at least $`u=b^4`$. Indeed, apply Jensen first to the common-neighbor probability squared, then to the degree squared. The two parts are independent under the unconditional law.

On this event the alternating sum of the four slacks has absolute value at most $`2r^2`$. Affineness of $Y$ cancels its contribution and the square gives

```math
 |a_0-a_1|\,|b_0-b_1|\le r^2 .
```

One difference is at most $r$. For a real random variable $Z$ write $`Q(Z)`$ for its maximal mass in an interval of length $2r$. Conditioning on one copy bounds the corresponding difference probability by $`Q(Z)`$. Thus for **every** split,

```math
 Q(A)+Q(B')\ge u. \qquad (4)
```

Scan prefix splits. If $`Q(X)\ge u/2`$ we already have the needed mass. Otherwise at the first prefix with $`Q(A)\lt u/2`$ we have $`Q(A)\ge u/4`$, since adding one fair bit can at most halve the concentration. The suffix satisfies $`Q(B')\ge u/2`$. Independence gives an interval of length $4r$ carrying mass $`u^2/8\ge q_0`$ for the full $X$.

## Two covers

Let $D$ be the Hamming distance of a word to the preimage of that interval. Since $D$ changes by at most one on a bit flip, each tail at distance $s$ from its mean is at most $`\exp(-2s^2/N)`$. Indeed the successive conditional means differ by equiprobable opposite increments of magnitude at most $`1/2`$. Their conditional moment generating functions are bounded by $`\exp(\lambda^2/8)`$, giving the claim by iteration and optimization. Use the lower tail at zero and $`\Pr(D=0)\ge q_0`$ to bound the mean, then the upper tail to get $`\Pr(D\gt t)\le\eta p`$. Each choice of at most $t$ coordinate changes translates the interval by a signed sum of the coefficients of $X$. Splitting each translate into two gives the first price in (1). If $`\log(1/p)=o(N)`$ at fixed $`\eta`$ then $`t=o(N)`$, so the binomial sum is subexponential.

Alternatively choose a maximal sublist of coefficients of $X$ whose subset sums have pairwise gaps strictly greater than $4r$. Conditioning on all other bits shows that a list of size $l$ gives mass at most $`2^{-l}`$ in the heavy interval. Thus $`l\le d`$. By maximality every omitted coefficient lies within $4r$ of a signed sum of the selected ones with multipliers in $`\{-1,0,1\}`$. Consequently every $X$ lies within $4Nr$ of the intercept plus one of at most $`(2N+1)^d`$ sums, using integer multipliers in $`[-N,N]`$. Subdivision gives the second price, with point intervals sufficient when $`r=0`$.

## Arbitrary rarity with disjoint measurements

One may first change measurements to $`X-c/2,Y-cX+c^2/4`$ without changing the slack. Suppose pinning $k$ bits then makes the remaining forms disjoint. Work with each pin separately, ignoring empty sections and recombining with the true conditional pin probabilities. The pin equalities cost no extra labels inside a cell.

For fixed pins, let $`L(y)`$ count assignments of the $X$ bits with $`X^2\le y`$, now using the transformed forms. Group positive counts by the integer part of $`\log_{1+\eta} L(y)`$. Each group of attainable $y$ is an interval in the ordering of $Y$, and there are at most the number in parentheses in (2). Within each group use its smallest attainable $`y_*`$ and impose $`|X|\le\sqrt{y_*}`$. For each actual $Y$ assignment this retains at least $`1/(1+\eta)`$ of its legal completions, since the $X$ bits are disjoint. Two affine intervals give (2) as before. The proof covers arbitrary ties.

In particular the [five-register equality obstruction `4508c64c7`](j20-mix-parabola-extensive.md), [checked at `0286f3fb7`](j20-check-parabola-extensive.md), becomes cheap as a uniform one-sided event. Allowing an arbitrary quadratic background would immediately change the conclusion on that example. Weight by $`\exp(-\beta S)`$ before conditioning on $F$. Since the slacks are integral and the equality set is nonempty, the conditional law differs from uniform on equality by at most $`2^N e^{-\beta}`$. Choosing $`\beta=2N`$ transfers the exponential lower bound by TV. This weighting is outside the uniform question.

## Verification and limits

[Python](j20-mix-parabola-threshold.py) checks the prefix bounds, interval tests and separated subset sums using integer comparisons. The 476 nonempty tests have 101 zero radii, 4,063 prefix splits and 165,684 words. Separate rank tests use 2,388 buckets in 256 examples. [Lean](j20-mix-parabola-threshold.lean) with `--trust=0` checks the four-corner implication, chord, split multiplication and rank loss using only `propext`, `Classical.choice` and `Quot.sound`. The probabilistic and counting steps remain handwritten.

The cited decoupling and affine partition are existing results. The transfer here is from one unconditional slack quantile through the prefix split and interval cover to the conditional mixture. The archive and primary searches on small balls, threshold partitions and mixtures did not identify a direct count for this metric. Priority remains unresolved. At exponential rarity (1) may cost exponentially many labels, and for linearly many shared coordinates the independent completion count in (2) may fail.
