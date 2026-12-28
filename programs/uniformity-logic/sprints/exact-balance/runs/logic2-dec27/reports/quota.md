# Recovering the excess over half with occasional quota crossings

Supervisor · Decision · 28 December 2026 UTC · conditional hand argument

**Receiving decision.** Retain SYNTH's quota test for the positive excess over half. A one-sided batch at each length suffices, and the direction can vary. The same conclusion tolerates crossings in both directions if the smaller expected excess has a bounded sum of powers. Even a positive density of lengths far **below** half is allowed. This last observation gives a different sufficient condition from the centered one in the [shared-reference handback](https://github.com/amcnamara/research-complexity/blob/d13218b8196cb20c058d86a8e760588f893aba67/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-center/reference.md). It does not resolve unrelated half sets or an increasing number of reference groups.

## Model and guarantee

Use [the fixed deadline](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one-deadline.md) and assume the [sparse-error premise and rank estimates](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/rows.md) and [short walk estimate](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/powers.md). Write $I=[N,2N)$ for integer lengths with dyadic $N$. For fixed valid table $e$ let $`p_r`$ be the fraction of binary words of length $r$ admitting an accepting path from time zero through joint transition $32N$, counted once. This is the deadline $`16\cdot2^{\lceil\log_2(r+1)\rceil}`$ throughout $I$. Assume one deterministic bit procedure with a common $`2^{O(r+1)}`$ time bound on unary length and description. For every fixed table its mistakes at fractions at most $1/3$ or at least $2/3$ have upper natural density zero. There is no assumed rate.

A fixed deterministic linear-time sampler on unary $N,r$ and a uniform $2N$-bit seed emits $k$ words of length $r$ and a quota $`c\in\{0,\ldots,k\}`$, where $k$ is any fixed positive integer. A uniformly chosen position has a uniform word and $`\mathbb E c=k/2`$. Let $Z$ be the number of successful positions, counting repetitions. Define

```math
 X=Z-c,\quad q_r=\Pr(X>0),\quad d(v)=(v-1/2)_+,\quad
 s_r=\min\{\mathbb E X_+,\mathbb E(-X)_+\}.
```

There is a single deterministic estimator with a common $`2^{O(r+1)}`$ bound on the same input, giving values $`v_r\in[0,1]`$. For each fixed table, sampler and positive integer $a$, along all blocks on which the sampler requirements hold and

```math
 \sum_{r\in I}\bigl(d(p_r)^a+s_r^a\bigr)\le C,
```

for fixed finite $C$, we have $`\max_{r\in I}|d(v_r)-d(p_r)|\to0`$. No sampler, power, bound or onset is supplied. Comparing $`v_r`$ with $7/12$ eventually answers every promised bit on these blocks. This does not estimate a general low fraction. If every fraction is at least half, take $`1/2+d(v_r)`$. A separately supplied complementary table meeting its own hypotheses gives the missing negative excess on common blocks.

## Why crossings are affordable

The marginal and quota identities give $`\mathbb E X=k(p_r-1/2)`$. The positive and negative expectations differ by that amount. Thus

```math
 \mathbb E X_+=k d(p_r)+s_r,\qquad
 d(p_r)+s_r/k\le q_r\le k d(p_r)+s_r .
```

Indeed the positive values are integers from one through $k$. Consequently the displayed sum condition is equivalent up to fixed constants to a bounded sum of $`q_r^a`$. For comparable batches $`s_r=0`$. A bounded number of exceptional lengths contributes bounded mass. Mere equality of means can leave $`q_r=1/2`$ at every length, as witnessed by testing a uniform word twice with quota one on a half set.

## A constraint valid even on dense blocks

The event $`X>0`$ has a positive witness. Choose $`c+1`$ distinct positions with paths on their words, rejecting when $c=k$. This costs a fixed linear number of joint steps, including the sampler, acceptance at time zero and the last tick. Apply the short walk to its $2N$-bit seed. A selection test on a shared $4N$-bit seed includes $r$ if this event occurs at all $a$ successive seeds. Its list $S$ satisfies $`|\Pr(r\in S)-q_r^a|\le C_a/N`$ uniformly. The walk bound uses only the event indicator. Dependencies between candidate lengths are harmless.

For each fixed positive integer $b$, let $`R_r=\Pr(r\in S,|S|\le b)`$ and $`T=\Pr(|S|>b)`$. Use the rank estimates for each cardinality through $b$ and each possible rank therein. Sum them to estimate $`R_r`$ and, with an independent word qualified by the **original** table, $`R_r p_r`$. Estimate overflow separately. These quantities have absolute errors tending to zero uniformly in $r$ for each fixed test. Denote the clipped estimates by $`\widehat R_r,\widehat D_r,\widehat T`$. Include two bounded local losses at grid value $v$ in the common fit.

```math
 |\widehat R_r v-\widehat D_r|,\qquad
 [d(v)^a-\widehat R_r-\widehat T]_+ .
```

The second loss is safe on every admitted block since $`d(p_r)^a\le q_r^a\le R_r+T+C_a/N`$. Both losses vanish uniformly at the rounded truth for each fixed test. Thus the weighted fit of the rank argument retains its earlier guarantees and makes both losses vanish uniformly at its output.

On the indicated blocks $`\mathbb E|S|\le C'`$ for a constant independent of $b$. Fix $`0\lt\epsilon\lt1/2`$ and choose $b$ in the proof so that $`T\le C'/(b+1)\lt\epsilon^a/4`$. If either positive excess is at least $\epsilon$, the second loss or the true bound forces $`R_r\ge\epsilon^a/2`$ eventually. The first loss gives $`R_r|v_r-p_r|=o(1)`$ uniformly. Otherwise both positive excesses are below $\epsilon$. This proves the claim.

**Cost.** Enumerate fixed samplers with explicit clocks and parameters alongside the rank tests with summable positive weights. Retain the first $N$ tests and the original compilation caps. Bound explicit repetition counts by $N$. Before admitting a new constraint, check formats, quotas and exact word frequencies by enumerating deterministic sampler seeds only. Even rescanning for each possible output word costs $`2^{2N+r}\mathop{\mathrm{poly}}\nolimits(N)`$ per length under a fixed polynomial simulation cap admitting each fixed sampler eventually. No membership tests of $e$ enter validation. Failed checks give zero loss on the whole block. The remaining fixed tests compile to the same signed rows at lengths $`8N+t`$ for $`0\le t\lt N`$, with the additional independent word taken from the separate $2N$ data bits. Grid calls cost at most $27N$ in unary length. Optimize on the mesh of step $1/N$ by trying all attained maximum local costs and minimizing map costs coordinate by coordinate under each cap, as in the rank argument. Polynomially many exact rational operations of polynomial bit size suffice. Omitted fixed tests eventually fit on all blocks where their requirements hold.

## A single easy control

For $`N\ge2`$ accept every word at $r=N$, the first-bit half at other even lengths and no words at odd lengths. Length, parity and the power-of-two test can be checked in linear time by successively halving a unary tally. Use paid grouping for the fixed clock. Both the original sum of positive powers of the fractions and the sum of powers of their absolute deviations from half grow linearly for every fixed power.

Take quota one. Pair the prefix of length $r$ with its first-bit flip, except repeat it unchanged when the last $`\log_2 N`$ bits of that prefix are zero. These positions exclude the first bit. The second word is a permutation of the first, so both marginals are uniform. At ordinary even lengths $`s_r=q_r=1/(2N)`$ with crossings in both directions. Odd lengths have $`q_r=0`$, and $`q_N=1`$. Hence the sum of the exceedance probabilities is below $5/4$. This control separates the sufficient conditions on blocks. Its promised bits are also directly accessible by arithmetic.

[Quota.lean](Quota.lean) checks the unnormalized minimum identity and the retained-mass bound from their scalar hypotheses. [quota.py](quota.py) checks 30,737 finite laws, all prefix outputs in the blocks starting at two, four and eight, and the identical-copy control. Run with Python 3 and the checkout Lean toolchain with cached Mathlib on the search path at trust zero. The estimator transfer is a hand proof conditional on the cited inputs. Neither independent review nor priority is claimed. No unrestricted size algorithm follows.
