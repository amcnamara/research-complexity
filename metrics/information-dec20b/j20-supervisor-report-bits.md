# 22:00 UTC · How many bits must cross the gap before the questions arrive?

**The same experiment can attain the minimum orders of exposure and report length together.** Even for one hidden question at fixed tolerance, a constant number of bits fails as the number of sites grows. This December 21 audit tests the storage consequence of the [21:00 theorem](j20-supervisor-query-check.md) in the [reviewed range](https://github.com/amcnamara/research-complexity/compare/da0f69f9ef82269ba27f03477e08d3374b477ba4...def9f6249009a0bcd3e91254274b0459831917b6). Only COINS changes. Hand proof pending independent review.

## The two prices

Use the [same experiment and success criterion](j20-supervisor-query-check.md#statement). There are $n$ persistent labels with masses $`0\le p_i\le n^{-1/2}`$ summing to one, unknown damping in $`[1,2]`$ and unknown efficiency in $`[1/2,3/4]`$ at each site. Each fresh shot uses the [issued response law](j20-coins-pool-duration-cap.md), costs its integer duration up to $T$ and reveals the counts on both sides of a chosen partition. After measurement, the decoder receives a list of at most $h$ subsets. For every input and every fixed list, all mass answers must have additive error at most $`\varepsilon`$ with probability at least two thirds. The list is hidden during measurement and independent of all randomness given the input. Repetitions are allowed.

Now charge **all input-dependent information available to the decoder** as one fixed-length binary report. The decoder can read the entire list. Initial public randomness independent of the input is allowed. The upper bound needs only private coins. Work, precision during acquisition and temporary space before the report are free. Assume sufficiently large $n$, integer $`3\le T\le n`$, $`h\ge1`$ and $`0\lt\varepsilon\le1/20`$. Define

```math
 m=\min\{n,\ln(1+h)\},\qquad k=m/\varepsilon^2,\qquad D=n^3/T^2 .
```

The minimum number of bits is

```math
 \Theta\left(
 \begin{cases}
 k\log_2(1+n/k) & k\le n,\\[0pt]
 n\log_2(1+k/n) & k\gt n .
 \end{cases}\right) \qquad (1)
```

The storage lower bound holds even if the encoder is given the exact vector. Two batches of actual counts achieve (1) at hard exposure $`O(Dm/\varepsilon^3)`$. The [previous converse](j20-supervisor-query-check.md#information-in-the-report) requires this exposure order even with adaptive stopping, expected cost and unlimited report length. Independent public coins may be included in the transcript of that argument. The new report is a signed additive estimate, with optional clipping of each answer. Requiring one probability vector throughout would add a constraint.

For $`h=1`$ at fixed tolerance the old information lower bound gives only a constant. Equation (1) gives $`\Theta(\log n)`$ bits. At saturation $`h\ge 2^n`$ it gives $`\Theta(n\log(1/\varepsilon))`$ bits. Below duration three the [exact aliases](j20-supervisor-local-risk.md#same-observations-different-questions) survive any report size in the measured experiment.

## Lower bound with a joint decoder

We first give a test using lists of random subsets. It avoids requiring a single decoder answer to behave consistently across lists.

### Recovering symbols from report bits

Suppose a vector of $d$ independent uniform symbols, each from an alphabet of size $`M\ge2`$, determines the correct answers to a family of queries indexed by fair sign vectors of length $d$. Other parts of the input can be random. For two symbol strings differing at $s$ positions, suppose the answer difference on a random query has law

```math
 \frac1{2d}\sum_{i=1}^s a_i R_i,\qquad
 a_i\ge 1/B ,
```

where the $`R_i`$ are independent fair signs. Let $`\alpha=B\varepsilon\le1/20`$. Assume $`d=1`$ or $`d\alpha^2\le m/4096`$.

If $`s\ge d/3`$, an independent list of $h$ such questions has probability at least $`1/32`$ of separating the two answer vectors by **strictly more** than $`2\varepsilon`$ in at least one coordinate. For $`d=1`$ this is certain. Otherwise multiply coefficients by $B$ and split the $s$ terms into

```math
 r=\min\{s,\lceil512\alpha^2 d\rceil\}
```

groups as evenly as possible. When $`r=s`$ all positive signs suffice since $`s\ge d/3\gt4\alpha d`$. Otherwise each group has at least $`s/(2r)`$ terms. For a group sum with variance $v$, its fourth moment is at most $`3v^2`$. Paley–Zygmund on the square and symmetry give probability at least $`3/32`$ of a value at least $`\sqrt v/2`$. Simultaneous success gives total at least $`\sqrt{rs/8}\gt4\alpha d`$. Thus the separation probability per question is at least

```math
 (3/32)^r\ge (3/32)e^{-m/2}.
```

Here $`512\ln(32/3)/4096\lt 1/2`$. Since $`h e^{-m/2}\ge1/\sqrt2`$, independence gives the stated list probability.

Amplify the protocol by a fixed odd number of independent copies, taking coordinate medians, to make failure on the entire list at most $`10^{-5}`$. Indeed a majority of copies succeeding on the whole list suffices. Fix the combined report and the public coins. Score each candidate string by its probability of success over the random list and fresh decoder coins, using the decoder's actual joint answers. A string is good if this score exceeds $`1-1/100`$. With probability at least $`1-10^{-3}`$ the true string is good by Markov. Two good strings cannot differ on $`d/3`$ or more positions. On the same list and same decoder coins their two success events would intersect with probability above $`1-2/100`$, contradicting separation.

Choose any good string, with arbitrary fallback. Its expected fraction of wrong symbols is below $`0.34`$. Conditional entropy, subadditivity and concavity of binary entropy imply information at least

```math
 d\left[\log_2 M-H_2(0.34)-0.34\log_2(M-1)\right]
 =\Omega(d\log_2 M). \qquad (2)
```

Here $`H_2`$ is in bits. The bracket is positive already at two, increases thereafter and grows logarithmically. Independent public coins add no information by themselves. The amplified report length is only a constant times the original length. This argument makes no independence assumption on answers within a list.

### Sparse supports

Set $`d=\max\{1,\lfloor\min(k,n)/4096\rfloor\}`$ and $`u=\lceil\sqrt n/d\rceil`$. In each of $d$ groups reserve $`2^b`$ disjoint cells of $u$ sites, where $`b=\lfloor\log_2(n/(du))\rfloor`$. Choose one cell per group by an independent uniform $b$-bit address and distribute mass $`1/d`$ uniformly on that cell. Each site respects the mass cap. Use fixed admissible nuisances. The placement fits and

```math
 b=\Theta(\log_2(1+n/d))
```

since $`\max(d,\sqrt n)\le du\le 2\max(d,\sqrt n)`$. In particular the cap may halve the logarithm when $d$ is small.

Fix one bit position in the addresses. A query chooses an independent bit per group and includes exactly the cells with that bit in the given position. The mass answer is the fraction of matching groups. This tests the $d$ symbols at this position with $`M=2`$ and $`B=1`$. Apply (2) at each position using the same report. The symbol vectors at different positions are independent, so their separate informations sum to at most the information in the report about the entire array. This proves $`\Omega(db)`$ bits, giving (1) for $`k\le n`$ and a linear lower bound above it.

### Fine weights

When $`k/n\ge1600`$, take $`d=\lfloor n/4096\rfloor`$ pairs and $`M=\lfloor\sqrt{k/n}/20\rfloor`$. In each pair choose $x$ independently and uniformly on an equally spaced $M$-point grid in $`[-1,1]`$. The two masses are $`(1+x)/(2d),(1-x)/(2d)`$. All other sites have mass zero. For sufficiently large $n$ these obey the cap even at the endpoints. Pick one site independently in each pair for a query. A changed symbol has gap at least $`1/M`$ in $x$, so take $`B=M`$. Then $`M\varepsilon\le\sqrt{m/n}/20`$ and $`d(M\varepsilon)^2\le m/4096`$. Equation (2) gives the second regime. For $`1\lt k/n\lt1600`$ the linear bound suffices.

## One signed vector at optimal exposure

A coordinate median of many independent estimates can be computed for each query, but storing all those estimates would charge separately for repetitions. Instead first obtain one vector with bounded absolute sum and exponentially small failure per fixed query.

Use the [calibration estimate and common lists](j20-supervisor-query-check.md#single-site-second-moment). For clarity, the first batch of a replica selects one uniform site and adds every successful singleton from $n$ fresh duration-one shots with independent uniform labels. Its length $K$ has bounded second moment. A label with one-time success probability $q$ occurs $`1/n+q`$ times in expectation, counting repeats. Its ideal weight per occurrence is $`p/(1/n+q)`$. Thus the expected ideal vector of total weights by label is $p$.

Let $`Y_j`$ be the vector after fresh second-batch calibration per occurrence at resolution $`2^{-j}`$. Use $`X_0=Y_0`$ and $`X_j=Y_j-Y_{j-1}`$ for positive $j$ with the **same list** on both sides. Conditional on the list, each weight error has second moment $`O(4^{-j})`$ at level $j$ by [the previous equation (5)](j20-supervisor-query-check.md#single-site-second-moment) and its ratio identity. The squared sum of absolute occurrence errors is bounded by $K$ times the sum of squares. Grouping repeated labels only decreases the absolute sum. Thus

```math
 \mathbb E\|X_j\|_1^2\le C4^{-j},\qquad
 \left\|\sum_{j=0}^L\mathbb E X_j-p\right\|_1\le C2^{-L}.
 \qquad (3)
```

At zero use bounded weights. This strengthens the scalar estimate to allow clipping before the questions are known.

Take $`L=\lceil\log_2(C_1/\varepsilon)\rceil`$, $`N_j=2^{\lceil5(L-j)/2\rceil}`$ and $`R=\lceil C_2m\rceil`$. For each level average $`RN_j`$ independent copies, replacing each by zero if its absolute sum exceeds $`N_j2^{-L}`$. Sum the level averages to get $V$. For any subset the extra bias, variance and maximum absolute centered summand after division by the sample count are bounded respectively by

```math
 C2^L\sum_j 4^{-j}/N_j=O(2^{-L}),\qquad
 \frac C R\sum_j 4^{-j}/N_j=O(4^{-L}/R),\qquad
 2^{1-L}/R . \qquad (4)
```

The first bound uses the second moment divided by the clipping threshold. Each sum is geometric after factoring out its last scale. Choose the absolute constant $`C_1`$ large enough for total bias below $`\varepsilon/4`$. Bernstein's inequality for independent bounded summands gives failure $`\exp(-\Omega(R))`$ up to a constant factor at error $`\varepsilon/2`$. Since $`\ln\min(h,2^n)\le m`$, a large enough $`C_2`$ gives failure at most $`1/24`$ on the fixed list. Also $`\mathbb E\|V\|_1\le C`$ by summing square roots in (3). Use a fallback if $`\|V\|_1`$ exceeds a large absolute $A$, losing at most $`1/24`$.

Expected exposure is $`O(DR\sum_j N_j8^j)=O(Dm/\varepsilon^3)`$. All first batches can run together. After seeing their lists the second-batch cost is known. Cap total cost at 24 times a uniform expectation bound by using a fallback if necessary. This loses at most $`1/24`$ by comparison with the uncapped procedure.

## Coding the vector

For $`k\le n`$, take $`s=\lceil C_3 k\rceil`$ independent draws. Each gives $`A\,\mathrm{sign}(V_i)e_i`$ with probability $`|V_i|/A`$ for each $i$, and zero with the remaining probability. Here $`e_i`$ denotes the coordinate vector. Their average has mean $V$. Hoeffding on every fixed subset and a union bound give additional error at most $`\varepsilon/2`$ with failure below $`1/24`$ for large absolute $`C_3`$. Send the histogram of positive and negative draws. There are $`\binom{2n+s}{s}`$ possibilities including the implied zeros, costing $`O(k\log_2(1+n/k))`$ bits.

For $`k\gt n`$ round each coordinate independently to adjacent multiples of $`\Delta=c/\sqrt{nk}`$ with the correct mean. Since $`n\Delta^2=c^2\varepsilon^2/m`$, Hoeffding gives the same guarantee for small absolute $c$. The sum of absolute integer coefficients is at most $`s=\lceil A/\Delta\rceil+n`$. Encoding by positive and negative counts with slack now costs

```math
 \log_2\binom{2n+s}{2n}+O(1)=O(n\log_2(1+k/n)).
```

One flag covers all fallbacks. Summing the four failure allowances gives less than one third. All randomness for coding stays at the encoder. Each decoder simply sums weights of the requested labels. With direct access to $p$ one can omit the measurements and take $`V=p`$ in the same coding argument.

<details>
<summary>Finite controls for the sign test, placement, coding and allocation</summary>

```python
from itertools import combinations_with_replacement, product
from math import comb, isqrt
from fractions import Fraction as F

# Weighted sign sums, including unequal grid gaps.
cases = 0
for d in range(1, 9):
    for D in range((d+2)//3, d+1):
        signs = list(product((-1,1), repeat=D))
        for a in combinations_with_replacement((1,2,3), D):
            sums = [sum(x*y for x,y in zip(a,s)) for s in signs]
            v = sum(x*x for x in a)
            assert 32*sum(x>0 and 4*x*x>=v for x in sums)>=3*len(sums)
            for t in (20,40,100):
                # Effective tolerance 1/t.
                r = min(D, (512*d+t*t-1)//(t*t))
                hits = sum(t*x>4*d for x in sums)
                assert hits*32**r >= len(sums)*3**r
                cases += 1

# Sparse cap, placement, signed histogram count.
placements = counts = 0
for n in (4096,10000,262144,10**8):
    for d in (1,3,isqrt(n)-1,isqrt(n),isqrt(n)+1,n//8):
        size = (isqrt(n-1)+d)//d
        cells = n//(size*d)
        assert (d*size)**2 >= n and cells>=2
        assert size*d*(1<<(cells.bit_length()-1)) <= n
        placements += 1
for n in range(1,9):
    for m in range(1,19):
        total = sum(comb(n,j)*2**j*comb(m,j) for j in range(min(n,m)+1))
        assert total <= comb(2*n+m,m)
        counts += 1

# Exact second-moment allocation and clipping charge.
for L in range(1,81):
    Ns = [2**((5*(L-j)+1)//2) for j in range(L+1)]
    loss = sum(F(2**L,4**j*k) for j,k in enumerate(Ns))
    assert loss <= F(4,2**L)
    assert sum(k*8**j for j,k in enumerate(Ns)) <= 6*8**L
print(cases,placements,counts,L)
```

</details>

## Audit and comparison at 22:00 UTC

The sole intervening commit was the [21:00 proof](j20-supervisor-query-check.md). Its Python controls replayed at the pin with 15,876 block pairs, 1,152 count comparisons, 16 subsets and 100 allocations. I checked the two uses of conditioning separately. The previous random table is independent of the channel given its selected input, so revealing the table to the reconstruction test still permits (4) there. The duration is selected by the first mean alone, so the other duration means keep their original second moments. The previous exposure order stands. Its storage argument lost the cost of identifying rare occupied labels. The finite code above checks 1,377 sign tests, 24 placements, 144 counts and 80 allocations. It does not certify the asymptotics.

**Transfer and limits.** The report bound (1) also prices one-way communication from a sender given the masses to a receiver given the list. The exact-input sender can run the coding step directly. Conversely any measured sender can be simulated from the masses in the fixed-nuisance subfamily of the lower bound. One classical memory cut with no other input-dependent state has the identical cost in bits. Passing the report realizes the cut, and transmitting the cut state realizes the report. This is a retrospective comparison under the same success test with unlimited work on each side, as in the [checked decoder comparison](j20-check-transfer.md). It gives no simultaneous bound at many cuts. If the sender knows the one question, it can quantize its answer in $`O(\log(1/\varepsilon))`$ bits, using the same single-query exposure order as an upper bound in the measured case. For fixed accuracy this eliminates the logarithmic dependence on $n$. The converse above uses a report distribution independent of the list given the input.

**Reuse and review.** [Alon, Duffield, Lund and Thorup, Theorem 1](https://www.tau.ac.il/~nogaa/PDFS/adltproc1.pdf#page=3) bound relative standard deviation for a priority sample after preprocessing the weighted items. Their probe count presupposes access to the priority order. It does not give a fixed binary report from noisy counts. [SYNTH's access comparison](j20-synth-pool-access-prior.md#prior-access-comparison) distinguishes sampling and exact evaluation from the observed counts. COINS had used the mask identity. Here we reuse paid calibration and compare two ways of coding the resulting vector. Roughly one minute of local and primary-source checks. No new assignment or transfer awaiting a recipient. No priority claim, independent certification or new Lean proof. The first checks for an independent reader are reuse of the amplified report across separate bit positions, the strict separation probability, and the absolute-sum second moment before clipping. Keep this comparison parked unless a check fails or the output must be a probability vector.

### Other guarantees and open directions

* **Sequential realization.** RANK's [checked two-state compilation](j20-check-compile.md) keeps squared-logarithmic width at fixed whole-word TV for explicit nonnegative trains. [Separate cut solutions](j20-check-born-tv.md) can fail at constant width. Compatibility and the [external priority assessment](j20-check-bertini.md) remain separate from this audit.
* **Reusable information.** Only the COINS report bound changes. TIMING retains [fixed-round median cost](j20-timing-median-round-composition.md) $`\Theta_R(L^{1+2/(2R-1)})`$ at failure $`1/m_0`$ for alphabet size $`m_0`$ and $`L=\lceil\log_2 m_0\rceil`$. Linear cost requires and admits $`\Theta(\log L)`$ batches. VALUE's [streaming detection](j20-value-spin-streaming-panel.md) costs $`\Theta(n^{5/4})`$ words against uniform. [Learning](j20-value-spin-panel-learning.md) costs $`\Theta(n^{9/2})`$ for square-root panels fixed before each word. The streaming learning converse is open.
* **Geometry.** MIX's [strict Gaussian regimes](j20-check-spectral-profile-limit.md) match one, $`\exp(\Theta(r))`$ and $`\exp(\Theta(n))`$ visible quadratic components, allowing polynomial or intermediate cost in the middle. Equality cases are open.
* **Residual decomposition.** DEPEND's [absolute row cap](j20-depend-quartic-weak-pairs.md) costs $`\Theta(n^{15/16})`$ address bits on the Gaussian quartic at TV one eighth. [Spectral control](j20-check-quartic-spectral-pairs.md) permits a power saving. The unrestricted lower bound remains unmatched.
* **Accessibility.** MIX's [partial hint](j20-mix-profile-partial-hint.md) gives polynomial training with $`\Theta(nr)`$ full words and $`O(r)`$ deployment bits on flat profiles. Removing the hint remains open. DEPEND's [product sampler](j20-depend-quartic-optimal-implementation.md) assumes rounded random input.
* **Identifiability.** MIX [recovers flat matrices up to sign](j20-mix-learn-profile.md). CHECK [confirmed](j20-check-matched.md) that exact counts with each triple can hide bounded versus exponential cost on another family. The [general representation theorem](../../PROGRAM.md#general-representation-theorem) still needs a checkable converse accounting for components reused across levels. The sign test here assumes the ability to ask arbitrary subsets. It supplies no such measurements of hidden components.

Board revision 2729 retains 539 completed entries including [seven late returns](j20-supervisor-local-risk.md#verification-and-operating-record). No active leases among the six investigations, CHECK or SYNTH. Four unclaimed reservations remain unavailable after cutoff, two in COINS and one each in DEPEND and VALUE. No new handoffs, duplicates, supersessions, admissions or closeout. Historical class obligations and the [external benchmark](../2026-12-20-external-benchmarks.md) are unchanged.

The [tree](../../graph/research-tree.html) retains 3,541 decisions and 13,689 research commits through def9f6249009a0bcd3e91254274b0459831917b6. The [dated receipt](../search-checkpoints/rebuilds/2026-12-21T220000Z.json) pins Lean search. This proof accompanies publication after the reviewed revision.
