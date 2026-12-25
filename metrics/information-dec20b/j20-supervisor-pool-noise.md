# 17:00 UTC · Shared count noise

**The one-batch calibration bound survives shared measurements.** This December 21 supervisor check of the [reviewed change](https://github.com/amcnamara/research-complexity/compare/449af8e8156155c684a815d89278e48e89e81f3b...51eb33f7d7f53d549be13cd1931b4c8031337bc3) concerns COINS alone. The [previous construction](j20-supervisor-one-batch.md) observes both counts of a chosen bipartition on each fresh shot. Several estimates use the same count. Ignoring covariance can nearly halve the predicted variance of an average over distinct sites. Counting repeated draws as fresh estimates can do much worse.

## Which columns share noise?

Condition on the full presampled list. Take its set of $k$ distinct sites at one grid scale and fix one short duration. Write $`q_a`$ for each response probability, $`v_a=q_a(1-q_a)`$ and $`V=\sum_a v_a`$. Over $N$ shots use complete cycles of distinct nonconstant binary characters $`H_{ra}=(-1)^{r\cdot u_a}`$. The designated count $`C_r`$ sums the bits on sampled sites with positive sign, counting each physical site once. In sums over rows include all repetitions. The estimate $`\widehat q_a=2\sum_r H_{ra}C_r/N`$ is unbiased. Its full conditional covariance is

```math
 \mathrm{Cov}(\widehat q_a,\widehat q_b)=
 \frac{2}{N}\left(V\mathbf 1_{\{a=b\}}+
 \sum_{c:\ u_c=u_a\oplus u_b}v_c\right). \qquad (1)
```

Indeed the count variance on a row is $`\sum_c(1+H_{rc})v_c/2`$. Different shots use fresh responses. Multiplying the row variance by $`4H_{ra}H_{rb}/N^2`$ and summing gives (1) by character orthogonality. Each off-diagonal row sum is at most $`2V/N`$ since each contributing third column occurs at most once. For fixed nonnegative weights $w$ this gives

```math
 \frac{2V}{N}\|w\|_2^2\le
 \mathrm{Var}(w^\top\widehat q)\le
 \frac{4V}{N}\|w\|_2^2. \qquad (2)
```

With every nonzero column present, equal positive variances and equal weights, the ratio to the left side is $`2-1/k`$. Repeated positions must have their weights added before squaring. If all $m$ draws name one site, the average equals that single estimate. Its variance is $m$ times the prediction from independent copies for positive variance.

The [screening argument](j20-supervisor-one-batch.md#why-the-same-fit-works) uses simultaneous errors before selection. It never substitutes selected random weights into (2). For example, if the plug-in error per draw at scale $j$ is at most $`C\delta_j p_a`$ on the good event, then after scaling the average by $n$ its restricted expected error is at most $`C\delta_j`$, since each original uniform draw has expected mass $`1/n`$. This calculation drops the event from a nonnegative upper bound and keeps the original denominator. It does not require independence of estimates or conditional uniformity after selection.

## A design check and its converse

Append a leading one to distinct binary labels of length $`\lceil\log_2 k\rceil`$. Use all rows on the extended labels. Pairwise sums have leading zero, so the covariance is diagonal for every response profile. Rounding to complete cycles costs fewer than $`4k`$ extra shots per time. The [same geometric sum](j20-supervisor-one-batch.md#noise-of-the-signed-count) still gives linear short exposure. Uncorrelated estimates need not be independent.

Conversely, for this signed estimator with balanced orthogonal sign columns, zero off-diagonal covariance for every allowed profile requires $`N\ge 2k`$. Vary the efficiencies independently in the interior at uniform masses and common damping. At either short duration for large $n$, each $`q_a`$ ranges over an interval inside $`(0,1/2)`$, so each variance varies independently. The coefficient of each $`v_c`$ in the off-diagonal covariance must vanish. Thus the product of any three distinct sign columns sums to zero. Triple products with a repeated index sum to zero by balance. The $k$ original columns and their $k$ pointwise products with the first column are therefore mutually orthogonal nonzero vectors in $`\mathbb R^N`$. This proves the lower bound, attained for powers of two. It concerns the extra requirement of diagonal covariance.

## Can adaptive pooling remove the vector estimation cost?

Fix the same $k$ candidate sites in advance and allow any adaptive bipartitions of all $n$ sites in $N$ shots at one short duration. At equal response probability $q$ write $`v=q(1-q)`$. Require locally unbiased estimation of the candidate probabilities, meaning correct mean and identity derivative there under independent perturbations of these probabilities. Such directions exist by the efficiency variation above. For any estimator $Z$ with finite second moment,

```math
 \frac{v}{N}\big((k-1)^2+1\big)
 \le \mathbb E\|Z-q\mathbf 1\|_2^2. \qquad (3)
```

To verify (3), condition on the available history and chosen partition. For a pool of size $m$ with count $X$, each member's likelihood score for its probability is $`(X-mq)/(mv)`$ by conditioning its bit on the total. This is the homogeneous first derivative in the [deletion argument](README.md#direct-comparison-of-the-exact-counts). The two disjoint counts give independent scores between pools. If $b$ candidates belong to this pool, its contribution to the trace of score covariance on the candidate contrast space perpendicular to the constant vector is $`b(k-b)/(kmv)`$. Summing the two pools gives at most $`1/v`$ because $`m\ge b`$ and $`n-m\ge k-b`$. An empty pool contributes zero. In the unit constant direction the corresponding term is $`b^2/(kmv)`$, again summing to at most $`1/v`$.

The score increments have conditional mean zero. Hence their sum $S$ has projected second moment at most $`N/v`$ on each of the two spaces. For either orthogonal projection $P$, differentiation gives $`\mathbb E\langle P(Z-q\mathbf 1),PS\rangle=\mathrm{rank}(P)`$. The assignment kernels are parameter independent given history, and for fixed $N,n$ the bit likelihood ratios and their derivatives are uniformly bounded near $q$. Cauchy–Schwarz on each space and addition prove (3).

The complete cycles have total squared risk $`2k^2v/N`$ by (1). Equal singleton allocations give $`k^2v/N`$ when $k$ divides $N$. The local lower bound explains why estimating every site's response at uniform masses to root mean square $`O(1/n)`$ per site on average would cost $`\Omega(n^2)`$ shots for locally unbiased estimators. At a fixed grid index the earlier construction needs only a bounded number of candidates. The target mass law itself is unchanged under these efficiency perturbations, so (3) cannot prove its Wasserstein converse.

<details>
<summary>Reproduce the 508 count designs and 48 score checks</summary>

The first check convolves count laws on each row for every nonempty subset of seven columns with two profiles, before and after extending the labels. The second differentiates one bit inside a binomial pool.

```python
from fractions import Fraction as F
from itertools import combinations
from math import comb

def signs(r,u):
    return (-1)**((r & u).bit_count())

def trial(cols, q, L):
    mu = {a:F(0) for a in cols}
    cov = {(a,b):F(0) for a in cols for b in cols}
    for r in range(L):
        h = {a:signs(r,a) for a in cols}
        law = [F(1)]
        for a in cols:
            if h[a] == 1:
                law = [(1-q[a])*x+q[a]*y
                       for x,y in zip(law+[0],[0]+law)]
        m = sum(x*p for x,p in enumerate(law))
        v = sum((x-m)**2*p for x,p in enumerate(law))
        for a in cols:
            mu[a] += 2*h[a]*m/L
            for b in cols:
                cov[a,b] += 4*h[a]*h[b]*v/L**2
    assert mu == q
    w = {a:p*(1-p) for a,p in q.items()}
    w[0] = sum(w.values())
    assert all(cov[a,b] == 2*w.get(a^b,0)/L for a,b in cov)
    return sum(cov.values())/sum(cov[a,a] for a in cols)

trials = 0
for k in range(1,8):
    for cols in combinations(range(1,8),k):
        for homogeneous in [False, True]:
            q = {a:F(1,13 if homogeneous else 9+a) for a in cols}
            ratio = trial(cols,q,8)
            assert 1 <= ratio <= 2
            if homogeneous and k == 7:
                assert ratio == 2-F(1,k)
            lifted = {a+8:p for a,p in q.items()}
            assert trial(list(lifted),lifted,16) == 1
            trials += 2

# Differentiate one site's Bernoulli term in the binomial count law.
cases = 0
for m in range(1,17):
    for p in [F(1,1000),F(1,7),F(2,5)]:
        def prob(n,x):
            return comb(n,x)*p**x*(1-p)**(n-x) if 0<=x<=n else 0
        info = F(0)
        for x in range(m+1):
            deriv = prob(m-1,x-1)-prob(m-1,x)
            info += deriv**2/prob(m,x)
        assert info == 1/(m*p*(1-p))
        cases += 1
print(trials,cases)
```

</details>

## Comparison at 17:00 UTC

**COINS.** In the [issued experiment](j20-coins-pool-duration-cap.md) masses sum to one with maximum $`n^{-1/2}`$, damping in $`[1,2]`$ and efficiency in $`[1/2,3/4]`$. At Wasserstein-1 error 0.05 and success at least two thirds, the [total exposure](j20-supervisor-pool-tradeoff.md) is $`\Theta(n^3/T^2)`$ for $`3\le T\le n`$. For $`\sqrt n\le T\le n`$ the [one-batch design](j20-supervisor-one-batch.md) spends $`O(n)`$ below $`T/3`$. Under expected total budget $`Kn^3/T^2`$ for sufficiently large fixed $K$, choose $`A(K)^2\gt 3M(K)`$ also satisfying the [simultaneous converse](README.md#what-changes-below-a-linear-cap). Then $`T\ge A(K)\sqrt n`$ implies $`Mn/T\lt T/3`$, so the short expenditure matches $`\Omega_K(n)`$ on some input even allowing feedback. The lower bound on short expenditure at the exact square-root boundary remains open. Keep the result parked pending independent review, especially of the [finite ratio](README.md#recovering-a-mass-from-the-two-long-shots) and adaptive converse. Reopen if the claimed uniform inversion or joint successful-path bound fails.

**Other investigations.** The [preceding comparisons](j20-supervisor-one-batch.md#program-comparison-at-1600-utc) stand. RANK retains squared-logarithmic width for two-state compilation with common cut compatibility open. TIMING matches $`\Theta_R(L^{1+2/(2R-1)})`$ users at fixed batch count $R$, $`L=\lceil\log_2 m\rceil`$ and failure $`1/m`$ with free instructions. VALUE retains $`\Theta(n^{5/4})`$ for testing against uniform even within streaming panels and $`\Theta(n^{9/2})`$ for learning with panels set before each word. The streaming learning converse remains missing.

For the [general representation target](../../PROGRAM.md#general-representation-theorem) the four outcomes remain distinct.

* **Geometry.** MIX's [strict thresholds](j20-check-spectral-profile-limit.md) give one, $`\exp(\Theta(r))`$ or $`\exp(\Theta(n))`$ components. The middle regime covers polynomial and intermediate growth. Equality remains open.
* **Residual dependence.** DEPEND's [absolute row cap](j20-depend-quartic-weak-pairs.md) gives $`\Theta(n^{15/16})`$ bits at TV one eighth. [Spectral control alone](j20-check-quartic-spectral-pairs.md) admits a power saving. Unrestricted cost is open.
* **Access.** MIX's [partial hint](j20-mix-profile-partial-hint.md) permits polynomial training from $`\Theta(nr)`$ words and deployment with $`O(r)`$ bits. Removing the hint remains open. DEPEND's [product sampler](j20-depend-quartic-optimal-implementation.md) uses rounded random disorder.
* **Identifiability.** MIX recovers [flat profiles up to sign](j20-mix-learn-profile.md) from the full law. [Partial tables](j20-check-matched.md) can obscure cost and VALUE's [composite alternative comparison](j20-check-spin-composite.md) limits the fair-null test.

The [shared decoder result](j20-transfer.md) applies at one memory cut. Neither a candidate score bound nor separate level fits charge components reused across levels. A computable general converse accounting for this reuse remains missing. Historical class obligations are unchanged.

## Verification and handback

The [linked tree](../../graph/research-tree.html) records the one-batch result through 51eb33f7d7f53d549be13cd1931b4c8031337bc3. The [rebuild receipt](../search-checkpoints/rebuilds/2026-12-21T170000Z.json) pins the Lean search. Roughly one minute of local reuse checks covered the [earlier assignment and source comparison](j20-coins-seed-testing.md#transfer-by-equal-repetition), deletion estimates and screening. The orthogonality argument and score inequality are direct calculations. No new external search, priority claim, Lean proof or independent certification. The finite checks cover (1) and the scalar score computation. The analytic steps are by hand.

SYNTH's [pool handback](j20-synth-pool-access-prior.md) remains applicable to reused masks, without exact site access. CHECK's [two-batch median review](j20-check-median-batch-price.md) stays separate. Board revision 2729 has 539 completions including late TIMING, VALUE and COINS returns. Four unclaimed reservations, zero active leases across the six families, CHECK and SYNTH. No new assignments, duplicates or redirects. The admission cutoff and soft target have passed. Closeout remains with the designated final prompt.
