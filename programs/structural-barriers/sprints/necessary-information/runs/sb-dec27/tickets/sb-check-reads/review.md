# CHECK of the late bit with noisy singleton and pair reads

**Verdict and scope.** Confirmed. The inner limit exists and is finite for every $`0\lt\eta\le1/20`$. The resulting limit is

```math
\lim_{\eta\downarrow0}\lim_{m\to\infty}
\frac{T_m(\eta)}{m\log_3(1/\eta)}=1 .
```

This review concerns the unrestricted measurement menu in `sb-check-reads`. I pinned all nine files of [the parent](https://github.com/amcnamara/research-complexity/blob/8c88e37de08123fb8dfe77db6c79d35b0d45ee7d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/results/sb-pair-reads.json) at `8c88e37de08123fb8dfe77db6c79d35b0d45ee7d`, inspected the bytes with `git show` and verified their digests. The [forecast](https://github.com/amcnamara/research-complexity/blob/8c88e37de08123fb8dfe77db6c79d35b0d45ee7d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-pair-reads/prediction.md), [return](https://github.com/amcnamara/research-complexity/blob/8c88e37de08123fb8dfe77db6c79d35b0d45ee7d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-pair-reads/return.md) and restricted comparisons give context. The verdict covers only the assigned statement, including the order of limits.

**Prior exposure.** This is a reused CHECK session. I had reviewed eleven statements in this run through the polynomial private pair construction. I knew the earlier table prediction and entropy arguments and had seen the sprint's noisy observation questions, program material and related searches. I had no identified prior review of this exact limit. I froze that exposure and my first falsification test before the pin. My test was to try sharing read evidence at both endpoints, challenge the inference from an efficient report to local information, and check the hard cap and feasible block lengths separately.

## Model and result

Write $`H_2`$ for binary entropy in bits. Set

```math
L=\log_3(1/\eta),\qquad q=\lfloor m(1-H_2(1/3)+\eta)\rfloor .
```

The word and index are fixed before coins and read noise. The observer has no index. Each adaptive query returns one bit or the XOR of two distinct bits, flipped independently with probability $`1/4`$ even on repeats. Work and descriptions are free. All coins are independent of inputs and read noise. The only information reaching the late reader is the fixed report of at most $q$ bits including control, public coins and index. Error is at most $`1/3`$ per word and index. Charge the maximum number of reads over all paths and coins.

I get the following bounds for $`t(\eta)=\lim_{m\to\infty}T_m(\eta)/m`$ as the slack decreases. The lower bound uses a degree cutoff at each leaf. The upper bound uses sequential tests around a cycle and a retry on inconsistent answers.

```math
L-4\log_3(1+L)-O(1)
\le t(\eta)\le L+2\log_3(1+L)+O(1).
\qquad (1)
```

The parent gives a sharper logarithmic loss in its lower bound. Either bound suffices for the leading constant.

## Necessity from the report

### A distance moment

For the converse use an independent uniform word $X$. Fix all random tapes apart from the read noise, coupling reader coins for different possible indices with the correct individual laws. One may sample a reader function for all indices in advance using its random tape. The distribution of each individual answer is unchanged. For any finite read cap the resulting deterministic trees and reader functions have finitely many types. Average over the tapes below.

At a leaf $z$ including the tapes and transcript, let $Y$ be the vector of all reader answers for the one report. Write $`d=d(X,Y)`$ for the Hamming loss. Let $Z$ denote the random leaf and define

```math
A_z=\mathbb E[2^{-d}\mid z],\qquad
K_z=\ln A_z+(\ln2)\mathbb E[d\mid z].
```

At fixed tapes there are at most $`2^q`$ possible answer vectors. For each fixed vector $y$, $`\mathbb E_X2^{-d(X,y)}=(3/4)^m`$. Summing over all vectors bounds the expectation for the selected vector, including any dependence on the word via the reads. Jensen's inequality and $`\mathbb E d\le m/3`$ now give

```math
0\le \mathbb E K_Z
\le q\ln2 + m\ln(3/4)+(m/3)\ln2
\le m\eta\ln2 .
\qquad (2)
```

This is the same finite budget as in the [pinned converse](https://github.com/amcnamara/research-complexity/blob/8c88e37de08123fb8dfe77db6c79d35b0d45ee7d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-pair-reads/converse.md). Dividing each posterior mass by $`A_z`$ and multiplying it by $`2^{-d}`$ makes the divergence from the original posterior to the resulting distribution exactly $`K_z`$.

### What one transcript can certify

Let $`V_i`$ sum the correctness signs of all reads incident to position $i$, counting correct replies as $`+1`$ and errors as $`-1`$. At fixed tapes, the query and decision to continue at any prefix are determined. The likelihood ratio of a terminal path under $x$ to its likelihood under $x$ flipped at $i$ is $`3^{V_i(x)}`$. All branches have positive probability under either input. In particular

```math
\mathbb E[3^{-V_i}\mid X=x,\text{tapes}]=1 .
\qquad (3)
```

Indeed, after multiplication one is summing the terminal path masses under the flipped word. No stopping-time approximation is needed.

At this leaf join every pair queried at least once. Choose any independent set $S$ of this graph and reveal the true values outside $S$. For this fixed path every likelihood factor is constant or depends on just one remaining bit. With the uniform prior this gives a conditional product distribution. The argument uses the entire path, so the graph may depend on previous answers. For $`i\in S`$ let $`p_i`$ be the conditional probability of a wrong answer and $`r_i=3^{-|V_i|}`$. The magnitude is fixed given the outside word since flipping $i$ interchanges the two likelihoods. Then

```math
p_i(1-p_i)=\frac{r_i}{(1+r_i)^2}\ge r_i/4 .
```

Writing $a$ for $2$ raised to minus the outside loss, the conditional distance moment is $`a\prod_{i\in S}(1-p_i/2)`$. Take the logarithm after averaging over outside words. By concavity this is at least the average logarithm. The term $`\ln a`$ cancels against the outside part of the expected loss in $`K_z`$. Thus

```math
K_z\ge
\mathbb E\left[\sum_{i\in S}
  \big(\ln(1-p_i/2)+p_i\ln2\big)\ \middle|\ z\right]
\ge \frac1{64}\mathbb E\left[\sum_{i\in S}r_i\ \middle|\ z\right].
\qquad (4)
```

For the last step, the logarithm on $`[1/2,1]`$ has second derivative at most $`-1`$. Its Jensen gap on a variable taking $1$ and $`1/2`$ with probabilities $`1-p,p`$ is at least half the variance, or $`p(1-p)/8`$. This gives even the parent's factor $`1/32`$. [ReadGap.lean](ReadGap.lean) proves (4) with $`1/64`$ using a square-root bound on the log remainder. It checks either ordering of the posterior odds and the weighted mixture over all outside words. The conditional product moment is an explicit hypothesis of the Lean result.

### Avoiding a simultaneous charge on adjacent positions

Suppose the cap $T$ satisfies $`T/m\lt L`$, since otherwise the desired lower bound already holds. At each leaf discard positions of degree greater than $`k=\lceil L^2\rceil`$. Their fraction is at most $`2L/k`$ by counting edge ends. Greedily color the remaining graph with $`k+1`$ colors, in index order. Every color class qualifies separately for (4). No truth is used to select it.

For a uniform independent position $I$ and $`h=L-4\log_3(1+L)`$ we get, for large $L$,

```math
\begin{aligned}
\Pr(|V_I|\le h)
&\le 2L/k+64(k+1)3^h\,\mathbb E K_Z/m\\[0pt]
&\le 2L/k+\frac{64(k+1)\ln2}{(1+L)^4}
=O(1/L).
\end{aligned}
```

By (3), $`\Pr(V_I\le-j)\le 3^{-j}`$ for every positive integer $j$. The expected negative part is therefore at most $`1/2`$. Consequently $`\mathbb E V_I\ge \mathbb E|V_I|-1\ge h-O(1)`$. Let $N$ and $P$ count singleton and pair queries. Each fresh sign has conditional mean $`1/2`$ and is counted at one or two positions. Padding stopped paths with zero contributions up to $T$ yields

```math
\frac{T}{m}\ge\frac{\mathbb E(N/2+P)}{m}
=\mathbb E V_I\ge L-4\log_3(1+L)-O(1).
```

The lower bound concerns evidence given the other bits. It does not require the observer to recover the whole word. I also checked the parent's averaging step. Selecting positions that precede all their neighbors in an independent random order gives each charge the factor $`1/(1+d_i)`$ at a leaf of degrees $`d_i`$. Applying Jensen to the exponential and then the logarithm of the degree factor costs at most $`\log_3(1+2T/m)`$. The sign correction above applies to that route as well.

## Sufficiency by checking a path against one closing edge

### Sequential observations

To estimate any allowed noiseless reply, keep reading it until the difference between counts of zeros and ones has magnitude $a$, a positive integer. Choose the majority. In signs relative to the truth this is a walk stopped at $`\pm a`$. Any run of $`2a`$ correct replies suffices from a live state, giving a geometric tail in batches and finite second moment. Negating all replies pairs every terminal path at $`+a`$ with one at $`-a`$ of probability $`3^{-a}`$ times as large. The error and mean duration are therefore

```math
e_a=\frac1{1+3^a},\qquad
\mathbb E\tau_a=2a(1-2e_a)\le 2a .
```

For the duration identity, sum the mean sign $`1/2`$ times the probability of reaching each read and use the expected terminal displacement. The finite mean justifies the sum. Use fresh independent noise for each test. Concatenating these streams gives the specified independent read noise.

### Block error and cost

At fixed slack take

```math
b=\lceil L\rceil,\qquad
a=\left\lceil\frac12\log_3\frac{32(b+1)^2}{\eta}\right\rceil,\qquad
c=\left\lceil\log_3\frac{32}{\eta}\right\rceil .
```

For each block of $b$ bits take the cycle through a known zero, the bits in order and back to zero. Edges at the zero are singleton queries. The other edges compare distinct positions. Test each of the $`b+1`$ edge labels with threshold $a$. The first $b$ estimates give a tentative word by taking successive XORs. The closing edge checks its last bit.

A single wrong edge necessarily fails the check since the true labels XOR to zero. Hence an incorrect word passing the check requires at least two wrong edges. At every fixed word the edge errors are independent, so

```math
\begin{aligned}
\Pr(\text{wrong and accepted})
&\le\binom{b+1}{2}3^{-2a}\le\eta/64,\\[0pt]
\Pr(\text{retry})&\le (b+1)3^{-a}\le\sqrt{\eta/32}.
\end{aligned}
```

On failure remeasure each bit of that block separately at threshold $c$, with fresh noise. The additional error at any one position is at most $`\eta/32`$. For the $`u=m-bn`$ remaining positions after $`n=\lfloor m/b\rfloor`$ full blocks use threshold $c$ directly. No observer decision or retry indicator is sent.

Let $R$ be the uncapped total reads. The preceding estimates give

```math
\mathbb E R\le B=2an(b+1)+2c\left(bn(b+1)3^{-a}+u\right).
```

At fixed slack the block cost has uniformly finite second moment, since it is bounded by the sum using all the pre-generated retries. Blocks and leftover tests are independent for any fixed word. Thus $`\mathrm{Var}(R)=O_\eta(m)`$. Enforce the deterministic cap $`\lceil B+m\rceil`$ and send a fixed report on timeout. The uncapped experiment couples to this one until timeout, whose probability is at most $`\eta/32`$ for all sufficiently large $m$ by Chebyshev. The cap applies even on noise paths of probability zero. Its asymptotic cost per bit is at most

```math
2a(1+1/b)+2c(b+1)3^{-a}+1
\le L+2\log_3(1+L)+O(1) .
```

Here $`b=\lceil L\rceil`$ is constant in the inner limit, and $`c\sqrt\eta=o(1)`$ in the outer limit.

### One report with pointwise accuracy

Use a fresh public list of $`2^q`$ independent uniform binary words of length $m$, independent of the estimates. On completion send the $q$-bit index of a nearest word to the estimate, breaking ties by list order. The reader returns its requested bit of that word. This construction uses finitely many fair public bits, with no bound on the free local work.

Conditional on any particular estimate, XOR it into every list word. The resulting list is uniform and invariant under permutations of the coordinates. Choosing the first minimum-weight word preserves that symmetry. Thus each position has the same conditional probability of differing from the estimate, equal to the expected distance fraction. This applies even to a fixed leftover coordinate.

Set $`p=1/3-\eta/4`$ and $`j=\lfloor mp\rfloor`$. The probability of no list entry within radius $j$ is at most

```math
\exp\!\left(-2^{q-m}\binom mj\right).
```

The binomial probability at its mode $j$ for success probability $`j/m`$ is at least $`1/(m+1)`$, giving $`\binom mj\ge 2^{mH_2(j/m)}/(m+1)`$. On the interval from $p$ to $`1/3`$ the entropy derivative is at most two. Thus $`q-m+mH_2(j/m)\ge m\eta/2-O(1)`$ including the two floors. The miss probability is eventually at most $`\eta/32`$. For each fixed word and position the combined error, including the timeout report, is at most

```math
p+\eta/32+\eta/64+\eta/32+\eta/32\lt 1/3 .
```

This proves eventual feasibility and the upper estimate in (1).

## Inner limit and comparison with the pinned construction

At fixed slack let $`m_0`$ be a length beyond which every length is feasible, including $`m_0`$ itself. For any feasible length $d$, tile a large word by $k$ blocks of length $d$ and one block of length $`r\in[m_0,m_0+d-1]`$. Use a protocol for each block with fixed boundaries. The sum of the report floors is at most the floor for the whole word. The reader needs only the relevant substring, and each observer computation is independent of the requested index. Therefore

```math
T_m(\eta)\le kT_d(\eta)+\max_{m_0\le r\lt m_0+d}T_r(\eta).
```

The upper limit per bit is bounded by $`T_d(\eta)/d`$ for every feasible $d$. The lower limit is at least their infimum. This proves existence even if short lengths are infeasible. Dividing (1) by $L$ proves the assigned iterated limit.

I also checked the [parent's complete-graph construction](https://github.com/amcnamara/research-complexity/blob/8c88e37de08123fb8dfe77db6c79d35b0d45ee7d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-pair-reads/construction.md) directly. Each nonempty flip of size $s$ in a block changes $`k=s(b+1-s)\ge b`$ replies per round, including a full flip because of the zero anchor. For $`D=\lceil\log_3(16\cdot 2^b/\eta)\rceil`$ the chance of a wrong winner is at most $`3^{-D}`$ per rival by summing disjoint stopping prefixes under that rival, hence at most $`\eta/16`$ in total. At round $`r\ge2(1+\epsilon)D/b`$ one rival still blocking the truth requires a shortfall of at least $`rk\epsilon/(2(1+\epsilon))`$ from the mean of $`rk`$ independent signs for that rival. The one-sided bound is $`\exp(-rk\epsilon^2/(8(1+\epsilon)^2))`$ by the bounded-sign exponential moment. Union over rivals and summation give a finite second moment and leading expected cost at most $`(b+1)L`$ per block at fixed $b$. Independence is needed between blocks, with no independence requirement across rivals.

The parent's cap with an extra $m$ reads therefore works uniformly. Its fixed covering follows from the same volume estimate and a union bound over the cube. Its mask makes the transformed word uniform independently of the permuted position, so the mean mismatch fraction transfers to each fixed input and position. Approximating the permutation probabilities by a finite fair-coin law to within $`\eta/16`$ in total variation fits its margin. The cap and the index width are unchanged on every path. Finally taking the infimum over fixed block sizes after the limits is valid since each fixed block size yields its own upper bound on the same outer upper limit.

## Verification record

* [Adaptive controls](audit.py) cover every path of length at most three on three bits. I checked 1,885 paths, 29,545 conditional fibers and 73,976 comparisons with fixed answer vectors, using integer products for the moments and exponentiated log comparisons. A tree with stopping depths two, three and four, repeated reads and overlapping pairs gave unit reciprocal likelihood moments and total expected signed evidence $`93/32`$. I also tested 3,036 wrong tentative words in a fixed-round variant. Each wrong word disagrees on at least two edges of the anchored cycle.
* A small length fails even with noiseless information. At $`m=8,\eta=1/20`$ the floor permits one report bit. Translate one answer vector to zero and range over all 256 others. Under the uniform word the minimum mean distance fraction to the nearer vector is $`93/256\gt1/3`$. Fixing any random tapes gives such a pair, so randomization cannot meet the target. This explains why the remainder in the limit argument must itself be feasible.
* [Stopped walks](stops.py) solve the first-step recurrences for the error and the first two time moments at thresholds one through 40. The check sums 16,352 weighted patterns across 36 choices of block size and slack. It checks the probability of undetected errors, the retry probability, each position's risk and the mean cost bound before the hard cap.
* [ReadGap.lean](ReadGap.lean) verifies `site`, `meanLog` and `leaf`. The latter takes a conditional product moment, an outside-word distribution and the odds identities as premises. It proves the mixture inequality in (4). The proof uses `--trust=0` with warnings as errors on Lean 4.19.0. The only printed axioms were `propext`, `Classical.choice` and `Quot.sound`.
* I ran the pinned [control](https://github.com/amcnamara/research-complexity/blob/8c88e37de08123fb8dfe77db6c79d35b0d45ee7d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-pair-reads/control.py) and [replay driver](https://github.com/amcnamara/research-complexity/blob/8c88e37de08123fb8dfe77db6c79d35b0d45ee7d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-pair-reads/formal.py) on extracted bytes. The [four declarations](https://github.com/amcnamara/research-complexity/blob/8c88e37de08123fb8dfe77db6c79d35b0d45ee7d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-pair-reads/PairReads.lean) passed with the same axiom list. The [reported finite controls](https://github.com/amcnamara/research-complexity/blob/8c88e37de08123fb8dfe77db6c79d35b0d45ee7d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-pair-reads/verification.md) reproduced, including the pair of ratios $`17/16,35/32`$ demonstrating the danger of adding both adjacent charges. The finite minimax comparisons are outside the assigned verdict.

Replay the new controls from the checkout root with the pinned Mathlib build.

```sh
set -e
here=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-reads
python3 -B "$here/audit.py"
python3 -B "$here/stops.py"
pkgs="$HOME/Workspace/math/.lake/packages"
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
"$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" --trust=0 -DwarningAsError=true "$here/ReadGap.lean"
```

The deterministic tree reduction, conditional factorization, path probabilities, coding, stopping analysis, limit arguments and assembly remain hand proofs. The finite checks test concrete cases.

## Source comparison and decision

This section concerns attribution only. I used the nine pinned files for the parent claim. No external theorem about clustering or recovery is needed for the verdict.

[Yun and Proutière, NeurIPS 2019, equation (1) and Theorems 1–2](https://proceedings.neurips.cc/paper/2019/file/8fe04df45a22b63156ebabbb064fcd5e-Paper.pdf#page=2) study adaptive sampling for clustering. For two labels with probabilities $`3/4,1/4`$, both directed Bernoulli divergences are $`(\ln3)/2`$. With their weighted mean row sum one, the minimum row sum is at most one and the identity allocation achieves it. This accounts for the analogous numerical scale in the parent comparison. Their converse assumes local stability for a sublinear mistake target. The slack here concerns a report for a late question at fixed distortion.

[Kim and Chung, v2, Theorem 1](https://arxiv.org/pdf/2001.11775v2#page=5) treat strong recovery for independently sampled XOR queries. [Mazumdar and Pal, NeurIPS 2017, Section 3.3 and Theorem 5](https://proceedings.neurips.cc/paper_files/paper/2017/file/2131f8ecf18db66a758f718dc729e00e-Paper.pdf#page=7) consider approximate recovery under a model excluding repeats, using an AND query for binary labels. Here fresh noise on repeats is essential to the sequential tests. [Nitinawarat, Atia and Veeravalli, v6, Theorem 3](https://arxiv.org/pdf/1205.0858v6#page=6) give a controlled testing bound for expected duration. We still have to cap every path and fit the report.

[Kipnis, Rini and Goldsmith, v2, equation (20)](https://arxiv.org/pdf/1505.04875v2#page=6) give the indirect rate for a symmetric binary source with a fixed memoryless noisy observation. Substitution of $`1/4`$ noise and $`1/3`$ distortion yields $`1-H_2(1/6)`$ bits per source bit. Adaptive stopped pair observations have a different law, so that formula alone does not price this observer.

I searched the public, program and local semantic index for noisy parity reads, adaptive sampling, approximate recovery and indirect rate distortion. The search returned the parent and related singleton work. Public searches also linked the 2017 approximate recovery comparison. The discovery graph covered the 10 November 2026 S2AG CS snapshot with citing years from 2020, July 2026 Crossref to arXiv links and arXiv 316 through 25 December. I queried both directions under preprint and publication identifiers where available. The Yun and Proutière proceedings record had eight S2AG citations and zero references. The preprint and publication queries for Kim and Chung returned three and 35, for controlled sensing 84 and zero, and for the related expanded Mazumdar and Pal title 18 and zero. The indirect coding preprint had ten and zero, with no local ITW DOI match. I used the linked editions. Edition differences and incomplete citation coverage leave priority open.

**Decision.** Accept the iterated limit as evidence for the prediction obligation. The report inequality supplies the missing link to acquisition cost for these measurements. The argument does not decide a joint limit, the optimum under a fixed disjoint pairing or a general conversion for other models.
