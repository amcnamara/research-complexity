# Vanishing error can require a growing initial header

TIMING · `i20-timing-header` · 20 December 2026 · start `b221a52b3`

**There is a fixed finite channel and a fixed directional rate pair at which every diverging sublinear Alice header suffices and every bounded header fails.** For a target TV error $`\varepsilon_n\to0`$ with $`\log(1/\varepsilon_n)=o(n)`$, the necessary and sufficient header length on this example is of order $`\log(1/\varepsilon_n)`$. Every fixed positive tolerance permits a constant header depending on the tolerance. The lower bound allows Alice to choose an arbitrary randomized summary of the whole word.

## Test and general obstruction

Alice holds any word $`x^n`$ and Bob any binary word $`s^n`$ of weight $`\lfloor\rho n\rfloor`$, with $`0\lt\rho\lt1`$ fixed. Bob must report independent outputs of a fixed finite channel at requested positions and dummy symbols elsewhere. Denote this one-site kernel by $`K(z\mid x,s)`$. The error $`e_n`$ is the maximum over pairs of TV of the report word from its target, after averaging all tapes. There are unlimited independent shared coins, private randomness and no other observations.

Alice sends an initial header $H$ with at most $`L_n`$ possible values. Bob sends a word $B$ and Alice replies with $M$. Charge all framing and headers in worst-path rates $`f,r`$, respectively forward and reverse in bits per site, allowing sublinear overhead. All alphabets besides block records are fixed, and logs are base two.

The [one-bit test](i20-supervisor-header.md) at `f068de6b4` improves the half-overlap guarantee from [`ab4cfc30a`](i20-check-tolerance.md). Its sample vote establishes an upper bound as the header grows. A converse must address partitions by the entire input, since Alice can learn her own empirical marginal without sampling. Here the two tests have the **same Alice word distribution**. The argument isolates the information about that word forced into Bob's message.

For a full-support joint law $P$ of $`X,S`$ of request mean $`\rho`$ write $`P^\circ=P_X P_S`$. For a law $Q$ equal to either one, let $`\mathcal U_Q(f)`$ consist of finite first kernels $`U\mid S`$ for which a finite continuation exists with

```math
 Q(x,s)P(u\mid s)P(v\mid x,u)P(z\mid s,u,v),\qquad
 P(z\mid x,s)=K(z\mid x,s),\qquad I_Q(X;V\mid S,U)\le f .
```

The two minima below can use different kernels. In **both objectives** evaluate information under the correlated law $P$, even for a kernel tested for feasibility at $`P^\circ`$. Empty minima are infinite.

```math
 R_P(f)=\min_{U\in\mathcal U_P(f)} I_P(S;U\mid X),
 \qquad
 G_P(f)=\min_{U\in\mathcal U_{P^\circ}(f)} I_P(X;U).
```

The general necessary condition is

```math
 \log L_n=o(n),\quad L_n e_n\longrightarrow0
 \quad\Longrightarrow\quad
 r\ge R_P(f)+G_P(f)\quad\text{for every such }P .
 \qquad (1)
```

The implication holds on subsequences. The first term is the usual directional price from [Yassaee, Gohari and Aref, v2, Theorem 1 (3)](https://arxiv.org/pdf/1203.3217v2#page=3) with two messages, a known iid prior and unlimited shared randomness. Their condition for this single prior does not require service of a second input law with the same first record. The second term comes from that shared record. A positive gap in (1) implies $`\liminf L_n e_n\gt0`$ for subexponential header alphabets.

We use compactness for the displayed minima and for approximate witnesses with rate and row errors tending to zero. Replace the continuation $V$ by its sampled would-be report on request, using the decoder at membership one, and output a dummy otherwise. This keeps the requested rows and only lowers the forward information. Now a first symbol can be described by its posterior probability of membership and the finite channel of this would-be report given the input. Preserve their averages of the posterior, the contributions to the requested joint input and report probabilities, the forward conditional information and the conditional entropies in the objective. These are continuous functions on the compact parameter set. In particular the law of $U$ and its membership posterior are identical under the two tests, so the conditional entropy of $X$ under $P$ uses the same posterior. Carathéodory gives a bounded number of symbols. Taking limits is now legitimate, including at zero posterior entries.

## The correlated experiment

Bundle the randomness into $C$, the full finite deterministic strategy tables, independently of inputs. This is for analysis of wire only. Draw $`S^n`$ uniformly at its weight, then $`X_1^n`$ independently by site given membership using $`P_{X\mid S}`$. Write $`J=(C,H,B)`$. Given $`S^n,C`$, all dependence of $J$ on $`X_1^n`$ is through the header. In particular

```math
 \begin{aligned}
 I(X_1^n;J\mid S^n)&\le\log L_n,\\[0pt]
 I(S^n;J\mid X_1^n)+I(X_1^n;J)
 &=I(S^n,X_1^n;J)\le nr+o(n).
 \end{aligned}
 \qquad (2)
```

Here the last inequality charges the header and Bob word given $C$, including any bounded-length framing slack.

Let $I$ be a uniform independent index. Use $`X,S,Z`$ for sampled letters, $`V=M`$, and $`U=(I,J,X_{1,\lt I},S_{\gt I})`$. We claim

```math
 \liminf n^{-1}I(S^n;J\mid X_1^n)\ge R_P(f).
 \qquad (3)
```

For clarity, use the mixed orders of [`87c6e85f3`](i20-synth-firstturn.md#paying-for-the-first-auxiliary) directly. For $`W=J`$ or $`W=(J,M)`$, put $`U_W=(I,W,X_{1,\lt I},S_{\gt I})`$. The two expressions

```math
 D_W=nH(X\mid S,U_W)-H(X_1^n\mid S^n,W)
     =nH(S\mid X,U_W)-H(S^n\mid X_1^n,W)
```

are equal by telescoping hybrid word entropies, and nonnegative by dropping conditioning in the chain rule. Since the input is conditionally memoryless and $M$ is deterministic given the input and $J$,

```math
 \begin{aligned}
 nI(X;U\mid S)&=I(X_1^n;J\mid S^n)-D_J,\\[0pt]
 nI(S;V\mid X,U)&=D_J-D_{J,M},\\[0pt]
 nI(X;Z\mid S,U,V)&\le D_{J,M}.
 \end{aligned}
```

The last inequality follows by conditioning the residual entropy on the whole membership and expanding forward, since Bob's output is then determined. Thus the three defects sum to $`o(n)`$ after multiplication by $n$. Also $`nI(X;U,V\mid S)\le\log L_n+H(M)\le nf+o(n)`$. From the reverse expression for $`D_J`$,

```math
 nI(S;U\mid X)\le I(S^n;J\mid X_1^n)+\log_2(n+1).
```

Indeed the initial conditional entropy deficit of membership given the word is bounded by the total correlation of the input pairs, at most $`\log_2(n+1)`$ by conditioning iid membership on its modal count with mean equal to the actual density.

Replace the sampled law by the product of its input law and the three kernels in the definition of feasibility. Its divergence to this replacement is the sum of the unscaled defects, so TV tends to zero. We may also replace the input law by $P$, since the density converges. All prices change by $`o(1)`$ by conditional entropy continuity on fixed $X,S$, regardless of context sizes. The sampled triple already tends to $PK$ by worst-pair TV. Compactness now gives (3).

## Resampling within a header

In the correlated experiment keep $`S^n,C,H,B`$. Draw a replacement word $`X_0^n`$ from the marginal law of $`X_1^n`$ conditional on $`C,H`$, independently of membership given those variables. Recompute the reply and output using this word. It reproduces the header exactly, hence also Bob's message. The entire law of $`S^n,J`$ is unchanged. In this new experiment

```math
 X_0^n\perp S^n\mid J,\qquad I(X_0^n;J)\le\log L_n,
```

because $`X_0^n,C`$ have the original independent marginals and $B$ is a function of membership and the header given the tables.

Compare with a base experiment where Alice draws independently of $`S^n,C`$ from the same unconditional word marginal and runs the protocol. For any event $E$ of this experiment,

```math
 \Pr_{\rm resampled}(E)^2\le L_n\Pr_{\rm base}(E).
 \qquad (4)
```

Fix $C$ and let $`p_h`$ be the common header marginal. Write $`x_h,y_h`$ for the two subprobabilities of $E$ at header $h$ under resampling and base respectively. Their likelihood ratio at fixed word and membership, on support, is the correlated conditional header probability given membership and $C$ divided by $`p_h`$. Hence $`x_h\le p_h`$ and $`p_h x_h\le y_h`$. Cauchy gives $`(\sum_h x_h)^2\le L_n\sum_h y_h`$. Average over $C$ using Jensen.

Under the base law with ideal report, the empirical triple law concentrates exponentially at $`P^\circ K`$ for every fixed positive tolerance. Indeed Alice's marginal can be generated with an independent copy of the fixed-weight membership. Start with two iid membership sequences at the actual density and condition both counts to their modes. The polynomial conditioning factor preserves exponential concentration, and the one-letter law converges. The real base protocol adds at most $`e_n`$ to each deviation probability. By (4) and the hypotheses of (1), under resampling this empirical law still converges in probability. This proves convergence of the sampled triple without assuming block accuracy after altering the tables' conditional distribution.

Use $`U_0=(I,J)`$ and the new reply $`V_0`$. The sampled input is asymptotically independent of $`S,U_0`$, since

```math
 nI(X_{0I};S_I,U_0)=nI(X_{0I};U_0)
 \le nH(X_{0I})-H(X_0^n\mid J)\le \log_2(n+1)+\log L_n .
```

The last inequality uses total correlation of the word marginal as above. The two remaining Markov conditions are exact. Given $J$, the membership word and the replacement input with its reply are independent. Thus the reply can be sampled from the sampled input and $`U_0`$ alone even given the current membership. The remaining membership coordinates for the output can be sampled given the current membership and $`U_0`$ independently of that input and reply. Also

```math
 nI(X_{0I};V_0\mid S_I,U_0)
 \le H(V_0)+\log_2(n+1)+\log L_n\le nf+o(n)
```

by the same entropy estimate with the reply included. Replace the sampled law by $`P^\circ`$ and its three kernels as before. The change is vanishing in TV and the resulting first kernel is exactly the conditional law of $`U_0`$ given $`S_I`$ from the correlated experiment.

## Why the second price is paid

Return to the correlated input. By conditional independence across sites given membership before sending, and (2),

```math
 n I(X_{1I};U_0\mid S_I)
 \le I(X_1^n;J\mid S^n)\le\log L_n .
```

Thus the law of $`X_{1I},S_I,U_0`$ approaches in TV the correlated law $P$ with the same first kernel as in the independent test. Moreover

```math
 n I(X_{1I};U_0)\le I(X_1^n;J)+\log_2(n+1)
```

by total correlation again. The compactness argument for $`G_P`$ now yields $`\liminf n^{-1} I(X_1^n;J)\ge G_P(f)`$. Together with (2)–(3) this proves (1). Distinct contexts were essential. The correlated test uses input history and future memberships for (3), while the resampled test uses only the index and the common first record.

## A fixed channel with a strict gap

Use the short and long payloads of [the mark construction](i20-timing-intersection.md#payloads-and-mark-prices) at `b221a52b3` with new parameters. Take $`\rho=1/2`$, $`b=1/2`$, $`c=1/100`$, an even positive integer $m$ and $`t=1/j`$ for a positive integer $j$. A short input always reveals its $m$ bits on request. A long input reveals its $`N=j(1+b)m`$ bits with probability $t$ and otherwise gives a blank. Reveals identify their type. Set

```math
 f=3+(1+b+c)m/2,\quad
 d(a,g)=\min\{1,(c+ba)/g\},\quad
 R_*=\max_{0\le a,g\le1}F_{a,g}(d(a,g)),
 \qquad (5)
```

with $`d(a,0)=1`$. Here $`a,g`$ are the short probabilities on requests and nonrequests. For type bit $A$ and mark $`K_d`$ always one on requests and one with probability $d$ otherwise, conditionally independent given $S$, put

```math
 F_{a,g}(d)=I(S;K_d\mid A),\qquad E(d)=I(S;K_d)=h((1+d)/2)-h(d)/2 .
```

The objective is continuous, $`F_{a,g}(d)\le E(d)`$ by the Markov chain and $E$ decreases by adding false positives. We have

```math
 F_{0,1/5}(1/20)\gt3/4\gt E(1/4).
 \qquad (6)
```

These comparisons follow by clearing rational denominators and exponentiating, as in the accompanying exact check. If $`g\le1/25`$ then $`d\ge1/4`$. If $`a\ge g`$ then $`d\ge1/2`$. Consequently every maximizer has $`g\gt1/25`$ and $`a\lt g`$. For such a point, writing $`u=(a+g)/2`$, the independent test has

```math
 d(u,u)=b+c/u\lt1 .
```

In particular $`I(A;K_{d(u,u)})`$ computed at the correlated point is strictly positive. The covariance is $`(a-g)(1-d(u,u))/4`$. By continuity choose a **fixed interior** point $`0\lt a\lt g\lt1`$ sufficiently close to a maximizer that

```math
 F_{a,g}(d(a,g))+I(A;K_{d(u,u)})\gt R_* .
 \qquad (7)
```

Take $P$ at this point with uniform payloads within type. For any exact witness feasible at this $P$, mark every first symbol possible on requests. Let $q$ be the mark probability on nonrequests. Then

```math
 f\ge \frac m2[a+(1-a)(1+b)+gq],\qquad
 q\le d_m(a,g):=\min\{1,(c+ba+6/m)/g\}.
```

Indeed every short payload must be recoverable on each such marked symbol by the requested decoder. The reply law at the same symbol and short input works with this hypothetical decoder also on nonrequests. The requested long output carries $`tN`$ payload bits in mutual information. Conditioning further on type drops only its nonnegative information, and the first symbol is independent of the payload given type and membership. This proves the bound, including for the independent test with $`a,g`$ replaced by $`u,u`$.

The first symbol can therefore be degraded to the mark at the indicated ceiling. By data processing in the two tests,

```math
 R_P(f)+G_P(f)\ge F_{a,g}(d_m(a,g))+I(A;K_{d_m(u,u)}).
 \qquad (8)
```

For the second term, the mark derived from the independent test uses the same kernel given membership when evaluated at $P$. Choose $m$ large enough that the right side of (8) still exceeds $`R_*`$, then choose $r$ strictly between them. Finally choose $j$ large enough that $`R_*+h(t/2)\lt r`$. All of these parameters are fixed before taking the block limit. By (1) no bounded header gives vanishing TV at these rates.

## A sublinear header achieves these rates

For a word pair let $`a,g`$ now denote its empirical short proportions. At a center pair of proportions Bob uses mark $`K_{d(a,g)}`$ and independently the long reveal flag, Bernoulli $t$ on requests and zero elsewhere. Alice includes short payloads on the mark and long payloads on the flag, with two bits per position for type and presence, padding and a fixed fallback on overflow. At half density the ideal expected length per site at that center is

```math
 2+\tfrac m2[a+(1-a)(1+b)+g\,d(a,g)]\le f-1 .
```

The two labels in Bob's single word cost at most $`R_*+h(t/2)`$ per site plus arbitrarily small slack. Use the [shared clock rule](i20-timing-common.md#shared-clock-rule) for independent sites, with the mark proposal conditional on type at the center and a Bernoulli $`t/2`$ proposal for the flag. Smooth the mark proposal by a small uniform mixture. The mean log ratios at the center are at most $`F_{a,g}(d(a,g))`$ plus the smoothing slack, and $`h(t/2)`$, respectively. The fixed proposals and sender kernels keep these means and the expected reply length within budget in a neighborhood, since each mean is affine in the actual proportions at fixed density. The rounding of the request count costs $`O(1/n)`$ per site. With fixed positive margins the bounded independent log ratios and length contributions concentrate exponentially. The clock disagreement probability conditional on a sender word is at most its sender-to-proposal likelihood ratio divided by the label count. Thus both decoding failures and overflow together cost exponentially small probability. Correct decoding without overflow realizes the requested product via the ideal flags.

Choose finitely many rules with smaller neighborhoods covering the square and closures inside the coding neighborhoods. Alice sends her type bits at $`h_n`$ independent public uniform sample positions. Bob estimates the short proportions from the sampled joint frequencies and the known two group sizes. A fixed sufficiently small uniform accuracy suffices to select a valid rule, with its index sent in his word. For example select any smaller neighborhood containing the estimate clipped to the square. Its closure has positive distance from the complement of the coding neighborhood whenever that complement is nonempty. Use fresh randomness after the selection. A bounded-sum estimate and the finite rule set give constants $`C_0,c_0\gt0`$ such that

```math
 e_n\le C_0\exp(-c_0 h_n)+C_0\exp(-c_0 n).
 \qquad (9)
```

All public random choices may be approximated to exponentially small TV by finite shared coins on the induced finite strategy tables. The sample, rule index, label rounding and framing are all charged. For sublinear $`h_n`$ even the fixed slack in the reply suffices to cover the extra forward cost.

Conversely an initial word of at most $`h_n`$ bits has $`L_n\le2^{h_n+1}`$. By the strict gap in (8) any sequence within the rate caps with sublinear header must have $`\liminf 2^{h_n} e_n\gt0`$. This and (9) give the claimed order for vanishing subexponential targets. The sample length need not grow at any particular speed for vanishing TV alone.

## Checks and scope

[Lean](i20-timing-header.lean) checks the event transfer within one strategy table, the covariance sign and the strict independent threshold. All three declarations report only propext, Classical.choice and Quot.sound at trust zero. [Python](i20-timing-header.py) checks the two logarithmic comparisons (6) by rational powers, the resampled marginals and 632 event bounds by exact enumeration, and 128 sharp alphabet factors for the event inequality. The last control need not be a request simulation.

```sh
p="$PWD/metrics/information-dec20/i20-timing-header"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```

The information, compactness and coding arguments are hand proofs. Independent review and priority remain open. This is a wire separation. The upper protocol also bounds incoming information by the respective lengths, but conditioning on complete strategy tables in the converse is for wire accounting only. Sufficiency of (1) for arbitrary bounded headers is unresolved.
