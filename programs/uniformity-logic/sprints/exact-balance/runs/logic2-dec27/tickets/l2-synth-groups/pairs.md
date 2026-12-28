# A test for a growing number of groups using one partner per trial

SYNTH · Decision · Conditional hand proof · [Score bounds](Scores.lean) · [Arithmetic replay](pairs.py)

## Exact target

Use [the scalar hypothesis](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/rows.md#quantifiers). For each fixed valid CLOCK table $e$ let $`p_r`$ be the fraction of binary words of length $r$ on which some path accepts by the inclusive deadline $`H_0(r)=16\cdot2^{\lceil\log_2(r+1)\rceil}`$. Count each word once. There is one deterministic bit procedure with a common $`2^{O(r+1)}`$ bound given unary $r$ and a description $e$. For each fixed $e$, its errors on $`p_r\le1/3`$ or $`p_r\ge2/3`$ have upper natural density zero. There is no rate and either reply is allowed in the gap.

Write $`N=2^J`$ and $`I_N=[N,2N)\cap\mathbb Z`$. The question has public groups given by $`r\bmod J`$ for $`J\ge1`$. At ordinary lengths in group $g$ the acceptance bits on the corresponding prefixes of a uniform $2N$-bit string $x$ equal one common bit $`B_g(x)`$ with mean half. At most one exceptional length has all or no words. The exception, if present, is the only promised length in the block. The finite initial cases below can be skipped.

**Positive special case.** One common deterministic procedure eventually answers every promised bit on such blocks if the background bits can be paired with complementary bits as follows. There is a fixed deterministic linear-time rule that sends $g$ to another group $`\pi(g)`$ and maps the common seed by a uniformity-preserving transformation $`f_g`$, with

```math
B_{\pi(g)}(f_g(x))=1-B_g(x).
\qquad (1)
```

The rule may use $N$, and $`\pi(g)=g`$ is permitted. The procedure needs neither the rule nor the half sets, nor a lower bound on the density of the specified blocks. The same procedure works for identical unknown backgrounds in all groups, even without (1). It also covers approximate versions and ordinary gap thresholds below. Pairing is sufficient, with no assertion that the public partition entails it.

Here is the basic idea at the extremes. For each candidate $r$, select a diffuse random partner $s$ in the prescribed group. Test acceptance at the candidate and partner on the coupled words. A full candidate succeeds about half the time or more. An empty one never succeeds. Under (1) two ordinary lengths never jointly succeed. Only choices hitting the exception on the partner side can fill the list with ordinary lengths. A common random index for each group keeps those hits correlated. The [preceding reference result](https://github.com/amcnamara/research-complexity/blob/c5239c292aae51a524aeb92324dc76f2f2d448dd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-center/reference.md) instead required fixed positive shares of finitely many groups. Here the computation only generates what a single candidate and its partner need.

## General sufficient condition

Assume the centered bound on the blocks of interest, for fixed $`a\ge1`$ an integer and $C$ finite.

```math
\sum_{r\in I_N}|p_r-1/2|^a\le C.
\qquad (2)
```

In the exact target the sum is at most $`2^{-a}`$. Below is a countable set of admissible trials. Each yields a random list $`S\subset I_N`$ and a known constant $`c\gt 0`$. With a fixed integer $`b\ge1`$ write $`T=\Pr(|S|\gt b)`$. If for some fixed trial, $b$ and $`\lambda\gt 0`$ the block satisfies

```math
T\le c-\lambda,
\qquad (3)
```

then the procedure eventually gives the correct answer at **all promised lengths** in those blocks. More precisely, the guarantee is simultaneous for every fixed choice of table and constants along all its qualifying blocks as $N$ grows. A finite menu can cover different blocks. There is no required test of (2) or (3). We make no guarantee here outside this class.

### A trial

A deterministic transducer with a fixed linear clock gets $`N,r`$ in unary and a uniform $2N$-bit seed $z$. It chooses a partner $`s\in I_N`$ with each atom of its distribution at most $`4J/N`$. Conditional on each $z$, use an independent uniform $4N$-bit string $x$ to produce a pair of words of lengths $`r,s`$ by another deterministic linear computation. The two word marginals must be uniform. In a distinguished mode require the joint product law too. The same $`z,x`$ are used across **all** candidates in that trial. Partner maps and word transformations may depend on the candidate. The choices are verified by finite counts without running the source.

An odd integer $`d\ge1`$ controls a majority test. With $z$ fixed, use $d$ steps of the [short walk](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/powers.md#short-increments-with-small-parity-bias) on the $4N$-bit strings. Require majorities of successful words separately for the two lengths. These are positive events, certified by distinct successful step indices and legal paths. Their successful index sets need not agree. At $`d=1`$ this just asks for both words. Put

```math
h_d(p)=\Pr(\mathop{\mathrm{Bin}}\nolimits(d,p)\gt d/2),\qquad
u=\begin{cases}
 h_d(2/3)/2 & \text{in product mode},\\[0pt]
 h_d(2/3)-1/2 & \text{otherwise}.
\end{cases}
```

For the extremes alone one may use $`u=1/2`$ in both modes by requiring the correct answer only at fractions zero and one. Keep this version separate. The general procedure uses the displayed constants in every test.

Pad this first trial to a $16N$-bit seed. For a positive integer $k$, take a second walk of $k$ steps on such seeds and require joint success in all $k$ trials for membership in $S$. Set $`c=u^k`$. Use a $32N$-bit seed. No independence across candidates is needed.

### Why the high-side probability is protected

For each candidate, let $`\beta_{rs}`$ be its partner probabilities. By convexity and (2),

```math
\sum_s\beta_{rs}|p_s-1/2|
\le \left(\sum_s\beta_{rs}|p_s-1/2|^a\right)^{1/a}
\le (4JC/N)^{1/a}=o(1).
\qquad (4)
```

The walk on $l$ bits at any fixed number $D$ of steps uses at most $2l$ bits. Each prescribed sequence of step events has probability within $`O_D(1/l)`$ of its independent product. Specifically the [window increments](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/powers.md#joint-frequencies) with the least power of two $`B\ge4D`$ have nonconstant parity bias at most $`(B-1)B^2/l`$. In uniform squared-mean norm this bounds the distance from the transition to averaging. Replacing the $`D-1`$ transitions one at a time costs at most the sum of those errors because all intervening indicator multipliers and transitions are contractions. This applies conditionally on $z$ and with different step indicators. For majority tests, sum over the at most $`4^d`$ patterns of the pair of bits. No complement test is needed in the implementation of a majority.

With independent steps, the marginal success probabilities of the majorities are $`h_d(p_r)`$ and $`h_d(p_s)`$. By coupling the $d$ individual Bernoulli trials, $`h_d`$ has Lipschitz constant $d$, and $`h_d(1/2)=1/2`$. Thus after averaging over $z$ the second probability is $`1/2+o(1)`$ uniformly in the candidate. In product mode the independent-step joint probability before averaging is $`h_d(p_r)h_d(p_s)`$. Otherwise it is at least $`h_d(p_r)+h_d(p_s)-1`$. The walk errors are uniform for fixed $d$. Applying the second walk now gives

```math
p_r\ge2/3\quad\Longrightarrow\quad
\Pr(r\in S)\ge c-o(1)
\qquad (5)
```

uniformly on centered blocks for every fixed admitted test. No pairing premise was used in (5).

### Measuring retained mass and comparing scores

Write $`w_r=\Pr(r\in S,\ |S|\le b)`$ and $`D_r=w_r p_r`$. We estimate $`T,w_r,D_r`$ with error $`o(1)`$ uniformly in $r$ for each fixed test. Use [the signed ranks](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/rows.md#realizing-a-row-by-legal-gap-inputs) at external lengths $`m=64N+t`$, $`0\le t\lt N`$. The common input carries the $32N$ seed bits, an independent $2N$-bit word $y$ for the weight, and ignored padding. For each $`1\le j\le l\le b`$ and either Walsh sign use the following two tests.

1. Require an increasing tuple of $l$ members of $S$ with that sign at rank $j$, using $`\chi_t(r)=(-1)^{\langle t,r-N\rangle}`$ on binary labels. In weighted mode require success on the prefix of $y$ of that member's length.
2. Subtract the probability of the **identical qualified tuple condition** with the extra requirement of one distinct member outside the tuple. Every qualified tuple extends if the list is larger, and none extends at size $l$.

Subtract signs and sum over sizes and ranks. These yield the Walsh rows for $w$ and $D$. Dependence between selected candidates causes no extra factor. The overflow test simply asks for $`b+1`$ distinct members. All existential tests count external words once.

Use [the fixed sliding grids](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/rows.md#from-sparse-bit-errors-to-mean-error-for-a-fraction) at $`L=2m+2q^2-1`$ with $`2q^2\le m+1`$. For each fixed grid and threshold, distinct rows give distinct query lengths below $195N$, so at most $`o(N)`$ rows have a promised error. Intersect intervals in grid order, stopping before a conflict or failed compilation. Any fixed correct grid prefix through $q$ confines the final report within $`3/q`$ of truth outside $`o(N)`$ rows. The finite signed sums thus have vanishing mean absolute error. Walsh inversion by the transpose divided by $N$ bounds each coordinate error by that mean. Average the overflow rows. Clip all three estimates to $`[0,1]`$.

For each test compute the following two scores at $r$, using hats for estimates and $`[x]_+=\max(x,0)`$.

```math
Y=[\widehat D_r-\widehat w_r/3]_+,\qquad
Z=[2\widehat w_r/3-\widehat D_r]_+
  +[c-\widehat w_r-\widehat T]_+.
\qquad (6)
```

A low truth makes $`Y=o(1)`$. A high truth makes $`Z=o(1)`$ by (5) and $`\Pr(r\in S)\le w_r+T`$. This holds even when the test overflows often. With slack (3), a high truth gives $`Y\ge\lambda/3-o(1)`$. For a low truth the two terms in $Z$ are at least $`w_r/3`$ and $`[\lambda-w_r]_+`$ up to $`o(1)`$, so $`Z\ge\lambda/3-o(1)`$. The [Lean inequalities](Scores.lean) allow uniform errors in each input and in (5).

Give test $`i\ge1`$ weight $`2^{-i}`$. Return high if the total $Y$ exceeds the total $Z$, breaking ties low. All scores are in $`[0,2]`$, so the wrong score vanishes uniformly on the promised positions by first fixing a finite prefix and bounding the remaining geometric tail. A single fixed successful test contributes a constant to the correct score. No estimated error rate, input list of useful trials or uniform onset over growing codes is involved.

### The common time bound

Compile each fixed test with its clocks, parameters, source and grid parameters in the code. On an external input, compute the dyadic block and row by geometric halving of unary tallies and subtraction. A branch guesses only the tuple and any extra member, verifying bounds, order and signs. For each, regenerate the same walks. The stride method at fixed $D$ uses a constant number of scans for each window, and conversion of strides to tally by doubling costs linear total work. The two walk levels together, all threshold witnesses, word copies and clocked source simulations take $`O(N)`$ joint transitions with an effective constant for the fixed test. Include time zero and tick $32N$ in each source simulation. A branch never visits every group or enumerates all candidates.

Use fixed clock cutoffs and default rejection on malformed computations so each compiled table is also defined on omitted blocks. For a raw bound $`K(m+1)`$ and a success at tick $s$, apply [the paid grouping](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one-deadline.md#exact-comparison-of-deadlines) with $`v=\lceil s/K\rceil`$. Its bill $`\max(8(m+1)+8v,16v)`$ is at most $`16(m+1)\le H_0(m)=2048N`$. Each grid construction also undergoes its own paid grouping. Explicit sampling, indexing, compiling and source timing are all included.

On unary input length $r$ cap description access at $`r+1`$ bits plus a terminator, with default output on a failure. Enumerate the first $N$ tests including both modes, their clocks, $`d,k,b`$ and all programs. Cap production of each entire explicit test list at $N$ steps and each individual grid compilation at $`m+1`$ steps. Use unary repetition counts and a polynomial cap per deterministic simulation on each seed that covers direct scanning of any fixed linear computation eventually. Omit a failed test, including invalid formats. For each admitted test and candidate, enumerate all $z$ to check the partner loads exactly. For each $z$ enumerate all $x$ to check the word marginals, and in product mode the joint counts. Even rescanning for each possible output pair costs $`2^{O(N)}`$ with an absolute exponent. No acceptance computations of the source enter this validation. Choose the same checks and omission rules for a whole block. The fixed witness tests eventually fit on every valid large block. Finitely many early blocks where the walk dimensions do not fit can simply omit the test.

The explicit parameter lists have polynomial length after the caps. The binomial tails at $`2/3`$, powers, grid reports, Walsh sums and weighted scores have polynomial bit cost using rational arithmetic. The polynomially many deterministic scalar calls have lengths below $195N$ with a common exponent. Recomputing the scores to read the target bit, including all validation, takes one $`2^{O(r+1)}`$ time bound. All random words in the proof are word populations of the constructed tables. The final procedure is deterministic.

## When the overflow criterion holds

For a group of size $`n_g`$ choose the partner by reducing one common uniform integer in $`[0,N)`$ modulo $`n_g`$ and taking that indexed length in increasing order. Use the first $J$ bits of $z$ as the integer. Every point has probability at most $`1/n_g+1/N\le 4J/N`$ eventually. Compute residues and counts in binary after geometric halving, using polynomial work in $J$. Convert each needed length by doubling a tally, in time $`O(N)`$ including scans. There is no variable table of group names to read.

**Paired halves.** Under (1) use the prefix of the first $2N$ bits of $x$ for the candidate and the appropriate prefix of its transform for the partner from group $`\pi(g)`$. Use $`d=k=b=1`$. If the exception lies in group $`g_*`$, every selection of a partner in that group uses exactly the same index. Except when that index hits the exceptional length, no ordinary candidate can enter. Thus $`T\le4J/N`$, even if many groups point to the exceptional group. This gives (3) with $`c=1/6`$. A concrete example has $`B_g(x)=x_g`$ with zero-based indexing of the common seed. Flip position $g$ and choose the partner in the same group. The $J$ functions are independent. More generally adjacent pairs of groups can have complementary arbitrary common functions on the first $N$ bits with independent choices of functions for different pairs. A leftover group can duplicate the first and use the same partner. Only the pairing rule has to be available to the test.

**Identical halves.** Choose within the same group. Use the two independent halves of $x$ as common seeds for candidate and partner in product mode. At $`d=k=b=1`$ the probability that both ordinary bits succeed is $`1/4`$. Except on that event and a partner hit on the outlier, there is at most the exceptional candidate. Hence $`T\le1/4+4J/N`$ and $`c=1/3`$. The same proof tolerates any additional fixed leakage smaller than $`1/12`$.

**Deviations from paired halves.** Suppose (1) holds for ideal backgrounds and let $`e_r`$ be the probability of disagreement of actual acceptance with the ideal bit on its prefix experiment, allowing errors in either direction. Suppose $`\sum_r e_r^a\le C`$ and the partner loads also have bounded column sums $`\sum_r\beta_{rs}\le A`$ for fixed $A$. This holds for bounded indegree pairing, since group sizes differ by at most one and the largest mass is at most twice the uniform mass within a group. These assumptions imply (2). For $`d=1`$ let $`q_r`$ be the single-trial joint acceptance probability. By (1) at least one of the two words disagrees with its ideal bit whenever both accept. Marginal uniformity and convexity give

```math
q_r\le e_r+\sum_s\beta_{rs}e_s,\qquad
\sum_r q_r^a\le2^{a-1}(1+A)C.
```

With $`k=a`$ the second walk gives $`\Pr(r\in S)=q_r^a+O_a(1/N)`$. Summing gives a bounded expected list size. By Markov choose a sufficiently large **fixed** $b$ for $`T\le (1/6)^a/2`$ throughout the specified large blocks. Its index is eventually included. No transducer deciding the unknown backgrounds or the residual words is assumed.

Thus (3) suffices both when a small fraction of trials contains a long list and when the mean list size is bounded. The proof needs the resulting margin at the true deadline. Numerical centering by itself supplies (4) but does not supply (3).
