# Pricing any fraction of the projected equations

One need not recover nearly all the directions in (9). At successive scales, each known parent bin specifies which selectors still need a decision at its midpoint. Every independent equation at that midpoint can save one bit each time its pivot selector occurs in the bin. This works even when the pivot selectors are completely different at neighboring thresholds.

## A fractional version of the sampling inequality

Keep the balanced parameters, fixed raw coordinates, spaces and finite information $`\mathcal H`$ of [the sampling inequality (9)](sampling.md). Use base two logs. Let $`F`$ be any nonempty part of the position grid with the uniform distribution on that part. Define

```math
 \begin{aligned}
 \Delta &= a\log_2(q+1)-\log_2 |F|,\\[0pt]
 h_u&=\dim\sum_I J\{f\in R_I:f W_u=0\},\qquad \bar h=\mathbb E_F h_u .
 \end{aligned}
```

For $`L^3\le b_*\le q`$, $`L=\lceil\log_2 n\rceil`$, we have

```math
 \frac{p}{q+1}\,\bar h\,\log_2(q/b_*)
 \le H_F(\mathcal H)
   +O\left(a+\frac{kG L}{b_*}+L\sqrt{a\Delta}\right).                   \qquad (31)
```

The sum of dimensions is at most $`G`$ and the maximum at most $`k`$. No graph assumption enters here. A second version, when $`p=q`$ and every selector independently orders the left labels as a permutation of positions $`0,\ldots,q-1`$, applies on **any subset** of those permutations. It replaces $`L\sqrt{a\Delta}`$ by $`\Delta`$. The latter version uses the same $`\Delta`$, measured from the whole grid.

In particular on the full grid with $`H(\mathcal H)=O(a)`$, if $`\bar h\ge\beta d`$ for any fixed $`\beta\gt0`$ then $`G=\Omega_\beta(aq/(kL))`$. Round $`\max\{L^3,kGL/a\}`$ up as in (15). A positive fraction of the projected directions already gives the stretch bound. For $`G=O(aL)`$ and $`k\le n^{1-\gamma}`$ with $`\gamma\in(0,1)`$, take $`b_*=\lceil n^{1-\gamma/2}\rceil`$. With the same information allowance we get $`\bar h=O_\gamma(a/L)`$. These conclusions apply to the spaces fixed by the information. The true tied rows themselves may use other sources.

## Midpoint decoding

Use the random left permutation, prefix and doubling batches in (11). At the beginning of each batch, perform the determinant assignment preceding (12), using only the information and the positions already known. For each internal threshold $`1\le j\lt q`$, let $`P_j`$ be the set of selector columns of the chosen minor in that group. Then the assigned equations have an invertible square matrix on $`P_j`$ and $`\sum_j|P_j|\ge h_u`$. This lower bound is for **every batch**. It does not require knowing $`h_u`$.

Let $`Q`$ be the least power of two at least $`q+1`$ and $`b`$ the least power of two at least $`b_*`$. Give both sides an independent uniform shift $`s\in\{0,\ldots,Q-1\}`$. For scales $`w=Q,Q/2,\ldots,2b`$ split every integer interval

```math
 [s+rw,s+(r+1)w),\qquad r\in\mathbb Z ,
```

into two halves. A midpoint $`j`$ has probability $`1/w`$ to be used at that scale. It cannot occur at two scales. For all used internal midpoints give the exact hits and bad assigned rows for the batch just as in (12), using the same definition of bad. Each threshold has probability at most $`1/b`$ to be used. Thus the expected total list cost over all batches is $`O((1+(a+kG)/b)L)`$ by (11). This uses the shift's independence from the true positions, permutation and the row assignment on each true prefix.

Send the first prefix literally. For each later batch send the containing interval at scale $`Q`$ for each position, using at most one bit, then the successive half choices, then the final within-bin offsets in $`\log_2 b`$ bits. Absent deductions this takes at most $`a\log_2(q+1)+O(a)`$ bits. At boundary intervals where the midpoint is outside $`1,\ldots,q-1`$ use all the half bits. At an internal midpoint $`j`$ with bin $`B`$, for each left label $`l`$ of the batch the threshold vector is $`a_l^j=(\mathbf 1\{u_{il}\lt j\})_i`$. Its entries are already known outside the selectors with $`u_{il}\in B`$, by the current bin indices. For those with $`u_{il}\in B`$ send just the half bits **outside** $`P_j`$.

In the absence of errors this determines all remaining entries by the invertible matrix and the corrected right sides in (12). If $`\eta_{jl}`$ rows were bad, deleting them reduces the column rank on the still unknown entries by at most $`\eta_{jl}`$, since any subset of the original pivot columns was independent. Send at most $`\eta_{jl}`$ additional bits on columns outside a deterministically chosen independent subfamily of the restricted matrix. The omitted bits are uniquely determined. In particular no extra pivot addresses are needed. The use of the current bin in this argument does not reveal any still unknown half choice. Finish the entire batch before changing its equations.

## Counting the savings

For a batch $`M`$ of size $`m`$ define $`N_{iM}(B)`$ to count its positions in bin $`B`$ for selector $`i`$, and $`\mu_M(B)=m|B\cap\{0,\ldots,q\}|/(q+1)`$. Write

```math
 Z_w=\sum_{M,i,B}|N_{iM}(B)-\mu_M(B)|
```

at one scale, including all later batches and all bins meeting the position range. Before the charge for errors, the savings are the sum of $`N_{iM}(B)`$ for the pivot selectors at the used internal midpoints. Replacing them by $`\mu_M(B)`$ costs at most $`Z_w`$, **even for adaptive pivots**. Conditional on the point and the permutation, the expected sum of these model counts for this batch over the shift is at least

```math
 \frac{m}{q+1}\big(h_u-2wt\big).
```

Indeed keep only thresholds $`j`$ whose entire width-$`w`$ bin centered at $`j`$ is inside $`[0,q+1)`$. At most $`2w`$ internal thresholds are dropped. For each retained threshold the factor $`1/w`$ cancels the bin length. The bound also holds when negative. The $`2wt`$ loss summed over geometrically decreasing widths and all batches costs $`O(a)`$. The unsampled initial prefix has size at most $`p/L`$, so ignoring its savings costs $`O(a)`$ using $`h_u\le d=t(q-1)`$. There are $`\log_2(q/b_*)+O(1)`$ scales. Thus the mean gross savings are at least the left side of (31) minus $`O(a)+\sum_w\mathbb E Z_w`$.

On the full uniform grid each count conditional on shift and permutation has variance at most $`\mu_M(B)`$. Hence the sum of its mean absolute deviations over bins is at most $`\sqrt{m(2+(q+1)/w)}`$ by Cauchy–Schwarz. Since $`m=\Omega(p/L)`$, summing over selectors and batches gives $`O(a\sqrt{L/w})`$ at that scale. The geometric sum for $`w\ge b_*`$ is $`O(a)`$. On **any fixed** tuple of permutations with $`p=q`$, take the expectation over the left permutation instead. Sampling without replacement has the same variance upper bound with its own mean, by nonpositive covariance of distinct membership indicators. The means across bins differ from $`\mu_M`$ in total absolute value by at most $`2m/(q+1)`$ because position $`q`$ is missing. This costs $`O(aL/q)`$ in all.

For general $`F`$ couple its uniform point $`u`$ to a uniform full-grid point $`v`$ with expected number of different positions at most $`\sqrt{a\Delta}`$. For completeness, expose $`u`$ in a fixed coordinate order. At each step, condition on the past and couple its next distribution $`\pi`$ to uniform $`\nu`$ by matching their common masses and using the two remainders. The next coordinate of $`v`$ is uniform given both pasts. The probability of mismatch is at most

```math
 \frac12\sum_z|\pi_z-\nu_z|
 \le \sqrt{\sum_z(\sqrt{\pi_z}-\sqrt{\nu_z})^2}
 \le \sqrt{\sum_z\pi_z\log_2(\pi_z/\nu_z)} .
```

The first bound is Cauchy–Schwarz. The second follows from $`(\sqrt x-1)^2\le x\ln x-x+1`$ for $`x\ge0`$, by $`y\ln y-y+1\ge0`$ at $`y=\sqrt{x}`$ and continuity at zero. The expected sum of the divergences is $`\Delta`$ by the entropy chain rule. Apply Cauchy–Schwarz once more. For each fixed shift and permutation a changed position alters $`Z_w`$ by at most two. This proves $`\sum_w\mathbb E_F Z_w=O(a+L\sqrt{a\Delta})`$. No coupling needs to preserve the pivot choices.

Finally the entropy to be described is $`a\log_2(q+1)-\Delta`$. The independently chosen shift and permutation cost no information about $`u`$. Given them and $`\mathcal H`$, the lists and successive bits have a prefix description as in (10). The extra error bits are covered by the list charge. Comparing expected lengths, using $`0\le\Delta=O(aL)`$ to absorb $`\Delta`$ into $`O(L\sqrt{a\Delta})`$, proves (31). For permutations the direct variance estimate leaves just the original $`\Delta`$ term.

## Verification boundary

[Splits.lean](Splits.lean) proves that a subspace admits an injective reading on at most its dimension many coordinates (`readCoordinates`), and that erasing any subset of the pivot equations needs at most one extra coordinate per erased equation (`splitRecovery`). A chosen extra coordinate outside the current bin is already known. [splits.py](splits.py) replays every position vector on one left label with $`(t,q)=(3,5),(4,4)`$, all shifts and final widths one, two and four. It varies the pivot columns and row erasures with both the point and the midpoint. All 20,184 decodings agree with the starting positions, with 36,881 pivot hits and 8,742 repairs. The mean hit identity is checked as a rational equality for each position vector and final width. The replay takes the surviving right sides as given. [The earlier test](check.py) checks the raw correction that produces them. The concentration, entropy and asymptotic statements are hand deductions.
