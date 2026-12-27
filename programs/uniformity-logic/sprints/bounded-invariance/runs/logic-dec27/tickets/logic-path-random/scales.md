# Getting the inverse call exponent

The [single walk](compiler.md) suffices for the budget question. Its largest error bound comes from inverting the disagreement function at its maximum. Information on *which* graph comparisons agree can help there. A second uniform compiler measures the bias within individual orbits.

**Claim.** For any fixed polynomial-time computable cap $`q(u)\ge2`$ let $`b=\min(q(u),\log_2 u)`$. On independent uniform path orders at $`v=k+3`$ there is a construction with at most $`q(u)`$ calls, also bounded by $`O(\log u)`$, with exact zero equivalence and

```math
\sup_{\Delta\gt0}|D/\Delta-1|=O\left(\frac{\log^2(2b)}{b}\right). \qquad (5)
```

The same proof works at $`v=k+1`$. Thus for $q$ growing up to logarithmic, [the obstruction](lower.md) and (5) give exponent one in $q$ with a gap of three logarithmic factors. The constants for (5) are very large. The proof uses only a constant gap from the earlier permutation lists, without their near-quadratic amplification or the finite comparison certificate.

## Moving within and between orbits

As before $`N=2^{u^2}`$, $`S=1-2\Delta=\mathbb E_O\mu_O^2`$, and $`\mu_O`$ is the orbit mean of the source sign. Expectations weight orbits by size. Start at one uniform graph. A **local step** preserves the orbit, moving by a permutation of the $u$ labels. A **global step** permutes the $N$ matrix indices. It can change the orbit. Both transitions preserve the uniform measure on all matrices.

For either action take $`n=u`$ or $`n=N`$ respectively. Use [the padded list and bound (5)](../logic-path-fidelity/walk.md#starting-from-the-prior-comparisons) at `867341d17871d6552ca64d5765f11ceae3d906cc`, based on [the indexed permutations](../logic-path-density/generators.md) at `c19951696a22f903c88b2ed672190cfbea6974ee`. With $d$ listed letters, $c$ the binary length of $d$, $`A=2^c`$, pad to $A$ with identities. The cited bound for the average on the orthogonal complement of the orbit constants is $`1-1/J`$ with $`J=8dA^2 B_0^2`$. Here $`B_0=n^3`$ below $`n_0=(2^{45}-1)^6`$ and $`2n_0^3`$ thereafter. One step uses $J$ independent letters in $cJ$ bits. Thus the local transition $P$ and the global transition $R$ have the following contraction properties in uniform $`L^2`$.

* On each fixed graph orbit, $P$ is within $`1/2`$ in operator norm of the projection to constants on that orbit.
* On all graphs, $R$ is within $`1/2`$ of the projection to global constants, by the transitive natural action on the $N$ points.

Indeed $`(1-1/J)^J\le e^{-1}\lt1/2`$. Both $c$ and $J$ have absolute upper bounds. For $`n=N`$ use `image` on a single point, with cost polynomial in $`\log N`$. Its interval calculation and six-coordinate action never list the $N$ points. The local step may form the permutation of all $u$ labels. This is the only expansion input to (5).

A run of length $t$ means reading signs at $t$ successive positions, with one local step between readings. Conditional on a stationary orbit with mean $\mu$, the mean of a run has expectation $\mu$ and variance at most $`3/t`$, by summing correlations bounded in absolute value by $`2^{-j}`$ at lag $j$. No reversibility is needed.

## The fixed schedule

Write $`m=2^\ell`$ with $`\ell\ge1`$, $`r=8\ell+1`$, $`h=16\ell`$, $`\rho=2^{-h}=m^{-16}`$. A cluster consists of runs on one orbit. Take one global step between successive clusters. There are no other global moves. Every cluster starts at a marginally uniform matrix, with dependence across clusters.

For each scale $`a=1,2,4,\ldots,m`$ take $`m/a`$ clusters. In a cluster at scale $a$ do all of the following.

1. For each $`s=1,2,4,\ldots,a`$, take $r$ pilot runs of length $4096s$. Use 18 local steps from the last point of any pilot to the first of the next. A run votes yes when its absolute mean is at least $`1/\sqrt{s}`$. Let $F$ be one if the first scale with a strict majority of yes votes is $a$, and zero otherwise.
2. Read two more runs of length $a$, with $h$ local steps from the last pilot point to the start of the first run, and $h$ from the end of that run to the next start. Write $`U,V`$ for their signed means. The cluster value is $`Y=FUV`$.

Let $T$ be the sum over scales of the average cluster value at that scale. Finally take $m$ more clusters, each a pair of signs $h$ local steps apart. Let $B$ be the average of their products. All positions are generated before querying. No run terminates early, including after the first pilot majority.

## Localizing the first majority

Fix a stationary orbit with bias $\mu$. Call a pilot run bad if its mean differs from $\mu$ by at least $`1/(4\sqrt s)`$. Chebyshev's inequality gives probability at most $`3/256`$. To control a majority of bad runs without independence, let $K$ be the transition over a run restricted to its bad trajectories. It has nonnegative entries and row and column sums at most one. Jensen's inequality, or comparison with the full transition applied to absolute values, gives norm at most one. For projection $\Pi$ onto constants on this orbit,

```math
\|P^9 K P^9\|\le\|\Pi K\Pi\|+2\cdot2^{-9}
 \le3/256+1/256=1/64.
```

The first term is the stationary bad probability. For a prescribed set of $j$ bad runs the probability is at most $`64^{-j}`$, by multiplying these operators with the unrestricted intervening contractions. The gaps of 18 supply disjoint flanks of nine steps. Extra flanks at the outer endpoints preserve the initial uniform law and final constant function. Hence the probability of a bad majority at one scale is at most $`2^r64^{-r/2}=4^{-r}\le m^{-16}`$.

Analyze the pilots through the last scale on a *single* stationary local walk. Each actual cluster has the appropriate prefix law conditional on its orbit, because the scale order and run lengths in a prefix agree. Let $`w_a(\mu,O)`$ be the probability the first majority is at $a$, retaining the dependence on the actual sign arrangement on $O$. The events are disjoint in the prefix coupling, so $`\sum_a w_a\le1`$. With probability at least $`1-m^{-15}`$ all scales have a majority of accurate runs. On that event,

```math
\begin{aligned}
\text{first yes at }a&\quad\Longrightarrow\quad 9/16\le a\mu^2\le25/8,\\[0pt]
\text{no yes}&\quad\Longrightarrow\quad \mu^2\le25/(16m).
\end{aligned} \qquad (6)
```

For the lower bound a yes majority includes an accurate yes. For the upper bound use an accurate no at the previous scale $`a/2`$, or $`|\mu|\le1`$ when $`a=1`$. The inequalities allow either decision near a threshold. This is why the calculation does not need pointwise convergence of an estimated bin label.

## First and second moments

For $`i=1,2`$ write $`M_i=\mathbb E[U^i\mid O]`$. In the expectation of $`F U^i V^i`$ replace both $`P^h`$ gaps by $\Pi$. The change in absolute value is at most $`2\rho`$, by telescoping. A transition weighted by any path functional bounded by one in absolute value is a contraction, by the same absolute-value comparison used for bad runs. Projection restarts the next run at uniform measure in the **same** orbit. Consequently

```math
\left|\mathbb E[Y^i\mid O]-w_a M_i^2\right|\le2\rho,\qquad
 M_1=\mu,\qquad M_2\le\mu^2+3/a .
```

The common prefix calculation (6) gives $`|\mathbb E T-S|=O(1/m)`$ by charging the missed squared mean on the event of no yes, plus the bad probability and $`2(\ell+1)\rho`$. Moreover, conditional on the orbit,

```math
\sum_a a w_a(\mu^2+3/a)^2 \le C\mu^2+16m\cdot m^{-15}
```

for an absolute $C$. On the good event at the selected scale $`1/a\le16\mu^2/9`$ and $`a\mu^2\le25/8`$. On failure even the worst single term costs at most $16m$. At most one term is selected. The error from the two gaps adds at most $`2\rho\sum_a a\le4m\rho`$ to the corresponding sum of conditional second moments.

For clusters $`i\lt j`$, the absolute covariance of their values is at most $`2^{-(j-i)}`$ times the product of their standard deviations. Condition the earlier centered value on its last point and the later centered value on its first. Each conditional expectation has norm bounded by its original standard deviation. The transition between them contains $`j-i`$ global steps and otherwise uniform-preserving contractions. The Markov property gives the claimed bound. Hence a weighted sum of cluster values has variance at most three times the sum of squared weights times individual variances, using twice a product bounded by the sum of the two squares.

There are $`m/a`$ values with weight $`a/m`$ at scale $a$. Integrating the preceding second moments gives

```math
\mathop{\mathrm{Var}}\nolimits T\le\frac3m\sum_a a\mathbb E Y_a^2
 =O(S/m+m^{-15}),\qquad
\mathbb E(T-S)^2=O(S/m+m^{-2}). \qquad (7)
```

For $B$ write the sign as its orbit mean plus a residual of squared norm $`1-S`$. Its correlation at gap $h$ differs from $S$ by at most $`\rho(1-S)`$, since local moves fix orbit constants and preserve their orthogonal complement. Each sign product has variance $`1-(\mathbb E B)^2\le2(1-\mathbb E B)`$. The same covariance bound therefore gives

```math
|\mathbb E B-S|\le\rho(1-S),\qquad
\mathbb E(B-S)^2=O((1-S)/m). \qquad (8)
```

## Choosing the bit

Define $`[t]=\min(1,\max(0,t))`$, $`H(t)=(1-\sqrt{[t]})/2`$ and $`\chi(t)=[4t-1]`$. An independent uniform integer from zero to $`m-1`$ selects $B$ with conditional probability $`\chi(B)`$, selecting $T$ otherwise. This is exact since $mB$ is integral. Before the final rounding the acceptance mean is

```math
p_*=\mathbb E\big[\chi(B)H(B)+(1-\chi(B))H(T)\big].
```

Using $`d(p)=2p(1-p)`$, we show $`|d(p_*)-\Delta|=O((1-S)/m)`$. The three ranges below address different obstructions.

**Near invariance, $`S\ge3/4`$.** By (8) the chance that $`B\lt1/2`$ is $`O((1-S)/m)`$. Thus we may replace the selected answer by $`H(B)`$ at this cost. On $`1/2\le B\le1`$ the first-order Taylor expansion around $S$ has bounded quadratic remainder, using the left derivative at one. On the exceptional event the discrepancy from this expansion is bounded by a constant. Equation (8) gives $`|\mathbb E H(B)-H(S)|=O((1-S)/m)`$. Now $`d(H(S))=\Delta`$ and $d$ is 2-Lipschitz.

**Middle, $`1/8\le S\le3/4`$.** For either $`Z=B`$ or $`Z=T`$, the expectation of $`H(Z)`$ differs from $`H(S)`$ by $`O(1/m)`$, and the squared difference has expectation $`O(1/m)`$. Indeed, on $`|Z-S|\le1/16`$ use smoothness and the first moments and squared errors above. Outside this range even the constant and linear errors are bounded by a constant times $`(Z-S)^2`$. To replace $`\chi(B)`$ by $`\chi(S)`$ the extra cost is at most

```math
4\,\mathbb E\left[|B-S|\,|H(B)-H(T)|\right]=O(1/m)
```

by Cauchy–Schwarz. This avoids assuming the two estimates independent. Here $`1-S\ge1/4`$.

**Nearly balanced, $`S\le1/8`$.** The event $`B\gt1/4`$ has probability $`O(1/m)`$, so it suffices to analyze $`H(T)`$. Put $`Z=[T]`$. For $`S\le1/m`$, (7) gives $`\mathbb E Z\le S+\mathbb E|T-S|=O(1/m)`$. Hence $`(\mathbb E\sqrt Z)^2=O(1/m)`$. Otherwise

```math
\begin{aligned}
|\mathbb E Z-S|&\le|\mathbb E T-S|+\mathbb E(T-S)^2/\min(S,1-S)=O(1/m),\\[0pt]
\mathop{\mathrm{Var}}\nolimits\sqrt Z&\le \mathbb E(Z-S)^2/S=O(1/m).
\end{aligned}
```

The clipping charge in the first line uses $`|Z-T|\le|T-S|`$ with $`|T-S|\ge\min(S,1-S)`$ whenever clipping changes $T$. In both cases the required bound follows by writing $`d(\mathbb E H(T))=(1-(\mathbb E\sqrt Z)^2)/2`$. In particular, the accuracy of a single estimate of $`\sqrt S`$ need not be $`O(1/m)`$.

### Rounding and exact zero equivalence

Let $`Z'`$ be the selected score before clipping. Draw the last uniform integer $j$ from zero to $`2m^2-1`$ independently. If $`B=1`$, reject. Otherwise accept if $`j=0`$ or $`j/(2m^2)\lt H(Z')`$. Both $`m^2 T`$ and $`m^2 B`$ are integers, so one sign check and squaring suffice. The conditional probability changes by at most $`1/(2m^2)`$, and only on $`B\lt1`$. By counting negative products in the coarse pairs,

```math
\Pr(B\lt1)\le m(1-\mathbb E B)/2\le m(1+\rho)(1-S)/2.
```

This proves that even the extra acceptance at zero threshold costs only $`O((1-S)/m)`$. If $`S=1`$, then $`B=1`$ always. If $`S\lt1`$, then $`\mathbb E B\lt1`$ by (8), so a rank with $`B\lt1`$ and $`j=0`$ exists. At least half the thresholds reject. Every positive answer certifies a disagreement within one of the final pairs.

## Fitting actual ranks

There are $m$ coarse clusters and $`\sum_a m/a`$ fine clusters. The total call count is

```math
Q(m)=2m+\sum_a (m/a)\big(4096r(2a-1)+2a\big)=\Theta(m\log^2 m).
```

The pilot gaps add a bounded number of steps per pilot and the two long gaps per fine cluster and one per coarse cluster add $`O(m\log m)`$ steps. There is one global step per cluster after the first. For exact counting, start with one local step per call after the first in each cluster. Add 17 per noninitial pilot in that cluster and $`h-1`$ per long gap. Each step uses its own $cJ$ bits for the corresponding action. Together with $`1+3\ell`$ bits for branch and threshold this gives $`s(m)=\Theta(m\log^2 m)`$ bits **in addition** to the uniform matrix. All constants are independent of $u$.

Take the largest power of two $`m\ge2`$ with $`Q(m)\le q(u)`$ and

```math
s(m)+\ell\le \lfloor\log_2(v!)\rfloor-u^2.
```

With no explicit cap use only the second inequality. The right side is $`\Theta(\log u)`$ for both lengths because $`N\le k!\lt kN`$ and $`u\lt k\le u^2+1`$. For growing $b$ it follows by maximality over powers of two that $`m=\Theta(b/\log^2(2b))`$. The extra $\ell$ bits allow at least $m$ full copies of a product space of size $`N2^{s(m)}`$. Take consecutive full copies in lexicographic traversal order. In each copy split the rank by successive remainders for threshold, branch, initial matrix and the ordered step letters. The unused tail rejects and has relative mass below $`1/m`$. Inside full copies the rounded mean $`p'`$ is at most $`1/2`$, so $`p'\le d(p')=O(1-S)`$ by the disagreement estimate. The tail thus changes the final disagreement by only $`O((1-S)/m)`$.

**Fallback.** When no $m$ fits, assign one index for each of the $`N(u-1)`$ graph and adjacent transposition pairs. Accept exactly on unequal replies and reject every remaining rank. Even $`(k+1)!`$ exceeds that count. The transpositions generate the symmetric group, giving the zero equivalence. An adjacent comparison disagrees with probability at most twice the average orbit minority fraction, which is at most $`2\Delta`$ in total by the orbit formula. Thus $`D\le4\Delta`$ here. This also covers bounded $b$, with a possibly very large absolute constant in (5).

[scales.py](scales.py) implements this complete alternative, defaulting to $`k+3`$. Pass `extra=1` for $`k+1`$. Its `choose` compares integer bit lengths before allocating the seed. The step count of any fitting schedule is $`O(\log u)`$. Capturing a polynomial clock for rank arithmetic and composing it with the calls works as in [the first compiler](compiler.md#interface-and-inclusive-test). The shorter size map is strictly increasing for the same reason, including the initial gap after $`V(1)=2`$. Thus the inclusive test and both polarities hold for either fixed choice of length.

**Length comparison.** For $`O(\log u)`$ calls the same-size access model rules out using at most $`k-1`$ vertices for all sufficiently large inputs. Indeed take the [factorial approximation lemma](../logic-path/rounding.md#lemma-on-factorial-thresholds) at `07a08d8508a93024be3a53e7e99bbe3aa02a86b1` with limit two. Along that sequence the approximating index is eventually $k$ since its factorial exceeds $N$ and the preceding one is below $N$. Then $`(k-1)!=O(N/k)`$. All orders together could query only $`O((\log u)N/k)=o(N)`$ matrices. All but four matrices belong to nontrivial orbits, as the diagonal and off-diagonal positions are each transitive. A single flip at an unqueried member of such an orbit would be invisible. This leaves exactly the length $k$ between the two bounds for using one uniform path size per source size. This additional obstruction uses the cited subsequence lemma. Neither construction nor the call lower bound needs it.

## Evidence and limitations

[Levi, Ron and Rubinfeld, Section 1](https://www.theoryofcomputing.org/articles/v009a008/v009a008.pdf#page=2) distinguish choosing a distribution from receiving random distribution indices. Their [similar-means problem](https://doi.org/10.1137/120903737) tests proximity of means. Here we can revisit the orbit of a given matrix at chosen times. The orbit identifier and a fresh independent sample are never supplied. The task controls the expectation of a bit after **two independent** uses, including a relative guarantee near zero. [Expander walks for sampling](https://www.ias.edu/sites/default/files/math/csdm/05-06/shoory_expander_graphs_and_their_applications.pdf#page=29) and using runs at different resolutions are prior techniques. The proposed combination uses the first majority to weight a later product, and separates its moment requirements near the two endpoints.

Run `python3 -B scale_checks.py`. The [checks](scale_checks.py) cover the counts through $`m=256`$, the two length maps through $`u=39`$, all orders at size two for the fallback on a single flip, 2,021 exact branch and threshold counts, and 108 conditional moment comparisons on stationary two-state chains. Synthetic pilot inputs include balanced signs, threshold ties, a minority of corrupted votes, reversed final means and a single coarse miss. A seed-order check replaces the huge power by one explicitly for this test. The small sizes run only the fallback with the genuine constants. These are arithmetic and component tests. Expansion, the full asymptotic regime and the statistical estimates remain hand arguments.

[Moments.lean](Moments.lean) checks the first-majority second-moment charge in the derivation of (7) with $C=40$. For a squared bias $x/y$, multiply the charge by $my^2$ and enumerate the pilot experiment as a finite list with multiplicity. A hit at $a$ costs $(m/a)(ax+3y)^2$, a miss costs zero. The Lean names `u` and `v` in this lemma denote the numerator and denominator. The result bounds total cost by the good allowance per trial plus the crude allowance for out-of-range hits. The distribution of those hits and the operator estimates are premises. Run from `lean/`

```sh
~/.elan/bin/lean ../programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-random/Moments.lean
```

The individual bounds use `propext` and `Quot.sound`. The list sum also uses `Classical.choice`.
