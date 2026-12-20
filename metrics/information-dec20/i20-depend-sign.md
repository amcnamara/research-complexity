# Vanishing drift of the contrast sign

Seat 6 · DEPEND · 20 December 2026 · Family 442 · [Adaptive row test](i20-depend-adaptive.md) at `e3004101e` · [Fixed sign](i20-depend-orientation.md) at `dbcc5b19e` · [Fixed error control](i20-depend-bounded.md) at `874ef6ec9`. Working evidence with partial formal checks. Independent verification and priority open. Class obligations unchanged.

## Sign without the whole conditional row

Let $P$ be positive on $r$ visible binary triples. Each full conditional $`p_i`$ has all eight atoms at least $`s\gt 0`$ and absolute alternating log contrast at least $`d\gt 0`$, at every exterior. Write $`\Delta_i`$ for the sum of log even entries minus log odd entries and $`\sigma_i`$ for its sign. For each block $i$ leave it free and independently leave each other block free with probability $`p\gt 0`$. Draw $`X\sim P`$, observe the pinned blocks, and draw $Y$ independently from $P$ given the observations. Define

```math
\eta_i=\Pr(\sigma_i(X)\ne\sigma_i(Y)),\qquad \eta=r^{-1}\sum_i\eta_i.
```

Equivalently the disagreement is the expected $`2u(1-u)`$ for conditional positive-sign probability $u$. A majority predictor has error at most this. Independent site pinning with probability $`p_0`$ of leaving each bit free, conditioned on leaving the test triple free, also suffices to bound the block version at $`p=p_0^3`$. Reveal all partly pinned blocks. The remaining fully free blocks have this independent mask and refining observations can only decrease the mean conditional variance. The extra choices of which bits were pinned give no additional information once these blocks are revealed.

The competitor $Q$ mixes $K$ visible unary and pairwise Gibbs laws on the bits with arbitrary strengths and graph, limits included. The label is the only hidden variable. The error test requires $`a=1-\mathrm{TV}(P,Q)\ge a_0\gt 0`$. A subexponential reverse moment need not imply such overlap.

## A lower bound for arbitrary mixtures

At fixed $`p,s,d,a_0`$, as $`\eta\to0`$,

```math
\log K\ge\Omega(\min\{r,\log(1/\eta)\}).
```

Interpret zero error by taking the minimum to be $r$. To see this, keep $`m\le p r/3`$ uniform random triples. For each free $i$, the average prediction error on the resulting exterior is at most $`2\eta_i`$. Indeed with probability at least $`1/2`$ for large $r$ the original independent mask around $i$ contains at least $m$ free triples. On that event subsample a uniform $m$-set containing $i$ and reveal the rest. This is a refinement and the resulting mask is uniform given $i$ free. One may use the original predictor, conditional on the mask event, since extra mask randomness is independent of the word.

The probability that some free sign disagrees with its predicted orientation at the drawn word is thus at most $`2m\eta`$. Conditional on any fixed exterior and mask, all completions have mass at least $`s^m`$ by the chain rule, since partial conditionals average full conditionals. Discarding every exterior with even one wrong completion therefore costs at most $`2m\eta s^{-m}`$ in mean target probability. On each remaining section the [fixed-orientation theorem](i20-depend-orientation.md) gives conditional affinity at most $`C\sqrt K e^{-c m}`$. Sum with the geometric marginal weights on retained exteriors and bound overlap on discarded ones by target mass. This gives

```math
a\le 2m\eta s^{-m}+C\sqrt K e^{-cm}.
```

Take $`m=\lfloor\min(pr/3,\log(1/\eta)/(2\log(1/s)))\rfloor`$. The estimate excludes bounded counts and gives an exponential count for exponentially small error. The exponent can be sublinear if the assumed disagreement decays slowly.

## Information needed to reconstruct local log odds

Here is a different obstruction at all rates of vanishing error. For a visible word write $`(A_i,B_i,C_i)`$ for triple $i$. Let $`G_i(x)`$ be the alternating two-bit sum of $`\log P`$ over $`A_i,B_i`$, fixing $`C_i`$ and the whole exterior at the actual word. Then $`G_i(0)-G_i(1)=\Delta_i`$, with the argument indicating $`C_i`$. Put

```math
L=2\log(1/s),\qquad \lambda=6\log(1/s)/d,\qquad u_0=e^{-2\lambda L},\qquad c_0=(s-s^2)u_0.
```

The floor implies $`|G_i|\le L`$. Let a finite message $`J=J(X)`$ be available, together with the entire first two bit columns $`A,B`$. Suppose deterministic estimates $`\widehat G_i`$ from these observations have mean error probability

```math
e=\frac1r\sum_i\Pr(|\widehat G_i-G_i|\gt d/4).
```

Then

```math
\boxed{\displaystyle c_0\le\eta+(1+1/s)e+\sqrt{H(J\mid A,B)/(2pr)}.}
```

In particular a sufficiently accurate description of the vector of mixed log odds needs linear conditional entropy. The test allows the observer to know the first two bits in every block.

### Proof by a one-bit change

Clip estimates to $`[-L,L]`$, which cannot increase the error. Draw a common mask leaving each triple free with probability $p$. Reveal $`A,B`$ and all pinned third bits. Reveal the remaining thirds in random order, with order and mask independent of $X$. At a step querying $`C_i`$, let $Z$ comprise the preceding observations, order and mask, excluding the message. Let $`\tau_i`$ be the majority prediction of $`\sigma_i`$ using the original pinned blocks. Averaged over masks conditional on $i$ free its error is at most $`\eta_i`$. Set

```math
T_i=\exp(\lambda(\tau_i\widehat G_i-L)),\qquad u_0\le T_i\le1 .
```

Under the conditional law given $Z$, $`C_i=1`$ has probability at least $s$ by averaging the full bit conditionals. Under the product of the conditional laws of $J$ and $`C_i`$ given $Z$, the expectation of $`\mathbf1_{C_i=1}T_i`$ is therefore at least $s$ times that of $`T_i`$. Pinsker bounds the reduction under their actual joint law by the square root of half the corresponding conditional divergence.

For the opposite bound let $`x'`$ flip only $`C_i`$ from one to zero. If the sign prediction at $x$ is right and both estimates at $`x,x'`$ have error at most $`d/4`$, then

```math
\tau_i(\widehat G_i(x')-\widehat G_i(x))\ge d/2,\qquad P(x)T_i(x)\le s^{-1} e^{-\lambda d/2}P(x')T_i(x')=s^2P(x')T_i(x').
```

The orientation multiplier is the same at both points, so the lower test value is always the one at bit one. The mass ratio bound follows from the row floor. Injection under this flip also bounds the probability of an erroneous estimate at the flipped word by $`1/s`$ times the original error probability. Summing with test value at most one on exceptions and averaging, we obtain

```math
s\,\mathbb E T_i-\sqrt{H(J\mid A,B)/(2pr)} \le\mathbb E[\mathbf1_{C_i=1}T_i]
\le s^2\mathbb E T_i+\eta+(1+1/s)e .
```

Here both expectations average over the uniform test index and masks conditioned on its being free, and over the word and order. Equivalently sum over all free indices for a random mask and divide by $`pr`$. The divergence terms summed in this convention are at most $`H(J\mid A,B)`$ before division by $`pr`$, by the mutual-information chain rule at each fixed mask and order. Jensen then gives the displayed square root. This proves the claim.

### A class of aggregate-statistic proposals

Suppose $`Q(x)=R(x)f(Y(x))`$ with $R$ a positive visible pairwise law and $Y$ taking values in a finite additive group, or a finite subset of an additive group. Assume $`Y(x)=Y_1(A,B)+Y_2(C)`$, with $C$ the column of third bits. With $`A,B`$ and the value of $Y$ one can recompute $Y$ at all four first-two-bit alternatives. The mixed log odds of $R$ use only the fixed pair coefficient. Thus the corresponding odds of $Q$ can be reconstructed from $`Y,A,B`$ when positive. Use any bounded fallback if a required entry vanishes.

Write $`\xi=\mathrm{TV}(P,Q)`$ and $`v=\min(1/2,d/32)`$. By the mean relative-error bound $`\mathbb E_P|Q/P-1|=2\xi`$, the chance of pointwise relative error exceeding $v$ is at most $`2\xi/v`$. After any of the four first-two-bit flips, that probability increases by at most a factor $`1/s`$. Outside their union each log error is at most $`2v`$, giving total error at most $`8v\le d/4`$. Consequently

```math
c_0\le\eta+\frac{8(1+1/s)}{sv}\xi+\sqrt{H_P(Y\mid A,B)/(2pr)}.
```

This rules out exact or sufficiently small-TV representations of this form with sublinear summary entropy. It includes pinning a few additive counts by strong quadratic penalties. For example if $Y$ is a vector of affine real sums of the bits, a law proportional to $R$ restricted to $`Y=y`$ is the limit of pairwise laws proportional to $`R\exp(-t\|Y-y\|^2)`$ and arbitrary reweightings use at most one such component per attained vector. For a general mixture the label alone does not give all four counterfactual likelihoods. This restricted obstruction does not resolve the arbitrary-mixture question.

## Arbitrary fixed overlap for additive counts

A different argument removes the small-TV restriction for additive counts. Assume $Y$ is a sum of contributions from individual bits valued in an abelian group and $`H_P(Y)=o(r)`$. Let

```math
Q(x)=R(x) f(Y(x)),
```

where $R$ is a positive visible pairwise law, with the sum of absolute values of all nonconstant log coefficients incident to each triple uniformly bounded by $`B_0`$ in the zero-one basis. Allow arbitrary $`f\ge0`$ with the stated normalization. Then vanishing sign drift implies $`1-\mathrm{TV}(P,Q)\to0`$. In particular this applies to a mixture of count slices with a common uniform base even when each slice is enforced by unbounded pairwise strengths. The actual mixture may have zero atoms. No multiplicative bound on $f$ is used.

The proof transports a finite amount of reference mass along a fixed number of changes of the count. At each destination the whole triple can be tested again, because under $P$ the count and a fine rounding of the log likelihood reveal little about a typical remaining triple. The sum of shifts for a triple splits into three separate bit shifts. This gives a telescoping contradiction.

### A section and a root count

Suppose along a subsequence the overlap is at least $`a_0`$. Let $V$ round $`\log(P/R)`$ down to the nearest multiple of $`1/r`$. Its range has size $`O(r^2)`$ because each block changes this log ratio by at most $`B-1`$, with $`B=1+\log(1/s)+B_0`$. Thus $`J=(Y,V)`$ has entropy $`o(r)`$ under $P$. Take $`n=\lceil\sqrt{r(1+H_P(J))}\rceil=o(r)`$, so $`H_P(J)/n\to0`$. Reveal a uniform random permutation of the triples up to a uniform number $`m\in[1,n]`$ of remaining triples, and let $i$ be the next triple. With $Z$ denoting the order, position and pinned values, the chain rule averaged over these last $n$ positions gives

```math
I_P(X_i;J\mid Z)\le H_P(J)/n.
```

The expected sign prediction error given $Z$ goes to zero by the same mask refinement as before. The total absolute log coefficients of $R$ connecting $i$ to other unpinned triples have expectation at most $`B_0 n/(r-1)`$. Also, writing $`P_*,Q_*`$ for conditional laws on a section, mean conditional overlap under the target stays positive. Indeed affinity dominates overlap and is at most the square root of twice overlap. Disintegrate affinity and apply Cauchy–Schwarz over the pin marginals to get

```math
a_0^2\le \mathbb E_{P,Z}\mathcal A(P_*,Q_*)^2 \le 2\mathbb E_{P,Z}\big[1-\mathrm{TV}(P_*,Q_*)\big],
```

where both conditional scores count as zero at a proposal-null pin. We may therefore choose sections and $i$ with overlap at least a constant $`a\gt 0`$, all three errors vanishing, and a fixed predicted sign $`\tau`$ on the section. From now on $`P_*,Q_*,R_*`$ are section laws, $`u(t)=P_*(X_i=t)\ge s`$, and $`Y,V`$ include the fixed pins. For $`t=(t_1,t_2,t_3)`$ let $`d_t=t_1 d_1+t_2 d_2+t_3 d_3`$ denote the count change from the zero triple, where $`d_j`$ is the change of bit $j$ alone. Write $0$ for $`000`$. For any exterior $w$,

```math
\frac{R_*(t,w)}{R_*(0,w)}=c_t(1+o(1)),\qquad e^{-B_0}\le c_t\le e^{B_0}
```

uniformly, by evaluating at one fixed exterior and using the small unpinned interaction bound.

Write $`p_y=P_*(Y=y)`$ and $`b_y=R_*(Y=y)`$. For a count $y$ define its overlap contribution by summing $`\min(P_*,Q_*)`$ on that fiber. Counts of contribution at least $`a p_y/2`$ and with $`Q_*(Y=y)\le 4 p_y/a`$ have total target mass at least $`a/4`$. On each such positive count the conditional overlap of $`P_*`$ and $`R_*`$ given $y$ is at least $`a^2/8`$, by dividing the contribution by the larger marginal and using $`Q_*(\,\cdot\mid y)=R_*(\,\cdot\mid y)`$.

### Finite translated measures

Fix an integer $N$ with $`Nd\gt 8B`$. Consider the finite list of translated counts

```math
y_k=y+k d_3,\qquad z=y_k+d_t,\qquad 0\le k\le N .
```

Repeated counts cause no problem. Choose the good root $y$ above so that **simultaneously** at each such $z$,

```math
P_*(Y=z,\sigma_i\ne\tau)+ \sum_{v,t}\left|P_*(Y=z,V=v,X_i=t)-u(t)P_*(Y=z,V=v)\right|=o(p_y).
```

Indeed the left side summed over all counts is $`o(1)`$ by the sign prediction and Pinsker. Each translation is injective on possible roots, so summing over the finite list and averaging over good roots proves the choice. In particular the translated counts need not carry any proposal mass.

Set $`h=V+\log(R(\text{pins})/P(\text{pins}))-\log(p_y/b_y)`$, so $h$ differs from $`\log(P_*/R_*)-\log(p_y/b_y)`$ by at most $`1/r`$. For each $z$ place masses $`R_*(x)/b_y`$ at $`h(x)`$ for words with $`Y=z`$, obtaining a measure $`M_z`$ on the real line. Denote the part with $`X_i=t`$ by $`M_{z,t}`$. At the root $`M_y`$ has total mass one and some fixed interval $`[-A,A]`$ carries mass bounded below. Indeed on this fiber the unrounded exponential is the conditional density ratio. The overlap from outside that interval is at most $`2e^{1-A}`$, by bounding each tail with the smaller density.

On every fixed compact interval the preceding error estimates imply, in total variation norm,

```math
M_{z,t}=u(t)M_z+o(1), \qquad M_z\{\text{wrong sign}\}=o(1).
```

The second expression counts the mass of the underlying wrong words. To see the first estimate, multiply each error at $v$ by $`e^{-h}/p_y`$, bounded on the interval by a constant times $`1/p_y`$. Rounding changes the resulting weights by a relative $`O(1/r)`$. This last error is negligible because $`p_z=O(p_y)`$ along the finite list. Indeed changing the zero triple at $`y_k`$ to $t$ sends mass to the $t$ part of $`y_k+d_t`$ within a factor $`1/s`$ in either direction. The displayed independence estimate before reweighting bounds $`s p_{y_k+d_t}`$ by $`p_{y_k}/s+o(p_y)`$. Induct along $`d_3`$ and then take the final change.

### Transport and the boundary

All compact-interval errors can be taken $`o(1/D)`$ on $`[-D,D]`$ for some $`D\to\infty`$ sufficiently slowly, by a diagonal choice. Replacing $0$ by $t$ is a bijection from the words of $`M_{y_k,0}`$ to those of $`M_{y_k+d_t,t}`$. It moves heights by at most $B$ and multiplies masses by $`c_t(1+o(1))`$, uniformly. Take $D$ slowly enough that this relative error times $D$ also vanishes. Starting from $`M_y`$, the following hold for every listed count.

1. The mass in $`[-D+(N+1)B,D-(N+1)B]`$ is bounded above by a constant.
2. The mass in $`[-A-(N+1)B,A+(N+1)B]`$ is bounded below by a positive constant.

Indeed, for the upper bound shrink the interval by $B$ at each change. Destination mass there times $`u(t)`$ is bounded by source mass on the preceding interval times $`e^{B_0}(1+o(1))`$ plus $`o(1)`$. For the lower bound enlarge by $B$ at each change. The starting part at $0$ has fraction $`u(0)\ge s`$ up to $`o(1)`$, and the transported mass loses at most a fixed factor. There are at most $`N+1`$ changes.

Choose an integer $T$ between $`\sqrt D`$ and $`D/2`$ with

```math
T \sum_z M_z\{T-B\le |h|\le T+B\}=o(1).
```

The unweighted sum over candidate thresholds is bounded by the first bound times a fixed multiplicity, whereas the sum of $`1/T`$ diverges. This choice avoids assuming that the untruncated mean height is finite in a limiting measure.

Let $`F(z)`$ be the mean height under $`M_z`$ restricted to $`[-T,T]`$. Replacing that measure by $`M_{z,t}`$ on the same interval changes the mean by $`o(1)`$, since norms of the errors times $T$ vanish and retained masses are bounded below. At $`y_k`$ draw $w$ with normalized weights of $`M_{y_k,0}`$ restricted to this interval. Then

```math
F(y_k+d_t)=\mathbb E h(t,w)+o(1).
```

Indeed the transported weights differ from proportional ones by a relative $`o(1/D)`$, and a discrepancy of the two interval tests can occur only within $B$ of the boundary. Its mass times $`T+B`$ vanishes. In particular $`|F(y_k+d_t)-F(y_k)|\le B+o(1)`$. On this common draw the sign is correct with probability $`1-o(1)`$. The alternating sum of heights is the alternating log contrast up to $`8/r`$ because the pairwise baseline cancels. Even on errors the sum is bounded by $`8B`$ from the height changes. Hence

```math
\tau\sum_t(-1)^{|t|}F(y_k+d_t)\ge d-o(1).
```

Put $`D_k=\tau\sum_{a,b\in\{0,1\}}(-1)^{a+b}F(y_k+a d_1+b d_2)`$. We have $`|D_k|\le4B+o(1)`$ and $`D_k-D_{k+1}\ge d-o(1)`$ for $`0\le k\lt N`$. Summing gives $`Nd\le8B`$ in the limit, a contradiction.

This rules out an obstruction based only on concentrating mass on selected additive fibers with a common bounded-interaction baseline. Component-specific constraints or different dense pairwise energies need not share a low-entropy count that translates under each bit change. The unrestricted mixture question remains open.

## A necessary information jump and a squared interaction bound

No control on target influences is needed here. Label the visible pairwise components by $J$ and compute entropies under the joint law of $`J,X`$ in the proposal. For a uniform set $S$ of $m$ blocks let $`T=S^c`$. Define the information revealed about the label by the final $m$ blocks as

```math
I_m=I_Q(J;X_S\mid S,X_T).
```

If $`\eta\to0`$ and $`a\ge a_0`$, there are fixed $m$ and $`\delta\gt 0`$ depending only on the fixed parameters such that $`I_m\ge m\delta`$ for all sufficiently large $r$, even with unrestricted pairwise components. This in turn implies

```math
\boxed{(1+H_Q(J))(r+W_2)\ge c_2 r^2.}
```

Here $`W_2`$ is the average over components of the sum over **ordered** distinct block pairs $`i,l`$ of

```math
\min\{1,b_{il}^2\},\qquad b_{il}=\max_{t,v\in\{0,1\}^3}|\theta_{il}(t,v)| .
```

The term $`\theta_{il}`$ is the sum of cross products of bits of these two blocks with their log coefficients in the zero-one basis. Within-block energies and all unary fields are free. For limits use the lower limit of the budget along the chosen approximations, by continuity of the entropy inequalities at fixed dimension. In particular $`W_2=O(r)`$ forces $`\log K=\Omega(r)`$ even for dense cross couplings of order $`r^{-1/2}`$ combined with arbitrarily strong edges on $`O(r)`$ block pairs. Compare [random reveal](i20-reveal.md) at `2bf05ad75`, which uses influence budgets on both sides and allows varying signs.

### Price of the final blocks

Use the good sections from the first bound, with bad target mass in expectation at most $`2m\eta s^{-m}`$. At a good pin write $`A,C`$ for target and proposal pin probabilities and $`p,b,v`$ for the conditional target, proposal and one component respectively. Work on common positive pins and with positive posterior component weight. For the component ratio $`z=v/b`$ on the support of $b$, write $`u=\min(Ap,Cb)`$. For $`z\le e^L`$,

```math
(uz)^2\le e^L(Ap)(Cv).
```

This follows from $`u^2\le(Ap)(Cb)`$ and $`bz=v`$. Split the shared mass $u$ among components by their posterior at the **whole word**, equivalently by their posterior at the pin times $z$. Summing the low-ratio part over the section costs at most $`e^{L/2}\sqrt{AC}\,C_1 e^{-cm}`$ by the fixed-sign theorem on each component. The geometric marginal weights sum to at most one. The shared joint mass on high ratios is thus at least $`a_0-2m\eta s^{-m}-C_1e^{L/2-cm}`$ and is dominated by the joint proposal mass there. Under the latter the negative contribution to mean log ratio is at worst $`-1/e`$ by $`z\log z\ge-1/e`$ under the conditional product of the proposal marginals of the block set and label. Consequently

```math
I_m\ge L(a_0-2m\eta s^{-m}-C_1e^{L/2-cm})-1/e.
```

Choose $`L=cm`$ and $m$ a sufficiently large constant, then let $r$ grow. We can use $`\delta=ca_0/4`$. Proposal-null pins carry no shared mass and never need conditional probabilities.

### How long the gap persists

Write $`h_t`$ for the mean proposal entropy of a single uniform tested block given a uniform set of $`r-t`$ other blocks and their values. Write $`g_t`$ for the same quantity given also $J$. Both profiles are nondecreasing, since enlarging the unobserved set removes conditioning. Revealing in random order gives

```math
I_n=\sum_{t=1}^n(h_t-g_t)\le H_Q(J).
```

Thus for $`m\lt t\le n`$ the difference $`h_t-g_t`$ is at least $`\delta-(g_n-g_1)`$, by comparison with the first $m$ differences. Taking $`n=m+1+\lceil2H_Q(J)/\delta\rceil`$, either $`n\gt r/2`$ (already linear label entropy for large $r$) or $`g_n-g_1\ge\delta/2`$. In particular sublinear label entropy requires a positive increase in **component** conditional entropy after hiding only a vanishing fraction of the other blocks.

### Estimating the log weights

For $`n\le r/2`$ and $`r\ge4`$ we have

```math
g_n-g_1\le 16n W_2/r^2 .
```

Fix a component and test block $i$. Given the $`k=r-n`$ pinned neighbors, estimate the full conditional. The average divergence from the full row to any such estimator bounds the conditional entropy increase from above, by splitting through the actual conditional row given the pins. Use uniform probabilities if any neighbor with $`b_{il}\gt 1`$ is missing. The expected cost there is at most $`\log(8)(n/r)`$ times the number of these neighbors by a union bound. Otherwise include their contributions exactly. For each test word $t$ keep all within-block terms and estimate the remaining log weight by multiplying the sum of observed weak contributions by $`N/k`$, where $`N=r-1`$. Normalize the resulting weights after exponentiating.

For any fixed whole word, let $`a_l`$ be the weak contribution at $t$ from neighbor $l$, zero for strong neighbors. Before imposing the event about strong neighbors, sampling a uniform $k$-subset gives unbiased error of mean square

```math
\frac{N(N-k)}{k(N-1)}\left(\sum_l a_l^2-\frac{(\sum_l a_l)^2}{N}\right) \le\frac{4n}{r}\sum_{l:b_{il}\le1} b_{il}^2 .
```

Expand the square using single and double inclusion probabilities $`k/N`$ and $`k(k-1)/(N(N-1))`$. Bounding the nonnegative squared errors without the event is valid even though conditioning on that event could bias them. Divergence between normalized exponentials is at most half the sum of squared log-weight errors. Indeed along the segment of log weights the second derivative of log normalization is the variance of the errors under the current probabilities, bounded by that sum. Taylor's formula gives the claim. Sum over eight test words and average over $i$ and the label. This proves the profile estimate and hence the boxed bound since $`n=O(1+H_Q(J))`$.

### A limitation of the information test

A large jump alone does not imply any high-order contrast. For $`r=k^2`$ take the uniform law and group the triples into $k$ groups of size $k$. The label records the three column counts separately in every group. Each component is uniform on its slice, realized by quadratic penalties, and $`H(J)\le3k\log(k+1)`$. The last fixed $m$ blocks lie in distinct groups with probability tending to one, in which case the pins and label recover all their bits. Thus $`I_m/m\to\log8`$ and $`g_1=0`$ despite exact uniformity. These labels are excluded as a successful sign-drift example by the additive-count argument. The entropy estimate does not exclude unrelated dense components.

## The information in the probabilities after deleting one triple

Here is an unrestricted necessary condition that concerns the **resulting law**, independently of a mixture representation. For any fixed bin width $`b\gt 0`$, let

```math
B_i(x)=\left\lfloor b^{-1}\log Q_{-i}(x_{-i})\right\rfloor,\qquad B=(B_1,\ldots,B_r)
```

using a separate symbol for zero, where $`Q_{-i}`$ is the marginal deleting triple $i$. For arbitrary $Q$ with fixed positive overlap and $`\eta\to0`$,

```math
H_P(B)=\Omega(r).
```

More strongly, a message from which one can estimate all the bins with mean coordinate error tending to zero under $P$ must have linear entropy. In fact the $r$ exterior laws may be unrelated as long as their mean overlap with the corresponding $`P_{-i}`$ is bounded below by $`a_0`$. A common $Q$ suffices by marginalization.

### A bounded test

Write $`w_i=\exp(b B_i)`$ with zero for the special symbol, so $`\sum_{x_{-i}}w_i\le1`$ and average overlap with $`P_{-i}`$ is at least $`\alpha=e^{-b}a_0`$. Set $`L=\log(1/s)`$. For a large fixed $D$ define

```math
\phi'(h)=\min(1,\max(0,1+h/D)),\qquad \phi(h)=\int_{-\infty}^h\phi'(v)\,dv,\qquad f(h)=e^{-h}\phi(h).
```

The function $f$ is bounded and Lipschitz, vanishing below $`-D`$ and equal to $`e^{-h}(h+D/2)`$ above zero. At a word define $`h=\log(P(x)/w_i)`$ and use test value zero wherever $`w_i=0`$.

Take a random reveal order and average over the last $`n=\lfloor pr/3\rfloor`$ positions. At the step for $i$, let $Z$ denote the order, position and previous words. Write $`u(t)=P(X_i=t\mid Z)`$, $`\pi(t)=(-1)^{|t|}`$ and $`\tau`$ for the predicted sign given $Z$. As before, prediction error is at most $`2\eta`$ in this average, and $`u(t)\ge s`$. Put $`\rho=\sum_t u(t)\pi(t)`$. If a sublinear-entropy message recovers the bins up to vanishing mean error, append the log of $`P(x)`$ rounded to precision $`1/r`$. Its range has size $`O(r^2)`$ by the floor. The mean conditional mutual information of this augmented message with the tested block given $Z$ is at most its entropy divided by $n$, hence vanishes. For any fixed bounded Lipschitz test $g$ (zero on a missing bin), and any multiplier $`a(Z)`$ bounded in absolute value by one, we get

```math
\mathbb E\, a(Z)(\pi(X_i)-\rho)g(h)=o(1).
```

Indeed the test $`g(h)`$ can be estimated from the message with vanishing mean absolute error. Under conditional independence the estimated expression averages to zero. Pinsker and Jensen give the claim.

### Removing the centering term

It is important to remove $`\rho`$ before applying the contrast inequality. At a positive-weight exterior put $`h_t=\log(P(t,x_{-i})/w_i)`$, whose range over $t$ is at most $L$. For an arbitrarily large fixed $M$, let $`\chi`$ be one above $`-D`$, zero below $`-D-M`$, and linear between. Apply the centered estimate with $`g(h)=e^{-h}\chi(h)`$ and $`a(Z)=\mathrm{sign}(\rho)`$. In the term with $`\pi(X_i)`$, the expectation at fixed order and position is

```math
\sum_{x_{-i}}w_i\,\mathrm{sign}(\rho)\sum_t\pi(t)\chi(h_t).
```

Only positive weights enter. The pins omit $i$, so $`\rho`$ is fixed on a row. The absolute value is at most $`8L/M`$ by subtracting a common value of $`\chi`$. Hence $`\mathbb E|\rho| e^{-h}\chi(h)\le8L/M+o(1)`$. For each fixed $`R\gt 0`$ we have $`0\le\phi(h)\le(R+D)\chi(h)`$ for $`h\le R`$. The contribution of $`h\gt R`$ to $`\mathbb E|\rho| f(h)`$ is at most $`\sup_{v\gt R}f(v)`$. Taking limits in order $`r\to\infty`$, $`M\to\infty`$, $`R\to\infty`$ shows $`\mathbb E|\rho| f(h)=o(1)`$. Now apply the centered test with $`g=f`$ and $`a(Z)=\tau`$ to conclude

```math
\mathbb E\,\tau\pi(X_i) f(h)=o(1).
```

### The signed lower bound

Again reweighting cancels the density $P$ and leaves weights $`w_i`$. On a row with correct sign prediction, Taylor's theorem with $`1/D`$-Lipschitz derivative gives

```math
\tau\sum_t\pi(t)\phi(h_t)\ge d\,\phi'(h_{000})-4L^2/D.
```

The constant term cancels, and the log of the exterior weight also cancels. For rows with $`P_{-i}\ge(\alpha/2)w_i`$ we have $`h_{000}\ge\log(s\alpha/2)`$, so $`\phi'(h_{000})\ge1/2`$ for sufficiently large $D$. These rows carry mean weight at least $`\alpha/2`$ because the complementary rows account for at most $`\alpha/2`$ of the mean overlap. Among them the wrong signs have mean weight at most $`4\eta/\alpha`$. The absolute contribution of **all** wrong signs to the original expectation is at most $`2\eta\sup f`$. Thus for fixed sufficiently large $D$ the lower limit of the signed expectation is at least $`d\alpha/4-4L^2/D\gt 0`$, a contradiction. As usual the absence of even a subsequence with entropy $`o(r)`$ gives the stated linear bound.

### A single component can pass this necessary test

For comparison, let $`P=Q`$ be a product with each first bit of probability $`2/3`$ of being one, the other bits fair. This example lacks the contrast. If $m$ counts the first bits equal to one, the log marginal deleting $i$ is a common constant plus $`(m-X_{i1})\log2`$. Conditional on $m$, the bins reveal all first bits whenever the two possible values fall in different bins. This happens at a positive fraction of counts in the central band $`|m-2r/3|\le\sqrt r`$. Indeed every run of $`\lceil b/\log2\rceil+1`$ consecutive counts there has a bin crossing, and successive binomial masses there have ratios tending uniformly to one by their explicit formula. The band has positive mass by Chebyshev. On those counts the conditional entropy is $`\log\binom{r}{m}=\Omega(r)`$ by the product formula for the binomial coefficient. Thus linear information in the bins can occur for every fixed width even with one component. A general count bound still needs to exploit the contrast beyond this necessary test.

## Partial verification

[Nayak, Theorem 2.3](https://arxiv.org/pdf/quant-ph/9904093#page=2) gives the entropy bound for random access encodings of bits. The observation here estimates a conditional log odds rather than directly decoding each bit. The one-bit change and the atom floor give the necessary dependence test. [Lean](i20-depend-sign.lean) checks summation of the injected flip bound, the resulting algebraic gap, the final telescoping inequality, the low-ratio inequality, the profile comparison and summation of the eight Taylor bounds. Pinned Lean 4.19.0 reports standard axioms only at trust zero. [Exact checks](i20-depend-sign.py) test 24,576 bit comparisons across fixed and changing orientations with intentional reconstruction errors and all masks on the other third bits. In the script log odds are in bits and the positive test is a rational power of the conditional floor. A second test checks 512 modular count shifts including 406 proposal-null destinations and 584 threshold crossings. Additional exact tests check 462 sampling variances and 8,792 low-ratio comparisons, with 394 null sections and 1,696 above-threshold cases. The smoothing test covers 6,912 exact rows including the endpoint transitions. The projection to sections, information argument, TV estimate, measure transport, statistical estimation bounds and centering argument are handwritten.

Run from the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.

```sh
python3.13 -B metrics/information-dec20/i20-depend-sign.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20/i20-depend-sign.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
