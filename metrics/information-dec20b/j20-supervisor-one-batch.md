# 16:00 UTC · Both exposure budgets in one batch

**Feedback is unnecessary for the two exposure bounds.** The [reviewed range](https://github.com/amcnamara/research-complexity/compare/c51a672afc736c21d5e17ad609e9681b19e44e53...449af8e8156155c684a815d89278e48e89e81f3b) adds the signed [two-batch construction](README.md#1500-utc--matching-the-short-exposure-bound). The [linked tree](../../graph/research-tree.html) records it through 449af8e8156155c684a815d89278e48e89e81f3b. The following supervisor argument changes COINS alone.

In the [issued two-pool experiment](j20-coins-pool-duration-cap.md), fix $`n`$ sites with masses summing to one, $`0\le p_i\le n^{-1/2}`$, hidden damping in $`[1,2]`$ and hidden efficiency in $`[1/2,3/4]`$. Each shot costs its integer duration and reports both counts of a chosen bipartition on fresh independent responses. A randomized schedule fixed before the first response achieves Wasserstein-1 error 0.05 for the mass-weighted law of negative log mass, with probability at least two thirds on every input. For all sufficiently large $`n`$ and $`\sqrt n\le T\le n`$, set $`d=\lfloor T/2\rfloor`$. On every path,

```math
 1\le t_i\le T,\qquad
 \sum_i t_i=O(n^3/T^2),\qquad
 \sum_{i:t_i\notin\{d,2d\}}t_i=O(n). \qquad (1)
```

The [total converse](j20-supervisor-pool-tradeoff.md) allows feedback. For sufficiently large fixed $`K`$ in the total budget $`Kn^3/T^2`$ and $`T\ge A(K)\sqrt n`$, the [simultaneous converse](README.md#what-changes-below-a-linear-cap) also forces $`\Omega_K(n)`$ exposure below $`T/3`$ on some input with constant probability, even together with success. Thus both orders match already in one batch in that range. The separate lower bound does not reach every cap down to $`\sqrt n`$.

## Estimating every candidate before selection

Keep the [grid, sample sizes and long shots](README.md#screen-with-long-shots-first) unchanged. For $`s=s_j=n\exp(B_0-jh)\lt T`$ the [existing pooled procedure](j20-coins-joint-pool-calibration.md#total-duration-and-error) is fixed in advance and costs $`O(n)`$ in total. At every remaining positive index draw $`m_j=\lceil(n/s)\delta_j^{-2}\rceil`$ independent uniform sites with replacement, where $`\delta_j=\delta/(1+j)^3`$. Preschedule the long shots at $`d,2d`$ for every draw. We need short estimates at times one and two, simultaneously to absolute error $`\delta_j/s`$. This implies the short part of (3) in the previous audit even for candidates later discarded.

Let $`D`$ be the distinct sampled positions at this index, and $`P_D=\sum_{a\in D}p_a`$. Deduplication is only for measuring short responses. Repeated draws keep all their multiplicities in the final average. As $`s\le e^{B_0}n`$,

```math
 \mathbb E P_D\le m_j/n\le C(1+j)^6/s,\qquad
 \Pr\left\{\exists j:\ P_D\gt B(1+j)^8/s_j\right\}
 \le (C/B)\sum_{j\ge1}(1+j)^{-2}. \qquad (2)
```

Here each $`D`$ refers to its own sample. Fix $`B`$ large enough to make (2) at most $`1/24`$. This mass bound enters only the analysis.

Use the [complete Hadamard cycles](j20-coins-seed-testing.md#transfer-by-equal-repetition) from the earlier COINS report design. Take the least power of two $`L\gt |D|`$ and distinct nonconstant columns indexed by $`a\in D`$. For rows $`r`$ and column indices $`u_a`$ written as binary vectors, set $`H_{ra}=(-1)^{r\cdot u_a}`$. For each short time use $`N`$ shots cycling through all rows, with $`N`$ the next multiple of $`L`$ at or above $`K_0s(1+j)^{15}`$. On row $`r`$ the designated pool consists of exactly the sampled sites with positive sign. Every outside site stays in the other pool. For an empty designated pool use any legal partition and the known count zero. A full pool can use the sum of both counts.

## Noise of the signed count

Fix the sampled positions and one of the two short times. Write $`q_a`$ for the site response probabilities. With $`C_l`$ the designated count at shot $`l`$ using row $`r_l`$, form

```math
 \widehat q_a=\frac2N\sum_{l=1}^N H_{r_l a} C_l,\qquad
 \mathbb E[\widehat q_a\mid D]=q_a,\qquad
 \mathrm{Var}(\widehat q_a\mid D)=
 \frac2N\sum_{b\in D}q_b(1-q_b). \qquad (3)
```

Indeed $`2\mathbf 1_{\{H_{rb}=1\}}=1+H_{rb}`$. Balance removes the constant and orthogonality leaves exactly one column. For the variance, each candidate contributes independent fresh bits to exactly half the shots. In particular the variance depends on the total response of the candidates, even for estimating one rare site.

The [short response expansion](j20-coins-joint-pool-calibration.md#the-third-observable) gives $`q_b\le C p_b`$. Split the centered statistic into independent terms for each shot and participating site, each bounded by $`2/N`$. On the mass event in (2), Bernstein gives

```math
 \Pr\{|\widehat q_a-q_a|\gt \delta_j/s\mid D\}
 \le 2\exp\left(-\frac{c N(\delta_j/s)^2}{P_D+\delta_j/s}\right)
 \le 2\exp(-c'K_0(1+j)).
```

Choose $`K_0`$ after $`B,\delta,h,B_0`$. A union bound over both times and at most $`C e^{jh}(1+j)^6`$ candidates per index gives additional failure at most $`1/24`$. The estimates share counts, so independence between estimates is unnecessary.

Rounding adds at most $`2m_j`$ shots per short time. Since $`s\ge T\ge\sqrt n`$, we have $`n/s\le s`$. The short duration is therefore at most $`C\sum_j s_j(1+j)^{15}=O(n)`$ on every schedule, even when the event in (2) fails. The long shots retain the previous bound $`O(n^3/T^2)`$.

## Why the same fit works

Run both screens only at decoding. The [exact finite-duration inverse](README.md#recovering-a-mass-from-the-two-long-shots) still gives error $`O(\delta_j/s)`$ on retained masses. Indeed the long screen gives $`p\ge c/s`$, the short screen gives $`p\le C/s`$, and the damping error $`O(\delta_j)`$ affects the long ratio by $`O(\delta_j(d/s+1/d))=O(\delta_j d/s)`$. This last equality uses $`s=O(d^2)`$. Off the simultaneous event use fixed fallbacks for undefined ratios.

The screen decisions can be correlated across draws. The proof in [the cost comparison](README.md#paying-only-for-retained-draws) uses independence only for the oracle average before screening. The plug-in error on the good event is bounded draw by draw by $`C\delta_j p`$, then averaged with the original multiplicities. Its restricted expectation after multiplying by $`n`$ is at most $`C\delta_j`$. The weighted fit hence loses at most $`1/6`$ probability as before. Add $`1/12`$ for long-shot failure and $`1/24+1/24`$ for (2) and short-shot noise. There is no budget abort. This proves (1).

**Boundary tests.** Omitting the all-positive row leaves nonzero cross terms already with two columns of order four. Including the whole population in the short sign cycles instead of just the candidates would give variance $`\Theta(1/N)`$ at uniform masses, requiring order $`n^2`$ shots for this unbiased statistic to have root mean square error $`O(1/n)`$. The restricted set has bounded size at any fixed grid index and attains that precision with $`O(n)`$ shots. Neither example is a lower bound against other estimators.

<details>
<summary>Reproduce 5,460 exact count checks and 551 budget checks</summary>

The finite tests convolve each row's count law, including repeated positions in the input list and zero mass. The dyadic budgets omit fixed design constants. The asymptotic analysis is by hand.

```python
from itertools import product
from fractions import Fraction as F

def sign(r,i):
    return (-1)**((r&i).bit_count())

def check(ids,prob):
    # Deduplicate physical sites, then use one full cycle.
    sites = sorted(set(ids))
    L = 1 << len(sites).bit_length()
    p = [prob[a] for a in sites]
    mu = [0]*len(p)
    var = F(0)
    for r in range(L):
        H = [sign(r,i+1) for i in range(len(p))]
        law = [F(1)]
        for z,q in zip(H,p):
            if z > 0:
                law = [(1-q)*a+q*b for a,b in zip(law+[0],[0]+law)]
        m = sum(k*v for k,v in enumerate(law))
        var += 4*sum((k-m)**2*v for k,v in enumerate(law))/L**2
        for i,z in enumerate(H):
            mu[i] += 2*z*m/L
    assert mu == p
    assert var == 2*sum(q*(1-q) for q in p)/L
    lookup = dict(zip(sites,mu))
    assert all(lookup[i]==prob[i] for i in ids)

tests = 0
prob = [F(0),F(1,2**20),F(1,16),F(1,3)]
for m in range(1,7):
    for ids in product(range(4),repeat=m):
        check(ids,prob)
        tests += 1

# A two-column cycle with the all-positive row dropped.
assert sum(sign(r,1)*(sign(r,2)>0) for r in range(1,4)) == -1
budgets = 0
for b in range(4,33):
    n = 2**(2*b)
    for j in range(b+1):
        s = n//2**j
        m = (n//s)*(1+j)**6
        L = 1 << min(n,m).bit_length()
        goal = s*(1+j)**15
        N = L*((goal+L-1)//L)
        assert goal <= N <= 3*goal and N%L==0
        budgets += 1
print(tests,budgets)
```

</details>

## Program comparison at 16:00 UTC

The [previous audit](README.md#program-comparison-at-1500-utc) supplies the baselines. All six investigations retain separate handbacks.

* **Sequential realization · RANK.** [Two-state compilation](j20-check-compile.md) still attains $`O(\log^2 N)`$ width. [Separate cut fits](j20-check-born-tv.md) cannot ensure constant scalar width. Compatibility across cuts remains unresolved.
* **Reusable information · COINS, TIMING and VALUE.** Equation (1) removes feedback for both COINS budgets while retaining random choices before measurement. The [population median handback](j20-timing-median-round-composition.md) with free instructions and failure $`1/m`$ gives $`\Theta_R(L^{1+2/(2R-1)})`$ users at fixed $`R`$ batches and $`\Theta(\log L)`$ batches at linear cost for $`L=\lceil\log_2 m\rceil`$. On square-root panels, [testing against uniform](j20-value-spin-streaming-panel.md) takes $`\Theta(n^{5/4})`$ words even with immediate feedback. [Learning](j20-value-spin-panel-learning.md) takes $`\Theta(n^{9/2})`$ with panels chosen before each word. A learning converse with immediate feedback remains open.
* **Geometry · MIX.** The [strict Gaussian thresholds](j20-check-spectral-profile-limit.md) give matching counts of one, $`\exp(\Theta(r))`$ and $`\exp(\Theta(n))`$ quadratic components. The middle regime includes polynomial and intermediate growth. Equality remains open.
* **Residual decomposition · DEPEND.** The [quartic rate](j20-depend-quartic-weak-pairs.md) under absolute row sums at most one quarter is $`\Theta(n^{15/16})`$ bits at TV one eighth. [Vanishing spectral width](j20-check-quartic-spectral-pairs.md) permits a power saving. The unrestricted optimum remains open.
* **Accessibility · MIX and DEPEND.** A [quarter-energy hint](j20-mix-profile-partial-hint.md) gives polynomial training with $`\Theta(nr)`$ words and [sampling](j20-check-profile-deployment.md) with $`O(r)`$ bits. Efficient training without the hint is open. The [quartic sampler](j20-depend-quartic-optimal-implementation.md) assumes random rounded input.
* **Identifiability · MIX and VALUE.** [Flat profiles](j20-mix-learn-profile.md) identify the matrix up to sign from the full law. [Matched partial tables](j20-check-matched.md) can hide representation cost. A [composite null](j20-check-spin-composite.md) obstructs extension of the fair-null threshold.

The [shared decoder comparison](j20-transfer.md) covers one memory cut. The [general representation theorem](../../PROGRAM.md#general-representation-theorem) still needs a computable converse allowing components shared across levels. Equation (3) depends on access to persistent sites and independent fresh responses, so it supplies no such converse. Historical class obligations are unchanged.

## Verification and publication at 16:00 UTC

Roughly one minute of local comparison identified the earlier COINS Hadamard construction and its [Acharya–Sun precedent](https://arxiv.org/pdf/1905.11888v1#page=7). The reused step is orthogonal recovery. Its earlier private response model does not supply (2) or the count variance in (3). SYNTH's [pool comparison](j20-synth-pool-access-prior.md) keeps exact site access separate. CHECK's [median audit](j20-check-median-batch-price.md) concerns a different experiment. No new external search or priority claim. Independent review should test the shared noise and reuse of duplicate positions in (3), plus the earlier finite-duration inverse and adaptive converse. The one-batch question can be parked unless one of these steps fails.

The scheduled slot was reacquired after a host clock jump expired the initial lease before edits. The reviewed revision was unchanged. Board revision 2729 records 539 completed tickets and four unclaimed reservations. No active leases across the six investigations, CHECK and SYNTH. Late TIMING, VALUE and COINS returns are included. No new handoffs, tickets, duplicate assignments or redirects. Admissions remain closed and the final prompt retains closeout. The [rebuild receipt](../search-checkpoints/rebuilds/2026-12-21T160000Z.json) pins the Lean search.
