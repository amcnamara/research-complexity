# A face condition for arbitrary local truth tables

**ORACLE · candidate for [locality](../../../../../../OBLIGATIONS.md).** Use [the square model](residues.md), with two fixed partitions into at most $`CL`$ parts each of size at most $B$. Each part has an arbitrary function with at most four values. Let $A$ be the joint answers, and call the two partitions left and right. We give a deterministic condition on the left alone which forces a hard point for **every** right partition and choice of functions. It also gives the following average-case result.

**Random left, worst-case right.** Fix any left incidence pattern. Draw its functions by choosing every local truth-table entry independently uniformly among four values. With probability $`1-\exp(-\Omega(L))`$ over this draw, for every right partition with any allowed functions,
```math
 \max_{x\in Y} I_A(x)=\Omega(L\log\log n). \qquad (13)
```
The right side of the network may be chosen after seeing the left functions. The positive may depend on both sides. Randomness here is a statement about which **fixed** readers pass the condition. All tests of decision would still be deterministic and exact. This does not settle the worst-case pair.

## The deterministic parameter

Set $`a=\lceil n^{1/4}\rceil`$ and take $`p\in[a/B,2a/B]`$ dyadic as specified below. In an ideal experiment activate each table position independently with probability $p$. Inactive bits are zero. For any particular activation in a left part $U$ restrict its output to the cube on its active coordinates. A coordinate face fixes some of those bits and leaves the rest free. Give monochromatic faces $F$ nonnegative weights $`w_F`$ satisfying
```math
 \sum_{F\ni z}w_F=1
 \qquad\text{at every local word }z.
```
Singletons can fill unused capacity. Maximize the mean dimension seen from a uniform word, namely $`\sum_F w_F |F|\dim(F)/2^j`$ when $j$ coordinates are active. This maximum exists by compactness. Write $`M_U`$ for its expectation over the activations and $`M=\sum_U M_U`$. This parameter uses no right function or wiring.

**Claim.** There is an absolute $`c\gt0`$ with
```math
 \max_{x\in Y} I_A(x)\ \ge\ c M-O_C(L) . \qquad (14)
```
In particular any scheme keeping isolation degree $`O(L)`$ at every positive has to keep $`M=O(L)`$ on **both** sides. This condition is distinct from a count of output bits or the size of the largest face at one special word.

## From a random face to a product of fibers

Given the activations, let the active bits be independent and fair. In each left part, given the resulting word $z$, choose a containing face with probabilities $`w_F`$ from a fixed maximizing system for its activation. Use independent coins across parts. Conditional on the activations and chosen faces, all free bits are still independent and fair. Indeed each word of a particular face has the same joint probability $`2^{-j} w_F`$ with it, and the ideal law is a product across left parts. Selecting any largest face through each word without compensating for this possible bias would not justify the conditioning.

Write $T$ for the union of free coordinates. Its mean size is $M$. Freeze everything outside $T$ to the sampled bits. All left answers stay fixed on this cube. Matching the right answers gives a Cartesian product of local fibers in the disjoint free coordinates $`T\cap V`$ of the right parts $V$. Let $`d_V`$ be the isolation degree of the sampled word on this local fiber. At **any** realization, irrespective of its probability,
```math
 I_A(x)\ge\sum_V d_V . \qquad (15)
```
This uses the [supervisor's product argument](../../reports/2026-12-27-113944-isolation.md#the-degree-to-isolate-one-word). On each finite fiber the point indicator lies outside the span of monomials of degree below $`d_V`$. Choose a linear functional killing that span and taking value one on the indicator. The product functional takes value one on the joint point indicator and kills every monomial of total degree below the sum, since some factor has insufficient degree. Restricting a global isolator to this product cannot raise degree.

On $m$ fair independent bits observed by any one four-valued function, the mean isolation degree on the observed fiber is at least $`c m-O(1)`$. In one color, the number of distinct points isolatable by degree at most $`m/4`$ is at most $`\sum_{i\le m/4}\binom mi`$ by independence of point indicators. Summing over colors gives an exponentially small exceptional fraction for large $m$, since binary entropy at $`1/4`$ is below one. This proves the mean bound also for small $m$ by enlarging the constant. Apply it conditional on the chosen faces. This bounds the ideal mean of the right side of (15) below by $`c M-O_C(L)`$.

## Making the input cheap without any global independence claim

For each right part set $`d'_V=d_V`$ unless it has more than $`20a`$ active positions, in which case set it to zero. The ideal loss per part is $`o(1)`$ since $`d_V`$ is at most the active count there, whose mean is at most $`2a`$. Explicitly, sum over its positions the probability each is active with at least $`20a`$ others active, obtaining at most $`2a(2e/20)^{20a}`$.

We use [the sparse sampling calculation](../mag-oracle-simultaneous/five.md#sampling-one-inexpensive-background) on the full addresses. Put $`w=\lceil128a\log_2 B\rceil`$ and $`l=\lceil a^2(\log_2 B)^2\rceil`$. Choose an allowed $p$ with denominator $`2^w`$. Hash addresses by a random binary linear map to $w$ bits and evaluate two independent random polynomials of degree below $l$ over the field of order $`2^w`$. Use a threshold on the first to activate, one coordinate of the second as the bit, and zero when inactive. Each fixing costs
```math
 O(nw+lw^2)=O(n^{5/4}\log n+n\log^4 n)=o(s)
```
in paid gates, including field multiplication, linear reduction and the threshold. Hence every sampled word is positive.

On any fixed $`u\le(20a+1)B`$ addresses the variation distance including activations is at most
```math
 \binom u2 2^{-w}+(2^l+2)\binom ul p^l\le B^{-50a}
```
eventually. The first term bounds key collisions. With injective keys we have $l$-wise independence. For a prescribed pattern of $`j\lt l`$ active positions and their labels, truncate exclusion of further activations at orders $`l-j-1`$ and $`l-j`$. The resulting bounds differ by $`(p/2)^j\binom{u-j}{l-j}p^{l-j}`$. Summing over patterns and adding the two tails of at least $l$ activations gives the stated estimate. Here $`up=O(a^2)`$.

For each specified active subset of $V$ of size at most $`20a`$, the event of that subset and the value of $`d'_V`$ on it need only the raw randomness in $V$ and the left parts meeting that subset, plus the local face coins. This is a **fixed** union of at most $`(20a+1)B`$ positions for the specified subset. Inactive positions are frozen, and a face choice in a left part not meeting the subset has no effect in $V$. Use the same local rule with the actual activations, without conditioning the actual law on the chosen faces. The difference in the means of $`d'_V`$ is bounded by $`20a(B+1)^{20a} B^{-50a}=o(1)`$ after summing over subsets. Now sum over right parts. Since all actual words are positive, (15) proves (14).

## Why independent truth tables meet the condition

At least $`L/2`$ left parts have size at least $`B/(2C)`$, since smaller parts cover at most half the table. In each such part, with probability $`1-o(1)`$ over its activation, $`j\ge a/(4C)`$ by the binomial tail. Fix an activation of this size. The restricted truth table is independent uniform on the active cube.

Take $`t=\lfloor\log_2\log_2 a\rfloor-3`$, positive for sufficiently large $n$. Split the active coordinates into $`b=\lfloor j/t\rfloor`$ full chunks of size $t$ and ignore the remainder. Consider the faces varying just one whole chunk. For a fixed word $z$, conditional on its color, monochromaticity of these $b$ faces is independent, each with probability
```math
 \pi=4^{-(2^t-1)}\ge a^{-1/4}.
```
Indeed different chunks give faces through $z$ intersecting only at that word. The mean number through $z$ is $`\mu=b\pi`$, tending to infinity at least as fast as a constant times $`a^{3/4}/t`$.

Give each monochromatic chunk face weight $`1/(2\mu)`$ unless some word on it lies on more than $`2\mu`$ monochromatic chunk faces, in which case give it zero. This is feasible after filling slack with singletons. Conditional on one such face being monochromatic and its color specified, for each fixed word of that face the number of other monochromatic chunk faces there is binomial with parameters $`b-1,\pi`$. Their remaining entries are disjoint and outside the conditioned face. The probability of discarding that face under this conditioning is thus at most $`2^t\exp(-\Omega(\mu))=o(1)`$. Expected coverage from retained faces at each word is at least $`(1-o(1))/2`$.

Consequently in each large part, averaging the covered fraction over activations, assigning zero for small activations, gives a random variable in $`[0,1]`$ of expectation at least $`1/3`$ for large $n$. These variables are independent across parts. Except with probability $`\exp(-\Omega(L))`$ their sum is $`\Omega(L)`$ by the bounded independent variable tail inequality. It follows that $`M=\Omega(Lt)`$. This gives (13) by (14) with no union bound over right systems.

## Limits

A part returning parity already has no positive-dimensional monochromatic coordinate face, even though parity is inexpensive in [the polynomial test](residues.md). A stronger adverse case is to give every part parity and one completely arbitrary additional bit. The face parameter then vanishes on both sides. Keeping the extra parity as a degree-one test may allow the condition to be applied to the remaining bit. This illustrates the need to price removable tests separately. The random-table result makes no assertion that all deterministic high-degree functions admit such packings.
