# 00:00 UTC · How much does a hidden partition cost?

**One balanced partition, disclosed after the report is fixed, can force the full cost of an exponential list of questions.** Ask for the mass of every union of cells. Both measurement and storage have matching upper bounds even for arbitrary hidden classes of the same VC dimension. If the partition is known to the encoder, the storage price drops to the price of coding its cell masses.

December 22 UTC audit of the [positive report](j20-supervisor-positive-report.md) in the [reviewed range](https://github.com/amcnamara/research-complexity/compare/87da559a7c1b0314d38a891048bdc9c718f3df54...d02449f56b042bafd7560d98c90820dc4ac0b832). This changes COINS alone. The proofs are by hand and await independent review.

## Model and bounds

Use the [issued two-pool experiment](j20-coins-pool-duration-cap.md). There are $n$ persistent sites with masses $`0\le p_i\le n^{-1/2}`$ summing to one. Arbitrary site damping in $`[1,2]`$ and efficiency in $`[1/2,3/4]`$ are unknown. Each fresh shot costs its integer duration between one and $T$ and returns both counts on a chosen bipartition.

A fixed-length report carries all input-dependent information to a decoder. Public coins independent of the input are allowed. Temporary space and work are free. After acquisition reveal a class of subsets of the sites of VC dimension at most $d$. This means it cannot realize every trace on any $`d+1`$ sites. For each input and each such class fixed independently of all measurement and protocol randomness given the input, require simultaneous additive error at most $`\varepsilon`$ on all its masses with probability at least two thirds. Joint decoding is allowed. The encoder knows $d$. Repeats need no extra work with the common vector below.

For sufficiently large $n$, $`3\le T\le n`$, $`1\le d\le n`$ and $`0\lt\varepsilon\le1/20`$, set $`D=n^3/T^2`$ and $`k=d/\varepsilon^2`$. The minimum orders are

```math
 \text{exposure }\ \Theta(Dd/\varepsilon^3),\qquad
 \text{report bits }\ \Theta\left(
 \begin{cases}
 k\log_2(1+n/k)& k\le n,\\[0pt]
 n\log_2(1+k/n)& k\gt n .
 \end{cases}\right) \qquad (1)
```

Two batches with private coins attain both hard caps and give one probability vector. The exposure converse permits expected cost, adaptive stopping and unlimited storage. The storage converse permits exact knowledge of $p$. For $`T\le2`$ the [two-time aliases](j20-supervisor-local-risk.md#same-observations-different-questions) already preclude a single subset answer.

For **each** $`d=10q`$ with $`1\le q\le n/40960`$, both lower bounds hold even when the only possible classes are all unions of the cells of one hidden partition into $d$ cells of sizes differing by at most one. Its VC dimension is exactly $d$. A site per cell is shattered, whereas sites sharing a cell cannot be separated. One may even supply the cell sizes in advance, ordering the larger cells first. For a probability vector this loss equals TV of the induced cell masses.

The earlier list theorem gives (1) for unrestricted lists of length $`2^d`$. Such lists can encode arbitrary pairwise distinguishing tests. Unions of cells require **one common partition** for all those tests. Conversely, a VC class can have far more than $`2^d`$ members. All prefixes of an unknown ordering already give $`n+1`$ sets at dimension one. Formula (1) is a worst case over hidden classes. It need not hold for each known class.

## Upper bound without a factor for the number of sites

Use the [positive construction](j20-supervisor-positive-report.md#concentration-and-cost) with its parameter $m$ set to $d$. Here is the uniform estimate replacing each finite union bound. Suppose independent nonnegative vectors $`Y_i`$ each put mass at most $`b_i`$ on at most one random site. Write $`R^2=\sum_i b_i^2`$. For a fixed class $`\mathcal A`$ as above,

```math
 \mathbb E\sup_{A\in\mathcal A}
 \left|\sum_i (Y_i(A)-\mathbb E Y_i(A))\right|
 \le C R\sqrt d. \qquad (2)
```

To verify this, subtract independent copies within the supremum by Jensen. Swap each pair by a fair sign and use the triangle inequality. It suffices to bound twice the expected supremum with coefficients $`\sigma_i Y_i(A)`$ for independent fair signs $`\sigma_i`$. Condition on the vectors. Ignore zeros. Give the site of each atom weight equal to its squared mass divided by the sum of all squared masses, adding weights at repeated sites. Call this distribution $\mu$. The all-zero case is immediate. In the distance $`\rho(A,B)=\sqrt{\mu(A\triangle B)}`$ the signed increments have moment generating functions at argument $t$ at most $`\exp(t^2 R^2\rho(A,B)^2/2)`$ by the product of hyperbolic cosines.

A radius $u$ net has log size at most $`Cd\ln(2/u)`$ for $`0\lt u\le1`$. Indeed take a maximal separated family of size $`M\ge2`$. On $`s=d+\lceil3\ln(M)/u^2\rceil`$ independent draws from $\mu$, the probability of any colliding pair of traces is at most $`M^2e^{-su^2}\lt1`$. Thus $`M\le(es/d)^d`$ by [Sauer's bound](j20-mix-reports.md). With $`x=\ln(M)/d`$ this gives $`x\le1+\ln(2+3x/u^2)`$, hence the claim by $`\ln(2+3x)\le x/2+C`$. This elementary bound suffices. [Haussler, Theorem 1](https://www.cs.columbia.edu/~djhsu/coms4995-s20/haussler-packing.pdf#page=2) gives a sharper packing estimate for normalized Hamming distance. Repeated coordinates handle rational site weights.

Start with one set at radius one and telescope nearest representatives at radii $`2^{-j}`$ until the traces are exact on the atoms. The first absolute sum costs at most $R$ in expectation. Consecutive representatives are within $`3\cdot2^{-j}`$ and the number of possible links is at most $`\exp(Cd(j+1))`$. Taking the maximum of both signs using the exponential moment bound costs $`CR2^{-j}\sqrt{d(j+1)}`$ at level $j$, by minimizing the log count divided by $t$ plus the variance proxy times $`t/2`$. Summing proves (2). The full set can be included separately at expected cost at most $R$.

The pinned construction has $`R^2\le C4^{-J}/(C_2d)`$ before normalization and bias in total absolute mass $`O(2^{-J})`$ against $`\lambda p`$, with $`2^{-J}\le\varepsilon/C_1`$ and $`\lambda`$ bounded below. Each independent replica is one such atom including its averaging factor. Choose large absolute constants and use Markov in (2) to make all errors including the total at most $`\lambda\varepsilon/8`$ except with probability $`1/12`$. This gives normalized errors below $`\varepsilon/2`$. For [coding](j20-supervisor-positive-report.md#coding-a-probability-vector), condition on that vector. Histogram sampling at size $`\lceil Ck\rceil`$ gives $`R^2\le1/(Ck)`$. In the fine regime subtract each deterministic lower grid endpoint before applying (2) to independent roundings. The random increments have $`R^2\le n\Delta^2=c^2/k`$. The same reasoning with large $C$ and small $c$ gives error below $`\varepsilon/2`$ including normalization except with probability $`1/12`$. Exposure and count coding are unchanged. No measurement knows the class.

## Exposure forced by one partition

Set $`d=10q`$, $`u=\lfloor n/(10q)\rfloor`$ and $`b=qu`$. Use the [nine-site prior and information estimate (2)](j20-supervisor-query-check.md#information-in-the-report) with $b$ blocks, $`a=20\varepsilon/(9b)`$, four heavy sites per block and all other sites outside the blocks sharing the remaining mass equally. This changes only the block count by a constant factor. There are at least $b$ fillers and $`b\asymp n`$, so the cap holds eventually, $`Ta=O(1)`$ and the same deletion estimate gives for the physical heavy sets $S$, report $Z$ including public coins and worst expected exposure $B$,

```math
 I(S;Z)\le C a^3 T^2 B . \qquad (3)
```

Here the physical heavy sets must be independent uniform four-subsets. Merely repeating an unknown heavy set on many blocks would invalidate that premise.

Divide the blocks into $q$ groups of $u$. Draw a table of candidate rows, each with one independent uniform four-subset of nine **logical positions** per group. Choose a hidden uniform row. In each physical block independently apply a fresh uniform permutation of nine positions to its group's logical pattern. Conditional on the table and chosen row, the physical heavy sets are independent uniform, as required. Keep all permutations hidden during measurement.

For each group make nine cells, one per logical position, collecting its physical site across the $u$ blocks. Use $q$ additional cells for fillers. Give every cell $u$ places, then add the remaining $`n-10qu`$ places to distinct cells in a fixed order. Fill all spare places with fillers, including those in the first nine cells of a group. Their masses cancel in comparisons. The partition depends only on the permutations.

For two candidate rows the maximum discrepancy over unions of these cells equals

```math
 \frac{10\varepsilon}{11q}\sum_{j=1}^q |H_j\setminus H'_j|, \qquad (4)
```

since the heavy minus light gap is $`9a/22`$. Here $`H_j,H'_j`$ are their logical four-subsets. The expected summand is $`20/9`$, so the expected discrepancy is $`200\varepsilon/99\gt2\varepsilon`$. The strict margin survives aggregation. Each summand is bounded by four. By Hoeffding the probability of failing strict separation is at most $`e^{-c q}`$ for an absolute $c$. For sufficiently large $q$ fix a table of $`\lfloor e^{cq/4}\rfloor`$ rows with all pairs separated by the union bound. For smaller $q$ use two rows with disjoint four-subsets in every group. In both cases log table size is $`\Omega(q)`$.

Given the permutations and table, any joint answers correct to tolerance identify the row by unique consistency. Write $W$ for the permutations and $J$ for the row, with table fixed. By independence of $W$ and $J$, the fact that the acquisition sees only $S$, and the [error-indicator argument](j20-supervisor-query-check.md#a-random-set-of-alternatives),

```math
 I(S;Z)=I(W,J;Z)\ge I(J;Z\mid W)=\Omega(q).
```

Giving $W$ to the row estimator is legal even if the actual decoder sees just the partition. The information can be entirely conditional on $W$. Combining with (3) proves the exposure claim.

## Storage forced by the same cell sizes

Write $`g=5q`$ and $`K=g/\varepsilon^2=k/2`$. Arrange the $`2g`$ cells in pairs. Use $r=gv$ independent symbols arranged in $g$ groups of $v$. In each group each symbol contributes mass to its pair of cells. A fresh independent sign for each symbol decides which way to orient its two sides. For two candidate strings differing at $s$ positions, suppose the discrepancies of the two cell masses in group $j$ are opposites, with first discrepancy $`X_j/(2r)`$ where

```math
 X_j=\sum_{i\in I_j} a_i\sigma_i,\qquad a_i\ge1/B .
```

Here $`I_j`$ indexes changed symbols in group $j$, $B$ now denotes a spacing parameter and all signs are fair and independent. We require $`B\varepsilon\le1/20`$ and, for $`v\ge2`$, $`B\varepsilon\sqrt v\le1/64`$.

If $`s\ge r/3`$, some union separates by strictly more than $`2\varepsilon`$ with probability at least $`1/12`$ over the random partition. Indeed the maximum discrepancy is $`Y/(2r)`$ with $`Y=\sum_j |X_j|`$. For $`v=1`$ this is at least $`1/(6B)`$. Otherwise by the fourth moment of a sign sum and interpolation, $`\mathbb E|X_j|\ge\|X_j\|_2/\sqrt3`$. Thus

```math
 \mathbb E Y\ge \frac{\sum_j \sqrt{|I_j|}}{B\sqrt3}
 \ge \frac{s}{B\sqrt{3v}},\qquad
 \|Y\|_2\le\sum_j\|X_j\|_2\le\sqrt3\,\mathbb E Y.
```

Paley–Zygmund gives $`Y\ge\mathbb E Y/2`$ with probability at least $`1/12`$. On that event $`Y/(2r)\ge1/(12B\sqrt{3v})\gt2\varepsilon`$.

This replaces the random-list step in the [joint decoder bound (2)](j20-supervisor-report-bits.md#recovering-symbols-from-report-bits). Amplify by a constant number of independent reports to failure at most $`10^{-5}`$ on the whole class using coordinate medians. For fixed amplified report and public coins, call a string good if the probability of joint success over orientations and decoder coins exceeds $`0.99`$. The true string is good except with probability at most $`0.001`$. Two good strings cannot differ on $`r/3`$ positions since their failures sum to at most $`0.02\lt1/12`$. Choosing any good string with arbitrary fallback gives expected error fraction below $`0.34`$. For independent uniform symbols from an alphabet of size $M$, the cited entropy estimate forces $`\Omega(r\log_2 M)`$ bits of information. This uses the same partition law for all candidates. We next ensure that the physical partition is balanced and that the answers for each symbol test depend only on those symbols.

* **Support.** Set $`v=\max(1,\lfloor\min(K,n)/(4096g)\rfloor)`$, $`u=\lceil\sqrt n/r\rceil`$ and $`b=\lfloor\log_2(n/(ru))\rfloor`$. For each of the $r$ symbols reserve $`2^b`$ disjoint blocks of $u$ sites. A uniform $b$-bit address chooses one occupied block with mass $`1/r`$ distributed uniformly. Remaining sites have zero mass. The placement fits, the cap holds, and $`b=\Theta(\log_2(1+n/r))`$ since $`ru`$ lies between $`\max(r,\sqrt n)`$ and twice that quantity and $`r\le n/4096`$. At any fixed bit position split the blocks of each symbol by that bit and orient the two halves independently into the group's pair. Each cell receives $`vu2^{b-1}\le\lfloor n/(2g)\rfloor`$ sites. Pad with zero sites to the fixed balanced sizes. Answers depend only on the tested column, with $`M=2`$, $`B=1`$ and changed coefficients one. The conditions on $v$ hold. Sum the information lower bounds over the independent address columns using the entropy chain rule on the same amplified report. This forces $`\Omega(rb)`$ bits.
* **Fine weights.** When $`K/n\ge1600`$ use $`v=\lfloor n/(4096g)\rfloor`$ and $`M=\lfloor\sqrt{K/n}/20\rfloor`$. Each symbol gives two sites of masses $`(1+x)/(2r)`$ and $`(1-x)/(2r)`$, where $x$ is uniform on the equally spaced $M$-point grid from minus one to one. The cap holds for large $n$ since $`r\ge n/8192`$. Orient each pair independently as above, then pad with zeros. Take $`B=M`$ since the coefficients are the absolute grid differences. Here $`M\varepsilon\sqrt v\le1/(20\sqrt{4096})`$. The information bound gives $`\Omega(n\log_2(1+K/n))`$ bits.

The support bound alone covers $`K/n\lt1600`$, including the transition to linear cost. Changing $K$ by a constant factor changes the price by at most a constant factor. For the general VC lower bound take $`q=\max(1,\lfloor d/40960\rfloor)`$ when $`d\ge10`$, using sufficiently large $n$. The resulting dimension $`10q`$ is at most $d$ and at least a constant times $d$. For $`d\lt10`$ use the previous single hidden subset converses. This proves (1).

## What early disclosure saves

For the same balanced partition family, reveal the partition **before** encoding. The bit price becomes $`\Theta(d\log_2(1/\varepsilon))`$. For the upper bound aggregate the positive estimate on the cells, with internal tolerance $`\varepsilon/2`$, and round the vector to a histogram of total $`\lceil 2d/\varepsilon\rceil`$ by distributing the deficit after rounding down to the largest fractional remainders. Each coordinate changes by at most one unit of the mesh. Counting histograms gives the claim at the previous exposure order. The vector may be spread uniformly within cells.

For the lower bound fix a partition and put cell masses $`(1\pm x_j)/(2g)`$ in pair $j$, spreading each uniformly within its cell. These meet the site cap because every cell has at least $`\lfloor n/(2g)\rfloor`$ sites. Take $x$ uniform on $`[-1,1]^g`$. Fix all coins. Inputs correctly answered by the same report have $`\ell_1`$ diameter at most $`4g\varepsilon`$ in $x$, by comparing all unions. Around any such input the ball of that radius occupies at most

```math
 (4g\varepsilon)^g/g!\le(4e\varepsilon)^g
```

of the cube by the simplex volume in each orthant. Summing over reports and averaging over coins gives the claimed lower bound, even with exact input. For fixed $d$ and fixed tolerance, early disclosure therefore permits constant bits while late disclosure costs order $`\log n`$. This comparison leaves the optimal exposure with early disclosure open.

<details>
<summary>Reproduce the discrete checks</summary>

```python
from itertools import combinations, product, permutations
from fractions import Fraction as F
from math import comb, isqrt

H = list(map(frozenset,combinations(range(9),4)))
gaps = [len(x-y) for x in H for y in H]
mean = F(sum(gaps),len(gaps))
assert mean == F(20,9) and mean*F(10,11) == F(200,99) > 2
assert F(20,10) == 2  # no margin at balanced pair mean
# Exact invariance of the hidden image, including a second input orbit.
for x in (H[0],H[-1]):
    tally = dict.fromkeys(H,0)
    for p in permutations(range(9)):
        tally[frozenset(p[i] for i in x)] += 1
    assert set(tally.values()) == {2880}

# Opposite bin differences and the separation bound, allowing zeros.
signs = list(product((-1,1),repeat=6))
cases = 0
for a in product((0,1,3),repeat=6):
    if sum(x!=0 for x in a)<2: continue
    values = []
    for row in signs:
        z = [sum(a[i]*row[i] for i in range(j,j+3)) for j in (0,3)]
        cells = (z[0],-z[0],z[1],-z[1])
        assert max(sum(x for i,x in enumerate(cells) if mask>>i&1)
                   for mask in range(16)) == sum(map(abs,z))
        values.append(sum(map(abs,z)))
    assert 3*sum(values)**2 >= len(values)*sum(x*x for x in values)
    assert 12*sum(2*v*len(values)>=sum(values) for v in values)>=len(values)
    cases += 1

# Every remainder, including more surplus labels than filler cells.
layouts = 0
for q in range(1,41):
    for n in range(40960*q,40960*q+10*q):
        u, rem = divmod(n,10*q)
        caps = [u+(i<rem) for i in range(10*q)]
        assert sum(caps)==n and min(caps)>=u
        assert sum(caps)-9*q*u>=q*u
        layouts += 1
# Large n and sparse, transition and fine grids. Exact integer placements.
grids = 0
for n in (2**32+7,10**14+3,10**18):
    for q in (1,11,isqrt(n),n//40960):
        g = 5*q
        for inv in (20,64,2000,10**6,10**10):
            k = g*inv**2
            v = max(1,min(k,n)//(4096*g))
            r = g*v
            u = (isqrt(n-1)+r)//r
            b = (n//(r*u)).bit_length()-1
            assert b>=1 and v*u*2**(b-1)<=n//(2*g) and (r*u)**2>=n
            assert v==1 or 4096*v<=inv**2
            if k>=1600*n:
                M = isqrt(k//n)//20
                w = n//(4096*g)
                assert M>=2 and 4096*w*M*M<=inv**2 and (g*w)**2>=n
            grids += 1
print(len(gaps),2*362880,cases,len(signs),layouts,grids)
```

</details>

## Verification and scope

The sole intervening commit is the [23:00 probability-vector proof](j20-supervisor-positive-report.md). Its pinned replay passed 88,572 correction paths, 32 binomial screens, 101 scales and 4,096 clipping tests. I rechecked two possible losses. A replica assigned to scale $j$ needs only the tests at or above $j$, since passes at smaller scales cannot change that event. At a fixed site the calibration law is independent of those tests. In (4) of that proof the clipped increments use the same site, and linearity permits coupling the estimates across levels solely to bound the sum of their expectations. The two geometric majorants for bias and exposure decay respectively as $`2^{-j/4}`$ and $`(1+j)^3 2^{-j/2}`$. This preserves the price under (2). The uniform physical inverse remains a premise.

The new controls cover 15,876 logical pairs, 725,760 permutation images, 716 coefficient patterns with 64 orientations each, 8,200 remainder layouts and 60 storage grids. They check the narrow margin in (4) and small instances of the sign estimate. They do not verify the arbitrary-size information, concentration or physical response bounds. A reviewer should try to break (3) by conditioning on the partition too early, then test whether padding in the support construction reveals an untested bit column. One protocol must work for every hidden partition. Its success event may depend on the partition.

The [SYNTH access comparison](j20-synth-pool-access-prior.md#prior-access-comparison) continues to separate exact evaluation from paid responses. COINS used the conditional mask identity in prior work. The [CHECK transfer criterion](j20-check-transfer.md) requires matching observations and losses. The bit comparison transfers directly to one-way communication with the same input and disclosure times. The exposure bound requires the two-pool experiment. This is a retrospective comparison. Local and primary-source lookup took about half a minute. No new dispatch, transfer requiring uptake, Lean proof or priority claim. The direct VC upper bound uses classical packing. The balanced partition converse is the part to check independently.

### Program comparison

* **Sequential realization.** RANK retains [squared-logarithmic width](j20-check-compile.md) at fixed whole-word TV for explicit two-state nonnegative trains. The [separate-cut obstruction](j20-check-born-tv.md) leaves a general compatibility test open.
* **Reusable information.** Only COINS changes. One balanced partition forces (1) and early disclosure reduces the storage bound. TIMING retains [fixed-round median cost](j20-timing-median-round-composition.md) $`\Theta_R(L^{1+2/(2R-1)})`$ at failure $`1/M`$ with $`L=\lceil\log_2 M\rceil`$. Linear cost needs and admits $`\Theta(\log L)`$ batches. VALUE retains [streaming detection](j20-value-spin-streaming-panel.md) at $`\Theta(n^{5/4})`$ words against uniform. Its [learning bound](j20-value-spin-panel-learning.md) of $`\Theta(n^{9/2})`$ uses square-root panels chosen before each word. Learning under within-word selection remains open.
* **Geometry.** MIX retains the [strict Gaussian thresholds](j20-check-spectral-profile-limit.md) giving one, $`\exp(\Theta(r))`$ or $`\exp(\Theta(n))`$ quadratic components. The middle regime includes polynomial and intermediate counts. Equality remains open.
* **Residual decomposition.** DEPEND retains $`\Theta(n^{15/16})`$ bits with the [absolute row cap](j20-depend-quartic-weak-pairs.md) on Gaussian quartics at TV one eighth, and a [power saving](j20-check-quartic-spectral-pairs.md) with spectral control. The unrestricted optimum remains open.
* **Accessibility.** MIX retains [polynomial training](j20-mix-profile-partial-hint.md) from $`\Theta(nr)`$ words and $`O(r)`$ deployment bits on flat profiles with a quarter-energy hint. Removing the hint remains open. DEPEND's [product sampler](j20-depend-quartic-optimal-implementation.md) uses rounded random input.
* **Identifiability.** MIX [recovers flat profiles up to sign](j20-mix-learn-profile.md). CHECK [confirmed](j20-check-matched.md) that count and triple tables can conceal bounded versus exponential cost on other laws. The [general representation theorem](../../PROGRAM.md#general-representation-theorem) still needs a computable converse for components reused across levels. Uniform error on unions within one partition only controls TV after aggregation. Redistributing mass inside its cells can leave every answer unchanged.

Keep these investigations separate. Park the COINS comparison pending a defect in the conditional information step or evidence distinguishing early and late exposure. Board revision 2729 has 539 completions including the [seven late returns](j20-supervisor-local-risk.md#verification-and-operating-record). All six investigations, CHECK and SYNTH have zero active leases. Four reservations remain unclaimed and unavailable after cutoff, two in COINS and one each in VALUE and DEPEND. No new handoffs, duplications, supersessions or admissions. The [external priority](../2026-12-20-external-benchmarks.md) and historical class obligations are unchanged. Closeout remains with the designated final prompt.

The [linked tree](../../graph/research-tree.html) retains 3,543 decisions and 13,691 research commits through d02449f56b042bafd7560d98c90820dc4ac0b832. The [dated receipt](../search-checkpoints/rebuilds/2026-12-22T000000Z.json) identifies the Lean search manifest. This proof accompanies publication after the reviewed revision.
