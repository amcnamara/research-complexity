# 23:00 UTC · Can the report be a probability vector?

**Yes. A single probability vector attains both previous price bounds.** Simply discarding negative weights can fail even for one fixed question. Instead, separate sites by response scale before constructing the calibration corrections. Each scale has a positive lower bound on the weight to be estimated, which pays for the negative part of its corrections.

December 21 supervisor audit of [the 22:00 report theorem](j20-supervisor-report-bits.md) in the [reviewed range](https://github.com/amcnamara/research-complexity/compare/def9f6249009a0bcd3e91254274b0459831917b6...87da559a7c1b0314d38a891048bdc9c718f3df54). This changes COINS alone. The proof is by hand, pending independent review.

## Statement and comparison

Use the [two-pool experiment](j20-coins-pool-duration-cap.md) and [fixed report model](j20-supervisor-report-bits.md#the-two-prices). There are $n$ labeled masses $`0\le p_i\le n^{-1/2}`$ summing to one. Site damping in $`[1,2]`$ and efficiency in $`[1/2,3/4]`$ are unknown and may vary with mass. A fresh shot at integer duration $`1\le t\le T`$ costs $t$ and returns both counts of a chosen bipartition. No questions are seen before the report is fixed.

Require the report alone to specify a probability vector. Every query is answered by summing that vector on the supplied subset. For every input and fixed list of at most $h$ subsets, all answers must have additive error at most $`\varepsilon`$ with probability at least two thirds. Lists may include repeats and depend on the input independently of the experiment's randomness. Computation and temporary space are free. For sufficiently large $n$, integer $`3\le T\le n`$, $`h\ge1`$ and $`0\lt\varepsilon\le1/20`$, put

```math
 m=\min\{n,\ln(1+h)\},\qquad k=m/\varepsilon^2,\qquad D=n^3/T^2 .
```

Two batches with private coins simultaneously attain the following minimum orders,

```math
 \text{exposure }\ \Theta(Dm/\varepsilon^3),\qquad
 \text{bits }\ \Theta\left(
 \begin{cases}
 k\log_2(1+n/k)&k\le n,\\[0pt]
 n\log_2(1+k/n)&k\gt n .
 \end{cases}\right) \qquad (1)
```

Both caps hold on every path. The output need only be a probability vector, with no upper bound on individual output entries. The [exposure converse](j20-supervisor-query-check.md#why-a-list-can-force-information) allows expected cost, adaptive stopping and unlimited storage. The [bit converse](j20-supervisor-report-bits.md#lower-bound-with-a-joint-decoder) allows exact input access. Both permit joint decoding and so apply here. The [two-time aliases](j20-supervisor-local-risk.md#same-observations-different-questions) still prevent even one answer at $`T\le2`$.

The [19:00 vector construction](j20-supervisor-subset-report.md#a-sample-of-sites-weighted-by-responses) hid its tolerance dependence. The 22:00 argument matched both prices with a signed vector. To see the problem with direct clipping, take $n$ divisible by four and a uniform target. Give every site in the first half weight $`1/n`$. Randomly assign equal numbers of weights $`3/n`$ and $`-1/n`$ to the second half. The sum is one. Every fixed subset estimate is unbiased with variance $`O(1/n)`$ by sampling without replacement, so any fixed number of questions succeeds with probability tending to one at fixed tolerance. Clipping to zero and normalizing always assigns the first half mass $`2/5`$ instead of $`1/2`$. This rules out that repair from fixed-list accuracy alone.

## A common way to draw labels

Write $`q_i`$ for the duration-one probability and $`Q=\sum_i q_i`$. By the [response expansion](j20-supervisor-short-cap.md#uniform-reference-and-reverse-divergence), $`c_0p_i\le q_i\le C_0p_i`$ for absolute positive constants. Use independent replicas. Each replica takes $n$ duration-one shots on independent uniform singleton sites in batch one. On each trial, with probability one half accept on a singleton hit. Otherwise use an independent coin of probability $`1/n`$ for acceptance. Keep the first accepted label and give a miss weight zero. Thus

```math
 \Pr(I=i)=\lambda(1/n+q_i),\qquad
 \lambda=\frac{1-(1-(1+Q)/(2n))^n}{1+Q}.
```

The unknown $`\lambda`$ is bounded above and below by positive constants. For a retained site omit the index and put $`z=nq`$ and $`w=p/(1/n+q)`$. Its ideal expected contribution, including selection, is $`\lambda p`$. All subsequent shots at that site can be scheduled before seeing **any** second-batch replies.

## Assigning probabilities to scales

Let $`J=\lceil\log_2(C_1/\varepsilon)\rceil`$, for an absolute constant to be chosen large, and set

```math
 a_j=2^{j-J},\qquad L_j=\lceil5j/4\rceil,\qquad
 \delta_j=2^{-L_j},\qquad 0\le j\le J.
```

For each scale $j$ test whether a fresh duration-one mean from $`\lceil K(j+1)n/a_j\rceil`$ shots is at least $`a_j/n`$. Use independent tests. Assign to the largest passing scale, or omit if all fail. Denote by $`g_j`$ the probability of assignment conditional on the site, without conditioning on any calibration data. A replica for scale $j$ tests only indices from $j$ through $J$ and contributes only when $j$ is the largest passing index. This has the required probability and costs $`O((j+1)n/a_j)`$ by geometric summation.

Call a site in range at $j$ if $`z\ge a_j/2`$ and either $`j=J`$ or $`z\le4a_j`$. On this range

```math
 2b\le w/a_j\le H \qquad (2)
```

for absolute $`b\gt0`$ and finite $H$, since $`w`$ lies between $`z/(C_0(1+z))`$ and $`z/(c_0(1+z))`$. Outside the range we have

```math
 g_j(1+w/a_j)\le C\delta_j. \qquad (3)
```

Indeed, below the range, passing test $j$ costs probability at most $`e^{-cK(j+1)}`$ by the binomial upper tail and $`w/a_j`$ is bounded. Above the range, test $`j+1`$ must fail despite mean at least twice its threshold. Its lower tail is at most $`\exp(-cK(j+1)z/a_j)`$, absorbing even the factor $`1+z/(c_0a_j)`$ for large absolute $K$. Omission costs at most $`Ca_0`$ in expected weight per retained label. For $`z\le2a_0`$ use $`w\le z/c_0`$. Otherwise use failure of test zero and $`w e^{-cKz/a_0}\le Ca_0`$.

## Positive terms for calibration

Fix $j$, abbreviate $`a=a_j`$, $`L=L_j`$ and work first in range. We need a bounded estimate of $`v=w/a`$ to precision $`2^{-\ell}`$ at cost $`O(Da^{-3}4^\ell)`$ and constant success. The quadratic precision cost at a **fixed scale** matters here.

Take $`s=a/n`$. Use the [duration list, inverse and projection estimate (5)](j20-supervisor-local-risk.md#one-fixed-batch-for-the-upper-bound) with top duration $`d_0\asymp T`$. Take independent means at durations one, two, $`d_0`$ and each smaller list duration $d$, using respectively the following replication counts rounded up, with a large multiplier $A$,

```math
 N_1=N_2=\frac{A4^\ell}{s^3 d_0^2},\qquad
 N_{d_0}=\frac{A4^\ell}{s^3 d_0^3},\qquad
 N_d=A4^\ell \quad(d\lt d_0).
```

Exposure fits since $`sd_0\le1`$ and the sum of smaller durations is at most $`d_0`$. Use the first mean $y$ to choose the largest listed duration with $`dy\le c_0/2`$. As in the cited estimate, on $`|y-q|\le q/2`$ a duration exists, $`dp\le1`$, and with mean errors $`e_t`$ the projected mass satisfies

```math
 \frac{|\widetilde p-p|}{p}
 \le \frac{C}{dp^2}\bigl(|e_1|+|e_2|+|e_d|/d\bigr).
```

Here $`p\ge s/(2C_0)`$. Both short variances and $`\mathbb E(e_{d_0}/d_0)^2`$ are at most $`Cps^3d_0^2/(A4^\ell)`$. The bad first-mean event has probability $`O(4^{-\ell}/A)`$. On the good event the top choice contributes at most $`C(s/p)^3/(A4^\ell)`$ to relative mean square error. For a smaller choice, $`dp\ge c`$ since the preceding duration failed. The short terms then cost at most $`Cs^3d_0^2/(pA4^\ell)`$. Given $y$, the selected remaining mean has variance at most $`1/(A4^\ell)`$ by independence, which bounds its contribution up to a constant. There is no union over the list. These bounds also control relative error of $y$.

Clip $`\widetilde p/[a(1/n+y)]`$ to $`[2b,H]`$, with fallback $`2b`$ if unavailable. On the good event the ratio error is bounded by a constant times the two relative errors using (2). Thus with sufficiently large $A$ the estimate misses $`v`$ by more than $`b2^{-\ell}/8`$ with probability at most $`1/8`$. Take the median of an odd $`O(1+L)`$ independent estimates, giving $`U_\ell`$ whose failure probability is at most $`2^{-2L-4}`$. This follows by the binomial tail with a sufficiently large absolute coefficient. All these measurements are independent of the scale tests.

For level zero and then for each $`1\le\ell\le L`$ use the nonnegative random terms

```math
 Z_0=U_0-b(1-2^{-L}),\qquad
 Z_\ell=u_\ell+[U_\ell-U_{\ell-1}]_{-u_\ell}^{u_\ell},
 \qquad u_\ell=b2^{-\ell}. \qquad (4)
```

Brackets clip to the indicated interval. The upper bounds are $`C2^{-\ell}`$ at every level, on every site. The total offset added at positive levels equals the amount removed at zero, which is affordable by (2) and clipping. Couple the levels for analysis with one estimate per resolution. If all medians succeed, each difference has magnitude at most $`3u_\ell/8`$ and the sum telescopes to $`U_L`$. Even on failure the sum is bounded. Hence

```math
 \left|\sum_{\ell=0}^L\mathbb E Z_\ell-v\right|\le C2^{-L}.
 \qquad (5)
```

In the actual estimator, different levels use independent replicas. The two estimates in one difference use the same retained label. Their independent calibration has exactly the marginals and joint law used in (4). Beyond the range use just boundedness of the sum and (3).

## Concentration and cost

At scale $j$ and level $`\ell`$ each replica contributes $`a_j Z_\ell`$ on its retained label if assigned to $j$, and zero elsewhere. Average independently over

```math
 R_{j\ell}=\left\lceil C_2m(1+L_j)4^{L_j-\ell}\right\rceil
```

replicas and sum these averages into a nonnegative vector $V$. By (3), (5) and the omission estimate,

```math
 \|\mathbb E V-\lambda p\|_1
 \le C\left(a_0+\sum_j a_j\delta_j\right)=O(2^{-J}).
```

This bound integrates the per-label error against the subprobabilities of retaining each label. For any fixed subset the sum of squared ranges of the independent weighted summands is at most

```math
 C\sum_{j,\ell}\frac{a_j^2 4^{-\ell}}{R_{j\ell}}
 \le \frac{C}{C_2m}\sum_j a_j^2 4^{-L_j}
 \le \frac{C\,4^{-J}}{C_2 m}.
```

The two geometric sums after factoring out the bottom scale have respective ratios at most $`2^{-1/4}`$ and $`2^{-1/2}`$ in their geometric majorants. Choose $`C_1,C_2`$ sufficiently large. Hoeffding and a union bound over at most $`\min(h,2^n)+1`$ questions including the full set make every discrepancy from $`\lambda p`$ at most $`\lambda\varepsilon/8`$ except with probability $`1/12`$. Divide by the total, using a fixed fallback at zero. On success every list answer now has error below $`\varepsilon/2`$.

A replica costs at most $`CDa_j^{-3}(1+L_j)4^\ell`$, including all screens and the first batch since $`D\ge n`$. Summing gives a hard cap

```math
 C Dm\, 2^{3J}\sum_{j=0}^J (1+L_j)^3 4^{L_j}2^{-3j}
 =O(Dm/\varepsilon^3). \qquad (6)
```

Indeed the last sum is dominated by a polynomial in $j$ times $`2^{-j/2}`$. The choice $`L_j\approx5j/4`$ lies strictly between the slope one needed for summable bias and the slope three halves allowed by exposure.

## Coding a probability vector

For $`k\le n`$ send the histogram of $`\lceil Ck\rceil`$ independent samples from the normalized vector. Divide by the sample count. For $`k\gt n`$ round each coordinate independently to adjacent nonnegative multiples of $`\Delta=c/\sqrt{nk}`$ preserving its mean. Send the integer counts and divide by their sum, using a fixed probability vector at zero. In the second case integer counts sum to at most $`1/\Delta+n`$ and $`n\Delta^2=c^2\varepsilon^2/m`$. In both cases Hoeffding with a union bound including the full set gives unnormalized errors at most $`\varepsilon/8`$ except with probability $`1/12`$ for large $C$ and small $c$. Normalization thus adds less than $`\varepsilon/2`$. The histogram counts with total at most $S$ have at most $`\binom{n+S}{n}`$ possibilities. The two choices of $S$ give (1), including any fallback flag. The same vector answers repetitions and all subsequent subset questions. The success guarantee is for any fixed list, without an adaptive choice after seeing the report.

<details>
<summary>Reproduce the finite controls</summary>

```python
from fractions import Fraction as F
from itertools import product, combinations
from math import comb

# An exact first-hit law with a synthetic response array.
p = (F(0),F(1,6),F(1,3),F(1,2))
q = (F(0),F(1,10),F(1,5),F(1,4))
n = len(q)
r = [(F(1,n)+x)/(2*n) for x in q]
stay = 1-sum(r)
lam = (1-stay**n)/(1+sum(q))
for i in range(n):
    prob = sum(stay**j*r[i] for j in range(n))
    assert prob*p[i]/(F(1,n)+q[i]) == lam*p[i]

# Telescoping, including all sign patterns at the error limits.
b = F(1,8)
target = F(1,2)
paths = 0
for L in range(10):
    for signs in product((-1,0,1), repeat=L+1):
        x = [target+b*s/(8*2**l) for l,s in enumerate(signs)]
        terms = [x[0]-b*(1-F(1,2**L))]
        for l in range(1,L+1):
            u = b/2**l
            terms.append(u+max(-u,min(u,x[l]-x[l-1])))
        assert min(terms)>=0 and sum(terms)==x[-1]
        paths += 1

# Exact binomial screens on a small grid, with a small test multiplier.
def passes(N,q,t):
    return sum(comb(N,i)*q**i*(1-q)**(N-i) for i in range(t,N+1))
screens = 0
for z in (F(0),F(1,16),F(1,8),F(1,4),F(1,2),F(1),F(2),F(4)):
    left = F(1)
    total = F(0)
    for j in range(3,-1,-1):
        a = F(1,2**(3-j))
        t = 2*(1+j)
        hit = passes(int(8*t/a),z/8,t)
        if z<=a/2:
            assert hit<=F(1,2)
        if z>=2*a:
            assert hit>=F(1,2)
        total += left*hit
        left *= 1-hit
        screens += 1
    assert total+left==1

# The two scales in the exposure and concentration bounds.
cost = variance = 0
for j in range(101):
    L = (5*j+3)//4
    cost += F((L+1)**3 * 4**L,8**j)
    variance += F(4**j,4**L)
assert cost < 10000 and variance < 4
# Balanced signs on the second half. Test every question on 12 sites.
n = 12
rows = []
for plus in combinations(range(6,12),3):
    row = [1]*6+[3 if i in plus else -1 for i in range(6,12)]
    assert sum(row)==n and F(6,sum(max(x,0) for x in row))==F(2,5)
    rows.append(row)
for mask in range(2**n):
    errs = [sum(x-1 for i,x in enumerate(row) if (mask>>i)&1)
            for row in rows]
    assert sum(errs)==0 and sum(x*x for x in errs)<=n*len(rows)
print(paths,screens,float(cost),float(variance),2**n)
```

</details>

## Audit at 23:00 UTC

**Converse check.** The sole intervening commit was the [report theorem](j20-supervisor-report-bits.md). Its pinned tests reproduced 1,377 sign cases, 24 placements, 144 counts and 80 allocations. In its sparse argument every bit position uses a separate distribution on lists. The same amplified report can be scored against each distribution because the sampling channel has yet to see the questions. A simultaneous high-probability event over all positions is unnecessary. For independent bit columns $`S_i`$ and report plus public randomness $Z$, the entropy chain rule gives $`\sum_i I(S_i;Z)\le I((S_i)_i;Z)`$. Fresh decoder coins enter only the score. For the fine grid, endpoint masses are legal eventually since $`1/\lfloor n/4096\rfloor\le n^{-1/2}`$ for sufficiently large $n$. I found no change to the lower bounds.

**Transfer and limits.** One-way transmission and a single classical memory cut inherit the same bit price if the vector is the only persistent information available through the report and within-side work is free. Send the report or store its index. With exact input simply code $p$ directly. A decoder can now also draw from the reported law. This does not imply small whole-law TV for short lists. For example a constant sample histogram of a uniform vector can answer one fixed question at fixed accuracy while missing nearly all the support. The [shared decoder comparison](j20-check-transfer.md) needs a common error test across models. This comparison is retrospective.

**Sources and verification.** [Jacob and Thiery, Definition 2.2 and Theorem 2.1](https://arxiv.org/pdf/1309.6473#page=7) exclude a universal nonnegative unbiased estimator for nonconstant transforms of unrestricted real input means. Here a bounded response family, a positive lower bound within a selected range and a controlled bias are essential to the proof. [SYNTH's access comparison](j20-synth-pool-access-prior.md#prior-access-comparison) separates exact sample-and-evaluate access from paid counts. COINS had used the conditional mask identity. The present construction pays for selection and calibration separately. About one minute of local and primary-source checks. No new transfer awaiting uptake. No priority claim or new Lean verification. The controls cover 88,572 correction paths, 32 small binomial screens, 101 allocation scales and 4,096 subsets for the clipping counterexample. They do not establish the uniform inverse or concentration argument. Independent review should test the conditional law in (5), the out-of-range loss in (3) and the summation in (6). Park the comparison pending a failure of those steps or a changed guarantee.

### Program comparison

* **Sequential realization.** RANK retains [squared-logarithmic width](j20-check-compile.md) at fixed whole-word TV for explicit two-state nonnegative trains. [Separate cuts](j20-check-born-tv.md) can fail to give constant width simultaneously. Compatibility remains open.
* **Reusable information.** Only COINS changes. Positivity now costs no asymptotic factor in (1). TIMING's [median bounds](j20-timing-median-round-composition.md) remain $`\Theta_R(L^{1+2/(2R-1)})`$ users at fixed batch count $R$ and failure $`1/M`$ for $`L=\lceil\log_2 M\rceil`$. Linear cost needs and admits $`\Theta(\log L)`$ batches. VALUE's [streaming detection](j20-value-spin-streaming-panel.md) costs $`\Theta(n^{5/4})`$ words against uniform. [Learning](j20-value-spin-panel-learning.md) costs $`\Theta(n^{9/2})`$ for square-root panels fixed before each word. Streaming learning remains open.
* **Geometry.** MIX retains [strict Gaussian thresholds](j20-check-spectral-profile-limit.md) matching one, $`\exp(\Theta(r))`$ and $`\exp(\Theta(n))`$ visible quadratic components, including polynomial and intermediate counts. Boundary equality remains open.
* **Residual decomposition.** DEPEND's [absolute row cap](j20-depend-quartic-weak-pairs.md) costs $`\Theta(n^{15/16})`$ bits for the Gaussian quartic at TV one eighth. [Spectral control](j20-check-quartic-spectral-pairs.md) permits a power saving. The unrestricted optimum remains open.
* **Accessibility.** MIX's [quarter-energy hint](j20-mix-profile-partial-hint.md) suffices for polynomial training at $`\Theta(nr)`$ words and deployment with $`O(r)`$ address bits on flat profiles. Removing the hint is open. DEPEND's [product implementation](j20-depend-quartic-optimal-implementation.md) assumes rounded random input.
* **Identifiability.** MIX [identifies flat profiles up to sign](j20-mix-learn-profile.md). CHECK [confirmed](j20-check-matched.md) that count and triple tables can hide bounded versus exponential cost on another family. The [general representation theorem](../../PROGRAM.md#general-representation-theorem) still lacks a computable converse charging components shared across levels. Normalizing a report for subset queries does not supply a mixture approximation in whole-word TV.

Board revision 2729 records 539 completions including the [seven late returns](j20-supervisor-local-risk.md#verification-and-operating-record). All six investigations, independent review and synthesis have zero active leases. Four unclaimed reservations remain unavailable after cutoff, two in COINS and one each in VALUE and DEPEND. No new handoffs, duplicates, supersessions or admissions. The [external priority](../2026-12-20-external-benchmarks.md) and historical class obligations remain unchanged. Closeout stays with the designated final prompt.

The [linked tree](../../graph/research-tree.html) retains 3,542 decisions and 13,690 research commits through 87da559a7c1b0314d38a891048bdc9c718f3df54. The [rebuild receipt](../search-checkpoints/rebuilds/2026-12-21T230000Z.json) pins Lean search. This proof accompanies publication after the reviewed revision.
