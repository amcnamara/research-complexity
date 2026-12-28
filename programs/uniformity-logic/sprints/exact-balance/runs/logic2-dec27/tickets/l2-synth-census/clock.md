# Recovering a sparse block from a vanishing error fraction

SYNTH · [Decision](../../../../../../OBLIGATIONS.md) · [Thresholds](bracket.md) · [Coding](code.md) · [Finite charges](Charges.lean) · [Controls](charges.py)

## Conditional result

Use the literal [CLOCK convention](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language). For a valid table $v$, let $`p_v^\zeta(r)`$ be the fraction of binary words of length $r$ admitting at least one legal accepting path from tick zero through the inclusive deadline

```math
D_\zeta(r)=2^{\lfloor (1+\zeta)\log_2(r+1)\rfloor}.
```

A successful word counts once. Write $`I_N=[N,2N)\cap\mathbb Z`$ for dyadic $N$. Assume **one** deterministic procedure on separated $`1^L,v`$, bounded on all inputs by $`2^{O(L+1)}`$ with one exponent. A promised error means replying one for $`p_v^{1/2}(L)\le1/3`$ or zero for $`p_v^{1/2}(L)\ge2/3`$. Use the following version of [the per-table shell assumption](https://github.com/amcnamara/research-complexity/blob/fe49b77c93c24cb32c90f7ce7ee544ca8d4f69b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-shell/forward.md#objects-and-quantifiers) at $`\eta=1/2`$.

```math
\max_{\substack{v\ {\rm valid}\\[0pt]|v|\le (\log_2 W)/2}}
\frac{|\{L\in I_W:\text{promised error on }(1^L,v)\}|}{W}
\ \longrightarrow\ 0 .
\qquad (1)
```

The maximum is over descriptions eligible **on that block**. Errors can be on different lengths for every table. We use no rate, error-location information or common set of clean positions. Every intermediate reply is free.

**One explicit choice is $`\beta=\xi=\kappa=1/10`$.** For all sufficiently large dyadic $`N=2^n`$ and every valid $e$ with $`|e|\le\beta n`$, set

```math
p_i=p_e^\xi(N+i),\qquad
S=\{0\le i\lt N:p_i\gt 1/3\},\qquad
H=\{0\le i\lt N:p_i\ge2/3\}.
```

If $`|S|\le N^\kappa`$, one deterministic procedure outputs a set $`H\subseteq D\subseteq S`$ in total time $`2^{O(N)}`$. This recovers **every promised bit** with one uniform exponent even for changing sources. The fractions strictly between the two endpoints can be arbitrary. They are charged to the support cap. The algorithm uses no supplied list. On a single input $`1^r,e`$ compute the block from $r$, produce the vector and read the entry for $r$. This gives common time $`2^{O(r+1)}`$.

The proof also works for fixed positive rational parameters with

```math
\xi+3\kappa\lt 1/2,\qquad \beta+\kappa\lt \nu/2,\qquad
2^{-3\nu}+2^{-4\nu}+2^{-5\nu}=1 .
\qquad (2)
```

Here $`\nu\gt 2/5`$ is the movement rate from [DECIDE's loader](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/loader.md). It suffices in particular to have $`\beta+\kappa\le1/5`$. Both target exponents are strictly smaller than their counterparts in (1).

## The experiment

Take $`K=2^{\lceil\kappa n\rceil}`$, $`W=4N`$. Index the $K$ test tables by $`t=1,\ldots,K`$. Each has the same source $e$ and a different literal index. Each uses every $`L\in I_W`$ as one position, computing $W$ as the largest dyadic integer at most $L$, $`N=W/4`$, $`n=\log_2 N`$ and the position $`L-W`$.

Use exactly the [decreasing marker and data thresholds](bracket.md#finite-statement) $`u_t,v_t`$ with $`\delta=1/(12K)`$. At every position the first $4N$ bits of the input word supply one shared seed, with trailing bits ignored. Estimate all $`p_i`$ by empirical fractions $`g_i`$ from the same $T$ observations of $2N$ bits. Each length uses its original prefix. The empirical fractions are mathematical variables. The table only witnesses positive threshold tests.

* In the first $`W/2`$ positions, accept when some $t$ strictly increasing offsets all pass at $`u_t`$.
* In the remaining positions, use $`v_t`$ and also require bit one of the [coded list](code.md#layout-inside-a-table) of exactly those offsets. Reject in the unused tail.

We prove below that these are precisely the acceptance events through the premise deadline and that the empirical estimates simultaneously satisfy

```math
\Pr\left\{\max_{0\le i\lt N}|g_i-p_i|\ge\delta\right\}=o(1).
\qquad (3)
```

This handles **all** marker and data thresholds by a single deviation estimate. It does not couple errors of the deterministic procedure, which are measured separately in (1).

## Paying for simultaneous concentration

Take $`T=2304nK^2=16n/\delta^2`$. Choose a fixed positive even integer $h$ with $`h(1-6\kappa)\gt 1+4\kappa`$. This is possible by (2). Take $`h=4`$ for the explicit parameters. Use the [short increments](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/powers.md#short-increments-with-small-parity-bias) and the [batch count recurrence](https://github.com/amcnamara/research-complexity/blob/e3d8d2959628d43d981375fce23feaca89a7e561/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch/walk.md#a-count-bound-under-dependence), with the following costs for growing $T$.

Let $B$ be the smallest power of two at least $4hT$, $`M=2N/B`$ and $`F=M/B`$. Eventually $`B^2\le2N`$ and both quotients are integer powers of two. Start with a uniform $2N$-bit word. Between observations XOR $h$ independent fresh increments. Each uses a fresh $2M$-bit string $Y$ and uniform $`b\in\{0,\ldots,F-1\}`$. Its chunk $j$, for $`0\le j\lt B`$, is the $M$-bit window in $Y$ starting at $jb$. All windows fit since $`BF=M`$. The fields are disjoint and

```math
2N+h(T-1)(2M+\log_2 F)\le4N .
\qquad (4)
```

For a nonempty parity mask, let $`P_j(X)`$ be the polynomial of its binary coefficients on chunk $j$. Averaging the sign over $Y$ gives zero unless $`\sum_j P_j(X)(X^b)^j=0`$. This tests a root of the nonzero polynomial $`\sum_j P_j(X)Z^j`$ over the fraction field of binary polynomials in $X$. The candidate roots $`X^b`$ are distinct. Thus every nonconstant parity has absolute mean at most

```math
\lambda=(B-1)/F=O_h(T^3/N).
```

Every observed word is uniform. The transition is diagonal on the orthonormal parity basis with centered norm at most $`\lambda^h`$, since the increments are independent. For a fixed source length write $`a_s(j)`$ for the probability of $j$ hits in $s$ trials and $`c_s(j)`$ for joint probability of this count and success at the next trial, using zero outside the count range. The success indicator on the next word and the conditional probability of this count given the current word both have norm at most one. The transition estimate gives $`|c_s(j)-p_i a_s(j)|\le\lambda^h`$, with equality to zero for the difference at $`s=0`$.

In the recurrence $`a_{s+1}(j)=a_s(j)-c_s(j)+c_s(j-1)`$, replacing each $`c_s`$ by $`p_i a_s`$ costs at most $`2\lambda^h`$ per point. The resulting update is a convex combination of neighbors. Thus the maximum point discrepancy from the independent binomial law is at most $`2T\lambda^h`$, and the error on any count event at most $`2T(T+1)\lambda^h`$. This is also [the pinned finite proof](https://github.com/amcnamara/research-complexity/blob/e3d8d2959628d43d981375fce23feaca89a7e561/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch/Count.lean) with its parameter $`l=\lambda^{h/2}`$, grouping the fresh increments in two halves.

For independent trials the two deviation tails together have mass at most $`2\exp(-T\delta^2/4)\le2N^{-4}`$. For example, for either sign of a centered Bernoulli variable $Z$, $`|Z|\le1`$ and $`\mathbb E e^{vZ}\le1+v^2\le e^{v^2}`$ for $`0\le v\le1`$ by the exponential series. Multiply over independent trials and apply Markov with $`v=\delta/2`$. Use the count event above for the union of the two tails. Summing over **every** length gives the upper bound in (3)

```math
N\big(2N^{-4}+2T(T+1)\lambda^h\big)
=O_h\left(N^{-3}+n^{2+3h} N^{1+4\kappa-h(1-6\kappa)}\right).
\qquad (5)
```

At the explicit settings the second exponent of $N$ is $`-1/5`$. This is a population bound for each fixed table experiment uniformly over eligible sources. There is no need for one seed to work across different sources.

## Literal table width

The [literal loader](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/loader.md#description-charge) supplies a fixed interpreter with a payload of $P$ bits for total table length

```math
P/\nu+O(\sqrt P\log(P+2)).
\qquad (6)
```

Store the **raw** bits of $e$ and exactly $`\lceil\kappa n\rceil`$ bits for $`t-1`$, including leading zeros. Frame the two bit lengths by length-prefixed binary numerals, costing $`O(\log(n+2))`$ bits. The rational parameters and $h$ are fixed in the interpreter. Validate the framing, width and index against the inferred block. No guessed label, field element, address list, input length or sample path is embedded. Thus $`P\le(\beta+\kappa)n+O(\log(n+2))`$ and $`P\ge\lceil\kappa n\rceil`$. Equation (2) gives eventual literal eligibility $`\le(n+2)/2=(\log_2 W)/2`$ uniformly in $`e,t`$. For the explicit strict inequality put $`x=2^{-\nu}`$. If $`x^5\ge1/4`$ then $`x\gt 151/200`$ and $`x^3+x^4+1/4\gt 1`$, a contradiction. This proves $`\nu\gt 2/5`$.

Here is the accounting behind (6), since a constant-factor expansion of an abstract program can lose this width.

* A blank storage tape admits three moves of unary triple costs $`3,4,5`$. The number of displacement strings of cost $c$ is $`\Theta(2^{\nu c})`$ by the three-term recurrence on those costs, starting with the nonzero counts at costs 3 through 7. Choose the largest subclass of one length $`r_0`$ and one area, the sum of all prefix displacements. There are only $`O(c^3)`$ classes. One tape stores a chunk of $`J_0=\nu c+O(\log(c+2))`$ bits by fixed-length rank in the chosen class, rounding the log cardinality down. Positions, total cost, displacement and area suffice to count completions and rank or unrank by a polynomial-size integer computation. Take $`c=\lceil\sqrt P\rceil`$ eventually and $`T_0=\lceil P/J_0\rceil`$ storage tapes, padding only the last chunk.
* One joint data row per action position carries all $`T_0`$ moves. Binary row-index flags in pairs of empty tapes select the requested row. Advance one side per pair for the requested bit. Each data row tries a left move on its own sides. A differing bit attempts an illegal left move at zero. Ordinary heads park at known symbols, saving the first input symbol, so each data row needs only one ordinary tuple.
* Address a storage tape with its head at zero, buffering all others by at least $`2r_0`$ steps using repeated passes over mismatching binary address bits. For a guessed displacement string of the chosen class, precede the actual move at each step by one common right move and follow it by one plus the guessed displacement in common left moves. Legality on the selected tape implies stored prefix sums dominate guessed ones. Equal area forces equality throughout. The other tapes have enough buffer, and equal cost and length restore their starting offsets before undoing the address passes. Honest guesses work. This is the [prefix legality calculation](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/Motion.lean). The successful load is unique in its data and restores the original input.
* The data rows share their source and target states. Row and address selection, initial size fields, fixed interpreter and remaining control use $`O(\log(P+2))`$ other rows and states with $`O(\log(P+2))`$ auxiliary flags. Thus the data triples on storage tapes cost $`T_0c=P/\nu+O(\sqrt P\log(P+2))`$ including padding. The extra fields in those rows, other full rows including stationary triples, and unary header together fit the same error term. This also gives a literal lower bound of $P$ bits for these tables since $`J_0\le c`$. Listing and initial loading take polynomial time in $`P+1`$. All constants refer to a single interpreter at the fixed parameters.

## Branch time and inclusion of the last tick

Read the input length by a scan to the first blank. Use a fixed number of ordinary work tapes in addition to the loader's storage and flag tapes. Reject unused positions and failed fit checks. All arithmetic for the lengths, sample thresholds, stride positions and path clocks has operands of $`O(n+1)`$ bits. For $`\xi=a/b`$ with positive integers $`a,b`$, take the bit length of $`(i+1)^{a+b}`$ **minus one**, divide by $b$ rounding down, and raise two to that integer power. This computes the exact $`D_\xi(i)`$, including when $`i+1`$ is a power of two.

Guess the $t$ sorted offsets once, check strict order and range and compute the required bit (if applicable) by [the code calculation](code.md#cost-and-controls). For each offset regenerate the observations by resetting to the **same** initial seed and stride fields. One may scan an entire source of length $2M$ for each of the $B$ windows at cost $`O(BM)`$ letter operations per increment. Only a fixed number of string buffers is needed. For the applicable threshold $z$, designate exactly $`\lceil Tz\rceil`$ of the $T$ successive indices. This requires one include or skip choice per index. Different indices can give identical words. For every inclusion, check a positive source history on the prefix of length $`i=N+\text{offset}`$.

Use [the shared history interpreter](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/table.md#one-shared-row-sequence) for each inclusion. Start in state zero. Check acceptance before spending any step and after each chosen source row, rejecting on reaching the budget while still nonaccepting. Store the sequence of chosen **whole rows** in order, checking the state chain. Replay the same sequence on each simulated tape, checking all reads, writes and boundaries including the final movement. A projection needs at most $`i+1+D_\xi(i)`$ blocks for symbols and marks, initialized with the prefix on tape one and otherwise blank. The simulated head remains at its current block between local moves. Rewinds, history copies and resets are charged. With all header counts at most $`|e|=O(n)`$, the [sweep analysis](https://github.com/amcnamara/research-complexity/blob/e3d8d2959628d43d981375fce23feaca89a7e561/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-batch/table.md#the-event-at-one-length) costs $`(i+1+D_\xi(i))(n+1)^{O(1)}`$ per inclusion. Agreement on the same rows is what gives one legal joint path. An initial acceptance has an empty history.

Thus the branch verifies at most $KT$ positive histories. Conversely any passing sorted tuple with the required bit has all these witnesses. Count each successful external word once even when many branches work. Including the initial scans, bounded guesses, failed branches, code arithmetic, observations, source simulation and erasures, the time is at most

```math
\begin{aligned}
O\left(\big(N+(Kn)^2+KT(N+(2N)^{1+\xi})\big)(n+1)^{O(1)}\right)
&=N^{1+\xi+3\kappa}(n+1)^{O(1)}\\[0pt]
&=o(N^{3/2}).
\end{aligned}
\qquad (7)
```

For the numerical choice the power before logarithms is $`7/5`$. Since $`D_{1/2}(L)\ge(L+1)^{3/2}/2`$, all branches eventually fit through the required inclusive tick for all eligible sources and indices. No accelerated simulation at the same deadline exponent is assumed.

## Uniform decoding

Use (1) once at tolerance $`1/128`$. Eventually **all** the tables obey their own budget $`W/128`$. Equation (5) gives (3) at most $`1/12`$ eventually. These two onsets are uniform. No attempt is made to locate either one. For every qualifying source on such a block, apply the [finite bracket lemma](bracket.md#why-an-ambiguous-marker-is-safe) using the last positive majority, then [the polynomial decoder](code.md#distance-and-polynomial-decoding) at that index. If there is no positive majority, return all zeros. In the adaptive version query a midpoint and retain opposite endpoint replies until adjacent. Any such pair suffices even for different intermediate replies at every table. This step is legitimate under (1), since every eligible table already has the guarantee, regardless of which ones are queried.

In parallel the procedure uses $K$ tables, with $KW$ bit calls at most. Adaptively it needs at most $`\lceil\log_2(K+1)\rceil`$ distinct tables, querying the marker halves and at most one of their data halves. Every unary query length is in $`[4N,8N)`$. All descriptions are produced by the same listing algorithm. Bound the source read by $`\lfloor\beta n\rfloor`$ plus an end check, validate it and use a default off the domain. Skip oversized tables and use a default on finite layout failures, enforcing the size caps before calling the assumed procedure. The listing, unary input production, majority counts, field algorithms, sorted tuple recovery and writing or indexing the answer vector all cost polynomial time in $N$. Every call uses the same exponent. This proves the claimed bound including on inputs where no accuracy is required.

[Charges.lean](Charges.lean) checks (4), the finite tail budget, numerical exponents and strict movement-rate slack. [charges.py](charges.py) checks threshold and deadline integers, the four-increment law and sampled budgets. For $`1\le n\le2048`$ the sufficient inequalities $`48N\le N^4`$ and $`48NT(T+1)(B-1)^4\le F^4`$ first hold with fitting seed at $`n=1790`$, with gaps before $`n=1972`$ due to rounding. This is a check of the probability bound only. Neither machine constants nor the onset of (1) are inferred from it.
