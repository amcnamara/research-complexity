# A common deadline for bounded VC classes of prefix events

SYNTH · Decision · Conditional hand proof · [Dual patterns](Signatures.lean) · [Transition estimates](Mixing.lean) · [Finite replay](classes.py)

## Statement

Keep the [scalar hypothesis](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/rows.md#quantifiers). For a fixed valid CLOCK table $e$ on binary words, success means that some indexed path accepts between time zero and the last allowed transition inclusive. The deadline at length $r$ is $`H_0(r)=16\cdot 2^{\lceil\log_2(r+1)\rceil}`$. Count each word once. Assume one deterministic bit procedure with a common time bound $`2^{O(r+1)}`$ on unary $r$ and a table description. For each fixed table its errors on fractions at most $`1/3`$ or at least $`2/3`$ have upper natural density zero. No rate is given. Either reply is legal in the gap.

For dyadic $N$ put $`I_N=[N,2N)\cap\mathbb Z`$ and use uniform probability $`\mu`$ on $`U=\{0,1\}^{2N}`$. Let $`A_r`$ be the set of words in $U$ whose prefix of length $r$ succeeds. Thus $`p_r=\mu(A_r)`$ is the original fraction and all deadlines in the block equal $32N$. A family has VC dimension at most $d$ if no $`d+1`$ points realize every subset as a trace of the family.

**Answer.** Yes. One deterministic procedure in common time $`2^{O(r+1)}`$ eventually answers every promised bit on every such block with at most a fixed number of exceptions and all other $`A_r`$ of measure at most half and VC dimension bounded by a fixed constant. Neither bound, the sets, the sample size nor the exceptional list is supplied. The good blocks can be arbitrarily sparse.

In fact there is one estimator $`v_r\in[0,1]`$ with

```math
\max_{r\in I_N}\big|(v_r-1/2)_+-(p_r-1/2)_+\big|\longrightarrow 0
\qquad (1)
```

along all blocks meeting the following condition, for any fixed nonnegative integer $d$, integer $`a\ge1`$ and finite $C$. There exist sets $`B_r\subseteq U`$ with

```math
\mu(B_r)\le1/2,\qquad
\mathop{\mathrm{VC}}\nolimits(\{B_r:r\in I_N\})\le d,\qquad
\sum_{r\in I_N}\mu(A_r\setminus B_r)^a\le C.
\qquad (2)
```

They can be arbitrary sets on $U$, need not be prefix events and have no algorithmic requirement. For the assignment take $`B_r=A_r`$ at ordinary lengths and the empty set at exceptional lengths. Adding the empty set increases VC dimension by at most one. Indeed a newly shattered nonempty set has all nonempty traces from the original class, so deleting one point leaves a shattered set if there were at least two points. The last sum costs at most the number of exceptions. To read the bit compare $`v_r`$ with $`7/12`$. This also covers high fractions exactly $`2/3`$ and low fractions exactly $`1/3`$. No recovery of all fractions below half is claimed.

## Why a single sample controls a class

### Count the possible answers to all membership questions

The signature of $x$ is $`\sigma(x)=\{r:x\in B_r\}`$. If the signatures shatter $`2^{d+1}`$ indices, label those indices by subsets of $`d+1`$ points. For each point choose an input whose signature on these indices is exactly the labels containing that point. The singleton labels distinguish the chosen inputs, and the indices realize every trace on them. This contradicts the bound on the original class. The resulting dual bound is [Assouad, Proposition 2.12](https://www.numdam.org/item/10.5802/aif.938.pdf#page=15). Repetitions among the $`B_r`$ cause no problem.

By Sauer–Shelah the number $R$ of signatures thus satisfies

```math
D=2^{d+1}-1,\qquad
R\le\sum_{j=0}^{D}\binom Nj=O_d(N^D).
\qquad (3)
```

[Signatures.lean](Signatures.lean) proves the transposition argument and dimension bound and applies the pinned library's trace count. The signatures are analytical objects only. No machine computes one.

### Transfer the entire signature sequence

Use $k$ sampled words with a fixed positive integer $p$ increments between two successive observations. Both integers are parameters of a fixed test. Start with a uniform $2N$-bit word. For each of the $`(k-1)p`$ increments use the [short walk construction](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/powers.md#short-increments-with-small-parity-bias). Specifically take $B$ the least power of two at least $`4(1+(k-1)p)`$, $`l=2N/B`$ and $`H=l/B`$. Skip finitely many small blocks where $`2N\lt B^2`$. Copy $B$ windows of length $l$ from a fresh uniform $2l$-bit string, starting at $jh$ for $`0\le j\lt B`$ and a fresh uniform stride $`0\le h\lt H`$. Add the resulting increment by exclusive-or. Total seed length is at most

```math
2N+(k-1)p(2l+\log_2 H)\le2N+3(k-1)pl\le4N.
\qquad (4)
```

Let $P$ be the one-increment transition on functions with the uniform squared-mean norm, and $`\Pi`$ uniform averaging. For a nonzero parity, represent its chunks by polynomials $`P_j(X)`$ over the binary field. A stride can give nonzero bias only if $`X^h`$ is a root of the nonzero polynomial $`\sum_jP_j(X)T^j`$ over the integral domain of polynomials in $X$. There are at most $`B-1`$ such strides. Diagonalizing on parity signs gives

```math
\|P-\Pi\|_{2\to2}\le\lambda=(B-1)/H,\qquad
\|P^p-\Pi\|_{2\to2}\le\lambda^p .
```

Here $`\lambda=O_{k,p}(1/N)`$, and every observation is uniform. The power bound follows since $P$ preserves the uniform measure and constants.

For **any** partition into $R$ signature cells, the total variation distance from the joint law of $k$ independent signatures is at most

```math
\frac{k-1}{2}\lambda^p\sqrt{R-1}.
\qquad (5)
```

Replace the observed transitions $`P^p`$ by $`\Pi`$ in order **from last to first**. At the changed transition the later labels are already independent, and the full state $x$ just before the change is uniform. Keeping the whole prefix including that state can only increase the comparison of output laws. For a cell $`S_i`$ let $`u_i=\mu(S_i)`$. The one-change cost is bounded by

```math
\begin{aligned}
\frac12\sum_i \mathbb E_x |P^p{\bf1}_{S_i}(x)-u_i|
&\le \frac12\lambda^p\sum_i\sqrt{u_i(1-u_i)}\\[0pt]
&\le \frac12\lambda^p\sqrt{R(1-\sum_i u_i^2)}
\le\frac12\lambda^p\sqrt{R-1}.
\end{aligned}
```

The first step uses contraction on the centered indicator, then Cauchy–Schwarz. The last uses $`\sum_i u_i=1`$. Summing proves (5). The conditional law of the next word given a prefix need not be close to uniform on words. The estimate prices only the observed labels.

Take $`p=2^d`$ in the proof. Then $`D/2-p=-1/2`$, and (5) is $`O_{d,k}(N^{-1/2})`$. This transfers even a failure **chosen after seeing the sample**. For a single set, the same argument with two cells and any fixed $`p\ge1`$ costs $`O_{k,p}(N^{-p})`$, uniformly over all sets and all blocks. We will need this last estimate even for unsuccessful test parameters.

### Independent comparison

For $k$ independent samples write $`\widehat\mu(B)`$ for the empirical fraction. For any fixed $`\gamma\gt 0`$ and $`k\gamma^2\ge2`$,

```math
\Pr\big\{\exists r:\widehat\mu(B_r)\gt \mu(B_r)+\gamma\big\}
\le 4\left(\sum_{j=0}^{d}\binom{2k}j\right)\exp(-k\gamma^2/8).
\qquad (6)
```

For completeness, choose a witness of failure in the first sample. Conditional on it, an independent second sample is within $`\gamma/2`$ of the witness mean with probability at least half by variance. This gives the factor two for replacing the mean by the second sample at threshold $`\gamma/2`$. Independent swaps inside the $k$ pairs preserve the law of these independent samples. For each pooled trace the resulting difference is a sum of independent signs with coefficients of magnitude at most $`1/k`$. Its two-sided tail is at most $`2\exp(-k\gamma^2/8)`$ by the exponential moment bound $`\cosh t\le\exp(t^2/2)`$. Count traces by Sauer–Shelah on the pooled positions and take a union bound. This uses the [independent sampling calculation](https://github.com/amcnamara/research-complexity/blob/cfbd6972021043e6a464438cd660bbf5291f9e42/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-growing-labels/sampling.md#a-sampling-fact). It is applied **before** transferring the event by (5). We never swap the dependent walk observations.

## From a uniform sample to every promised position

Choose a fixed rational $`1/2\lt \theta\lt 1`$ and a cap $`b\ge1`$. Select $r$ when at least $`\lceil k\theta\rceil`$ of the common $k$ words succeed on their prefixes of length $r$. Denote the list by $S$, and define

```math
T=\Pr(|S|\gt b),\quad
w_r=\Pr(r\in S,\ |S|\le b),\quad
f_{k,\theta}(u)=\Pr(\mathop{\mathrm{Bin}}\nolimits(k,u)\ge\lceil k\theta\rceil).
```

**Universal calibration.** The two-cell form of (5) gives on every block

```math
w_r-o(1)\le f_{k,\theta}(p_r)\le w_r+T+o(1).
\qquad (7)
```

This holds uniformly in $r$ for every fixed test, with no assumption on the class. It permits a common choice among tests.

**Overflow.** In the exact assignment take $b$ at least the number of exceptions, or one if there are none. Under (5) and (6) the chance of even one ordinary selection can be made arbitrarily small in the large-block limit. Take $p$ adequate for the ordinary dimension and $k$ large at fixed $`\theta`$.

For (2), put $`\gamma=(\theta-1/2)/2`$ and $`E_r=A_r\setminus B_r`$. Outside the failure event of (6) any selection requires $`\widehat\mu(E_r)\ge\gamma`$. Choose $k$ large enough that $`k\gamma\ge a`$. The probability of at least $a$ hits on $`E_r`$ is bounded by

```math
\binom{k}a\mu(E_r)^a+O_{k,p}(N^{-p})
```

by the two-cell law and the independent union bound. Thus the expected number of lengths with at least $a$ residual hits is at most $`\binom{k}a C+O_{k,p}(1)`$. For fixed $`k,p`$ take a sufficiently large fixed $b$ and apply Markov's inequality. In particular at each fixed threshold we can make $`T\le1/4`$ eventually by choosing $p$, then $k$, then $b$. This uses no bound on the number of selections **on** a failed class sample. The order of choices is in the proof and consumes no error modulus.

**Extremes and gap.** A full length is always selected and an empty length never is. For $`p_r\ge2/3`$ versus $`p_r\le1/3`$ take $`\theta=7/12`$. At $`k\ge576`$ the independent error on either side is at most $`36/k\le1/16`$ by variance. Thus at a test with $`T\le1/4`$ the retained weight of a high coordinate is at least $`11/16-o(1)`$, while a low one has at most $`1/16+o(1)`$. Multiple exceptions are ranked on the same seed. The estimate below implements selection without being told which test has this margin.

### Positive evidence and delivery through one deadline

For each candidate the threshold has a positive certificate. Guess $`\lceil k\theta\rceil`$ distinct positions and a successful legal path at each through the inclusive $32N$ deadline. Equal words in distinct positions count at those positions. No rejection witness, background membership, partition construction or access to the exceptional list is used.

Measure every $`w_r`$ and $T$ as in the [signed row procedure](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/rows.md#realizing-a-row-by-legal-gap-inputs). The following details specify the unweighted version needed here.

1. Use $`m=8N+t`$ for $`0\le t\lt N`$, the first $4N$ bits for the shared walk and ignore padding. For $`1\le j\le l\le b`$ and a sign, ask for an increasing tuple of $l$ selected lengths, with that sign of $`(-1)^{\langle t,r-N\rangle}`$ at the length $r$ of rank $j$. The inner product uses binary labels modulo two.
2. Subtract the fraction requiring the very same qualified tuple condition **and one more distinct selected length outside the tuple**. Every qualified tuple extends at a larger list size. At size $l$ there is just one increasing tuple. Take positive sign minus negative sign and sum over ranks and sizes. The resulting row is the Walsh transform of $w$. A separate test for $`b+1`$ distinct successes measures $T$. All certificates for a tuple refer to the identical external word. Each compiled fraction counts that word once.
3. Estimate each fixed raw fraction with [the sliding grids](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/rows.md#from-sparse-bit-errors-to-mean-error-for-a-fraction). For each fixed grid $`q\ge2`$ and threshold, the pairwise independent sampler uses $`2q^2`$ words at $`L=2m+2q^2-1`$. Its threshold is promised outside distance $`1/q`$ of its center. Use $`2q^2\le m+1`$ so $`L\le3m\lt 27N`$. Distinct rows have distinct $L$ for the fixed table. For each fixed grid prefix, promised errors pull back to $`o(N)`$ positions by upper density zero. Intersect the reported intervals, stopping before a conflict or compilation failure. Once a correct prefix through $q$ confines the answer to an interval of width $`3/q`$ containing truth, later replies cannot move it outside. Thus each fixed raw fraction has mean absolute error $`o(1)`$ over these $N$ rows.
4. Fixed finite signed sums preserve vanishing mean error. Invert by the transpose sign matrix divided by $N$, using orthogonality by pairing binary labels. Every coordinate error is at most the mean absolute row error. Average the repeated overflow rows. Clip to $`[0,1]`$ to obtain $`\widetilde w_r,\widetilde T`$. No fresh data word is needed because (7) uses only unweighted ranks. The previous weighted variant, if included, still uses independent qualification.

### A common fit

For test $`i=(k,p,\theta,b)`$ charge at $`v\in[0,1]`$ the distance of $`f_{k,\theta}(v)`$ to the interval

```math
[\widetilde w_r,\ \widetilde w_r+\widetilde T].
\qquad (8)
```

Each loss is at most one. At the nearest grid rounding of $`p_r`$ on $`\{0,1/N,\ldots,1\}`$ every fixed test has vanishing loss uniformly by (7) and the Lipschitz constant $k$ of the binomial tail, from coupling the individual draws.

Enumerate the tests by positive integer indices, give index $i$ weight $`2^{-i}`$ and include the first $N$ subject to the construction caps below. At each coordinate minimize the weighted sum on that grid with fixed tie breaking. Omitted tests have zero cost. The rounded truth has uniformly vanishing cost by considering any fixed prefix and bounding the rest by a geometric tail. Hence every fixed loss is uniformly $`o(1)`$ at the optimizer $`v_r`$. These are also admissible additional local losses in the [earlier common fit](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/rows.md#recovering-all-coordinates-and-sharing-one-estimator) if its other guarantees are wanted.

To prove (1), fix $`\varepsilon\gt 0`$. If the two positive excesses differ by at least $`\varepsilon`$, a threshold in a fixed finite rational mesh inside $`(1/2,1)`$ separates the larger and smaller fractions with margins at least $`\varepsilon/4`$. This follows by using the midpoint between the larger value and the maximum of the smaller and half, with mesh spacing less than $`\varepsilon/4`$. For each such threshold choose the fixed parameters above with $`T\le1/4`$ eventually and $k$ large enough for the independent binomial error at margin $`\varepsilon/4`$ to be at most $`1/16`$. One binomial tail is then at least $`15/16`$ and the other at most $`1/16`$. Both must be within $`o(1)`$ of (8), of width at most $`1/4+o(1)`$. This is impossible for large blocks, proving the claim. The mesh and $`\varepsilon`$ are not inputs.

## Uniform cost

All counts used by a fixed compiled test are constants. A branch guesses only finitely many candidates, converts offsets to unary by doubling, checks ordering and signs, and generates the common walk by sequential scans. Computing the dyadic block uses geometric halving. The stride and offsets have linear total tally cost for fixed parameters. Window copying, exclusive-or, prefix and blank preparation and clocked path simulations cost $`O(N)`$ transitions including the initial state and the last tick. Use fixed cutoffs with rejection on malformed computations or ineligible lengths. There is a computable raw bound $`K(m+1)`$ depending on the fixed descriptions. For success at tick $s$, [paid grouping](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one-deadline.md#exact-comparison-of-deadlines) with $`u=\lceil s/K\rceil`$ bills $`\max(8(m+1)+8u,16u)\le16(m+1)\le H_0(m)=256N`$. Grid tables have their own paid normalization.

Use unary length before the description and cap reading the latter at $`r+1`$ bits plus terminator with default output on failure. Use an effective enumeration covering every fixed tuple. Cap each explicit list of row descriptions and instructions at $N$ steps of production, including tags, and each grid compilation at $`m+1`$ steps. Bound integer parameters, rational numerator and denominator, walk dimensions and all expanded repetitions by $N$ for the outer computation. Omit overlarge tests and stop a grid refinement on failed construction. Every fixed valid choice and fixed source eventually fit. Compute binomial tails on the grid by exact integer powers and sums with denominator $`N^k`$. Row reports, Walsh inverses, distances, weights and comparisons use polynomially many bits and polynomial work under these caps. There are polynomially many scalar calls, all below $27N$ with a single exponent. The total time including construction and readout is $`2^{O(r+1)}`$ independently of the class and source.

In particular, the potentially large powering parameter and sample count affect the finite test code and the onset of its usefulness. They do not multiply the input length in any scalar call.
