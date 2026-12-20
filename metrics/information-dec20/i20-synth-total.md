# An interactive converse with a shared seed budget

SYNTH · `i20-synth-total` · 20 December 2026 · start `0b69a5f69` · for TIMING `i20-timing-universal-seed`

**Claim.** At each joint prior a single limit of finite interactive descriptions must meet both directional charges and the full seed plus wire charge. This applies to fixed worst-pair error below one and arbitrarily growing finite numbers of messages. The key is to separate laws jointly with a cost from which the marginal report entropy has been subtracted.

## Statement

Use [the first-turn model](i20-synth-firstturn.md) at `87c6e85f3`, now with any finite public communication tree per block length. Alice has $`X^n`$ over a fixed finite alphabet and Bob has binary requests $`S^n`$ of weight $l$ with $`l/n\to\rho\in(0,1)`$. Given each pair, the law of Bob's report averaged over independent private tapes and an independent shared seed must be within TV $`1-\beta`$ of the product of a fixed finite channel $`K(z\mid x,s)`$, with $`\beta\gt0`$. A dummy is used off the request. There is no other observation. Speaker, framing and stopping depend on the seed and public path. All transmitted bits are charged.

Let $`s_0,f,r`$ cap the asymptotic seed length, forward bits and reverse bits per site on every path. Receiver information rates $`j_f,j_r`$ use the [same convention](i20-timing-interact.md#result-and-charges) as before, conditioning on seed and receiver tape and maximizing over each fixed receiver input and sender prior. Omitted receiver caps are infinite. In bits put

```math
 f_*=\min(f,j_f/\beta),\qquad r_*=\min(r,j_r/\beta),\qquad w=s_0+f+r.
```

Fix **any** prior $p$ on $`(X,S)`$ with $`p(S=1)=\rho`$. A one-site tree splits by a finite kernel depending on the path and the speaker's input. Include independent public choices in its transcript $T$. Bob finally samples $Z$ from a private kernel given $S,T$. Let $q$ be the induced law of $`(X,S,Z)`$ and put

```math
 F=I(X;T\mid S),\qquad R=I(S;T\mid X),\qquad C=I(Z;T\mid X,S).
```

There exists a sequence of these finite trees under $p$ with

```math
 q\to pK,\qquad
 \limsup F\le f_*,\qquad
 \limsup R\le r_*,\qquad
 \limsup(F+R+C)\le w. \qquad (1)
```

Trees may depend on the prior. A subsequence gives simultaneous limits of the three costs. No row condition is asserted on prior-null cells.

[Yassaee, Gohari and Aref, v2, Theorem 1 (3)](https://arxiv.org/pdf/1203.3217v2#page=3) gives the wire and seed charges for fixed iid synthesis at vanishing error, taking one output constant. The [discussion after Theorem 2](https://arxiv.org/pdf/1203.3217v2#page=4) relaxes the first-message restriction when extra turns are allowed. Their fixed-turn statement alone does not supply a converse uniform over depth, exact request weight and fixed overlap. Here (1) is necessary. TIMING handles sufficiency. The [two-message bound](i20-synth-firstturn.md) retains a separate first-message restriction when the order is prescribed.

## One finite entropy budget

Choose $`p_n`$ by retaining the conditionals of $p$ given membership and changing the membership probability to $`l/n`$. Intersect the actual and ideal laws of inputs and report on the iid prior conditioned on weight $l$. Take pointwise minima, lift using the actual conditional record law and normalize to $Q$ of retained mass $`\alpha\ge\beta`$. Set $`d=\log_2((n+1)/\alpha)`$. The selected triple of words has divergence at most $d$ to $`(p_nK)^{\otimes n}`$ and the selected full record has divergence at most $d$ to the unconditioned iid protocol. Both follow by domination since the weight event has probability at least $`1/(n+1)`$.

Write $J$ for the seed, $`H_t`$ for the public record including $J$ through turn $t$ and $`B=H_m`$ for the final record, padding with null symbols. In the following all information uses $Q$. Let $`D_0`$ be divergence of the words of inputs and seed to the iid pair law times the original seed law. At each turn let $`\ell_t`$ be the information the message carries about the other input word given the speaker's word and public history. Take this conditionally at each history and average. Write $`e=I(X^n;Z^n\mid S^n,B)`$. Then

```math
 D_0+\sum_t\ell_t+e\le d. \qquad (2)
```

This is [the single divergence estimate](i20-check-envelope.md#one-entropy-budget) at `e5d4be18d`. In the reference protocol, restrictions on the tapes factor given inputs and history. Each conditional divergence to a reference message kernel therefore pays the information about the nonspeaker, and the output kernel pays $e$. No independence after selection is assumed.

Let $I$ be an independent uniform position and write $X,S,Z$ for its letters. Set $`U=(I,X_{\lt I},S_{\gt I},B)`$ and denote by $`F_Q,R_Q,C_Q`$ the three information expressions with $U$ in place of $T$. They satisfy

```math
 n(F_Q+R_Q+C_Q)\le H(B)+2d . \qquad (3)
```

To prove this write $x,y,o$ for the deficits $n$ times the sampled conditional entropy minus the corresponding block conditional entropy, respectively for $`X\mid S`$, $`S\mid X`$ and $`Z\mid X,S`$. They are nonnegative. Conditional cross entropy to the iid reference gives

```math
 x+I(X^n;J\mid S^n)\le D_0,\qquad y+o\le d .
```

For the first inequality compare $`X^n`$ given $`S^n,J`$ to the product of the one-site conditionals. Its cross entropy is at least $`nH(X\mid S)`$. For the second compare $`(S^n,Z^n)`$ given $`X^n`$ to the corresponding product of target conditionals. Its cross entropy is at least $`nH(S,Z\mid X)`$.

By expanding the remaining input entropies in forward and reverse order and dropping conditioning as in [the two-message estimate](i20-synth-firstturn.md#paying-for-the-first-auxiliary),

```math
 \begin{aligned}
 nF_Q&\le x+I(X^n;B\mid S^n),\\[0pt]
 nR_Q&\le y+I(S^n;B\mid X^n),\\[0pt]
 nC_Q&\le o+I(Z^n;B\mid X^n,S^n).
 \end{aligned}
```

For a message $M$ with speaker and other input words $A,D$ at a fixed history,

```math
 I(A;M\mid D)+I(D;M\mid A)
 = I(A,D;M)+I(D;M\mid A)-I(D;M).
```

Use this also for the seed with $`D=X^n`$. Dropping the last term and summing over all histories and turns bounds the sum of the two block directional informations by

```math
 I(X^n,S^n;B)+I(X^n;J\mid S^n)+\sum_t\ell_t .
```

The first term plus the block report information is at most $H(B)$. This proves (3) by (2). In particular correlated priors cause no per-turn surcharge. Charging the framed path and seed lengths gives $`H(B)\le nw+o(n)`$.

Individually $`F_Q\le f_*+o(1)`$ and $`R_Q\le r_*+o(1)`$. For the former, $`nH(X\mid S)-H(X^n\mid S^n,J,L_B)\le d`$ with Bob's tape $`L_B`$ by the initial conditional divergence. Charge the transcript given these receiver data, drop the tape and use the same entropy expansion. The selected information is bounded by the forward bit cap because the receiver's own turns are forced. It is also bounded by the original worst receiver information plus one bit, divided by $`\alpha`$, by appending the retention flag. Reverse the roles for the other charge.

## Keeping a single witness

The sampled $U$ need not be a valid one-site interactive transcript. We now transfer the *joint* requirements to actual finite trees in the limit.

For real tables $g$ and nonnegative $a,b,c$ define

```math
 \begin{aligned}
 E(u)&=(a+c)H_u(X\mid S)+(b+c)H_u(S\mid X),\\[0pt]
 L(u)&=E(u)+\max_D\left\{
 \mathbb E_{uD}g(X,S,Z)+c\sum_s u_S(s)H(D(\cdot\mid s))\right\}.
 \end{aligned}
```

Here $D$ ranges over Bob's stochastic decoders given $S$. Let $V$ be the supremum of expected $L$ at the leaves of finite trees starting from $u$. It is the least majorant of $L$ concave on each family fixing the row conditionals or fixing the column conditionals, by prepending a legal split and by conditional Jensen. It is bounded and continuous on the closed simplex. Indeed for a fixed tree and decoders the input entropy rewards are conditional entropies of fixed finite letters given transcript and other letter. Their modulus in TV distance $t$ is bounded by $`h_2(t)+t\log k`$ for letter alphabet size $k$ by splitting off the common mass. The payoff and added conditional decoder entropy are bounded and linear in the input law. Taking a supremum gives the same uniform continuity, independently of the depth and transcript alphabet.

The support inequality needed is

```math
 E(p)+\mathbb E_{pK}g+c H_{pK}(Z\mid X,S)
 \le a f_*+b r_*+c w + V(p) . \qquad (4)
```

Indeed, form the set of tree vectors

```math
 \left(q,F,R,F+R-H(Z\mid X,S,T)\right)
```

and enlarge upwards in the last three coordinates. Independent public mixing recorded in $T$ averages these vectors **exactly**. In contrast, two constant but different report laws each have zero report charge, while public mixing with a fair coin makes the transcript carry one report bit for fixed inputs. Subtracting the marginal entropy $`H_q(Z\mid X,S)`$ from the total removes this defect. The target vector uses $`w-H_{pK}(Z\mid X,S)`$ in the last coordinate. Its membership in the closure of this convex set is equivalent to (1) by continuity of the marginal conditional entropy. By finite-dimensional separation it is enough to bound all linear functionals with coefficients $`g,-a,-b,-c`$ as above. Their supremum over the set is $`V(p)-E(p)`$, exactly giving (4). This explains why optimizing three individual bounds separately could lose the common witness.

## From selected posteriors to the envelope

Write $`U_{it}=(X_{\lt i},S_{\gt i},H_t)`$ and $`u_{it}=\mathcal L_Q(X_i,S_i\mid U_{it})`$. The [opposite-order telescope](i20-synth-envelope.md#opposite-order-telescope) at `098090125` applies unchanged. For clarity, the nonnegative gap

```math
 \begin{aligned}
 G_t&=\sum_i H(X_i\mid S_i,U_{it})-H(X^n\mid S^n,H_t)\\[0pt]
 &=\sum_i H(S_i\mid X_i,U_{it})-H(S^n\mid X^n,H_t)
 \end{aligned}
```

has equal expressions by telescoping the mixed strings as $X_i$ replaces $S_i$. At turn $t$ let $`e_{it}`$ be the information of the message about the nonspeaker's letter given the speaker's letter and $`U_{it}`$, averaged according to the public speaker. Subtract the appropriate gap expressions at consecutive turns to get $`G_t-G_{t+1}=\sum_i e_{it}-\ell_t`$. This holds conditionally on each public history before averaging. Since $`G_0\le D_0`$ by conditional cross entropy, and conditioning additionally on all requests and outputs gives $`nI(X;Z\mid S,U)\le G_m+e`$, (2) gives

```math
 \sum_{i,t}e_{it}+n I(X;Z\mid S,U)\le d . \qquad (5)
```

At each terminal posterior choose the decoder $`Q(Z\mid S,U)`$. The average change in bounded payoff is $`O_g(\sqrt{d/n})`$ by (5) and Pinsker. Crucially the decoder entropy reward becomes

```math
 H_Q(Z\mid S,U)\ge H_Q(Z\mid X,S,U)=H_Q(Z\mid X,S)-C_Q.
```

The averaged letter triple has divergence at most $`d/n`$ from $`p_n K`$ by iid comparison and convexity. Hence the mean terminal value of $L$ is at least

```math
 E(p)+\mathbb E_{pK}g+cH_{pK}(Z\mid X,S)
 -aF_Q-bR_Q-c(F_Q+R_Q+C_Q)-o(1).
```

Use the finite bounds above. To finish (4) it remains to bound the terminal mean of $V$ by $`V(p)+o(1)`$.

**Singular starts.** The initial posteriors need not concentrate at $p$. When $`X=S`$ and the weight is fixed, knowing the mixed exterior determines the missing letter. Replace each initial $u$ by $`u_X p_n(S\mid X)`$. Total expected divergence to these replacements summed over sites is bounded by $`D_0`$ by expanding the conditional request divergence in reverse order and dropping $`G_0`$. Thus mean TV goes to zero. The replacements share conditionals, and their average tends to $p$ because the mean input law does. Jensen and continuity give the required initial bound, even on disconnected supports.

**Uniformity in depth.** Apply [the smoothed majorant argument](i20-synth-envelope.md#moving-the-majorant-through-all-turns), with [the independent remainder check](i20-check-envelope.md). Its hypotheses are precisely continuity on the closed simplex, boundedness and the two split concavities established above. Here are the depth estimates to specify the transfer.

* For current and next posteriors $u,v$, replace $v$ by $`w'=v_Xu(S\mid X)`$ at an Alice turn and use the opposite rule for Bob. Both have conditional mean $u$. Put $`A=\|v-u\|_1`$, $`B'=\|v-w'\|_1`$. Summing expectations over all turns and sites gives $`\sum\mathbb E A^2\le kn`$ by the martingale square identity for $k$ input cells and $`\sum\mathbb E(B')^2\le2\ln(2)d`$ by (5).
* Extend $V$ homogeneously, then smooth by averaging independent positive entry multipliers near one. This preserves both split concavities and approximates $V$ uniformly on subprobabilities. Permanently discard entries when first below $`\tau`$. Each is discarded at most once and has expected final discarded mass at most $`\tau`$ by optional sampling. Uniform continuity therefore makes the mean total deletion and restoration error vanish as $`\tau\downarrow0`$ for fixed smoothing.
* Hold the current mask through each update. On the retained face the tangent bound applies to the admissible scaling $`w'`$. Replacing it by $v$ leaves a mean-zero linear term and a remainder bounded by a constant times $`AB'`$ when $`A\le\tau/2`$, by the bounded Hessian away from zero. The sum is $`O(\sqrt{nd})`$. Larger moves have expected count at most $`4kn/\tau^2`$. For these the remainder is bounded by a modulus tending to zero with $`B'`$ plus a bounded gradient times $`B'`$. For fixed $`h\gt0`$ only $`O(d/h^2)`$ moves in expectation have $`B'\gt h`$. Divide by $n$, send $n$ to infinity and then $h$ to zero. Finally remove the threshold and smoothing.

This proves the terminal bound without summing a continuity allowance once per turn. It establishes (4) and (1). No claim of a uniformly bounded number of turns follows.

## Tests and use

[Python](i20-synth-total.py) enumerates 12 finite selected protocols, with exact masses and numerical entropies. Speaker choice and early termination depend on public history. The priors include a correlated full-support law and the diagonal law. The tests check the joint block accounting including the seed term, and a positive entropy gain from averaging the output kernel. Replay [the earlier stress test](i20-check-envelope.py) for a posterior walk of depth up to $`2^{126}`$ whose summed mean absolute errors grow even though the sum of squared errors vanishes. [Lean](i20-synth-total.lean) checks the scalar charge and weighted reward inequalities at trust zero with standard axioms. The entropy identities, separation and envelope transfer are manual.

```sh
python3.13 -B metrics/information-dec20/i20-synth-total.py
python3.13 -B metrics/information-dec20/i20-check-envelope.py
p="$PWD/metrics/information-dec20/i20-synth-total.lean"
(cd "$HOME/Workspace/math" && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p")
```

TIMING explicitly adopted (1) as the hypothesis for `i20-timing-universal-seed`. Support repair must respect the private decoder term. Publishing a sample drawn from that decoder could convert private output entropy into transcript information. Universal coding, any fixed-turn sufficiency and independent verification are outside this converse. Priority remains open.
