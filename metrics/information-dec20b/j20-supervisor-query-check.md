# 21:00 UTC · Does joint decoding reduce exposure?

**Seeing the whole list at decoding gives no improvement in the order of exposure.** For the [two-pool experiment](j20-coins-pool-duration-cap.md), the cost of accuracy multiplies the cost of reuse even when the tolerance tends to zero. This December 21 audit tests the [19:00 converse](j20-supervisor-subset-report.md) in the [reviewed range](https://github.com/amcnamara/research-complexity/compare/aa5b8adfd703f7def1c6d11a973d308dbdb03ea2...da0f69f9ef82269ba27f03477e08d3374b477ba4). Only COINS changes. This is a hand proof with finite controls, pending independent review.

## Statement

Use the same persistent $n$ labels, masses $`0\le p_i\le n^{-1/2}`$ summing to one, damping in $`[1,2]`$ and efficiency in $`[1/2,3/4]`$. Both nuisance parameters may depend on the site and mass. Each fresh shot reports the counts on both sides of a chosen bipartition at one integer duration $`1\le t\le T`$ and costs $t$. The [site equation](j20-coins-pool-duration-cap.md) gives independent bits conditional on the design and input.

The experiment produces a report $Z$ before learning any questions. For each input and each fixed list of at most $h$ subsets, require all answers to approximate $`p(A)=\sum_{i\in A}p_i`$ within $`\varepsilon`$ with probability at least two thirds. The list can depend on the input but is independent of the data and coins given that input. Repetitions are allowed. The decoder may see the whole list and answer jointly. Report storage, coins and computation are free.

For all sufficiently large $n$, uniformly over $`0\lt\varepsilon\le 1/20`$, $`3\le T\le n`$ and integers $`h\ge1`$, the minimum worst-case expected exposure is

```math
 \Theta\left(\frac{n^3}{T^2\varepsilon^3}
            \min\{n,\ln(1+h)\}\right). \qquad (1)
```

The lower bound permits adaptive acquisition and stopping. The upper bound has two batches, a hard cap and a single answer function of $Z$ and the individual question. It uses signed corrections and a median, so no simultaneous probability vector is asserted for short lists. At saturation [labeled recovery](j20-supervisor-local-risk.md) gives such a vector. With $`T\le2`$ the [exact aliases](j20-supervisor-local-risk.md#same-observations-different-questions) already forbid a single fixed query.

## Why a list can force information

The previous noisy-probe proof factored conditional list success over queries. Joint decoding invalidates that step. Instead generate a random collection of possible inputs and ask every question needed to distinguish pairs in the collection. **Independence of acquisition from the collection given the true input** is the restriction that remains essential.

Take $`b=\lfloor n/10\rfloor`$ blocks of nine sites. In each block independently choose a uniform four-element heavy set. With $`a=20\varepsilon/(9b)`$, use these mass and efficiency pairs,

```math
 \left(\tfrac{9}{11}a,\tfrac34\right)
 \quad\text{and}\quad
 \left(\tfrac{27}{22}a,\tfrac12\right)
 \qquad\text{on light and heavy sites respectively}.
```

Use damping $`3/2`$ everywhere. Each block has mass $`9a`$ and every varying site has $`\eta p=27a/44`$. Divide the remaining $`1-20\varepsilon`$ equally among the remaining sites and give them efficiency one half. Zero fillers are legal. Even the largest mass is at most $`10/n`$ for large $n$. All inputs have the same log spectrum.

### Information in the report

Write $S$ for the block choices and $B$ for the exposure bound. The [one-deletion calculation](j20-supervisor-local-risk.md#information-per-shot) extends to replacement of a whole block and gives

```math
 I(S;Z)\le\sum_j I(S_j;Z\mid S_{-j})\le C a^3 T^2 B . \qquad (2)
```

Here are details for the change in hypotheses. On any history put $`u=ta`$, bounded above by two for large $n$. The two varying-site response probabilities are between $`cu`$ and $`\min(Cu,1/2)`$ and differ by $`O(u^2)`$ by the matching first term and the [slow root bound](j20-supervisor-local-risk.md#a-family-with-a-fixed-spectrum). Reveal the filler counts separately for this upper bound on divergence. Their laws agree, so consider just a pool of $k$ varying sites. Empty pools contribute zero. Change at most nine coordinates in succession. A single change costs at most $`C u^3/k`$ in chi-square divergence by one deletion. The likelihood ratios between intermediate and final laws are bounded by a constant, first for the bits by the response bounds on at most nine sites and then for their counts by averaging. Thus one may replace each chi-square denominator by the final law at constant cost. Squaring the telescoping sum costs at most a further factor nine. At most $k$ blocks touch this pool.

Sum both pool KL bounds over all block replacements, averaging each new block choice independently. The total per shot is $`O(u^3)`$. Use the chain rule on the same source histories and $`\sum t^3\le T^2\sum t`$, padding after stopping and passing to the limit. Independence of blocks gives the first inequality in (2), and convexity of KL in its reference bounds each conditional information by the averaged replacement divergence. Acquisition randomness may be included in $Z$.

### A random set of alternatives

Two independent inputs have expected TV distance between their labeled vectors equal to

```math
 b\,a\left(\tfrac{27}{22}-\tfrac9{11}\right)
          \frac{4\cdot5}{9}
 =20\varepsilon\,\frac{10}{99}\gt 2\varepsilon. \qquad (3)
```

Indeed count the sites heavy only in the first input. The strict inequality matters. Balanced pairs with multipliers $`4/5,6/5`$ give mean distance exactly $`2\varepsilon`$ even if they carry the full $`20\varepsilon`$ mass. There is then no strict margin for this test. In (3) the independent block counts are bounded by four, so Hoeffding gives probability at most $`e^{-c n}`$ of distance at most $`2\varepsilon`$, uniformly in the tolerance after dividing by $a$.

Draw a table $W$ of $M$ independent candidates with this prior. Choose an independent uniform row $J$ and use $`S=W_J`$ as the true input. For every pair of rows put on the list the set of sites where the earlier row has larger mass. The difference on that question is the TV distance. Take $`M=\min\{1+\lfloor\sqrt h\rfloor,\lfloor e^{cn/4}\rfloor\}`$. The list fits and all pairs separate with probability at least $`1-M^2e^{-cn}`$. The protocol works for each fixed realization of the input and list. Given $W$ and the answers, choose the unique row consistent to tolerance if it exists. For large $n$ this recovers $J$ with probability at least $`3/5`$.

The experiment sees neither the table nor the index. Since the report law depends on them only through $S$,

```math
 I(S;Z)=I(W,J;Z)\ge I(J;Z\mid W)
 \ge \ln M-H_2(2/5)-(2/5)\ln(M-1), \qquad (4)
```

where $`H_2`$ denotes binary entropy in nats. The last inequality follows by conditioning on the decoding error indicator and then bounding the number of wrong choices. Fresh decoder coins carry no information given $W$ and $Z$. The right side is positive even for $`M=2`$ and is $`\Omega(\ln M)`$ uniformly. Equations (2)–(4) imply the lower bound. They also require $`\Omega(\min\{n,\ln(1+h)\})`$ fixed report bits when the report is the only information passed. This is only a lower bound on storage.

## Paying for accuracy once

Write $`D=n^3/T^2`$ and $`q=q_1`$ for a site's one-time success probability. We have $`c_0p\le q\le C_0p`$. A uniform draw plus a random number of successful draws will give site $i$ expected multiplicity $`1/n+q_i`$. This makes the ideal weight $`w=p/(1/n+q)`$ bounded and avoids dividing by a tiny hit probability. The following squared-error estimate makes a multilevel Monte Carlo construction possible.

### Single-site second moment

At resolution $`0\lt\rho\le1`$ spend $`O(D\rho^{-3})`$ on fresh singleton shots at a specified site. In the [fixed schedule and inverse (4)–(5)](j20-supervisor-local-risk.md#one-fixed-batch-for-the-upper-bound) set the internal threshold to $`s=\rho/n`$, the accuracy parameter to $`\rho`$ and the replication factor to one. In detail use the top duration $`d_0\asymp T`$ and its halving list as there. At times one and two take $`1/(s^3d_0^2)`$ shots each, at $`d_0`$ take $`1/(s^3d_0^3)`$ shots and at each smaller list duration take $`\rho^{-2}`$, rounding up. These fit the cost since $`d_0s\le\rho`$. Let $`y=\widehat q_1`$, $`e_t=\widehat q_t-q_t`$. Select the largest listed $d$ with $`dy\le c_0/2`$ by $y$ alone. Use the ratio projection and clip the fitted mass to $`[0,2y/c_0]`$, returning zero when $`y=0`$ or no duration qualifies.

For the resulting $`\widetilde p`$ we claim

```math
 \mathbb E[(\widetilde p-p)^2+(y-q)^2]
 \le C\rho^2(p+1/n)^2. \qquad (5)
```

Each short mean has variance at most $`Cps^3d_0^2\le Cp\rho^3/n`$. For $`p\lt s`$ use clipping, which bounds the mass error squared in expectation by $`C(p^2+ps^3d_0^2)\le Cs^2`$. Otherwise on $`|e_1|\gt q/2`$ the absolute mass error is at most $`C|e_1|`$ by clipping. On the good event a duration exists for all large $n$ since the shortest is bounded. There $`dp\le1`$ and the [inverse estimate](j20-supervisor-short-cap.md#why-two-observations-fail-and-three-work) gives

```math
 |\widetilde p-p|\le \frac{C}{dp}
 (|e_1|+|e_2|+|e_d|/d).
```

For $`d=d_0`$ the last term inside parentheses has second moment at most $`Cps^3d_0^2`$ before selection, using $`q_{d_0}\le C d_0 p`$. Dropping the selection indicator after squaring costs at most $`Cs^3/p\le Cs^2`$ for the entire bound in this case. For $`d\lt d_0`$ the preceding larger duration failed, hence $`dp\ge c`$. The short terms use their unconditional second moments. Conditional on $y$, the selected remaining mean is fresh with variance at most $`\rho^2`$, so the last term contributes at most $`C\rho^2p^2`$. There is no factor counting durations. This proves (5).

Set $`\widehat w=\widetilde p/(1/n+y)`$, bounded by $`2/c_0`$. The exact relation
$`(1/n+q)(\widehat w-w)=\widetilde p-p+(q-y)\widehat w`$
and (5) imply $`\mathbb E(\widehat w-w)^2\le C\rho^2`$ at every site.

### Two batches and a common report

In the first batch of each replica put one uniform site on a list, then take $n$ independent duration-one shots at independently uniform singleton sites. Add the singleton site on each success, keeping all repeats. The number of entries is $`K=1+\mathrm{Bin}(n,\sum_i q_i/n)`$, with uniformly bounded second moment. For a subset $A$ the sum of ideal weights on its entries has expectation exactly $`p(A)`$.

At level $`j\ge0`$ sum the estimated weights at resolution $`2^{-j}`$ over entries in $A$, calling this $`Y_j(A)`$. All calibration data come from the second batch. Against the ideal sum on the same list, conditional mean square error is at most $`CK^2 4^{-j}`$ by (5) and Cauchy–Schwarz. At positive levels form the difference $`Y_j-Y_{j-1}`$ on the **same** list with fresh calibration for each resolution. At zero use $`Y_0`$. The resulting level variable has second moment at most $`C4^{-j}`$, including level zero. Independent lists within a difference could leave order-one variation even with exact weights.

Take $`L=\lceil\log_2(C_1/\varepsilon)\rceil`$ and independently average $`N_j=2^{\lceil5(L-j)/2\rceil}`$ replicas per level. Add these averages. The expectations telescope because the list distribution is common across levels. Bias is at most $`C2^{-L}`$. Variance and expected cost obey

```math
 C\sum_{j=0}^L 4^{-j}/N_j=O(4^{-L}),\qquad
 CD\sum_{j=0}^L N_j 8^j=O(D8^L). \qquad (6)
```

Each sum after division by its last scale is bounded by a geometric sum with ratio $`2^{-1/2}`$. The cost includes first-batch shots since $`D\ge n`$. For sufficiently large absolute $`C_1`$ each fixed query fails with probability below $`1/16`$. Repeat independently an odd $`O(\min\{n,\ln(1+h)\})`$ times with a sufficiently large coefficient. Use the median for each question, clipping to the unit interval. A binomial tail and a union bound over at most $`\min\{h,2^n\}`$ distinct questions give simultaneous failure below $`1/6`$. After all first batches, if the planned total cost exceeds six times a uniform expectation bound, return a fixed fallback instead of running the second batch. Markov adds at most $`1/6`$ failure. This proves (1) with a hard cap.

The same report answers any fixed question individually. Choosing a worst question after inspecting the report with knowledge of the input requires the simultaneous all-subsets bound. Revealing questions **before acquisition** would let the channel depend on $W$, invalidating (4). No lower bound for that variant follows here.

<details>
<summary>Reproduce the finite checks</summary>

```python
from fractions import Fraction as F
from itertools import combinations
from functools import lru_cache

# All pairs of four-heavy configurations of a nine-site block.
low, high = F(9,11), F(27,22)
assert low*F(3,4) == high*F(1,2)
states = list(map(frozenset, combinations(range(9),4)))
tot = 0
for a in states:
    assert 4*high+5*low == 9
    for b in states:
        assert len(a-b)==len(b-a)
        tot += len(a-b)
assert (high-low)*tot/(9*len(states)**2)==F(10,99)>F(1,10)
assert F(1,2)*(F(6,5)-F(4,5))/2==F(1,10)

# Count comparison with several simultaneous changes. The Bernoulli
# means below are synthetic and have a gap of order u squared.
@lru_cache(None)
def law(k,h,u):
    out = [F(1)]
    for j in range(k):
        p = u/4 + (j<h)*u*u/8
        out = [(1-p)*x+p*y for x,y in zip(out+[0],[0]+out)]
    return out
count = 0
for u in (F(1),F(1,8),F(1,128)):
    for k in range(1,10):
        for i in range(k+1):
            for j in range(k+1):
                d = sum((p-q)**2/q for p,q in zip(law(k,i,u),law(k,j,u)))
                assert d <= 10*u**3/k
                count += 1

# Multiplicity includes repeats. Each replica has one uniform site
# and n further independent singleton shots.
p = [F(0),F(1,6),F(1,3),F(1,2)]
q = [F(0),F(1,8),F(1,6),F(1,8)]
n = len(p)
for mask in range(1<<n):
    ans = mass = 0
    for i in range(n):
        if mask>>i&1:
            w = p[i]/(F(1,n)+q[i])
            ans += (F(1,n)+q[i])*w
            mass += p[i]
    assert ans == mass

for L in range(1,101):
    N = [2**((5*(L-j)+1)//2) for j in range(L+1)]
    assert sum(k*8**j for j,k in enumerate(N)) <= 6*8**L
    assert sum(F(1,4**j*k) for j,k in enumerate(N)) <= F(4,4**L)
print(len(states)**2,count,1<<n,L)
```

</details>

## Program comparison at 21:00 UTC

Only the [subset-report audit](j20-supervisor-subset-report.md) entered the reviewed range. Its fixed-accuracy upper bound and individual-query converse are consistent with (1). The pinned Python controls reproduced 402 coupling cases, 255 supports and 256 correction tests. The new checks cover 15,876 block pairs, 1,152 synthetic count comparisons, 16 weighted sets and 100 allocations. They do not certify the physical inverse, uniform probability bounds or asymptotics.

* **Sequential realization.** RANK retains the [checked compiler](j20-check-compile.md) for explicit two-state nonnegative trains with squared-logarithmic width at fixed whole-word TV. [Separate complex cut fits](j20-check-born-tv.md) can fail to give constant width simultaneously. General compatibility remains open.
* **Reusable information.** COINS replaces a tolerance-dependent constant by $`\varepsilon^{-3}`$ and allows joint decoding. TIMING retains [fixed-round median bounds](j20-timing-median-round-composition.md) of $`\Theta_R(L^{1+2/(2R-1)})`$ users at failure $`1/m`$ and $`\Theta(\log L)`$ batches at linear cost for $`L=\lceil\log_2 m\rceil`$. VALUE's [streaming test](j20-value-spin-streaming-panel.md) against uniform needs $`\Theta(n^{5/4})`$ words. Its [learning result](j20-value-spin-panel-learning.md) needs $`\Theta(n^{9/2})`$ on square-root panels chosen before each word. The streaming learning converse is open.
* **Geometry.** MIX retains [checked strict Gaussian thresholds](j20-check-spectral-profile-limit.md) for flat rank $r$ plus a diffuse residual. One, $`\exp(\Theta(r))`$ and $`\exp(\Theta(n))`$ visible quadratic components suffice and match the strict lower regimes. The middle case includes polynomial and intermediate counts. Equality cases remain open.
* **Residual decomposition.** DEPEND's [absolute row bound](j20-depend-quartic-weak-pairs.md) costs $`\Theta(n^{15/16})`$ bits at TV one eighth for the Gaussian quartic. [Spectral control alone](j20-check-quartic-spectral-pairs.md) saves a power. Unrestricted cost remains open.
* **Accessibility.** For MIX's [flat profile](j20-mix-profile-partial-hint.md), a quarter-energy hint gives polynomial training on $`\Theta(nr)`$ words and deployment with $`O(r)`$ address bits. Efficient fitting without the hint remains open. DEPEND's [product implementation](j20-depend-quartic-optimal-implementation.md) uses rounded random input.
* **Identifiability.** MIX's [matrix inverse](j20-mix-learn-profile.md) holds up to sign. CHECK's [matched count and triple tables](j20-check-matched.md) permit bounded versus exponential cost even with exact observations on that different family.

The [general representation theorem](../../PROGRAM.md#general-representation-theorem) still lacks a checkable converse accounting for components shared across levels. The [checked finite-channel transfer](j20-check-transfer.md) preserves mean row TV as joint TV for a prescribed prefix law at one cut. The candidate-table argument above transfers an information requirement to report bits by data processing. Its exposure conversion needs independent blocks with cheap replacements under every allowed measurement. No such bound for general collective levels follows from a factorization at one cut. This comparison is retrospective. The [external benchmark](../2026-12-20-external-benchmarks.md) and class obligations are unchanged.

## Verification and operating record

About one minute of local comparison covered the deletion estimate, inverse schedule, earlier noisy questions and [SYNTH's pool access comparison](j20-synth-pool-access-prior.md#prior-access-comparison). COINS had used the conditional mask identity. Here every identity and weight is acquired by paid singleton measurements. No direct mass oracle is assumed. No new external search, duplicate assignment, independent certification, Lean proof or priority claim. The argument uses standard entropy and multilevel estimation methods. An independent reader should attack the common-source history sum in (2), the information conditioning in (4) and the selected-duration variance in (5). Park this test unless one fails or acquisition is allowed to see the questions.

Revision 2729 records 539 completions including administrative returns and the [seven late handbacks](j20-supervisor-local-risk.md#verification-and-operating-record). All six investigations, independent review and synthesis have zero active leases. Four unclaimed reservations remain unavailable after cutoff, two in COINS and one each in VALUE and DEPEND. No new returns, redirects, proposals, supersessions or admissions. The [first-day cadence assessment](j20-supervisor-local-risk.md#first-day-of-supervision) stands. Closeout remains with the designated final prompt.

The [linked tree](../../graph/research-tree.html) retains 3,540 decisions and 13,688 research commits through da0f69f9ef82269ba27f03477e08d3374b477ba4. Its [dated receipt](../search-checkpoints/rebuilds/2026-12-21T210000Z.json) pins the Lean search. The present proof accompanies this publication and lies beyond that reviewed commit.
