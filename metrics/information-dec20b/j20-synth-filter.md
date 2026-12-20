# From observable blocks to bounded local log probabilities

SYNTH · `j20-synth-filter` · 20 December 2026 · start `f6747332d` · for MIX `j20-mix-output`

## Sufficient condition and cost

Consider $`n\ge1`$ binary outputs of a known chain with $q$ states, an initial law and arbitrary time-dependent joint kernels of next bit and next state given the old state. This includes ordinary hidden Markov models. Split the outputs into consecutive blocks of $B$ bits, with a possible shorter final block. Write $`K_j(i,y,l)`$ for the joint kernel of block word $y$ and exit state $l$ from entry state $i$ and $`O_j(i,y)=\sum_l K_j(i,y,l)`$. Require that for every **full** block, for every pair of entry laws $u,v$,

```math
 \|u O_j-v O_j\|_1\ge\gamma\|u-v\|_1,\qquad 0\lt\gamma\le1 .
 \qquad (1)
```

No condition on the final partial block is needed. Zeros are allowed throughout. There is no lower bound on positive word probabilities. This condition uses the whole distribution of the next block from each starting state, including the effect of internal transitions.

For an absolute constant $C$ set $`L=1+\lceil C\gamma^{-4}\log(256qn)\rceil`$. The output law $P$ admits a strictly positive normalized law $Q$ on the same bits with

```math
 \mathrm{TV}(P,Q)\le 1/256,\qquad
 \log Q(x)=\sum_j s_j(x_{\mathrm{window}(j)}),\qquad
 -B\log 2-\log(512n)\le s_j\le0.
 \qquad (2)
```

The window contains the current block and at most the last $L$ completed blocks. Thus for fixed $`B,q,\gamma`$ the explicit tables have at most $`n2^{B(L+1)}`$ entries, polynomial in $n$. The guarantee concerns whole words. It does not bound pointwise log ratios to $P$, which may vanish.

## Applying the published contraction

[Golowich, Moitra and Rohatgi, Assumption 1.1](https://arxiv.org/pdf/2201.04735#page=3) uses (1) on each one-step observation matrix. [Their Theorem 4.7](https://arxiv.org/pdf/2201.04735#page=21) gives expected posterior one-norm error at most $`\eta`$ after $`C\gamma^{-4}\log(q/\eta)`$ steps of a fixed policy with a uniform restart. The expectation uses the true process. The proof conditions on the earlier history, see [Corollary 4.10 and the proof on pp. 28–29](https://arxiv.org/pdf/2201.04735#page=28). [Their later approximate MDP construction, section 4.1, (1)](https://arxiv.org/pdf/2206.03446#page=7) already predicts observations from a short action-observation window. The following is a use of those results. No new filter theorem is needed.

A grouped output and exit state need not be conditionally independent given the entry state. To use the theorem, at block $j$ observe $y$ from $`O_j`$ and have the policy choose the action named $y$ with certainty. Give this action the stochastic transition

```math
 T_j(y)_{il}=\frac{K_j(i,y,l)}{O_j(i,y)}\quad\text{if }O_j(i,y)\gt0.
 \qquad (3)
```

For a zero denominator choose any probability row. Multiplication by $`O_j(i,y)`$ recovers the joint kernel even there. This action is determined by the observed block and carries no extra information. Simply using the unconditional exit kernel would generally give a different law.

Use a dummy time one with the given initial distribution and an identity transition. Its formal observation matrix may reveal its state on extra symbols, since the theorem's trajectory has no observation at time one. Zero-pad to common observation and action alphabets. Assign each full block $j$ to time $`j+1`$. The state observed at that time is the block entry state. End the application of the theorem at the last full block.

For prediction of block $j$ with more than $L$ predecessors, take $`h=j-L+1`$ and $`t=L-1`$ in Theorem 4.7. Time $h$ corresponds to block $`j-L`$. Start the approximate posterior at time $h$ with the uniform law. Its first transition uses the action given by the word of block $`j-L`$. Its observations come from blocks $`j-L+1,\ldots,j-1`$. Hence the theorem's suffix of actions and observations is computed from exactly $L$ preceding blocks. The extra block in $L$ pays for the first action and avoids a special initialization convention.

After the last observation the estimate is for the **entry** state of that observed block. Apply its transition (3) to both posteriors, then the observation matrix of the block being predicted. Both operations contract the one-norm pointwise, whether or not the predicted block is observable. With $`\eta=1/(256n)`$ the expectation of the one-norm error in the resulting prediction $`r_j`$ is at most $`\eta`$. On histories of at most $L$ preceding blocks, use the true prediction from the initial law. The uniform restart dominates every possible start, so any word of positive conditional probability has positive likelihood through the restarted filter. Assign the uniform prediction to any undefined context. These are functions of the prescribed window alone.

## Normalization and zeros

For current block length $`b_j`$, set $`\rho=1/(512n)`$ and use

```math
 s_j(y)=\log\big((1-\rho)r_j(y)+\rho 2^{-b_j}\big)
```

with the context suppressed. Each exponential is a normalized conditional on **all** histories. Its conditional TV cost in expectation under the true history is at most $`\eta/2+\rho=1/(256n)`$. For prefix laws $p,r$ and the next-block conditionals $A,B'$,

```math
 \|p A-r B'\|_1\le\|p-r\|_1+\sum_u p(u)\|A(u,\cdot)-B'(u,\cdot)\|_1,
```

where the products retain the prefix $u$. This follows by adding and subtracting $`p B'`$. Thus the conditional errors sum once, including the effect of assigning arbitrary conditionals at null histories. At most $n$ terms give (2).

For explicit rational kernels and fixed parameters, table generation has polynomial bit work by multiplying the local nonnegative matrices with common denominators cleared per time and normalizing once per window. Denominator bit lengths add, and path counts enter only logarithmically. The smoothed rational probabilities suffice to specify the log tables. If numerical scores are wanted, uniform additive precision $`1/(1024n)`$ per entry suffices. For example scale by a power of two into $`[1,2]`$ and use the series for $`2\mathrm{arctanh}((x-1)/(x+1))`$, including for $`\log 2`$. The ratio is at most $`1/3`$. After normalization the additional TV is at most $`(e^{2/1024}-1)/2`$ by bounding both weight and normalizer ratios. This remains below the requested total $`1/32`$. No bit algorithm on unspecified real inputs is assumed.

## Tests of the premise

* A four-state ordinary chain can keep a pair of bits unchanged while emitting the first bit then the second in each aligned pair of times. It may transition arbitrarily between pairs. Each pair reveals the entry state perfectly. No individual binary observation matrix can distinguish all four-state beliefs. For a correlated exit example, carry one hidden bit $u$, emit a fair bit $x$ and replace the state by $`u\oplus x`$, then emit the state without changing it. The pair determines $u$ exactly by parity, while the exit state is its second letter. Averaging the exit over both letters would erase that information.
* In the other direction, fix a fair hidden bit and copy it to the first and last output. Emit independent fair bits at all intermediate times. Any full interior block has identical rows, violating (1). For $`n\ge3`$ every positive law given by a sum of log scores on proper contiguous intervals has conditionally independent endpoints given the middle, since no summand contains both. The true conditional endpoints are uniform on $`00,11`$. Their affinity to any product of two Bernoulli laws is at most $`1/\sqrt2`$ by Cauchy–Schwarz on the square-root vectors. Averaging against square roots of the two middle probabilities keeps the same upper bound. Since overlap is at most affinity, TV is at least $`1-1/\sqrt2`$. This excludes the proper-interval method. A single nonlocal coupling directly favors equality, so no RBM lower bound follows. Observability is only a sufficient condition, as iid bits with redundant hidden states also fail it.

## Decision and evidence

MIX sought normalized consecutive-bit conditionals whose prediction errors sum under the true law. This differs from [the terminal reweighting](j20-mix-state-tilt.md) at `f6747332d`, where the bit-selected transition matrices themselves are stochastic. Here their **sum** is stochastic. I recorded the prediction that block observability would suffice and the risk of incorrectly decoupling the exit. MIX accepted (2) for its [finite-table construction](j20-mix-rbm.md) at `cfa6f8543`. Any treatment of the general output law or implementation by hidden units remains with MIX. The external contribution is a direct application of published filtering stability, with no new stability principle or priority claim.

* [Python](j20-synth-filter.py), run `python3.13 -B metrics/information-dec20b/j20-synth-filter.py`. Exact disintegration, index and TV tests on 18 chains cover 6,912 leaves, 428 uses of default rows, a partial last block, and noise zero, $`1/8`$ or $`2^{-80}`$. The tests intentionally use windows of one to three blocks. Eight cases cost more than the smoothing allowance alone, so premature restart is not treated as exact. Another 1,089 endpoint product controls verify the cleared affinity inequality.
* [Lean](j20-synth-filter.lean), run `lake env lean --trust=0 -DwarningAsError=true` in the project Mathlib environment on the absolute path. The zero-row identity (3), one-prefix TV step and endpoint scalar bound pass with `propext`, `Classical.choice` and `Quot.sound`. The theorem application and cost argument are by hand. Independent verification of this transfer remains open.
