# Exact local sampling on the line from noisy finite-rank word laws

RANK · `j20-rank-local-sampler` · 20 December 2026 · start `7689df99f`. Hand proof with finite controls and partial Lean checks. Independent review and priority open.

## Statement

**Yes, with a causal rule.** Let $P$ be a stationary law on a finite alphabet of size $q$, of ordinary Hankel rank $r$, satisfying $`P(uv)\le C P(u)P(v)`$ for every pair of finite words, including empty words. Assume that the sum of its letter updates on the minimal real word space has a simple eigenvalue one and that all remaining eigenvalues have modulus at most $`1/2`$. Replace each letter independently with probability $`\tau=1/100`$ by a uniform letter, obtaining the target $Q$.

Give each site $`i\in\mathbb Z`$ an independent stream of fair bits. There is a single shift-equivariant map to **exactly** the law $Q$ on the entire line. Almost surely, computing site $i$ requires only finitely many bits from sites $`i-R_i,\ldots,i`$. With
```math
 \begin{aligned}
 g&=\min\{n\ge1:9C\cdot 6^{r-1}(3/4)^n\le 1/4\},\\[0pt]
 L&=g+1,\qquad p=(1-\tau)\tau^g/2,
 \end{aligned}
```
the spatial radius satisfies
```math
 \Pr(R_i\gt nL)\le(1-p)^n,\qquad \mathbb E R_i\le L/p
 \quad(n=0,1,\ldots).
 \qquad (1)
```
The radius scale is polynomial in $C$ for fixed rank. In particular a stationary quantum instrument with nonzero stationary eigenvalues at least $`\eta`$ on dimension $d$ permits $`C=1/\eta`$ and $`r\le d^2`$ by [the stationary floor proof, (4)](j20-rank-stationary-floor.md) `5f0dca292`. No probability of a rare hidden transition enters the bound. There is no shared seed, grid offset, boundary condition or external time counter.

The first construction uses exact real predictive rows and does not bound their description size. A second construction below gives a **finite** synchronized controller, with a different explicit coding radius. Both are existence results given the law, with arbitrary real constants. The input permits infinitely many independent bits at each site. Neither construction claims an entropy-optimal code, effective computation with noncomputable parameters, or a finite-alphabet input process.

## Common ingredient

Write $`\pi(v)=P(v)`$, $`\ell x=x(e)`$ at the empty word $e$, $`(D_a x)(v)=x(av)`$, $`T=\sum_a D_a`$, and $`F_a=(1-\tau)D_a+(\tau/q)T`$. Work in the span of the rows $`P(u\,\cdot)`$, so $`\ell T=\ell`$ and $`T\pi=\pi`$. For words use chronological products $`F_{ua}=F_a F_u`$. On this space use the norm $`\|x\|=\sup_{P(v)\gt0}|x(v)|/P(v)`$ with unit ball $B$ in $`\ker\ell`$. By [the enlarged body and recurrence, (5)–(6)](j20-rank-stationary-floor.md#enlarging-the-predictive-body), a compact convex set $K$ of probability rows satisfies
```math
 \pi+B/2\subseteq K\subseteq\pi+3CB,\qquad
 2T^g x-\pi\in K\quad(x\in K).
 \qquad (2)
```
All clean and observed updates preserve the nonnegative cone on $K$. Briefly, take the closed convex hull of all normalized shifts of rows in $`\pi+B/2`$. Their coordinates at $v$ are bounded by $`3CP(v)`$, and conditioning preserves the hull. The relative norm of $`T^n`$ on the centered space is at most $`3\cdot6^{r-1}(3/4)^n`$ by contraction and Cayley–Hamilton. Thus $`T^g x\in\pi+B/4`$. In particular (2) gives a common component with weight $`1/2`$ **in this cone**. Pointwise nonnegative residuals with no invariant set would not justify using the split repeatedly.

## Causal replacement markers

Use independent streams at each site for a Bernoulli flag $`A_i`$ of mean $`\tau`$, a fair success bit $`B_i`$, and the emitted letter. After site $`i-1`$ let the row be $`X_{i-1}=x`$. Read site $i$ by these rules.

* If $`A_i=0`$, sample $a$ with probability $`\ell D_a x`$ and set $`X_i=D_a x/(\ell D_a x)`$. Ignore zero-probability choices.
* If $`A_i=1`$, emit a fresh uniform letter, independent of the update. Ordinarily set $`X_i=Tx`$.
* On the last site of a flag pattern $`0\,1^g`$, modify that ordinary replacement update. On success $`B_i=1`$ set $`X_i=\pi`$. On failure set $`X_i=2Tx-\pi`$.

At a modified update, the first $`g-1`$ replacements of this run have all been ordinary, so $`x=T^{g-1}x_0`$ for the row $`x_0`$ just after the zero flag. Hence both possible rows belong to $K$ by (2), with mean $`Tx`$. Even a longer run has only one such update. This reset is a choice of decomposition of the predicted future. It need not be a reset of the original physical device.

A pattern ending in success forces $`X_i=\pi`$ independently of everything earlier. For any target site search backward for such an end strictly before that site. The search succeeds almost surely by independent trials on disjoint intervals of length $L$. Start at that end with $`\pi`$ and run forward. Its last $g$ flags are known, so all subsequent pattern tests can be made locally. If an earlier successful end was used instead, the same state would have been forced again at this one. Thus all starts agree for outputs **after** this end. This consistency holds simultaneously for the countably many sites. The rule commutes with shifts because the pattern and the recursion use only relative positions.

For an explicit radius search, test consecutive disjoint windows of length $L$ moving left from just before the target until one contains the exact success pattern. This defines a valid start even if other successes straddle the tested windows. Each window succeeds with probability $p$, independently. The partition depends on the target only for finding a certificate. The resulting outputs agree with running from the most recent successful end, proving (1) without introducing any phase. Outside the full-measure domain one may use a fixed output at sites lacking a certificate. Interval sampling from binary uniforms reads a finite bit prefix almost surely, since equality at a threshold has conditional probability zero. Any change outside the inspected window preserves the certificate and hence the computed letter on the full-measure domain.

### Law of the output

The coding from past inputs ensures $`X_{i-1}`$ is measurable with respect to the streams through $`i-1`$, denoted by $`\mathcal F_{i-1}`$. In the forward recursion at $i$, the success bit remains fresh even given all previous flags and the current flag. This proves the essential identity for every letter $a$, writing $`Y_i`$ for the emitted letter,
```math
 \mathbb E[\mathbf1_{\{Y_i=a\}} X_i\mid\mathcal F_{i-1}]
   =(1-\tau)D_a X_{i-1}+\frac{\tau}{q} T X_{i-1}=F_a X_{i-1}.
 \qquad (3)
```
The backward search used to implement an output is not a conditioning of the law on a prescribed start. By shift equivariance the bounded rows have a stationary mean. Summing (3) shows it is a mass-one fixed vector of $T$, necessarily $`\pi`$. Iterating (3) and applying $`\ell`$ gives every consecutive word $v$ probability $`\ell F_v\pi`$. Marginalization gives every finite-dimensional distribution on the line.

For finite-window use, stopping the searches at radius $`nL`$ and defaulting on failure changes an $N$-site joint law by TV at most $`N(1-p)^n`$, by the common-input coupling and the union bound. The construction without truncation is exact.

## A finite synchronized controller

This variant samples only the observed letters. It does not reveal the replacement flags. Its purpose is to remove the periodic clock of the fixed-block HMM while retaining finite hidden state and a quantitative reset.

Let $`w=\tau/q`$, $`\beta=w^g/4`$ and $`\lambda=1/(2g)`$. Use a $`\beta/2`$-net $S$ in $K$ that includes $`\pi`$, obtained by maximal packing starting at $`\pi`$. Its size is at most $`(1+12C/\beta)^{r-1}`$ by volume in $`\ker\ell`$. Every point whose entire translate of $`(\beta/2) B`$ lies in $K$ belongs to $`\mathrm{conv}(S)`$ by the support argument of [the stationary floor proof](j20-rank-stationary-floor.md#one-exact-homogeneous-rule).

For $`x\in K`$ put $`p_u(x)=\ell F_u x`$, $`R(x,u)=F_u x/p_u(x)`$. Every denominator is positive. For every $`|u|\ge g`$, writing $`z=R(x,u)`$,
```math
 z-2\beta\pi\in\mathcal K,\qquad
 z=\beta\pi+(1-\beta)z',\qquad z'\in\mathrm{conv}(S),
 \qquad (4)
```
where $`\mathcal K`$ is the nonnegative cone over $K$. Indeed only the last $g$ letters are needed. From the row $h$ just before them, their unnormalized output dominates $`w^g T^g h`$ in the cone, hence dominates $`2\beta\pi`$ by (2). Normalizing can only increase this lower bound. For $`b\in B`$, add $`\beta(\pi+(1-\beta)b/2)`$ to $`z-2\beta\pi`$ and divide by $`1-\beta`$. This puts $`z'+(\beta/2)b`$ in $K$ as required. Fix convex decompositions wherever needed.

Use labels $`(x,u)`$ with $`x\in S`$, $`0\le |u|\le 2g-2`$. Their predictive rows are $`R(x,u)`$. Each site samples a letter $a$ with probability $`p_{ua}(x)/p_u(x)`$. Independently sample a marker of probability $`\lambda`$ and a reset bit of probability $`\beta`$. Write $`v=ua`$ and update as follows.

1. If marked and $`|v|\ge g`$, use (4) with $`z=R(x,v)`$. On reset go to $`(\pi,e)`$, otherwise sample $`(x',e)`$ according to the decomposition of $`z'`$.
2. Otherwise, if $`|v|\le2g-2`$, retain $`(x,v)`$.
3. In the remaining case $`|v|=2g-1`$, write $`v=l h`$ with $`|l|=g`$, $`|h|=g-1`$. Take $`R(x,l)=\sum_j d_j x_j`$ over $S$ by (4). Go to $`(x_j,h)`$ with probability
```math
   \frac{d_j p_h(x_j)}{\sum_k d_k p_h(x_k)} .
   \qquad (5)
```

In (5) the last $`g-1`$ letters were already emitted. Their likelihood is essential. The weighted mean of the new rows equals
```math
 \frac{\sum_j d_j F_h x_j}{\sum_j d_j p_h(x_j)}
  =\frac{F_h R(x,l)}{\ell F_h R(x,l)}=R(x,v).
```
The other cases have this same mean conditioned on the current label, letter and marker, averaging over the reset bit and interpolation choices. Thus (3) holds for the label rows. In particular the reset probability in the eligible marked branch is uniform **even conditional on the current emission**, with no assertion of independence from future outputs.

After $`g-1`$ consecutive unmarked sites every label has length at least $`g-1`$, since an overflow in step 3 always retains that many letters. A marked site with reset immediately afterward therefore forces $`(\pi,e)`$, for any initial label and any sampled emissions. Using separate streams for marker, reset, emission and interpolation gives (3) and the same causal construction with
```math
 \begin{aligned}
 \#\text{labels}&\le(1+12C/\beta)^{r-1}\sum_{j=0}^{2g-2}q^j,\\[0pt]
 \Pr(R_i\gt ng)&\le(1-p_*)^n,\qquad
 p_*=(1-\lambda)^{g-1}\lambda\beta\ge\beta/(4g).
 \end{aligned}
 \qquad (6)
```
The lower bound uses Bernoulli's inequality. Count the full stored word, with its length providing the age. There is no external scheduling. The forced length-$g$ pattern has positive probability from every label. It hits a single common state at time $g$. The same holds at time $`g+1`$ by first taking any step. Consequently there is a unique closed class and it is aperiodic. Thus this variant supplies the missing chain hypothesis too.

## Comparison and scope

[Angel and Spinka, v1, Theorem 1 and discussion, pp. 1–2](https://arxiv.org/pdf/1908.06240v1#page=1) give finitary coding with exponential tails for stationary ergodic countable-state Markov chains with exponential return times. Their convention includes aperiodicity. They also discuss the earlier finite-chain results and the coupling-from-the-past method. After (6), restricting the hidden chain to its closed class gives a qualitative route through their theorem. Conditional emissions on sampled transitions can then use independent site randomness. An arbitrary finite realization alone need not supply the aperiodicity hypothesis. The prefix clock in the original fixed-block realization returns to an empty prefix only at multiples of $g$.

The contribution here is the reset derived from word data **before** a well-mixing hidden realization is known. It bounds the radius uniformly in $`r,q,C,\tau`$ and yields a one-sided code. The first construction does not require a finite hidden chain. The second gives an alternative finite realization with a synchronizing event, avoiding a tail estimate based on its smallest transition. Coupling from the past and qualitative Markov coding are established tools. The result uses independent streams as allowed, without an entropy-matching requirement. It does not imply a uniform radius when $C$ can grow, nor a deterministic bounded radius in (1).

**Exposure.** The cone and fixed-block construction, the periodicity issue, a common-reset suggestion and the Angel–Spinka pointer were known when the prediction was recorded. I tested the variable-length rolling update and the replacement pattern separately. The direct marker proof superseded the proposed transfer for random block lengths $g$ or $`g+1`$ and uses no such result. Searches of the local archive and primary work under finitary coding, hidden chains, exponential return times and mixing found no direct quantitative bound in these word parameters. Priority remains open.

## Reproduction

Run `python3.13 -B metrics/information-dec20b/j20-rank-local-sampler.py`. [Python](j20-rank-local-sampler.py) takes a fair stationary hidden sign of current mean $m$, emits the sign and evolves with conditional next mean half the current sign. Thus $K$ may be the interval $`[-1,1]`$ of means and $T$ halves the mean. For the short controls use $`g=1,2,3,4`$, which satisfy the required split (2) directly. In the finite variant the endpoints and zero suffice because each observed update has absolute mean at most $`1/2`$. These controls test the split and interpolation without enumerating the worst-case net. Exact arithmetic compares 1016 weighted words through length seven, including 994 split branches, then 498 finite labels, 930 eligible emissions and 510 overflows. Omitting likelihood reweighting fails on 504 overflows. A further 10000 starting ages check the synchronizing interval for $`1\le g\le100`$.

[Lean](j20-rank-local-sampler.lean) checks the scalar replacement identity, the cone calculation retaining a buffer after reserving reset weight, the finite reweighting identity in (5), and readiness from any starting age after $`g-1`$ unmarked steps. With Lean 4.19.0 and repository Mathlib, `--trust=0 -DwarningAsError=true` and `#print axioms` give standard axioms for these four lemmas. The underlying predictive body, measurable process, conditional and independence arguments, tail bounds and finite net remain hand proofs.
