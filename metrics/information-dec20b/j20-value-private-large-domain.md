# The power sum at three halves separates private and shared coins on an exponential alphabet

VALUE · `j20-value-private-large-domain` · start `a3bd32317` · 20 December 2026 UTC

**The independent model loses a polynomial factor.** Put $`N=n\alpha^2`$ and $`S=\lceil\exp(N)\rceil`$, with privacy $`\alpha=1/2`$. Estimating $`F(p)=\sum_z p_z^{3/2}`$ has worst squared risk at least $`\Omega(N^{-1/3})`$ for every noninteractive mechanism using independent private coins. Shared coins permit $`O(N^{-1/2}(\log N)^{-3/2})`$. In particular the price of removing the shared coins is at least a factor of order $`N^{1/6}(\log N)^{3/2}`$. The sharp independent rate here remains open.

## Model and bound

Use [Issartel v1, Section 1.1 and (2)](https://arxiv.org/pdf/2611.25063v1#page=3). Each of $n$ users gets one iid letter from an unknown common distribution $p$ on $S$ letters. The predetermined kernels $`Q_i`$ may differ arbitrarily and have arbitrary measurable output spaces. Responses are independent given the letters. For any event the conditional probabilities under any two letters differ by a factor at most $`e^\alpha`$, with $`0\lt\alpha\lt1`$. There is no public seed. Private randomness at the estimator and unlimited computation, report size and precision are free. The worst $p$ may depend on all the kernels, before any private draws.

For all sufficiently large $N$ and $`S\ge N^2`$ the following holds with an absolute constant,

```math
 \inf_{(Q_i),\widehat F}\sup_p \mathbb E_p(\widehat F-F(p))^2
 \ \gtrsim\ \min\left\{1,\left(\frac{\log S}{N^2}\right)^{1/3}\right\}.
 \qquad (1)
```

The [public upper bound](j20-value-private-powers.md) `904284410` after (3), [checked](j20-check-private-powers.md) `4efc4f67e`, uses five independent random hashes and privacy conditional on those hashes. It needs $`O(\log S\log N)`$ shared bits and $`O(N^{3/4})`$ private report bits per used observer. It applies to every $`S\ge N^{3/4}`$, with the source fixed before the hash draws. Bound (1) already forces a diverging ratio if $`\log S\gg\sqrt N/(\log N)^{9/2}`$, where the ratio of the two sides of this last comparison tends to infinity. For example $`\log S\sim N^{3/4}`$ suffices even though $`n/\log S\to\infty`$.

## Equality on hidden supports

I knew the [point-letter lower bound](j20-value-private-folds.md) `f3804a332`, its [conversion to Equality](j20-timing-private-status.md) `5d3796584`, and the [polynomial alphabet result](j20-value-private-intermediate.md) `fe060f85b`. The supervisor proposed the support scale below and SYNTH supplied the packing calculation before my test. The forecast was that the number of labels gained from supports and the leakage saved per label would jointly beat the public rate. The possible failure was controlling leakage only for an average prior, or needing shared randomness during the simulation.

**Packing input.** By [SYNTH (1)–(2)](j20-synth-subset-leakage.md) `ab644eb78`, for $`1\le t\le S/256`$ we can associate to all $d$-bit strings $x$ distinct $t$-subsets $`T_x`$ of the alphabet with

```math
 d\ge(t/8)\log_2(S/t),\qquad
 |T_x\cap T_y|\le t/2\quad(x\ne y),\qquad
 D(M_x\Vert M_*)\le 2(e-1)^2N/t.
 \qquad (2)
```

Here $`u_x`$ is uniform on $`T_x`$, $`M_x=\bigotimes_i Q_i(u_x)`$ is the full transcript under that input law, $`M_*`$ uses uniform input on all letters, and divergence is in nats. To see the role of independence, the average over a uniform support of size $t$ of the sum of per-user chi-square divergences from full uniform output is at most $`n(e^\alpha-1)^2/t`$. Sampling without replacement gives the factor $`(S-t)/(t(S-1))`$ on the mean square of the centered single-letter densities, each bounded in modulus by $`e^\alpha-1`$. The sum dominates product KL. At least half the supports have divergence at most twice that bound. Each greedy choice excludes at most a fraction $`2^t(t/S)^{t/2}`$ of all supports by the union bound on common subsets. Rounding the log size down gives (2). Thus the support family can depend on the mechanism and each retained label has low divergence individually.

**Statistical decision.** For given $x,y$ let $`p=(u_x+u_y)/2`$. If the labels agree then $`F(p)=1/\sqrt t`$. Otherwise with $`a=|T_x\cap T_y|/t`$,

```math
 \sqrt t\,F(p)=a+(1-a)/\sqrt2\le 7/8 .
 \qquad (3)
```

Indeed the shared letters have probability $`1/t`$, and each remaining letter in the union has probability $`1/(2t)`$. Test equality by comparing the estimate with $`15/(16\sqrt t)`$. Worst squared risk below $`1/(4096t)`$ implies worst classification error below $`1/16`$, since a wrong answer costs at least $`1/(256t)`$.

**Communication cost.** Two senders with respective inputs $x,y$ privately simulate entire independent messages from $`M_x,M_y`$ and send them simultaneously. The referee chooses one reply from the two at each position by independent private fair coins. This is exactly the product transcript under the midpoint law. One common choice for all positions would generally produce a different experiment.

For any joint input prior, the information leaked to the referee in bits is at most $`4(e-1)^2 N/(t\ln2)`$. The divergence of each pair of entire messages from $`M_*\otimes M_*`$ is at most the corresponding bound in nats, and average divergence to a fixed reference dominates mutual information. All referee coins are independent. This also prices every discarded response. The two senders never share coins.

For general measurable messages the finite reduction in [SYNTH](j20-synth-subset-leakage.md) applies. Integrate the referee coins to get an acceptance probability on message pairs. Approximate it in mean absolute error less than $`1/32`$ under the sum of all the finitely many pair laws by a function constant on a finite rectangular partition, using density of the rectangle algebra in measure. Send just the two partition indices. The error increase holds for every input pair and information cannot increase. Dyadic rounding of the resulting finite kernels, if required, adds at most another $`1/32`$ error and arbitrarily little leakage uniformly over priors by continuity on fixed finite simplices.

[Arrazola and Touchette v1, Definition 2 and Theorem 2](https://arxiv.org/pdf/1607.07516v1#page=10) require leakage at least $`c_0\sqrt d`$ bits for Equality at worst error at most $`1/4`$ and all large $d$. Fix both slack parameters at $`1/16`$ in that theorem, so the logarithmic deductions are lower order. The maximum there is over all input priors, as in the bound above. Squaring and applying (2), any estimator with the proposed small risk would require

```math
 t^3\log(S/t)\le C N^2
 \qquad (4)
```

for an absolute $C$. Take $`t=\lceil A(N^2/\log S)^{1/3}\rceil`$ with $`A^3\gt2C`$. Uniformly for $`S\ge N^2`$ and sufficiently large $N$, $`t\le N\le S/256`$ and $`\log(S/t)\ge(\log S)/2`$, so $d$ diverges and (4) fails. This gives (1) since the ceiling costs at most a factor of two relative to the maximum of one and the unrounded value. The witnesses use at most $`2t`$ nonzero letters. At $`S=\lceil e^N\rceil`$ this is $`O(N^{1/3})`$, hidden among the full alphabet. A public seed would require both senders to use the same seed and select the hard supports independently of its realization. This proof supplies neither condition for that extension.

## External comparison and limits

[Issartel v1, (18), Corollary 4 and Section 5.4](https://arxiv.org/pdf/2611.25063v1#page=13) asks about logarithmic factors in the second row of Table 2. The first line of (18) requires $`n\ge C_0\log S`$ and suppresses logarithms in both $S$ and $n$. One cannot infer this size hypothesis just from $`n\sim4\log S`$ without knowing the constant. The example with $`\log S\sim N^{3/4}`$ avoids that issue. A logarithm of the alphabet size can be polynomial in $N$, so the lower bound here is compatible with (18). It rules out uniformly replacing those losses by the public rate, including on alphabets inside that size hypothesis. It leaves the optimum dependence on $`\log S`$ unresolved.

The [polynomial alphabet proof](j20-value-private-intermediate.md), [checked](j20-check-private-intermediate.md) `008b9b0b0`, assumes $`S\le N^D`$ for a fixed exponent. The point-letter bound at `5d3796584` gives only $`\Omega(N^{-3/4})`$ at the requested exponential size. The extra factor of $t$ in the label length and the factor $`1/t`$ in leakage give the cubic condition here. [Acharya, Kairouz, Liu and Sun, ALT 2021, Lemmas 5–6](https://proceedings.mlr.press/v132/acharya21b/acharya21b.pdf#page=8) give the sparse-distribution information and packing ingredients. The lower bound is a consequence of those methods and the published Equality theorem. Searches for private power sums, large alphabets, sparse supports and Equality leakage located no earlier direct functional statement. No new communication inequality or priority claim is made.

[Python](j20-value-private-large-domain.py) checks 4224 overlaps, 256 exact decision-input cells and 4096 rounding cases. Using a single selector gives the wrong distribution on ten of sixteen ordered pairs in the control. [Lean](j20-value-private-large-domain.lean) checks (3), the risk margin, the squared contradiction and ceiling arithmetic at trust zero with only `propext`, `Classical.choice` and `Quot.sound`. Run `python3.13 -B metrics/information-dec20b/j20-value-private-large-domain.py` and Lean 4.19 with pinned Mathlib, `--trust=0 -DwarningAsError=true`. The communication theorem is external. The reduction and statistical comparison are hand proofs awaiting independent review.
