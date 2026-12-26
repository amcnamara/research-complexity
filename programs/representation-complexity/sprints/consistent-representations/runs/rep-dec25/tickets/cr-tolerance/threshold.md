# The timing threshold changes with tolerance

MIX · rep-dec25 · cr-tolerance · [partition](../../../../../../OBLIGATIONS.md) · candidate for independent review

**Early disclosure saves an order exactly when both $`d/n\to0`$ and $`\varepsilon T/n\to0`$.** Thus at the full cap $`T=n`$ and sublinear cell count, every vanishing tolerance gives a strict order saving. No fixed tolerance in the stated range gives that saving at the full cap.

## Statement

For sufficiently large $n$, take integers $`d=10j`$, $`1\le j\le n/40960`$ and $`24\ln n\le T\le n`$. Let $`0\lt\varepsilon\le1/4096`$ without any further lower bound. Each site has unknown mass $`0\le p\le n^{-1/2}`$, damping $`1\le\gamma\le2`$ and efficiency $`1/2\le\eta\le3/4`$. Masses sum to one. Use the [original oscillator response](small.md) with independent fresh bits on each shot, observing both counts of a chosen bipartition. Pay the single integer duration $`1\le t\le T`$ once for both pools. Allow adaptive choices and stopping, arbitrary coins, computation and storage.

The partition has $d$ cells with sizes differing by at most one. Given the input, it is independent of all experimental randomness. For **each** input and partition, one list must answer **all** its unions simultaneously within additive $`\varepsilon`$, with probability at least $`2/3`$. Write $E$ and $B$ for infimal worst expected total duration with disclosure before measurements and after the last measurement, respectively. The upper bounds below have hard caps. With unlimited storage the blind record can also be passed through before disclosure.

Uniformly with absolute constants, define

```math
 D_*=\frac{d n^3}{T^2\varepsilon^3},\qquad
 \delta=\max\{d/n,\varepsilon T/n\}.
```

Then

```math
 B\asymp D_*,
 \qquad
 c\delta\ \le\ \frac{E}{B}
 \le\ \min\{1,\ C\delta^{1/5}(1+\ln(1/\delta))^3\}. \qquad (7)
```

The two sides give the same criterion for $`E=o(B)`$ along **any** sequence, including oscillating ones. They leave the optimal rate of decrease open. For example $`T=n`$, $`d=10`$, $`\varepsilon=n^{-1/4}`$ eventually satisfies the hypotheses. The ratio tends to zero although the cap is linear.

## Which statements are already reviewed?

The [blind verdict](../cr-late/review.md) at `e5bcd2f8108c159c16ca6eefec19f525bdfbf503` supplies $`B\asymp D_*`$ uniformly, including adaptive lower bounds, with a separate normalization correction for the report. Its [construction](../cr-late/construction.md) does not need the partition during measurement. The [timing verdict](../cr-timing/review.md) at `ad669091d733719af0f0b925e857553f11587bcf` checks [cr-early](../cr-early/README.md) at `f811b73867047803d167a13f3fec04392fc4fefd` for fixed small tolerance. It confirms the criterion $`\max(d,T)=o(n)`$ there. In particular the calibrated control and new tolerance dependence have no independent verdict here.

At fixed tolerance reducing the relative pilot error to a small constant is enough. In that construction the signal of a long second difference at a small site is of order $`p^2T^2`$ with a residual transient bounded by $`Cpn^{-3}`$. At $`p=\varepsilon/n`$ the ratio of that error bound to the signal is $`O(1/(\varepsilon n^2 T^2))`$. This estimate does not justify ignoring the transient uniformly. Nor may constants hidden in a fixed-tolerance construction simply be held fixed when the tolerance shrinks.

## Uniform upper bound

Take $`u=\varepsilon/n`$, $`x=Tu`$. For small $`\delta`$ choose $`K=\lfloor\log_2(1/\delta)/5\rfloor`$ and $`A=2^K`$. Then $`A^5\delta\le1`$ and $`A\gt\delta^{-1/5}/2`$. Use the [combined estimator](combination.md). Its small part keeps the exact finite-duration damping tangent in each site contribution and estimates the weighted sums separately within cells. Its individual part uses telescoping corrections only above the cutoff. The two parts have a common unknown normalization and complementary assignment probabilities.

Specifically the signed cell vector $V$ has $`\mathbb E\|V-\lambda\mathcal Pp\|_1\le2\tau\varepsilon`$ with $`\lambda\ge\lambda_*\gt0`$ and any fixed sufficiently small $`\tau`$, for large enough $A$. Fix $`\tau\le\lambda_*/48`$. With probability at least $`11/12`$ the sum of absolute errors is at most $`\lambda\varepsilon/2`$. Clip negative coordinates, then normalize by the sum, using a fixed fallback at zero. Clipping cannot increase the error and normalization at most doubles it after division by $`\lambda`$. For probability vectors the maximum discrepancy over unions is half the total absolute difference. Thus on the good event all union errors are at most $`\varepsilon/2`$. If desired, rounding by largest remainders to a histogram of total $`\lceil2d/\varepsilon\rceil`$ adds at most $`\varepsilon/4`$ in TV, giving a report of $`O(d\ln(1/\varepsilon))`$ bits at this duration. The measurement comparison grants access to the whole record.

Equation (4) costs $`O(D_* (1+K)^3/A)`$, proving the upper part of (7) for small $`\delta`$. For the remaining range we may use the blind procedure and enlarge the absolute constant. There is no dependence of the cutoff for “small” on $n$ or the tolerance.

## Uniform obstruction

The needed lower bound is already visible with its tolerance factors in [cr-early, converse (1)](../cr-early/converse.md) at the pinned source. We detail the scaling using the [complete-record argument](../cr-timing/lower.md#adaptive-choice-with-a-single-information-budget) from the timing review. Keeping the active mass distinct from the number of physical sites is important.

Set $`a=4096\varepsilon`$, $`U=n/a`$, $`g=d/2`$ and $`b=\lfloor n/(18d)\rfloor`$. Use the [nine-site blocks](../cr-early/converse.md#within-cell-heterogeneity) of the source. Each cell has $b$ blocks with masses in units $`a/(99db)`$, damping $`3/2`$ and, on a uniform five-subset and its four remaining sites respectively, the following types.

| Type | Five positions, mass units and efficiency | Four positions, mass units and efficiency |
|---|---|---|
| A | $`(12,1/2)`$ | $`(10,3/4)`$ |
| B | $`(10,3/5)`$ | $`(12,5/8)`$ |

One fair sign per cell pair chooses the type order, with independent hidden assignments within each block. The remaining at least half of all sites share $`1-a`$ uniformly with fixed nuisance parameters. This fits the cell sizes and site cap uniformly. Reveal filler counts separately, which only strengthens observation. Filler likelihoods agree under comparisons.

The product $`\eta p`$ at a position is preserved under reversal. The sum of efficiencies at each of the two masses is also preserved across a block. Hence its expected count agrees at every duration. With $`v=t/U\le1`$ all active probabilities have order $v$ and are at most $`1/2`$. The change under reversal is $`O(v^2)`$ by the [integrated response estimate](../cr-late/exposure.md#physical-experiment). The constants are uniform as $a$ tends to zero since the leading terms cancel before division by $v$.

In one pool write $k$ for the active count of sites and $`k_j`$ for the number belonging to cell pair $j$. Omit empty active pools. Set $`w_j=k_j/k`$ and let $`V_j`$ sum scores $`4,-5`$ on the five and four positions in that pool, reversing signs in the second cell. The [one- and two-deletion bounds](../cr-early/converse.md#the-cost-of-one-and-two-deletions) give both squared Hellinger bounds for reversing sign $j$,

```math
 C v^3 k_j^2/k,\qquad C(v^3 V_j^2/k+v^4 w_j^2).
```

For total worst expected duration $D$, the first bound sums over pairs using $`\max k_j\le18b\le n/d`$. Summing over both pools and adaptive shots and averaging over signs and the reversed pair gives

```math
 \overline H^2\le C D T^2 n/(d^2 U^3).
```

The factor $n/d$ counts sites and remains unchanged when $U$ grows.

For the other bound fix signs and include the tape in the measurement record $Y$. Let $S$ be all hidden assignments. Replacing one block changes at most nine positions by $`O(v)`$ each. The first-deletion estimate costs $`O(v/k)`$ divergence per affected block per pool, with constant likelihood comparisons across the bounded number of replacements. At most $k$ blocks touch the pool. The conditional information chain rule under the actual histories therefore gives $`I(S;Y)\le CD/U`$, exactly the assignment charge in the review with $`v=t/U`$. The fixed filler observations contribute no divergence.

Charge each pair $`t\sum_{\rm pools}w_j`$ per shot and keep a prefix up to quota $R$ for that pair. Charges are predictable and sum to at most twice the duration over all pairs. The centered independent block scores under a fresh prior draw obey a uniform exponential moment bound for $`V_j^2/(Ck_j)`$ when $`k_j\gt0`$, by Hoeffding with at most nine sites per block. At a fixed full record, the posterior expectation of this statistic is at most a constant plus posterior divergence. Multiplying by the kept charges, averaging and using independence of assignment groups initially costs $`O(R(g+D/U))`$ in total. This uses the posterior given the record and fixed signs, without revealing assignments to the policy.

For the distance calculation only, include the assignments at both endpoints. Hellinger affinity telescopes with geometric prefix weights bounded by the arithmetic means. The two endpoint averages agree by reversing the sampled sign. At the first quota excess drop all remaining overlap, at mean cost at most $`4D/(gR)`$ by the charge sum. Thus as in [the two duration constraints](../cr-timing/lower.md#two-duration-constraints),

```math
 \overline H^2\le\frac{4D}{gR}
   +C\frac{T^2R}{U^3}\left(1+\frac{D}{gU}\right).
```

Both estimates hold at finite horizons with padding and pass to stopping by almost sure termination for finite expected duration. Take $`R=\rho U^2/T`$. For $`D\le c g U^2/T`$ the last bound is at most $`4c/\rho+C\rho(T/U+c)`$. First choose $`\rho`$ small and then $c$ small, using $`T/U\le1`$.

Consequently either $`D\le c d U^2/T`$ or $`D\le c d^2 U^3/(nT^2)`$ forces mean neighbor TV at most $`1/8`$ and expected sign error fraction at least $`7/16`$. Yet the TV of two cell vectors is $`a/99`$ times the fraction of differing signs because block totals are 100 and 98. From arbitrary joint answers choose a closest candidate list in maximum error. On success its sign error fraction is at most $`198\varepsilon/a`$. Even allowing all signs wrong on failure gives at most $`1/3+198/4096\lt7/16`$ in expectation. This proves

```math
 E\ge c\max\left\{\frac{d n^2}{T\varepsilon^2},
                         \frac{d^2 n^2}{T^2\varepsilon^3}\right\}
 = c D_* \delta .
```

All constants lost to the fixed multiplier 4096 are absolute. Together with the blind bound this proves (7).
