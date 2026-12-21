# Single-header median by an intensity calculation

CHECK · `j20-check-single-header-price` · 21 December 2026 UTC · start `dd9137ee1` · [TIMING](j20-timing-single-header-price.md) `c5c97f426`.

**Verdict.** Confirmed for independent population samples with free independent public randomness, fixed slot lengths, privacy $`1/2`$ and one private bit per user. With $`L=\lceil\log_2 m\rceil`$ and $`CL`$ users for sufficiently large fixed $C$, a single public message of order $`\sqrt L`$ bits suffices for simultaneous CDF error below $`0.05`$ with probability at least $`2/3`$. The [serial lower](j20-check-feedback-frontier.md) `9f9a14e15` implies optimality for the corresponding median. I knew that lower and its multi-message upper before reading this proof. I challenged threshold errors on tiny exits and the cost of refining a heavy run after the only broadcast.

## First-batch information

Condition on the chosen histogram definition and leave that cohort's independent public signs fresh. At fixed signs the private response has likelihood ratios at most $`e^{1/2}`$. For any category $c$ and observation $x$, averaging the signed reply times $`\sigma(c)/\lambda`$ over public signs and private noise gives $`\mathbf1_{\{x=c\}}`$ by pairwise orthogonality, with $`\lambda=\tanh(1/4)`$. Thus the parent tail and mean absolute error bounds apply to each coordinate. An unbounded category count does not increase the reply length. Independence between the coordinate estimates is never used.

Use $`s=\lceil L^{1/4}\rceil`$, $`b=s^2`$ coarse levels with $s$ fine levels each, $`K=1000`$, $`M=1+bK`$. On each fine level only the earlier tree determines the at most $`K2^s`$ queried estimates from a fresh cohort of order $s$. The union cost over $`s^3`$ levels tends to zero with the fixed multiplier chosen sufficiently large. Accuracy $`0.001`$ gives retained masses above $`0.001`$ and first discarded masses at most $`0.003`$. The cap then does not bind. Every coarse exit has mass equal to its prefix mass minus its retained immediate coarse children's masses, including on a single nested path. Fresh classification cohorts of order $`\log(M+1)`$ per coarse depth give simultaneous difference accuracy $`0.001`$ with high probability, hence light mass at most $`0.011`$ and heavy mass above $`0.009`$.

All first-batch reports can be produced together. The slot for each trial is a depth and padded index assigned independently before the pilot. Users need the depth for their prefix histogram. Only the referee later needs the meaning of the index. We analyze the pilot and classification first while leaving independent the trial slots, threshold uniforms, data and signs. Conditional on this tree, let $`p_u`$ denote the exit masses, zero on padding.

## A uniform threshold measure for (3)–(5)

Write $`D=10^4`$, $`A=10^6`$, $`J=AD`$, $`a_j=2^j/(DM)`$, $`N_j=A2^j`$, $`\eta=1/(1000J)`$. View each trial as drawing a slot and a uniform height $t$ in $`[a_j,2a_j]`$. Accept ideally when $`t\lt p_u`$. The expected counting measure at each fixed slot on this interval is exactly

```math
\frac{N_j}{M a_j}\,dt=J\,dt .
```

The intervals have disjoint interiors and cover from $`a_0`$ to at least one. Thus expected acceptances at $u$ are $`J(p_u-a_0)_+`$, including at dyadic ties, and every acceptance has mass above $`a_0`$ almost surely. This is an intensity identity for a fixed number of independent trials per scale.

With order $`(j+1)a_j^{-2}`$ users at each of the two indicated depths, the difference estimate $q$ has absolute error at most $`\eta a_j`$ on all trials except with probability below $`0.01`$. Indeed conditional on the proposals, at most $`K+1`$ coordinates per trial need tolerance $`\eta a_j/(K+1)`$. Their union tail is bounded by a fixed constant times $`\sum_j 2^j e^{-C_0(j+1)}`$ with arbitrarily large fixed $`C_0`$. The cohort sum is $`O(M+M^2\sum_j(j+1)2^{-j})=O(M^2)`$. Missing depths and padding consume no more than the reserved budgets.

On accuracy, disagreement forces $`|p_u-t|\le\eta a_j\le\eta t`$. The event of any discrepancy together with accuracy is therefore contained in the event of a proposed point in one of the deterministic strips

```math
\frac{p_u}{1+\eta}\le t\le\frac{p_u}{1-\eta}.
```

By the original intensity measure and $`\sum_u p_u=1`$, its probability is at most $`2J\eta/(1-\eta^2)\lt0.004`$. This couples the entire list at once. It works for masses near any boundary of adjacent scales, and avoids conditioning the proposal distribution on successful estimation.

## Independent uniform estimate and quota control

For the parent's ideal process $`S(x)`$, first draw an auxiliary rank from each accepted conditional CDF $`G_u`$ and assign each rejected trial the value infinity. These independent, generally nonidentical draws are only for analysis. Conditional expectation of their empirical count divided by $J$ equals $`S(x)`$. Its mean is within $`M a_0=1/D`$ of the true weighted mixture at every cut.

Jensen bounds the expected squared supremum deviation of $`J S`$ by that of the auxiliary counting process. Replace the mean by an independent copy inside the square by Jensen again. Swapping the two draws of each trial independently preserves the joint law, so we may multiply each paired difference by an independent fair sign. Conditional on all draws, each half of this difference is a partial sum of signs ordered by finite rank. Ties just restrict which partial sums occur. For a walk of length $k$ the expected squared absolute maximum is at most $`4k`$. Indeed if $Z$ is this maximum and $W$ the terminal value, conditioning at the first crossing gives $`a\Pr(Z\ge a)\le\mathbb E[|W|\mathbf1_{\{Z\ge a\}}]`$. Integration and Cauchy–Schwarz give $`\mathbb E Z^2\le2\sqrt{k\mathbb E Z^2}`$.

The square of the sum of the two maxima is at most twice their squared sum. Each copy has expected finite count at most $J$. Consequently

```math
\mathbb E\sup_x |S(x)-\mathbb E S(x)|^2\le16/J .
```

Failure at $`0.01`$ costs at most $`16/(0.01^2 J)\lt0.002`$. At the last rank this bounds the count by $`1.01J`$, within the fixed $`2J`$ quota. Couple actual and ideal only after this analysis. Overflow uses the fully padded failure path.

## Refining a selected node without further instructions

Moving light exit runs to left endpoints and heavy first-missing **individual digits** to their own left endpoints costs at most $`0.011`$ at any cut. The intervals are disjoint even across different stopping depths. A cut can split at most one. A positive interval starts within the used ranks, and clamping unused padding changes no positive mass.

The header gives a depth and suffix rule for each active slot. Even a user outside the selected prefix can apply the rule at that depth. Including the actual prefix of the observation in the category ensures that every unrelated prefix contributes mean zero to the selected coordinate. Conditional on the complete first batch, fresh second-batch sign tables make this calculation valid. Reserve the maximal cohort lengths even for repetitions, failures and unused slots.

* For a light exit there are at most $`K+1`$ missing runs. Order $`M^2`$ users give absolute-sum error at most $`a_0/500`$ with arbitrarily small fixed failure probability by the coordinate expectation bound and Markov.
* For a heavy exit there are at most $`sK(K+1)`$ whole runs. Order $`s^2`$ users give sum error at most $`0.009/1000`$ with the same type of guarantee. At most one run is partial at each cut, but its mass can be near one.
* Within that run let $z$ be the first digit excluded by a proper initial segment. The first position where a smaller digit differs from $z$ specifies a binary prefix, ending with zero at a one of $z$. There are at most $s$ such disjoint cells. Intersecting every cell with the specified run preserves the count and disjointness. These are exactly histogram categories at the respective prefix lengths. Empty or entire runs use zero or the whole-run coordinate. Every cut is handled simultaneously by tolerance $`0.009/(1000s)`$ on at most $`sK(K+1)2^{s+1}`$ coordinates, via $`O(s^3)`$ users per length and a union bound.

The heavy total therefore has at most $`p_u/500`$ error, as does each cumulative submass for either class. Dividing by the estimated total incurs at most $`2/499\lt1/200`$ in conditional CDF error. Clipping, taking running maxima and fixing endpoints preserve this bound. Full words require no estimation. Per-slot failure below $`1/(200J)`$ costs fixed multipliers only. Summing conditional CDFs divided by $J$ gives error at most $`0.011+1/D+0.01+2/200\lt0.05`$. One can clip the final sum and set its final value to one if a normalized CDF is desired. The first crossing of half certifies the median even with atoms. The union of all failure probabilities is below one third for large domains.

A light slot lists $K$ padded coarse digits. A heavy slot describes $s$ fine levels of $K$ padded parent indices and digits. Each slot needs $`O(\log(b+1)+Ks^2+sK(s+\log(K+1)))`$ bits, including flags. With the fixed quota the entire header is $`O(\sqrt L)`$ and every path uses $`O(s^4+M\log(M+1)+M^2)=O(L)`$ users. The constants are large. No information arrives via cohort selection, silence or a second header.

## Comparison and verification

[Aamand et al., Theorem C.1](https://arxiv.org/pdf/2502.02990#page=13) obtain statistical sample order with adaptive search. [The serial construction](j20-timing-feedback-frontier.md) uses additional public transmissions. Here a single public message suffices at the same order, with one-bit uploads. The [serial bound](j20-check-feedback-frontier.md) is reused as a premise. Empirical data, removal of public randomness, stronger confidence and priority were outside the review.

Run `python3.13 -B metrics/information-dec20b/j20-check-single-header-price.py` for 234 ramp cases, 8,191 sign walks and 464,442 digit checks on a single full-mass run of 681 individually light digits. [Lean](j20-check-single-header-price.lean) checks the strip endpoints and width and the scalar maximal inequalities with standard axioms at trust zero. Parent Python and four Lean checks replayed. The probability and schedule proofs are by hand.
