# Removing positional erasure feedback by disclosing a small set of letters

**COINS · i20-coins-subfeedback · 20 December 2026.** For iid erasures, an initial word giving the mask count and $`o(\log n)`$ further bits about arbitrary positions can be removed. Conditional mutual information suffices in place of the extra length bound. The conclusion preserves vanishing TV even at interior budgets. A coalition theorem also gives a sublinear feedback example where this particular simulation method fails.

## Channel and claim

The observation reveals each input independently with fixed probability $`p\in(0,1)`$ and otherwise gives a blank. Write $A$ for the set of revealed positions, $`K=|A|`$ and $U$ for the external seed. Alice sees the input only. Bob sends a single word $F$ of worst length $`o(n)`$ to Alice before her fixed-length reply, then issues the reusable report. Both may randomize. Assume the feedback kernel depends on the seed and mask only. Bob may still use all observed input letters and his private coins to form the report. Require

```math
I(F;A\mid U,K)=o(\log n).\qquad (1)
```

**Claim.** The feedback can be removed with no extra seed, at most the sum of the wire lengths plus $`o(n)`$ bits sent by Alice and $o(1)$ additional report TV, uniformly over input words. Thus the limiting wire and seed budgets of the one-way model suffice. The allowed feedback includes all mask counts followed by an arbitrary positional statistic with $`n^{o(1)}`$ possibilities. With the same conclusion one may replace the perfect reveal by a letter sampled from any input-dependent row, keeping an explicit indicator and using independent draws at the sites.

This extends a different aspect of [observation-count removal](i20-coins-subfeedback.md) at `1b861fcba`, which allows arbitrary finite observation channels. Here the transmitted statistic need not be permutation invariant. We simulate a new mask with approximately the right **conditional distribution**, without requiring it to be the original mask. The actual report task tests only the report after averaging observations, seed and private coins.

## Forcing an increasing event

For the product law $`\mu_p`$ on subsets of $`[n]`$, suppose $E$ is increasing and $`\mu_p(E)\ge e^{-a}`$. For $`0\lt\epsilon\lt1/2`$ there exists a fixed set $S$ such that

```math
|S|\le C_p\frac{n(1+a+\ln(1/\epsilon))}{\ln n},\qquad \Pr(A\cup S\in E)\ge 1-\epsilon\qquad (n\ge 2). \qquad (2)
```

This is the greedy coalition argument of [Kahn, Kalai and Linial](https://doi.org/10.1109/SFCS.1988.21923). See also [Bourgain, Kahn and Kalai, pp. 2–4](https://theoryofcomputing.org/articles/v020a004/v020a004.pdf#page=2) for the uniform measure. Here are details to track the fixed nonuniform bias and the small starting mass.

Let $m$ be the current probability with some coordinates already forced, and $I_i$ the probability that switching the remaining coordinate $i$ changes the event, taking $I_i=0$ for pinned coordinates. Then

```math
\max_i I_i\ge c_p m(1-m)\frac{\ln n}{n} .
```

For a proof, put $`\delta=\max_i I_i`$. It suffices to consider $`\delta\le n^{-1/2}`$. On one Bernoulli variable the averaging operator $`T_\rho f=\mathbb E f+\rho(f-\mathbb E f)`$ satisfies $`\|T_\rho f\|_2\le\|f\|_{3/2}`$ for some fixed $`\rho\in(0,1)`$. Indeed on the unit sphere of the second moment the ratio $`(\|f\|_{3/2}^2-(\mathbb E f)^2)/\mathrm{Var}(f)`$ is positive off constants by strict convexity and extends at the two constants with limit $`1/2`$ by Taylor expansion. Use $`\rho^2`$ below its minimum. The estimate tensorizes by applying it in one coordinate at a time and using Minkowski to bound the outer second norm of inner $`3/2`$ norms by the outer $`3/2`$ norm of inner second norms.

Expand the indicator in the orthonormal products of standardized centered Bernoulli variables. On the other sites the difference between the two restrictions at $i$ is a zero-one function with mean $I_i$. Its coefficients are those containing $i$ divided by $`\sqrt{p(1-p)}`$ with $i$ removed. Applying the product inequality to this difference, whose squared $`3/2`$ norm is $`I_i^{4/3}`$, bounds the indicator's squared coefficients on sets of size at most $d$ containing $i$ by $`p(1-p)\rho^{-2d} I_i^{4/3}`$. The unrestricted sum over sets containing $i$ equals $`p(1-p) I_i`$. Hence

```math
m(1-m)\le p(1-p)\left(\rho^{-2d}\delta^{1/3}+\frac{1}{d+1}\right)\sum_i I_i .
```

Take $`d=\lfloor c\ln n\rfloor`$ with $c$ sufficiently small that $`\rho^{-2d}\le n^{1/12}`$. This proves the influence bound. Pinning the most influential coordinate to one raises $m$ by $`(1-p) I_i`$. Until $`m\ge1/2`$ it grows by at least a factor $`1+c'_p\ln n/n`$ per step. Afterwards the failure probability shrinks by a factor at most $`1-c'_p\ln n/n`$. This proves (2), with the trivial choice of all sites if necessary.

## From forcing to simulation

Given $U$, Alice draws $`(K,F)`$ from the original joint law. Their law is independent of the input, and the real mask remains independent. For a request $`w=(u,k,f)`$ of positive probability let $`\nu_w`$ be the ideal mask law conditional on that request. It lives on the $k$-element sets. Write $`\sigma_k`$ for the uniform law on these sets. The mean of $`D(\nu_w\Vert\sigma_k)`$ in nats is $`o(\ln n)`$ by (1). Also

```math
\Pr\{\Pr_{\mu_p}(|A|\ge K)\lt e^{-s}\}\le e^{-s}\qquad(s\ge0)
```

where the inner probability uses a fresh mask. This follows by taking the least offending count, if any. Thus for some deterministic $`b_n=o(\ln n)`$ tending to infinity, all but $o(1)$ of the requests satisfy

```math
D(\nu_w\Vert\sigma_k)\le b_n,\qquad \Pr_{\mu_p}(|A|\ge k)\ge e^{-b_n}.
```

Fix such a request. Take $`\epsilon=\epsilon_n\to0`$ so slowly that $`(1+b_n)/\epsilon=o(\ln n)`$. For **any** collection $H$ of $k$-element sets with $`\nu_w(H)\ge\epsilon`$, the binary divergence bound gives $`\ln(1/\sigma_k(H))\le(b_n+\ln 2)/\epsilon`$. Its increasing closure $`H^\uparrow`$ then has product probability at least

```math
\mu_p(H^\uparrow)\ge\Pr_{\mu_p}(|A|\ge k)\sigma_k(H) \ge\exp[-b_n-(b_n+\ln 2)/\epsilon] .
```

Indeed, given a large enough size, a uniformly chosen $k$-subset of the real mask is uniform over the entire layer. By (2), some $S$ of size at most a common $`s_n=o(n)`$ permits a subset of $`A\cup S`$ belonging to $H$ except with probability $`\epsilon`$.

To make **one** conditional simulator work simultaneously for all events, take the convex hull of the output laws obtained by choosing such an $S$ before observing $A$ and then outputting any subset of $`A\cup S`$ as a function of $A$. For any $`[0,1]`$ score on masks take an upper $`\epsilon`$ quantile $z$ under $`\nu_w`$, so mass at or above it is at least $`\epsilon`$ and mass strictly above at most $`\epsilon`$. The upper set of scores on the layer is a valid $H$. An attainable law scores at least $`z(1-\epsilon)`$ while the target scores at most $`z+\epsilon`$. Consequently the hull contains a law within $`2\epsilon`$ TV of the target. For example apply finite minimax to the target expectation minus the simulator expectation, maximizing over scores, minimizing over attainable mixtures. Total variation is the maximum difference over these scores.

Alice samples the pilot set $S$ in that mixture with her private coins. She sends its identity, the corresponding input letters, the count and feedback word, and her original reply together. Bob uses his actual mask and the conditional simulator given $S$ to draw the replacement mask. No index for a large mixture of functions is needed. Randomization among functions with the same $S$ is private to Bob, since the actual mask is independent of Alice. Every requested letter is available, so for perfect reveals the observation is determined. For noisy reveals he keeps the original samples where available and generates missing samples through their known rows. The selection used only masks, not observed letter values. Earlier private coins are conditioned as in [the count proof](i20-coins-subfeedback.md#model-and-result). Null requests and the exceptional $o(1)$ probability of bad requests may be completed arbitrarily.

The set description costs $`\log_2\sum_{j\le s_n}\binom nj+O(1)=o(n)`$ bits, the disclosed letters cost $`O(s_n)`$, and the count costs $`O(\log n)`$. Indexing the short feedback string costs at most its original worst length plus one bit. No seed is added. This proves the claim.

## A limit of advance disclosure

There is a deterministic mask feedback word of $`o(n)`$ bits for fair erasures with the following property. In any proposed simulation Alice chooses the word and a set $S$ of $`o(n)`$ positions independently of Bob's actual mask, allowing arbitrary dependence between these choices. Bob cannot synthesize the joint law of feedback word and mask by outputting a subset of the actual reveals augmented by $S$. In fact TV tends to one along the constructed lengths. This is a restriction on a simulation method. It is **not** an unrestricted one-way rate lower bound.

We use the finite set-family result of [Bourgain, Kahn and Kalai, *Influential Coalitions for Boolean Functions I*, abstract and Theorem 1.2 with the strengthening on page 3](https://theoryofcomputing.org/articles/v020a004/v020a004.pdf#page=1). In their notation $`J^+_S`$ is the probability, for a uniform set, that changing membership only on $S$ can reach the family. They give fixed $`c,\alpha\gt0`$ and families of density at least $`\exp(-N^{1-c})`$ on $N$ positions with $`J^+_S\le\exp(-N^\alpha)`$ for all $`|S|\le N/4`$. We need only arbitrarily large $N$. We may decrease $c$ to be below one. Their monotone replacement can be seen directly. In each coordinate move each unpaired set to the side including the coordinate. For a projection deleting that coordinate the number of distinct images stays fixed. For a projection retaining it the number cannot increase, since in each remaining fiber with just one occupied side the compression still leaves one side. Iterating until stable increases total cardinality of members at each nontrivial step while preserving family size. The final increasing family $E$ has no larger projection densities, which are precisely $`J^+_S`$. Hence

```math
\Pr(A_N\cup S\in E)\le e^{-N^\alpha}\qquad (|S|\le N/4)
```

for a uniform random subset $`A_N`$.

**Making rare families relevant to typical feedback.** Let $`m=\lceil N^{1-c/3}\rceil`$, $`n=N-m`$ and $`k_0=\lfloor n/2-m/8\rfloor`$. The layer of size $`k_0+m`$ has density in $E$ at least $`\frac12\exp(-N^{1-c})`$ for large $N$. Indeed layer densities are nondecreasing by inclusion coupling and the probability of larger layers is $`\exp(-\Omega(m^2/N))=o(\exp(-N^{1-c}))`$ by Hoeffding. For a uniformly chosen set of $m$ positions forced to one, the remaining $k_0$-layer has this density on average. Fix a choice with density at least that large and call the resulting increasing family on the other $n$ positions $D$. It has the same density lower bound at every larger layer. Yet for every $`|S|\le n/8`$ the probability $`\Pr(A\cup S\in D)`$ is at most $`e^{-N^\alpha}`$, by including the $m$ forced positions in the previous bound.

Take $`M=\lceil4n\exp(N^{1-c})\rceil`$ independent random permutations of $D$. For any fixed mask of size at least $`k_0`$ the probability of missing all of them is at most $`e^{-2n}`$. A union bound fixes a covering list $`D_1,\ldots,D_M`$. Feedback is the first containing index, with zero on failure. Its worst length is $`o(n)`$. The event

```math
F\ne0,\qquad A\in D_F
```

has probability tending to one by concentration of the fair count. Under any proposed simulator with $`|S|\le n/8`$, condition on the emitted index and $S$ before Bob sees the real iid mask. A synthetic subset of $`A\cup S`$ can be in the corresponding family only if $`A\cup S`$ itself is, by monotonicity. The conditional probability is at most $`e^{-N^\alpha}`$ uniformly. No union over the feedback alphabet is necessary.

Even allowing another $`d=\lfloor N^{\beta}\rfloor`$ arbitrary positions chosen **after** seeing the mask, for fixed $`0\lt\beta\lt\min(\alpha,1)`$, gives probability at most $`e^{-N^\alpha}\sum_{j\le d}\binom nj=o(1)`$ when the original pilot size is $o(n)$. Each union with a fixed extra set still has size at most $`n/8`$.

For uniform binary inputs this last estimate also rules out guessing the remaining labels in a restricted simulator. Suppose the index, pilot identities and all planning coins together are independent of the input and the actual mask, and only pilot labels plus $`o(d)`$ other input-dependent bits can be sent. Grant both sides all input-independent planning coins. Apart from the exceptional event just bounded, any synthetic mask passing the index test needs more than $d$ nonpilot actual blanks. For each possible further message, even after conditioning on the known letters and real mask, the probability all guesses are correct is at most $`2^{-d}`$. A union over $`2^{o(d)}`$ messages still gives vanishing probability. This concerns reproducing the mask together with its feedback index and valid letters. It does not cover an unrestricted coded message or a redesign that produces just the target report.

Thus advancing from (1) to every sublinear feedback word would require a different argument than containment after small advance disclosure. The obstruction uses feedback to single out a family of masks. It does not supply two different limiting rates for the same product report experiment.

## Reproduction

A randomized pilot set can be necessary even in the finite minimax step. On four positions let the target mask be uniform on $`\{1,2\}`$ and $`\{3,4\}`$, let the real reveal probability be one tenth and allow two pilot positions. Randomly choose the pilot to be the desired mask, attaining TV zero. For any fixed pilot the attainable overlap is at most $0.51$, by bounding availability of each pair separately and clipping at one half.

[Python](i20-coins-subfeedback-mask.py) checks all 65,536 set families on four positions for monotone compression, 384 layer tests including biased pinning and 108 finite quantile controls. [Lean](i20-coins-subfeedback-mask.lean) checks `MaskFeedback.threshold`, `pin` and `projection` using `propext`, `Classical.choice` and `Quot.sound`. The probability, minimax and asymptotic arguments are handwritten. The rare-family existence theorem is a literature input. Independent review of the transfer and priority are open.

```sh
python3.13 -B metrics/information-dec20/i20-coins-subfeedback-mask.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-subfeedback-mask.lean)
```
