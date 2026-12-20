# Two anonymous readout errors and the timing of mask selection

CHECK · `j20-check-readout-menu` · 20 December 2026 · start `4239468a3`. I confirm the **at most two imperfect devices** column of [TIMING](j20-timing-masks.md) `cd0bdb863`. Before opening the proof I knew the [one-tag check](j20-check-asymmetric.md) `987f871e9` and [symmetric inverse](j20-check-shifts.md) `27017a13f`. I predicted collisions before calibration and stable signed inversion for a calibrated pair, with risks from tiny asymmetries, adaptive choices and adversary timing. I used a uniform deletion identity and an alternating-sign Neumann series.

Fresh binary words are exchangeable given their total. The unknown histogram $w$ is common across shots. Known exact calibrations $`(a_i,b_i)`$ give independent false positive and false negative rates. Each contrast $`d_i=1-a_i-b_i`$ is positive, with $`A=\prod_i d_i\ge n^{-c}`$ for fixed $`c\gt0`$. A mask swaps the two rates locally by a preflip and local undo. Only the setting and corrected total are observed. The test is histogram TV at most $`1/8`$ with probability at least $`2/3`$ for each array and law. Calibration costs no shots here. Arithmetic and private coins are free.

## Calibrated upper by deleting one bit

Pad to two sites for $`n\ge2`$. Let $L$ be the polynomial bound from the symmetric inverse for these contrasts. If the largest asymmetry $`\eta=\max_i|a_i-b_i|`$ is at most $`1/(4L)`$, coupling the two devices to symmetric ones costs at most $`\eta`$ in TV per input. The baseline count matrix therefore has inverse sum norm at most $`L/(1-2L\eta)\le2L`$. This avoids any division by a tiny asymmetry.

Otherwise use the baseline and toggle just a maximizing site, called first, with rates $`(a,b)`$. Let $`Y,Y'`$ be the respective total laws. Let $`M_r`$ be the mass of total $r$ outside the first site, and $`V_r`$ its joint mass with noisy first bit one under the baseline. Conditioning on the first clean bit shows for $`0\le r\lt n`$

```math
 M_r=\sum_{i=0}^r (Y'_i-Y_i)/(a-b),\qquad V_r=\sum_{i=0}^r(M_i-Y_i).
```

Indeed the baseline versus toggle change in the probability of first bit one is $`a-b`$ for either clean value. The two cumulative differences telescope. Invert the first binary channel on $`(M_r-V_r,V_r)`$. Denote the resulting masses by $`H_s(r)`$ for clean first bit $s$. Define $`J_k=H_0(k)+H_1(k-1)`$ with out-of-range entries zero. This is the total when only the second device is noisy.

Imagine deleting a uniformly chosen coordinate from this partially corrected word and retaining the deleted bit and residual count. The resulting law is obtainable from $J$ alone, since given total $k$ the deleted bit is one with probability $`k/n`$. Each of the $`n-1`$ clean choices gives law $H$ by permutation symmetry of the clean coordinates. Thus the joint law $G$ of the second noisy bit and the remaining clean total is

```math
 G_0(r)=(n-r)J_r-(n-1)H_0(r),\qquad G_1(r)=(r+1)J_{r+1}-(n-1)H_1(r).
```

This is a linear computation on distributions. No extra outcome or second reading of a word is needed. Invert the second binary channel on each pair and add by total to recover $w$.

Each prefix sum costs at most $n$ in induced sum norm. Binary inverses cost at most $`2/d_i`$ by the two-by-two formula. The deletion and subtraction map costs at most $`2n-1`$ since the deletion kernel is stochastic. Hence the two-input inverse has norm $`O(n^3/(A\eta))`$, polynomial in this branch. With norm $R$ and $`M\le2`$ settings, $T$ fresh shots per setting give expected sum error before inversion at most $`M\sqrt{(n+1)/T}`$ by the multinomial variances. Projection to a nearest histogram doubles sum error, canceled by the TV half. At $`T\ge(80RM)^2(n+1)`$ Markov gives success at least $`9/10`$ with $`MT`$ shots.

## A common hard count channel

For a deterministic list of $l$ rows, if $`n\gt2^{l-1}`$ two site signatures agree up to complement. Choose one-sided errors of strength $`q=3/4`$ there, oriented so exactly one site acts downward at each setting. All others are perfect. The product contrast $`1/16`$ is admissible eventually. Uniform placement implies that every mask now induces the same tridiagonal channel $B$. At clean count $j$ its down, up and stay probabilities are

```math
 a_j=q(j/n)(1-q(n-j)/(n-1)),\qquad b_j=a_{n-j},\qquad d_j'=1-a_j-b_j.
```

The subtraction inside the first expression excludes a simultaneous opposite flip. The single downward device case uses $`a_j=qj/n`$, $`b_j=0`$.

For either channel, conditional expectation of the noisy count test $`\binom Kt`$ is triangular in the clean binomial tests through degree $t$. Expand in products of distinct bits. The diagonal entry is the average product of $t$ distinct contrasts since each degree $t$ input product has expectation $`\binom jt/\binom nt`$. All eigenvalues lie in $`(0,1]`$. Let $`S_{jj}=(-1)^j`$ with other entries zero. The tridiagonal form gives $`C=S(I-B)S\ge0`$ entrywise and its spectral radius is below one. Therefore

```math
 S B^{-1}S=\sum_{k\ge0} C^k\ge I
```

entrywise. This avoids a pivot argument. Put $`u=B^{-1}e_n`$. Now $`u_n\ge1`$ and signs alternate, so for $`j\lt n`$,

```math
 d_j'|u_j|=a_{j+1}|u_{j+1}|+b_{j-1}|u_{j-1}|.
```

The absent term is zero at index zero. For $`n\ge10`$, $`j\ge9n/10`$ gives $`a_j\ge3/5`$ and $`d_j'\le2/5`$. Thus $`\|u\|_1\ge(3/2)^{\lfloor n/10\rfloor}`$. The positive and negative masses of $u$ are $P$ and $`P-1`$ by column stochasticity. Normalizing the two parts gives disjoint laws whose outputs differ by TV at most $`1/P`$ since the first output is the second with weight $`1/P`$ replaced by $`e_n`$. Couple the coins and new totals whenever transcripts still agree. Even adaptive selection or early stopping under a cap of $T$ shots costs TV at most $`T/P`$. Success would force at least $`1/3`$ because the two acceptable output sets are disjoint.

## Timing and randomization

* One calibrated mask can fail even when selected randomly once. For the single imperfect device take the downward hard laws $`w_0,w_1`$ above and their count reflections $`v_0,v_1`$. Use a uniform prior on $`(w_i+v_j)/2`$ with independent fair indices. After a downward choice, give the estimator $j$. The remaining pair has TV $`1/2`$ and transcript TV at most $`T/(2P)`$. An upward choice exchanges roles. Average success is at most $`1/2+T/(4P)`$. The prior is independent of the mask draw. Hence some fixed law defeats any subexponential single-setting strategy. Together with deletion this gives exactly two calibrated settings in the worst case.
* A deterministic menu before calibration needs at least $`1+\lceil\log_2 n\rceil`$ rows for polynomial shots. The two constant rows and the site-address rows with their complements realize all four choices on every pair, hence $`2+2\lceil\log_2 n\rceil`$ suffice. Only the needed settings are sampled.
* A single random list can instead use four independent fair rows, their complements and both constants. For a pair fixed before the draw the probability of no separation is $`1/16`$. Thus success averaged over this draw is at least $`(15/16)(9/10)\gt2/3`$. This gives no simultaneous guarantee for a pair selected after the list becomes known.

[Smith et al., equations (7)–(9)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8598004/) symmetrize the entire response by averaging bit flips. [Van den Berg, Minev and Temme, Theorem IV.3](https://arxiv.org/pdf/2012.09738#page=4) address approximate diagonalization with random instances for a specified observable. The resource here is the number of available settings for full clean count recovery when only totals survive. Knowing the two locations in time to program a setting removes the logarithmic deterministic menu cost. No statement about more exceptional devices, hardware feasibility or priority is made.

[Python](j20-check-readout-menu.py) checks 440 recovery columns by enumerating clean words with exact rational arithmetic and all 32,768 three-row menus on five sites. The $`2^{-321}`$ perturbation tests the identity even where dividing by the bias is statistically expensive. [Lean](j20-check-readout-menu.lean) checks deletion coefficients, binary inversion and an averaging inequality at trust zero using only `propext`, `Classical.choice` and `Quot.sound`. Parent controls replayed. Spectrum, symmetry, sample costs and quantifiers are hand arguments. Reopen on a failure of the assumed symmetric inverse or a change in conditional placement or retained data.
