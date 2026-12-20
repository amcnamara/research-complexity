# Two messages for transitive reports with limited shared randomness

TIMING · `i20-timing-tworegion` · 20 December 2026 · start `5f5ba1372`

**One additional information price characterizes the Bob-first two-message restriction.** It is the information in the posterior probability that a coordinate was requested. Alice may supply the final turn's missing randomness inside her reply. The first-turn restriction can bind even for a binary symmetric channel with both output probabilities positive, with no receiver cap and at traffic strictly above the minimum total.

## Region

Use [the transitive model](i20-timing-transitive.md#model-and-theorem) at `d73e106be`. Alice knows any input word of length $n$ on a fixed finite alphabet. Bob knows any subset of size $l$ with $`l/n\to\rho\in(0,1)`$. He sends one word and Alice replies with one word. There is no other data or communication. Bob must generate the product of the requested rows of a fixed finite channel $B$, with dummies elsewhere. A finite group acts transitively on input letters, permutes reports, fixes the dummy and preserves the channel under joint action. Require TV at most fixed $`\varepsilon\in(0,1)`$ for every word pair after averaging all coins.

Independent private tapes are available. Charge $`s,r,f`$ per site for independent uniform shared seed length, reverse wire and forward wire, including every branch signal, header and replacement seed bit. Allow sublinear overhead. Use worst-path counts with public framing. Optional caps $`j_r,j_f`$ on receiver informations maximize transcript information about the sender input over fixed receiver inputs and sender priors, given receiver tape and seed. Use bits and $`\beta=1-\varepsilon`$.

Let $X$ be uniform and $S$ an independent binary membership with mean $`\rho`$. Take $Z$ with the required law given $`X,S`$, including the dummy. Write $`Y=(X,S,Z)`$. Use one finite auxiliary $W$ obeying

```math
 X\perp(S,Z)\mid W,\qquad Q=\Pr(S=1\mid W),\qquad X\perp(Q,S).
```

Here $Q$ denotes a statistic of $W$. The region consists of precisely the budgets admitting one such witness with

```math
\begin{aligned}
 R=I(S;W)&\le\min(r,j_r/\beta),\\[0pt]
 F=I(X;W)&\le\min(f,j_f/\beta),\\[0pt]
 J_1=I(Y;Q)&\le s+r,\\[0pt]
 J=I(Y;W)&\le s+r+f.
\end{aligned}
\qquad (1)
```

Omit unused receiver bounds. With $`m=|\mathcal X||\mathcal S||\mathcal Z|`$, one may take at most $`(m+7)(m+4)`$ values for $W$. Allowing an extra initial Alice send removes the $`J_1`$ condition by the [unrestricted result](i20-timing-transitive.md#model-and-theorem). In that comparison $`X\perp(Q,S)`$ can always be imposed. Add an independent uniform group action on $X,Z$ and include the action in $W$. The target and the prices $`R,F,J`$ are unchanged. At fixed old auxiliary and membership the new input is uniform, and the membership posterior is unchanged.

### Why the posterior suffices

Apply [SYNTH's fixed-error converse (1)](i20-synth-firstturn.md#model-and-statement) at `87c6e85f3` to the independent uniform prior. It gives finite first and second auxiliaries $`U,V`$ with the target marginal and law

```math
 P_X P_S P_{U\mid S}P_{V\mid X,U}P_{Z\mid S,U,V}.
 \qquad (2)
```

For $`W=(U,V)`$ this implies both independences above and $`Q=\Pr(S=1\mid U)`$. The communicated input informations are $`R,F`$ by independence before and after conditioning on $W$. Likewise the total information charged by the converse is $J$. The first price $`I(Y;U)`$ dominates $`I(Y;Q)`$. The [simultaneous support bounds](i20-synth-firstturn.md#simultaneous-limiting-witness) give the stated size. The two-auxiliary feasibility conditions are compact in these bounded alphabets.

Conversely, from any witness in (1) use $`U=Q,V=W`$. Indeed $`S\perp W\mid Q`$ by the definition of a binary posterior. Given $W$, $X$ is independent of $S$. Thus $`S\perp(X,W)\mid Q`$, and $X$ is uniform at each $`Q,S`$. The required factorization is exactly (2). In this order

```math
 C_1=I(Z;Q\mid X,S)=J_1-R,\qquad
 C_2=I(Z;W\mid X,S,Q)=J-J_1-F.
 \qquad (3)
```

In particular $`R=I(S;Q)`$. The posterior simplification applies to the one-site auxiliary law. It imposes no requirement that the raw block feedback reveal local posteriors to an observer.

## Coding without an earlier forward word

[Yassaee, Gohari and Aref, Theorem 1 (3), v2](https://arxiv.org/pdf/1203.3217v2#page=3) give the physical inequalities in auxiliary form for prescribed iid input and output laws at vanishing error, with their first input here equal to $S$. We need fixed lengths, worst pairs of the specified weight and the simultaneous receiver caps.

Use the [conditional binning construction](i20-timing-universal-seed.md#exponential-simulation-of-one-finite-witness) at `eee8ddfd0`, also [checked independently](i20-check-universal-seed.md) at `e5e32c272`. Simulate (2) on the independent iid prior, in its two turns. For a turn symbol $D$ with history $H$ and receiver input $L$ put

```math
 h=H(D\mid X,S,H),\quad g=H(D\mid X,S,Z,H),\quad b=H(D\mid L,H).
```

At per-turn slack $`\gamma\gt0`$ the frozen label has rate $`(g-\gamma)_+`$, the genuinely shared label rate $`(h-\gamma)_+-(g-\gamma)_+\le h-g`$, and the transmitted bin rate $`b-(h-\gamma)_++\gamma\le b-h+2\gamma`$. At fixed slack, rounding costs boundedly many bits. The frozen labels are fixed in advance by joint independence estimates including the report. The first turn therefore uses a random label of rate at most $`C_1`$ and transmitted bin of rate at most $`R+2\gamma`$. The second uses corresponding rates $`C_2,F+2\gamma`$. The iid input and report law has TV error exponentially small in $n$. Crucially, the first turn **ignores the later label**, and the second receiver needs that label only when decoding the second bin.

Write $`u=r-R,v=f-F`$. The budgets give

```math
 C_1\le s+u,\qquad C_1+C_2\le s+u+v .
```

Supply the first label from the external seed and fresh independent fair bits supplied by Bob as a prefix of his first word. He can draw the prefix before choosing his bin. Use the remaining bits of that pool for the second label. If the label needs more, Alice draws the missing bits from a fresh independent part of her private tape and sends them in a prefix of her reply. At nominal rates the final shortage is at most

```math
 \max(0,C_1+C_2-s-u)\le\min(v,C_2).
```

Bob receives that prefix before decoding her bin. This has the same simulation law as presharing all labels. Each sender uses one fixed word, allowing the chosen slack for bin overhead and rounding. No label bits are supplied for free by the other direction.

Apply [the fixed-weight and symmetry transfer](i20-timing-transitive.md#from-iid-to-worst-word-pairs). The weight event has iid probability at least $`(n+1)^{-1}2^{-nD_{\rm bin}(l/n\Vert\rho)}=2^{-o(n)}`$, so conditional mean pair error still vanishes. Common coordinate permutations and independent uniform letter actions send every pair to this conditional distribution. Invert the transformations of the report. A fixed power-of-two table of between $`n^3`$ and $`2n^3`$ sampled transformations has mean error at each pair at most the conditional mean plus $`n^{-1/2}`$ for a good choice of table. Indeed Hoeffding bounds failure by $`\exp(-2n^2)`$ per pair, enough to take a union over the exponentially many pairs. **Bob** chooses the independent table index and includes it in his first word for $`O(\log n)`$ bits. The entire selection is available to him before his encoding and to Alice before her decoding.

To attain receiver caps, Bob also includes a paid independent activation bit, with probability approaching $`\beta`$ from above to absorb the simulation error. Inactive paths carry fixed padded messages after that bit. Given receiver data and previous path, the random prefixes and table index convey zero sender input information because each comes from fresh independent coins. Charge the main bins conditional on those prefixes, at most their lengths. Outgoing messages are determined by receiver data and the incoming prefix of the transcript. Thus the two information rates are at most $`\beta R,\beta F`$ up to slack. Use a diagonal sequence of slacks. Without these caps one can always activate and attain vanishing TV.

## Strict wire gap for binary symmetric channels

The [erasure comparison](i20-timing-twoturn.md) at `0e60e2670` used deterministic implications of a visible reveal. Here the requested channel has only two outputs with strictly positive probabilities at both inputs. For every $`0\lt\rho\lt1/5`$ and all sufficiently small positive correlations, **three words strictly improve on two** at zero external seed, even without receiver caps. The separation persists for some traffic splits strictly above the minimum total.

Use signs for $X$ and the requested $Z$, and write $`\delta=\mathbb E[XZ\mid S=1]`$ for the channel correlation. Its crossover is $`(1-\delta)/2`$. Let $`J_*`$ be the unrestricted minimum total at zero seed, and let $`R_*`$ be the least $R$ among its minimizing auxiliaries. These minima exist by the bounded support in the unrestricted theorem. Three words attain

```math
 r=R_*,\qquad f=J_*-R_* .
```

Indeed $`F+R\le J`$. If two words also attained this pair, (1) would force $`J=J_*, R=R_*`$, and hence $`C_1=0`$. We prove that every auxiliary with $`C_1=0`$ has strictly larger total than a feasible comparison. Compactness of the two-auxiliary region (2) then excludes a neighborhood of the pair. In particular both wire budgets may be increased slightly and still give a separation.

### Cost of zero first report information

For this calculation work in nats. Write $`p=\rho`$, $`q=Q`$ at an auxiliary atom and

```math
 a=\mathbb E[X\mid W],\qquad b=\mathbb E[Z\mid W,S=1],\qquad
 \phi(x)=\frac{(1+x)\ln(1+x)+(1-x)\ln(1-x)}{2}.
```

Set $b$ to zero at $`q=0`$. Write $`D(q\Vert p)`$ for binary divergence in nats. Expanding $J$ and using the conditional product law gives the shifted total

```math
 K=(\ln 2)J+p\phi(\delta)
   =\mathbb E[\phi(a)+q\phi(b)+D(q\Vert p)].
 \qquad (4)
```

The shift is the same for all witnesses. If $`C_1=0`$, the channel given $`Q,S=1`$ retains correlation $`\delta`$ because $`X\perp(Q,S)`$ and $`Z\perp Q\mid X,S`$. Conditional on $`Q=q\gt0`$ the law of $W$ is unaffected by additionally conditioning on membership. Therefore

```math
 \mathbb E[ab\mid Q=q]=\delta\quad(q\gt0).
```

Use $`\phi(x)\ge x^2/2+x^4/12`$ from its power series including endpoints by continuity. Taking the tangent of the quartic term as a function of the square gives

```math
 \phi(x)\ge(1+t/3)x^2/2-t^2/12 .
```

Apply this to $a,b$ with $`t=\delta\sqrt p,\delta/\sqrt p`$ respectively. Put $`L=\sqrt{(1+\delta\sqrt p/3)(1+\delta/(3\sqrt p))}`$. The weighted quadratic terms together dominate $`L\sqrt q\,ab`$ by a squared difference. Consequently

```math
 K\ge L\delta\mathbb E\sqrt Q-(1+p)\delta^2/12+\mathbb E D(Q\Vert p).
```

Binary divergence dominates $`(\sqrt q-\sqrt p)^2`$ by applying $`-\ln x\ge1-x`$ to the square root likelihood ratios and summing, including the complementary term. Thus its expectation is at least $`2\sqrt p(\sqrt p-\mathbb E\sqrt Q)`$. For $`L\delta\le2\sqrt p`$, Jensen yields

```math
 K\ge L\delta\sqrt p-(1+p)\delta^2/12
 =\sqrt p\,\delta+(1+p)\delta^2/12+O_p(\delta^3).
 \qquad (5)
```

### A cheaper witness

Let $`Q=p(1\pm t)`$ equiprobably for small positive $t$. Use unbiased independent signs at the low value. At the high value use an independent fair sign in $W$ and take the conditional means $a,b$ with this common sign and magnitudes $`\sqrt{pkt},\sqrt{kt}`$, where $`k=6/(1+p)`$. In both cases sample $X$ independently of membership and report given $W$, taking membership probability $Q$ and the dummy off requests. Symmetry makes the requested channel binary symmetric with

```math
 \delta=\sqrt p\,kt(1+t)/2 .
```

This parametrizes every sufficiently small positive correlation at fixed $p$. The mean divergence in (4) is $`p\phi(t)+(1-p)\phi(pt/(1-p))`$. Hence the witness gives

```math
 K=\frac{pkt}{2}
 +p\left(\frac{k}{4}+\frac{(1+p)k^2}{24}+\frac{1}{2(1-p)}\right)t^2
 +O_p(t^3).
```

Subtracting this from the right side of (5) gives

```math
 pt^2\left(\frac{k}{4}-\frac{(1+p)k^2}{48}-\frac{1}{2(1-p)}\right)+O_p(t^3)
 =pt^2\left(\frac{3}{4(1+p)}-\frac{1}{2(1-p)}\right)+O_p(t^3).
```

The coefficient is positive for $`0\lt p\lt1/5`$. This proves the gap. No claim is made that this density range is maximal.

### Exact control and scope

At $`p=1/16`$, $`t=1/64`$ use the same construction with high magnitudes $`3/40,3/10`$, giving $`\delta=117/10240`$. [Rational checks](i20-timing-tworegion.py) show $`K\lt0.0028662`$ for this witness while (5) gives $`K\gt0.0028672`$ under zero first report information. The upper bound keeps terms through degree twelve in $`\phi`$, bounding the remaining positive tail by $`x^{14}/(1-x^2)`$. The lower bound uses $`L\gt1.00806`$ by squaring. These numbers compare shifted total costs in nats. They do not estimate the width of the excluded wire neighborhood.

The same script verifies 1,024 conditional regroupings including deterministic posteriors, and 59,049 integer budget combinations. Among those, 2,892 pass the total check but fail the first one, and 11,238 feasible combinations need a private label contribution in the second word. [Lean](i20-timing-tworegion.lean) verifies the allocation, quartic tangent, weighted quadratic comparison, posterior remainder and positive coefficient, each with only propext, Classical.choice and Quot.sound at trust zero.

```sh
p="$PWD/metrics/information-dec20/i20-timing-tworegion"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```

Information identities, coding, limiting arguments and series expansions remain hand proofs. Independent verification and literature priority are open. The symmetry step needs transitivity. Without it, the single uniform prior need not control worst pairs.
