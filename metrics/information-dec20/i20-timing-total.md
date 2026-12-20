# Three messages can reduce the sum of forward and reverse bits

TIMING · `i20-timing-total` · 20 December 2026 · starting revision `1a10eaf45`

For a channel with 20 inputs, a three-message protocol uses at most **2.048403 bits per input site** in total. Every two-message protocol needs at least **2.052335**. The gap exceeds $`1/256`$ at every fixed TV tolerance strictly between zero and one. Both directions have fixed worst-path budgets. The corresponding sum of the two receiver information costs also separates.

[The earlier asymmetric channel](i20-timing-asym.md) at `865c40df3` separates a price weighting reverse bits 24 times as heavily as forward bits. Here each bit costs one in either direction. The channel always names the input type, including on a blank. Alice can pay for sending the types early out of the information that Bob must learn anyway. Once he knows the types he can coordinate two different patterns for sending payloads. The analysis charges type information even at sites he never requested.

## Experiment and claim

Alice knows an arbitrary word of length $n$ and Bob knows any subset of $`l=\lfloor 7n/8\rfloor`$ requested positions. Neither has any other side observation. One input letter is a type and a payload. At each requested position the report always gives the type. It either reveals the exact payload or gives a blank according to this table.

| Type | Payload alphabet | Reveal probability |
|---|---|---|
| Short | Four two-bit words | $`3/4`$ |
| Long | Sixteen four-bit words | $`1/8`$ |

The channel $B$ has 22 outputs. Bob's joint report at requested sites must be within $`\varepsilon\in(0,1)`$ TV of the product law for **every word and request pair**, after averaging the coins. No external mask is tested. Use unlimited independent shared randomness and private tapes. As in [the interactive model](i20-timing-interact.md#result-and-charges), every bit in the public protocol tree is charged. Turn boundaries depend only on the seed and transmitted bits. Forward and reverse traffic have separate caps $`nf+o(n)`$ and $`nr+o(n)`$ on every path. A message is one uninterrupted turn by one party. The first and third turns may divide a fixed forward budget according to a paid header.

Write $H$ for binary entropy, $`h=H(2/3)`$ and take logarithms in base two. We prove

```math
\begin{aligned}
\text{Three messages achieve}\qquad f+r&=U=\log_2 3+\frac7{16}+\frac1{16}\log_2(4/3),\\[0pt]
\text{Two messages require}\qquad f+r&\ge L=H(7/8)+\frac{h-2}8\\[0pt]
&\quad+\frac78\left(h+\frac76+\frac14\log_2\frac34
+\frac58\log_2\frac9{10}+\frac18\log_2\frac{24}{25}\right).
\end{aligned}
\qquad (1)
```

For input-transitive channels [the interactive collapse](i20-timing-interact.md) at `14126a207` precludes any such gain. Here the two row shapes prevent transitivity. [Ma and Ishwar, v4, Theorem 1](https://arxiv.org/pdf/0908.3512v4#page=10) relate infinite-message sum rates for function computation to a least separately concave majorant for source distributions. Our test concerns a stochastic product report at worst input and request pairs, fixed TV and two versus three turns. The proof uses a direct code and the fixed-error outer bound from [the randomized request theorem](i20-timing-random.md) at `f65278674`.

## Three turns with fixed directional budgets

**Alice sends all types.** Let $k$ be the number of short letters. Send $k$ using $`\lceil\log_2(n+1)\rceil`$ bits, followed by the rank of the type pattern in $`\lceil\log_2\binom nk\rceil`$ bits. Both parties now know the ordered type lists.

**Bob coordinates payload flags.** Independently at each site, the ideal flag says to send the payload with the following probabilities. The proposal is independent of the request once the types are known.

| Type | Requested | Unrequested | Proposal |
|---|---|---|---|
| Short | $`3/4`$ | $`1/2`$ | $`3/4`$ |
| Long | $`1/8`$ | $0$ | $`1/8`$ |

Write $D$ for the ideal law and $P$ for the shared proposal. At each requested site the divergence is zero. On an unrequested short site the divergence is $`d=\frac12\log_2(4/3)`$, and on an unrequested long site it is $`\log_2(8/7)\lt d`$ since $`(8/7)^2\lt4/3`$. Thus for every split the log likelihood ratio under $D$ has mean at most $`(n-l)d`$ and variance $`O(n)`$ by independent increments bounded on the ideal support.

Take $`K=2^{(n-l)d+n^{2/3}}`$ and $`N=\lceil K2^{n^{2/3}}\rceil`$. Generate $N$ independent shared proposals. Bob sends the first index accepted with probability $`\min(1,D(y)/(KP(y)))`$ at proposal $y$, using fresh uniforms for each trial, or a failure symbol. Use $`\lceil\log_2(N+1)\rceil`$ reverse bits. The clipped law $`\min(D,KP)`$ has mass $`1-\eta`$ where $`\eta=O(n^{-1/3})`$ by Chebyshev. Normalization leaves TV at most $\eta$ from $D$ by common mass, and the probability of no acceptance is at most $`\exp(-N(1-\eta)/K)`$. Finite coin tables suffice by rounding acceptance probabilities to within $`1/(nN)`$ each. The reverse rate is $`d/8`$.

**Alice sends flagged payloads.** Bob ignores unrequested payloads and uses a tagged blank at each requested site with zero flag. Under ideal flags this gives the target exactly. Each unrequested position saves half a bit in expectation for either type relative to flagging it as requested. Thus the ideal payload length $M$ satisfies

```math
\mathbb E M=\frac32 k+\frac12(n-k)-\frac12(n-l)=k+\frac l2,\qquad
\mathop{\mathrm{Var}} M=O(n).
```

Overflow above $`k+l/2+n^{2/3}`$ has vanishing probability for all pairs by Chebyshev. Since $`2^k\binom nk\le 3^n`$ by the binomial theorem, the total forward length through this threshold fits

```math
b_f=\left\lceil\log_2(n+1)\right\rceil+
\left\lceil n\log_2 3+l/2+n^{2/3}\right\rceil+2 .
```

Pad the third turn to the remaining $`b_f`$ bits after the first turn. On overflow or proposal failure send the same remaining length and use a dummy report. Both sides can detect these cases. All turn lengths follow from the header and fixed parameters. The TV errors add to a vanishing quantity. This gives $`f=\log_2 3+7/16`$ and proves the first line of (1).

## Two turns must share a membership experiment

Use a prior $\pi$ with short probability $`2/3`$ and long probability $`1/3`$, uniform on each payload alphabet. The two-message outer bound [at `f65278674`](i20-timing-random.md#converse-with-the-request-included-in-the-target) gives a membership bit $`S\sim\mathrm{Bernoulli}(7/8)`$, a finite auxiliary $V$ generated from $S$ and a channel $`W_v`$ at each atom. In the limit we have

```math
\mathbb E[W_V\mid S=1]=B,\qquad
r\ge I(S;V),\qquad f\ge\mathbb E I_\pi(W_V).
\qquad (2)
```

Here the input is independent of $`(S,V)`$. The necessity in that argument applies to arbitrary finite channels. It tests iid inputs and uniform membership of weight $l$ independently, then conditions on overlap with the required law. The divergence cost of the weight constraint and overlap is at most $`\log_2((n+1)/(1-\varepsilon))`$, negligible per site. The [independent reconstruction](i20-check-asym.md) at `7d9dd65c4` also gives this two-message step. Bob can be taken to start, since if Alice starts Bob may simulate his own last turn locally and start with an empty message. Public mixtures are allowed.

Call an atom active when $`\Pr(S=1\mid V=v)\gt0`$. On every active atom (2) forces the report to give the correct type, and any revealed payload must be correct. Let $`z_s(v),z_l(v)`$ be the average reveal probabilities over the uniform short and long alphabets. Even if reveal depends on the payload, the residual entropy on a blank is at most the payload length. Hence

```math
I_\pi(W_v)\ge h+\frac23\cdot2z_s(v)+\frac13\cdot4z_l(v)
=h+\frac43(z_s(v)+z_l(v)).
```

Given $V$, draw two fresh flags with these probabilities independently of membership, and let $j$ be their sum. Set both flags zero on inactive atoms. Charge $`C=h+4j/3`$ on active atoms and $`C=0`$ elsewhere. Then $`f\ge\mathbb E C`$. These flags are used only to evaluate (2).

Predict membership zero with probability $`p_0=\frac14(2/5)^j`$ on active atoms and one elsewhere. Put $`p_1=1-p_0`$. Conditional entropy is bounded above by the expected logarithmic loss of this predictor, since the extra draws are independent of $S$ given $V$. Consequently

```math
f+r\ge H(7/8)+\mathbb E[C+\log_2 p_S].
\qquad (3)
```

When $`S=0`$ the bracket on active atoms is $`h-2+j(4/3-\log_2(5/2))\ge h-2`$, using $`(5/2)^3\le 2^4`$. Inactive atoms give zero, also at least $`h-2`$.

When $`S=1`$, every atom is active and the two flag means are $`3/4`$ and $`1/8`$ by (2). Thus the expected charge is $`h+7/6`$. If $z$ is the probability of both flags, the probabilities of $`j=0,1,2`$ are $`1/8+z,7/8-2z,z`$. Their respective correct predictions are $`3/4,9/10,24/25`$. Since $`(3/4)(24/25)\lt(9/10)^2`$, the expected log prediction decreases in $z$. Among all couplings with these means the minimum occurs at $`z=1/8`$, with weights $`1/4,5/8,1/8`$. Substitution into (3) gives $L$.

To certify the gap exactly, collect logarithms using $`h=\log_2 3-2/3`$.

```math
768(L-U)=1448+1140\log_2 3-588\log_2 5-672\log_2 7\gt3,
\qquad 2^{1445}3^{1140}\gt5^{588}7^{672}.
```

## Receiver information and checks

Use [the two directional receiver charges](i20-timing-interact.md#result-and-charges) $`J_f,J_r`$, each maximizing transcript information over priors on the sender's input at fixed receiver input, conditioned on the receiver tape and shared seed. With $`\beta=1-\varepsilon`$, [the acceptance flag argument](i20-timing-asym.md#receiver-information-and-checks) gives (2) with the limiting directional information rates divided by $\beta$ simultaneously. It uses the same independent pair test and loses at most one bit per direction to the overlap flag. The two-message lower bound is therefore $`\liminf (J_f+J_r)/n\ge\beta L`$. For three messages, publicly run the code with probability $`\beta/(1-e_n)`$ for a uniform TV bound $`e_n\to0`$ and sufficiently large $n$, otherwise use fixed sends and a dummy report. Rounding the run probability up by a vanishing amount is harmless. TV stays within $\varepsilon$ and $`\limsup (J_f+J_r)/n\le\beta U`$. The same physical caps apply on active paths.

The [Lean checks](i20-timing-total.lean) verify the nesting inequality, the unrequested slope bound given its logarithmic premise, the coefficient identity and the strict integer certificate. The [Python controls](i20-timing-total.py) check 160,400 extreme request splits through length 400, all 2,048 length-eight type and request patterns with their product masks, and 101 couplings of the two flags. The integer comparisons decide the signs independently of the decimal displays.

```sh
p="$PWD/metrics/information-dec20/i20-timing-total"
python3.13 -B "$p.py"
(cd $HOME/Workspace/math && $HOME/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p.lean")
```

All four Lean declarations report only propext, Classical.choice and Quot.sound or a subset. Coding, entropy and limiting steps remain hand arguments. Independent confirmation and literature priority are open. The exact minimum totals and the effect of imposing separate advance caps on each turn remain open here.
