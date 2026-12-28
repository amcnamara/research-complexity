# Recovering many length statistics from one gap bit per length

SYNTH · [Decision](../../../../../../OBLIGATIONS.md) · [Finite checks](rows.py) · [Inversion and subtraction in Lean](Rows.lean)

**Conditional result.** One deterministic procedure with a common exponential bound can protect any length that appears with positive constant probability in a bounded list of outputs of a fixed linear-time test. The test can be nondeterministic and can have larger lists on other seeds. It also retains vanishing mean error. This statement allows unpromised neighbours. A vanishing selection probability is a genuine problem for this argument.

## Quantifiers

Use [CLOCK's one-sided finite multitape tables](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language) and [the single deadline](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one-deadline.md#statements). On length $r$ put

```math
H_0(r)=16\cdot 2^{\lceil\log_2(r+1)\rceil},\qquad
p_r=p_e(r)=2^{-r}\#\{w\in\{0,1\}^r:\text{some path of }e
\text{ accepts by }H_0(r)\}.
```

Include time zero and the last tick. Count each word once. The hypothesis is **one** deterministic bit procedure on unary $r$ and a description $e$, with one time bound $`2^{C(r+1)}`$. For each fixed valid $e$, the set of lengths where it says one at $`p_r\le1/3`$ or zero at $`p_r\ge2/3`$ has upper natural density zero. There is no promise on the other lengths and no rate. The error set thus has $`o(N)`$ points in $`[0,cN]`$ for every fixed $c$. The converse follows already from $`o(N)`$ errors in each dyadic block by summing a geometric series and including the full last block.

Write $`I_N=[N,2N)\cap\mathbb Z`$ with $N$ a positive power of two. In a block every original deadline is exactly $32N$. A selection test is a fixed nondeterministic relation on a uniform $4N$-bit word $x$ and a candidate $`r\in I_N`$ with an explicit clock of $BN$ joint transitions for a fixed positive integer $B$. Give it $x$ and unary $`N,r`$ on separate tapes. Shorter seeds can ignore suffixes. The relation specifies a set $`S(x)`$ by existence of a legal accepting path for each candidate. It can ignore $x$ entirely. Ambiguous paths leave the set unchanged. For fixed $`1\le j\le b`$ let

```math
w_r=\Pr_x\{|S(x)|=b,\ \text{the }j\text{th smallest member is }r\}.
```

Under the hypothesis there is **one** deterministic estimator $`v_r(e)\in[0,1]`$ in time $`2^{O(r+1)}`$ whose exponent is independent of all tables and parameters. For every fixed $e$ it satisfies the following simultaneously.

1. For each fixed deterministic linear-time map $`f_N:[0,N)\to I_N`$ given $`N,t`$ in unary, including $`f_N(t)=N+t`$,
   $`N^{-1}\sum_{t=0}^{N-1}|v_{f_N(t)}-p_{f_N(t)}|\to0`$. A fixed clock and in-range check with fallback $N$ suffice to enumerate such maps.
2. For each fixed selection test and ranks $`b,j`$,
   $`\max_{r\in I_N}w_r|v_r-p_r|\to0`$.

Consequently if $`\Pr(r\in S(x),\,|S(x)|\le b)\ge\delta`$ with fixed $`b,\delta\gt0`$, the error tends to zero uniformly on those lengths. At least one of $`b(b+1)/2`$ rank events has mass at least $`2\delta/(b(b+1))`$. The selection test, rank and threshold are **not** inputs to the estimator. For instance, a deterministic or nondeterministic linear-time predicate with at most a fixed number of selected lengths per block gets eventual gap accuracy on all selected lengths. If it selects just one, the length need not be known beforehand. Comparing with $`1/2`$ gives the promised bit once the error is below $`1/6`$.

## From sparse bit errors to mean error for a fraction

Apply the [sliding-window construction](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one-deadline.md#recovering-accuracy-from-the-gap-bit) with external length $m$. For each fixed grid $`q\ge2`$ and $`1\le i\lt q`$, use $`M=2q^2`$ pairwise independent samples from $`L=2m+M-1`$ bits. A fixed table tests existence of accepting paths for at least $`iM/q`$ distinct sample indices. The words may coincide. The table includes the inclusive original deadline. Outside a band of width $`1/q`$ on each side of $`i/q`$, Chebyshev gives the required low or high promise for the new table with failure probability at most $`1/8`$ in the sampling experiment. All probabilities concern the entire population of words.

For any fixed final grid $Q$, each map $`m\mapsto L`$ is injective with $`L=O_Q(m+1)`$. The union of the pulled-back promised error sets for the finitely many grids through $Q$ has $`o(N)`$ elements at $`m\le 10N`$. On every other sufficiently large $m$, the grid with highest positive index $d$ (zero by default) gives an interval $`[\max(0,d-1),\min(q,d+2)]/q`$ containing the true fraction. This uses only the replies at $d$ and $`d+1`$ when present.

Try grids in order with $`2q^2\le m+1`$. Intersect the intervals, starting from $`[0,1]`$. Stop **before** an empty intersection or failed compilation. Return the left endpoint. For fixed $Q$, all tables through $Q$ eventually compile within the cap $`m+1`$ per compilation. Later grids cannot leave the last valid interval. Thus the error is bounded by $`3/Q`$ except on $`o(N)`$ positions and a finite initial segment, where it is at most one. Let $Q$ grow only in the proof. We get a fraction estimate with mean absolute error tending to zero on every block of $N$ distinct query lengths below $10N$. All calls have $`L\le3m`$. This argument preserves the unknown rate and the common exponent.

## Realizing a row by legal gap inputs

Encode row $`0\le t\lt N`$ at length $`m=8N+t`$. The largest power of two at most $m$ is $8N$. The table recovers $`N,t`$ from the input length by doubling unary tallies and taking the remainder. Use the first $4N$ bits for $x$, the next $2N$ as independent data $y$, and ignore the rest. For $`r=N+i`$ use the sign
$`h_{ti}=(-1)^{\langle t,i\rangle}`$ from the binary inner product modulo two on $`\log_2 N`$ bits. For either sign and each of two modes perform the following test.

1. Guess an increasing $b$-tuple of distinct members of $`I_N`$. Verify membership in $`S(x)`$ for all of them with the **same** $x$. Let $r$ be the member at rank $j$ and require its specified sign. In the weighted mode also require a path of $e$ accepting the first $r$ bits of $y$ through tick $32N$ inclusive.
2. For a second table keep the entire first test and additionally require another member of $`S(x)`$ distinct from the guessed tuple. Use the same seed and the same qualified tuple. Subtract the fraction for this second table from that for the first.

If there are more than $b$ members, every qualifying tuple has an extra member available. If there are fewer, no tuple qualifies. At exactly $b$ the tuple is unique. Thus subtraction leaves precisely the qualified event at cardinality $b$. Subtracting the **unqualified** overflow event would give negative mass on seeds with many members and no qualified tuple. Neither test asks for an absent path.

Subtract the negative-sign result from the positive-sign result. In the two modes the signed rows are exactly

```math
A_t=\sum_{i=0}^{N-1}h_{ti}w_{N+i},\qquad
D_t=\sum_{i=0}^{N-1}h_{ti}w_{N+i}p_{N+i}.
```

The same selected word length governs the sign and the data test. Independence of $x$ and $y$ gives the product, with no condition on any other fraction. Fixedly many mean errors add by the triangle inequality. A further table ignoring $t$ tests $`|S(x)|\ge b+1`$ by guessing a distinct tuple. Averaging its fraction estimates over the block gives $`\tau_b=\Pr(|S(x)|\gt b)`$ to $`o(1)`$ absolute error.

For a deterministic map $`f_N`$, a simpler row just computes $`r=f_N(t)`$ and tests the prefix of $y$ at this $r$. This produces mean-accurate estimates of $`p_{f_N(t)}`$ as a function of $t$.

**Linear time of each fixed table.** All constant parameters, including the source description, are built into the row table. Length recovery uses geometric scans, comparing a doubling tally to the input only up to the shorter length and one extra position before resetting. Copy and bound each unary guess by $2N$. Convert unary offsets to binary by successive halving on alternating tapes with resets of geometrically decreasing lengths. The inner product needs only a scan of the resulting digits. All tests, copies, comparisons and independent simulations use a fixed number of tapes and linear time. Use explicit tally counters and check acceptance before any step and just after the last step. No extra acceptance tick is counted in the source simulation.

These routines have an effective joint bound $`K(m+1)`$ for a fixed integer $K$. They can take more than the external deadline in this raw form. Apply [the paid group construction](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one-deadline.md#exact-comparison-of-deadlines) of group size $K$, with $`u=\lceil s/K\rceil`$ for a raw success at tick $s$. It charges $`\max(8(m+1)+8u,16u)`$, which is at most $`H_0(m)=256N`$ exactly for $`s\le16NK`$. As $`m+1\le9N`$, this includes every legal raw success. The transformation neither creates new successful words nor relies on a multiplicity convention. Only a finite list of fixed tables is needed for any fixed selection test and rank. The common-exponent accounting below also charges construction.

## Recovering all coordinates and sharing one estimator

For distinct columns, flipping a bit where the indices differ pairs opposite products. For equal columns all products are one. Orthogonality gives for any signed row vector $A$ as above and reports $`\widehat A`$,

```math
\max_{0\le i\lt N}\left|\frac1N\sum_t h_{ti}\widehat A_t-w_{N+i}\right|
\le \frac1N\sum_t|\widehat A_t-A_t|.
```

Indeed invert the exact rows and apply the triangle inequality to the difference. The same proof holds for $D$. Clip both inverse estimates to $`[0,1]`$. Denote them $`a_r,d_r`$. Uniformly on the block they approximate $`w_r,w_r p_r`$ respectively to $`o(1)`$ for each fixed test. [Rows.lean](Rows.lean) checks the finite estimate in unnormalized form from the sign and flip properties.

A choice of one favourite test might lose accuracy on the others. Here is a common deterministic fitting rule. Enumerate the fixed tests by positive integers $s$, with weight $`2^{-s}`$. Include the identity map. Compute a candidate vector $v$ on the grid $`\{0,1/N,\ldots,1\}`$. Each test contributes one of the following bounded losses.

* A map contributes a mean of absolute differences between $`v_{f_N(t)}`$ and its row reports. Such a loss is a sum of costs each depending on one coordinate only.
* A rank contributes local losses $`L_{s,r}(v_r)=|a_r v_r-d_r|`$.
* One may also include any specified additional family of local losses in $`[0,1]`$ with the same uniform computation bounds below, provided each fixed loss tends to zero uniformly on the grid rounding of the true vector. Only the explicitly constructed tests are needed.

Minimize the sum of the weighted map losses **plus**

```math
\max_{r\in I_N}\sum_{s\ \mathrm{local}}2^{-s} L_{s,r}(v_r).
```

Use only the first $N$ tests and omit any that fail the construction limits. Each fixed test is eventually present for fixed $e$. The grid rounding of the truth has objective $`o(1)`$. For any finite initial list this follows from the mean and uniform estimates, and the remaining total weight can be made arbitrarily small. Therefore the minimum tends to zero. Every fixed map loss and every fixed maximum local loss tends to zero separately. For the rank losses use

```math
w_r|v_r-p_r|\le |w_r-a_r|+|a_rv_r-d_r|+|d_r-w_rp_r|.
```

This proves both assertions without choosing an error rate. The argument remains valid for any of the stated additional losses.

**Cost of fitting.** Compute the local sum and the accumulated map costs for every coordinate and grid value. For a proposed upper bound on the maximum local sum, each coordinate can minimize its own map costs subject to that bound. Skip an infeasible bound. Try the at most $`N(N+1)`$ values of the local sum that occur in these tables, including zero if all local terms were omitted. An optimum uses one of them as its maximum, so comparing the resulting objectives finds an optimum. Use fixed tie breaking. This avoids enumeration of all grid vectors.

Use unary lengths before the table with a separator. Cap raw input access at $`r+1`$ bits of description plus a terminator. Use an effective enumeration of finite codes including clocks, ranks and fixed integers. For example read the bits after the leading one in the index, parse self-delimited fields and ignore invalid codes. For a test, cap the production of the entire list of normalized descriptions and auxiliary instructions at $N$ steps, independently of the later runs. The list for a fixed test and fixed $e$ is constant. Simulate each deterministic map for its stated time, imposing a polynomial cutoff in $N$ on universal simulation overhead, with an exponent sufficient for a direct fixed-table scan on unary inputs. A fixed linear map fits eventually. Do not simulate the nondeterministic relations to construct the fit. Their role is in the fixed tables passed to the assumed procedure.

If a program or test expansion would overrun the uniform polynomial limits for outer bookkeeping, omit that test. Use explicit list output, charging every index rather than storing compressed repetition counts. There are polynomially many rows, grids and indices. The largest bit query length is at most $`3(9N-1)`$, with the common time bound on every call. The displayed estimates use rational endpoints, sums, comparisons, clipping and dyadic weights with polynomially many bits, even using products of denominators. All fixed costs of compilation are eventually covered without advice. Exact grid optimization and binary output therefore take $`2^{O(r+1)}`$ total time with one exponent. Every length in the block can recompute the same vector.

## The lost information

An atom of mass $`1/N`$ changes every signed row by just $`1/N`$ when its weighted contribution changes from zero to its full mass. Mean error tending to zero allows that entire coordinate to disappear. In contrast, the [previous batch argument](https://github.com/amcnamara/research-complexity/blob/7bab8248a75eec6fa570acd0faa061a928bbfdcc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-density/density.md#from-one-horizon-to-a-whole-vector) paid enough precision that a single wrong coordinate at a good horizon violated its hypothesis. Here one honest scalar bit answers only the test at its own length. The theorem gives no eventual guarantee on every coordinate of an unrestricted table.
