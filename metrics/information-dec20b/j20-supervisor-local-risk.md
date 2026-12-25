# 18:00 UTC · What does retaining site identity cost?

**At fixed accuracy, estimating the labeled mass vector costs a factor of $n$ more exposure than estimating its mass-weighted log spectrum.** This December 21 supervisor analysis tests the [local converse](j20-supervisor-pool-noise.md) in the [reviewed change](https://github.com/amcnamara/research-complexity/compare/51eb33f7d7f53d549be13cd1931b4c8031337bc3...aa1a1e1e1b9c1c49376332f53f0e7cc9adee9037). It changes COINS alone. The result is a hand argument with finite checks, pending independent review.

## Same observations, different questions

Use the [issued two-pool model](j20-coins-pool-duration-cap.md). The $n$ persistent sites have masses $`0\le p_i\le n^{-1/2}`$ summing to one, damping $`\gamma_i\in[1,2]`$ and efficiency $`\eta_i\in[1/2,3/4]`$. These can vary together. Each shot costs its integer duration $`1\le t\le T`$ and reports both counts of a chosen bipartition on independent fresh bits. Write $`q_t=\eta Q_t(p,\gamma)`$ for one site's response as defined in the issued model. Computation is free.

Ask for one probability vector $`\widehat p`$ that answers **all** site subset mass queries simultaneously to additive $`\varepsilon`$, with probability at least two thirds for each input. The maximum subset discrepancy is exactly $`\|\widehat p-p\|_1/2`$ by taking the positive differences. For sufficiently large $n$, uniformly in $`0\lt\varepsilon\le 1/20`$ and integer $`3\le T\le n`$, the minimum worst-case expected exposure is

```math
 \Theta\left(\frac{n^4}{T^2\varepsilon^3}\right). \qquad (1)
```

Adaptive masks, durations and stopping are allowed. The upper bound uses one deterministic batch with a hard cap. At $`T\le 2`$ use the [exact two-time aliases](j20-supervisor-short-cap.md#why-two-observations-fail-and-three-work). Give half the sites multiplier 0.85 and half 1.15, swapping the two groups between inputs, with one unchanged site for odd $n$. Both inputs match the same reference responses at each site. Their labeled TV tends to 0.15, so even the largest stated tolerance is impossible.

For comparison, [spectrum estimation](j20-supervisor-pool-tradeoff.md) at Wasserstein-1 error 0.05 costs $`\Theta(n^3/T^2)`$. The losses differ. One can also demand **both** guarantees together at the cost in (1). Repeat each schedule independently a constant number of times at one third of the desired tolerance. In each metric select any estimate with more than half the estimates within twice the internal tolerance. A majority of successful runs then ensures the selected estimate lies within the desired tolerance by the triangle inequality. The spectrum grid and weighted fit allow any smaller fixed tolerance by choosing their constants accordingly. The two success probabilities can thus both exceed five sixths. This comparison uses separate outputs.

## A family with a fixed spectrum

Take $`m=\lfloor 9n/20\rfloor`$ disjoint pairs, $`a=20\varepsilon/n`$ and one fair sign $`s_j`$ independently per pair. Set the two masses in pair $j$ to $`a(1+s_j/5),a(1-s_j/5)`$. At a site of mass $`ar`$ use $`\eta=3/(5r)`$. Divide the remaining mass equally among the remaining sites and take their efficiencies equal to $`3/5`$. All damping is $`3/2`$. The fillers have masses between $a$ and $`10/n`$, so the family is legal. Every input has the same spectrum. Varying efficiencies alone in the previous local argument left even the labeled masses fixed. Here the leading response agrees across the two members of each pair while their masses differ.

For a shot let $`u=ta\le1`$. The two possible paired responses differ by at most $`Cu^2`$. Indeed the [short expansion](j20-supervisor-short-cap.md#uniform-reference-and-reverse-divergence) uses the small parameter $tp$ and the common product $`\eta p=3a/5`$. The integral operator there has norm at most $t$, so for small $u$ the linear term leaves remainder $`O(u^2)`$ uniformly. Away from zero boundedness suffices. Every response including the fillers lies in $`[cu,1/2]`$. For small $tp$ this follows from the linear expansion with leading coefficient comparable to $t$. Otherwise the [slow root formula](j20-coins-joint-pool-calibration.md#the-third-observable) gives a positive constant lower bound since $p$ tends uniformly to zero and the slow rate is comparable to $p$. The overdamped solution stays nonnegative.

### Information per shot

Let $`P_s`$ be the tape and transcript law and $`s^{(j)}`$ the sign vector with pair $j$ reversed. On a common history the design is the same. A pair in one pool has no effect on its count when reversed. A split pair changes one probability per pool. For a pool of size $k$ let $P$ be its count generating polynomial in the reversed world. The polynomial difference is $`\Delta(z-1)`$ times the unchanged factors, with $`|\Delta|\le Cu^2`$. The [one-deletion estimate](README.md#direct-comparison-of-the-exact-counts) bounds the squared density difference by

```math
 \chi^2(P_{\rm original}\Vert P_{\rm reversed})
 \le \frac{4\Delta^2}{kcu(1-cu)}
 \le \frac{C'u^3}{k}. \qquad (2)
```

Only the common lower floor and upper bound one half enter that estimate. In particular it does not require the fillers to have probabilities of order $u$. To see the bound directly, set $`b=cu\le1/2`$. Replace the changed bit in the denominator by a bit of mean $b$, losing a factor at most two by pointwise comparison. Each other bit is a mixture of such a bit and a deterministic one, with mixing weight on the random bit at least one half. Conditional on $l$ other random bits, the count score for the designated bit has second moment $`1/((l+1)b(1-b))`$ by binomial symmetry. Convexity under mixing and $`\mathbb E[1/(l+1)]\le\int_0^1((1+x)/2)^{k-1}dx\le 2/k`$ prove (2).

The two conditional counts are independent. KL is bounded by the corresponding chi-square divergence in each pool. At most $k$ split pairs touch a size-$k$ pool, so summing the conditional KL over all single reversals costs $`O(u^3)`$ for each chosen partition. The KL chain rule under the common starting law $`P_s`$ now gives, for worst-case expected exposure $B$,

```math
 \sum_{j=1}^m D(P_s\Vert P_{s^{(j)}})
 \le C a^3\mathbb E_s\sum_i t_i^3
 \le C a^3 T^2 B . \qquad (3)
```

Pad after stopping with deterministic symbols and take increasing finite transcript lengths. Finite expected cost gives almost sure stopping. The estimate is uniform in the policy.

### A success probability bound without unbiasedness

Clip each estimated paired mass into $`[4a/5,6a/5]`$ for this test only. Let $`R_j`$ be the difference of the two clipped estimates divided by $`2a/5`$, so $`|R_j|\le1`$. Put $`H=\sum_j s_j R_j`$. Success implies $`(2a/5)(m-H)\le 2\varepsilon`$ by the triangle inequality, hence $`H\ge m-n/4\ge 2m/5`$ for large $n$. It forces $`\mathbb E H^2\ge (2/3)(2m/5)^2`$ under the uniform sign prior.

On the other hand, for $`i\ne j`$, pair the two signs at $j$ while fixing all others. The absolute expectation of $`s_i s_j R_i R_j`$ is at most the averaged TV across edge $j$ because $`R_i R_j`$ is bounded by one in absolute value. Thus by Pinsker, Cauchy–Schwarz and (3),

```math
 \frac{\mathbb E H^2}{m^2}
 \le \frac1m+\frac1m\sum_j\mathbb E_s
 \mathrm{TV}(P_s,P_{s^{(j)}})
 \le \frac1m+\sqrt{\frac{C a^3 T^2 B}{2m}}.
```

This proves the lower half of (1). The power of accuracy comes from moving a fixed fraction of the labels into a group with total mass of order $`\varepsilon`$. The high-probability test uses the second moment because expected loss alone could be dominated by the allowed failures.

## One fixed batch for the upper bound

Use singleton pools. At each site write $`c_0p\le q_1\le C_0 p`$ with uniform positive constants. We use the [three-time inverse (3)](j20-supervisor-short-cap.md#why-two-observations-fail-and-three-work),

```math
 (\gamma,x)\ \longmapsto
 \left(\frac{Q_2}{Q_1},\frac{Q_d}{dQ_1}\right),
 \qquad x=dp. \qquad (4)
```

For every sufficiently large integer $`d\ge d_*`$ use the rectangle $`0\le x\le 1`$ and $`1\le\gamma\le 2`$. The cited proof gives a uniform inverse Lipschitz bound there by convergence of first derivatives to those of a triangular map with both diagonal derivatives bounded away from zero. When $`d=3`$ use $`0\le x\le 3/\sqrt n`$ and the same damping interval, as justified there by the nonsingular boundary Jacobian. These are exact finite-duration ratios. The efficiency cancels.

Take $`d_0=T`$ for $`T\ge d_*`$ and $`d_0=3`$ otherwise, so $`d_0\asymp T`$. In the former case repeatedly halve with rounding down while the next value stays at least $`d_*`$. In the latter case use just the one value. Let $`b=\varepsilon/(Jn)`$ for a large absolute constant $J$. At each site schedule independent sample means with the following numbers of shots, rounded up. Here $A$ is another large absolute constant.

```math
 N_1=N_2=\frac{A}{b^3 d_0^2},\qquad
 N_{d_0}=\frac{A}{b^3 d_0^3},\qquad
 N_d=\frac{A}{\varepsilon^2}\quad(d\lt d_0\text{ in the halving list}).
```

The extra durations sum to at most $`d_0`$ and $`b d_0\le\varepsilon`$. Thus exposure per site including rounding is $`O(1/(b^3d_0^2))`$, as required.

Write $`y=\widehat q_1`$. If it is positive, choose the largest list value with $`dy\le c_0/2`$. Project $`(\widehat q_2/y,\widehat q_d/(dy))`$ onto the compact image of (4) in Euclidean distance and invert. Divide the fitted $x$ by $d$ and clip into $`[0,2y/c_0]`$ to get $`\widetilde p`$. Return zero for this coordinate if no choice exists or $y$ vanishes. The selection never inspects the other samples.

For $`p\lt b`$, clipping gives $`\mathbb E|\widetilde p-p|\le Cp`$. For $`p\ge b`$, consider the event $`|y-q_1|\le q_1/2`$. The shortest list value is bounded, so a choice exists for large $n$. We have $`dp\le1`$ and, if $`d\lt d_0`$, also $`dp\ge c`$ since the preceding larger duration is at most three times $d$ and failed the test. The clipping interval contains $p$. With $`e_t=\widehat q_t-q_t`$, projection costs at most a factor two in ratio error. Since $`q_2\le Cp`$ and $`q_d\le Cdp`$, the inverse bound gives

```math
 |\widetilde p-p|\le
 \frac{C}{dp}\left(|e_1|+|e_2|+\frac{|e_d|}{d}\right). \qquad (5)
```

On the complement the error is at most $`C(p+y)\le C'|e_1|`$. The short mean errors each have expected absolute value at most $`C d_0\sqrt{p b^3/A}`$. For the choice $`d=d_0`$, the same bound holds for $`\mathbb E|e_{d_0}|/d_0`$. Thus the contribution from this choice on the good event is at most $`C b^{3/2}/\sqrt{Ap}\le C b/\sqrt A`$. For all smaller choices combined, the short terms cost at most $`C d_0\sqrt{p b^3/A}\le C\varepsilon p/\sqrt A`$ since $`dp\ge c`$, $`p\ge b`$ and $`d_0 b\le\varepsilon`$. This last estimate covers the bad event too. Conditional on $y$ choosing a smaller duration on the good event, its fresh mean has expected absolute error at most $`\varepsilon/\sqrt A`$. Since $`1/d\le Cp`$ there, its contribution to (5) is at most $`C\varepsilon p/\sqrt A`$. No union over durations is needed.

Summing gives expected total absolute error at most $`Cnb+C(nb+\varepsilon)/\sqrt A`$. Choose $J$ then $A$ so this is below $`\varepsilon/3`$. A closest probability vector in absolute sum loses at most a factor two, canceled by the factor one half in TV. Markov proves (1).

<details>
<summary>Reproduce the finite checks</summary>

The exact tests use heterogeneous Bernoulli counts with gap twice the squared scale and an elevated filler. They cover all 256 unordered cuts including the empty cut on nine sites, all 16 pair orientations and three scales. They check the sum of the two cell chi-square divergences before the KL step. The floating tests use the oscillator at three accuracy levels per population and include the endpoints of the good first-time event. An initial grid at 4,096 sites had no admissible halved duration for one large mass. The listed checks start at 262,144 sites, where the bounded shortest duration fits. The example cutoff tests schedule arithmetic only. The finite tests do not certify the inverse or the adaptive chain rule.

```python
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import asin, exp, expm1, sqrt

# Exact count laws. Four pairs and one filler, including every cut.
@lru_cache(None)
def law(probs):
    out = [F(1)]
    for p in probs:
        out = [(1-p)*a+p*b for a,b in zip(out+[0],[0]+out)]
    return out

def cell(x, mask):
    return law(tuple(sorted(p for i,p in enumerate(x) if mask>>i & 1)))

def chi(x, y):
    return sum((p-q)**2/q for p,q in zip(x,y))

cases = 0
for u in (F(1,8),F(1,64),F(1,512)):
    for signs in product((-1,1),repeat=4):
        x = tuple(u+s*u*u for z in signs for s in (z,-z))+(F(1,3),)
        for mask in range(256):
            tot = F(0)
            for j in range(4):
                y = x[:2*j]+x[2*j:2*j+2][::-1]+x[2*j+2:]
                for pool in (mask,511^mask):
                    tot += chi(cell(x,pool),cell(y,pool))
            assert tot <= 80*u**3
            cases += 1

# Physical probabilities with fixed damping, including very small masses.
def response(p,e,t):
    g = 1.5
    z = 4*asin(sqrt(p))**2
    v = (g+sqrt(g*g-4*z))/2
    u = z/v
    return e*(-expm1(-u*t)-u/(v-u)*(exp(-u*t)-exp(-v*t)))/2

physical = costs = 0
for h in (18,24,30):
    n = 2**h
    for eps in (.05,.01,.001):
        a = 20*eps/n
        for T in [3,5,13]+[2**j for j in range(2,h+1)]:
            u = T*a
            low,high = [response(a*r,.6/r,T) for r in (.8,1.2)]
            assert .01*u <= min(low,high) <= max(low,high) <= .5
            assert abs(low-high) <= 10*u*u
            physical += 1
            # Example cutoff 12 for the cost arithmetic only.
            d = T if T >= 12 else 3
            ds = [d]
            while ds[-1]//2 >= 12:
                ds.append(ds[-1]//2)
            for j in range(h//2,h+1):
                p = 2.**(-j)
                q = response(p,.6,1)
                for f in (.5,1.,1.5):
                    y = f*q
                    t = max(v for v in ds if v*y <= .05)
                    assert t*p <= 1 and (t==d or t*p >= .01)
                    assert sum(ds) <= 2*d
                    assert sum(ds)*eps**(-2) <= 2*(n/eps)**3/d**2
                    costs += 1
print(cases,physical,costs)
```

</details>

## Comparison of the six investigations

* **COINS.** The [previous vector bound](j20-supervisor-pool-noise.md#can-adaptive-pooling-remove-the-vector-estimation-cost) used a common duration, local unbiasedness and equal responses. Equation (1) concerns arbitrary estimators and subset decisions at the same physical interface as the spectrum problem. The earlier [one-batch exposure result](j20-supervisor-one-batch.md) for the spectrum stands. The short-exposure converse right at the square-root cap remains open.
* **RANK.** The [checked two-state realization](j20-check-compile.md) gives squared-logarithmic width. [Separate cut approximations](j20-check-born-tv.md) do not guarantee constant scalar width. Common compatibility remains open.
* **TIMING.** The [population median](j20-timing-median-round-composition.md) with free instructions, failure $`1/m`$ and $`L=\lceil\log_2 m\rceil`$ needs $`\Theta_R(L^{1+2/(2R-1)})`$ users at fixed batch count $R$. Linear cost needs and permits $`\Theta(\log L)`$ batches. Intermediate uniform constants remain open.
* **VALUE.** [Testing against uniform](j20-value-spin-streaming-panel.md) takes $`\Theta(n^{5/4})`$ words even with immediate feedback on square-root panels. [Learning](j20-value-spin-panel-learning.md) costs $`\Theta(n^{9/2})`$ when the panel is set before each word. The lower bound for learning with immediate feedback is missing.
* **MIX and DEPEND.** Their separate results below still concern whole-word TV and visible quadratic components. The COINS comparison concerns physical site identities and leaves both results unchanged.

For the [general representation theorem](../../PROGRAM.md#general-representation-theorem), retain all four outcomes.

1. **Geometry.** MIX's [strict thresholds](j20-check-spectral-profile-limit.md) give one, $`\exp(\Theta(r))`$ or $`\exp(\Theta(n))`$ components for the split Gaussian profile. The middle regime gives polynomial or intermediate growth. Equality is open.
2. **Residual decomposition.** DEPEND's [absolute row bound](j20-depend-quartic-weak-pairs.md) gives $`\Theta(n^{15/16})`$ bits for the Gaussian quartic at TV one eighth. [Spectral width alone](j20-check-quartic-spectral-pairs.md) allows a power saving. Unrestricted cost is open.
3. **Access.** MIX's [quarter-energy hint](j20-mix-profile-partial-hint.md) suffices for polynomial training at $`\Theta(nr)`$ words and deployment using $`O(r)`$ bits. Efficient training without it is open. DEPEND's [product implementation](j20-depend-quartic-optimal-implementation.md) relies on rounded random input.
4. **Identifiability.** MIX's [flat profiles](j20-mix-learn-profile.md) identify the matrix modulo sign from the law. [Partial tables](j20-check-matched.md) can hide the cost. VALUE's [composite test](j20-check-spin-composite.md) rules out a direct extension of the uniform-null rate.

The [shared decoder transfer](j20-transfer.md) covers a single memory cut. The missing general implication is a checkable converse charging components reused across levels. The pair example here in fact loses all its distinguishing signal under a permutation-invariant report. Historical class obligations are unchanged.

## Verification and operating record

The [SYNTH comparison](j20-synth-pool-access-prior.md) distinguishes fixed categorical recovery in Scarlett–Cevher, Theorems 1–2, from these fresh counts. COINS used the conditional mask identity. That source comparison supplies no adaptive small-mass converse. Roughly two minutes of local comparison identified the exact two-time alias, the inverse and the deletion bound reused above. No new external search or priority claim. CHECK's [two-batch median test](j20-check-median-batch-price.md) remains separate. Independent review of (1) should attack the uniform filler bound in (2), summing reversals on the same history, and the short-time error on selecting a smaller duration in (5). Keep the question parked unless those steps fail or the data interface changes. No new Lean certification.

The board at revision 2729 records 539 completed entries, including administrative returns, and four unclaimed reservations. All six investigations, CHECK and SYNTH have zero active leases. The seven post-cutoff returns from MIX, SYNTH, RANK, DEPEND, TIMING, VALUE and COINS are included. No new handoffs, assignments or closeout. The [tree](../../graph/research-tree.html) through aa1a1e1e1b9c1c49376332f53f0e7cc9adee9037 retains 3,538 decisions and 13,686 research commits. The [rebuild receipt](../search-checkpoints/rebuilds/2026-12-21T180000Z.json) pins the Lean search.

### First day of supervision

The preceding 24 hours of slot logs contain 46 reserve receipts and 24 alignment receipts. The event calculation uses the full ten-hour admission window beginning December 20 at 17:49:40 UTC. There were 455 additions and 455 researcher claims, different sets because some reserves already existed and others were never used. Exclude supervisor retirements from the claims. For each recurring researcher, measure from the previous close or release to the next claim during admissions. Across 455 completed gaps the median was 47 seconds and the sum was 73,181 researcher-seconds. In 294 gaps the eventual ticket had yet to be added when its recipient returned. Time to those additions totaled 66,637 seconds. Replaying additions, releases, claims and closures within each family gives 52,006 seconds in 248 gaps with no open family ticket for at least part of the gap. These are inferred availability delays. Readiness to work, time spent on messages and whether every open reserve was suitable were unobserved. There is no direct measurement of idle labor. The final two seconds after CHECK returned without another claim are excluded.

One confirmed duplicate was the already covered two-batch test `j20-timing-median-batches`. Three SYNTH tasks were superseded before their intended transfer, covering rotations, reset coding and signed norms. The hidden-price test was parked after its proposed exponential regime was excluded. Two scope withdrawals are separate. The COINS spatial entailment check confirmed a prior implication without a duplicate deliverable.

Of the 24 alignment receipts, 19 were quiet. Four show a change to an existing test before the next hour, comparing those receipts with the subsequent handbacks. [TIMING](j20-timing-policy-status.md) narrowed the policy comparison, [MIX](j20-mix-parabola-threshold.md) corrected the mask argument, [DEPEND](j20-depend-spin-hidden-couplings.md) used the wider likelihood window and [MIX](j20-mix-learn-profile.md) used approximate tangent orthogonality. The last two receipts initially had pending uptake, now confirmed. The fifth was a new [VALUE application](j20-value-batches.md) of earlier RANK work. No primary redirect in these five remains unconfirmed. These observations support prompt evidence routing and prepared reserves during admissions. They do not establish the effect of a different clock.
