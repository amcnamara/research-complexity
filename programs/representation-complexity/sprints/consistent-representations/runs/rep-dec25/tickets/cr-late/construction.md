# One vector under both caps

**Upper bound confirmed.** I checked the [positive estimator](https://github.com/amcnamara/research-complexity/blob/d27f426d35af5163930612aee2e0b325535e9bec/metrics/information-dec20b/j20-supervisor-positive-report.md) including its [selection and projection](https://github.com/amcnamara/research-complexity/blob/d27f426d35af5163930612aee2e0b325535e9bec/metrics/information-dec20b/j20-supervisor-local-risk.md#one-fixed-batch-for-the-upper-bound). Below I derive the physical inverse directly, allow every third duration in a halving schedule, and use squared error on the cells to avoid the need for a general VC theorem. The estimator never sees the cells.

## Uniform inversion with unknown damping and efficiency

Write $`z=4(\arcsin\sqrt p)^2`$, $`Q_t=(1-Z(t))/2`$ and $`q_t=\eta Q_t`$. The integral in [the exposure proof](exposure.md) gives $`q_t\le Ctp`$ and $`c_0p\le q_1\le C_0 p`$ uniformly. Given an integer $`h\ge 3`$ put $`x=hp`$. The following map extends to zero mass and has an inverse with absolute Lipschitz constant for large $n$, on $`1\le\gamma\le2`$, $`0\le x\le\min(1,h/\sqrt n)`$,

```math
 (\gamma,x)\mapsto (Q_2/Q_1,Q_h/(hQ_1)).
```

This is the required [three-time estimate](https://github.com/amcnamara/research-complexity/blob/d27f426d35af5163930612aee2e0b325535e9bec/metrics/information-dec20b/j20-supervisor-short-cap.md#why-two-observations-fail-and-three-work). Efficiency cancels in the measured ratios at positive mass. The extension describes conditioning of the inverse, without claiming identifiability of nuisance parameters at zero.

For fixed $h$ let $`F=(1-Z)/z`$, the analytic solution of $`F''+\gamma F'+zF=1`$ with zero initial data. At $`z=0`$ the functions $`F,F_\gamma,F_z`$ have second derivatives respectively

```math
 e^{-\gamma t},\qquad -t e^{-\gamma t},\qquad
 -\int_0^t s e^{-\gamma s}\,ds .
```

Indeed $`F=\int_0^t(t-s)e^{-\gamma s}\,ds`$ there, and the derivative in $z$ solves the same zero-mass equation with forcing $-F$. If a linear combination vanished at $`1,2,h`$, it would also have a double zero at zero. Its second derivative would have at least three distinct positive zeros by Rolle. After multiplication by $`e^{\gamma t}`$ that derivative is affine plus a constant times $`e^{\gamma t}`$. Strict convexity or concavity excludes three zeros unless the exponential coefficient vanishes, and then both affine coefficients vanish too. Thus the evaluation matrix is nonsingular. Since $`F(1)\gt0`$ and $`dz/dx=4/h`$ at zero, dividing the last two evaluations by the first gives a nonsingular ratio Jacobian.

At that boundary the first ratio is strictly decreasing in $\gamma$ with negative derivative. The logarithmic derivative of $F(t)$ in $\gamma$ is minus the mean of $s$ under density proportional to $`(t-s)e^{-\gamma s}`$ on $`[0,t]`$. Increasing $t$ from one to two strictly increases this mean by increasing likelihood ratio on the overlap and adding the right tail. A sequence of pairs violating a uniform lower Lipschitz bound on the shrinking strips must therefore converge along a subsequence to the same boundary point. Averaging the Jacobian on their segments contradicts nonsingularity there.

For unbounded $h$ the map converges in $`C^1`$ on the full unit strip to

```math
 \left(\frac{F(2)}{F(1)},\frac{1-e^{-4x/\gamma}}{4xF(1)}\right),
 \qquad F\ \text{evaluated at zero mass}.
```

In fact $`r/p`$ for the slow rate extends analytically to $`4/\gamma`$, so $`hr=x(r/p)`$. In $`2Q_h=1-e^{-hr}-r(e^{-hr}-e^{-hR})/(R-r)`$, division by $x$ leaves a correction of order $`1/h`$ with its first derivatives because the fast rate $R$ stays bounded below. For the first term use $`(1-e^{-v})/v=\int_0^1e^{-av}\,da`$. Also $`hQ_1/x`$ tends to $`2F(1)`$ with first derivatives. The limiting triangular map controls the damping difference by the first coordinate, then the $x$ difference by both coordinates since the second component has strictly negative $x$ derivative including at zero. Compactness gives a global lower Lipschitz bound. A uniformly small derivative perturbation preserves it by integration along segments. The two cases exhaust the integer durations.

## Paid calibration of one retained label

Set $`D=n^3/T^2`$. In each independent replica, batch one uses $n$ uniform independent singleton shots of duration one. At each trial use an independent fair coin to choose either acceptance on a hit or acceptance with independent probability $`1/n`$. Keep the first accepted label, giving zero on a miss. With $`Q=\sum_i q_{1,i}`$ the probability of keeping label $i$ equals

```math
 \lambda(1/n+q_{1,i}),\qquad
 \lambda=\frac{1-(1-(1+Q)/(2n))^n}{1+Q}\asymp1 .
```

The ideal weight $`w=p/(1/n+q_1)`$ would yield expected vector $`\lambda p`$. All remaining measurements are scheduled together in batch two, using fresh singleton observations of this same label.

Let $`J=\lceil\log_2(C_1/\varepsilon)\rceil`$ and $`a_j=2^{j-J}`$, $`L_j=\lceil5j/4\rceil`$ for $`0\le j\le J`$. At scale $j$ abbreviate $`a=a_j`$, $`L=L_j`$, $`s=a/n`$. In range means $`nq_1\ge a/2`$ and either $`j=J`$ or $`nq_1\le4a`$. Then $`p\ge s/(2C_0)`$ and $`2b\le w/a\le H`$ for fixed positive constants. At precision level $`0\le l\le L`$ schedule means at times one and two with $`A4^l/(s^3T^2)`$ shots each, at $T$ with $`A4^l/(s^3T^3)`$ shots, and at successive floor halvings down to the last value at least three with $`A4^l`$ shots each. Round up. The sum of smaller durations is at most $T$ and $`sT\le1`$, so cost is $`O(Da^{-3}4^l)`$.

Let $`y=\widehat q_1`$, $`e_t=\widehat q_t-q_t`$. On $`|e_1|\le q_1/2`$ there is an eligible duration for large $n$ since the shortest is at most five. Choose the largest listed $h$ with $`hy\le c_0/2`$. Then $`hp\le1`$ and if $`h\lt T`$, $`hp\ge c`$ because the preceding duration was at most $3h$ and failed. Project the observed ratios onto the compact image above, invert and divide the fitted $x$ by $h$. Projection at most doubles the ratio error, hence

```math
 \frac{|\widetilde p-p|}{p}
 \le \frac{C}{hp^2}(|e_1|+|e_2|+|e_h|/h).
```

The two short errors and $`e_T/T`$ have second moments at most $`Cps^3T^2/(A4^l)`$. Thus the bad first-mean probability and its relative mean square error cost $`O(1/(A4^l))`$. On the good event the top choice contributes at most $`C(s/p)^3/(A4^l)`$ to relative mean square error of the mass. For shorter choices the short errors contribute at most $`Cs^3T^2/(pA4^l)`$ in total, and the remaining error is controlled by $`hp\ge c`$ and conditional variance at most $`1/(A4^l)`$ **given** $y$. Selection inspects no other mean. This avoids charging the number of durations, even at saturated sites.

Clip $`\widetilde p/[a(1/n+y)]`$ to $`[2b,H]`$ with lower-endpoint fallback if unavailable. On the good event its error from $`w/a`$ is at most a constant times the sum of the two relative errors. Large absolute $A$ therefore gives accuracy $`b2^{-l}/8`$ with failure at most $`1/8`$. An odd $`O(1+L)`$ independent repetitions give a median $`U_l`$ with failure at most $`2^{-2L-4}`$.

## Positive corrections and aggregate error

Use the pinned corrections with $`u_l=b2^{-l}`$,

```math
 Z_0=U_0-b(1-2^{-L}),\qquad
 Z_l=u_l+\max(-u_l,\min(u_l,U_l-U_{l-1}))\quad(l\ge1).
```

All are between zero and $`C2^{-l}`$ even out of range. At one fixed label couple the medians by taking one independent estimate per resolution. If every median succeeds, then the absolute differences are at most $`3u_l/8`$ and the sum telescopes to $`U_L`$ because $`\sum_{l=1}^L u_l=b(1-2^{-L})`$. The exceptional probability is at most $`(1+L)2^{-2L-4}`$ and the sum always stays bounded. In range this gives $`|\sum_l\mathbb E Z_l-w/a|\le C2^{-L}`$. For the actual independent replicas, each increment uses the same label for both resolutions with the paired law in this calculation. Only expectations are being coupled.

To assign a scale, use independent duration-one screens, one per scale $j$, passing when the mean of $`\lceil K_0(j+1)n/a_j\rceil`$ shots is at least $`a_j/n`$. Write $`g_j`$ for the chance that $j$ is the largest pass, at the given label. Replicas for $j$ need only screens $j$ and higher. All are independent of calibration given the retained label. Below range, passing $j$ has probability at most $`e^{-cK_0(j+1)}`$ by a binomial upper tail and $`w/a`$ is bounded. Above range, failing the next screen costs at most $`e^{-cK_0(j+1)nq_1/a}`$ by a lower tail. This absorbs $`1+w/a\le 1+nq_1/(c_0a)`$. Thus out of range $`g_j(1+w/a)\le C2^{-L}`$ for large $`K_0`$. If all screens fail, the expected missed weight is at most $`Ca_0`$ by bounding $w$ directly for $`nq_1\le2a_0`$ and using failure of screen zero otherwise. These estimates include zero mass.

For each $`(j,l)`$ independently average

```math
 N_{jl}=\lceil C_2 d(1+L_j)4^{L_j-l}\rceil
```

replicas of the atom of weight $`a_jZ_l`$ at the retained label when assigned, zero otherwise. Sum the averages to get $V$. Integrating the previous conditional bounds against the **same** subprobability of retaining each label at every scale gives

```math
 \|\mathbb E V-\lambda p\|_1
 \le C\left(a_0+\sum_j a_j2^{-L_j}\right)\le C'2^{-J}.
```

This controls coherent bias even for an adversarial input-dependent union. For any fixed partition let $P$ sum sites within cells. Each independent summand after averaging hits at most one cell, so

```math
 \mathbb E\|P(V-\mathbb E V)\|_1^2
 \le d\,\mathbb E\|P(V-\mathbb E V)\|_2^2
 \le C d\sum_{j,l}\frac{a_j^2 4^{-l}}{N_{jl}}
 \le C'4^{-J}/C_2 .
```

The bias and second-moment sums after rescaling are dominated by geometric sequences of ratios $`2^{-1/4}`$ and $`2^{-1/2}`$. Large $`C_1,C_2`$ therefore ensure cell absolute error sum at most $`\lambda\varepsilon/8`$ against $`\lambda Pp`$ except with probability $`1/12`$. Divide by total weight, with arbitrary fixed probability vector at zero. Normalization at most doubles the cell error after scaling by $`1/\lambda`$ by the triangle inequality, so all union errors are below $`\varepsilon/2`$.

Each replica costs at most $`CDa_j^{-3}(1+L_j)4^l`$, including the $n$ first shots and $`O((j+1)n/a_j)`$ screen cost since $`D\ge n`$. This is a pathwise bound. The total cost is at most

```math
 C Dd\, 2^{3J}\sum_{j=0}^J (1+L_j)^3 4^{L_j}2^{-3j}
 =O(Dd/\varepsilon^3)
```

by polynomial times $`2^{-j/2}`$ summability. The batch-two design uses only the first retained labels. Neither screen outcomes nor duration choices require extra batches.

## Encoding the same vector

Condition on the normalized vector. For $`k=d/\varepsilon^2\le n`$ draw a histogram of $`\lceil Ck\rceil`$ samples from it. For $`k\gt n`$ use independent unbiased rounding to adjacent multiples of $`\Delta=c/\sqrt{nk}`$ and send the counts. The expected squared cell absolute error sum before normalization is at most $`d/(Ck)`$ or $`dn\Delta^2`$ respectively, by the same independent variance calculation. Take $C$ large and $c$ small, and normalize as above. With failure at most $`1/12`$ the additional error on all unions is below $`\varepsilon/2`$. There is no conditioning on a partition chosen from the report.

A vector of nonnegative integer counts of total at most $S$ has at most $`\binom{n+S}{n}`$ possibilities. With $`S=\lceil Ck\rceil`$ or $`S=\lfloor1/\Delta+n\rfloor`$, a fixed-length index costs respectively $`O(k\log_2(1+n/k))`$ or $`O(n\log_2(1+k/n))`$ bits. All random choices can be private. The message specifies one probability vector on sites, with no claim that it too meets the input cap. Only accuracy on unions of the one supplied partition is required.
