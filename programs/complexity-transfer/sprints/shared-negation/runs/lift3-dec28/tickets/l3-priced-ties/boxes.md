# Discrepancy after choosing the omitted blocks

**GUARD · reuse · candidate.** Use the [matrix experiment and parameters](moments.md). Fix $`c=2^{-18}`$. At each sufficiently large order a single admissible matrix works simultaneously below. Use the same $\mu$ and $\nu$ as in [the earlier pair](../l3-counted-exteriors/slices.md), uniform on successful masks of weight $M$ and failures of weight $`M+d`$, respectively, where $`d=g-1`$, both conditioned on nullity $g$. The claim also works with either sign at any weight in the window and with any nonempty set of allowed nullities. Write $\lambda$ for the chosen conditional law and $\sigma$ for the uniform slice at that weight. Both laws refer to **one fixed matrix**.

First fix any pattern on a set $A$ of at most $`cM`$ bits, and denote laws conditioned on that pattern by primes. This set can contain the entire exterior used for a count. After this choice, take any disjoint blocks $`J_1,\ldots,J_q`$ outside $A$, each of size $b$, with

```math
     q\ge 2,\qquad qb\log_2(2q)\le cM,\qquad
     b\ge C\,8^q(g^2+\log_2 M).                                   \qquad (5)
```

Here $C$ is a sufficiently large absolute constant. A cylinder factor for $j$ is an arbitrary complex function of modulus at most one that can see **all positions except** $`J_j`$. It can also see the individual counts on every block, even $`J_j`$. In particular all positions in no block are common observations.

**Claim.** For every product $`Z=\prod_j Z_j`$ of such factors,

```math
       \left|\mathbb E_{\lambda'} Z-\mathbb E_{\sigma'} Z\right|
                  \le 2^{-\kappa b/8^q},                          \qquad (6)
```

with absolute $`\kappa\gt0`$. The same holds after specifying the counts on all the $`J_j`$ in $`[0.4b,0.6b]`$. The blocks and factors can depend on the matrix, both laws and the fixed pattern. Different products can use unrelated partitions. There is no bound on the computation inside a factor.

## One matrix for all exposures

Take a typical matrix satisfying [the earlier marginal estimate (3)](../l3-counted-exteriors/slices.md#uniformity-after-partial-assignments) at `63b00d385075cd58aa711ce6c6d967675db74e4c`. That proof permits $`2^{-16}M`$ prescribed positions and applies without change to all $g$ weights, adding just a logarithmic factor in its union bound. In particular for any pattern of the indicated length the conditional fraction of masks of the specified sign and nullity event $I$ is

```math
              p(1+\theta),\qquad |\theta|\le2^{-M/50},
              \qquad p=\mathbb E_{\rm matrix} I_T\ge2^{-80g^2}.     \qquad (7)
```

Here $T$ is any one mask at this weight. The lower bound follows by exposing an independent list of length $`|T|-j`$, requiring the remaining $j$ columns in its span and then the specified mark event. Thus even after fixing $A$ and all block counts, the normalizing factor agrees with $p$ to that relative precision by summation over patterns. As in the earlier argument, the augmented matrix has full row rank, nonzero row combinations and nonzero dependences of weight above $`M/32`$, and each column subset $D$ of rank at least $`\min(m,|D|)-P-3g-\lceil3\sqrt M\rceil`$. We impose one additional high probability property next.

Fix the pattern and the balanced block counts. Under $\sigma$ with these constraints take an independent uniform pattern $X$ on the other positions at the required residual weight. For each block draw two independent uniform patterns $`Y_j^0,Y_j^1`$ of its count, independently across blocks and of $X$. For $`e\in\{0,1\}^q`$ let $`T_e`$ be the full mask using pattern $X$ and the stated fixed bits, with block patterns $`Y_j^{e_j}`$. Put $`u=2^q`$ and

```math
       B_*=\mathbb E_{X,Y}\prod_{e\in\{0,1\}^q}
                                 (I_{T_e}-p).
```

This is a random variable of the matrix. Conditional on $X$ the average over all $Y$ is nonnegative, by keeping the two copies of the last block for the final average, a square. With probability at least $`1-q\exp(-\Omega(b))`$ over the block draws, in each block the two patterns differ in each direction on at least $`b/10`$ positions. The expected one-way difference is at least $`0.24b`$ and the hypergeometric exponential tail follows from the [sampling estimate](../l3-counted-exteriors/counts.md#counts-on-uniform-slices). On this event every pair of corners has that separation, even when the masks differ in just one block. Equations (2) and (5) imply

```math
                     \mathbb E_{\rm matrix} B_*
                                \le 2^{-\Omega(b/u^2)}.           \qquad (8)
```

A direct union bound on (8) might fail. Instead take two independent complete draws of $`X,Y`$. For their two products expose the columns of the common enabled positions outside the blocks, **all** the block columns, the prescribed ones on $A$, and the mark. Except when the outside intersection exceeds $`7M/8`$, there are at most $`7M/8+2cM+1`$ exposed columns. The outside patterns are uniform at a weight within $`2cM+g`$ of $M$ on at least $`2M-2cM`$ positions. There are at least $`2^{1.9M}`$ such patterns by the central binomial bound and consecutive ratios. Given one pattern, the exceptional intersections admit at most $`2^{1.2M}`$ others by counting exchanges of at most $`M/8+g`$ positions as in the proof of (7).

For each fixed nonexceptional pair of draws, failure of independence of the exposed columns has probability at most $`2^{7M/8+2cM+1-m}`$. Given the exposed columns the two products depend on disjoint remaining columns. On independence each conditional product mean is constant by transitivity on independent lists, even though there are many dependencies between the **masks** in a box. Since products have absolute value at most one, the absolute covariance is at most six times that failure probability. This follows by comparing the joint expectation and each of the means to their conditional values on the good event. Averaging gives variance below $`2^{-M/10}`$. Chebyshev yields absolute error $`2^{-M/40}`$ outside probability $`2^{-M/20}`$.

All pattern and block choices fit a union bound. There are at most $`\sum_{i\le cM}\binom{2M}i2^i`$ choices on $A$. Choosing the union of the blocks and labeling its elements costs at most $`\sum_{i\le cM}\binom{2M}i\,2^{cM}`$ by (5). Each sum is below $`2^{M/100}`$ eventually. Choices of thresholds for the counts, numbers of blocks and the conditioning event add $`2^{o(M)}`$, since $`q=O(\log M)`$. Thus (8) with adjusted absolute constant holds for $`B_*`$ itself simultaneously, with probability $`1-2^{-\Omega(M)}`$ over the matrix. Fix it now.

## From the box to arbitrary factors

Fix $X$ and the counts. On the product distribution of the blocks, apply Cauchy–Schwarz once per block to the correlation of $`I-p`$ with the product. In a step, average over all variables other than the current block on the outside. Its omitted factor, or the product of its copies, is bounded by one in modulus and independent of that block. Squaring the modulus and using Cauchy–Schwarz removes it and duplicates the block independently in all remaining terms, conjugating the second copy. After $q$ steps just the real centered function remains at each corner. This is the usual multiparty cylinder argument, as in [Lee and Shraibman, Lemma 13](https://arxiv.org/pdf/0712.4279#page=13), with a square also at the last step. Jensen over $X$ gives

```math
      \left|\mathbb E_{\sigma'}[(I-p)Z\mid
                    \text{block counts}]\right|^u\le B_* .
```

Divide by the conditional mean in (7), accounting also for the difference between that mean and $p$. The error before division is $`2^{-\Omega(b/u^3)}`$. Condition (5) makes $`80g^2`$ absorbable in the exponent. This proves the conditional count version of (6). To average over counts, their distributions differ by relative error at most $`2^{-M/60}`$ by (7). Atypical counts have total probability $`q\exp(-\Omega(b))`$ under either law, since the initial residual density is within $`0.01`$ of one half. This proves (6) without the count conditioning.

The comparison is with each law's **own** uniform slice. For an increasing test on the whole raw cube, the uniform bottom expectation is at most the uniform top expectation by nesting. The same direction holds after fixing a common exterior pattern. Arbitrary factors and query computations need not be increasing separately. For a conclusion on advantage one must still have the ordering of the actual final test on the unconditioned slices.

## Scope of checks

[Corners.lean](Corners.lean) proves the mark insertion identity, the rank charge given the count of constrained assignments, the product error estimate and one normalized real Cauchy step. [corners.py](corners.py) checks 4,080 inversion and truncation instances, 2,401 joint moments by direct enumeration of 32,768 toy arrays, and 32,768 comparisons against all distinct products of three two-variable sign factors. Among the moment comparisons 2,097 have strictly positive excess. In the four-corner case with no private column the exact centered product for the specified toy event is $`15279565/4294967296`$. Replacing a separated product by an exactly independent one would be invalid. The bounds (2) and (6) use the growing separation. The counting, uniform concentration, complex products and full asymptotic proof are hand arguments.
