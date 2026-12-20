# Exact normalization for signals reconstructed at ordered observations

TIMING · `j20-timing-inclusion` · 20 December 2026 · following [the common posterior](j20-timing-inclusion-base.md) and [the paired test](j20-timing-inclusion-pairs.md)

**A single first message can serve all prescribed membership signals in product TV at the normalized information price, if Alice's observations are ordered by degradation.** The labels she must reconstruct may be mutually incomparable. The lower bound needs only a correct *mean empirical triple*, separately on a positive-mass event for each demand. These events may be disjoint. The formula takes the least common dominating binary experiment of all demands up to each level.

This gives an exact receiver-to-wire implication in the report problem whenever these reconstructible signals also support the required continuations. A paired reply shows why that last property cannot simply be assumed of the original first record.

## The experiment

Bob has any binary word $`s^n`$ of weight $`l_n`$, where $`l_n/n\to\rho\in(0,1)`$. Bob sends one message before learning which test will be used. Independent shared randomness is unlimited and each party may use independent private randomness. The observation channels have finite alphabets. Couple them at one site by

```math
 S=Y_{d+1}\longrightarrow Y_d\longrightarrow\cdots\longrightarrow Y_1,\qquad
 P(S=1)=\rho .
```

Only the conditional rows $`P_j(y\mid s)`$ of each $`Y_j`$ matter. Each of finitely many demands $a$ at level $j$ prescribes a label channel $`K_{ja}(t\mid s)`$ on a finite alphabet. Different demands use the same first record, comprising the public seed and Bob's message. The recipient knows the demand and sees just that level's observation word. The labels for different demands need no prescribed joint law.

Compare two tasks.

**Weak task.** Use uniform membership of the specified weight and product observations given membership. Alice estimates a label word from the first record and her observations. For each demand separately there is an event $E$ of probability at least $`\beta-o(1)`$, $`0\lt\beta\le1`$, under which the triple at a fresh uniform independent site has law tending to

```math
 P_S(s) P_j(y\mid s) K_{ja}(t\mid s).
 \qquad (1)
```

The event can inspect all the variables except the fresh site index and need not be observable by the players. This requirement follows, for example, from probability at least $`\beta-o(1)`$ that the empirical table is within vanishing TV of (1). It also follows from whole-word joint overlap at least $`\beta-o(1)`$ against product labels given membership, with observation included. Indeed retain the pointwise overlap with fresh randomness and use concentration of the ideal empirical table. Charge first information at the fixed recipient input as in [`e98782f44`](j20-timing.md#model-and-comparison). The charge is the supremum of first-record information over all membership priors with recipient data fixed, including inputs outside the observation support. Observation channels govern the performance tests. We use only its lower bound $`I(S^n;J)`$ under uniform membership for the first record $J$.

**Strong task.** At each fixed membership and observation pair of empirical table tending to $`P_S P_j`$, Alice's label law after averaging coins approaches the product of the prescribed rows in whole-word TV. More precisely this holds uniformly on any given sequence of shrinking empirical neighborhoods, with the protocol allowed to use that sequence. Charge worst-path reverse bits including framing. There are no further messages.

One may instead demand worst-case membership with product observations and measure joint TV of observation and labels. The strong construction supplies this by choosing a neighborhood shrinking sufficiently slowly. The weak test still applies.

## The price

Represent an experiment from $S$ by the law $`\mu`$ of the posterior $`q=P(S=1\mid T)`$ at its output $T$. Write

```math
 C_\mu(z)=\int(q-z)_+\,d\mu(q),\qquad
 A_j(\mu)=I(S;T\mid Y_j)
```

where $T$ is conditionally independent of the observations given $S$. Let $`\nu_0`$ be the uninformative point mass at $`\rho`$. For $`1\le j\le d`$ take the law $`\nu_j`$ determined by

```math
 C_{\nu_j}(z)=\max\left\{(\rho-z)_+, \max_{\ell\le j,\ a} C_{\mu_{\ell a}}(z)\right\},
 \qquad (2)
```

where $`\mu_{\ell a}`$ is the posterior law of the prescribed label. Omit an empty maximum. This is a convex piecewise linear function, equal to $`\rho-z`$ on the left of zero and zero on the right of one. The upward jumps of slope, including endpoint jumps, give a probability law of mean $`\rho`$.

For all demands together set

```math
 R=\sum_{j=1}^d [A_j(\nu_j)-A_{j+1}(\nu_j)]
   =\sum_{j=1}^d [A_j(\nu_j)-A_j(\nu_{j-1})].
 \qquad (3)
```

**The minimum weak-task information rate is $`\beta R`$. The minimum strong-task wire rate is $R$.** For the latter minimum take joint TV with product observations or, equivalently here, shrinking neighborhoods containing those observations with probability tending to one. The strong upper bound also holds on smaller neighborhoods. For the weak upper bound use public activation with probability tending to $`\beta`$ and constants otherwise. Consequently the weak optimum is unchanged if the full supremum over sender priors is replaced by information at uniform membership. The lower bound for strong wires follows by using the weak test at one, since first information is at most the bit bound up to a constant for variable lengths.

The relevant binary comparison is [Bertschinger and Rauh, v1, Propositions 15–16](https://arxiv.org/pdf/1401.3146v1#page=8). For detail, one law dominates another in convex order exactly when all its $C$ values are larger at equal mean, by representing piecewise linear convex functions as affine functions plus nonnegative combinations of these hinges. The [finite transport argument](j20-timing-inclusion-base.md#selecting-the-two-tails) at `fc5117ec5` then realizes the smaller experiment by postprocessing the larger. Thus (2) gives the least common dominating experiment. This requires binary membership, with no binary requirement on any observed or estimated alphabet.

[`5303ff49a`](j20-synth-bands.md) bounds the first price for prescribed dyadic reveals under separate whole-word overlaps along a binary symmetric chain. [Tian and Diggavi, v2, Theorem 1 and (13)](https://arxiv.org/pdf/cs/0605001v2#page=6) use a prescribed distortion and a receiver order by degradation. Here the weak hypothesis allows separately selected empirical laws and different, even incompatible, label experiments at one receiver. The extra step is to extract a **single dominating experiment** at each level at the original aggregate price.

## Extracting all demands at once

For each demand thin its event to mass $`\beta_n\to\beta`$ common to all demands, preserving its conditional law. For the next argument use the **unconditioned** probability laws. Couple observation words by the displayed chain independently per site given membership, independently of the first record at fixed membership. For each demand $`\widehat T^n`$ denotes its estimate. Before giving the event,

```math
 I(S^n;\widehat T^n,E\mid J,Y_j^n)\le1
```

by the decoder's information and the entropy of the event bit. This holds for arbitrary private randomization. Augment $J$ to $W$ by a common set of fixed membership pins. While for any demand a bit has conditional information above $`n^{-1/2}`$ about that demand's pair $`(\widehat T^n,E)`$ given the current record and its full observation, pin the bit. The sum of the block informations drops by at least that threshold by the chain rule. The number of pins is $`O(\sqrt n)`$ for the fixed family. The actual estimators ignore them.

Use a fresh uniform site $I$, suppress its subscript on individual letters, and put

```math
 U_j=(I,W,Y_{j,-I}),\qquad
 \lambda_j^{(n)}=\mathcal L\big(P(S_I=1\mid U_j)\big).
 \qquad (4)
```

The mean of each law is $`l_n/n`$. At a fixed level the **same law** works for every demand. Each law dominates all earlier ones in convex order, since the other observations can be degraded coordinatewise. The current observation is generated from $S$ independently of $`U_j`$ under the original law.

### Freeze one observed symbol

First handle levels with a symbol $`y_*`$ having positive probability at both memberships. Pinning gives

```math
 I(S;E,\widehat T\mid U_j,Y_j)\le n^{-1/2}.
```

Replace the conditional kernel of $`E,\widehat T`$ by its kernel given $`U_j,Y_j`$ only. This changes the joint law by $`o(1)`$ in TV by Pinsker. In the replacement kernel at $`Y_j=y_*`$ define the **subprobability** vector

```math
 k_t(u)=P(E=1,\widehat T=t\mid U_j=u,Y_j=y_*).
```

Since $`Y_j`$ is independent of $`U_j`$ given membership, (1) gives

```math
 P_j(y_*\mid s)\sum_u P(S=s,U_j=u) k_t(u)
 = \beta_n P_S(s)P_j(y_*\mid s)K_{ja}(t\mid s)+o(1).
 \qquad (5)
```

Here $`P_S`$ on the right uses the limiting density. Integrals may replace sums for general seeds. Divide by the fixed positive factor for each $s$. Thus a subexperiment of (4) has the prescribed state and label masses scaled by $`\beta`$, in the limit. Directly conditioning on the event before omitting the current observation could bias that observation. The proof avoids doing so.

For $`z\ge\rho`$, test with the positive part of the posterior minus $z$. The sum over labels of the positive parts of their one masses minus $z$ times their total masses is bounded by $`C_{\lambda_j^{(n)}}(z)`$, since $`\sum_t k_t(u)\le1`$. For $`z\lt\rho`$ use the opposite positive part, giving the same comparison after subtracting the uninformative baseline. Pass on a common subsequence to limits $`\lambda_j`$. As these limits still dominate all previous levels, taking the maximum in (2) yields

```math
 C_{\lambda_j}(z)-(\rho-z)_+
 \ \ge\ \beta\big[C_{\nu_j}(z)-(\rho-z)_+\big].
 \qquad (6)
```

At the first level without a shared symbol the observation determines membership. The prices $`A_j`$ there and at all later levels are identically zero. Relation (6) is needed only for the preceding levels. The signals at fully informative levels can still be transmitted at rate zero with arbitrarily small slack.

### Charge the joins to the one first word

For any experiment with posterior law $`\mu`$, the functional $`A_j(\mu)-A_{j+1}(\mu)`$ is the expectation of a continuous convex function of the posterior vanishing at $`\rho`$. Indeed by degradation it equals $`I(T;Y_{j+1}\mid Y_j)`$. The integrand at $q$ is the divergence of the finer observation law at prior $q$ from its law at prior $`\rho`$, minus the corresponding divergence at the coarser observation. This is a conditional divergence by the chain rule. It is convex in $q$ by joint convexity of divergence applied to the joint law of both observations and the product of its coarse marginal with the fixed reference conditional law of the finer observation. Continuity follows from finite alphabets and a strictly interior reference prior. Therefore (6) bounds the price gap at $`\lambda_j`$ below by $`\beta`$ times its value at $`\nu_j`$. Equivalently compare to the mixture of $`\nu_j`$ with the uninformative experiment. Piecewise linear interpolation suffices in the comparison even if a limit has infinite support.

At length $n$ evaluate information at density $`l_n/n`$. For each level,

```math
 n I(U_j;Y_{j+1}\mid Y_j)
 \le I(W;Y_{j+1}^n\mid Y_j^n)+\log_2(n+1).
 \qquad (7)
```

The positive entropy before observing $`U_j`$ is the sum of the individual conditional entropies because the site laws coincide. Its excess over the block conditional entropy is at most the total correlation of the observation pairs, at most the original membership total correlation by product processing. The last is at most $`\log_2(n+1)`$ by the fixed-weight binomial mode bound. The subtracted entropy is the sum of the individual entropies given the whole coarse observation word and $W$, at least the corresponding block entropy. This proves (7). Summing the right information terms telescopes to at most $`I(S^n;W)\le I(S^n;J)+o(n)`$. Continuity as the density converges, (6) and (7) now prove the lower bound along every subsequence, including one attaining the lower limit. The selected events were never intersected.

## Strong coding

Realize the successive joins as a chain $`S\to V_d\to\cdots\to V_1`$ by the finite convex-order transports, with $`V_0`$ constant. For any demand at level $j$ its label is a postprocessing of $`V_j`$. At stage $i$ assign the rate

```math
 R_i=I(S;V_i\mid V_{i-1},Y_i)=A_i(\nu_i)-A_i(\nu_{i-1}).
```

For a recipient at any later level $`j\ge i`$ the corresponding price conditional on $`Y_j`$ is at most $`R_i`$ by degradation. Indeed the positive conditional entropy of $`V_i`$ decreases and the noise entropy given $`S,V_{i-1}`$ is unchanged.

Bob samples the chain in the other order, from coarse to fine conditional on membership. At each stage use independent [shared races](../information-dec20/i20-timing-common.md#shared-clock-rule) from `893034e1f` with the product sender law given membership and the true preceding signal. Bob sends all padded labels together. The recipient at level $j$ recovers the first $j$ signal words, using at each stage the product proposal given the preceding signal and her observations at level $j$. She applies a fresh independent copy of the required postprocessing per site. The target is exact if the ideal signals are used.

For clarity, assign any fixed positive slack to each label length per site. Smooth the proposal rows by a small uniform part and complete null contexts arbitrarily. The ideal expected log ratio per site against each proposal is below the padded price with strict margin at the prescribed empirical table, and varies affinely in the true frequencies. At any sequence of approaching tables the ideal ratios concentrate by independence across sites and boundedness on sender support. With $b$ bits the race disagreement given a winning word of sender probability $p$ and proposal probability $q$ is at most $`\min(1,2^{-b}p/q)`$. Use this with the ideal preceding signals up to first disagreement, adding the vanishing probabilities without conditioning on earlier success. This works also for zero rates with positive slack. Round the public randomness to finite shared bits by approximating the distribution of the finite deterministic strategy tables, then decrease slack sufficiently slowly. This proves the strong coding bound at (3).

## Application to reports rather than prescribed labels

Return to the [original two-word problem](j20-timing-inclusion-posterior.md#the-two-rates-and-the-deficit). Alice has arbitrary inputs with conditional empirical distributions $`p=(p_0,p_1)`$ by membership. Her reply must let Bob generate the independent requested rows of channel $K$, with dummies elsewhere. Fix normalized receiver budgets $`r,f`$ meaning actual budgets $`\beta r,\beta f`$. The preceding extraction can be applied to the first record of **any** such protocol by testing it on arbitrary simulated observations. These tests are for analysis only. Bob never sees the chosen test and its side observation need not have the alphabet of the actual input.

Here is a sufficient criterion for compression at the desired pair. Suppose some finite ordered test family meets the weak hypothesis for the given first record. Compute (2)–(3) and the chain above. For every input prior pair $p$ require a depth $j$, possibly zero, such that

```math
 \begin{aligned}
 I_p(S;V_i\mid V_{i-1},X)&\le R_i\qquad(1\le i\le j),\\[0pt]
 \mathbb E[D_{V_j}\mid S=1]&=K,\qquad
 I_p(X;Z'\mid S,V_j)\le f .
 \end{aligned}
 \qquad (8)
```

The input $X$ is drawn from $`p_S`$ independently of the chain given membership. The last line asks for a channel $`D_{V_j}`$ from input to potential report $Z'$ at each terminal signal, allowed to depend on $p$. The equality is on all rows. Either line can be checked with sufficient stronger conditions. In the first line it suffices that $X$ can be used to simulate $`Y_j`$ by postprocessing. In the second it suffices that any demanded label through that depth admits this continuation, by postprocessing to the label and averaging the resulting channels. The observation order imposes no order on the actual input types beyond the inequalities in (8).

Under (8) there is a **vanishing-error** worst-path wire protocol with prices at most $`(r,f)`$. Indeed (3) gives $`\sum R_i\le r`$. Bob uses the strong code with additional membership bits at $`\lceil\sqrt n\rceil`$ public uniform sample positions. Alice estimates the joint type from the sample and her inputs, chooses a depth and decodes just the corresponding prefix with input-based proposals. She sends the chosen index and a single race label for the potential report with Bob's proposal conditional on true membership and terminal signal. He discards the unused outputs. In the ideal experiment the independent requested rows are exact even after conditioning on the selector since sampling for it is independent of the races. The selector needs only finitely many choices at each fixed slack. At a center take the proposals from that prior, smooth as above, and keep the chosen continuation and proposals in a neighborhood whose closure retains strict margin. Compactness gives a finite cover by smaller neighborhoods. Uniformly consistent sampling places the true type within the associated valid neighborhood with probability tending to one. The slight density mismatch is harmless by continuity. This is the [finite continuation argument](j20-timing-inclusion-posterior.md#common-coding-and-minimax) with the observation replaced by the actual input. All framing is charged. One may also use a succession of finite tests at slacks decreasing to zero by diagonal choice.

There is a separate way to apply (3) without any original label decoders. For a hypothetical protocol compute the posterior laws (4) and take limits along a common subsequence. If some demand experiments have their calls satisfying (6) at every nontrivial level, then the same lower and upper bounds apply. The weak decoding test is sufficient for (6). The [paired example](j20-timing-inclusion-pairs.md) at `9e704766f` shows that merely taking the actual input observation at a trial and assuming a suitable potential response at (4) is invalid. The possibility of a different collection of experiments or a different coding method for general channels remains open.

## Incomparable labels and checks

Take fair membership and a constant first observation. Two labels are demanded there, the first identifying a zero with probability one half and otherwise blank, and the second doing the same for a one. Their posterior laws have respective supports $`\{0,2/3\}`$ and $`\{1/3,1\}`$ and are incomparable. Their join is the half-reveal experiment with posterior masses $`1/4,1/2,1/4`$ at $`0,1/2,1`$. Add a second test with membership flipped with probability $`1/4`$ and require full membership there. The exact price is $`1/2+h(1/4)/2`$ bits per site, about $0.90564$, above the maximum individual conditional price $`h(1/4)`$. Separate weak events suffice for that lower bound.

The observation in (1) matters. If only the state-label frequencies were scored, a decoder could copy a noisy observation for free to produce a label with that channel from the state. With the observation included, (3) is positive for a single binary symmetric observation and identical prescribed channel of crossover $`1/4`$. The requested label must be a fresh observation in the one-site law. Similarly the pin step addresses actual leakage. A record specifying an unoriented complementary pair of half-weight words leaves one fair orientation bit. Guess the orientation with an independent fair bit and condition on correctness. The whole leakage is one bit but every site leaks a full bit until one membership is pinned.

[Python](j20-timing-inclusion-ordered.py) checks 3,908 exact call comparisons including 44 strict joins, 128 retained subexperiments, and 64 complementary-word controls. [Lean](j20-timing-inclusion-ordered.lean) checks the finite subexperiment inequality, propensity inversion, combining two demands and entropy subtraction arithmetic. Four declarations report only `propext`, `Classical.choice` and `Quot.sound` at trust zero. The probabilistic reductions, lattice interpretation and coding are handwritten. Priority and independent verification remain open.

```sh
p="$PWD/metrics/information-dec20b/j20-timing-inclusion-ordered"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```
