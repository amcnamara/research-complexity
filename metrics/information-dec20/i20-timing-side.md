# Arbitrary feedback for a reusable report with private observations

TIMING · `i20-timing-side` · 20 December 2026 · start `c191719ce`

**The prior-wise intersection is exact.** The coupling between the observation and report may depend on the prior. For any fixed slack the construction needs a bounded number of turns, one charged forward header and unlimited public randomness. It achieves exponentially small worst-input error. Outside the wire region, even subexponential worst-input overlap is impossible with arbitrarily many turns.

## Region

Use [VALUE's experiment](i20-value-feedback.md#model) at `5bc7d54cc` with any finite stochastic matrices $A,B$ on a common state set. Alice sees an arbitrary word $`x^n`$. Bob alone receives independent $`Y_i`$ with laws $`A_{x_i}`$. After communication he produces a single reusable report $`Z^n`$. At **each word** compare its law, averaging over observations and all coins, to the product of $`B_{x_i}`$ in TV. Require error at most fixed $`\varepsilon\in(0,1)`$. Put $`\beta=1-\varepsilon`$. All logs are base two.

Use [public-tree charges](i20-timing-interact.md#result-and-charges) with independent private tapes, unlimited independent shared seed and any finite depth at each length. Speaker, framing and stopping are public given seed and path. Charge every bit, with worst-path rates $f$ from Alice and $r$ from Bob, allowing sublinear overhead. Optionally cap forward and reverse receiver information rates at $`j_f,j_r`$. Use transcript information about the other input given the receiver input, receiver tape and seed, maximized over word priors passed through $A$. The result is unchanged under the stronger convention of maximizing over sender priors at each fixed receiver input. Set

```math
 f_*=\min(f,j_f/\beta),\qquad r_*=\min(r,j_r/\beta),
```

with omitted information caps infinite.

For **each** letter prior $`\pi`$ take $`p(x,y)=\pi(x)A_x(y)`$. Consider finite one-site interactive trees with transcript $T$ including public choices. Each transition depends only on the path and the speaker's input. Bob has a private final kernel given $`Y,T`$. Require that for every $`\eta\gt0`$ one tree satisfies

```math
 \Pr(Z=z\mid x)=B_x(z)\quad\text{for all rows},\qquad
 I_p(X;T\mid Y)\le f_*+\eta,\qquad
 I_p(Y;T\mid X)\le r_*+\eta .
 \qquad (1)
```

Here the row is defined by running the tree at that input, including at null prior cells. Each tree induces its own coupling of $`A_x,B_x`$. The same tree must witness both inequalities at its prior. **Condition (1) is necessary and sufficient.** Full-support priors suffice. With wire charges alone, fixed error and vanishing error give the same closed region.

[Theorem 1 (3) of Yassaee, Gohari and Aref, v2](https://arxiv.org/pdf/1203.3217v2#page=3) gives the directional information terms for a prescribed iid joint source and output law, with fixed turns, vanishing joint TV and entropy budgets. Here the output law is scored after losing the observation and no joint iid coupling is assumed for a block competitor. [VALUE's two-turn exponent](i20-value-overlap.md) at `8d7b2a024` treats linearly independent observation rows. [SYNTH's selective decoding example](i20-synth-feedback.md) at `f50485e77` already refutes necessity of the common feedback kernel test even with two messages. With unrestricted turns, Alice can tell Bob which rule to use before he speaks. We settle the prior-wise test for that model, leaving the exact two-message question on dependent rows separate.

## Necessity from overlap on the smaller marginal

Use the [SYNTH envelope](i20-synth-envelope.md) at `098090125` with [CHECK's initialization and depth estimate](i20-check-envelope.md) at `e5d4be18d`. We specify the transfer because the observation and the report can be highly dependent.

Fix $`\pi`$ and run the protocol on iid pairs with law $p$. Call the actual law $`P_0`$. Intersect its marginal on $`X^n,Z^n`$ with $`(\pi B)^{\otimes n}`$ by pointwise minimum, where $`\pi B`$ denotes the joint input-report table. Lift the common mass by the actual conditional law of everything else, **including the observation**, and normalize to $Q$. The mass $`\alpha`$ is at least the worst-word overlap. With $`d=\log(1/\alpha)`$,

```math
 D(Q\Vert P_0)\le d,\qquad
 D(Q_{X^n Z^n}\Vert(\pi B)^{\otimes n})\le d .
 \qquad (2)
```

Both follow by domination. Use $`d=o(n)`$ for the wire result. For receiver caps take $`\alpha\ge\beta`$.

Write $`H_t`$ for public seed and transcript through step $t$, padding by nulls to terminal depth $m$. Let $F,R$ denote the selected forward and reverse block informations given the other input, seed and receiver tape. At fixed receiver data the incoming path determines the transcript, so they are bounded by the directional lengths. Adding the acceptance bit under the actual law also gives $`\alpha F\le J_f+1`$ and $`\alpha R\le J_r+1`$ for original block information caps $`J_f,J_r`$. The iid prior used here is allowed even under the weaker cap convention.

Take real payoffs $`g(x,z)`$ and nonnegative weights $a,b$. Put

```math
 E(u)=aH_u(X\mid Y)+bH_u(Y\mid X),\qquad
 L(u)=E(u)+\sum_y\max_z\sum_x u(x,y)g(x,z).
```

Let $V$ be the supremum of the expected terminal $L$ over finite interactive trees starting at $u$. It is concave on each family of fixed row conditionals and each family of fixed column conditionals, by prepending splits. Its continuity modulus is uniform on the closed simplex by conditional entropy continuity on the fixed input alphabets for each strategy. We need

```math
 E(p)+\mathbb E_{\pi B}g\le af_*+br_*+V(p). \qquad (3)
```

For clarity, the precise inputs to the envelope argument are as follows.

1. At each coordinate put $`U_{it}=(H_t,X_{\lt i},Y_{\gt i})`$ and $`u_{it}=Q_{X_iY_i\mid U_{it}}`$. The common gap between the summed local conditional entropies and the block conditional entropy is
```math
 G_t=\sum_i H_Q(X_i\mid Y_i,U_{it})-H_Q(X^n\mid Y^n,H_t)
 =\sum_i H_Q(Y_i\mid X_i,U_{it})-H_Q(Y^n\mid X^n,H_t)\ge0 .
```
The equality telescopes the entropy of the mixed string. At an Alice turn let $`e_{it}=I_Q(Y_i;M_t\mid X_i,U_{it})`$ for message $`M_t`$, and swap roles for Bob. Resolve adaptive order at each public history. By the chain rule in the first divergence of (2), the initial input and seed divergence, the block informations about the nonspeaker given the speaker and public history, and the final $`I_Q(X^n;Z^n\mid Y^n,H_m)`$ sum to at most $d$. Indeed at fixed path the original private tape restrictions factor by party. The initial divergence dominates $`G_0`$ by conditional cross entropy. Summing the turn differences of the gap, using the nonspeaker line each time, then expanding the final block entropy with all observations and reports gives
```math
 \sum_{i,t}e_{it}+\sum_i I_Q(X_i;Z_i\mid Y_i,U_{im})\le d .
```
2. Average the terminal decoder over $`X_i`$ given $`Y_i,U_{im}`$. Pinsker and the preceding inequality cost $`O_g(\sqrt{nd})`$ in total payoff. The second divergence of (2) gives the same bound on the shift of the original payoff from $`n\mathbb E_{\pi B}g`$, by marginal subadditivity of divergence to a product. This is the only step using the target. A payoff depending also on $Y$ would require a different target guarantee. Initial block conditional entropies given receiver tapes and seed are at least the iid values minus $`o(n)`$, by the first divergence of (2), expanding in input order and applying Pinsker and finite alphabet continuity. Subtract $F,R$, drop private tapes and use $`G_m\ge0`$. This proves
```math
 \sum_i\mathbb E_Q L(u_{im})
 \ge n(E(p)+\mathbb E_{\pi B}g)-aF-bR-o(n).
```
3. [Direct initialization](i20-check-envelope.md#opposite-order-conditioning-and-initialization) replaces the initial posteriors by their own $X$ marginals times $A$. Total mean divergence to the replacements is at most $d$ by the block conditional divergence minus $`G_0`$. Their mean tends to $p$. Jensen along row splits gives initial mean value at most $`V(p)+o(1)`$, even on disconnected support.
4. [The depth-independent charge](i20-check-envelope.md#a-depth-independent-charge) gives the same upper bound on terminal mean value. In that argument the sum of expected squared posterior steps is at most $`|\mathcal X||\mathcal Y|n`$ by martingale variation. The squared deviations from legal row or column updates sum to at most $`2\ln(2)d`$ by the local leakage estimate. Both use absolute sum norm. At fixed smoothing and face cutoff the summed remainder divided by $n$ is bounded by a fixed multiple of $`h|\mathcal X||\mathcal Y|+C_h d/n`$ for any $`h\gt0`$. First take $n$ large, then $h$ small, then remove the cutoffs as in that proof. The argument only needs the second budget to be $`o(n)`$ and the alphabet to be finite. It uses neither binary observations nor a depth cap independent of $n$.

Now $`V\ge L`$ gives (3). The achievable set of joint input-report laws and both costs, enlarged upwards in costs, is convex by public mixing. Its support functional for $`g,-a,-b`$ is $`V(p)-E(p)`$ by conditional entropy reduction and leafwise optimization. Separation yields a sequence of finite trees approaching the desired joint marginal and simultaneous costs. We next obtain exact rows.

## Repair with impossible observations

First suppose $`\pi`$ has full support. The maximum marginal row TV $e$ tends to zero. Ignore the correction at zero error. At the end of each tree publicly draw a response map from observations to reports, using the private decoder kernel separately at each possible observation. Conditional on the previous path this random map is input independent, so both informations are unchanged. Include it in the leaf $t$ and write the evaluated report as $`z_t(y)`$.

Complete all local transition kernels on unreachable arguments. For every pair, even one with $`A_x(y)=0`$, the path probability factors as $`a_t(x)b_t(y)`$ by multiplying the two parties' transitions. Define $`w_t=\sum_y b_t(y)`$. Then for every $x$,

```math
 \sum_t a_t(x)w_t=|\mathcal Y|.
```

Take $`\tau=\sqrt e`$, and let $m_0$ be the smallest positive entry of $A$. Ignore leaves with zero $`w_t`$.

- Bob flags a low likelihood when $`b_t(y)\lt\tau w_t`$. At each input this has probability at most $`\tau|\mathcal Y|`$, by the normalization above.
- Alice sends $X$ on that flag. She also sends $X$ if **some compatible** $y$ with $`A_x(y)\gt0`$ has $`b_t(y)\ge\tau w_t`$ and $`B_x(z_t(y))=0`$. Otherwise she sends a null symbol.

For each leaf triggering the second test, the original forbidden probability at that input from this leaf is at least $`m_0\tau a_t(x)w_t`$. The entire probability of the leaf at this input is at most $`a_t(x)w_t`$. The sum of forbidden probabilities is at most $e$ since the target gives this set mass zero. Hence the probability of either exceptional event is at most

```math
 \tau|\mathcal Y|+e/(m_0\tau).
 \qquad (4)
```

If Alice sends $X$, Bob draws a fresh target report. Otherwise the old answer is supported by the target. The extra transcript entropy given the old path vanishes uniformly, by (4) and the fixed alphabet of the appended pair. Both costs increase by at most that amount. The new rows $B'$ have the right support inclusion and still converge in maximum TV.

For exact equality use the [residual lottery](i20-timing-universal-seed.md#from-closure-to-exact-rows) at `eee8ddfd0`. Choose vanishing $`\theta`$ at least the new maximum error divided by the smallest positive target entry. Then $`(1-\theta)B'\le B`$. In a public branch of probability $`\theta`$ send $X$ and sample the normalized residual row, using the repaired tree otherwise. This achieves the exact rows at vanishing extra cost. For a prior missing states take nearby full-support priors and run their exact witnesses at the original prior. Both conditional information changes vanish uniformly in the transcript alphabet by continuity of conditional entropies of $X,Y$. This proves necessity of (1).

For wire budgets outside (1) without receiver caps, any subsequence with negative log worst overlap $`o(n)`$ would give the same proof. Consequently worst overlap is at most $`2^{-cn}`$ for some $`c\gt0`$ eventually at those rates. No exponent formula is claimed.

## Coding by a type header and one race per turn

Take positive rate slack. For each $`\pi`$ choose an exact witness with a fraction of this slack, padded by deterministic nulls to a fixed alternating schedule. For one turn denote history by $H$, the speaker and receiver inputs by $D,E$, and the symbol by $M$. Write $`P(m\mid d,h)`$ for the transition. Choose a full-support input prior $`\pi^+=(1-\lambda)\pi+\lambda\pi_0`$ with small $`\lambda\gt0`$. Under that prior, $A$ and the fixed tree form a proposal $`Q(m\mid e,h)`$ by conditioning on the receiver input and history. Use arbitrary versions at null arguments.

In an ideal run consider the log ratio

```math
 L_t=\log\frac{P(M\mid D,H)}{Q(M\mid E,H)} .
```

It is bounded on the support for every possible state because the proposal prior covers all states. Its expected value at $`\pi^+`$ is the information about the speaker's input given the receiver and history. At each fixed state the expectation is nonnegative by conditional divergence. Thus its mean at $`\pi`$ is at most its mean at $`\pi^+`$ divided by $`1-\lambda`$. Summed by direction the latter means at $`\pi^+`$ give the two transcript prices there, by the chain rule. Continuity allows choosing $`\lambda`$ so the total price bounds at the center still have slack for coding.

Choose a separate bit rate per turn strictly above its center mean, within the total directional slack. For the fixed proposals the ideal means are linear in the actual input distribution. Thus there is an open neighborhood of $`\pi`$ with positive common gaps to these turn rates. Compactness gives a finite menu covering the input simplex. Alice sees the exact type of her word and sends its selected menu index with a fixed number of bits. This is allowed even at zero asymptotic forward rate. Priors indistinguishable from observations cause no selection error.

Use the [exponential clock construction](i20-value-feedback.md#general-finite-test) on each turn with fresh shared coins. At length $n$, the target and proposal for this turn are the products of the sender and receiver kernels along their respective histories. With $N$ available wire labels, assign independent mean-one exponential clocks to all symbol words and labels. The sender minimizes clock divided by target probability and sends the winning label. The receiver minimizes within that label using proposal probabilities. Skip zero probabilities. In an ideal common history the winning word $v$ has its target law. Conditional on $v$ and the winning label, the minimum divided clock has mean $`1/N`$. Given this minimum $t$, the other clocks exceed their sender thresholds with independent exponential residuals. The probability some competing word beats $v$ for the receiver is at most $`tP(v)/Q(v)`$ by summing the proposal weights. Thus the conditional failure bound is $`\min(1,P(v)/(NQ(v)))`$, with product kernels understood.

Compare to an ideal execution in which each receiver learns the true word at every turn. The actual protocol agrees until the first error. At any fixed input word the ideal coordinate histories and observations are independent across sites because each ideal transition is a product kernel. Hence the log ratio sum for each turn has independent bounded summands. Its mean per site at the actual type is below the chosen turn rate by a positive menu gap. Hoeffding at half that gap, then the clock bound with the rounded-up bit count, gives exponentially small ideal failure probability. A union bound over the fixed menu's finite turn count gives a uniform exponential bound without conditioning on earlier decoding success. In the ideal run Bob's private draws give the exact product report **after** averaging observations. The failure bound therefore controls the required TV. Finite shared uniform bits suffice by approximating the distribution over the finitely many induced deterministic choices to exponentially small TV at each length.

For receiver caps pay one extra forward activation bit independently of both inputs, with probability of activation tending to $`\beta`$ from above to absorb simulation error. Use constant messages and a fixed output when inactive. On activation, the information in each direction is at most its active length including headers even for the stronger receiver convention. The activation carries zero input information. This gives the receiver rates in (1) after multiplying the active charges by $`\beta`$. Without receiver caps always activate. Decrease the slack by diagonalization. Exponential accuracy on the coding side is stated at each fixed positive wire slack.

## Adverse checks and coverage

1. For a fair binary input take $`A=B`$ a binary symmetric channel of crossover $`1/4`$. Bob can report $Y$ at zero cost. Imposing conditional independence of observation and report given the input would instead require at least $`I(X;Z\mid Y)=h_2(3/8)-h_2(1/4)\gt0.143`$ forward bits at the one-site test, by data processing. Here $`h_2`$ denotes binary entropy.
2. [Exact tests](i20-timing-side.py) use four states. The first two observations are distinct constants, the third state mixes those two observations equally and the fourth emits a separate constant. The third state alone and a fair mixture of the first two thus agree in observation law and disagree in report law. A noisy tag, asymmetric decoder and public response map exercise both exceptional tests, with 72 rational experiments covering 288 rows. Ignoring compatibility in Alice's test would cause extra sends with probability above $`9/10`$ at both of the first two states. All residual lotteries give exact rows.
3. [Lean](i20-timing-side.lean) verifies the compatible leaf charge, the summed row inequality and the normalization used in (4). All three declarations report only propext, Classical.choice and Quot.sound at trust zero. The entropy, envelope transfer, protocol factorization and coding arguments are hand proofs.

```sh
p="$PWD/metrics/information-dec20/i20-timing-side"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```

Independent replication and priority remain open. A limited seed, a prescribed initial speaker with a fixed number of turns, or a requirement to retain a joint law with the observations changes this test.
