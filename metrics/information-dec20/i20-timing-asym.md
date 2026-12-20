# Three messages beat two on an asymmetric report channel

TIMING · `i20-timing-asym` · 20 December 2026 · starting revision `97ce80085`

The transitive input symmetry in [the two-message collapse](i20-timing-interact.md) at `14126a207` matters. A fixed finite channel with two input types gives a strict separation. At forward budget 61 bits per input site, three messages use at most 0.625 reverse bits per site. Every two-message protocol needs at least $`331/480`$, about 0.68958. Both sides allow unlimited shared randomness. The separation holds at every fixed TV error strictly between zero and one.

## Experiment

Alice has a word over the disjoint union of two finite alphabets. The report channel $B$ acts independently on each requested letter as follows.

| Type | Input | Report |
|---|---|---|
| Short | 96 bits | Tagged short input with certainty |
| Long | 160 bits | Tagged long input with probability $`3/4`$, otherwise a blank |

Bob has any subset of $`l=\lfloor n/2\rfloor`$ requested positions. There are no side observations. The target on that request is the joint product of the specified report laws. Use worst TV over **every input word and request pair**, averaging all coins first. No latent erasure mask is part of the target. Unlimited independent shared randomness and independent private coins are free. Use the [classical transcript model](i20-timing-interact.md#result-and-charges), with all transmitted bits charged including headers and any choice of length or speaker conveying private data. A message is a one-direction word, with public delimitation or charged prefix coding. Directional rates $`f,r`$ give worst-path forward and reverse budgets $`nf+o(n),nr+o(n)`$.

The result is the following pair of statements.

```math
\begin{aligned}
\text{Three messages can achieve}\qquad &(f,r)=(61,5/8),\\[0pt]
\text{Every two-message pair satisfies}\qquad &r+f/24\ge517/160 .
\end{aligned}
\qquad (1)
```

The first pair has weighted cost $`19/6`$, a strict gap of $`31/480`$. This is a region separation and also a separation in a positive weighted price. We do not conclude that the minimum unweighted sum differs.

[Ma and Ishwar, arXiv:0908.3512v4, Theorem 1](https://arxiv.org/pdf/0908.3512v4#page=10) analyze the infinite-message sum-rate reduction through a least majorant with separate concavity for source laws. Their alternating source coding setting allows rate changes after a first input partition. Here the key partition is into the two types. The first message has to fit even for adversarial type sequences, and a fixed positive error on the stochastic product report requires a converse at the law of the entire request. The two-message input for that converse is [the fixed-type tilt](i20-timing-random.md#converse-with-the-request-included-in-the-target) at `f65278674`.

## Construction valid for every type split

**First message, Alice to Bob.** Send one bit per input site naming its type. Now both sides know the ordered lists of short and long positions. Write $a$ for the number of short positions and $`b=n-a`$ for the number of long ones. Bob has $k$ requests among the short positions and $`l-k`$ among the long ones. None of these counts is assumed typical.

**Second message, Bob to Alice.** Bob includes $k$ in a logarithmic header and gives the following two indices.

For the short positions, use a deterministic covering of all $k$-sets by blocks of size

```math
h=\min(a,k+\lfloor k/4\rfloor).
```

Send the index of the first containing block. When $`h=a`$ or $`k=0`$ no index is necessary. Otherwise [the elementary design bound](i20-timing-hint.md#upper-bound-from-covering-designs) gives index length at most

```math
\log_2\binom ak-\log_2\binom hk+O(\log(n+1)).
```

Indeed independent random blocks cover after $`\lceil(1+\ln\binom ak)\binom ak/\binom hk\rceil`$ trials with positive probability, and a successful family can be fixed beforehand. By binary type estimates this log ratio is at most

```math
aH(k/a)-k\gamma+O(\log(n+1)),\qquad
\gamma=\frac54 H(4/5)=\log_2(5^{5/4}/4),
```

where $H$ is binary entropy. Rounding $`5k/4`$ down changes its entropy term by a bounded amount. For $`k\ge8`$ the derivative of $`yH(k/y)`$ between the two lengths is at most $`\log_2 9`$, and smaller $k$ have bounded cost. Maximizing $`H(x)-\gamma x`$ over the unit interval now gives

```math
\log_2(1+2^{-\gamma})=\log_2(1+4/5^{5/4})\lt5/8.
```

For example $`4/5^{5/4}\lt27/50`$ and $`(77/50)^8\lt2^5`$. Thus the short index fits $`5a/8+O(\log(n+1))`$ bits.

For each long position let the ideal send flag be Bernoulli $`3/4`$ if requested and zero otherwise, independently. Bob and Alice simulate this word from Bob's request. Take the product of Bernoulli $`1/3`$ as the common proposal law. The one-site divergences to the proposal are

```math
D_{\rm bin}(0\Vert1/3)=\log_2(3/2),\qquad
D_{\rm bin}(3/4\Vert1/3)=
\frac34\log_2(9/4)+\frac14\log_2(3/8).
```

Both are at most $`\log_2(3/2)\lt5/8`$. The log likelihood ratio on the ideal support has independent bounded increments with variance sum $`O(n)`$. Chebyshev puts vanishing mass above $`5b/8+n^{2/3}`$ uniformly in the split and request. By [shared rejection sampling](i20-timing-random.md#achievability-for-every-pair) the ideal flags can be shared to vanishing TV with $`5b/8+2n^{2/3}+O(1)`$ bits. Explicitly, generate a shared list of proposal words and independent uniforms. If $D$ and $P$ are the target and proposal masses, accept each word $y$ with probability $`\min(1,D(y)/(KP(y)))`$ using $`K=2^{5b/8+n^{2/3}}`$. Send the first accepted index out of $`\lceil K2^{n^{2/3}}\rceil`$ or a failure symbol. The accepted law is normalized clipping at $KP$ and the chance of no acceptance vanishes. The two indices and header fit $`5n/8+o(n)`$ reverse bits.

**Third message, Alice to Bob.** Send the 96 bits at each position in the short block and the 160 bits at every flagged long position. Bob ignores unrequested short bits and outputs a blank on any unflagged requested long position. On ideal flags the number $N$ of long sends exceeds $`3(l-k)/4+n^{2/3}`$ with vanishing probability, uniformly by the variance bound. Therefore except on vanishing mass the total forward length including the first message obeys

```math
n+96h+160N
\le n+120k+120(l-k)+160n^{2/3}
\le61n+160n^{2/3}.
\qquad (2)
```

Both parties know the chosen block and flags. Truncate excess length by giving a dummy answer on overflow and pad the wire to the stated budget. Flag simulation error and overflow add vanishing TV. On the ideal flags without truncation the report has exactly its required product law. No erasure agreement with any externally specified record is needed.

## Converse for all two-message protocols

By [the outer bound at `f65278674`](i20-timing-random.md#a-one-letter-region), test the input prior assigning probability $`1/4`$ to the short type and $`3/4`$ to the long type, with uniform input conditional on each type. Denote this prior by $\pi$. The converse there applies to every finite channel. It does not require the symmetry used for the matching two-message construction.

In detail, let $S$ be a fair membership bit. There is an auxiliary $U$ generated from $S$ and a channel $`W_u`$ on each atom such that

```math
\mathbb E[W_U\mid S=1]=B,\qquad
r\ge I(S;U),\qquad f\ge\mathbb E I_\pi(W_U).
\qquad (3)
```

The input in this one-letter witness is independent of $`(S,U)`$. The uniform fixed-weight request test loses at most $`\log_2(n+1)`$ in divergence from iid membership with parameter $`l/n`$. Conditioning on the overlap loses at most $`\log_2(1/(1-\varepsilon))`$ more. The [mixed-history proof](i20-timing-random.md#converse-with-the-request-included-in-the-target) gives (3) in the limit, with only the joint input, request and output target tested. It is essential to test **both types together under one prior**, so they use the same reverse experiment.

Bob may be taken to send first. If Alice sends first and Bob last he can simulate his own final send privately. On that public starting branch one can move an empty Bob send to the beginning. Thus (3) covers both choices of starter and public mixtures, with at most constant overhead for framing.

Define $`Y=1`$ on atoms with positive membership posterior $`\Pr(S=1\mid U)`$, and zero elsewhere. On each positive atom nonnegativity in (3) and the full-support prior force the exact short input to be revealed. At each long input the output must be its tagged value or blank. Write $`z_u`$ for the uniform-long-input average reveal probability there. Set $`z_u=0`$ on all remaining atoms.

The information in the output about the payload given a short input type is 96 bits on a positive atom. For the long type it is at least $`160 z_u`$, because a reveal leaves no uncertainty and even a blank leaves at most 160 bits. This permits arbitrary dependence of the blank probability on the long input. Dropping the nonnegative information about type itself gives

```math
I_\pi(W_u)\ge 24Y+120z_u.
```

Generate an auxiliary bit $Z$ with probability $`z_u`$ given $U$, conditionally independent of membership. This is a statistic of the witness with fresh randomness, without any additional coupling requirement on the protocol. We have $`Z\le Y`$. At membership one, $Y$ is certain and $Z$ has mean $`3/4`$ by (3). At membership zero put $`d=\Pr(Y=1\mid S=0)`$ and $`e=\Pr(Z=1\mid S=0)`$. The forward charge satisfies

```math
f\ge12(1+d)+60(3/4+e)=57+12d+60e .
\qquad (4)
```

For the reverse charge, predict the probability of membership one as $`31/32`$ on $`Z=1`$, $`1/2`$ on $`Y=1,Z=0`$, and zero on $`Y=0`$. The zero prediction occurs only when membership is impossible. Conditional entropy is at most this predictor's expected logarithmic loss by nonnegative divergence. Data processing and the two conditional laws give

```math
\begin{aligned}
2H(S\mid U)&\le 2H(S\mid Y,Z)\\[0pt]
&\le \tfrac34\log_2(32/31)+\tfrac14+5e+(d-e)\\[0pt]
&\le \tfrac{23}{80}+d+4e .
\end{aligned}
\qquad (5)
```

Here $`32^{20}\lt 2\cdot31^{20}`$. Since $`r\ge1-H(S\mid U)`$, equations (4)–(5) yield

```math
r+f/24\ge 517/160+e/2\ge517/160 .
```

This proves (1). The contrast with [transitive requests](i20-timing-interact.md#a-one-letter-posterior-and-its-symmetric-channel) is precise. A group acting on this table cannot carry the deterministic short inputs into random long inputs while preserving the output laws. The first message gives Bob that type information before he partitions requests. With two messages both types must share the same posterior partition of membership, and (4)–(5) quantify its cost.

## Receiver information and checks

With $`\beta=1-\varepsilon`$ use the two directional receiver charges $`J_f,J_r`$ from [the interactive model](i20-timing-interact.md#result-and-charges). With two messages and Bob first, the transcript information received by Alice equals the information from the reverse message given her input, public seed and private tape. For the independent pair test this is $`I_{P_0}(S^n;T\mid C)`$ where $T$ is that first message. In the [tilted identities (3)](i20-timing-random.md#converse-with-the-request-included-in-the-target), retain $`I_Q(S^n;T\mid C)`$ instead of bounding it by the reverse wire length. The tilted public seed information and type error still cost only $`O(\log(n+1))`$. Adding a single acceptance flag as in that proof gives

```math
J_r\ge I_{P_0}(S^n;T\mid C)
\ge\beta I_Q(S^n;T\mid C)-1.
```

The forward flag bound is already in the cited argument. On an Alice-first branch the last send of Bob can only add to reverse information. Thus (3) holds with both rate bounds replaced simultaneously by the corresponding receiver rates divided by $\beta$. Every two-message scheme has

```math
\liminf_{n\to\infty}\frac{J_r+J_f/24}{n}\ge\beta\frac{517}{160}.
```

The three-message protocol can use the shared abandonment switch, fixing all inactive sends. Its two information rates are then at most $`\beta(61,5/8)`$ in forward and reverse order at the same TV tolerance and wire budgets. This separates receiver charges as well.

The [Lean checks](i20-timing-asym.lean) verify the aggregation of the two price inequalities, the joint payload budget, the scaled receiver gap and the integer certificates for the logarithms. All report propext, Classical.choice and Quot.sound at trust zero. The [Python controls](i20-timing-asym.py) check 153,170 possible splits through length 120 with integer volume and length comparisons, 511 flag laws of length at most eight with rational likelihood products, and 5,151 posterior tables with floating-point entropy comparisons.

```sh
p="$PWD/metrics/information-dec20/i20-timing-asym"
python3.13 -B "$p.py"
(cd $HOME/Workspace/math && $HOME/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p.lean")
```

Coding, entropy, limit and transfer arguments remain hand proofs. Independent replication and priority are open. The result gives a strict separation in the specified fixed directional budgets. It does not determine the full asymmetric interactive region, the optimal number of messages for this table or the unweighted total minimum.
