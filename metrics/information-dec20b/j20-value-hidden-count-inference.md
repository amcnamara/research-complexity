# Learning the hidden partition from weighted pair counts

**VALUE · j20-value-hidden-count · 20 December 2026 · companion to [`1779787cb`](j20-value-hidden-count.md).** With arbitrary unknown unimodal **density relative to uniform words**, full samples suffice for polynomial-time learning. More generally, a fixed bound on the number of sign changes of the density increments suffices. With one extra observed integer per sample, the true block count, we handle **all** count laws. Neither algorithm needs to know the count masses. We also give the exact ambiguity of the partition, a stable substitute for exact recovery, and bit costs for sampling and conditioning.

## Model

Let $`N=dn`$ with fixed $`d\ge2`$ and $`n\ge2`$. Under a partition of $N$ labeled bits into $n$ disjoint blocks of size $d$, let $K$ count all-one blocks and $H$ count individual ones. Take a uniform word conditional on $K$, with unknown count probabilities $`p_k`$. Write

```math
q=2^{-d},\quad b_j(k)=\binom jk q^k(1-q)^{j-k},\qquad w_k=p_k/b_n(k).
```

Thus $`w_K`$ is the pointwise density relative to uniform words. Unless specified otherwise only full words are observed, without $K$. For $`n=1`$ there is no partition decision and the count is observable. For $`d=1`$ the count is just $H$.

**The partition is uniquely determined by the population law unless**

```math
w_0=w_1=\cdots=w_{n-1}. \qquad (1)
```

In (1) all partitions give the same law, including when there is arbitrary mass on the all-one word. At full-word TV accuracy $`\epsilon`$ and confidence $`1-\delta`$, we give polynomial-time learners in two settings.

- The sequence $`w_{k+1}-w_k`$, $`0\le k\le n-2`$, has at most a fixed $s$ sign changes after removing zeros. Sample size $`O_{d,s}(n^{2s+2}\epsilon^{-2}\log(n/\delta))`$ suffices. This includes the exact level and quadratic penalty in [`7e39ab5c8`](j20-collective-learning.md), checked at [`4f1152f10`](j20-check-learning.md). That earlier known-weight result achieves a smaller sample bound on those two examples.
- The value of $K$ is supplied on every full word. There is no shape assumption. Sample size $`O_d(n^4\epsilon^{-2}\log(n/\delta))`$ suffices. This extra reading is not the ordinary Hamming count.

All results here concern approximation of the visible law. [`1779787cb`](j20-value-hidden-count.md) gives families with no shape restriction on which even linearly many bits in each fresh word have exactly uniform joint marginals, and proves one-pass and statistical query lower bounds. No polynomial running-time claim for arbitrary hidden counts follows from the algorithms below.

## A swap identity

For a pair of distinct coordinates let the statistic be the indicator of **two zeros** multiplied by $`f(H)`$. Its mean has two possible values according as the pair is in one block or in distinct blocks. Write $`D(f)`$ for the first mean minus the second. Let $`H_k`$ have the law of the number of ones with the following independent contributions.

1. One full block contributes $d$.
2. One block with two fixed zeros contributes a binomial of parameters $`d-2,1/2`$.
3. Of the other $`n-2`$ blocks, $k$ are full and the rest are independent uniform nonfull patterns.

Then

```math
D(f)=\frac q4\sum_{k=0}^{n-2} b_{n-2}(k)
   (w_{k+1}-w_k)\,\mathbb E f(H_k). \qquad (2)
```

Choose coordinates $`u,v`$ in one block and $z$ in another. In the different-block term swap $v$ and $z$ so that both terms impose $`u=v=0`$. Under uniform reference this preserves $H$ and measure. The first block cannot be full even after the swap. A count change occurs exactly when the entire block of $z$ was full. Under uniform this event together with the two zeros has probability $`q/4`$ and the count drops by one. The remaining blocks have reference count probabilities $`b_{n-2}`$, proving (2).

Let $V$ denote the sum on the right of (2) with absolute increments and $`f=1`$, including its factor $`q/4`$. Swapping any two coordinates from **different** blocks changes the whole law in TV by

```math
4(1-2q)V . \qquad (3)
```

For this unconstrained swap, the two chosen bits must differ and exactly one of the two remaining block prefixes must be all ones. The uniform probability is $`2q(1-2q)`$, and on this event the absolute density change is the indicated absolute increment for the other blocks' count. Multiplying by one half gives (3). Swaps inside a block do nothing.

If any other partition represented the law, even with different masses, some pair in one of its blocks would come from distinct original blocks. Its swap must preserve the law. By (3) this forces (1), whose converse is immediate. Moreover, **any chosen partition** with the same masses is within $`4NV`$ in TV. Map the original partition to it by at most $N$ transpositions and use TV invariance under relabeling and the triangle inequality.

## Constructing the moment tests

Write

```math
\mu=\frac{d(1/2-q)}{1-q},\qquad c=d-\mu\gt0,\qquad
a=d+(d-2)/2+(n-2)\mu .
```

The mean of $`H_k`$ is $`a+ck`$. More generally for every fixed $j$ we can compute a function $`F_j(H)`$ with

```math
\mathbb E F_j(H_k)=\binom kj,\qquad \|F_j\|_\infty=O_{d,j}(n^j). \qquad (4)
```

Let $`R(t)`$ be the generating polynomial $`\mathbb E(1+t)^J`$ for the number $J$ of ones in a uniform nonfull block. Then the generating polynomial of $`H_k`$ in this convention is

```math
(1+t)^d(1+t/2)^{d-2}
\sum_{i=0}^{n-2}\binom ki
R(t)^{n-2-i}((1+t)^d-R(t))^i .
```

Indeed expand each of the $k$ full factors as the nonfull factor plus its difference. In the coefficient of $`t^j`$, for $`j\le n-2`$, the multiplier $`a_{ji}`$ of $`\binom ki`$ vanishes for $`i\gt j`$, equals $`c^j`$ at $`i=j`$ and is $`O_{d,j}(n^{j-i})`$ otherwise. The difference factor starts at $`ct`$. For fixed degree $l$ the coefficient of $`R^{n-2-i}`$ is $`O_{d,l}(n^l)`$ by the bounded total number of ones. Use

```math
F_j(H)=c^{-j}\left(\binom Hj-\sum_{i\lt j}a_{ji}F_i(H)\right)
```

to obtain (4) by induction. All coefficients are computable by truncated polynomial products. Take $`j=0,\ldots,\min(s,n-2)`$.

Choose a polynomial $P$ whose sign matches the nonzero increments in (2). Take one factor $`2k-2l-1`$ after the last nonzero index $l$ before each sign change and use an overall sign. On integer arguments $`|P(k)|\ge1`$. Use the constant polynomial if there are no changes. The coefficient $`u_j`$ of $`\binom kj`$ is $`O_s(n^{s-j})`$, since each monomial coefficient of degree $i$ is $`O_s(n^{s-i})`$ and conversion from monomials is fixed for bounded degree. Also $`\deg P\le n-2`$. Hence

```math
V\le\left|\sum_j u_j D(F_j)\right|
\le B\max_j |D(F_j/M_j)|,\qquad B=O_{d,s}(n^s), \qquad (5)
```

where $`M_j=\max(1,\|F_j\|_\infty)`$. Compute $B$ as the maximum of $`\sum_j |u_j| M_j`$ over all choices of at most $s$ such factors, enumerating $`O_s(n^s)`$ possibilities. **The learner never uses the true signs.**

### If the block count is also observed

Here one test suffices. Use the two-zero indicator weighted by

```math
f(H,K)=\frac{a+c(K-1/2)-H}{3N}.
```

Its absolute value is at most one. In the proof of (2), swap the argument $K$ along with the weight. At fixed remaining count $k$ the numerator has mean $`c/2`$ at $`K=k+1`$ and $`-c/2`$ at $`K=k`$. Thus the new contrast is

```math
\frac q4\frac{c}{6N}\sum_{k=0}^{n-2}b_{n-2}(k)(w_{k+1}+w_k)\ge \frac{c}{6N}V .
```

Use $`B=6N/c`$ in (5). This avoids any cancellation or shape assumption. SYNTH separately considered a related centered Hamming statistic for incomplete measurements. Here the full labeled word is available.

## Learning without a known gap

In either setting estimate all the normalized weighted pair means within $`t=\epsilon/(256NB)`$, on one training batch. Hoeffding and a union bound give failure probability at most $`\delta/2`$ at the stated sample sizes, since there are at most $`(s+1)N^2`$ estimates in the first case and $`N^2`$ in the second. Within each test compare the maximum and minimum estimates.

- If any range exceeds $`6t`$, split its values at the empirical midpoint. Both true types occur. The gap exceeds $`4t`$, so the midpoint separates them exactly. The within-block graph has degree $`d-1`$ and the other graph degree $`N-d`$, strictly greater. Recover the blocks as connected components of the first graph. Use any fallback if these checks fail.
- Otherwise all contrasts are at most $`8t`$. Equations (3) and (5) give distance at most $`32NBt\le\epsilon/8`$ to any partition with the same masses. Use a fixed partition.

On an independent batch of $`O((n+\log(1/\delta))/\epsilon^2)`$ samples, estimate the count histogram **for the chosen partition**, using all subsets of the count alphabet in the concentration bound. With failure probability at most $`\delta/2`$ its TV error relative to that partition's actual count marginal is at most $`\epsilon/2`$. By contraction, this marginal differs from the true count probabilities by at most $`\epsilon/8`$. Lifting a histogram to uniform conditional levels of one partition preserves TV. The triangle inequality therefore proves whole-word TV below $`\epsilon`$. The same procedure applies even when counts are supplied, but the guarantee concerns the learned word distribution alone.

All pair updates use polynomial time by scanning the $`O(N^2)`$ pairs per sample and at most $`s+1`$ functions. For fixed $d,s$ the polynomial construction, all grid evaluations and counters have bit sizes polynomial in $n$ and in the accuracy and confidence bit lengths. Use a common denominator for the bounded-degree tests, whose rational coefficients arise from the first boundedly many coefficients of $R$ and fixed powers of $c$. The two independent batches need not be retained.

## Storage, sampling and inference once a model is supplied

A specified partition uses $`O_d(n\log n)`$ bits. Arbitrary real probabilities are not a finite input. For exact operations suppose the $`n+1`$ count masses are rationals with total description length $b$. For TV $`\rho`$ one may instead round down to multiples of $`1/M`$ and redistribute the remaining units, with $`M=\lceil(n+1)/\rho\rceil`$, giving $`O(n\log((n+1)/\rho))`$ bits and at most $`\rho`$ error. A training histogram can be stored by its integer counts and total sample size.

Unconditionally, draw the count, then a uniform subset of full blocks, and fill other blocks independently uniformly among the $`2^d-1`$ nonfull patterns. This uses $`O(n)`$ bounded-integer draws, including sequential selection at the ratio of remaining full blocks to remaining slots. A bounded uniform integer uses fewer than two trials in expectation by rejection from the smallest covering power of two. These are exact expected polynomial bit algorithms.

For any partial assignment $E$, let $`a_i`$ be one if no fixed zero appears in block $i$ and zero otherwise. With $`m_i`$ unfixed sites there are $`b_i=2^{m_i}-a_i`$ compatible nonfull patterns. Then

```math
c_k(E)=[z^k]\prod_i(b_i+a_i z),\qquad
\Pr(E)=\sum_k p_k\frac{c_k(E)}{\binom nk(2^d-1)^{n-k}} . \qquad (6)
```

This is the indicator-count specialization of the partial sum construction in [Tarlow et al., Proposition 1](https://arxiv.org/pdf/1210.4899#page=5). Each full bit assignment gives one consistent sequence of partial counts. Compute coefficients in $`O(n^2)`$ integer operations with $`O_d(n)`$ bits per coefficient. In the final sum use a common denominator of bit length $`O_d(b+n^2)`$ by multiplying all count denominators and level sizes. Thus single marginal probabilities and conditional probabilities by ratios take polynomial bit work. Detect zero-mass evidence before division.

For exact conditional sampling first draw $k$ proportional to the summands in (6). Use the suffix coefficient tables to decide if each next block is full. With $j$ remaining full blocks, the two weights are $`a_i`$ times the suffix coefficient at $`j-1`$ and $`b_i`$ times that at $j$. Fill a nonfull block uniformly under the evidence. This uses $`O(n^2)`$ coefficient storage and operations, followed by $`O(n)`$ bounded random choices, without rejecting words at the evidence probability. Producing an entire table for a large marginal still costs at least its output size.

A single sampled word answers any number of later fixed or adaptive readings by lookup, including repeats. For a learned model at TV error $`\epsilon`$ that transcript costs at most $`\epsilon`$ by contraction. This is a reuse guarantee as in [`e5b8ddc8d`](j20-value-adaptive-word.md), with no separate wire optimization here. Conditional probabilities computed from a fitted law have a different guarantee. If true evidence mass is $`p\gt\epsilon`$, the fitted law gives positive mass $q'$ there and the conditional TV is at most $`\epsilon/p`$. Indeed the absolute sum error inside the event plus $`|p-q'|`$ is at most $`2\epsilon`$. Multiply the conditional absolute sum by $p$ and insert the fitted submeasure to get the bound. For rare evidence even support can be lost. For example moving mass $`\epsilon`$ from the all-one level to count zero eliminates the all-one event if it originally had just this mass. Whole-word TV alone cannot ensure uniform conditional accuracy on such inputs.

## Reproduction and limits

[Python](j20-value-hidden-count-inference.py) checks 172 rational contrasts and swap identities including flat and single-level controls, and every coefficient of (6) on 7,290 partial assignments. [Lean](j20-value-hidden-count-inference.lean) checks the count midpoint, separated-pair threshold and conditional TV scalar step at trust zero with standard axioms. The triangular inversion, sampling and runtime bounds are by hand, with priority and independent review open.

It is the shape of the **relative density**, not necessarily the count histogram, that controls (5). An arbitrary sequence of unknown weights can have linearly many alternating increments. The companion lower bounds explain why extending by estimating more bounded expectations to ordinary precision cannot solve the unrestricted case. A general offline polynomial algorithm would need to exploit the realized full sample beyond those tests.
