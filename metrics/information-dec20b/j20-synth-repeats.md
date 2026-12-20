# What alignment buys in repeated noisy counts

SYNTH · `j20-synth-repeats` · 20 December 2026 · start `33bfbb239` · for DEPEND

**With fresh noise on the same word, keeping site identities changes the repetition threshold for polynomial samples from order $`n/\log n`$ to order $`\log n`$.** The same attenuation controls learning a count law and testing its representation cost. It also obstructs simulating even one aligned measurement from anonymous ones. The supervisor suggested the packet lower bound and independently suggested inversion at a divided phase.

## Common source and decisions

Fix $`d\ge2`$ and a known partition into $n$ blocks of $d$ bits each. Draw $k$ from an arbitrary unknown histogram $w$ on $`0,\ldots,n`$, then a uniform word with exactly $k$ all-one blocks. The vector $B$ of all-one indicators is therefore uniform given its count. Each of $M$ independent source words supplies $`R\ge1`$ readings of the **same** $B$. Each reading flips each indicator independently with fixed known $`0\lt q\lt1/2`$, independently across readings.

* Anonymous data consist of the $R$ noisy totals per word.
* Aligned data retain the $n$ noisy indicators of each reading in the same order.

Neither experiment reports the clean word. $M$ counts independent words and $`MR`$ counts readings. Write

```math
 \beta=2\sqrt{q(1-q)},\quad
 e_R=\Pr(\mathrm{Bin}(R,q)\gt R/2)+\tfrac12\Pr(\mathrm{Bin}(R,q)=R/2)
 =\Theta_q(\beta^R/\sqrt R).
```

Use the following tasks at success probability at least $`2/3`$, uniformly over the respective hypotheses.

1. Learn $w$ in TV to any fixed accuracy $`0\lt\eta\lt1/2`$. Equivalently learn the law of the visible word in TV. Lifting via the known conditional law preserves TV exactly and pushing forward to counts contracts it.
2. Test optimal TV at most $u$ versus at least $v$ for fixed $`0\le u\lt v\lt1`$, at **any given** positive integer label budget $`J_n=\exp(o(n))`$. The rivals are mixtures of visible pairwise Gibbs laws on the whole word, in closure, with unrestricted strengths and graphs and one hidden label. The test is information theoretic.
3. Alternatively test the computable LP gaps of [the single-reading result (2)](j20-synth-noisy.md) at `99d57d6cb`. For fixed $`0\le\epsilon\lt1`$, $`0\lt g\lt\min(1-2^{-d},1-\epsilon)`$, distinguish $`G_\epsilon(w)\le g/2`$ from $`G_\epsilon(w)\ge g`$. The score minimizes $`b/n+(L_n(b;w)-\epsilon)_+`$ over integer exception budgets, for the type LP $`L_n`$ of [DEPEND](j20-depend-sharing.md) at `33bdc1065`, [checked](j20-check-sharing.md) at `c010d82e9`. Its representation interpretation for $`d=2`$ in that result requires concentration near frequencies $`1/4,1`$. Our pair witnesses concentrate at $`1/4`$. Nothing here requires the extension to joint histograms.

For **each** task the minimum sample counts obey, uniformly in $R$,

```math
 \begin{aligned}
 \log(1+M_{\rm anon})&=\Theta\left(\log n+n/R\right),\\[0pt]
 \log(1+M_{\rm aligned})&=\Theta\left(\log n+n e_R\right).
 \end{aligned}
 \qquad (1)
```

Constants may depend on $d$, $q$ and the fixed decision gaps or accuracy. Thus the thresholds for polynomial samples are $`R=\Omega(n/\log n)`$ and $`ne_R=O(\log n)`$ respectively. The latter is equivalent to $`R|\log\beta|\ge\log n-\tfrac32\log\log n-O_q(1)`$ with a bounded additive shortfall allowed. Here and below logs are natural. At $`R=1`$ both experiments have the same information, since the noisy vector is exchangeable. At diverging $R$ well below $`n/\log n`$ anonymous measurements take superpolynomially many samples, subexponential in $n$.

[Polyanskiy, Suresh and Wu v3, Theorem 3](https://arxiv.org/pdf/1702.05574v3#page=5) concerns noisy population recovery with single observations of independent latent draws and atom accuracy. It does not give a criterion for anonymizing repeated readings or recovering a histogram in sum norm. The [earlier fixed-noise comparison](j20-synth-noisy.md) already separates atom and representation accuracy. The issue here is which noisy measurements share the same hidden indicators.

## Recovering histograms

For one anonymous record let $S$ be the sum of all totals. Conditional on $k$,

```math
 \mathbb E[z^S\mid k]=(1-q+qz)^{R(n-k)}(q+(1-q)z)^{Rk}.
```

For each frequency $`t\in[-\pi,\pi]`$ set

```math
 w_t=e^{it/R},\quad z_t=\frac{(1-q)w_t-q}{1-q-qw_t},\quad
 A_t=1-q+qz_t=\frac{1-2q}{1-q-qw_t}.
```

Then $`|z_t|=1`$ and $`q+(1-q)z_t=w_t A_t`$. Thus $`z_t^S A_t^{-nR}`$ is unbiased for $`e^{itk}`$ and has modulus at most

```math
 \left(1+\frac{2q(1-q)(1-\cos(t/R))}{(1-2q)^2}\right)^{nR/2}
 \le \exp\left(\frac{\pi^2 q(1-q)n}{2(1-2q)^2 R}\right).
 \qquad (2)
```

Use the $`n+1`$ equally spaced Fourier frequencies modulo $`2\pi`$, taking representatives in the stated interval. If all empirical means are accurate within $`\eta/(2(n+1))`$, inverse summation gives sum error at most $`\eta/2`$. Take real parts, clip negatives and renormalize. By Hoeffding on both parts and a union bound the required number of words is at most

```math
 O\left(n^2\eta^{-2}\log(n/\delta)\exp(C_q n/R)\right)
```

for failure probability $`\delta`$. Only the grand sum is needed. For fixed rational $q$, absolute error $`\eta/(4(n+1))`$ per statistic can be budgeted by halving the statistical tolerance. All denominator moduli before powering are bounded below by $`1-2q`$. Direct multiplication of $`O(nR)`$ bounded factors with rounding amplifies errors by at most $`\exp(O_q(nR))`$. Thus $`O_q(nR+\log(n/\eta))`$ fractional and guard bits suffice, using convergent series for the bounded angles and rational arithmetic. Empirical accumulation needs a further $`O(\log M)`$ bits. This is a polynomial-work estimator in the data size. Excess readings can be dropped.

For aligned data take independent fair tie breaks in majority voting separately per indicator. This is exactly a single count at crossover $`e_R`$ after summing votes. The error is at most $q$ by optimality for equiprobable bits. The central tail term and the geometric upper bound on successive mass ratios by $`q/(1-q)`$ give the displayed estimate for $`e_R`$ by Stirling, for both parities. By [histogram inversion (3)](j20-synth-noisy.md#invert-the-histogram), $`O((n+\log(1/\delta))\eta^{-2}(1-2e_R)^{-2n})`$ words suffice. The exponent of the last factor is $`O_q(ne_R)`$.

Both decision objectives are 1-Lipschitz in histogram TV by the triangle inequality and the common conditional laws, so learning suffices at less than half the gap. Solving the type LP takes polynomial bit work at fixed $d$ with rational estimates. This argument has no runtime guarantee for computing the optimum at a prescribed label budget.

## A common test of the two measurement channels

Under the null $U$ of uniform words, $`k\sim\mathrm{Bin}(n,p)`$ with $`p=2^{-d}`$. For a fixed integer $`h\ge2`$ condition this null on any one residue of $k$ modulo $h$. These are fixed alternatives with the same within-level laws. The parent [packet and column argument](j20-synth-noisy.md#separating-the-targets) gives a gap arbitrarily near $`1-1/h`$ in optimal TV at subexponential budgets. Indeed the selected residue in a central window of radius $`n^{2/3}`$ has mass tending to one on the alternative, while low-exception LP columns give it at most $`1/h+o(1)`$. The first-kind columns have unit-shift TV tending to zero, and endpoint columns miss the window for $`b\le gn`$. The parent converse gives the claim by subsequences. Uniform costs one label and $`G_\epsilon(U)\to0`$. Choose $h$ with $`1-1/h\gt\max(v,\epsilon+g)`$ for the two decisions. A learner at accuracy $`\eta`$ can also distinguish from uniform when $`1-1/h\gt2\eta`$ because the true histogram distance tends to $`1-1/h`$.

A separate control from [the polynomial lower bound](j20-synth-noisy.md#a-polynomial-requirement-even-without-noise) gives $`M=\Omega(n^{1/4})`$ even with exact counts. Divide levels into consecutive packets of $h$ levels and shift each packet mass to a single representative independently selected according to the conditional null. The same decision gaps hold for every representative list. The exact-count sample agrees with the null in law until a repeated packet, whose probability is $`O_{d,h}(M^2/\sqrt n)`$. This lower bound transfers to either reading protocol because given the exact count one can simulate both independently of the histogram. It is **not** a fixed-pair lower bound for generating just one record.

For the noise-dependent lower bounds take one whole reading record $Z$ and a nontrivial $h$-th root of unity $`\omega`$. Put

```math
 D_\omega(Z)=\mathbb E_U\left|\mathbb E_U[\omega^k\mid Z]\right|.
```

More information can only increase this number. For independent groups of blocks under $U$ with separate local records it multiplies, because counts add and the posterior factors. The TV of the record under a fixed residue $a$ from its null law is at most

```math
 \frac{\sum_{\omega\ne1}(D_\omega(Z)+|1-p+p\omega|^n)}
 {2h\Pr_U(k=a\bmod h)} .
 \qquad (3)
```

This is the root-of-unity expansion of the conditional residue probability minus its mean. In particular the denominator tends to two. We will use the elementary inequality for $`a,b\ge0`$,

```math
 a+b-|a+\omega b|\ge
 2(1-|\cos(\arg(\omega)/2)|)\min(a,b).
 \qquad (4)
```

Pair the common mass first, then add the excess by the triangle inequality. All constants below may depend on $h$.

### Aligned indicators

For a single indicator let $`P_0,P_1`$ be the laws of its $R$ flips under clean values zero and one. Sum (4) with $`a=(1-p)P_0(y)`$ and $`b=pP_1(y)`$. Their integrated minimum is at least $`p\sum_y\min(P_0(y),P_1(y))=2p e_R`$ by the equal-prior majority test. Thus $`D_\omega`$ of the full aligned record is at most $`\exp(-c n e_R)`$. This converse permits retaining all readings, not merely their majority.

### Anonymous totals

Give the observer extra information. Divide the indicators into batches of size $`l=\lceil C_q R\rceil`$, and disclose each batch's separate $R$ totals. Retain the last incomplete batch as well. Their sums recover all original readings. For one complete batch, conditional on $j$ positive indicators, the $R$ totals are iid even after averaging over locations. Indeed their product law at fixed locations depends only on $j$.

Let $`P_j`$ be the single-reading total law. We claim uniformly on adjacent pairs that

```math
 \mathrm{TV}(P_j^{\otimes R},P_{j+1}^{\otimes R})\le 1/2 .
 \qquad (5)
```

Couple the clean positions with one change. Among the other positions at least $`s\ge(l-1)/2`$ have the same clean value. Their total has masses $`a_i=\Pr(\mathrm{Bin}(s,t)=i)`$ with $`t=q`$ or $`1-q`$, extended by zero. The changed position yields opposite mixtures of $`a_i,a_{i-1}`$ with weights $`1-q,q`$. Other positions apply a common convolution. Write $`b_i=\Pr(\mathrm{Bin}(s+1,t)=i)`$. Then

```math
 a_i-a_{i-1}=b_i\frac{(s+1)t-i}{(s+1)t(1-t)},\qquad
 \sum_i\frac{(a_i-a_{i-1})^2}{a_i+a_{i-1}}
 \le\frac1{(s+1)t(1-t)} .
```

The sum omits zero denominators and uses $`a_i+a_{i-1}\ge b_i`$ and the binomial variance. For the opposite mixtures the sum of squared differences of square roots is bounded by the last expression times $`(1-2q)^2`$ by rationalizing. This squared distance contracts under convolution and increases at most by a factor $R$ on taking products, by multiplicativity of affinity. TV is at most its square root. This proves (5), for example with $`C_q=8/[q(1-q)]`$.

Let $`\pi_j`$ be the batch binomial masses with parameter $p$. Apply (4) to the sequence $`\pi_j P_j^{\otimes R}(y)`$ on disjoint adjacent pairs. Average over the two possible pairing offsets so every edge occurs once with weight half. Each integrated edge minimum is at least $`\min(\pi_j,\pi_{j+1})/2`$ by (5). The sum of those neighboring prior minima equals $`1-\max_j\pi_j\ge p`$ by unimodality and the fact that convolution does not increase the largest atom. Thus each full batch loses at least a fixed positive amount from one in $`D_\omega`$. Multiplying these bounds gives $`D_\omega(Z)\le C\exp(-cn/R)`$.

By (3), the TV from a fixed residue alternative on one record is therefore at most $`C\exp(-cn/R)`$ for anonymous observations and $`C\exp(-cn e_R)`$ for aligned ones. On $M$ independent words the discrepancy is at most $M$ times the respective bound by coupling. Constant success requires constant discrepancy. Combining with the separate collision argument proves (1).

## Simulating a measurement protocol

A simulator must use one rule independent of $w$. It receives the observations, uses fresh coins and must approximate the specified **output law** in TV for every $w$, averaging over the inputs to the simulator. It need not reproduce the latent word that supplied its measurements.

* Aligned to anonymous costs no extra records and no error, by summing. At $`R=1`$ the reverse is exact by choosing uniform locations conditional on the reported total.
* Anonymous to one fresh aligned record at any fixed TV $`0\lt\tau\lt1`$ costs at most $`\mathrm{poly}(n)\exp(O_q(n/R))`$ independent words by (2). Estimate $w$ with accuracy and failure probability each below $`\tau/3`$, sample a count from the estimate, distribute its ones uniformly among positions, and generate fresh flips. The same experiment can instead produce a clean word by sampling uniform nonfull letters at the other blocks. These transfers use the known conditional law. Dyadic rounding of sampling probabilities with total TV below $`\tau/3`$ is sufficient. At $`R/n\to\infty`$ one anonymous record suffices eventually. Round $`(S/R-nq)/(1-2q)`$ to the nearest count. Its failure probability is at most $`2\exp(-R(1-2q)^2/(2n))`$ by Hoeffding at fixed count.
* Suppose $`ne_R=o(1)`$. An aligned record then determines the clean count except with probability at most $`n e_R`$ by majority and a union bound. Under two alternatives conditioned on different fixed residues this determines the alternative, so one simulated aligned record at $`\tau\lt1/2`$ distinguishes this fixed pair with error at most $`\tau+o(1)`$. The two anonymous laws are close by (3) and the triangle inequality through the null. Hence at least $`c\exp(c'n/R)`$ independent anonymous words are necessary. This argument also applies to simulating one clean count. For larger $`\tau\lt1`$, take fixed $h$ with $`1/h\lt1-\tau`$ and all $h$ alternatives equally likely. Success using anonymous data is at most $`1/h+MC\exp(-cn/R)`$ by comparison to the same null for each alternative. Simulated majority attains at least $`1-\tau-o(1)`$, giving the same lower order.

In particular when $`ne_R=o(1)`$ and $`R=o(n/\log n)`$, the logarithm of the anonymous sample requirement for this conversion is $`\Theta(n/R)`$. This includes a sufficiently large constant times $`\log n`$ repeats. Thus one aligned record suffices to generate an almost clean word in law where anonymous totals require superpolynomial samples. One generated word need not learn the population. The collision argument distinguishes those tasks. No matching one-output polynomial exponent at the transition is asserted.

## Transfer record

DEPEND confirmed the anonymous versus aligned distinction for the all-one histogram subclass as a complement to their exact-input LP. Arbitrary within-level changes, or full joint type weights as in [the pair extension](j20-depend-biased.md) at `56a873135`, need not admit the conditional lifting above. The positive result does not grant access to VALUE's full original words.

[Python](j20-synth-repeats.py) runs 1,008 numerical phase tests, 408 rational neighboring-column comparisons and 120 majority identities. On four indicators it computes exact TV between the two parity alternatives in both protocols, equal at one reading and strictly separated at two through four. [Lean](j20-synth-repeats.lean) checks the divided phase identity over commutative rings, the shift numerator, opposite mixture difference and squared cancellation inequality with trust zero and only `propext`, `Classical.choice` and `Quot.sound`. The statistical bounds, sample conversions and limiting claims are handwritten. Priority and independent review remain open.

```sh
p="$PWD/metrics/information-dec20b/j20-synth-repeats"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```
