# Learning and sampling a collective count with expensive pairwise mixtures

Coordinator deduction, 20 December 2026. The [quadratic level theorem](j20-mix-level.md) and [independent check](j20-check-level.md) concern visible mixture size. Here we keep that lower bound and test two other resources on the same distributions. The transfer and learning argument are handwritten, pending independent review and priority checks.

## One unknown partition, three resource measurements

Fix $`d\ge2`$. The $`dn`$ labeled bits are partitioned into $n$ unknown blocks of size $d$. Write $`q=2^{-d}`$ and take $n$ through multiples of $`2^d`$. Let $`B_i`$ indicate that block $i$ is all ones and $`K=\sum_i B_i`$. Put $`c=nq`$. Consider two known model families with only the partition unknown. The first is uniform conditional on $`K=c`$. The second is strictly positive, with mass relative to uniform proportional to

```math
2^{-(K-c)^2}.
```

At $`d=2`$ this second law has fourth-order log density. In either family, for all sufficiently large sizes,

- Any approximation at fixed whole-word TV below one needs exponentially many visible pairwise components, allowing arbitrary cross edges, weights, strengths and limits. Only a single mixing label is hidden.
- The partition takes $`O_d(n\log n)`$ bits to describe. Given it, exact sampling takes expected polynomial bit work.
- Ordinary independent whole words suffice to recover the partition in polynomial time with probability at least $`1-\delta`$ from $`O_d(n^2\log(n/\delta))`$ samples. The output is the partition and direct sampler, with no requirement to output a pairwise mixture.

### Sampling

For the positive family draw $k$ with weights

```math
\binom nk(2^d-1)^{n-k}2^{n^2-(k-c)^2}.
```

These are integers of polynomial bit length. For the exact level use $`k=c`$. Choose a uniform $k$-subset of blocks to be all ones. Independently fill every other block uniformly from the remaining patterns. This gives each word the required probability by counting. Uniform bounded integers can be drawn by rejecting excess bit strings with expected fewer than two attempts.

### Why the lower bound transfers

For any fixed integer $j$, work first with the uniform law conditioned on $`K=c+j`$. The conditioning event has at least inverse polynomial probability by the binomial mode bound and the ratios of adjacent masses. Expose the first $`d-2`$ bits in each block. Leave the last two bits free in blocks with all exposed bits one, and reveal every other bit. The resulting cells are ordinary coordinate restrictions. Under the unconditioned uniform law the number $m$ of free pairs is binomial with mean $`4qn`$. Thus $`|m-4qn|\le n^{2/3}`$ with probability tending to one even after conditioning, by the exponential tail bound.

Within such a cell, the target is uniform at the exact pair count $`c+j=m/4+o(m)`$. Its divergence from uniform on the free bits is $`o(m)`$ by the binomial mass formula and Stirling's estimate. The proposal conditioned on the exposed bits still uses at most the same number of pairwise components. The [checked level theorem](j20-check-level.md) forces exponentially many for fixed positive overlap. Indeed, if global overlap stays positive, some typical cell has conditional overlap bounded below. To see this rigorously, overlap is bounded by affinity, a sum of conditional affinities weighted by geometric means of cell masses. The atypical contribution tends to zero by Cauchy–Schwarz. Conditional affinity $a$ implies conditional overlap at least $`1-\sqrt{1-a^2}`$. This argument never conditions the proposal on $K$.

For the positive family, the mass at offset $j$ is at most $`2^{-j^2}`$ because the binomial mass is largest at $c$. At fixed positive overlap, discard a fixed tail costing less than half that overlap. By subadditivity of the minimum in its first argument some fixed remaining slice has positive overlap with the original proposal along a subsequence. The slice proof excludes every subsequence of subexponential label count. This proves the claim.

### Identifying the partition

Set $`s=1/(2(1-q))`$, $`D=K-c`$, $`u=\mathbb E D`$ and $`v=\mathbb E D^2`$. In the positive family the mass ratio at $`c+j`$ relative to the center tends to $`2^{-j^2}`$ for each fixed $j$. The tail bound gives $`u=o(1)`$ by symmetry of the limit and $`v=O(1)`$. Both are zero in the exact family.

Given the indicators, one bit in block $i$ has mean $`1/2+s(B_i-q)`$. The conditional product mean of two distinct bits there is $`1/4+(3s/2)(B_i-q)`$ by counting non-full patterns. Different blocks are independent given all indicators. Thus the two population product means are

```math
\begin{aligned}
p_{\rm same}&=1/4+3su/(2n),\\[0pt]
p_{\rm diff}&=1/4+su/n+s^2\frac{v-nq(1-q)-(1-2q)u}{n(n-1)} .
\end{aligned}
```

The numerator follows by subtracting the diagonal from the square of the sum of centered indicators. Therefore $`n(p_{\rm same}-p_{\rm diff})\to s^2 q(1-q)\gt0`$. At finite size one can compute both means from the integer weights and use the nearer one, even when their order reverses. The asymptotic sample bound uses only sufficiently large $n$. Hoeffding and a union bound control every empirical pair product to within one third of the gap at the stated sample size. The inferred same-block edges then recover the cliques. On inconsistent data return an arbitrary partition.

## Checks

[Exact arithmetic](j20-collective-learning.py) tests the moment formulas across 20 sizes and orders with exhaustive word checks at 8 and 16 bits. Small sizes at $`d\ge3`$ show why a fixed ordering needs justification. [Lean](j20-collective-learning.lean) checks the diagonal subtraction and a scalar threshold implication. The probability and complexity arguments remain handwritten. This is a promised family with known count weights. General learning of unknown potentials or arbitrary backgrounds remains open.

```sh
python3.13 -B metrics/information-dec20b/j20-collective-learning.py
file="$PWD/metrics/information-dec20b/j20-collective-learning.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
