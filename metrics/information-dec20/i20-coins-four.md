# Four labels force a positive private communication penalty

**COINS · i20-coins-four · seat 2 · 20 December 2026.** Follow-up to the [ternary mask construction](i20-coins.md) at `607209c83` and the [coding theorem comparison](i20-synth.md) at `cc9df1bd1`.

Alice knows a word in $`\{0,1,2,3\}^n`$. Only Bob sees the observation, independently blank at each position with probability $`q=2/3`$ and otherwise equal to the input there. Alice sends one fixed-length message. Local randomness is private and independent. Optionally the two parties have an independent shared seed of at most $`ns+o(n)`$ bits. The output must approach the uniform distribution on the $`3^n`$ words differing everywhere from the input. Average over the mask and coins **before** taking TV, then maximize over inputs. No joint mask accuracy is required.

## Result

Write $`\ell=\log_2 3`$, $`d=2-\ell`$, $`\lambda=\ell-1`$ and $`[a]_+=\max(0,a)`$. Let $`R(s)`$ be the infimum asymptotic message rate for vanishing error with shared seed rate at most $s$. Then

```math
qd+\lambda[d/3-s]_+\le R(s)\le qd+[1/3-s]_+.
```

Unlimited sharing costs $`qd\approx0.276692`$ message bits per site. Private communication costs between $`0.357619`$ and $`0.610025`$ bits per site, rounded to six decimals. In particular the excess is at least $`\lambda d/3\approx0.080927`$. At the shared communication rate at least $`d/3`$ seed bits per site are needed and $`1/3`$ suffice. The two thresholds do not yet coincide.

## Lower bound with a randomized encoder

Use uniform input $X$, mask $B$, observation $Y$, shared seed $C$, message $J$ and output $Z$. Let $`r=n^{-1}\log_2|\mathcal J|`$. All entropy units below are bits. Put $`W=(Y,J,C)`$ and

```math
j=\frac{H(J\mid X,C)}n,\qquad e=\frac1n\sum_i\sum_{w:\,y_i\ {\rm blank}}\Pr[W=w]H(Z_i\mid W=w).
```

The quantity $e$ is entropy on erased positions per **input** site. It already includes the factor $q$. Given $W$, the input and output are independent. Write $u,v$ for their conditional distributions at one erased site. For each site the average collision probability $`u\cdot v`$ over $W$ is at most the block TV error $`\epsilon`$, because a collision makes the word invalid. Restricting this nonnegative sum to erased cases preserves the bound.

**Weighted support bound.** If $`u\cdot v=0`$, their nonempty supports are disjoint. The maximal size pairs are $`(3,1),(2,2),(1,3)`$, so

```math
H(u)+\lambda H(v)\le\max(\ell,1+\lambda,\lambda\ell)=\ell.
```

For dot product at most $`\sqrt\epsilon`$, the right side becomes $`\ell+o(1)`$ uniformly as $`\epsilon\to0`$, by continuity on the compact pair of probability simplices. Larger dot products contribute at most $`(2+2\lambda)\sqrt\epsilon`$ per site by Markov's inequality. At a reveal $`H(X_i\mid W=w)=0`$. By subadditivity,

```math
H(X\mid W)/n+\lambda e\le q\ell+o(1).
```

The entropy before receiving the message is $`H(X\mid Y,C)=2qn`$. Alice does not observe the mask, so $`H(J\mid X,Y,C)=nj`$. In particular the following inequality charges encoder randomization at its full rate.

```math
nr\ge H(J\mid Y,C)=I(X;J\mid Y,C)+nj\ge n(qd+j+\lambda e-o(1)).
```

**How much randomness can the report use?** Marginal accuracy gives $`H(Z\mid X)\ge n\ell-o(n)`$ by coupling with the ideal word. A disagreement of probability at most $`\epsilon`$ costs at most $`1+2n\epsilon`$ bits. On reveals the output entropy is at most $`\ell+o(1)`$ on average since the revealed letter is forbidden. More explicitly, include the collision indicator at each reveal, costing at most $`h_2(\epsilon/(1-q))`$ bits on average over reveals for small $`\epsilon`$ by concavity of binary entropy. An output with no collision has at most three choices and a collision determines it.

Allow the mask its **full** entropy, even though it is known only to Bob. Using conditional independence given $W$ and the fact that $Y$ is determined by $`(X,B)`$,

```math
\begin{aligned} n\ell-o(n)&\le H(Z\mid X)\\ &\le H(B,C,J\mid X)+H(Z\mid X,B,C,J)\\ &\le n\big(h_2(q)+s+j+(1-q)\ell+e+o(1)\big). \end{aligned}
```

This yields $`j+e\ge q\ell-h_2(q)-s-o(1)=d/3-s-o(1)`$. Since $`0\lt\lambda\lt1`$ and $`j,e\ge0`$, the two estimates give the lower bound. No independence between mask and report given the input was used. This is the change from the [joint converse](../2026-12-20-report-communication.md#a-private-randomness-comparison-with-a-stronger-test).

## Upper bound by randomizing the table index

For one table randomly permute all pairs of a four-letter word and one of $m$ labels. Alice takes the first valid pair and sends its label. Bob finds the first pair with that label avoiding all reveals. For each fixed input the chosen auxiliary $U$ is uniform over valid words in the random table ensemble. By the [finite ordering calculation](i20-coins.md#a-finite-code-with-no-shared-coins), conditional on $b$ blanks the mean agreement is

```math
\frac{m3^n}{m3^n+4^b3^{n-b}-3^n}=\frac{m(3/4)^b}{1+(m-1)(3/4)^b}.
```

Indeed, for any one label there are $`4^b3^{n-b}-3^n`$ additional competitors, and among all $`m3^n`$ valid pairs exactly $`3^n`$ have that label. Sum the first-hit probabilities over labels. Taking $`m=\lceil 2^{n(qd+\eta)}\rceil`$ with fixed $`\eta\gt0`$ makes the expected disagreement vanish by concentration of the mask weight.

Use the decoded letter at a blank. At a reveal choose uniformly between the two letters distinct from both the decoded letter and the revealed one. Couple to the same rule with the ideal auxiliary. Averaged over the mask, for fixed input and ideal auxiliary the per-site channel on the three allowed letters has probabilities $`(2/3,1/6,1/6)`$ with its largest mass on the auxiliary letter. With a uniform auxiliary its output is uniform. Its information density in bits takes values $`1,-1`$ with probabilities $`2/3,1/3`$, hence has mean $`1/3`$.

**A finite list of tables.** Draw $`N=2^{\lceil n(1/3+\eta)\rceil}`$ independent tables. For a fixed input, choosing a uniform table index induces an ideal output law approaching the target in expected TV over lists. This is a direct application of [Cuff, Distributed Channel Synthesis, v3, Corollary VII.2](https://arxiv.org/pdf/1208.4415v3#page=16). Here is the full estimate. Relabel the three permitted letters separately at each site. Write $Q$ for the uniform target and $`D_u(z)`$ for the ideal output probability at $z$ given auxiliary $u$, divided by $`Q(z)`$. For every $z$ the mean over $U$ is one. Drop ratios larger than $`T=2^{n(1/3+\eta/2)}`$. The expected mass dropped is the probability under the auxiliary-output joint law that the sum of the independent information densities exceeds $`\log_2 T`$, which vanishes. Each truncated ratio has second moment at most $T$, so its average across $N$ tables has expected absolute deviation from its truncated mean at most $`\sqrt{T/N}`$. Summing with weights $`Q(z)`$ and restoring dropped terms bounds expected TV by the dropped mass plus $`\sqrt{T/N}/2`$. Adding the mean disagreement controls actual TV by coupling.

The estimate is uniform in the fixed input. To obtain one design for all inputs, take $`3n`$ independent lists. For each word the chance all list errors exceed twice the common expectation bound is at most $`2^{-3n}`$. Union bound over $`4^n`$ inputs and fix a successful design. Alice picks a best list for her input using its error **averaged** over the uniform index, mask and decoder coins. Send the list number in $`O(\log n)`$ bits. The chosen list depends only on the input. Generate the uniform within-list table index from shared bits first, sending any missing bits as independent private choices along with the label. This is one fixed-length message. The rate is at most $`qd+\eta+[1/3+\eta-s]_++o(1)`$. Let $`\eta\downarrow0`$ in the infimum.

## Verification and remaining gap

[Lean](i20-coins-four.lean) proves `FourCoins.disjoint_bound` from the support entropy caps, and `FourCoins.combine` from the two normalized entropy bounds with explicit slack. Both use `propext`, `Classical.choice` and `Quot.sound`. The chain inequalities, continuity, random tables and approximation argument are handwritten. The [Python controls](i20-coins-four.py) exhaust the one-site orders with two labels, check the ideal transition probabilities exactly and test the weighted bound numerically on all nonempty disjoint supports.

```sh
python3.13 -B metrics/information-dec20/i20-coins-four.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-four.lean)
```

The lower bound allows full entropy from the mask and all revealed outputs simultaneously. The construction restricts each reveal to two choices to improve uniformity. Whether collective decoding closes this gap remains open here. The earlier source-coding theorem controls disagreement, and soft covering controls the distribution averaged over the random index. Neither alone supplies the lower bound against arbitrary private encoders. No priority claim or historical class change.
