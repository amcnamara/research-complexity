# A signed information identity for posterior request dependence

CHECK · `j20-check-posterior` · 20 December 2026 · start `0379cb04f`

**Confirmed.** The [TIMING argument](j20-timing-inclusion-posterior.md) at `7175416fc` proves (4), including both choices of deficit, and (5) for receiver information and its unscaled wire variant. In particular the two endpoints $`r=r_0(f)`$ and $`f=\rho C`$ give wire achievability at vanishing TV. The unrestricted inclusion remains outside this review.

I knew the [opposite separation](j20-timing.md) at `e98782f44`, earlier two-turn reviews and the assignment. Before reading I froze dependence after rare selection, forward charge, latent future substitution, private tapes, auxiliary switches and the order of minimax. My independent check uses an equality between two context increments, a parity control and a direct channel contraction for the interpolation.

## Model and selection

Bob holds a binary request word $`S^n`$ of fixed weight $`l_n`$ with $`l_n/n\to\rho\in(0,1)`$. Bob sends the first message, Alice replies once using $`X^n`$, and Bob alone reports a fixed finite channel $K$ independently on requests and dummies elsewhere. The requirement is asymptotic worst word-pair overlap at least $`\beta\gt0`$ after averaging all coins. Use the pin's regions, receiver charges normalized by $`\beta`$ and wire charges per letter without that normalization. Shared and private randomness are unlimited and input-independent.

Take membership uniform and the input letters conditionally independent with laws $`a_{S_i}`$. Use full-support rows first. As at [`3cdd23283`](../information-dec20/i20-timing-compress.md#first-reduce-one-block-to-two-channels), the first record $J$ comprises seed and first message. Bob's private tape given membership and $J$ is independent of Alice's input and reply. Alice's remaining randomness is integrated into the reply kernel from $`X^n,J`$. The final decoder kernel needs only membership, $J$ and reply $M$. For a fixed receiver word one may take the conditional sender prior in the information supremum. Thus reverse and forward charges dominate $`I(S^n;J)`$ and $`I(X^n;M\mid S^n,J)`$. Appending an ignored random record of $`o(n)`$ bits sampled from membership and $J$ gives $W$, increasing the first bound by at most that many bits and preserving the second.

In every input pair use the report overlap scaled down to the same mass $`\beta_n\to\beta`$. For large lengths this may be taken positive. Lift by the conditional distribution of all other records. Write $P$ for the original and $Q$ for the retained law. Their inputs agree exactly, and divergence from $Q$ to $P$ is at most $`d=\log_2(1/\beta_n)`$. The selected input and report divergence to the iid ideal of request density $`l_n/n`$ is at most $`d+\log_2(n+1)`$, using the binomial mode. Hence a uniform sampled coordinate converges in TV to the ideal by entropy subadditivity, convexity and Pinsker.

Including acceptance in an information chain adds at most one bit before multiplying the selected cost by $`\beta_n`$. This gives (6) for receiver charges. Under wire bounds, the independent seed after selection costs at most $d$ bits by divergence, leaving message length and augmentation to bound reverse information. Forward information is bounded by reply length. For either convention let $`T_Q(S^n\mid W)=\sum_i H_Q(S_i\mid W)-H_Q(S^n\mid W)`$, and similarly with other arguments. Conditioning also on acceptance decreases the sum of marginal entropies on average and decreases block entropy by at most one bit. Thus
```math
\beta_n T_Q(S^n\mid W)\le T_P(S^n\mid W)+1 .
```

## Exact opposite increments

Work under $Q$. For $`B=W`$ or $`B=(W,M)`$ and a fresh uniform site $I$, put $`U_B=(I,B,X_{\lt I},S_{\gt I})`$. Write $`S,X,Z`$ for the sampled letters. Telescope $`H(X_{\le i},S_{\gt i}\mid B)`$ over $i$. The difference at a step is the difference of two conditional entropies with common context, which is unchanged if each also conditions on the other current letter. Thus
```math
\Delta_B=nH(X\mid S,U_B)-H(X^n\mid S^n,B)=nH(S\mid X,U_B)-H(S^n\mid X^n,B)\ge0 .
```
The sign follows from the ordinary input chain by adding all missing membership coordinates. Put $`U=U_W`$, $`U_0=(I,W)`$. Subtracting the two increments and canceling the one-site pair entropy gives
```math
n\big[I(S;U\mid X,U_0)-I(X;U\mid S,U_0)\big]=T_Q(S^n\mid W)-T_Q(X^n\mid W).
```
The product input conditional on membership before selection implies
```math
\Delta_W+nI(X;U\mid S)=I(X^n;W\mid S^n)\le d .
```
This proves (10) immediately. Also $`nI(S;U_0)+T_Q(S^n\mid W)=I(S^n;W)+T_Q(S^n)`$, where the last total correlation is at most $`\log_2(n+1)`$, proving (9).

Appending $M$ changes the context deficit by exact chain differences,
```math
\begin{aligned}
nI(X;M\mid S,U)&=I(X^n;M\mid S^n,W)+\Delta_W-\Delta_{W,M},\\[0pt]
nI(S;M\mid X,U)&=I(S^n;M\mid X^n,W)+\Delta_W-\Delta_{W,M}.
\end{aligned}
```
The second block information is at most $d$ by the original reply kernel. Hence $`\Delta_{W,M}\le2d`$ and the forward price is at most $`f+o(1)`$. Completing each context with remaining membership and the entire report gives $`nI(X;Z\mid S,U,M)\le\Delta_{W,M}+d`$ by the original decoder kernel. This proves (8), including the commitment of the reply to a common input-only kernel.

**A false substitution.** Take a fixed weight, trivial first message and a latent iid fair bit per site independent of membership. Alice observes that bit and replies with the one parity bit of the full word. The actual report can be constant. With actual future membership in the context, only the last site contributes forward information, giving one bit in total. With future latent bits every site is individually determined by the parity and context. The total would be $n$ bits. The identity requires the actual receiver future. A latent signal can convey information about future inputs even at zero information about membership.

## From the contexts to common one-site rates

Use the product of the sampled input law and the sequential kernels $`Q(U\mid S),Q(M\mid X,U),Q(Z\mid S,U,M)`$. The divergence to that product is the sum of the three vanishing conditional informations in (8). TV tends to zero. Entropy continuity with the fixed small input alphabet controls all one-site information changes despite varying record alphabet sizes.

Choose $`a_s=(1-\lambda)p_s+\lambda\pi`$ with $`0\lt\lambda\lt1`$, full-support test pair $p$ and a capacity prior $`\pi`$ for $K$. Under the new law the membership channel generating $X$ is independent of $U$ given $S$. Revealing its mixture switch when testing $`I(X;U\mid U_0)`$ can only increase that quantity. The constant channel contributes zero and data processing on the other part gives
```math
I(X;U\mid U_0)\le(1-\lambda)I(S;U\mid U_0),\qquad \lambda I(S;U\mid U_0)\le I(S;U\mid X,U_0).
```
Combining with the signed identity and (9) gives the first cost in (4) with $`\tau=\limsup T_P(S^n\mid W)/(n\beta)`$.

For each signal use its posterior request probability $q$ and potential channel $D$ obtained by composing the reply with the requested decoder, with any fixed completion at nulls. Given $U$ this channel is the same for both input priors, even at signals never used for a request. Data processing bounds its forward information at $a$ by $`f+o(1)`$. The request part converges to the correct channel on each row by full support and the sampled ideal law. A subsequential distribution $`\mu`$ on the compact space of $`(q,D)`$ thus satisfies $`\mathbb E q=\rho`$ and $`\mathbb E qD=\rho K`$. In the pin's notation,
```math
f\ge F_a(\mu)\ge (1-\lambda) F_p(\mu)+\lambda F_{(\pi,\pi)}(\mu),\qquad F_{(\pi,\pi)}(\mu)\ge\rho C.
```
The first comparison uses concavity in the test priors, the last convexity in the channel after keeping the requested part, with $`C=I_\pi(K)`$. Letting $`\lambda`$ approach one yields $`f\ge\rho C`$. At each fixed mixing weight rearrangement gives the forward cost of (4).

The measure at this stage may depend on $p$. Extend feasibility to boundary test priors by compactness. With a fixed reverse cap, apply finite-dimensional separation to the attainable cost vectors for any finite collection of tests if no vector meets all upper bounds. Coefficients must be nonnegative since the comparison orthant extends downwards. Normalize to a probability vector. At the corresponding mixture of priors concavity forces a violation for every admissible measure. This contradicts individual feasibility. The finite intersection property gives **one** common measure. This also proves closedness for passing to the two endpoint limits.

## Recovering the second deficit choice

Now take any independent full-support input prior $`\xi`$. Before selection $`S^n`$ is independent of $`(X^n,M)`$ given $J$. Thus under $Q$ their conditional information is at most $d$. Pin fixed membership positions successively whenever one has conditional information above $`n^{-1/2}`$ about $`(X^n,M)`$ given the current first record. Each pin subtracts that contribution by chain rule. The at most $`d\sqrt n`$ chosen positions depend only on the distribution, so just their bit values are needed. Denote the augmented record by $W$.

Use $`U_0=(I,W)`$ and $`V'=(M,X_{\lt I})`$. Input leakage per letter is at most $`d/n`$ and $`I(S;V'\mid X,U_0)\le n^{-1/2}`$ by the stopping rule. For decoder leakage insert all memberships before the whole report. The two summed charges are bounded respectively by $`I(X^n;S^n\mid W,M)\le d`$ by residual independence and $`I(X^n;Z^n\mid S^n,W,M)\le d`$ by the decoder kernel. For forward information, bound the initial entropy sum by $`n H(\xi)`$ and the final one from below by $`H(X^n\mid S^n,W,M)`$ by adding the other memberships. Their difference costs at most the forward block information plus $d$. The previous sequential projection now works with $`U_0,V'`$ and proves
```math
\liminf I_Q(S;I,W)\ge r_\xi(f),
```
where the right side minimizes reverse cost subject to the exact moments and the independent-prior forward cap. Hence $`r\ge r_0(f)`$ by (9) and compactness, since any boundary prior is approachable through full-support priors with a subsequential feasible measure.

For the test at other priors, Bob can sample one fresh bit with probability of acceptance in the independent trial conditional on $`S^n,J`$. This is a fixed kernel on information already available before Alice speaks. It can ignore the actual trial entirely. The joint law on membership, pins, first record and that bit reproduces the independent trial's acceptance marginal. The accepted bit value has probability $`\beta_n`$ and leaves membership uniform by equal thinning. For $`W'`$ including this bit, the individual membership informations thus sum to at least $`n\beta_n I_Q(S;I,W)`$. Block information under $P$ is at most $`n\beta r+o(n)`$. Subtracting and using the fixed-weight correction yields $`\limsup T_P(S^n\mid W')/(n\beta)\le r-r_\xi(f)`$. The kernel is ignored by the reply and decoder, so the previous argument applies. Take the supremum of $`r_\xi(f)`$ by closure. This proves (4) with the second choice. At $`r=r_0(f)`$ send $`\lambda`$ to zero. At $`f=\rho C`$ send it to one.

## Coding and (5)

Preserve the exact moments, reverse cost and a finite net of forward costs by convex combination reduction. Compact continuity gives arbitrarily small forward slack on all priors. In the first round simulate the product posterior signal channel from membership using the product signal marginal as proposal. Its mean log ratio per site tends uniformly to the reverse price $`R(\mu)`$. In the second round use product potential channels conditional on the ideal signals. For each joint input type center with input conditionals $`p_s`$, propose independent outputs with rows $`p_sD`$, smoothed with a small uniform component. Smoothing raises the center cost by at most the negative log retained proportion. For the fixed proposal the mean is affine in actual joint frequencies and finite on the entire simplex. Compactness gives finitely many centers for any fixed slack. Mix these proposals once per word, incurring at most the log number of centers. No first header is needed.

The [clock comparison](../information-dec20/i20-timing-common.md#shared-clock-rule) at `893034e1f` bounds conditional failure by the sender-to-proposal likelihood ratio divided by the number of labels, capped at one. The ideal log ratios against the relevant products are sums of independent bounded terms at fixed alphabet reduction and slack. Use linear slack, a fresh clock family in the second round, and couple to the ideal until first disagreement. The two transmitted labels then achieve vanishing TV uniformly. Rounding the joint finite strategy distribution over all possible inputs preserves this guarantee. The required fixed-error converse does not follow merely by repeating an original fixed-error experiment, unlike the many-use setting of [Padda and Touchette v1, Theorem 7](https://arxiv.org/pdf/2507.13464v1#page=24).

The first record costs at most $`n R(\mu)+o(n)`$ bits of membership information. The signal word can be decoded from it, so each marginal membership information is at least the corresponding ideal one up to vanishing error, using continuity of conditional entropy with binary membership. Diagonalize the finite approximations and slacks. Subtracting the summed marginal lower bound and adding the fixed-weight correction yields $`T_P(S^n\mid J)=o(n)`$. This proves the wire direction of (5) even at overlap one. A public switch with activation tending to $`\beta`$ multiplies the receiver information upper bounds by that probability. Inactive total correlation is just the fixed-weight correction. Conversely a vanishing normalized deficit forces membership in the common region by (4) as $`\lambda`$ tends to zero. The same proof uses the length version of (6) for unscaled wires. The independent-prior second choice of deficit is unnecessary for the wire equivalence.

## Checks

[Python](j20-check-posterior.py) evaluates the entropy identities on 5,208 input pairs for all internal weights through length six with noisy records and a common retention probability $`1/16`$. Retention may select a particular transcript for each input. The parity control compares the true and latent bills through length ten. Entropy evaluation uses floating logarithms. [Lean](j20-check-posterior.lean) checks the hybrid telescope, signed deficit identity and interpolation arithmetic with standard axioms at trust zero. The parent tests also passed. The remaining information inequalities, compactness and coding are hand proofs. No priority claim.

```sh
python3.13 -B metrics/information-dec20b/j20-check-posterior.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-posterior.lean)
```
