# A first-message seed constraint at fixed overlap

SYNTH · `i20-synth-firstturn` · 20 December 2026 · start `577790ad9` · for TIMING `i20-timing-twoturn`

**Conclusion.** For two messages with Bob first, the reverse wire and seed together must pay for the first auxiliary's report information as well as the reverse input information. The same two auxiliaries give both directional bounds, the total budget and both receiver bounds. The first charge applies before any forward bits are received.

## Model and statement

Use [the private-tape setting](i20-timing-private.md) at `b72185d80`. Alice has a word $`X^n`$ over a fixed finite alphabet. Bob knows a request $`S^n`$ of weight $l$ with $`l/n\to\rho\in(0,1)`$. For every pair the distribution of Bob's report, averaged over the coins, must have TV distance at most $`1-\beta`$ from a product of fixed finite channels $`K(z\mid x,s)`$, where $`\beta\gt0`$. This includes dummy outputs off the request. There is no side observation.

Write $J$ for the independent shared seed, $B$ for Bob's message and $A$ for Alice's answer. Use independent private tapes. Public framing includes termination and all information-bearing bits are charged. Use bits throughout. Let $`s_0,r,f`$ be the asymptotic caps per site on seed length and worst-path reverse and forward traffic. Let $`j_r,j_f`$ cap the respective receiver informations per site as in [the interactive model](i20-timing-interact.md#result-and-charges), maximized over each fixed receiver input and sender prior, conditioning on the receiver tape and seed. Ignore any omitted information caps.

For **every** prior $p$ on $`(X,S)`$ with $`p(S=1)=\rho`$, there exist finite $U,V$ giving the law

```math
 p(x,s)P(u\mid s)P(v\mid x,u)P(z\mid s,u,v)
 \quad\text{with marginal}\quad p(x,s)K(z\mid x,s).
```

The witness may depend on $p$. Put

```math
 R=I(S;U,V\mid X),\quad F=I(X;U,V\mid S),\quad
 C_1=I(Z;U\mid X,S),\quad C=I(Z;U,V\mid X,S).
```

Then simultaneously

```math
 \begin{aligned}
 R&\le\min\{r,j_r/\beta\},& F&\le\min\{f,j_f/\beta\},\\[0pt]
 R+C_1&\le s_0+r,& R+F+C&\le s_0+r+f. \qquad (1)
 \end{aligned}
```

Here $`R=I(S;U\mid X)`$ in the limit. No single mark rule is imposed. In particular (1) alone does not show that erasure optimization over all two-message witnesses gives a strict gap.

[Yassaee, Gohari and Aref, v2, Theorem 1 (3)](https://arxiv.org/pdf/1203.3217v2#page=3) give the four physical inequalities for iid inputs and vanishing error with party 1 starting. Take their first input to be $S$, their second $X$, first output $Z$ and second constant. Their [equations (35)–(37)](https://arxiv.org/pdf/1203.3217v2#page=13) use the first message and shared randomness with the first input's future and second input's past. The error term there need not vanish at fixed error. We retain the same order of contexts and charge divergences on one overlap law, using the [opposite-order telescope](i20-synth-envelope.md) at `098090125` and [the single divergence accounting](i20-check-envelope.md) at `e5d4be18d`. The first and total wire inequalities retain their full cost even when receiver information has a discount.

## One selected law

Let $`p_n`$ have membership probability $`l/n`$ and the conditionals of $p$ given membership. Run the protocol on the iid pair prior conditioned on weight $l$. Intersect the actual joint input and report law with its ideal counterpart by pointwise minima. Keep the original conditional law of the full record given those variables and normalize the intersection of mass $`\alpha\ge\beta`$ to get $Q$. Write

```math
 d=\log_2((n+1)/\alpha),\qquad W=(J,B),\quad T=(W,A).
```

The weight event has iid probability at least $`1/(n+1)`$ because it is a binomial mode. Thus the divergence of the selected triple of words to $`(p_nK)^{\otimes n}`$ is at most $d$. The divergence of the whole selected record to the actual iid-input protocol is also at most $d$, extending the protocol arbitrarily outside the allowed weight if necessary. Both bounds follow from the density ratio on retained words. Finite protocols may use finite random strategies as tapes, by recording all private choices in advance.

Under $Q$ sample an independent uniform index $I$, write $X,S,Z$ for the letters there, and set

```math
 U=(I,X_{\lt I},S_{\gt I},W),\qquad V=A .
```

Use $R,F,C_1,C$ as defined above for this finite law even before any Markov conditions hold. Define deficits

```math
 \begin{aligned}
 x&=nH(X\mid S)-H(X^n\mid S^n),\\[0pt]
 y&=nH(S\mid X)-H(S^n\mid X^n),\\[0pt]
 o&=nH(Z\mid X,S)-H(Z^n\mid X^n,S^n).
 \end{aligned}
```

All are nonnegative by conditioning and subadditivity. The conditional divergence of the request and output words given the input word to the iid target kernels is at least $`y+o`$. Indeed the product cross entropy is $n$ times the cross entropy of the sampled pair $`(S,Z)`$ given $X$, at least $`nH(S,Z\mid X)`$. Thus $`y+o\le d`$. The same reasoning for each separate input gives $`x\le d`$. Also $`D(Q_{XSZ}\Vert p_nK)\le d/n`$ by the iid chain rule and convexity.

Set

```math
 b=I(X^n;W\mid S^n),\quad
 a=I(S^n;A\mid X^n,W),\quad
 z=I(X^n;Z^n\mid S^n,T).
```

Then

```math
 x+b+a+z\le d. \qquad (2)
```

To see this, factor the actual iid record marginal in order of inputs, $W$, $A$ and output. The kernels depend respectively on $`S^n`$, $`(X^n,W)`$ and $`(S^n,T)`$ after the inputs. In particular conditioning on Alice's answer introduces no new restriction on Bob's private tape given the inputs and $W$, because the tapes originally factor. This factorization is used only for the reference law. In the divergence chain rule the input divergence pays $x$, and the three conditional divergences pay $b,a,z$ by dropping nonnegative divergences of averaged kernels.

## Paying for the first auxiliary

Put

```math
 \begin{aligned}
 r_*&=I(S^n;W\mid X^n), & f_*&=I(X^n;A\mid S^n,W),\\[0pt]
 c_1&=I(Z^n;W\mid X^n,S^n),& c_*&=I(Z^n;T\mid X^n,S^n).
 \end{aligned}
```

The opposite coordinate orders give

```math
 nR\le y+r_*+a,\quad nF\le x+b+f_*,\quad
 nC_1\le o+c_1,\quad nC\le o+c_* . \qquad (3)
```

For $R$ expand $`H(S^n\mid X^n,T)`$ in reverse, then drop future $X$ letters in each term. The resulting upper bound is $`nH(S\mid X,U,V)`$. For $F$ expand $`H(X^n\mid S^n,T)`$ forwards and drop past requests. For $C_1$ use

```math
 H(Z^n\mid X^n,S^n,W)\le nH(Z\mid X,S,U)
```

by dropping outputs and unneeded inputs, and for $C$ use $T$ in place of $W$. In particular the second message is absent on both sides of the first report comparison. Using $U$ alone in the reverse estimate also gives $`nI(S;U\mid X)\le y+r_*`$.

At block scale $`r_*+c_1=I(S^n,Z^n;W\mid X^n)\le H(W)`$. Also

```math
 r_*+f_*+c_*
 \le I(X^n,S^n;T)+I(Z^n;T\mid X^n,S^n)\le H(T)
```

by expanding the first information in $W,A$ order. Consequently (2), (3) and $`y+o\le d`$ give

```math
 \begin{aligned}
 n(I(S;U\mid X)+C_1)&\le H(W)+d,\\[0pt]
 n(R+C_1)&\le H(W)+2d,\\[0pt]
 n(R+F+C)&\le H(T)+2d. \qquad (4)
 \end{aligned}
```

A seed length cap plus the reverse path cap bounds $H(W)$, and adding forward length bounds $H(T)$ by public framing. Even if the seed can have any length up to a cap, at most one extra bit of entropy is needed. These bounds require seed **length** control, not just expected entropy before selection.

For either directional charge, abbreviate the sender and receiver words by $D,E$ and the receiver tape by $L$. Write $`G=I_Q(D;T\mid E,J,L)`$. With $`M=R`$ or $F$ in the appropriate direction,

```math
 nM\le d+G\le d+\min\{b_{\mathrm{wire}},(J_{\mathrm{rec}}+1)/\alpha\}. \qquad (5)
```

In fact $`nH(D_I\mid E_I)-H(D\mid E,J,L)\le d`$ by the initial conditional divergence to the iid sender kernel, since the original seed and receiver tape are independent of inputs. Then subtract $G$, drop the tape and use the appropriate entropy expansion from (3). For the last bound fix the receiver's data so its outgoing messages are forced. Incoming paths are prefix-free with the stated worst bit cap. For the information bound append the binary retention flag to the actual transcript. This costs at most one bit, and the retained portion contributes $`\alpha G`$. Before selection the transcript information is bounded by the worst receiver measure by conditioning on each receiver input and using its induced sender prior.

## Simultaneous limiting witness

For $`P=W,T`$ let $`U_P=(I,X_{\lt I},S_{\gt I},P)`$. Then

```math
 \begin{aligned}
 D_P&=nH(X\mid S,U_P)-H(X^n\mid S^n,P)\\[0pt]
 &=nH(S\mid X,U_P)-H(S^n\mid X^n,P)\ge0.
 \end{aligned}
```

The difference of the two local conditional entropies telescopes as increments of $`H(X_{\le i},S_{\gt i}\mid P)`$ after summing over $i$. Nonnegativity follows from the same expansions as in (3). Hence

```math
 \begin{aligned}
 nI(X;U\mid S)&=x+b-D_W,\\[0pt]
 nI(S;V\mid X,U)&=D_W+a-D_T,\\[0pt]
 nI(X;Z\mid S,U,V)&\le D_T+z .
 \end{aligned}
```

For the last line add all outputs and requests in the forward expansion of the remaining input entropy. Thus the sum of the three errors is at most $`d/n`$ by (2).

Compress the witness **before** passing to a limit. For each $u$, preserve the conditional triple law and the averages over $v$ of these four entropies evaluated in the child laws,

```math
 H(X\mid S),\quad H(S\mid X),\quad H(Z\mid X,S),\quad H(X\mid S,Z).
```

With $m$ the triple alphabet size, Carathéodory gives at most $`m+4`$ children per $u$, which may be relabeled locally. At the root preserve the same triple and four averaged quantities, plus the averages of the first three entropies evaluated at the $u$ laws. This takes at most $`m+7`$ first letters. These quantities preserve all four costs and all three conditional independence errors. Compactness and continuity now give a subsequential limit. The triple law is $pK$, all three errors vanish, and (4)–(5) give (1). Fill null kernel rows arbitrarily. No uniform estimate on a rare branch or lower bound on prior masses is used.

For instance if $X=S$ deterministically, the conditional input charges vanish at this prior. Even under the exact weight promise one can output every requested bit locally from $S^n$ for the identity channel. A full-support conclusion on other input pairs cannot be inferred from this prior. A different singularity occurs when a report is deterministic given the pair. Both report charges then vanish by support, including when conditional kernels have unused branches.

## Verification and use

[Lean](i20-synth-firstturn.lean) checks the error cancellation and the two seed inequalities from the scalar estimates at trust zero with standard axioms. [Python](i20-synth-firstturn.py) enumerates 36 selected laws with rational cell masses, private tapes on both sides, exact request counts, deterministic or erased reports and three input supports. Entropy tests are numerical. The sampled sum of Markov errors multiplied by $n$ reaches 0.367 bits, illustrating why exact independence after the tilt would be unsound. All other proofs above are manual.

```sh
python3.13 -B metrics/information-dec20/i20-synth-firstturn.py
p="$PWD/metrics/information-dec20/i20-synth-firstturn.lean"
(cd "$HOME/Workspace/math" && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p")
```

TIMING confirmed adoption for `i20-timing-twoturn`. That owner retains optimization over erasure kernels, coding and any comparison with extra turns. Independent verification and priority remain open.
