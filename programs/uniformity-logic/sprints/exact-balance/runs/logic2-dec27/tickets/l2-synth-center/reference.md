# Recovering a deviation using shared reference lengths

SYNTH · Decision · Conditional hand proof · [Scalar inequalities](Filter.lean) · [Finite controls](reference.py)

## Scope

Keep [the scalar hypothesis](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/rows.md#quantifiers). A fixed valid table $e$ accepts a word if some indexed path accepts by the inclusive deadline

```math
H_0(r)=16\cdot 2^{\lceil\log_2(r+1)\rceil}.
```

Count each binary word once, including acceptance at time zero or on the final tick. Let $`p_r`$ be this fraction at length $r$. Assume one deterministic bit procedure on unary $r$ and a description $e$ with a common $`2^{O(r+1)}`$ time bound. For each fixed $e$, mistakes on $`p_r\le 1/3`$ or $`p_r\ge 2/3`$ have upper natural density zero. No rate is supplied. Replies in the gap are arbitrary.

Write $`I_N=[N,2N)\cap\mathbb Z`$ for dyadic $N$, $`\delta_r=p_r-1/2`$ and $`z(v)=(v-1/2)_+/2`$. Use the following centered hypothesis on a block, with fixed positive integer $a$ and fixed finite $C$.

```math
\sum_{r\in I_N}|\delta_r|^a\le C. \qquad (1)
```

**Result.** There is one deterministic estimator $`v_r`$ retaining the [previous guarantees](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/powers.md) in common time $`2^{O(r+1)}`$. Along all blocks satisfying (1) and the shared structure below with fixed parameters it also has

```math
\max_{r\in I_N}|z(v_r)-z(p_r)|\longrightarrow 0. \qquad (2)
```

Comparing $`v_r`$ with $`7/12`$ therefore decides **every promised bit** in those blocks eventually. This works also for an isolated low value among half fractions. If all $`p_r\ge 1/2`$, clipping $`v_r`$ from below at $`1/2`$ gives full fraction recovery there. Alternatively, with a second valid table for the complement meeting the same structural hypotheses, combine the two estimates as $`1/2+2z(v_r)-2z(v'_r)`$ and clip. Nothing provides such a complement automatically. The result leaves open full fraction recovery on the low side in general and the promised bit from (1) alone.

## Shared structure and examples

A fixed deterministic transducer with an explicit linear clock takes unary $`N,r`$ and a uniform $2N$-bit string $x$. It outputs a batch of $k$ words of length $r$ and an integer quota $`c_r(x)\in[0,k]`$, with $k$ a fixed power of two. Require that a uniformly chosen position has a uniform word and $`\mathbb E c_r=k/2`$ for every $r$ in the block. Let $`Z_r(x)`$ count successful positions, with a repeated word counted at each of its positions. Each position contributes a bit regardless of path count. Thus

```math
u_r(x)=\frac{Z_r(x)-c_r(x)}{k}\in[-1,1],\qquad
\mathbb E u_r=\delta_r.
```

Allow at most $D$ arbitrary exceptional lengths. Partition the others into $`J\ge1`$ groups each of size at least $`\eta N`$, for fixed $`D,J,\eta\gt 0`$ (also allow $`D=0`$). In group $g$ assume there is a mean-zero function $`U_g`$ of the **same seed** such that each $`u_r`$ lies pointwise above or pointwise below $`U_g`$, allowing equality. Direction can vary by length. Consequently $`\mathbb E|u_r-U_g|=|\delta_r|`$. This last identity suffices. The groups, exceptions and functions can change with the block. The estimator is given none of them and takes no structural parameters as input.

* For a decidable baseline of size half with a fixed linear membership test, take $`k=1`$, use the prefix of length $r$ of $x$, let the quota be its baseline bit and take $`U=0`$. Containment in either direction suffices. In the contained case alone there is a shorter proof. Compile a residual test that rejects a baseline word, then runs $e$ on the saved word up to $`32N=H_0(r)`$ inclusive. The fixed deterministic pretest, copies, clock and path simulation take a known linear time. [Paid grouping](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one-deadline.md#exact-comparison-of-deadlines) fits this test to the same deadline. Its fraction is exactly $`p_r-1/2`$ where the baseline is contained. Apply the [positive power theorem](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/powers.md) to that fixed table. A bounded number of containment failures costs at most $D$ in the power sum and only those lengths lose the direct residual interpretation.
* With $`k=2`$ pair the prefix with its first-bit flip and set the quota to one. If every pair contains at least one successful word or every pair contains at most one, take $`U=0`$. The direction may vary, and which member of each pair succeeds may be completely different at every length. No decision procedure for the successful member is used.
* With $`k=2`$ repeat the same prefix twice and set the quota to one. A half set on a common seed that agrees at all ordinary lengths in a group gives the common template by subtracting $`1/2`$ from its bit. Nested changes above or below it are allowed. For instance the first bit can serve as one template and the second bit as another. No algorithm for the common set or the group assignment is required. A single extreme at an unspecified length may always be put among the exceptions.

## Producing a common exclusion event

Use a uniform $4N$-bit word. From its first $2N$ bits form the batch and from the next $`\log_2(2k)`$ bits form $h$ uniform on $`\{1,\ldots,2k\}`$. Ignore padding throughout. Define

```math
Y_r=\{h\le k+Z_r-c_r\},\qquad \Pr(Y_r)=1/2+\delta_r/2.
```

A nonpositive required count succeeds automatically. Otherwise guess enough distinct position indices and one legal successful path per position. For the event at a reference $s$ use exactly the same word including the threshold. Hence

```math
q_{rs}=\Pr(Y_r\setminus Y_s)
=\tfrac12\mathbb E (u_r-u_s)_+
\ge z(p_r)-z(p_s).
```

Indeed the expectation dominates both zero and the mean difference. Within one group the triangle inequality gives $`q_{rs}\le (|\delta_r|+|\delta_s|)/2`$. This upper bound is where sharing matters.

Choose a uniform tuple $`\sigma=(s_1,\ldots,s_J)`$ independently with replacement in $`I_N`$. Keep this tuple fixed throughout a trial, including all auxiliary repetitions below. On $aJ$ successive words require $`Y_r`$ at every step for raw membership of $r$ in a list $`S^0`$. Assign $a$ of these steps to each $`s_j`$. If **any** corresponding reference event succeeds, set $`H=1`$ and empty the entire list. Otherwise take $`S=S^0`$. Thus both raw membership and the common veto $H$ have positive witnesses. Exclusion will be effected by signed arithmetic on fractions.

We use the [short walk](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/powers.md#short-increments-with-small-parity-bias) twice. For fixed $d$ steps on $`l=4N`$ or $8N$ bits it consumes at most $2l$ bits, with joint probability of any prescribed sequence of step events equal to the product of uniform probabilities up to $`O_d(1/N)`$. For clarity, choose the least power of two $`B\ge4d`$, chunk size $`m'=l/B`$, and uniform stride below $`m'/B`$. Each fresh increment has $B$ consecutive chunks given by windows of a fresh $`2m'`$-bit word beginning at chunk index times stride. Start uniform and add each increment by exclusive-or. Skip finitely many small blocks where dimensions do not fit. The seed bound is $`l+3dm'\le2l`$. For a nonzero parity mask with chunk polynomials $`P_i(X)`$, an exceptional stride $`h'`$ gives a root $`X^{h'}`$ of $`\sum_{i\lt B}P_i(X)T^i`$ over $`\mathbb F_2[X]`$. There are at most $`B-1`$ such strides. All other strides give zero expected sign. Hence the transition differs from uniform averaging by at most $`(B-1)B^2/l`$ in uniform $`L^2`$ operator norm by diagonalization in the parity basis. In the joint probability replace transitions one at a time by uniform averages. Every other transition and every indicator multiplier is a contraction, including **different** indicators at different steps. This proves the asserted error. The argument applies after conditioning on any fixed reference tuple.

The first walk uses $8N$ bits. Uniformly in $`r,\sigma`$,

```math
Q_{r\sigma}=\Pr(r\in S\mid\sigma)=\prod_{j=1}^J q_{rs_j}^{\,a}+O_{a,J}(1/N),\qquad
z(p_r)^{aJ}\le Q_{r\sigma}+a\sum_j z(p_{s_j})+O_{a,J}(1/N). \qquad (3)
```

For the second estimate replace each factor by $`z(p_r)`$, charging only positive increases, each at most $`z(p_{s_j})`$. All factors are in $`[0,1]`$.

## Controlling overflow without identifying the groups

Fix a cap $`b\ge1`$ and $`M\ge1`$ auxiliary lists. Use the second walk, now on $8N$-bit seeds with $`M+1`$ steps and a $16N$-bit seed. Form one primary list $`S_0`$ and $M$ auxiliary lists. Let $`\Gamma`$ denote that all auxiliaries have size at most $b$. Set

```math
\begin{aligned}
t_\sigma &=\Pr(|S|\gt b\mid\sigma), & w_\sigma &=(1-t_\sigma)^M,\\[0pt]
W &=\Pr(\Gamma), & T &=\Pr(\Gamma,\ |S_0|\gt b),\\[0pt]
R_r &=\Pr(\Gamma,\ r\in S_0,\ |S_0|\le b), & D_r &=R_r p_r .
\end{aligned}
```

The second walk gives $`\Pr(\Gamma\mid\sigma)=w_\sigma+O_M(1/N)`$ and the joint probability with any primary event equals its single-seed probability times $`w_\sigma`$ up to the same error. In particular

```math
T\le 1/(M+1)+o(1)
```

by $`(M+1)t(1-t)^M\le1`$. Multiply (3) by $`w_\sigma`$, average over tuples, and charge discarded primary membership to $T$. With $`\mu=N^{-1}\sum_{r\in I_N}(\delta_r)_+`$ the result is

```math
W z(p_r)^{aJ}\le R_r+T+(aJ/2)\mu+o(1). \qquad (4)
```

The errors are uniform in $r$ for fixed parameters. This bound uses only the marginal and quota checks. It holds even on blocks without shared structure and without (1).

On the specified blocks $`\mu\le (C/N)^{1/a}`$. Call a tuple good if reference $`s_g`$ belongs to group $g$ for every $g$. The probability is at least $`\eta^J`$. On good tuples, for ordinary $r$ in group $g$, drop all factors but the $a$ comparing with $`s_g`$ and use convexity to get

```math
Q_{r\sigma}\le (|\delta_r|^a+|\delta_{s_g}|^a)/2+O_{a,J}(1/N).
```

Summing and averaging with the good indicator gives

```math
\mathbb E_\sigma[{\bf1}_{\rm good}\,\mathbb E(|S|\mid\sigma)]
\le D+C+O_{a,J}(1)\le C'.
```

Indeed each reference has unconditional expected power at most $`C/N`$ and the group sizes sum to at most $N$. The constant $`C'`$ is independent of $`M,b`$. By Markov and $`(1-t)^M\ge1-Mt`$,

```math
W\ge\eta^J-M C'/(b+1)-o(1). \qquad (5)
```

This is the reason for the auxiliary lists. A poor choice of references may populate a linear number of positions. The gate keeps the overflow contribution small even from such choices while retaining a constant share of good tuples.

## Measuring the terms with the one deadline

Use lengths $`m=32N+t`$ for $`0\le t\lt N`$. Parse the $16N$ walk bits, the $`J\log_2 N`$ reference bits (eventually at most $N$), and an independent $2N$-bit string $y$. The prefix of $y$ of length $r$ supplies an extra independent acceptance test for $`D_r`$. Form signs $`\chi_t(r)=(-1)^{\langle t,r-N\rangle}`$ using the binary inner product modulo two.

Here are the precise positive tests for the signed expansions.

1. On each list let $O$ be the indicator of $`b+1`$ distinct raw members. Actual overflow is $`O(1-H)`$. Multiply the auxiliary factors $`1-O(1-H)`$ to represent $`\Gamma`$. This gives $W$ by averaging and $T$ by also including primary overflow.
2. For each $`1\le j\le l\le b`$ and sign, let $E$ assert that an increasing tuple of $l$ raw primary members has the required sign at rank $j$. In the weighted version also require success of the prefix of $y$ at the member of that rank. Let $`E^+`$ assert existence of **the same kind of qualified tuple with all those tests** together with one additional raw member outside that tuple. If the raw size exceeds $l$, every qualified tuple extends. If the size is $l$, none extends and the sorted tuple is unique. If the size is smaller, both indicators vanish. Thus $`(E-E^+)(1-H)`$ selects exactly the desired actual size and rank. No sign or weight restriction is imposed on the extra member.
3. Multiply by the auxiliary factors and take positive sign minus negative sign. Sum over sizes and ranks. These expectations are $`\sum_r\chi_t(r)R_r`$ and $`\sum_r\chi_t(r)D_r`$. In all expansions each monomial is an intersection of positive tests on the **same external word**, with independent choices of paths allowed. Its fraction counts words once. The number of terms and the sum of absolute coefficients are fixed for a fixed test.

Recover the fractions with [the sliding grids](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/rows.md#from-sparse-bit-errors-to-mean-error-for-a-fraction). For each fixed $`q\ge2`$ the sampler tests thresholds on $`2q^2`$ pairwise independent words by the paid [sliding windows](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one-deadline.md#recovering-accuracy-from-the-gap-bit), at length $`L=2m+2q^2-1`$. Each threshold table is fixed. The threshold is promised outside distance $`1/q`$ from its center by the variance bound. For every fixed finite list of grids, injectivity in $m$ and $`L=O(N)`$ pull the total number of promised errors back to $`o(N)`$ positions, also here with $`m\lt 33N`$. Stop before a failed compilation or an empty interval intersection, trying $`2q^2\le m+1`$ in order. Through grid $q$ a correct prefix confines the report to an interval of width at most $`3/q`$ containing the truth. Subsequent intersections stay inside it. Thus each fixed monomial has mean absolute row error $`o(1)`$ with $`L\le3m\lt 99N`$. The same argument at the original lengths estimates $`\mu`$ to $`o(1)`$ by clipping and averaging positive excesses.

Estimate $`W,T`$ by averaging their repeated rows. Invert the other two row vectors by the transpose sign matrix divided by $N$. Orthogonality follows by pairing indices that differ in a bit where the column labels differ. Each coordinate error is bounded by mean absolute row error, hence $`o(1)`$ uniformly. Clip all estimates to $`[0,1]`$.

**Time and compilation.** Check the external form by scans and repeated halving of unary tallies with geometrically decreasing lengths. Converting fixed many reference labels between binary and unary, copying prescribed windows, guessing fixed tuples, verifying distinctness and order, and computing signs all take linear time for fixed parameters. The walk strides use unary doubling with total linear work. Each batch has a declared clock. For every requested successful position, simulate the fixed table with blank suffix, checking through tick $32N$ inclusive. No branch enumerates the candidates of the list. The finite intersection has a computable bound $`K(m+1)`$ on raw transitions, including parsing and all witness tests. For raw success at tick $s$ use the [grouped clock](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one-deadline.md#exact-comparison-of-deadlines) with $`u=\lceil s/K\rceil`$. Its bill $`\max(8(m+1)+8u,16u)`$ fits $`H_0(m)=1024N`$ since $`u\le m+1\le33N`$. The same rule for a direct residual at length $r$ works since $`16(r+1)\le H_0(r)`$. The affine grid tables undergo their own paid normalization. This construction uses only finite codes and the indicated words.

## Common fit and conclusion

Enumerate tests by positive integer index, including all fixed transducers and integer parameters, and keep the [existing map and rank losses](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/rows.md#recovering-all-coordinates-and-sharing-one-estimator). Add the two local losses below, each clipped at one. Hats denote the estimates just obtained.

```math
|\widehat R_r v-\widehat D_r|,\qquad
\left[\widehat W z(v)^{aJ}-\widehat R_r-\widehat T-(aJ/2)\widehat\mu\right]_+. \qquad (6)
```

Verify the transducer requirements before admitting the losses on a block. Enumerate all $`2^{2N}`$ seeds for each $r$. Check the formats and tally all quotas and all output positions by word, checking exact uniformity and mean quota. This tests only the deterministic sampler. Even rescanning all the seeds for each possible output word costs $`2^{O(N)}`$. Omit the test on failure. The shared structure never has to be tested. Whenever admitted, each fixed new loss at the nearest grid rounding of truth tends uniformly to zero by (4) and $`D_r=R_r p_r`$. Treat omitted losses as zero.

For clarity, fit all $`v_r`$ on $`\{0,1/N,\ldots,1\}`$, weighting test $s$ by $`2^{-s}`$. Minimize the sum of weighted mean map losses plus the maximum over coordinates of the sum of weighted local losses there. The rounded truth has objective $`o(1)`$ by taking any fixed prefix and bounding its remaining tail by a geometric sum. Thus each fixed admitted local loss is uniformly $`o(1)`$ at the optimizer. Evaluate the objective exactly by trying the at most $`N(N+1)`$ values of the local sum as caps on its maximum. For each feasible cap minimize the accumulated map cost separately at each coordinate within that cap. An optimal cap occurs among those tried. Break ties deterministically.

Use the first $N$ tests with explicit expansion and code production capped at $N$ steps per fixed construction before grid refinement. For each grid compilation use a cap of $`m+1`$ steps. Bound all integer repetition counts and exponents used by the fit by $N$, listing all terms explicitly. Use a polynomial cap for universal simulation per deterministic batch on each seed, enough for direct scanning of a fixed linear computation. Omit overlarge tests. Each fixed construction for fixed $e$ eventually fits the caps. Use unary length first and cap reading the description at $`r+1`$ bits plus terminator as in the previous estimator. All sufficiently large lengths for fixed $e$ then use the identical vector for their block. Rational arithmetic on the reports, explicit sums, powers, dyadic weights and grid costs has polynomial bit cost under these limits. There are polynomially many scalar calls, each within a common exponent on lengths below $99N$. These and the deterministic marginal checks give one total $`2^{O(r+1)}`$ bound.

Finally fix $`0\lt \varepsilon\lt 1/2`$. Put $`\rho=(\eta^J/2)(\varepsilon/2)^{aJ}`$. First choose $M$ with $`1/(M+1)\lt \rho/4`$, then $b$ making $`MC'/(b+1)\lt \eta^J/2`$. Along the specified blocks (5) gives $`W\ge\eta^J/2`$ eventually. If either $`v_r`$ or $`p_r`$ exceeds $`1/2+\varepsilon`$, (4) or the second loss in (6) forces $`R_r\ge\rho/2`$ eventually since $`\mu=o(1)`$. The first loss gives $`R_r|v_r-p_r|=o(1)`$ uniformly. At all other lengths both positive parts are at most $`\varepsilon`$. This proves (2) by varying $`\varepsilon`$ only in the proof. The original guarantees continue to follow from their fixed losses. In particular the unknown onset of scalar accuracy was never used for choosing a growing power, list size or gate.
