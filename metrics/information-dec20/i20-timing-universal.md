# Compiling prior-specific interactive simulations for every word pair

TIMING · `i20-timing-universal` · 20 December 2026 · starting revision `865c40df3`

**One extra message suffices, and sometimes is necessary.** Suppose the desired directional rates admit a $k$-message simulation for each prescribed joint prior on inputs and requests. To get one protocol working for every word pair, let the opposite party start with a sublinear sample. The result uses $`k+1`$ messages. If the original starter must remain first, $`k+2`$ suffice. Both worst-case overheads are attained already at $`k=2`$.

This is also a coding implication for the closure over finite interactive trees. Approximate prior-specific output laws suffice in that version. A support correction with at most two additional messages makes the site laws exact before taking products.

## Setting and precise hypothesis

Use the [coordinate model](i20-timing-interact.md#result-and-charges). Alice holds $`x^n`$ over a fixed finite alphabet. Bob holds a binary request $`s^n`$ of weight $`l_n`$, with $`l_n/n\to\rho\in(0,1)`$. The target is the product of $`B_{x_i}`$ at the ones, with a dummy elsewhere. It is tested in joint TV at each pair of words, averaged over randomness. No side observations are available. Allow independent unlimited shared coins and private randomness. Forward and reverse denote the Alice-to-Bob and Bob-to-Alice directions. Their budgets count all transmitted bits on any path, including headers. Each message is a word in one direction, with speaker and framing public or signalled at charged cost.

For a joint prior $P$ on one input $X$ and one request bit $S$ of mean $\rho$, a witness has a finite transcript $`U_1,\ldots,U_k`$ with alternating speakers and a specified starter. Each transition depends just on previous symbols and the sender's local input. Bob draws his output given $S$ and the transcript. Shared randomness can be included for free as independent initial conditioning, or incorporated in the first symbol. For an Alice send and a Bob send respectively the prices are

```math
I_P(X;U_j\mid S,U_{\lt j}),\qquad I_P(S;U_j\mid X,U_{\lt j}).
\qquad (1)
```

These are the directional terms of [Yassaee, Gohari and Aref, arXiv:1203.3217v2, Theorem 1](https://arxiv.org/pdf/1203.3217v2#page=3) with unlimited common randomness and a dummy output at Alice. Their theorem uses a known iid source law. Its simulation assertion alone would not give worst-pair accuracy or uniform budgets at the same message count.

**Fixed number of messages.** Assume that for each full-support $P$ with this membership mean there is a witness giving the specified output law, with total prices in each direction at most $`f,r`$, respectively. Arbitrarily small rate slack is allowed. The starter and $k$ are common. Then a universal protocol with $`k+1`$ alternating messages starting opposite to that starter attains vanishing worst-pair TV at directional budgets $`nf+o(n),nr+o(n)`$. Preserving the original starter uses at most two extra messages. No claim of a single witness for all priors is needed.

**Closure over finite trees.** Allow the number of turns and starter to depend on prior and slack, and the joint law of $`(X,S,Z)`$ to approach the desired one in TV while prices approach their budgets from below or up to vanishing excess. Then one universal sequence of finite protocols attains the same rates and vanishing worst-pair TV. For each fixed slack a finite round bound suffices, uniformly in block length and word pair. The bound can grow as slack tends to zero.

At fixed positive TV allowance $\varepsilon$, both constructions also give worst receiver information rates at most $`(1-\varepsilon)(f,r)`$ at the same wire rates by [the shared abandonment argument](i20-timing-interact.md#result-and-charges). This is an upper bound. The compilation and its message-count obstruction are about the directional wire budgets.

## Making an approximate witness exact

For the fixed number of messages this step is unnecessary. Full support makes the specified conditional rows exact. In the closure case fix a full-support prior. Joint approximation for this fixed prior implies arbitrarily small maximum conditional row TV $e$, by dividing by the least cell probability. Force the dummy when unrequested. We give a correction whose extra information cost tends to zero **uniformly over the number of leaves and all priors**, as a function of $e$ and the fixed alphabets.

Consider the original finite witness under independent uniform input and membership. Given any transcript $u$, the posterior factors by the rectangle property. Write $`q_u=\Pr(S=1\mid u)`$ under this reference. After the transcript share a fresh random draw $`Z^*`$ from Bob's output kernel as if requested, regardless of actual membership. Arbitrary versions at unreachable inputs suffice. Publicizing this last draw adds no information conditional on the transcript.

Set $`\tau=\sqrt e`$ for positive $e$. If $`q_u\le\tau`$, Bob sends the membership bit and Alice sends $X$ on membership one. If $`q_u\gt\tau`$, Bob sends a constant and Alice sends a flag and $X$ only on the event $`B_X(Z^*)=0`$, sending a null symbol otherwise. In the second case, take the flag to indicate the need for the input. Alice need not know membership. At a request use a fresh target draw when the input was sent, otherwise $`Z^*`$.

Under the reference, the first case needs disclosure with probability at most $\tau$. The second needs it with probability at most $`e/\tau`$. Indeed membership is independent of $`(X,Z^*)`$ given the transcript, and the reference probability of a requested forbidden output is at most $e$. Hence the total probability of an exceptional send at any fixed pair of inputs is at most $`2|\mathcal X|(\tau+e/\tau)`$. Bob's indicator and Alice's exceptional symbol have entropy tending to zero under every prior, by the binary entropy bound plus the exceptional probability times $`\log_2|\mathcal X|`$. These two messages give supported rows $`B'_x`$ within vanishing maximum TV of the desired law. The same transitions work even when the price is evaluated at a different prior.

Finally choose $`\theta\to0`$ at least the maximum row TV divided by the minimum positive target probability. For small errors $`(1-\theta)B'_x\le B_x`$ entrywise. Use an independent public branch of weight $\theta$ that sends $X$ and samples the residual law $`[B_x-(1-\theta)B'_x]/\theta`$. This can use the same final Alice send, with earlier sends fixed on this branch. The information increase is at most $`\theta\log_2|\mathcal X|`$. When no correction is needed take $\theta$ zero. Merge consecutive sends by the same party or pad with constants. The appended part costs at most one Bob and one Alice message on the one-site tree. This argument controls information before coding, with no free disclosure on the physical wire.

## Universal coding

### A finite menu covering rare cells

Fix a small positive directional slack. For every prior of membership mean $\rho$, even one with zeros, obtain an exact-row witness within this slack. To see this, approximate the prior by one with full support and the same membership mean, using an arbitrarily small mixture of the independent uniform-input law and the desired membership marginal. Use the witness there, corrected if necessary. For fixed transitions the total of (1) in each direction equals

```math
I_P(X;U_1,\ldots,U_k\mid S),\qquad
I_P(S;U_1,\ldots,U_k\mid X),
```

by the chain rule and the sender restrictions. These are uniformly continuous in the prior **independently of the transcript alphabet**. Indeed two induced joint laws at prior TV distance $d$ have TV at most $d$. Splitting off their common mass shows that a conditional entropy of a finite alphabet of size $m$ changes by at most $`H(d)+d\log_2 m`$, by recording the mixture flag. Use this with the small input alphabets in both entropy terms. This permits the move back to the boundary prior.

For each witness and each turn choose as receiver proposal the conditional law of the next symbol given the history and the receiver input under the center prior. Use arbitrary versions at null cells and mix a small positive uniform part into each proposal. The expected log likelihood ratio of the sender law to that proposal is (1) plus an arbitrarily small excess at the center. The log ratio on the actual support is bounded for these fixed finite kernels. Its mean is **affine in the joint prior** with the kernels and proposals fixed. In particular null cells of the center cannot force infinite simulation cost nearby.

Choose upper thresholds per turn, with strictly positive slack over those means even after a small perturbation of the joint prior. Their directional sums fit the budgets plus the prescribed slack, by first reserving enough slack and then dividing the remaining allowance among the finitely many turns. Compactness gives a finite menu of open neighborhoods covering the entire slice of priors with membership mean $\rho$. Use slightly smaller neighborhoods with closures still inside the original ones, chosen before extracting the finite subcover. Their union covers all sufficiently close slices. Thus sufficiently accurate estimates of the true joint type can be used to choose one of finitely many witnesses, with a uniform positive margin in every threshold. All menu choices give exactly the same requested output rows.

### Learning the joint type in one additional message

Use public random positions sampled independently with replacement, say $`\lceil\sqrt n\rceil`$ positions. The party opposite the specified starter sends its input symbols at those positions. The intended starter can now estimate the joint type. For a fixed word pair these samples are iid from its empirical law. For any fixed menu tolerance the failure probability tends to zero uniformly by the variance bound and a finite union bound. Include the resulting menu index with the first main send. No preliminary reply is needed. The sample uses $`O(\sqrt n)`$ bits and the finite index a constant number for each fixed slack.

In the closure case choose a common starter by padding the front of each menu witness with a constant first send if needed, and pad to a common finite length. To keep a specified starter in the result for fixed $k$ one can prepend its single constant bit before the sample turn. This counts as one more message. The later turn lengths are determined by the menu index, which both parties then know. Each direction can be padded to its common budget. Use fresh randomness for the simulations, independent of the type sample. Since every selected witness is row-exact, the conditional ideal output given any menu choice is the target product even on unusual inputs.

### Simulating the conditional turns

At each turn compare with ideal independent one-site transcripts on the actual word pair. The sender knows a product distribution $D$ for the next word of symbols and the receiver knows its product proposal $P$, both depending on local data and past shared histories. They need not know each other's distributions. With $N$ labels use the [finite exponential race](i20-value-feedback.md#general-finite-test) from `5bc7d54cc`. Share independent mean-one exponential clocks on symbol words and labels. The sender minimizes clock divided by its target probability, ignoring zeros, then sends the winning label. Within that label the receiver minimizes clock divided by its proposal probability.

The winning symbol word has law $D$. Given winner $y$ and label, the minimum ratio has mean $`1/N`$. Conditional also on this ratio $t$, competing clocks have independent exponential residuals beyond their lower bounds. A union bound on competitors within the label gives conditional disagreement at most $`tD(y)/P(y)`$, hence at most $`D(y)/(NP(y))`$ after averaging. The race can use independent fresh clocks each turn.

Under ideal histories on any successful menu choice the log ratio at a sampled word is a sum of independent bounded variables across sites. Its mean per site is the chosen affine function of the true joint type, strictly below the turn threshold. Use the ceiling of $n$ times the threshold as the number of transmitted label bits. The upper tail to half the margin is $`O(1/n)`$ by Chebyshev for the fixed menu, and off that tail the disagreement bound is exponentially small. Couple to the ideal races and charge the first disagreement on ideal histories. This avoids conditioning past histories on success. The union over finitely many turns and the type error gives vanishing worst-pair TV. Continuous races can be approximated by fair shared coins since at each length they induce a distribution over finitely many strategy profiles. Finally decrease the slack by diagonalization, giving the claimed overheads.

For fixed $k$, no extra turn is needed if all priors of a given first-input marginal can share the same first transition with a common first-turn cap, leaving the appropriate directional slack for the continuation. Here is a sufficient precise version. Assume a finite menu of such first transitions indexed by neighborhoods of first-input marginals, with finite covering menus of exact-row continuations on each corresponding compact set of joint priors. Require gaps under the common first cap and subsequent directional allowances for each fixed slack. The first sender chooses the first transition by its own type and includes its index and sample symbols in that first send. Use as receiver proposal for that turn the uniform mixture of the finitely many proposed product laws for its possible continuations. The extra log loss is at most log menu size. The exponential race needs no knowledge of that proposal at the sender. The second sender can now estimate joint type and include the continuation choice in its first reply. For one turn there is no continuation. The obstruction below explains why a prior-wise witness assumption cannot generally be substituted for that common first choice.

### Relation to the converse

This coding result uses only the stated prior-wise witness hypotheses. [SYNTH's complementary converse](i20-synth-envelope.md) at `098090125` obtains exactly the prior-wise hypotheses for unrestricted and fixed-depth simulation, respectively. Combined with the coding implication above, the closure test characterizes the unrestricted wire region. Including receiver budgets, take the minimum of each directional wire allowance and the corresponding information allowance divided by the success fraction. I supplied the opposite-order entropy telescope used there. For transcript prefix $\Pi$ and $`U_i=(\Pi,X_{\lt i},S_{\gt i})`$, the nonnegative quantity

```math
\sum_i H(S_i\mid X_i,U_i)-H(S^n\mid X^n,\Pi)
=\sum_i H(X_i\mid S_i,U_i)-H(X^n\mid S^n,\Pi)
```

is equal on both sides by replacing the memberships with inputs in order in the entropy conditional on $\Pi$. Each side is nonnegative by dropping conditioning from the corresponding chain. At an Alice send the decrease on the left equals the sum of its one-site conditional information about membership given local input and history minus the block information about membership given the input and prefix. At a Bob send use the right side. Thus these differences telescope even when conditioning on an overlap has disturbed the original message kernels. The further converse steps and their verification are separate.

## A prior-wise region unattainable with the original two turns

The sample turn can be necessary **even at fixed positive error**. The example modifies [the two-type obstruction](i20-timing-asym.md) at `865c40df3`. Here both types are tested against joint priors and every such prior individually admits the low two-turn prices. The obstruction to a universal two-turn code comes from how one reverse message would have to serve **different** priors.

Take $`\rho=1/2`$ and $`l_n=\lfloor n/2\rfloor`$. A short letter contains 1,000 bits and is reported without noise. A long letter contains 1,228,800 bits and is reported with probability $`t=1/1024`$, otherwise a blank. The two payload alphabets are disjoint, tagged with their types. This very large alphabet is finite and fixed. The expected revealed payload length of a long request is 1,200 bits.

For every prior with this membership marginal, a two-message interactive witness, Bob first, has exact rows and costs

```math
f\le631,\qquad r\lt0.61 .
\qquad (2)
```

In contrast any single two-message scheme attaining forward rate at most 631 at worst TV $`\varepsilon=10^{-8}`$ must have reverse rate greater than 0.619. This discrepancy is at a fixed alphabet and fixed gap. No unweighted traffic comparison is intended.

### Prior-specific witnesses

Let $A$ denote the short-type indicator, and put $`\alpha=\Pr(A=1\mid S=1)`$, $`\gamma=\Pr(A=1\mid S=0)`$. Do not restrict the conditional laws of the payloads. Bob sends two flags in one message.

- The short flag $Y$ equals one on membership one. At membership zero it equals one with probability $`d=\min(1,(0.06+0.2\alpha)/\gamma)`$, using one when $\gamma$ is zero.
- The long flag is zero on membership zero and is an independent Bernoulli $t$ on membership one.

Alice's answer includes the type and includes the payload if its flag is set. Bob ignores nonrequests and handles a missing long payload by a blank. The required rows hold even for pairs absent from the prior. The forward information is at most

```math
1+\frac12[1000\alpha+1200(1-\alpha)+1000\gamma d]\le631 .
```

The type contribution is at most one and each payload costs at most its length when sent. The reverse information is at most $`I(S;Y\mid A)+H(t)`$, since the flags depend only on membership and conditioning on the whole input can only reduce the first flag entropy relative to conditioning on type.

Put $`E(d)=H((1+d)/2)-H(d)/2`$, the information of the short flag without conditioning. Then

```math
I(S;Y\mid A)=E(d)-I(A;Y),\qquad
I(A;Y)\ge\frac{1-d}{1+d}\frac{(\gamma-\alpha)^2}{2\ln2}.
\qquad (3)
```

Indeed $`A,S,Y`$ form a Markov chain in that order. The variance of the posterior short probability given $Y$ is $`(1-d)(\gamma-\alpha)^2/[4(1+d)]`$. Apply Pinsker to the binary posterior relative to the type prior and average.

If $`d\ge0.26`$ then $`E(d)\le E(0.26)\lt0.597`$ by monotonicity. In the other cases $`d\ge0.06`$ and

```math
\gamma-\alpha\ge g(d)=
\begin{cases}
0.06/d,&0.06\le d\le0.2,\\[0pt]
5(0.26-d),&0.2\le d\le0.26 .
\end{cases}
```

The first bound uses $`\alpha\ge0`$ and the second uses $`\gamma\le1`$ in $`\gamma d=0.06+0.2\alpha`$. Both $E$ and $`C(d)=(5/7)(1-d)g(d)^2/(1+d)`$ are decreasing, with $`C(d)\le I(A;Y)`$ since $`\ln2\lt0.7`$. The [integer certificate](i20-timing-universal.py) checks

```math
E(i/1000)-C((i+1)/1000)\lt0.597
\quad(60\le i\lt260).
\qquad (4)
```

For reproducibility, $`2000[E(i/1000)-1]`$ is the base-two log of $`i^i1000^{1000}/(1000+i)^{1000+i}`$. Compare that rational to two raised to the **floor** of $`2000[0.597+C((i+1)/1000)-1]`$ by cross multiplication. Thus (4) gives an interval proof, not a sampled optimum. With $`H(t)\le12/1024\lt0.012`$ this proves (2).

### A common reverse message has limited refinements

It suffices to consider even lengths. Let $`S^n`$ be uniform of weight $`n/2`$. Fix any universal scheme with Bob sending first and Alice second. Write $J$ for the public seed and Bob's message and $M$ for Alice's reply. The law of $`(S^n,J)`$ is the same whatever conditional input law we test. Write $`b_r`$ for the reverse wire budget and put

```math
B_0=\frac1n\sum_i I(S_i;J).
```

Now generate inputs conditionally independently given the request, using uniform payloads within type and

```math
\alpha=0.001,\qquad\gamma=0.5,\qquad
p=1-(\gamma-\alpha)=0.501 .
```

Take a uniformly random ordering of coordinates independently for the proof. In this order let $`U_i=(J,S_{\gt i},X_{\lt i})`$ and put $`B_1=\mathbb E_{\rm order}\sum_i I(S_i;U_i)/n`$. The following comparison is what prevents different joint priors from acting as unrelated coding problems.

```math
p B_1+(1-p) B_0
\le \frac{b_r+\log_2(n+1)}n .
\qquad (5)
```

To prove it, an earlier input can be simulated by independently hiding the membership with probability $p$. If exposed, take type short exactly at membership zero. If hidden, take type short with probability $`\alpha/p`$. In both cases sample the payload uniformly. Thus earlier inputs together are no more informative than the independently exposed memberships and their exposure pattern.

For a uniform position $i$, reveal all peer memberships except a uniformly chosen hidden set of $k$ of them. Let $`G_k`$ be the average additional information this gives about $`S_i`$ conditional on $J$, averaging over the position and hidden set **outside** the information. These numbers are nonnegative. Revealing just the later positions in a uniform ordering leaves each hidden count from zero to $`n-1`$ equally likely. The reverse chain rule gives

```math
\sum_{k=0}^{n-1}G_k
=\sum_i H(S_i\mid J)-H(S^n\mid J)
\le b_r+\log_2(n+1)-nB_0 .
```

Use independence of the public seed and the binomial mode bound. If there are $m$ earlier positions, now reveal also the exposed ones among them. The remaining hidden count has law $`\mathrm{Bin}(m,p)`$, and conditional on that count the hidden peers are uniform. Therefore

```math
n(B_1-B_0)\le \sum_{k=0}^{n-1}G_k
\sum_{m=0}^{n-1}\Pr(\mathrm{Bin}(m,p)=k).
```

Multiplying the inner sum by $p$ gives the probability of seeing the $`(k+1)`$-st success by time $n$, by partitioning over the step of first crossing. It is at most one. This proves (5). The actual request law is a fixed type throughout, with no independence assumption among memberships.

### Forward traffic forces both information levels

Use the following binary prediction bound. For fair membership let $V$ be any auxiliary and produce a binary test from $V$ with fresh randomness. If the one probability at membership one is at least $`1-\varepsilon`$, and at membership zero is at most $d$, then

```math
I(S;V)\ge E(d)-H(\varepsilon).
\qquad (6)
```

Change the test to a one on all requested sites. This costs at most $`H(\varepsilon)`$ entropy of the disagreement bit, and the modified test gives at least $`E(d)`$ information. Apply data processing to the original test.

**Independent short input.** First use independent uniform short letters at every position. Because the inputs are independent of $J$, $`\sum_i I(X_i;M\mid J)\le b_f`$ for forward budget $`b_f`$. Given $J$ and a position, simulate the decoder at a request there by drawing the other memberships and Bob's private randomness from their conditional law. They are independent of the input and reply given $J$ under this test. Let $`z_i(J)`$ be the resulting probability of correctly decoding a fresh uniform short letter from the reply channel conditional on $J$. Use zero for impossible requests. The mean of this number at membership one is at least $`1-\varepsilon`$ by worst-pair TV. Even at membership zero the same hypothetical decoder can be applied to the identical reply channel. For each $J$, Fano's inequality gives information at least $`1000z_i(J)-1`$ about the short letter. This follows also by sending the error bit and accounting for at most 1,000 bits on failures.

With $`d_0`$ the mean of $`z_i(J)`$ on membership zero averaged over a uniform site, we obtain

```math
631+o(1)\ge b_f/n\ge 500(1-\varepsilon+d_0)-1 .
```

Hence $`d_0\le0.265`$ eventually. Apply (6) to the auxiliary consisting of position and $J$ using the probabilities $`z_i(J)`$.

**Correlated input.** Now use the short-type frequencies of (5). For each ordering,

```math
b_f\ge I(X^n;M\mid J,S^n)
=\sum_i I(X_i;M\mid U_i,S_i).
```

Indeed the later inputs are fresh conditional on their memberships. Given $`U_i,S_i`$, the earlier memberships and Bob's remaining randomness are independent of $`(X_i,M)`$. Thus they may be dropped from the conditioning in the forward chain rule. Moreover the reply channel given $`X_i,U_i`$ does not depend on $`S_i`$, since Alice sees only her word and $J$, with the later inputs drawn given the known later memberships. This argument uses exactly the original untilted law.

At each $`U_i`$, use the hypothetical decoder at membership one as above, separately assessing success on a fresh short and a fresh long payload. Call their probabilities $`z_i,w_i`$, using zero for impossible requests. Since both types have positive probability on requests and the conditional law of $`X_i`$ given $`S_i`$ is independent of $`U_i`$, the means of $`z_i,w_i`$ at membership one are at least $`1-\varepsilon,t-\varepsilon`$, respectively. Correct decoding of a long payload counts only an actual correct reveal. Full block TV implies these bounds after conditioning on any fixed word and averaging over the desired type.

Drop the information about type and apply Fano inside each type. Retain the short contribution also on unrequested sites, using the same reply channel and decoder. With $`d_1`$ the unrequested mean of $`z_i`$ over sites and orders,

```math
631+o(1)\ge
\frac12\big[1000\alpha(1-\varepsilon)
+1200(1-\alpha)(1-1024\varepsilon)
+1000\gamma d_1\big]-1 .
```

Thus $`d_1\le0.13`$ eventually. Apply (6) with the order, site and $`U_i`$ as auxiliary. Both (6) applications use independent fair membership at the sampled site relative to the site and ordering labels, so their mutual informations are exactly $`B_0,B_1`$. The [integer checks](i20-timing-universal.py) give $`E(0.265)\gt0.531`$, $`E(0.13)\gt0.709`$. Since $`H(\varepsilon)\lt0.0001`$, (5) yields

```math
\liminf_{n\to\infty,\ 2\mid n} b_r/n\ge0.501\cdot0.7089+0.499\cdot0.5309\gt0.619 .
```

This contradicts (2) for any attempted universal two-message realization. A final message by Bob cannot help his own output and can be simulated locally. Consequently a two-message protocol starting with Alice cannot bypass the lower bound either, and three messages starting with Bob are also insufficient. By the compilation theorem three starting with Alice suffice, and four starting with Bob suffice. This proves both claimed overheads.

## Checks and scope

The [Lean checks](i20-timing-universal.lean) cover the crossing probability sum from its recursion, the averaged budget transfer, the two frequency inequalities in (3)–(4) and the last strict numerical gap. All report propext, Classical.choice and Quot.sound at trust zero. The [Python certificate](i20-timing-universal.py) uses integer and rational comparisons throughout. It checks (4) on 200 complete intervals, three entropy endpoints, the two Fano rearrangements, 1,050 crossing identities and 1,364 conditional type probabilities for the exposure coupling. The coding, compactness and information arguments are hand proofs.

```sh
p="$PWD/metrics/information-dec20/i20-timing-universal"
python3.13 -B "$p.py"
(cd $HOME/Workspace/math && $HOME/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p.lean")
```

The overhead lower bound separates directional wire regions at the stated fixed error. It does not specify an optimal message overhead for every prior family, nor show an overhead obstruction for receiver information alone. Independent replication and priority remain open.
