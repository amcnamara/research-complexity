# Three resources for erasure requests with private randomness

TIMING · `i20-timing-private` · 20 December 2026 · starting revision `49eb303e4`

**With no shared seed the minimum total wire rate equals the noiseless request price at density $`\rho t`$.** Bob privately chooses which requests to reveal before deciding what to ask Alice. With a seed budget, the entire region is described by a larger set of marked sites followed by private thinning. Any finite interaction satisfies the bound and at most three turns suffice.

## Setting and claim

Use [the erasure model](i20-timing-seed.md#model-boundary-and-previous-results) at `49eb303e4`. Alice has a bit word of length $n$. Bob has a subset of size $l$ with $`l/n\to\rho\in(0,1)`$. No side observations are supplied. On each requested site Bob should reveal the correct bit with probability $`t\in(0,1]`$ and output blank otherwise, independently. Use a dummy off the request. Require total variation at most fixed $`\varepsilon\in(0,1)`$ from the joint target **for every word and subset pair**, averaged over all randomness. Only Bob's report is tested.

Independent private tapes are free. Let $`s,f,r`$ denote caps in bits per input site on the length of an independent shared seed, forward traffic and reverse traffic, with sublinear overhead. The communication tree can have any finite depth depending on $n$. Charge every transmitted bit on every path, including headers and any exchange of replacement randomness. Framing and speaker depend only on the path and seed. The zero-seed constructions use no external shared randomness whatsoever.

Use binary entropy $H$ and base-two logs. Take parameters $`t\le p\le1`$, $`0\le z\le p`$. A mark $A$ is present with probability $p$ on a request and $z$ elsewhere. Define

```math
\begin{aligned}
a&=\rho p+(1-\rho)z,\\[0pt]
R&=H(a)-\rho H(p)-(1-\rho)H(z),\\[0pt]
C&=\rho\,[H(t)-pH(t/p)] .
\end{aligned}
\qquad (1)
```

The exact region consists of all nonnegative budgets satisfying, **for the same choice of $`p,z`$**,

```math
f\ge a,\qquad r\ge R,\qquad s+f+r\ge a+R+C.
\qquad (2)
```

If receiver information rates $`j_f,j_r`$ are also constrained, impose simultaneously

```math
j_f\ge(1-\varepsilon)a,\qquad j_r\ge(1-\varepsilon)R.
\qquad (3)
```

Here information is about the sender input in the transcript, conditioned on the seed and receiver tape, maximized over fixed receiver inputs and sender priors as in [the interactive charges](i20-timing-interact.md#result-and-charges) at `14126a207`. The three physical bounds in (2) do not receive an error discount.

At $`p=t`$ the seed term $C$ is $`\rho H(t)`$, consistent with [the boundary theorem](i20-timing-seed.md). At $`p=1`$ the term is zero. One can choose all reveal randomness privately after marking. At intermediate $p$ the seed is used to coordinate enough potential reveals to thin down to the required report. If $`t=0`$ the all-blank task is free.

### Relation to prescribed-source simulation

[Yassaee, Gohari and Aref, v2, Theorem 1, inequalities (3)](https://arxiv.org/pdf/1203.3217v2#page=3) use a fixed iid joint source, fixed message count and vanishing error. For a uniform bit $X$ independent of membership $S$, take Bob first with auxiliary $A$ and Alice second with the payload on marks. Bob thins with probability $`t/p`$ on requested marks, producing report $Z$. Then $`I(A;Z\mid X,S)=C`$, unchanged by appending the second auxiliary. In that order their inequalities include $`s+r\ge R+C`$ for this particular description. In (2) spare forward capacity can also be used by **paying for an initial send from Alice**. The proof treats worst pairs, fixed positive error, and the converse over arbitrarily many turns. We make no assertion that Bob-first two-turn communication always suffices for (2).

## Converse with incomplete prediction of reveals

Use the overlap law $Q$ of [the seed converse](i20-timing-seed.md#lower-bound-by-predicting-the-actual-reveals), testing independent uniform input and a uniform request of weight $l$. The retained mass $\alpha$ is at least $`1-\varepsilon`$. Under $Q$ no revealed value is wrong, and the reveal indicators $`L^n`$ satisfy

```math
\Pr(L_I=1\mid S_I=1)\to t,\qquad
H(L^n\mid X^n,S^n)\ge lH(t)-o(n)
\qquad (4)
```

for a uniform independent position $I$. This uses the target law itself and the bounded relative entropy after taking overlap. For $`t=1`$ it follows directly from support. Write $\Pi$ for the seed and path, $`U=(I,\Pi,X_{\lt I})`$, and use $`X,S,Z,L`$ for the sampled letters. From [the rectangle and entropy estimates](i20-timing-interact.md#directional-charges-under-one-overlap-law),

```math
\begin{aligned}
n I_Q(X;S,Z\mid U)&\le\log_2(1/\alpha),\\[0pt]
n(1-H_Q(X\mid U))&=n-H_Q(X^n\mid\Pi)\le n\min(f,j_f/\alpha)+o(n),\\[0pt]
n I_Q(S;U)&\le nH(l/n)-H_Q(S^n\mid X^n,\Pi)
\le n\min(r,j_r/\alpha)+o(n).
\end{aligned}
\qquad (5)
```

Drop any omitted information caps. The conditional dependence error is bounded once for the full transcript because the original conditional law factors between parties on each path given the seed. The tilt costs at most $`\log_2(1/\alpha)`$ in divergence. The receiver information estimate uses a single flag recording acceptance into the overlap, with at most a one-bit additive cost per direction. The fixed request weight costs at most $`\log_2(n+1)`$.

Put $`A=1`$ if either bit has posterior probability at least $`1-n^{-1/3}`$ given $U$, and zero otherwise. As in the boundary proof, $`\Pr(L=1,A=0)=o(1)`$ because a reveal determines the bit and the first line of (5) bounds the conditional divergence cost of doing so. Take a subsequence on which the two mark probabilities given membership one and zero converge to $`p,z`$. Thus $`p\ge t`$. The two latter lines of (5), using $`1-H_Q(X\mid U)\ge \Pr(A=1)(1-H(n^{-1/3}))`$ and $`I_Q(S;U)\ge I_Q(S;A)`$, give the directional inequalities in (2)–(3).

In general a marked site can still be blank. The joint limit of $`(S,A,L)`$ is fixed by $`\rho,p,z,t`$ and $`L\le SA`$ in the limit. In particular

```math
\begin{aligned}
H_Q(L^n\mid X^n,S^n,\Pi)
&\le n H_Q(L\mid S,A)\\[0pt]
&=n\rho pH(t/p)+o(n).
\end{aligned}
\qquad (6)
```

The first line follows by subadditivity since each coordinate predictor is determined by the full input and transcript. Drop the position from the conditioning after sampling it. The second line uses finite-alphabet continuity. Subtracting (6) from (4) gives $`H_Q(\Pi\mid X^n,S^n)\ge n C-o(n)`$.

The two input entropy deficits in (5) sum to at least $`n(a+R)-o(n)`$. Their sum differs from $`I_Q(X^n,S^n;\Pi)`$ by at most $`\log_2((n+1)/\alpha)`$ since the original joint input law was uniform on its product support. Thus

```math
n(s+f+r)+o(n)\ge H_Q(\Pi)\ge n(a+R+C)-o(n).
```

This proves (2). If $`z\gt p`$ one can lower $z$ to $p$, reducing $a$, taking $R$ to zero and preserving $C$. This justifies the specified parameter range. No assumption that the original protocol explicitly sends a mark was used.

## Matching construction

First suppose $C$ bits per site are available as shared randomness. We use one reverse word and one forward word. The construction extends [the first-hit list proof](i20-timing-seed.md#two-messages-with-a-fixed-list-for-each-seed) by testing **containment** of candidate reveal patterns.

Bob privately draws $`k\sim\mathrm{Bin}(l,t)`$. Use a dummy branch if $`|k-lt|\gt n^{2/3}`$, with probability tending to zero. Include $k$ or the dummy signal in a logarithmic reverse header. For every retained count put

```math
m=\max(k,\lfloor lp\rfloor),\qquad j=\lfloor(n-l)z\rfloor .
```

The desired marked set has $m$ sites in the request and $j$ outside. For each count and shared index, prepare a fixed list of masks with $`m+j`$ sites. Bob sends the first list position having exactly $m$ sites inside his request or a failure symbol. Alice knows the mask from the shared index, count and position. She sends the input bits at all its sites in order. Bob privately chooses a uniform $k$-subset of the $m$ requested marks and reveals exactly those bits. On dummy branches and failure send padding and use a dummy report.

### List size and shared index

For the existence proof sample each list independently with independent uniform masks of the given size. For a fixed request and $k$, a trial hits with probability

```math
P_k=\frac{\binom lm\binom{n-l}j}{\binom n{m+j}} .
```

Use $`N_k=\lceil n^2/P_k\rceil`$ trials per list. Failure probability over the list choice is at most $`e^{-n^2}`$. Given a hit, the first successful mask intersects the request in a uniform $m$-subset. For any particular $k$-subset of that request the probability of containment conditional on a hit is

```math
\gamma_k=\frac{\binom{l-k}{m-k}}{\binom lm}
=\frac{\binom mk}{\binom lk}.
\qquad (7)
```

Use a common number $D$ of lists for each retained count, rounding $`n^4\max_k(1/\gamma_k)`$ up to a power of two. Over the independent lists the number whose first successful mask contains a given pattern has binomial law of mean between $`D(1-e^{-n^2})\gamma_k`$ and $`D\gamma_k`$. Multiplicative Chernoff gives relative error at most $`1/n`$ except on probability at most $`2e^{-n^2/6}`$. A union bound over at most $`(n+1)4^n`$ triples of request, count and pattern gives one deterministic collection simultaneously satisfying these bounds.

Choose the shared index uniformly. The probability assigned to any specific pattern on successful lists is its containment frequency divided by $`\binom mk`$. By (7) it equals $`(1+o(1))/\binom lk`$ uniformly, as a subprobability before allocating failures. This implies vanishing TV including failures. Mixing over the count gives independent reveal indicators up to vanishing TV. All estimates are independent of the input bits. Private finite-coin approximations to finite probabilities with vanishing TV are sufficient.

The fixed collection is part of the protocol, so only its chosen index requires shared bits. Uniform binomial entropy estimates give for the retained counts

```math
m+j=na+o(n),\qquad
\log_2(N_k+1)=nR+o(n),\qquad
\log_2 D=nC+o(n).
```

Here $`m/l\to p`$, $`k/l\to t`$ and $`k/m\to t/p`$, including the case $`p=t`$. These lengths include sublinear space for padding to common budgets, headers and rounding.

### Replacing the missing shared bits

The inequalities (2) permit splitting $C$ among the external seed and the two surpluses $`f-a,r-R`$. Implement this with at most three turns.

1. Alice sends the forward portion of fresh random bits from her private tape.
2. Bob prefixes the reverse portion of fresh independent bits to the count and mask index. He knows the whole shared index when preparing the rest of his word.
3. Alice returns the payloads from the identified mask.

Every random prefix is charged. Assign any sublinear rounding and list overhead to the wire, so even at $`s=0`$ no external seed is required. To meet (3) let Alice include one fresh activation bit in the first message, active with probability approaching $`1-\varepsilon`$ from above, chosen so the active-code TV bound plus abandonment stays within the tolerance. Use fixed padding on inactive paths. All activation and replacement bits are independent of the inputs given the receiver data and preceding transcript when sent. The remaining received bits on active paths are bounded by $`na+o(n)`$ and $`nR+o(n)`$. This proves the simultaneous information guarantee without free shared coins.

## Zero seed and two controls

Write $`w=\rho t`$. The least total wire cost at zero external seed is

```math
\min_{s=0}(f+r)=
\begin{cases}
H(w),&w\le1/2,\\[0pt]
1,&w\ge1/2 .
\end{cases}
\qquad (8)
```

Indeed in the limiting mark model $`R+C=I(A;S,L)\ge I(A;L)`$ and a reveal always implies a mark. Thus

```math
a+R+C\ge a+H(w)-aH(w/a).
```

Equality at every $`w\le a\le1`$ is achieved by setting $`z=(a-w)/(1-w)`$ and $`p=t+(1-t)z`$. Then the mark is certain at reveals and has probability $z$ at all nonreveals, so it is independent of membership given the reveal indicator. The right side has derivative $`1+\log_2(1-w/a)`$ and is minimized at $`a=\min(2w,1)`$. This proves (8), also the minimum of $`s+f+r`$ when every shared bit costs one.

A direct two-message code for (8) lets Bob sample the entire reveal subset privately and use a deterministic covering for its size as in [the hint construction](i20-timing-hint.md#upper-bound-from-covering-designs). Ignore atypical sizes as above, include the count, and send the covering block index. Alice sends all bits in that block. Blocks of size $`na+o(n)`$ give the reverse rate $`H(w)-aH(w/a)`$. This also recovers the identity control at $`t=1`$.

For a second control take zero seed and zero asymptotic reverse rate. Then $`z=p`$, and the minimum forward rate is the minimum of

```math
p+\rho[H(t)-pH(t/p)],\qquad t\le p\le1 .
```

Its derivative on the interior is $`1+\rho\log_2(1-t/p)`$, giving $`p=\min(1,t/(1-2^{-1/\rho}))`$. This permits sublinear reverse headers.

For $`t=\rho=1/2`$, (8) gives 0.811278 total bits per input site, attainable at 0.5 forward and 0.311278 reverse. With zero reverse rate one needs 0.896241 forward. Retaining the original minimum wire total of 0.422599 instead takes an additional 0.5 shared bits by `49eb303e4`. These comparisons use the same worst-pair TV and no side data.

## Checks and remaining scope

The [Lean checks](i20-timing-private.lean) give the containment ratio, directional splitting of the required randomness, the identity for adding marks at nonreveals and the final entropy accounting inequality. All four report propext, Classical.choice and Quot.sound at trust zero. The [Python controls](i20-timing-private.py) enumerate 559 exact thinning laws through request size thirteen and test 8,736 price combinations numerically, including both zero-seed controls.

```sh
p="$PWD/metrics/information-dec20/i20-timing-private"
python3.13 -B "$p.py"
(cd $HOME/Workspace/math && $HOME/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p.lean")
```

Coding, overlap and entropy steps remain hand arguments. Independent verification and priority are open. The formula concerns arbitrary finite interaction and fixed bit budgets. Removing the initial forward randomness turn throughout the region would require a separate argument.
