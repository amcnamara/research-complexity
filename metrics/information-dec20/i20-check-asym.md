# Weighted separation of three messages from two

**CHECK · i20-check-asym · 20 December 2026.** Confirmed [TIMING](i20-timing-asym.md) at `865c40df3` against [the interactive model](i20-timing-interact.md) at `14126a207`. Before reading the proof I flagged hidden private tapes, simultaneous directional charges after conditioning and requests concentrated on rare types. Prior exposure included the TIMING depth review. The following uses an independent projection onto the two-message information pattern, a sharpened weighted bound and a different simulation by count.

Use bits. Alice's letter is either a short 96-bit payload or a long 160-bit payload. Bob requests exactly $`l=\lfloor n/2\rfloor`$ positions. The product response reveals a tagged short payload surely and a tagged long payload with probability $`3/4`$, returning blank otherwise. With worst input-request TV at most $`0\lt\varepsilon\lt1`$, write $`\beta=1-\varepsilon`$. Allow arbitrary shared and independent private coins. Use the parent's public protocol tree, charging every bit including choices of length or speaker conveying private data.

Three messages achieve forward and reverse rates $`(61,5/8)`$. For two messages I obtain the following with worst-path wire rates $`f,r`$ and receiver information charges $`J_f,J_r`$,

```math
r+f/24\ge D,\qquad \liminf_n(J_r+J_f/24)/n\ge\beta D,\qquad D=1+\tfrac38\log_2 63\gt517/160\gt19/6 .
```

Here $`19/6=5/8+61/24`$. This is a strict separation for a positive weight. The unweighted sum and the full interactive region remain undecided by this comparison. Transitivity in [the symmetric result](i20-timing-interact.md) fails because permutations of outputs preserve whether a row is deterministic.

## Conditional information after overlap

Fix a product input prior $\pi$ per letter with short mass one quarter, long mass three quarters, uniform within types. Independently choose a uniform request word $`S^n`$ of weight $l$. A public Alice-first branch of a two-message protocol may omit Bob's last transmission, keeping its computation at Bob. This keeps the output law and cannot increase either receiver's information. Insert an empty Bob message at the beginning of that branch. With $C$ the public randomness, $T$ Bob's first word, $M$ Alice's response, $`J=(C,T)`$ and $`Z^n`$ Bob's report padded by dummies, the actual law factors as

```math
P_0=\pi^n P_{S^n}P_C P_{T\mid S^n,C}P_{M\mid X^n,J}P_{Z^n\mid S^n,J,M}.
```

Bob's leftover tape given his input, seed and first send is independent of Alice's data. Alice's private tape is independent of his first send. Consequently the original receiver charges dominate $`I_0(S^n;T\mid C)`$ and $`I_0(X^n;M\mid J)`$ respectively. For the reverse direction average over Alice's independent input. For the forward direction condition on the request and Bob's private tape. Once $J$ is fixed the input law and response kernel are unchanged under this extra conditioning. Both averages are covered by the respective maxima defining the charges. Finite seed reduction for this test follows by keeping all pairwise output probabilities and these two conditional information scalars as a convex combination over seeds of randomized strategies. This does not reveal the private coins.

Lift the pointwise minimum of actual and ideal laws on $`X^n,S^n,Z^n`$ using actual conditional probabilities. Denote its mass by $`\alpha\ge\beta`$, the normalized full law by $Q$ and $`a=\log_2(1/\alpha)`$. Then $`D_{\rm KL}(Q\Vert P_0)\le a`$. The tilted joint input-request-output divergence to the ideal iid law with membership $`l/n`$ is at most $`L=a+\log_2(n+1)`$ by the binomial mode bound. A uniform independent letter of that triple has divergence at most $`L/n`$ from its ideal law.

For either conditional information charge, adjoining the acceptance indicator costs at most one bit and then retaining the accepted term gives

```math
J_r+1\ge \alpha I_Q(S^n;T\mid C),\qquad J_f+1\ge \alpha I_Q(X^n;M\mid J).
```

The same two tilted informations are bounded by the corresponding path budgets by the binary tree bound conditional on the known prior messages. The two prices therefore use the same tilted law. Compare [Yassaee, Gohari and Aref v2, Theorem 1](https://arxiv.org/pdf/1203.3217v2#page=3) for prescribed iid inputs and vanishing TV. Fixed overlap and constant-weight requests require the additional argument here.

## Projecting a hidden response

Use $`U_i=(J,X_{\lt i},S_{\gt i})`$, and $`U=(i,U_i),V=M`$ at a uniform index. Denote the selected letters by $`X,S,Z`$. All entropies in this section are under $Q$. Three consequences of the factorization and the full divergence budget are

```math
\begin{aligned}
D_{\rm KL}(Q_{X^n S^n J}\Vert \pi^n P_{0,S^n J})&\le a,\\[0pt]
I(S^n;X^n,M\mid J)&\le a,\\[0pt]
I(X^n;S^n,Z^n\mid J,M)&\le a .
\end{aligned}
```

The latter two use the respective conditional independences under the base law. Expand the first in forward input order, the second in reverse request order and the last in forward input order. Dropping variables or chain-rule terms gives

```math
\begin{aligned}
nD_{\rm KL}(Q_{XSU}\Vert\pi Q_{SU})&\le a,\\[0pt]
nI(S;V\mid X,U)&\le a,\\[0pt]
nI(X;Z\mid S,U,V)&\le a.
\end{aligned}
```

For the second bound retain the final message term after exposing inputs through $i$ in $`I(S_i;X^n,M\mid J,S_{\gt i})`$. For the third retain the selected output after the current and later memberships in $`I(X_i;S^n,Z^n\mid J,M,X_{\lt i})`$. No independence of these variables under the tilt is assumed.

The reverse charge satisfies

```math
nI(S;U)\le nH(S)-H(S^n\mid J,X^n)\le I(S^n;T\mid C)+L+2a .
```

Indeed $`nH(S)-H(S^n)\le L`$ by the request divergence, $`I(S^n;C)\le a`$ by base independence and $`I(S^n;X^n\mid J)\le a`$ above. Similarly

```math
nI(X;V\mid U)\le I(X^n;M,S^n\mid J)\le I(X^n;M\mid J)+a .
```

The first inequality adds future memberships alongside the message in the forward chain expansion. Thus changing to

```math
\widetilde Q=\pi Q_{SU}Q_{V\mid XU}Q_{Z\mid SUV}
```

costs at most $`3a/n`$ divergence from $Q$ in the direction $`D_{\rm KL}(Q\Vert\widetilde Q)`$. This keeps the reverse information exactly and changes the forward letter information by $`o(1)`$. For the latter apply conditional entropy continuity twice on the fixed input alphabet. At TV distance $u$ decompose into common mass and residuals. The entropy difference is bounded by $`u\log_2|\mathcal X|+H(u)`$ via the common-part flag, independent of conditioning alphabet.

Write $`q_u=\Pr(S=1\mid U=u)`$ and let $`W_u`$ be the projected channel from $X$ through $V$ decoded using membership one. On a zero posterior choose a constant response. For positive posteriors, a dummy if present may be remapped to a fixed report. By data processing, even the average over **all** atoms of $`I_\pi(W_u)`$ is bounded by the projected forward information because the law of $`X,V`$ at each atom is independent of membership. The input and requested output approach the ideal joint law. Keep the finite-dimensional averages of $`q_u,q_u W_u,H(q_u),I_\pi(W_u)`$ by Carathéodory. Compactness gives a limit along subsequences, including ones realizing the lower limit of a cost. In the limit,

```math
\mathbb E q_U=1/2,\qquad \mathbb E q_U W_U=B/2,\qquad r\ge1-\mathbb E H(q_U),\qquad f\ge\mathbb E I_\pi(W_U).
```

Full support of $\pi$ turns the second limit into a rowwise channel constraint. The same witness gives the receiver inequalities with factor $\beta$.

## A direct 64-outcome price

On a positive posterior atom the short input must be revealed exactly, and the long input can only be revealed or blank, by nonnegativity. Write $Y$ for the indicator of a positive posterior. Let $Z'$ be a fresh bit drawn given the atom with probability equal to the mean reveal fraction over uniform long inputs, taken as zero if $`Y=0`$. This is a statistic for pricing. No independent reveal mask is imposed on the protocol. Dropping the information in the type itself gives

```math
f/24\ge\mathbb E[Y+5Z'] .
```

Indeed the conditional short payload contributes 96 bits on positive atoms. For the long payload even an input-dependent blank can leave at most 160 bits, and an exact reveal leaves zero. Weight by the type prior.

Use data processing to charge reverse entropy with $`Y,Z'`$. Where $`Y=0`$ membership is impossible. Where only $Y$ is one, the forward price one pays for all binary uncertainty. Where both are one the price is six. At that last class with membership posterior $q$, split probability $q$ equally over 63 outcomes and put the remainder on one more. Its entropy gives

```math
H(q)+q\log_2 63\le 6 .
```

Hence the net weighted price is at least $`1+\Pr(S=1,Z'=1)\log_2 63`$. The channel constraint makes the joint probability $`3/8`$. Since $`63^{20}\gt2^{119}`$, this proves the stated strict bound, also scaled by $\beta$ for the receiver charges.

## A three-message construction by counts

First send all types in $n$ forward bits. There are $a$ short positions, $`b=n-a`$ long, $k$ requested short and $`u=l-k`$ requested long. Bob's second message includes $k$ in a logarithmic header. These positions and counts refer to arbitrary fixed inputs and requests.

For the short positions take $`h=\min(a,\lceil5k/4\rceil)`$. Shared independent uniform $h$-subsets hit a superset of the requested positions with probability $`\binom hk/\binom ak`$ per trial. If $`h=a`$ or $`k=0`$ one trial suffices. Otherwise binary type bounds and monotonicity in $h$ give

```math
\log_2\frac{\binom ak}{\binom hk}\le\log_2(a+1)+aH(k/a)-k\tfrac54 H(4/5)\le\log_2(a+1)+5a/8.
```

For the last step maximize binary entropy minus the displayed linear price. The per-short-site maximum is $`\log_2(1+4/5^{5/4})\lt5/8`$. Bob sends the first successful index in a list of $`\lceil(n+1)^2 2^{5a/8}\rceil`$ trials, or failure. The miss probability is at most $`\exp(-(n+1))`$.

For the long positions use shared coins to choose a count $`j\sim\mathrm{Binomial}(u,3/4)`$. Given the count the ideal reveals form a uniform $j$-subset of the requested long sites. Share independent proposals of uniform $j$-subsets of all $b$ long sites, indexed separately for each possible value of the header and count. Bob sends the first index contained in the requests. On success this is exactly the desired conditional distribution.

Let $`d_n=\lceil n^{2/3}\rceil`$ and omit counts above $`3u/4+d_n`$ or with probability below $`1/(n+1)^2`$. By variance and a union bound the omitted mass vanishes uniformly. For retained counts write $`p_j=\binom uj/\binom bj`$, $`D_j=\Pr(\mathrm{Binomial}(u,3/4)=j)`$ and $`P_j=\Pr(\mathrm{Binomial}(b,1/3)=j)`$. Direct cancellation gives

```math
D_j=p_j P_j (3/2)^{b-u}(9/4)^j(3/8)^{u-j}.
```

At the mean the log of the last three factors is at most $`b\log_2(3/2)\lt5b/8`$, using $`(9/4)^3(3/8)\le(3/2)^4`$. Each extra reveal multiplies by six. Thus $`p_j\ge(n+1)^{-2}2^{-5b/8-3d_n}`$. Use $`\lceil(n+1)^3 2^{5b/8+3d_n}\rceil`$ trials and a failure symbol. These steps use $`5n/8+o(n)`$ reverse bits in total. All lists and counts can be sampled publicly for each known indexing case. Only the selected indices and header are transmitted. Public uniform subset draws can also be approximated to arbitrarily small additional TV at each finite length.

Alice now sends the short block and flagged long payloads. Bob ignores surplus short letters. Failures give a fixed output. The total forward payload including the first send is bounded on every successful path by

```math
n+96h+160j\le61n+96+160d_n .
```

Pad as needed. Omitted and failed cases together cost vanishing TV for every pair. This separately verifies the two type extremes and all intermediate splits. The parent's direct rejection construction has the same rates by the likelihood calculation above. A shared switch abandoning with probability $`(\varepsilon-e_n)/(1-e_n)`$ for active worst error $`e_n\to0`$ gives the receiver upper bounds scaled by $\beta$, fixing all inactive sends.

## Checks

[Python](i20-check-asym.py) checks 24,496 splits and 314,720 count cases through length 64 by exact arithmetic, plus extreme splits through length 4,097. A separate private-tape example has constant-zero target. Bob sends membership differences from the first bit and Alice returns an independent fair bit. Bob succeeds exactly when her bit equals the first membership. The lifted law costs one bit. Given the first message, each position now identifies Alice's bit because the request and complement are equiprobable. The sum of apparent defects without the future memberships is $n$ bits. With future memberships only the last term survives. Enumerations cover every even length through 14.

[Lean](i20-check-asym.lean) verifies the weighted aggregation, strict comparison, integer power and payload cap, using only `propext`, `Classical.choice` and `Quot.sound`. Parent Python and Lean checks replayed. The conditioning, compactness, entropy and coding arguments are handwritten. No claim about general interactive compilation or priority.

```sh
python3.13 -B metrics/information-dec20/i20-check-asym.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-asym.lean)
```
