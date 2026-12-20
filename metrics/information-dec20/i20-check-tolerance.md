# A two-prior test at half overlap

CHECK · `i20-check-tolerance` · 20 December 2026 · start `92b80dc81`. I confirm the [TIMING example](i20-timing-tolerance.md) at `a4d53e6ad`. Before reading I knew the asymmetry review and the ticket summary. I flagged private tape reuse, selection bias in exposure and pinning, the uniformity of menu coverage and worst-path framing.

Bob sends one word from membership $`S^n`$ of weight $`l=\lfloor n/2\rfloor`$. Alice sees the input word, replies once, then Bob reports. On requests a short payload of $`m=100000`$ bits must be copied, while a long one of $`N=833945600`$ bits must be copied with probability $`t=1/8192`$ and otherwise blanked. Labels distinguish the types. The target is independent across requests and dummy elsewhere. Score the worst input and membership pair by one minus block TV, after averaging all tapes. Count worst-path bits in each direction, with independent shared randomness free. All logarithms are binary.

At limiting reverse and forward caps $`(.955,51004)`$ the optimal overlap tends to one half, with exponentially small errors on both sides as in the pin. This separates fixed tolerances $.49$ and $.51$ for this channel. The argument below uses subset lists for coding, couples whole strategy tables, and replaces auxiliary compactness by a likelihood threshold.

## Finite lists and random bins

Let $`\alpha,\gamma`$ be the short fractions on and off requests. Flip one public fair bit. Always allocate $.001$ bits per site in reverse for the long flags, and $.954$ for the selected rule. Round up, with separate failure labels costing at most constant overhead. Alice sends two header bits per site for type and presence plus the indicated payloads in order. On overflow or failure use a default within the cap. On success Bob can discard unrequested payloads.

Draw a public count $`j\sim\mathrm{Bin}(l,t)`$. Use a public list of independent uniform subsets of size $j$ of the whole block. Bob sends the first index contained in the request. With an unlimited list this gives exactly independent flags of probability $t$ on requests. A single hit has probability $`\binom lj/\binom nj`$. In a fixed small neighborhood of $`j/n=t/2`$ its negative log per site is bounded strictly below $.001$ by $`h(t/2)\lt.001`$ and continuity, with $h$ binary entropy. Outside that neighborhood the count has exponentially small probability. On the neighborhood, exhausting the available list has doubly exponentially small probability by $`(1-u)^k\le\exp(-ku)`$. Pre-sample independently of other lists.

- If $`6\gamma\le1+9\alpha`$, the first rule suffices. With $`d_0=.012`$, round $`d_0(n-l)`$ to a nearest integer $k$. Bob seeks a uniform subset of size $`l+k`$ **containing** the request in a new list. The hit probability is $`\binom{n-l}k/\binom n{l+k}`$. Its negative log per site tends to $`E(d_0)=h((1+d_0)/2)-h(d_0)/2\lt.954`$. Alice includes every marked short letter. Extra short marks are sampled without replacement. They concentrate exponentially at fixed linear deviations by conditioning independent Bernoulli marks of mean $`k/(n-l)`$ on their count, a mode of probability at least $`1/(n-l+1)`$. Mean length per site including header is $`2+(100000\alpha+101800(1-\alpha)+1200\gamma)/2+O(1/n)\le51002+O(1/n)`$.
- If $`6\gamma\ge1+9\alpha`$, the second rule suffices. Randomly bin every membership independently into $`2^{\lceil.954n\rceil}`$ bins and send the bin. Alice selects maximum product probability in it under a proposal with membership probabilities $`1/4,4/7`$ at short and long sites. Negative log proposal per site at half density is affine in the two fractions, strictly below $.948$ at all three vertices $`(0,1/6),(0,1),(5/9,1)`$. The actual density changes it by $`O(1/n)`$. At most the reciprocal proposal probability many words can beat or tie the true word, so the collision probability is exponentially small. Send just the requested short letters. Mean reply length per site is at most $`50902+O(1/n)`$.

In either case include flagged long letters. Their ideal independent bounded contributions concentrate at fixed linear deviations since $N$ is fixed. A finite public distribution on lists and counts can be approximated to exponentially small TV by rounding to dyadic masses using unlimited shared coins. Thus each pair is served with exponentially small TV by at least one rule. Taking half its overlap lower bounds the mixture overlap. This verifies the menu without the clocks of [selective refinement](i20-timing-common.md) `893034e1f`. A third, initial Alice word with her types on a public sample would change the timing. The neighborhood choices of [universal coding](i20-timing-universal.md) `d8528aa56` need no such word in the half-overlap construction because we simply guess.

## Couple complete strategy tables

Suppose along a subsequence overlap exceeds half by $`\Delta_n\gt0`$ with $`-\log\Delta_n=o(n)`$. Write $`b_r,b_f`$ for worst-path lengths. Bundle all randomness as a variable $C$ of deterministic strategy tables, finite at each length by finite alphabets and bounded histories. This is an analysis variable, with no change to what either party sees. It covers input-independent coordination of tapes. A reply may depend arbitrarily on the first word. There is no charge here for the entropy of $C$.

Draw a uniform allowed membership and $C$ independently. Couple two input experiments using the same membership, strategies and first word. Input zero is iid uniform short. Input one has independent uniform payloads given types and membership, with short probabilities $`\alpha=.001,\gamma=1/3`$ on and off requests. Let $`p=1-\gamma+\alpha`$. Draw fresh coins $`T_i`$ for experiment one. With probability $p$ hide membership and choose short with probability $`\alpha/p`$. Otherwise expose membership by taking short precisely at nonrequests. Include fresh uniform payloads in these coins. Denote the two input words by $`X_0^n,X_1^n`$, replies by $`M_0,M_1`$, reports by $`Z_0^n,Z_1^n`$.

Thin each experiment using just its input, membership and output, with acceptance probability the ideal-to-actual conditional report likelihood ratio capped at one. Use the actual law averaged over all strategies. The two acceptances have joint probability $`a\ge2\Delta_n`$ by the union bound, regardless of their dependence. Conditioning on both gives $Q$ of divergence at most $`d=\log(1/a)=o(n)`$ to the original law. In either projection the selected input, membership and report triple is dominated by its ideal law divided by $a$. Replacing the membership reference by iid fair bits in either comparison costs at most $`\log(n+1)`$ more by the binomial mode. Denote the enlarged budget by $`d'`$. All entropies below refer to $Q$ unless specified.

## A small fixed tuple of pins

Write $J$ for $C$ and Bob's word, $`D=(X_0^n,M_0)`$. Then $`I(S^n;D\mid J)\le d`$ by conditional independence before selection. For $`k=\lceil\sqrt{n(d+1)}\rceil`$, take a uniform tuple of $k$ indices with replacement independently for analysis. For each fixed tuple sum the informations between its successive membership bits and $D$ conditional on $J$ and the preceding bits. The sum is at most $d$. Averaging over the tuple and prefix length gives a **fixed** prefix of length less than $k$ such that adjoining its bits to $J$ to form $W$ gives

```math
n^{-1}\sum_i I(S_i;D\mid W)\le d/k=o(1),\qquad I(S^n;D\mid W)\le d.
```

There are no data-dependent indices to communicate. The second inequality follows by the chain rule. Use $`U_i=(W,X_{1,\lt i},S_{\gt i})`$ and put $`B_0=1-n^{-1}\sum_i H(S_i\mid W)`$, $`B_1=1-n^{-1}\sum_i H(S_i\mid U_i)`$.

For $`L_i=(M_0,X_{0,\lt i})`$, the short experiment gives

```math
\sum_i Q(S_i=1)H(X_{0i}\mid L_i,W,S_i=1)\le d .
```

Indeed, adding the remaining membership makes every requested entropy zero. The total decrease is at most $`I(X_0^n;S^n\mid W,M_0)\le d`$ by expanding forwards and including the nonrequest terms. Exact recovery uses the deterministic output table even after selection.

Take a uniform index $I$. Replace $`S_I,D`$ by independent conditional draws given $`I,W`$. This changes TV by $`o(1)`$ by the tuple bound and Pinsker. The displayed entropy per site is the conditional entropy of a letter made dummy off requests given $`I,W,L_I,S_I`$. It changes by $`o(1)`$ because its alphabet is fixed. Throughout, two joint laws at TV $u$ change such a conditional entropy by at most $`h(u)+u\log|\mathcal X|`$ by splitting off the common mass.

Predict membership from $`i,W=w`$ with randomized one probability $`1-H(X_{0i}\mid L_i,W=w)/m`$. The replaced entropy per site divided by $m$ is exactly the missed-request probability. Meanwhile $`H(X_0^n\mid W)\ge nm-d`$ by reference uniformity. Expanding $`H(X_0^n\mid W,M_0)`$ therefore bounds the average one probability by $`(b_f+d+1)/(nm)`$, allowing one bit for length framing. At forward cap $51004$ the conditional false-positive rate is at most $`.02008+o(1)`$. Correcting misses costs vanishing entropy. A no-miss predictor at limiting fair membership and false-positive probability $u$ carries $`E(u)`$ bits, decreasing in $u$ by thinning correct zeros to ones. Thus $`\liminf B_0\ge E(.0202)\gt.9284`$ by data processing.

## A finite threshold in the correlated experiment

Abbreviate the second input and report by $`X^n,Z^n`$, and take $`(X,S,Z)`$ at the uniform index, $`U=(I,U_I)`$, $`V=M_1`$. For either $`P=W`$ or $`P=(W,V)`$ define $`U_P=(I,X_{\lt I},S_{\gt I},P)`$. The mixed-order deficits in [SYNTH](i20-synth-firstturn.md) `87c6e85f3` are

```math
D_P=nH(X\mid S,U_P)-H(X^n\mid S^n,P)=nH(S\mid X,U_P)-H(S^n\mid X^n,P)\ge0.
```

Subtracting the local conditional entropies cancels their joint term and leaves increments of $`H(X_{\le i},S_{\gt i}\mid P)`$. Dropping past memberships in the forward expansion gives the sign. Put $`b=nH(X\mid S)-H(X^n\mid S^n,W)\le d'`$, by conditional divergence to the iid input given membership and first record in the actual reference. Its cross entropy is at least $`nH(X\mid S)`$.

Write $`F=(W,V)`$. Since the reply is deterministic given the input and $W$, and the report is deterministic given membership and $F$, the following hold even on the selected law.

```math
\begin{aligned}
nI(X;U\mid S)&=b-D_W,\\[0pt]
nI(S;V\mid X,U)&=D_W-D_F,\\[0pt]
nI(X;Z\mid S,U,V)&\le D_F,\\[0pt]
nI(X;U,V\mid S)&\le b+b_f+1.
\end{aligned}
```

In the third inequality, enlarge the conditioning for the residual entropy to all memberships and full report, then expand forward. These estimates tolerate hidden tapes since they are in the analysis context. The selected triple has divergence at most $`d'/n`$ to its one-site target by the product reference and convexity.

Replace the sampled law by $`P^*=P_{XS}Q(U\mid S)Q(V\mid X,U)Q(Z\mid S,U,V)`$, where $`P_{XS}`$ is the ideal fair input law. Complete null kernels arbitrarily. Divergence to this replacement is at most $`2d'/n`$ by the first three bounds and the input marginal divergence. Thus its triple approaches the target, its forward $`I(X;V\mid S,U)`$ is at most $`51004+o(1)`$ and $`I(S;U)=B_1+o(1)`$ by fixed-letter conditional entropy continuity. No limit of changing auxiliary spaces is necessary.

Under this replacement write $`q_s(u)=P^*(U=u\mid S=s)`$. On a short input let $`e_u`$ be the mean error using the requested decoder on the reply given $u$, averaged over the uniform short payload. This decoder can be tried at either membership because the reply kernel is the same. Then $`\epsilon_n=\sum q_1(u)e_u=o(1)`$ since $`\alpha`$ is fixed positive. Choose $`\tau=\sqrt{\epsilon_n+1/n}`$ and mark $`q_1(u)\ge\tau q_0(u)`$. Misses on requests have probability at most $`\tau`$, and the error sum weighted by $`q_0`$ on marks is at most $`\epsilon_n/\tau`$. Let $v$ be the nonrequest mark probability.

Condition on type, dropping its nonnegative information. Error-indicator coding for short payloads now costs vanishing conditional entropy on requests and marked nonrequests, weighted by their masses. For requested long letters, data processing bounds the reply information given the context from below by payload information in the report alone, since the context is independent of that payload. This tends to $`tN`$ by the triple bound. Therefore

```math
51004+o(1)\ge \tfrac12\big[m\alpha+tN(1-\alpha)+m\gamma v\big].
```

This forces $`\limsup v\lt.0064`$. Correcting misses as before gives $`\liminf B_1\ge E(.0064)\gt.972`$.

## Exposure after selection by a second telescope

A direct identity works for any tilted law. With $`A_i`$ the hiding indicator, telescope the hybrid words now conditioning on $`W,T^n`$.

```math
H(S^n\mid W,T^n)=H(X^n\mid W,T^n)+\sum_i[H(S_i\mid U_i,T^n)-H(X_i\mid U_i,T^n)] .
```

At fixed coins the bracket is zero on exposure by the invertible type and equals the membership entropy on hiding. The initial input entropy is at most the sum of the exposed membership entropies given $`W,T^n`$. Dropping unused conditioning therefore gives the upper bound

```math
\sum_i \big[Q(A_i=0)H(S_i\mid W,A_i=0)+Q(A_i=1)H(S_i\mid U_i,A_i=1)\big].
```

Both contexts together with the current membership are functions of $`S^n,W,T_{\lt i}`$. In that order, reference independence of each new coin charges at most $d$ total divergence for replacing its conditional law by the original coin law. Hence for a uniform index the indicator can be made independent of those contexts and membership at TV $`o(1)`$. Dummying the unused membership in each term and applying fixed-alphabet continuity makes the bound $`n[1-(1-p)B_0-pB_1]+o(n)`$. This accounts for selection directly, where independence in the earlier comparison at `d8528aa56` would no longer be exact.

The left hand side is at least $`\log\binom nl-d-b_r-1-k`$. Indeed the uniform membership reference is independent of all tables and input coins. The first word and the pins then cost at most the last three terms after $d$. Consequently

```math
\liminf b_r/n\ge(1-p)\,.9284+p\,.972\gt.9574 .
```

At the stated caps this is impossible. If the positive excess over half were not exponentially bounded, some subsequence would have sublinear negative log excess, exactly the case excluded. The intersection uses two priors. It gives no general majority theorem or exact finite-length conclusion at one half.

[Python](i20-check-tolerance.py) encloses log ratios by rational series and checks 3,650 flag masses through length nine. [Lean](i20-check-tolerance.lean) checks the finite threshold transfer and deficit cancellation at trust zero with standard axioms. The entropy arguments and coding remain hand proofs. The parent Python and Lean diagnostics also passed.

```sh
python3.13 -B metrics/information-dec20/i20-check-tolerance.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-check-tolerance.lean)
```
