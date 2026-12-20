# Half overlap is sharp for a two-message request channel

TIMING · `i20-timing-tolerance` · 20 December 2026 · start `893034e1f`

**The wire region can change between two fixed positive errors.** At one rate pair the optimal worst-pair overlap tends to $`1/2`$. Error $`0.51`$ is achievable and $`0.49`$ is impossible. In this example no protocol attains a fixed majority overlap at the same rates. The margin above one half is exponentially small even with arbitrary shared randomness.

## Model and channel

Use the [two-message setting](i20-timing-common.md#the-test) at `893034e1f`. Bob knows any membership word $`s^n`$ of weight $`l=\lfloor n/2\rfloor`$ and speaks first. Alice knows any word $`x^n`$ over the following fixed alphabet and replies once. There are unlimited independent shared coins, independent private tapes and no other observations.

- A short input has $`m=100000`$ payload bits. On request Bob must output the labeled payload.
- A long input has $`N=101800\cdot8192=833945600`$ payload bits. On request Bob must output the labeled payload with probability $`t=1/8192`$, otherwise a blank.

The two alphabets are disjoint. The target draws are independent over requests with dummies elsewhere. Overlap is one minus TV between actual and target **block** reports after averaging all coins, minimized over word pairs. Costs are worst-path bit lengths with public framing, including all headers. Denote their asymptotic upper rates by $`r,f`$ in reverse and forward directions. Allow sublinear overhead. All logs are base two and $h$ is binary entropy.

At the pair

```math
 r=0.955,\qquad f=51004 \qquad (1)
```

the following two bounds hold for some positive exponential rates.

1. There are codes with overlap at least $`1/2-2^{-\Omega(n)}`$.
2. Every such rate sequence has overlap at most $`1/2+2^{-\Omega(n)}`$. More precisely, if along any subsequence overlap exceeds $`1/2`$ by a positive amount with negative log $`o(n)`$, and $`f\le51004`$, the reverse rate along that subsequence is at least $`0.9574`$ in the limit inferior.

This gives a failure of a strong converse to the vanishing-error two-message region. It also gives an obstruction to improving a public choice of protocols beyond majority on this channel. It does not address whether two distinct majority thresholds can ever separate.

## Two rules cover every type

The [compact menu](i20-timing-universal.md#universal-coding) at `d8528aa56` suggests guessing one of several local protocols. A guess among many rules guarantees only a small overlap. Here exactly two suffice.

Write $`\alpha,\gamma`$ for the proportions of short letters on requests and nonrequests respectively. In both rules Bob supplies a long flag, Bernoulli $t$ on requests and zero otherwise, drawn independently by coordinate. Its label costs $`0.001`$ per site. Both rules have another label of rate $`0.954`$. Bob sends both in the same message. Each rule tells Alice which short payloads to include. Her reply has two bits per site for type and presence, followed by all indicated payloads in order. Long payloads are included on the long flag. Use a fixed fallback on overflow and pad to the full budget. Bob knows the rule and his true flags.

Use the [finite clock rule](i20-timing-common.md#shared-clock-rule). Recall that for a sender law $P$, decoder proposal $D$, and $M$ labels, each candidate word and label gets an independent shared mean-one exponential clock. Minimize clock divided by sender probability. Send the winning label. Decode within that label by minimizing clock divided by proposal probability. Given winning word $v$ with law $P$, disagreement is at most $`\min(1,P(v)/(M D(v)))`$ by the exponential residual argument there. With independent letters and bounded log ratios on support, a uniform positive gap between mean log ratio per site and rate gives exponentially small error by Hoeffding. A deterministic sender law is permitted. Continuous races induce a distribution on finitely many deterministic strategies at fixed length, approximable to exponential TV accuracy by finite shared bits.

For the long flag take the product proposal of one probability $`1/16384`$. Its limiting mean log ratio is at most $`h(1/16384)\lt0.001`$. Use fresh clocks for the other label.

**Rule A.** If $`6\gamma\le1+9\alpha`$, use a mark always one on requests and independently one with probability $`d=0.012`$ on nonrequests. Alice includes every marked short payload. Use product proposal of one probability $`(1+d)/2`$. The limiting log ratio per site is

```math
 E(d)=h((1+d)/2)-h(d)/2,\qquad E(0.012)\lt0.954 .
```

At exact half density the expected reply length per site is at most

```math
 2+\frac{100000\alpha+101800(1-\alpha)+1200\gamma}{2}\le51002.
```

**Rule B.** If $`6\gamma\ge1+9\alpha`$, transmit the membership word itself by the clock rule. Alice includes only the requested short payloads. Her product proposal for membership has one probability $`1/4`$ at short inputs and $`4/7`$ at long ones. The mean log ratio at half density is

```math
 -\frac12\left[
 \alpha\log_2(1/4)+(1-\alpha)\log_2(4/7)
 +\gamma\log_2(3/4)+(1-\gamma)\log_2(3/7)\right].
```

It is below $`0.948`$ at all vertices $`(0,1/6),(0,1),(5/9,1)`$ of this triangle, hence throughout by affinity. The expected reply length per site is at most $50902$.

Each rule has uniform positive margins on its domain. Actual density changes these estimates by $`O(1/n)`$. Concentration of the ideal independent flag contributions bounds overflow exponentially on that domain, since the payload lengths are fixed. Thus on every pair in its domain, each rule couples to the target except with exponentially small probability.

A public fair coin chooses the rule **without knowing the domain**. Every pair belongs to at least one domain, giving bound 1 by concavity of overlap. In contrast with [selective refinement](i20-timing-common.md), the same first word need not encode both rules successfully. With one extra initial Alice word a public sample of positions and her types lets Bob choose a rule near the actual joint type and announce his choice. The strict margins extend to neighborhoods of the respective closed domains, so vanishing TV follows with sublinear extra traffic. This agrees with [the unrestricted coding implication](i20-timing-universal.md).

## A common selected law at majority overlap

Write $`b_r,b_f`$ for the two lengths. Assume the excess-over-half hypothesis in bound 2. Choose $`S^n`$ uniformly at the required weight. Let $J$ be the seed and first message. Use two continuations of the **same** $`S^n,J`$ experiment.

- Experiment 0 uses independent uniform short letters $`X_0^n`$.
- Experiment 1 uses independent letters $`X_1^n`$ given membership, with uniform payloads within type and short probabilities
```math
 \alpha=1/1000,\qquad \gamma=1/3,\qquad p=1-\gamma+\alpha .
 \qquad (2)
```

Realize experiment 1 by independent coins $`T_i`$ at the sites. With probability $`1-p`$ expose membership and take short exactly when membership is zero. With probability $p$ hide membership and choose short with probability $`\alpha/p`$. Include fresh payload randomness for both types in $`T_i`$. Thus letter $`X_{1i}`$ is a function of $`S_i,T_i`$, and on a hidden site of $`T_i`$ alone.

Take the continuations independently conditional on $`S^n,J`$, including fresh copies of Bob's residual tape from its conditional law. Write $`M_k,Z_k^n`$ for reply and output in experiment $k$. Accept each continuation by retaining the pointwise overlap of its actual and target laws on $`S^n,X_k^n,Z_k^n`$, using an independent acceptance coin at that triple. This test uses the marginal averaged over the protocol, without conditioning the target comparison on $J$. Both acceptances have probability at least the worst-pair overlap. Hence the probability $a$ of joint acceptance is at least twice the excess over one half.

Condition the whole experiment on joint acceptance to obtain $Q$. Write $`d=\log_2(1/a)=o(n)`$ from now on. Its divergence to the original experiment is at most $d$. In each continuation the selected triple is dominated by its ideal law divided by $a$. Replacing the uniform weight source by iid fair bits in either reference raises the divergence bound by at most $`\log_2(n+1)`$, by the binomial mode probability. The selected short report is exactly correct on every requested site. All following entropies use $Q$.

## Preventing one global choice from being counted many times

Let $`D=(X_0^n,M_0)`$. In the reference law $D$ is independent of $`S^n`$ given $J$. Hence $`I(S^n;D\mid J)\le d`$. This does not control a sum of local informations. For example the unordered pair of a word and its complement can be known publicly. A guess of which member was chosen, conditioned on success, then reveals every coordinate at a conditioning cost of one bit.

Enlarge $J$ for analysis by a fixed set of pinned membership coordinates, obtaining $W$. While some $`I(S_i;D\mid W)`$ exceeds $`\lambda=\sqrt{(d+1)/n}`$, append this $`S_i`$ to $W$. Each step reduces $`I(S^n;D\mid W)`$ by the appended information by the chain rule. At most $`d/\lambda=o(n)`$ pins suffice. This is a conditioning argument related to [the wringing method discussed by Fong and Tan, Section I](https://arxiv.org/pdf/1502.03204#page=2). Here the values are retained as random variables throughout. The pins do not vary with the realized transcript.

Define

```math
 U_i=(W,X_{1,\lt i},S_{\gt i}),\qquad
 B_0=1-\frac1n\sum_i H(S_i\mid W),\qquad
 B_1=1-\frac1n\sum_i H(S_i\mid U_i).
```

### Short inputs force the first price

In the original short experiment, conditional on the membership and first record the short word is uniform. The output given membership and both messages uses only Bob's residual randomness. By divergence and the chain rule,

```math
 H(X_0^n\mid W)\ge nm-d,\qquad
 I(X_0^n;Z_0^n\mid S^n,W,M_0)\le d,\qquad
 I(X_0^n;S^n\mid W,M_0)\le d.
```

For the third inequality use the residual pinned information about $D$. Write $`L_i=(M_0,X_{0,\lt i})`$. Summing conditional entropies on the event of a request gives

```math
 \sum_i Q(S_i=1)H(X_{0i}\mid W,L_i,S_i=1)\le 2d .
 \qquad (3)
```

Indeed if the other memberships are given as well, the sum is at most the output leakage in the second inequality. Expand in input order and use exact recovery on requests. Dropping those memberships increases the sum by at most the third information, by the same forward chain with all membership values.

Set $`z_i(w)=1-H(X_{0i}\mid L_i,W=w)/m`$. These numbers are in $`[0,1]`$. In the marginal on $`W,S_i,D`$ replace the conditional dependence of $`S_i,D`$ given $W$ by conditional independence. TV changes by at most $`\sqrt{\lambda\ln(2)/2}`$ by pinning and Pinsker. Thus each summand of (3) changes by $`o(1)`$ uniformly, by conditional entropy continuity on the fixed payload alphabet. Equivalently apply continuity to the letter replaced by a dummy off requests, conditioning on $`W,L_i,S_i`$. Under the replacement its entropy equals $`m\,\mathbb E[\mathbf1_{\{S_i=1\}}(1-z_i(W))]`$ under the original selected marginal of $`S_i,W`$. Consequently

```math
 \sum_i\mathbb E[\mathbf1_{\{S_i=1\}}(1-z_i(W))]=o(n),\qquad
 b_f\ge I(X_0^n;M_0\mid W)\ge m\sum_i\mathbb E z_i(W)-d .
```

For uniformly sampled position $I$ a randomized prediction from $`I,W`$ with one probability $`z_I(W)`$ therefore has vanishing miss rate and false-positive probability at most $`2f/m-1+o(1)\le0.02008+o(1)`$, since the weight is fixed. Changing misses to ones costs vanishing information by the entropy of the correction bit. As $`S_I`$ tends to fair, data processing and monotonicity of $E$ give

```math
 \liminf B_0\ge E(0.0202)\gt0.9284 .
 \qquad (4)
```

### Correlated inputs force the refined price

Use the [two-message projection](i20-synth-firstturn.md#one-selected-law) of `87c6e85f3` with $W$ as the first record, $`U=(I,U_I)`$ and $`V=M_1`$. The pinned record still comes from a kernel of the membership alone in the reference experiment. Pins are determined by the membership, so the final output kernel is unchanged there. Both divergence estimates needed for that projection are at most $`d'=d+\log_2(n+1)`$ by the joint selection argument. No entropy or length bound on the seed is needed for the forward projection.

In detail the [mixed-order identities](i20-synth-firstturn.md#simultaneous-limiting-witness) for the sampled letters $`X,S,Z`$ of experiment 1 give

```math
 I(X;U\mid S)+I(S;V\mid X,U)+I(X;Z\mid S,U,V)\le d'/n,\qquad
 I(X;U,V\mid S)\le (b_f+d')/n .
```

The selected triple marginal has divergence at most $`d'/n`$ to its iid reference by subadditivity and averaging. Use the finite support reduction there, preserving also the average $`H(S\mid U)`$ at the root, with at most one more atom. Along a subsequence minimizing $`B_1`$ this yields a limiting law with exact target and factorization

```math
 P_{XS}P_{U\mid S}P_{V\mid X,U}P_{Z\mid S,U,V},
 \qquad I(X;V\mid S,U)\le f,\quad I(S;U)=\liminf B_1 .
```

Let $`d_1`$ be the nonrequest probability of a $U$ value also possible on requests. On any such value, every short letter must be recoverable from $V$ by the requested decoder, since every short letter has positive probability on requests. Its full payload information is therefore charged even at nonrequests there. On requested long inputs the report carries $`tN=101800`$ bits of payload information. Condition additionally on input type and apply data processing, using independence of $U$ and the payload given membership and type. Thus

```math
 51004\ge f\ge
 \frac{100000\alpha+101800(1-\alpha)+100000\gamma d_1}{2}.
```

This gives $`d_1\lt0.0064`$. Predict membership by whether the auxiliary is possible on requests. It never misses, hence

```math
 \liminf B_1\ge E(0.0064)\gt0.972 .
 \qquad (5)
```

### One reverse word pays for both

The needed relation is

```math
 (1-p)B_0+p B_1\le b_r/n+o(1).
 \qquad (6)
```

[The earlier comparison (5)](i20-timing-universal.md#a-common-reverse-message-has-limited-refinements) used independent exposures before any selection. Joint acceptance may distort them. The following entropy order keeps the error sublinear under $Q$.

First,

```math
 H(S^n\mid W,T^n)\ge n-b_r-o(n).
```

Indeed before conditioning the membership is uniform on its weight class independently of the seed and $`T^n`$. Its selected conditional entropy given those variables is at least $`\log_2\binom nl-d`$ by conditional divergence. Bob's word and the pins cost at most $`b_r+o(n)`$ further bits.

For the other direction fix $`T^n`$ and expand membership entropy by revealing all **exposed** sites first, then all **hidden** sites in reverse index order. At an exposed site drop everything except $W$ and the fact of exposure. At a hidden site all later memberships are available. The earlier letters $`X_{1,\lt i}`$ can be computed from the coins and the earlier exposed memberships, since earlier hidden sites use their coins alone. Keep only $`U_i`$ and the fact of hiding. With $`A_i`$ the indicator of hiding, this gives

```math
 H(S^n\mid W,T^n)
 \le\sum_i\big[
 Q(A_i=0)H(S_i\mid W,A_i=0)
 +Q(A_i=1)H(S_i\mid U_i,A_i=1)\big].
```

In reference order $`S^n,W,T_1,\ldots,T_n`$ the coins are fresh at every step. By divergence,

```math
 \sum_i\mathbb E_Q D(Q_{T_i\mid S^n,W,T_{\lt i}}\Vert P_{T_i})\le d .
```

Both $`S_i,W`$ and $`S_i,U_i`$ are functions of the preceding record. Thus replacing the current indicator by an independent Bernoulli of mean $p$ jointly with these variables costs vanishing mean TV by Pinsker and Cauchy–Schwarz. Weighted conditional entropies change by $`o(n)`$ in sum, by the same dummy-symbol argument as for (3). The upper bound becomes

```math
 (1-p)\sum_i H(S_i\mid W)+p\sum_i H(S_i\mid U_i)+o(n).
```

This proves (6). Combining (2), (4), (5) and (6) gives

```math
 \liminf b_r/n\ge(1/3-1/1000)\,0.9284+(1-1/3+1/1000)\,0.972
 \gt0.9574 .
```

This contradicts the reverse rate in (1). If the positive part of the overlap excess over half failed to decay exponentially, a subsequence would satisfy the assumed sublinear negative log bound. This proves bound 2.

## Checks and limits

[Lean](i20-timing-tolerance.lean) checks the conditional intersection bound, pin count telescope, exposure accounting, reply bounds, two payload rearrangements and last strict separation. All six declarations report only propext, Classical.choice and Quot.sound at trust zero. [Python](i20-timing-tolerance.py) verifies logarithmic comparisons by integer powers. It tests the global guessing trap up to eight positions and the exposed-first entropy inequality on 48 tilted orderings, using rational masses with numerical entropy evaluation.

```sh
p="$PWD/metrics/information-dec20/i20-timing-tolerance"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```

Selection, entropy bounds, compression and coding remain hand proofs. Independent replication and priority are open. The conclusion concerns the wire at two bounded messages. The information-only price remains open, as does eventual finite-length feasibility at TV exactly $`1/2`$.
