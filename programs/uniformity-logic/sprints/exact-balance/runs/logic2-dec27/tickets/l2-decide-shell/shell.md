# A shell mean and a gap test with sparse errors are equivalent

DECIDE · [Quantifiers and forward direction](forward.md) · [Individual lengths](lengths.md) · [Verification](checks.md) · [Decision obligation](../../../../../../OBLIGATIONS.md)

**Yes, allowing smaller positive exponents.** Under the exact CLOCK graph image, the following three existence statements are equivalent. The parameters in different statements may differ.

1. $`P_\delta`$ for some $`\delta\gt0`$. A deterministic polynomial unary batch achieves mean normalized error $`O(N^{-\delta})`$ over every large dyadic shell $`N\le h\lt2N`$ of horizon exponents. The normalization is $`z_h=E(h)\sqrt h\,2^{-\rho h}`$.
2. $`G_{\eta,\gamma}`$ for some positive rationals $`\eta,\gamma`$. One deterministic procedure in time $`2^{O(r+1)}`$ distinguishes word fractions at most one third from at least two thirds at the single slightly superlinear deadline, with $`O(N^{1-\gamma})`$ promised errors on $`N\le r\lt2N`$ **per table** of length at most $`\eta\log_2 N`$.
3. $`G^{\rm all}_{\eta,\gamma}`$ for some positive rationals $`\eta,\gamma`$. The same count bounds lengths with an error on **any** eligible table.

The definitions, common clocks, frame and deadline are [specified here](forward.md#objects-and-quantifiers). Equation (5) there gives 1 to 3. Statement 3 immediately gives 2. Below we derive 1 from 2. In particular we never assume that the union at the original parameters is small.

## Parameters for the reverse direction

Let $`C_v\ge1`$ be the absolute listing constant in [the threshold table](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/table.md). Put

```math
 g=\min(1,\gamma),\qquad \nu=\min(\eta,g/2),\qquad
 \lambda=\log_2(101/100).
```

Choose any rational $`\epsilon\gt0`$ with

```math
 2\epsilon\lt1,\qquad 3\epsilon\lt\eta,\qquad 2C_v\epsilon\lt\nu .
 \qquad (6)
```

We obtain $`P_\sigma`$ for $`\sigma=\min(g/4,\lambda\epsilon/2)\gt0`$. No parameter choice depends on the input table. These losses suffice without any optimization.

## From per-table errors to simultaneous fraction estimates

At a dyadic base $B$ restrict attention to descriptions of length at most $`\nu\log_2 B`$. There are at most $`2B^\nu`$ binary strings this short. By the uniform per-table bound, at most

```math
 O(B^{1-\gamma+\nu})=O(B^{1-g/2}) \qquad (7)
```

lengths in $`I_B`$ have even one wrong promised reply on these descriptions. The procedure is unchanged. In particular its deadline at length $L$ **still uses** $\eta$ and $`L+1`$. Changing $\eta$ in that deadline would change the meaning of an error.

Apply the [growing threshold grid](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/bit.md#a-growing-grid-from-the-bit) at each data length $r$. Write $`R=r+1`$. Seek a dyadic estimate for $`2^{-r}A_e(r,a)`$ simultaneously for

```math
 k\le\epsilon\log_2 R,\qquad 1\le H=2^a\le R^{1+\epsilon}.
```

Use $`q=2^{\lceil\epsilon\log_2 R\rceil+2}`$, $`M=2q^2`$, $`L=4R`$. For each $`1\le i\lt q`$ the table $`V(e,a,q,i)`$ takes a seed of length $L$ and tests if at least $`2iq`$ of its $M$ sample indices have words with successful paths by tick $H$ inclusive. The source table and three parameters are all charged. The test reconstructs $r$ from $L$. It checks each selected index by a single proposed row sequence replayed on all source tapes. Its length and its time on every branch satisfy

```math
 \begin{aligned}
 |V|&\le C_v(k+\log_2(a+2)+\log_2(q+1)+1)\\[0pt]
 &\le 2C_v\epsilon\log_2 R+O(\log_2\log_2(R+2)+1),\\[0pt]
 \text{ticks}&\le O\big(R^{1+3\epsilon}(\log_2(R+1))^{c_1}\big)
 \end{aligned} \qquad (8)
```

for an absolute $`c_1`$. Take $B$ the dyadic base of $L$. Then $`2R\lt B\le4R`$. By (6) the complete table fits $`\nu\log_2 B`$ eventually, and the time is below the bit deadline $`2^{\lfloor(1+\eta)\log_2(L+1)\rfloor}\gt(L+1)^{1+\eta}/2`$. Extra time cannot extend the internal source deadline.

For $`r\in I_N`$ the query $`L=4(r+1)`$ lies in $`I_{4N}`$, except at $`r=2N-1`$ when $`L=8N`$. Include $`I_{8N}`$ as well. Injectivity and (7) exclude only $`O(N^{1-g/2})`$ source lengths, simultaneously over all eligible $e,a,i$. There is no further union factor for thresholds. They were included in the count of literal binary strings.

For clarity, the $M$ samples are the exclusive-or of one uniform $r$-bit mask with the $M$ successive windows of length $r$ of a second string of length $`r+M-1`$. These bits fit since $`M=O(R^{2\epsilon})=o(R)`$. Ignored bits only duplicate seeds equally. Every pair of windows after masking is uniform by [the triangular reconstruction](https://github.com/amcnamara/research-complexity/blob/12054964f629d2a5a9b703d48bc838e4cea8b589/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit/bit.md#from-a-seed-population-to-forced-replies). Thus the fraction of sample successes has variance at most $`1/(4M)`$ over the full seed population. At most $`1/8`$ of seeds deviate by $`1/q`$ or more. Words are counted once for existence of a path, and equal sampled words retain their distinct indices. No random bits are used by the deterministic procedure.

At a length outside the excluded set, a true fraction at most $`(i-1)/q`$ forces a zero, since at most $`1/8`$ of seeds pass. A fraction at least $`(i+1)/q`$ forces a one, since at least $`7/8`$ pass. Return the largest index giving one, or zero if absent, divided by $q$. The last one and the next zero, using zero and one as trivial bounds at the extremes, give error at most $`2/q\le R^{-\epsilon}`$ even for inconsistent middle replies.

Scan $k,a$ only through $R$ with overflow detection. Check the stated bounds by integer powers for rational $\epsilon$, and return zero on invalid inputs, out-of-range fields or insufficient seed length. Listing the tables is polynomial time in $`k+\log(a+2)+\log(q+1)+1`$ per call. The $`q-1`$ calls including construction, unary writing and readout cost $`2^{O(R)}`$ in total. Denote the resulting estimates, always in $`[0,1]`$, by $`F(r,a,e)`$. Call a data length bad if the simultaneous asserted accuracy fails. The algorithm does not detect this event.

**Consequence without graphs.** This part already gives $`G^{\rm all}_{\eta',g/2}`$ for any rational $`0\lt\eta'\le\epsilon`$. At a length in $`I_N`$ compute the new exponent $`a_{\eta'}(r)`$ by integer powers and apply $F$ with that exponent. The description bound $`\eta'\log_2 N`$ and that deadline both fit the fraction range. Compare the estimate with half. Outside the same exceptional set, error below $`1/6`$ eventually forces both promised answers. This constructs a new test for the smaller deadline, whereas (7) by itself only narrows the set of descriptions.

## A bounded estimate of every mixed total

Use the [mixed totals](forward.md#two-mixed-counts-from-the-batch) with $`\ell=2k+2r+a+2`$. Define $`W(\ell)=2^{\ell/2}/\sqrt\ell`$ for $`\ell\ge1`$. For each feasible $e,\ell$ take the exact short contribution $l$ from terms with $`(k+1)2^a\le\ell`$. The [short-history bound](https://github.com/amcnamara/research-complexity/blob/aaf0162b402d2512ded54f3cad21c1728e96e53d/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-scale/mass.md#a-polynomial-size-bound-on-all-short-histories) charges $`2^{O(\ell+1)}`$ with a common exponent. There are at most $k$ rows, so on this part even the padded histories number at most $`2^\ell`$ per word, each with polynomial checking cost. This is a resource bound only.

For each remaining term add the rounded value of $`2^r F(r,a,e)`$ clipped to $`[0,2^r]`$. This places the estimate in the computable interval $`[l,l+w]`$, where $w$ is the sum of the remaining capacities $`2^r`$. The true total is in the same interval. No exception can contribute more error than its capacity. For any nonempty subset of the remaining terms take the largest length $m$ and its least deadline $`H_*=2^{\ell-2k-2-2m}`$. By the distinct integer data lengths,

```math
 \frac{\sum_{\rm subset}2^r}{W(\ell)}
 \le\frac{2^{m+1}}{W(\ell)}
 =2^{-k}\sqrt{\ell/H_*}\le2^{-k}\sqrt{k+1}. \qquad (9)
```

This [clipping calculation](https://github.com/amcnamara/research-complexity/blob/ddd15b13c4e46fdd42beb96066d3bc0491b0c94a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-rate/rates.md#the-common-clipping-bound) respects parity, since $a$ changes by two as $r$ changes by one. There are at most $`\ell+1`$ calls with all fields of length $`O(\ell+1)`$. Infeasible terms contribute zero.

Let $`n_k`$ count valid table descriptions of length $k$. The [unary grammar calculation](https://github.com/amcnamara/research-complexity/blob/aaf0162b402d2512ded54f3cad21c1728e96e53d/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-scale/mass.md#a-summable-description-tail) gives $`n_k2^{-k}\le C_3\,2^{-\lambda k}`$. Indeed at $`z=101/200`$ one unary integer has mass $`u=z/(1-z)`$ and a move has mass $`v=z+z^2+z^3`$. A row on $t$ tapes has mass bounded by $`u^2(u^2v)^t\le u^4v\lt1`$ for $`t\ge1`$. The four header counts fix the row and tape counts. Thus $`\sum_k n_k z^k\le u^4`$. In particular (9) bounds the total normalized error over all descriptions even at an exceptional band,

```math
 Y_\ell=\frac{1}{W(\ell)}\sum_e|\widehat T_e(\ell)-T_e(\ell)|
 \le\sum_k n_k2^{-k}\sqrt{k+1}=O(1). \qquad (10)
```

## Which bands can inherit bad lengths?

Fix a large dyadic $N$ and $`\ell\in I_N`$. Split the error in (10).

* For $`k\ge\epsilon\log_2(\ell/4)`$ the summable tail of (10) costs $`O(\ell^{-\lambda\epsilon/2})`$ by absorbing $`\sqrt{k+1}`$ into half the exponential decay.
* On the other descriptions the remaining terms with $`H\gt(\ell/4)^{1+\epsilon}`$ together cost $`O(\ell^{-\epsilon/2})`$. Apply the middle bound in (9) to that subset in each description and sum $`n_k2^{-k}`$.
* On all other remaining terms, $`2k+a=O(\log N)`$ and $`r+1=(\ell-2k-a)/2\ge\ell/4`$ eventually. Thus $`N/8\le r\lt N`$, and the required description and deadline bounds for $F$ both hold.

Only the third part needs a good $r$. If any of those terms has a bad $r$, then $`\ell=2r+u`$ for an integer $`u=2k+a+2=O(\log N)`$. The relevant $r$ lie in three dyadic shells, of bases $`N/8,N/4,N/2`$. Each bad $r$ affects at most $`O(\log N)`$ distinct bands, regardless of how many descriptions or deadlines share that shift. Including every shift only enlarges the set. This gives at most $`O(N^{1-g/2}\log N)`$ exceptional bands. [Transfer.lean](Transfer.lean) checks the finite union and shift counts.

On other bands each fractional error in the third part, including rounding, is $`O(\ell^{-\epsilon})`$. Multiply by the summed capacity in (10). On exceptional bands use (10) alone. Consequently

```math
 \frac1N\sum_{\ell\in I_N} Y_\ell
 = O(N^{-\lambda\epsilon/2}+N^{-g/2}\log N)
 = O(N^{-\sigma}). \qquad (11)
```

Since $`0\lt\sigma\lt1`$, summing dyadic shells and including the last partial shell gives $`\sum_{1\le\ell\le x}Y_\ell=O(x^{1-\sigma})`$. A finite initial part is harmless.

## Later horizons and the reference estimate

Use [right-edge placement](https://github.com/amcnamara/research-complexity/blob/7a8ec2e40dd724bdea53082bfa275ed605f4f07a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/census.md#from-totals-back-to-a-table) at horizon $`X=2^h`$. For every feasible bin in $`1\le\ell\le\lfloor h/p\rfloor`$ put its estimated total at $`S(A+D)`$ using the bin notation of the forward proof. Ignore contributions beyond the output range. Larger bands cannot enter it because $`S(j)\ge j^p`$.

First delay the true totals. For a data length $r$ the first $r$ tail bits are ones, so each success moves by at most $`C_0 J^{p-1}D/2^r`$ positions. There are at most $`2^r`$ successes in that term. This counts the affected prefix arguments even with a cut inside a bin. There are at most $`\ell+1`$ terms per bin and the bin widths sum to at most $J$ per band since description frames are prefix-free. The total mean location error is at most $`2^{-h}\sum_{\ell\le h/p}C_0(\ell+1)2^{p\ell}=O(h+1)`$.

Replacing delayed true totals by their estimates costs at most $`\sum_{\ell\le h/p} W(\ell)Y_\ell`$ in mean absolute error. With $`m=h-p\ell\ge0`$ we have

```math
 \sqrt h\,2^{-\rho h} W(\ell)
 =\sqrt{p+m/\ell}\,2^{-m/(2p)}
 \le K(m)=\sqrt{p+m}\,2^{-m/(2p)} . \qquad (12)
```

The series $`\sum_{m\ge0}K(m)`$ converges. For an explicit bound, replace $`K(m)`$ by $`(p+m)2^{-\lfloor m/(2p)\rfloor}`$. Grouping $`m=2pj+i`$ for $`0\le i\lt2p`$ gives the sum $`\sum_{j\ge0}(4p^2-p+4p^2j)2^{-j}=16p^2-2p`$. For each fixed $\ell$ the successive eligible horizons use distinct nonnegative delays. Thus [the finite change of order](Transfer.lean) gives

```math
 \sum_{h\in I_N} z_h
 \le O(1)+\sum_{1\le\ell\le 2N/p}Y_\ell\sum_{m\ge0}K(m)
 = O(N^{1-\sigma}). \qquad (13)
```

The first term includes the summable normalized location loss. An exceptional band may affect every later horizon, yet its total normalized charge is bounded.

As a further guard, at each prefix one can clip to the interval from the [exact short-history prefix](https://github.com/amcnamara/research-complexity/blob/aaf0162b402d2512ded54f3cad21c1728e96e53d/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-scale/mass.md#a-polynomial-size-bound-on-all-short-histories) at cutoff $h$ to that prefix plus the number of all omitted valid frames up to the same size. This interval contains the truth and has width $`O(2^{\rho h}/\sqrt h)`$ uniformly, by the grammar mass and the sum of $`2^{-a/2}`$ over $`2^a\gt h/(k+1)`$. Thus the output can even have bounded $`z_h`$ separately at every horizon. The guard can only decrease (13). The mixed clipping in (9) already suffices.

Enumerating all candidate frames and bins, validating them, computing totals and the reference intervals, accumulating delayed counts, clipping and writing all prefixes cost $`2^{O(h+1)}`$ time in total. There are at most exponentially many objects in $h$ and each scalar call has a common exponential bound in $`\ell+1\le h+1`$. Exact arithmetic on their outputs fits the same bound. On other horizons output zeros. All operations are polynomial in unary $X$. This completes the comparison. The [individual-length tests](lengths.md) delimit what it implies for decision.
