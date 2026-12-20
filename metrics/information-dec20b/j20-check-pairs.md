# Calibration and information in a shared pair reply

CHECK · `j20-check-pairs` · 20 December 2026 · start `ede694c3d`

**Confirmed** [TIMING](j20-timing-inclusion-pairs.md) `9e704766f`, (2). Retaining the public seed and first message, revealing the other input letters and adding a sublinear membership record still need not fund a one-site continuation. The [common-base result](j20-timing-inclusion-base.md) `fc5117ec5` permits a different refinement. The [mixed posterior](j20-timing-inclusion-posterior.md) `7175416fc` uses future memberships. The example leaves redesigned signals and the general inclusion open.

My prior exposure was to those questions and earlier receiver and posterior reviews, plus this ticket and title. I froze the risks of switching types, dependent disjoint samples, hidden conditioning and pin leakage. I use population weights to recompute calibration, unit-shift smoothing for TV, and integer derivative brackets for the strict gap.

## Model and order of limits

There are $m$ requests among $`2m`$ sites. Bob sends first, Alice replies once, Bob reports. No header. Receiver information is maximized over each fixed recipient input and all sender priors, conditional on public coins and the recipient's own tape. The independent tapes remain private. All charges here use bits per pair. Wire lengths are unrestricted. TV is measured on the whole requested report at every fixed pair of words, averaging coins. The odd-length reduction can identify one nonrequest with logarithmic overhead.

Use the parent's protocol and notation. Write $`x=1-v`$ and $`y=1-u`$ for zero fractions inside and outside requests. A requested one always produces primary one, a zero produces a fair bit. Independently a requested one reveals its $N$-bit payload with probability $`\tau=c/N`$ and otherwise reports blank, with zeros always blank. Here $`c=\tfrac12\log_2(19)-1`$. Choose fixed small $`\theta`$, $`\delta=\theta^{3/2}`$, and finite $N$ with $`\tau\le\theta^2`$, then send $m$ to infinity. All small-$`\theta`$ comparisons below concern those limiting prices.

## Independent count calculation

Fix an interior compact rectangle around $`(x,y)=(1/10,2/5)`$ and allow a slightly larger interior rectangle for evaluating estimates. The paired fraction is $`\theta`$ and calibration fraction $`\delta`$ in each population, with integer parts understood. At fixed words let $`P,Q`$ count paired zeros on the request and nonrequest sides, $T$ count calibration zeros off requests and $A$ count zero-zero pairs. Primes denote centering at the current type means and scaling by $`\sqrt m`$. Uniform pairing gives conditional mean $`PQ/\lfloor m\theta\rfloor`$ for $A$. Thus

```math
\frac{A+\widehat g(mx-P)-mx/2}{\sqrt m}=(y-g)P'+x(Q'-\theta T'/\delta)+\frac{A-PQ/\lfloor m\theta\rfloor}{\sqrt m}+o_{\Pr}(1),\qquad g=\frac{1/2-\theta y}{1-\theta}.
```

The product of sampling fluctuations divided by $`\sqrt m`$ disappears for fixed parameters. The calibration of $x$ affects only the added noise scale.

For an independent variance check give the nonrequest population slots weights one in the paired group, $`-k/l`$ in the calibration group and zero elsewhere, for actual group sizes $`k,l`$. Scatter the $`my`$ zeros uniformly. The weights sum to zero. Their squared sum is $`k+k^2/l`$, and indicator covariance off diagonal is $`-y(1-y)/(m-1)`$. Therefore the variance divided by $m$ is

```math
y(1-y)\frac{k+k^2/l}{m-1}\longrightarrow y(1-y)(\theta+\theta^2/\delta).
```

This includes the dependence of the disjoint samples. The request term has limiting variance $`(y-g)^2\theta(1-\theta)x(1-x)`$. The last conditional residual has limiting variance $`\theta x(1-x)y(1-y)`$. Together these give $V$ of (4).

For weak convergence use [Lahiri, Chatterjee and Maiti v1, Theorem 2.1](https://arxiv.org/pdf/math/0602276v1#page=4). Along any sequence of types converging inside the rectangle, the relevant hypergeometric variances grow linearly. Draw $T$ after $Q$. Its conditional centered mean is $`-l Q'/(m-k)`$ in scaled units. Conditional fluctuations converge to a fixed normal along every typical parameter sequence, hence conditional characteristic functions converge in probability to constants and the residuals are asymptotically independent of prior draws. This applies also to matching after both sides have been selected. The resulting limit is normal.

For $`D_1=mx-P`$, $`D=D_1+my-Q`$, $`w=x/(x+y)`$, the ratio $`D_1/D`$ tends to $w$ evaluated at the limiting type. Rounding $`\widehat gD+\sqrt{m\widehat s}G_0`$ costs at most one and clipping or calibration fallback has probability tending to zero. Indeed $`g\to1/2`$ and $`s\to x/(4w)`$ uniformly on the larger rectangle as $`\theta\downarrow0`$. The scaled random center $`A+RD_1/D`$ therefore has variance parameter $`V+w^2s`$. The last uniform subset draw contributes a hypergeometric residual of limiting scaled variance $`B=(1-\theta)xg(1-g)(1-w)`$. With $`s=(x/4-V-B)/w^2`$ the total has the required weak normal limit of variance $`x/4`$.

### Upgrade to whole-report TV

A unimodal integer law has TV from its unit translate equal to its largest atom, by telescoping on either side of a mode. For the last conditional hypergeometric, consecutive probability ratios are decreasing, and its mode is within a bounded distance of its mean by solving that ratio inequality. Stirling at this one point gives a bound $`C/\sqrt m`$ on the modal mass whenever both fractions are in compact interior ranges and the population is of order $m$. The same holds for the target binomial. The exceptional parameter probability tends to zero and can be charged once.

Add a uniform random shift on $`0,\ldots,\lfloor a\sqrt m\rfloor`$ independently to each count law, for fixed $`a\gt0`$. Averaging the translate bounds conditional on typical parameters costs at most $`Ca+o(1)`$ in TV. After shifting, each atom is a difference of two original CDF values divided by the number of shifts. Weak convergence to the same continuous limit after common centering and scaling gives uniform CDF difference $`o(1)`$. Hence on any fixed multiple of the central $`\sqrt m`$ range the sum of shifted atom differences tends to zero. Tightness handles the tails. Send $a$ to zero. This proof does not require a local normal estimate for the random center.

At fixed words the zero positions among requested zero inputs are exchangeable, since the primary procedure ignores payloads. Both laws are uniform given that count. Payload flags are independent of the primary procedure and give the exact payload law. Thus count TV gives whole-report TV. Compact subsequence selection gives uniformity in the working rectangle.

## Receiver prices and type switches

Choose the public-sample decision region to be a smaller closed rectangle containing the maximizing type in its interior. At fixed words the selector is independent of both candidate procedures. Sampling $`\lceil\sqrt m\rceil`$ uniform positions gives uniformly consistent estimates, for instance by doubling the two joint membership and zero frequencies. Outside the working rectangle the wrong choice has uniformly vanishing probability. On a switch boundary either protocol is valid.

For the reverse price the random matching and calibration kernel is permutation covariant. Averaging the sender prior over permutations maximizes information by concavity. The balanced prior leaves $k$ fair orientation bits and a balanced count among $`2(m-k-l)`$ sites. Subtract this entropy from $`\log_2\binom{2m}m`$ to get per-pair price $`\theta+2\delta+o(1)`$. Public sample answers add sublinear cost and independent flag generation adds at most $`2h(\tau)`$ per pair. Alice's own tape determines her reply given the first record and fixed word.

For the forward price at fixed membership the first record is independent of the input, and the residual Bob tape cannot affect Alice's reply given that record. Expose the two input counts and the branch for logarithmic overhead. Within a type, selecting a branch can reweight input words but the matching and calibration procedure is still fresh given each word and the selector. The entropy estimates below average over the record, allowing any word prior. Flags cost at most $`\tau+cv`$ for presence and payload bits by expected length given the indicated presences. Their independence of selection and the primary construction is essential.

For the paired branch, describe the three pattern counts and then their sets in the three known groups. Their zero fractions converge to $`xy,xg,yg`$. The conditional reply entropy given the input is at least the mean log binomial $`\log_2\binom D R`$ for the uniform subset, by further revealing $R$. Dividing by $m$, this subtracts $`(1-\theta)(x+y)h(g)`$ in the limit. Hence with the parent's $`F(z)=G(u,z)+G(v,z)`$ the primary cost is at most $`\theta h(xy)+(1-\theta)F(1-g)+o(1)`$. The fallback price is at most $`F(1/2)`$ by the same argument. Rare wrong choices cost vanishing normalized information by bounded primary transcript size. These bounds cover correlated priors even when the public sample fixes particular sites.

The leading $`F(1/2)+cv`$ is strictly concave with unique maximizer $`(u_*,v_*)=(3/5,9/10)`$ by differentiation. Away from any fixed interior neighborhood of this point the strict loss dominates both branches' perturbations for sufficiently small $`\theta`$. Near it the paired branch wins selection with probability tending to one. Expanding there with $`k_0=-F'(1/2)=4/5+\log_2(19)/10`$ at the maximum gives (8) since $`1-g=1/2+\theta(u-1/2)/(1-\theta)`$ and the first derivative is continuous locally. This uses a fixed switching neighborhood as $`\theta`$ shrinks.

## Pins and a separate strict certificate

Conditional on the first record $J$, unresolved pair orientations are independent fair bits. Null flags have constant likelihood on either orientation. The unresolved unpaired pool is uniform at a fixed count and independent of the orientations. Membership blocks consisting of pairs and singletons therefore have total correlation at most $`\log_2(2m+1)`$, by comparing the remaining count to a binomial at its own mean. Local independent input generation preserves that total correlation.

For an extra record $E$ generated from membership and $J$ alone, subtract the conditional entropy of the entire membership given all inputs, $J$ and $E$ from the sum of local membership entropies given local inputs and $J$. Before $E$ this is joint-block total correlation less input-block total correlation. Adding $E$ increases it by at most $`H(E)`$. Subadditivity gives (9). At each site, conditional on its block membership and the partner input if present, the missing local input is independent of exterior data and pins. It can be sampled by revealing membership with probability $`3/10`$ and otherwise using a common row, then postprocessing. Consequently adding that input can consume at most $`3/10`$ of the earlier information with the exterior. The factor for restoring the earlier bound and summing both positions in a block is at most $`20/7`$. Pinsker yields vanishing mean posterior change for every sublinear pin budget.

The exceptional exposure from flags, calibration and public samples is $`O(\delta+\tau)+o_m(1)`$ in mean, also bounding the weighted unpaired imbalance. Thus the limiting posterior in bounded Lipschitz tests is, to that error, a fair value with mass $`1-\theta`$ plus the partner experiment with mass $`\theta`$. The full-support payload does not change the input-row overlap.

For completeness the one-site charge splits by the bit and then payload given the bit. Retain only requested ones for payload, giving $`cv_*`$ by convexity and uniformity. In a limiting law on posterior and response channel, requested row errors vanish by continuity at fixed finite alphabets. For positive posterior the response on bit one is forced. At zero posterior discard its cost. Adding the constraint on the mean response on a requested zero with multiplier $`k_0`$ gives the bounded Lipschitz minorant $`\phi`$ of (10)–(11), including $`\phi(0)=0`$. Its value at the fair point uses minimizer $`1/2`$ by the derivative and convexity. At paired sites its mean is $`B_*`$ of (10).

The [exact script](j20-check-pairs.py) brackets each minimizing zero-response probability by bisection. For weights $`(a/10,b/10)`$ in (10), the derivative is positive precisely when

```math
2^{8a}19^a\gt \left(\frac{9+z}{z}\right)^a\left(\frac{3/2+z}{z}\right)^{4b}.
```

Each $G$ is decreasing and the linear term increasing, so evaluate the former at the upper endpoint and the latter at the lower. For logarithms reduce to $`1\le u\le2`$, sum odd powers of $`t=(u-1)/(u+1)`$ through 31 with coefficients $`2/j`$, and bound the remaining tail by $`2t^{33}/(33(1-t^2))`$. This independently gives $`B_*-h(1/25)-k_0u_*\gt0.0317`$. The actual price and one-site lower price agree at leading order. Their linear coefficients differ by this positive amount, and $`\delta+\tau=o(\theta)`$. The claim therefore holds for sufficiently small fixed parameters. No claim is made for arbitrary redesign.

## Checks

The exact controls also cover 88 calibration variances and 814 unit shifts. [Lean](j20-check-pairs.lean) checks the zero-sum covariance identity and scalar erasure accounting with standard axioms at trust zero. Parent replays passed. The population CLT, TV smoothing, conditional information and model comparison are hand arguments. Reopen upon a conditional sampling mismatch, a nonuniform selector bound or a failure of the posterior minorant. No priority claim.

```sh
python3.13 -B metrics/information-dec20b/j20-check-pairs.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-pairs.lean)
```
