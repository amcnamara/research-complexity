# Sharp width for positive tests of grouped populations

SYNTH · Decision · [Finite comparisons](threshold.py) · [Scalar bounds in Lean](Threshold.lean)

## Observation model

Take $`N=2^J`$, $`I_N=[N,2N)\cap\mathbb Z`$, grouping by residue modulo $`J\ge1`$. As in [the assignment model](pairs.md#exact-target), all ordinary lengths in a group share one unknown half-set bit on prefixes of the same uniform $2N$-bit word. One unknown length has fraction at least $h$ or at most $`1/3`$, where $`2/3\le h\le1`$ is fixed and rational. The full versus empty case already has centered sum $`2^{-a}`$ for any fixed positive integer $a$.

A row reports the probability, over coins independent of the sets, of a Boolean event. For each coin outcome it is an arbitrary OR of **positive** certificates. Each certificate requires at most $k$ successful word incidences, possibly at different lengths. The certificates and words may depend on the coins and public data. This allows many existential alternatives and shared samples. There is no access to path correlations, the source description or any predicate of the sets beyond these observations. Allow offsets and signed linear combinations with sum of absolute coefficients at most $L$ per row.

**Finite theorem.** With bounded $L$, separation by such observations under vanishing mean absolute error has a width threshold up to a bounded additive term at

```math
k=\log_{2h} J. \qquad (1)
```

Below (1) by an amount tending to infinity some high versus empty pair permits identical reports. Above it by a suitable constant one positive test has probability at least $`2/3`$ versus at most $`1/3`$. For the extremes the base is two and for the usual high promise it is $`4/3`$. The upper test has linear seed length, but a direct branch uses $`O(kN)`$ work. The adverse populations may change arbitrarily by block. No fixed table for that sequence is asserted.

## Projection and thinning

Use populations determined by the first $N$ bits, of universe size $`m=2^N`$. Independently in each group choose a uniform superset $`H_g`$ of size $`M=\lceil hm\rceil`$, then a uniform subset $`A_g`$ of it of size $`m/2`$. Start every length in group $g$ with the set $`A_g`$. For the compared inputs replace just one length by the empty set or by $`H_g`$, keeping every other length fixed.

For a fixed coin outcome project each certificate onto the groups and first $N$ bits, removing repetitions. This defines a positive Boolean function of the group populations with certificates of width at most $k$. Let $`E_g`$ mean that replacing **all** of group $g$ by $`H_g`$ makes the function true and replacing it all by empty makes it false, with the other groups unchanged. The change in the unprojected output for any single position in that group is between zero and $`\mathbf1_{E_g}`$. Indeed the two single-position inputs are nested between those whole-group inputs. This step uses positivity.

For $`1\le k\le m/2`$ put

```math
F(0)=0,\qquad F(d)=\binom{M}{d}/\binom{m/2}{d}\quad (1\le d\le k),\qquad
B_k=\max\{kF(1),F(k)\}.
```

We claim

```math
\sum_{g=0}^{J-1}\Pr(E_g)\le B_k. \qquad (2)
```

Freeze $`H_g`$ and the other populations. On $`E_g`$ minimize the number $`d_g`$ of distinct requirements in group $g$ among successful projected certificates for the upper completion. It is positive since the empty completion fails. A random half set inside $`H_g`$ retains those requirements with probability $`1/F(d_g)`$. On $`E_g`$ charge $`F(d_g)`$ only on actual background success. Its conditional expectation is at least one there.

On any actual success choose **one common certificate**. It remains valid on expansion to any $`H_g`$. Its component in each charged group thus has size at least $`d_g`$, giving $`\sum_g d_g\le k`$ over charged groups. The ratio of successive positive terms of the sequence $`F(d)/d`$ is

```math
\frac{d}{d+1}\frac{M-d}{m/2-d}\qquad(1\le d\lt k).
```

Both factors are nondecreasing. The sequence first decreases and then increases, allowing either phase to be absent. Thus $`F(d)\le d B_k/k`$ by the endpoint maximum. This bounds the total charge pointwise by $`B_k`$ and proves (2) by averaging. At $`M=m`$ this recovers the [earlier reciprocal charge](https://github.com/amcnamara/research-complexity/blob/8c4e4c66ee68db5e4a531d24d16be14656ef5491/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-center/limits.md#how-much-can-a-row-learn-from-arbitrary-half-sets). The new projection step uses repeated populations and the thinning step preserves the actual high fraction. In particular a doubling argument at every step would use the wrong ratio near $`h=2/3`$.

Average over coins, sum absolute coefficient-weighted changes, and average over the rows of any fixed nonempty layout. By (2) there is a common background and a group admitting, simultaneously for any placement in that group, mean absolute difference at most

```math
L B_k/J. \qquad (3)
```

Indeed the upper bound via $`E_g`$ holds before choosing the single position. Count any separately visible raw reports as their own rows. For $`k=O(\log J)`$, multiplying $`(M-j)/(m/2-j)`$ for $`0\le j\lt k`$ gives $`F(k)=(2h)^k\exp(O(k^2/m))`$ since each relative error is $`O((j+1)/m)`$. Also $`kF(1)=O((2h)^k)`$. Thus (3) vanishes in the asserted range. Reporting the low vector on both inputs then meets a vanishing mean absolute error requirement. For raw positive probabilities only a fraction at most three times their mean difference can force opposite bits. The rest admit common replies. For $`O(N)`$ raw slots the conflicting slots therefore number $`o(N)`$.

For countably many layouts with separate vanishing bounds choose increasing onsets after which the first $l$ bounds sum to at most $`1/l`$. Minimize the sum of the corresponding upper bounds via $`E_g`$ on each block using the latest attained $l$. Its expectation proves existence of the choice. Thus every fixed layout has vanishing mean separation on the same sequence. Adaptive processing of precomputed observations still only sees these reports. Additional observations, arbitrary precision or unbounded signed amplification require a different argument.

### Where projection stops

For executions visiting at most $k$ groups in total with arbitrary adaptive processing, couple the coins to the unmodified run. A change in group $g$ cannot act before the first visit there. Summing gives the stronger bound $k$ for every background. That restriction excludes existential tests with many alternative certificates.

An absence test **inside** a certificate changes the situation. At the extremes ask whether some candidate succeeds on a common word while two other distinct members of its group fail on the corresponding prefixes. Eventually every group has three members. With an empty outlier this is impossible, since an ordinary success has at most one failing peer. A full outlier qualifies with probability half. The OR over two independent words gives probability $`3/4`$ versus zero. The projected event could be identically false on the entire ordinary background. This negative requirement inside an existential choice has no implementation here via a bounded signed norm of positive observations. The [previous mixed-literal bound](https://github.com/amcnamara/research-complexity/blob/8c4e4c66ee68db5e4a531d24d16be14656ef5491/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-center/limits.md#how-much-can-a-row-learn-from-arbitrary-half-sets) concerned independent populations per length, so it does not contradict this example.

## Matching positive observations

Choose the least positive integer $k$ with $`(2h)^k\ge64(J+1)`$ and set $`R=\lceil8h^{-k}\rceil`$. Compute both by exact rational arithmetic in polynomial time in $J$. A trial has $k$ words of length $2N$. Ask if **some** trial and **some** length has successful prefixes at that same length on all its $k$ words. Reuse the same words across the block. Even with all alternatives, this has width $k$.

With independent steps in a trial, success at one length would have probability $`p_r^k`$. At a low outlier the ordinary events are identical for all ordinary lengths within a group. This equality holds pointwise on every shared trial. Only $`J+1`$ events per trial enter the union bound including the outlier, with ideal total at most

```math
(J+1)R2^{-k}\le9(J+1)(2h)^{-k}\le9/64. \qquad (4)
```

At a high exception it suffices that the count of successful trials **at that length** have mean at least seven and variance at most the mean. Its chance of being zero is then at most $`1/7`$ by the squared deviation.

### Seed and accuracy

Within each trial use [the short walk](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/powers.md#short-increments-with-small-parity-bias) now at **growing** $k$. Take $B$ the least power of two at least $4k$, chunk length $`l=2N/B`$ and stride range $`l/B`$ on sufficiently large blocks. Start uniform. Each increment uses a fresh word of length $2l$ and stride, copying windows of length $l$ at chunk index times stride, then taking exclusive-or. The seed fits $`2N+3kl\le4N`$ bits. The parity-root proof bounds absolute nonconstant eigenvalues by $`(B-1)B^2/(2N)`$. Replacing transitions by averaging one at a time in the probability of the conjunction costs at most

```math
\epsilon=(k-1)(B-1)B^2/(2N).
```

Since $`k=O(\log J)`$, $R$ is polynomial in $J$ and $`N=2^J`$, we have $`(J+1)R\epsilon=o(1)`$.

Generate all $R$ trial seeds from independent words $`X,Y`$ of lengths $`4N,4N+R-1`$ respectively. Trial $i$ uses $X$ exclusive-or the window of $Y$ at offset $i$, for $`0\le i\lt R`$. As in [the sliding sampler](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one-deadline.md#recovering-accuracy-from-the-gap-bit), prescribing the difference of two windows determines fresh bits of the later window successively, so that difference is uniform. Conditional on $Y$, the first seed is uniform by $X$, proving pairwise independence. Total length is at most $9N$ eventually.

In the low case add at most $`(J+1)R\epsilon`$ to (4). In the high case the count has mean at least $`R(h^k-\epsilon)\ge7`$ eventually. Pairwise independence bounds its variance by its mean. Thus the one observation has the promised probabilities. Repetition over $N$ rows tolerates a vanishing mean error by averaging and comparing with $`1/2`$, or $`o(N)`$ bit errors by majority. Output that answer on the entire block. Every other length is in the gap.

### The missing deadline

A branch guesses a trial and a length and simulates only that choice. Arithmetic on binary labels including parameters costs polynomial time in $J$, eventually $`o(N)`$. Convert the chosen length and offsets to unary by doubling, with linear total work. Each walk increment takes $`O(N)`$ operations even as $B$ grows. Copy each window forward and return its head by the window length, then advance the starting position by the stride. Reset the stride and length tallies on separate tapes after each use. The $B$ windows cost $`O(B(l+l/B))=O(N)`$ with polynomial-in-$J$ bookkeeping. The chosen outer window and later steps need no storage of all $R$ trials. Check each source simulation from the initial state through tick $32N$ inclusive, resetting tapes by tracking the touched ranges. This costs $`O(kN)`$ including copying. An execution using the full simulation allowance at each word incurs order $kN$ in this implementation.

If a fixed linear test realized this same gap, rows $`16N+t`$ for $`0\le t\lt N`$ would suffice, with ignored padding and [the paid grouping](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one-deadline.md#exact-comparison-of-deadlines). There would be $N$ scalar calls in a common $`2^{O(N)}`$ bound. A constant grouping factor does not justify this cost for the direct branch above. Padding to order $kN$ would give only a $`2^{O(kN)}`$ guarantee from the scalar hypothesis. Also $`o(kN)`$ errors need not give $`o(N)`$ corruptions on $N$ designated slots. Using a new hardwired table at every $k$ without a uniform onset does not supply reliable replies on that diagonal sequence. These are costs of this implementation. They imply no lower bound on joint computation in general.
