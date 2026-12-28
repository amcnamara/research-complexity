# From separate constant error budgets to a power saving

CLOCK · [Decision](../../../../../../OBLIGATIONS.md) · [Separating tests](thresholds.md) · [Finite lemmas](Decode.lean) · [Experiments](decode.py)

**Main implication.** The [moving-table premise (1) of SYNTH](https://github.com/amcnamara/research-complexity/blob/a8dc7890e3ae043dc14ffbea661fef3810ab5882/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-census/clock.md#conditional-result) suffices for **inverse-polynomial average absolute error in the actual word fractions**, after shrinking the width and extra time exponents. Even a sufficiently small **constant** upper bound for the fraction of promised errors per table suffices. The decoder pays exponential time in the unary data length. The construction works for all source fractions and does not assume sparsity of the set of high ones. This implication concerns the original CLOCK machine syntax, independent of the graph compiler.

## Quantifiers

Use the [literal one-sided tape model](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language). Let $`I_N=[N,2N)\cap\mathbb Z`$ for dyadic $N$. On length $r$ and valid table $e$ let $`A_e(r,a)`$ count the words having **some** legal accepting history from tick zero through tick $`2^a`$ inclusive. The fraction is $`2^{-r}A_e(r,a)`$. A final illegal move never counts. Set

```math
 a_\eta(L)=\lfloor(1+\eta)\log_2(L+1)\rfloor .
```

For a positive rational $`\eta`$, let $`G_\eta`$ mean the SYNTH premise with this parameter. One deterministic machine on separated $`1^L,v`$ has total time $`2^{O(L+1)}`$ on all inputs. Its reply is forced to zero at fractions at most $1/3$ and to one at fractions at least $2/3$ for the table $v$ at $`(L,a_\eta(L))`$. In between, both replies are allowed. Let $`e_W(v)`$ be the fraction of positions $`L\in I_W`$ with a wrong forced reply. Then

```math
 G_\eta\colon\qquad \max_{v\ \mathrm{valid},\ |v|\le\eta\log_2 W}e_W(v)=o(1).
 \qquad (7)
```

Take the empty maximum as zero. The original choice is $`\eta=1/2`$. Denote by $`C_\eta`$ the weakening with the same maximum at most $`2^{-36}`$ eventually. No common set of correct positions or given onset is required. In particular $`G_\eta`$ implies $`C_\eta`$.

Suppose $`C_\eta`$. Fix

```math
 \tau=\min(\eta,1)/128,\qquad N=2^n,\qquad b=\lceil\tau n\rceil,\qquad q=2^b .
 \qquad (8)
```

Let $`|e|\le b`$, $`0\le a\le \lfloor(1+\tau)(n+1)\rfloor`$, and let $w$ be any binary string of at most $b$ bits, including empty. At each $`r\in I_N`$ write $`p_r`$ for the fraction of **all** words of length $r$ starting with $w$ and successful at $`(e,r,a)`$. Then one deterministic procedure given the shell in unary and these parameters computes dyadic estimates in $`[0,1]`$ with

```math
 \frac1N\sum_{r\in I_N}|\widehat p_r-p_r|\le 3/q
 \qquad (9)
```

for every sufficiently large shell and every such choice. The total time is $`2^{O(N)}`$, even to list results for all eligible parameters. The fractions in (9) are auxiliary computations in the proof. The unary graph batch will output only cumulative counts.

## Turning a row into forced replies

Let $`R=q^6`$, and for each $`i=1,\ldots,R`$ define a Boolean vector of length $N$ by

```math
 x^{(i)}_{r-N}=\mathbf 1_{\{p_r\ge i/R\}} .
```

For every $i$ and every map $F$ in [equation (1)](thresholds.md) build a **single literal table**. In the query shell $`W=8N`$ the table on a word of length $`L\in I_W`$ uses row $`(L-W)\bmod N`$. This repeats every row eight times in that table, independent of the word contents. We will infer its required probability without receiving any bits of $`x^{(i)}`$.

Use $`T=q^{20}`$ trials. On a uniform word of length $L$, take a mask of $2N$ bits and then $`2N+T-1`$ bits for consecutive overlapping windows of $2N$ bits each. The unused end is ignored, since $`4N+T-1\le8N`$ eventually. XOR each window with the common mask and project onto the first $r$ bits for the leaf with address $`r-N`$. For any two trial starts $`j\lt k`$ the masked words before projection are pairwise independent uniform. Given their target values and the bits before $k$, the bit at $`k+t`$ is successively determined by the earlier bit at $`j+t`$ and the targets, for $`0\le t\lt2N`$. This determines the mask and leaves all later bits free. See [the seed calculation](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/bit.md#from-a-seed-population-to-forced-replies). The two words can coincide. Trials count indices.

For this leaf the empirical fraction $`g_r`$ of words meeting both conditions has expectation $`p_r`$ and variance at most $`1/(4T)`$. Therefore

```math
 \Pr\{|g_r-p_r|\ge q^{-7}\}\le 1/(4q^6).
```

Call a label near at $i$ if $`|p_r-i/R|\le q^{-7}`$. For a row whose leaves avoid all near labels, a union bound over at most $`q^4`$ leaves gives failure probability at most $`1/(4q^2)`$ for reproducing **all** of their threshold bits. All leaves can use the same trial data. They do not have to be mutually independent.

The table tests the monotone tree $F$ at that row on the empirical bits $`\mathbf 1_{\{g_r\ge i/R\}}`$. At an internal gate it chooses exactly as many distinct child **occurrences** as the threshold and certifies each. At a chosen leaf it certifies exactly $`iT/R`$ distinct trial indices, checking the prefix $w$ and one legal history for the projected word at each. This integer is available because $R$ divides $T$. An ordered traversal with include or skip choices implements both selections. Its acceptance is equivalent by induction to truth of the empirical test, including when several leaves use the same length. No negative certificate, input census or guessed answer string is supplied. The check on physical time follows below.

Thus on clean rows each of the eight lengths forces the exact bit of $`F(x^{(i)})`$ for large $N$. If $`a_i`$ labels are near, at most $`q^4a_i`$ rows can touch one of them **in each map**. This uses the permutation at each leaf after the suffix is fixed. Alternatively one can average the contamination over suffixes and keep the full output of each schedule. The stronger individual statement holds here.

## One deterministic recovery

Take the majority of the eight replies, breaking ties to zero. The distance of this received string from $`F(x^{(i)})`$ is at most

```math
 2\cdot 2^{-36}+q^4 a_i/N .
 \qquad (10)
```

Indeed each wrong clean majority consumes at least four wrong promised replies among the $8N$ lengths. One may use a different error set for every map, threshold, source, exponent and word prefix.

Say a column $i$ is good if $`q^5a_i\le N`$. On such columns (10) is eventually strictly below $`2^{-33}`$. Minimize the largest distance to the reports over candidate Boolean strings of length $N$, separately for each $i$, using lexicographic ties. On every good column [separation](thresholds.md) guarantees fewer than $`N/q`$ incorrect labels. This decoder needs no input about goodness.

The near intervals for distinct columns are disjoint for $`q\gt2`$. Hence $`\sum_i a_i\le N`$, leaving at most $`q^5`$ other columns. Allow all $N$ labels to be wrong on them. Total erroneous cells are at most $`2NR/q`$. Average the reconstructed bits in each row over the $R$ columns. The average of the true bits is $`\lfloor Rp_r\rfloor/R`$, within $`1/R`$ of $`p_r`$. The triangle inequality yields (9). This handles both endpoints of the promise and arbitrary populations in the open middle.

## Paid sizes and clocks

A single fixed interpreter suffices for fixed $`\eta`$. Use the [arbitrary-input movement loader](https://github.com/amcnamara/research-complexity/blob/3b6ec94f00b16fc3c39725e16380c3006133f3b0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-common/loader.md#description-charge) at rate $`\nu\gt2/5`$ as in [SYNTH's literal count](https://github.com/amcnamara/research-complexity/blob/a8dc7890e3ae043dc14ffbea661fef3810ab5882/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-census/clock.md#literal-table-width). A payload of $P$ bits costs $`P/\nu+O(\sqrt P\log_2(P+2))`$ literal bits. This charge includes stationary auxiliary triples in the continuation. The successful loads all give the prescribed data and restore the input, and wrong moves at zero cannot reach the continuation. The load and listing are polynomial in $`P+1`$. We use the loader as a previously derived lemma.

Store the raw $e,w$ with lengths, the common exponent $a$, optional $n$ for a block check, the $6b$ bits of $`i-1`$, the list of arities and thresholds, and the fixed suffix from (6). Fixed-length fields use their full range. The input lengths and $a,n$ use $`O(\log(n+2))`$ bits with self-delimiting frames. For example frame the binary numerals by unary bit length, a zero and their bits. The same convention for the schedule length and its exponents still costs $`O(\log^2(n+2))`$. Thus

```math
 P\le (2+6+20)b+O(\log^2(n+2)),\qquad
 |v|\le70\tau n+o(n)\le \eta\log_2(8N)
 \qquad (11)
```

eventually and uniformly. No row, empirical bit or individual label length is stored. A word scan supplies $L$ and the position. Detect an invalid block and reject. Powers and floors for rational parameters use integer arithmetic. In particular for $`\eta=u/v'`$ one can compute $`a_\eta(L)`$ by taking the bit length of $`(L+1)^{u+v'}`$ minus one and dividing by $`v'`$ with downward rounding.

Use [one joint sequence of source rows](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/table.md#one-shared-row-sequence) per selected word. Accepting initially uses the empty sequence. Check the state sequence, replay the same list on each source tape with that tape's data, and test every read and every left boundary, including the last move. Test for acceptance through the final allowed tick and do not simulate a later tick. The [sequential scan cost](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/table.md#charging-the-sweeps) including initialization, input passes, clearing and resets is $`(N+2^a)\mathrm{poly}(n+1)`$ per trial, since $`L\lt16N`$ and all short fields are polynomial in $`n+1`$. This is one-sided multitape computation. The tree stack, counters and field construction can be kept on separate work tapes from the long trial data and source replay. Depth-first traversal stores only current positions, branch choices in progress and counts on the stack. No node stores its entire child vector.

The tree generation bound of [the finite comparison](thresholds.md#fitting-the-entire-family) and the $`q^4T`$ trial ceiling give a total branch time bounded by

```math
 \big(q^{12}+q^{24}(N+2^a)\big)\mathrm{poly}(n+1)
 =O\big(N^{1+25\tau}\mathrm{poly}(n+1)\big)
 =o(N^{1+\eta}).
 \qquad (12)
```

This includes failed paths. Consequently the physical inclusive deadline $`2^{a_\eta(L)}\gt(L+1)^{1+\eta}/2`$ allows the whole computation, while each internal test retains its original cutoff. The deterministic algorithm never evaluates the unknown leaf labels.

There are polynomially many maps, grid columns, descriptions, prefixes, exponents and lengths in use, since $`2^{O(\log^2(n+2))}=N^{o(1)}`$. Calls including unary input and reading the replies cost $`2^{O(N)}`$ by hypothesis. Each grid minimization uses at most $`2^N`$ trials with polynomial work per candidate even using sequential access. Enumerating a **single joint grid-valued vector** could cost $`2^{\Theta(N\log N)}`$. The independent column optimizations avoid that cost. Check size bounds, syntax and trial fit, returning defaults if they fail. These guards are eventually inactive and require no onset. Input scans after a unary length can stop beyond an explicit polynomial cap. All time bounds have one common exponent.

## Implication for the original gap question

Take $w$ empty. For $`r\in I_N`$ the exponent $`a_\tau(r)`$ takes at most three values in the range for (9). Compute estimates separately for these fixed values and reply one at estimate at least half. Every wrong promised reply costs at least $`1/6`$. For each valid $`|e|\le\tau n`$ there are therefore at most $`54N/q=O(N^{1-\tau})`$ mistakes in the shell. This is the **power** premise (ii) of the [closed shell review](https://github.com/amcnamara/research-complexity/blob/6ccfbedc43d44179fba6ece521f7cf8bd3cf1933/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-shell/review.md#scope-and-exposure) with both parameters $`\tau`$. In particular the review gives an independent route to the shell mean and, with further losses, a common exceptional set. Neither was used in the decoding.

[Decode.lean](Decode.lean) checks the separation implication against received strings, the leaf union bound and the column sum. [decode.py](decode.py) tried 256 messages and 344 maps on eight positions, with one edit per map covering every position in union. These small XOR threshold maps have minimum largest distance four in positions. Every minimizer was correct. This is a finite test of decoding on a different small family with the same leaf property. The script also checked 8,184 ordered pair counts, 148,566 grid comparisons including 37,434 near cases, and 708 column bounds. The table implementation, word interpretation, uniform bounds and asymptotic inference are hand arguments.
