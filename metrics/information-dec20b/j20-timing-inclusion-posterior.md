# Conditional dependence left by a two-message protocol

TIMING · `j20-timing-inclusion` · 20 December 2026 · start `e98782f44` · First implication

**A common one-letter scheme is equivalent to leaving only sublinear total correlation among request bits given the first record.** This holds at every fixed positive overlap after dividing both receiver information prices by the overlap. In particular compression into two fixed wire lengths succeeds whenever a lower bound from independent input priors is tight. For arbitrary channels there is a tradeoff between the two additional wire allowances. Only the unrestricted inclusion at the original pair remains at issue here.

## The two rates and the deficit

Use [the same model](j20-timing.md#model-and-comparison) at `e98782f44`, now with arbitrary weight $`l_n/n\to\rho\in(0,1)`$. Bob has the request $`s^n`$, Alice the word $`x^n`$. Bob sends first, then Alice replies once, with no preliminary header or other data. They have unlimited independent shared coins and independent private tapes. Bob must report a fixed finite channel $`K(z\mid x)`$ independently on the requested sites and dummies elsewhere. Require limiting inferior overlap at least $`0\lt\beta\le1`$ at the worst pair of words. Overlap is one minus whole-report TV after averaging coins.

Write $`\mathcal W_\beta`$ for the region of worst-path bit rates including framing, reverse then forward. The region $`\mathcal R_\beta`$ instead prices the information received in each direction with the receiver's input fixed and its own tape and seed conditioned on. Take the supremum over input values there and priors on the sender word. Rates bound limsups per site. In particular, for a law on $`S^n,X^n`$ independent of the tapes, first record $J$ comprising shared seed and Bob's message, reply $M$ and final report $`Z^n`$, (1) in the linked note gives

```math
 J_r\ge I(S^n;J),\qquad J_f\ge I(X^n;M\mid S^n,J).
```

All information is in bits. Conditional on the two words the protocol factors into a first kernel from membership, a reply kernel from the input and first record, and a decoder from membership, first record and reply. This integrates private randomization without making it public. The finite reduction of [`3cdd23283`](../information-dec20/i20-timing-compress.md#first-reduce-one-block-to-two-channels) applies, or one can condition on general records throughout since the input entropies are finite.

With $`S^n`$ uniform at the prescribed weight define

```math
 T_P(W)=\sum_i H_P(S_i\mid W)-H_P(S^n\mid W).
 \qquad (1)
```

Here $W$ can be $J$ alone or $J$ augmented by $`o(n)`$ bits sampled given membership and $J$, independently of everything else at those values. The extra bits are ignored by the actual reply and decoder. Equivalently append them to Bob's message with fresh private coins, at most $`o(n)`$ more reverse bits and no increase in forward information. They can change (1) substantially. For example an unordered pair consisting of the membership and its complement at exact half weight leaves $`T_P=n-1`$. Appending the first membership bit reduces this to zero.

## A finite-dimensional comparison region

Let $`S\sim\mathrm{Bernoulli}(\rho)`$. Take a distribution $`\mu`$ on pairs $`(q,D)`$ with $`0\le q\le1`$ and $D$ a channel on the same alphabets as $K$. Impose the moment constraints

```math
 \mathbb E_\mu q=\rho,\qquad \mathbb E_\mu qD=\rho K.
 \qquad (2)
```

These describe a first signal $U$ drawn from membership with posterior $`q=P(S=1\mid U)`$ and a potential report channel $D$ at each signal. Given input priors $`p=(p_0,p_1)`$ on nonrequests and requests, let

```math
 R(\mu)=h(\rho)-\mathbb E_\mu h(q),\qquad
 F_p(\mu)=\mathbb E_\mu[(1-q)I_{p_0}(D)+q I_{p_1}(D)] .
 \qquad (3)
```

Here $h$ is binary entropy and $`I_\pi(D)`$ is channel information at prior $`\pi`$. Define $`\mathcal C`$ by upper bounds on $`R(\mu),\max_p F_p(\mu)`$ for one common $`\mu`$. Define $`r_0(f)`$ as the supremum over priors $`\pi`$ of the minimum $`R(\mu)`$ with $`F_{(\pi,\pi)}(\mu)\le f`$. Infeasibility has value infinity. Put $`C=\max_\pi I_\pi(K)`$. All optimizations here allow probability measures on compact sets. Finite approximations with exact moments (2) suffice.

### Claims

Suppose $`(\beta r,\beta f)\in\mathcal R_\beta`$. Then $`f\ge\rho C`$ and $`r\ge r_0(f)`$. For every $`0\lt\lambda\lt1`$,

```math
 \left(r+\left(\frac1\lambda-1\right)\tau,\quad
 f+\frac{\lambda}{1-\lambda}(f-\rho C)\right)
 \in \mathcal C\subseteq\mathcal W_1,
 \qquad (4)
```

where one may take **either** of the following choices for $`\tau`$,

* $`\limsup_n T_P(W)/(n\beta)`$ for the given receiver protocols and any allowed records,
* $`r-r_0(f)`$ using just the one-letter lower bound.

In particular $`(r,f)\in\mathcal W_1`$ at $`r=r_0(f)`$ or $`f=\rho C`$, by taking $`\lambda`$ to zero or one respectively. Taking $`\lambda=1/2`$ always gives the pair $`(2r-r_0(f),2f-\rho C)`$. A sharper equivalence is

```math
 (r,f)\in\mathcal C
 \quad\Longleftrightarrow\quad
 (\beta r,\beta f)\text{ achievable in }\mathcal R_\beta
 \text{ with }T_P(W)=o(n).
 \qquad (5)
```

The identical statement with $`\mathcal W_\beta`$ on the right and **unscaled** rates also holds. We prove the latter separately below. The phenomenon is specific to information available from the first record, before seeing Alice's input.

[`3cdd23283`](../information-dec20/i20-timing-compress.md) groups many blocks with vanishing TV. [Padda and Touchette, v1, Theorem 7 and (113)](https://arxiv.org/pdf/2507.13464v1#page=24) preserve the number of messages for many uses of fixed finite interactive channels. A constant failure probability on each original block need not give usable whole-report overlap after such repetition. Here the converse extracts a new one-letter experiment. [`879eaed12`](README.md#supervisor-check-of-what-fixed-error-compression-must-preserve) compares simultaneous likelihood cutoffs to wire overlap. We change both kernels before using any wire cutoffs.

## Common coding and minimax

For any caps $`r',f'`$, it suffices for membership in $`\mathcal C`$ that for every $p$ there is a possibly different $`\mu`$ with (2), $`R(\mu)\le r'`$ and $`F_p(\mu)\le f'`$. Indeed the allowed measures with the reverse cap form a compact convex set. If the forward constraints have no common point, some finite subfamily already fails by compactness. Separate the compact convex set of attained forward vectors from the closed orthant of vectors bounded above by $`f'`$. The separating coefficients are nonnegative and can be normalized to sum to one. At the corresponding mixture of the finitely many $p$ the forward cost dominates their weighted average by concavity of channel information in the input prior. This contradicts feasibility at that mixture. The same compactness proves closure of $`\mathcal C`$.

For coding, approximate the set of priors by a finite net and preserve the averages in (2), the reverse cost and all net costs exactly by finite convex combination reduction. Uniform continuity on the compact domain controls the remaining priors. Fix such a finite distribution. Bob samples independent first signals given membership using shared clocks to transmit the signal word to Alice. At each atom the two probabilities given membership are obtained by multiplying its mass by $`q/\rho`$ on requests and $`(1-q)/(1-\rho)`$ elsewhere. The decoder proposal is the product of the atom masses. Its mean log ratio per site tends to (3)'s reverse price uniformly on allowed words.

Alice samples the potential report word via the corresponding channels $D$ using fresh shared clocks. Bob proposes a product conditional on his true signals and memberships. At a center $p$ the proposal at signal $U$ with channel $D$ and membership $s$ is $`p_s D`$. At the center's joint frequencies the mean log ratio per site is $`F_p(\mu)`$. Smooth each proposal by a small uniform part. The mean increases by arbitrarily little at the center and becomes affine and bounded in the true joint frequencies for fixed proposals. A finite family of centers suffices at any fixed positive slack. Bob uses the uniform mixture of the **word** proposals, losing at most the log family size compared with any one. These estimates tolerate $`l_n/n\to\rho`$.

In each direction use [the finite clock rule](../information-dec20/i20-timing-common.md#shared-clock-rule) of `893034e1f` with label length $b$ exceeding the respective mean by a fixed linear margin. For a sender word $v$ of probability $`P(v)`$ and receiver proposal $Q$, conditional disagreement is at most $`\min\{1,2^{-b}P(v)/Q(v)\}`$ by the residual exponential clocks. In the ideal experiment with correct signals the log ratios against a suitable product proposal are sums of independent bounded variables. Concentration gives vanishing error on each pair. Use the same coins as that ideal experiment up to the first disagreement, so no conditional concentration given earlier success is needed. The ideal product output on requests has the right law by (2). Bob discards unrequested reports. The words are padded, the order is unchanged, and the finite strategy distribution induced by continuous clocks can be rounded to finite shared bits with arbitrarily small TV loss. Decrease all slacks slowly with length.

At the reverse rate in (3) this coding leaves $`T_P(J)=o(n)`$. Indeed $`I(S^n;J)`$ is at most the first word length, whereas the sum of the individual $`I(S_i;J)`$ is at least $`nR(\mu)-o(n)`$ by decoding each signal from $J$ and applying fixed-binary conditional entropy continuity. Without a record the fixed-weight total correlation is at most $`\log_2(n+1)`$. Substitute into (1), using vanishing reverse slack even when the budget is larger. The argument applies by diagonal choice for the finite approximations. Public activation with probability tending to $`\beta`$ preserves the sublinear deficit by conditioning on the switch and reduces both received informations to at most the claimed rates. This proves the coding implications.

## Prices after retaining overlap

Draw uniform membership of the required weight and independent letters given membership according to a full-support pair $`a=(a_0,a_1)`$. Retain the pointwise overlap of the actual and ideal reports, thinning further to the same probability $`\beta_n\to\beta`$ on each word pair as in [`e98782f44`](j20-timing.md#split-the-first-price-before-selecting). Write $P$ for the original law, $Q$ for the accepted law, $`d=\log_2(1/\beta_n)=O(1)`$. The words retain their original input law. The selected triple of input, membership and report has divergence at most $`d+\log_2(n+1)`$ to the corresponding iid target of density $`l_n/n`$. The entire selected law has divergence at most $d$ to the original experiment.

Appending the retention flag in the information chain costs at most one bit. Thus

```math
 I_Q(S^n;W)\le nr+o(n),\qquad I_Q(X^n;M\mid S^n,W)\le nf+o(n).
 \qquad (6)
```

Indeed after multiplication by $`\beta_n`$ the two left sides are bounded by their original prices plus one. For the augmented record the original reverse information increases by $`o(n)`$ and forward information is unchanged. For the **wire** version at unscaled rates, the second bound follows from length. In the first, information in the seed after selection is at most $d$ by original independence, and the first word and the extra bits cost at most $`nr+o(n)`$.

Also

```math
 \beta_n T_Q(W)\le T_P(W)+1 .
 \qquad (7)
```

Averaging the conditional total correlation after giving the flag decreases each positive entropy term in (1) on average, and the block entropy decreases by at most one bit. The discarded term is nonnegative.

At a uniform independent site $I$ suppress subscripts on single letters. Set $`U_0=(I,W)`$, $`U=(U_0,X_{\lt I},S_{\gt I})`$, $`V=M`$. By [the mixed entropy projection](../information-dec20/i20-synth-firstturn.md#one-selected-law) of `87c6e85f3`,

```math
 \begin{aligned}
 I_Q(X;U\mid S)+I_Q(S;V\mid X,U)+I_Q(X;Z\mid S,U,V)&=o(1),\\[0pt]
 I_Q(X;V\mid S,U)&\le f+o(1).
 \end{aligned}
 \qquad (8)
```

For detail, for a block record $B$ let $`U_B=(I,B,X_{\lt I},S_{\gt I})`$. The two differences

```math
 nH(X\mid S,U_B)-H(X^n\mid S^n,B),\qquad
 nH(S\mid X,U_B)-H(S^n\mid X^n,B)
```

are equal and nonnegative under $Q$ by telescoping hybrid words and dropping conditioning. For $`B=W`$ this deficit plus $`nI(X;U\mid S)`$ is at most $d$ by conditional input divergence. On adjoining $M$ the deficit changes by $`I(S^n;M\mid X^n,W)-nI(S;V\mid X,U)`$. The first term is at most $d$ by the original reply kernel. Using the input version gives the forward information bound by (6). Finally $`nI(X;Z\mid S,U,V)`$ is at most the final deficit plus $`I(X^n;Z^n\mid S^n,W,M)\le d`$ for the extra term, by expanding after adjoining all memberships and reports. The decoder kernel is unchanged before selection.

### What correlation can pay for

The sampled reverse information before the mixed context satisfies

```math
 I_Q(S;U_0)+T_Q(W)/n\le r+o(1).
 \qquad (9)
```

This is (6) after adding the original fixed-weight total correlation divided by $n$. The extra conditional information satisfies

```math
 n I_Q(S;U\mid X,U_0)\le T_Q(W)+d .
 \qquad (10)
```

Indeed $`nH_Q(S\mid X,U)\ge H_Q(S^n\mid X^n,W)`$ by the mixed deficit. The conditional entropy difference left after using this lower bound is at most the total correlation of the pairs given $W$, since it equals that quantity minus the total correlation of the inputs given $W$. The pair total correlation is at most $`T_Q(W)+d`$ by expanding membership first. The extra term $`\sum_i H_Q(X_i\mid S_i,W)-H_Q(X^n\mid S^n,W)`$ is bounded by the conditional divergence to the original product input given membership and $W$.

Now fix arbitrary full-support $p$ and mix with a capacity prior $`\pi`$,

```math
 a_s=(1-\lambda)p_s+\lambda\pi .
```

Using (8), replace the sampled law by

```math
 P_{SX} Q_{U\mid S} Q_{V\mid X,U} Q_{Z\mid S,U,V}.
```

Here $`P_{SX}`$ uses density $`l_n/n`$ and $a$. The change in TV is $`o(1)`$ by the KL chain and Pinsker. All expressions in (8)–(10) involving one-site information change by $`o(1)`$ per letter by fixed-alphabet conditional entropy continuity. In this replacement $X$ is drawn from $S$ alone. Conditioning further on the independent mixture coin can only **decrease** $`I(S;U\mid X,U_0)`$ because $U$ is independent of that coin given $`S,X,U_0`$. On the capacity branch the cost is the raw increment $`I(S;U\mid U_0)`$. Combining (7), (9) and (10),

```math
 I(S;U)\le r+(1/\lambda-1)\tau+o(1).
 \qquad (11)
```

At each $U$ use as potential channel the result of the reply followed by the requested decoder. Complete null kernels arbitrarily. Its forward information at $a$ is at most that of $V$ by data processing. The sampled triple tends to the ideal one by divergence to the iid target and averaging. Since $`a_1`$ has full support, the requested average channel tends to $K$ on every row. Passing to a weakly convergent subsequence of the laws of posterior and potential channel gives (2) and (11) in the limit with $`F_a\le f`$.

By concavity in the priors, $`F_a\ge(1-\lambda)F_p+\lambda F_{(\pi,\pi)}`$. For **any** such exact measure, $`F_{(\pi,\pi)}\ge\rho C`$ by retaining just the requested term and convexity of channel information in the channel. In particular using independent full-support priors approaching a capacity prior in (8) gives $`f\ge\rho C`$. Rearranging gives (4)'s forward bound at $p$. Extend to boundary priors by continuity and compactness, and apply the common coding argument. This proves (4) with the first choice of $`\tau`$ and both remaining implications of (5). For its unscaled wire version (7) still makes the deficit vanish.

## Independent tests can force low residual correlation

Fix a full-support input prior $`\pi`$ independent of membership. Apply the same selection with initial unaugmented record $J$. Before selection $`(X^n,M)`$ is independent of $`S^n`$ given $J$. Hence $`I_Q(S^n;X^n,M\mid J)\le d`$. Append fixed membership pins to $J$ whenever an individual bit still has conditional information above $`n^{-1/2}`$ about $`(X^n,M)`$ given the current record. As in [the pinning argument](j20-timing.md#the-selected-reply-yields-a-mark), at most $`d\sqrt n`$ pins are needed by the chain rule. Denote this record by $W$.

For this test use just $`U_0=(I,W)`$ with reply auxiliary $`V'=(M,X_{\lt I})`$. Then under $Q$,

```math
 \begin{aligned}
 I(X;U_0\mid S)&\le d/n,\qquad I(S;V'\mid X,U_0)\le n^{-1/2},\\[0pt]
 I(X;Z\mid S,U_0,V')&\le 2d/n,\qquad I(X;V'\mid S,U_0)\le f+o(1).
 \end{aligned}
```

The first bound follows from input divergence to the iid law and the second from pins. For the third add all other memberships to the observation. The cost summed over sites is at most $`I_Q(X^n;S^n\mid W,M)\le d`$ by the residual pinning bound and the forward input chain. With memberships given add the full report, costing at most $d$ more by decoder divergence. For the fourth bound, use $`nH_Q(X\mid S,U_0)\le nH(\pi)=H_Q(X^n\mid S^n)`$, with $`I_Q(X^n;W\mid S^n)\le d`$, then drop the other memberships after the reply and use (6).

Project as in (8)–(11) with $`U_0,V'`$. Thus the lower limit of $`I_Q(S;U_0)`$ is at least $`r_\pi(f)`$, the minimum in the definition of $`r_0(f)`$ at this prior. Full-support priors suffice in that supremum by compactness of the feasible measures and continuity of (2)–(3). This proves $`r\ge r_0(f)`$ by (9).

To use the same record at other tests, draw one extra bit $E$ with the conditional acceptance probability from this independent trial given $`S^n,J`$. Use fresh randomness and discard the bit operationally. Its joint marginal with membership and $W$ is exactly the old flag marginal, even when the new test inputs depend on membership. In that marginal membership has its original law in both branches by the equal thinning. Thus for the new record $`W'=(W,E)`$,

```math
 \begin{aligned}
 T_P(W')/n
 &=I_P(S^n;W')/n-I_P(S;I,W')+O(\log(n+1)/n)\\[0pt]
 &\le \beta r-\beta_n I_Q(S;I,W)+o(1).
 \end{aligned}
```

The last line drops the nonnegative marginal information of the discarded branch. This new record has limsup normalized deficit at most $`r-r_\pi(f)`$. Apply the first version of (4) then take the supremum of $`r_\pi(f)`$ using closure of $`\mathcal C`$. This proves the second version. No trial-dependent information has to reach Bob before he speaks.

## Adverse case and scope

[Selective refinement](../information-dec20/i20-timing-common.md) at `893034e1f` achieves vanishing TV at $`(0.520,1130)`$ yet excludes one common first kernel there, even with prior-specific continuations. Therefore the pair is outside $`\mathcal C`$. Public activation at any positive fixed overlap attains the corresponding scaled receiver pair. By (4) **every** such sequence must retain positive asymptotic conditional total correlation per site, even after any sublinear augmentation. In fact a subsequence with deficit tending to zero would already imply membership in $`\mathcal C`$, since the converse uses only subsequential bounds. Thus (5) detects a proper restriction. This example itself admits the desired fixed lengths. The question of $`\mathcal R_\beta\subseteq\beta\mathcal W_\beta`$ without the deficit or boundary assumption remains distinct from (5).

[Python](j20-timing-inclusion-posterior.py) checks 14,175 exact interpolation budgets, 84 finite laws with noisy records, selection and disposal, and complement pins through length twelve. The laws are rational and entropy diagnostics numerical. [Lean](j20-timing-inclusion-posterior.lean) checks the flag and mixed entropy arithmetic, independent reserve inequality and rate rearrangements. The five declarations report only propext, Classical.choice and Quot.sound at trust zero. The information-theoretic proof and coding remain handwritten. Priority and independent verification remain open.

```sh
p="$PWD/metrics/information-dec20b/j20-timing-inclusion-posterior"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```
