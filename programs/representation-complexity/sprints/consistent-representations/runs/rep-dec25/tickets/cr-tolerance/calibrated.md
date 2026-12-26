# Calibrated controls on the same sites

Keep the [timing experiment](threshold.md#statement), loss, durations, admissible masses, site cap and partition sizes. Compare two changes in observations.

1. The [direct control](../cr-early/controls.md#calibrated-direct-observations-on-the-same-sites) at `f811b73867047803d167a13f3fec04392fc4fefd` replaces every site's response by a Bernoulli bit of mean $`p_i`$ at unit duration. The device still returns only the two counts.
2. Keep the oscillator at each site and disclose all $`(\gamma_i,\eta_i)`$ before measuring. These may vary freely over the original ranges.

**Both controls have early duration $`\Theta(d^2/\varepsilon^2)`$ and blind duration $`\Theta(nd/\varepsilon^2)`$**, uniformly down to arbitrarily small positive tolerance. Thus either gives a saving in order exactly for sublinear cell count, at every allowed cap. The second claim needs an argument even at duration one because a sum of nonlinear responses does not directly give a cell mass.

## Inverting the known response

Let $`q_i`$ be the response probability at time one. In either control $`q_i\asymp p_i`$. There are known real coefficients, with absolute uniform bounds, such that

```math
 p_i=\sum_{m\ge1} a_{im} q_i^m,\qquad |a_{im}|\le C L^m.
```

For direct observations use the identity. In the second case the solution at one is analytic in $p$ on a common disk at zero. Indeed the matrix exponential is entire in the system matrix and $`(\arcsin\sqrt p)^2`$ has a convergent power series in $p$ there. The derivative of the response at zero is $`\eta c_1(\gamma)`$ in the [notation of the tangent calculation](small.md#a-tangent-at-the-exact-integer-duration), uniformly bounded below by some $`c\gt0`$. By compactness choose a small fixed radius $b$ where the nonlinear remainder on the circle is at most $`cb/4`$. For every complex $`|q|\lt cb/2`$ comparison with the linear term by Rouché gives a unique simple preimage in the disk. This yields an analytic inverse there bounded by $b$, and the coefficient bound follows by Cauchy. The site cap puts all real inputs in range for sufficiently large $n$, uniformly over the nuisance parameters.

### One random label

For a starting degree $k$ equal to one or three, choose $i$ uniformly among all sites and draw $`m\ge k`$ with probability $`\pi_m=2^{-(m-k+1)}`$. Perform $m$ independent duration-one shots isolating $i$. Return zero unless all succeed. If they do, return $`n a_{im}/\pi_m`$ at that label. The expected cost is $`k+1`$. Expected entries are precisely the tails starting at degree $k$. In site or cell coordinates the expected squared Euclidean norm satisfies

```math
 n\sum_i\sum_{m\ge k} a_{im}^2 q_i^m/\pi_m
 \le C n \sum_i p_i^k
 \le \begin{cases} C n & k=1,\\[0pt] C & k=3. \end{cases}
```

The first estimate sums a geometric series since $`2L^2 q_i\le1/2`$ eventually. The second uses $`n p_i^2\le1`$. One label contributes to just one cell even after later disclosure. In particular taking $k=1$ and averaging $`\lceil C'nd/\varepsilon^2\rceil`$ independent vectors gives the blind upper bound. The sum of cell variances for any fixed partition is at most $`C\varepsilon^2/(C'd)`$. The partition need not be known to collect or store the observations.

### Low degrees in a known cell

Let $H$ be one cell, $`P_H=\sum_{i\in H}p_i`$. For any real weights $`|w_i|\le C_1`$ form $`X(w)`$ by [two masks](../cr-early/acquisition.md#common-physical-facts-and-a-way-to-weight-a-count). Select independently within each sign with probability $`|w_i|/C_1`$, multiply the signed difference of fresh counts by $`C_1`$ and use zero at no cost for an empty subset. Its expectation is $`\sum_{i\in H}w_iq_i`$ and second moment is at most $`C(P_H+P_H^2)\le C'P_H`$ by independence. Use $`w_i=a_{i1}`$ for the linear term.

For the quadratic term take independent fair signs $`s_i`$ in $H$ and multiply

```math
 X((s_i a_{i2})_i)\ X'((s_i)_i).
```

The masks and counts are independent conditional on the **same signs**. Thus in expectation every cross term vanishes and the diagonal gives $`\sum_{i\in H}a_{i2}q_i^2`$. The second moment is at most $`C P_H^2`$ by the uniform conditional bounds. At most six shots per cell suffice for both terms in a repetition. All nonempty masks are proper subsets.

Repeat independently $`\lceil C'd/\varepsilon^2\rceil`$ times in each cell. Add that many averaged global replicas starting at degree three. Since $`\sum_H P_H=1`$, the total sum of cell variances is again $`O(\varepsilon^2/(C'd))`$. This proves the early upper bound. Omitting the quadratic correction would leave $`n\sum p_i^2`$ in the variance estimate, potentially as large as $`\sqrt n`$.

In both constructions Cauchy–Schwarz, Markov and [clipping and normalization](threshold.md#uniform-upper-bound) give joint accuracy with failure at most $`1/24`$ by choosing $`C'`$ large. If a deterministic cap is desired, abort above 24 times the stated expected cost bound, spending at most another $`1/24`$ failure. A transcript of bounded length can be stored using the tape to recover the selected labels and designs. When available at encoding, the partition permits rounding in $`O(d\log(1/\varepsilon))`$ bits. Local real computations are free throughout.

## Lower bounds with calibration available

Use the [paired sites](../cr-early/converse.md#blind-acquisition-on-the-same-parameter-space) at the same pinned revision with $`h=\lfloor n/(2d)\rfloor`$, $`g=d/2`$ pairs of cells and $h$ physical site pairs per cell pair. Put masses $`(1\pm r)/(dh)`$, $`r=64\varepsilon`$, on each pair and pad the balanced cells with zeros. Damping $`3/2`$ and efficiency $`1/2`$ are fixed throughout. Independent fair signs $`\sigma_j`$ choose which cell gets the high mass in each pair of cells. Each physical pair contributes one site to each cell. The site cap holds since $`p\asymp1/n`$ on active positions.

For a shot of duration $t$, active probabilities are comparable to $`v=t/n`$, bounded by $`1/2`$, and a reversal changes any one by $`O(rv)`$. In the direct case use $t=1$ throughout. In the oscillator case the [response estimate](../cr-late/exposure.md#physical-experiment) applies since $`tp\le C`$. For the change bound, both decay rates and both coefficients in the two-exponential solution have bounded derivatives in $p$ near zero, with nonnegative rates. Differentiating the response therefore gives $`O(t)`$ uniformly even as $r$ shrinks.

* **Early.** Fix which positions belong to which cell. In a pool with $k$ active positions and $`k_j`$ of them in cell pair $j$, the [one-deletion estimate](../cr-timing/lower.md#controlling-a-whole-count-law) bounds squared Hellinger distance for reversing $j$ by $`Cr^2v k_j^2/k`$. Omit pools with $k=0$. Summing over pairs and both counts costs at most $`Cr^2t/d`$ since $`k_j\le2h`$. With worst expected duration $D$, telescoping affinities on the policy tree and averaging over signs and the reversed pair gives mean squared Hellinger distance at most $`Cr^2D/d^2`$.
* **Blind.** Use independent fair swaps $W$ per physical pair to assign positions to the two cells. Conditional on any signs, the physical orientations $`\xi`$ are independent fair bits. The measurement record $Y$ including the tape depends only on $`\xi`$. As in the [blind information bound](../cr-early/converse.md#blind-acquisition-on-the-same-parameter-space), $`I(\sigma;Y,W)\le I(\xi;Y)`$. Replacing one orientation changes at most two positions. With the same deletion estimate the count KL cost per affected pair per pool is at most $`Cr^2v/k`$, using the bounded likelihood ratios on those two positions. There are at most $k$ such pairs. Sum over the same adaptive histories by the independent-coordinate information bound and chain rule to get $`I(\xi;Y)\le Cr^2 D/n`$.

Both arguments cover stopping by first padding to finite horizons. The partition always satisfies the required conditional independence. Below a sufficiently small multiple of the respective duration scales the expected sign error fraction is at least $`7/16`$. For the early bound use mean neighbor TV at most $`1/8`$. For the blind one use independent logical signs and Pinsker on each posterior bias. True cell vectors differ in TV by $r$ times the fraction of changed signs. Closest-list decoding in maximum union error would give expected sign error fraction at most $`1/3+2\varepsilon/r\lt7/16`$. This proves both lower bounds.

## Loss diagnostic at the stated tolerance

Use the [sprint comparison](../../../../observation-loss.md) on each of these same priors. For unknown nuisance parameters use the [early prior](threshold.md#uniform-obstruction) and the [blind prior](../cr-early/converse.md#blind-acquisition-on-the-same-parameter-space) with $`a=4096\varepsilon`$. For the latter the two masses in each active pair are $`(1\pm1/5)a/(dh)`$ with efficiencies $`(3/5)/(1\pm1/5)`$, and the filler carries $`1-a`$.

Let $Z$ be the full record with tape and partition, or any report with decoding side information obtained from it. Use $`D_Z(t)`$ for the probability that two conditionally independent posterior draws disagree by more than $t$ on at least one union. Write $c$ for TV per unit Hamming fraction, respectively $`a/99`$ for unknown early, $`a/5`$ for unknown blind and $r$ in either calibrated case. Below the respective lower bounds the minimum expected sign error fraction is at least $`7/16`$ at either observation stage. At posterior sign probability $z$, disagreement $`2z(1-z)`$ is at least $`\min(z,1-z)`$. Thus

```math
 D_Z(2\varepsilon)\ge\frac{7/16-2\varepsilon/c}{1-2\varepsilon/c}.
```

The nearest-list argument is needed for the one-third failure threshold. Half this disagreement lower bound alone is too weak. At the corresponding **upper** budgets on the same priors, run the successful policies at half tolerance with failure at most $`1/12`$ by changing constants. Two posterior draws then give $`D_Z(\varepsilon)\le1/6`$ by comparison to the same decoded list. For disclosure after reporting one can retain the entire capped record and public tape. No monotonicity of disagreement under compression is assumed.

For squared Euclidean loss, the Bayes risk even without observations is $`c^2/d`$ given the partition, by using the midpoint in every cell. It tends to zero as tolerance shrinks even in the obstructed regime. Exact noiseless knowledge followed by a constant report puts that entire loss into representation. With unrestricted storage and the full record retained, the same loss decomposition has zero compression term. All these diagnostics use unbounded computation, with a single mass vector answering all unions in the positive constructions.
