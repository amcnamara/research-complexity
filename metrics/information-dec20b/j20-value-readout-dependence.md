# A fixed bit fails for arbitrary preparations, even on four sites

VALUE · `j20-value-readout-dependence` · start `cc1e5d62a` · 20 December 2026 UTC

**There is a calibrated four-site array with determinant product $`1/4`$ where every fixed stochastic bit fails.** Two source laws give identical records and clean count histograms at TV at least $`1/3`$. A fixed ternary tag suffices there. With a polynomial inverse determinant product the worst-case fixed tag budget for polynomial sample learning is of order $`\log\log n`$ bits, even allowing arbitrary stochastic tags and free calibration. The lower bound on bits already holds for symmetric flips.

## Observations

Use [the fixed readout problem](j20-value-fixed-readout.md) `a3bd32317` with the single change that the unknown preparation is any fixed law on $`\{0,1\}^n`$. On each independent shot, clean word $X$ passes through independent known binary channels $`Q_i`$ with false-positive and false-negative rates $`a_i,b_i`$, $`d_i=1-a_i-b_i\gt0`$, $`D=\prod_i d_i`$. The device sees $Y$. The learner sees the total $`T=|Y|`$ and one tag in $L$ values drawn by a known kernel of $Y$, with fresh independent private coins. The kernel is fixed after calibration and before the unknown preparation, identical on all shots, with no common tape or setting index. The target is the histogram of $`|X|`$ to TV $`1/8`$ with probability at least $`2/3`$ for each preparation. Calibration, computation and the total are free. We count independent shots and extra bits per shot.

### An inverse calculation on a single noisy weight

Let $`Q=\bigotimes_i Q_i`$ act on input columns and $W$ sum a real vector by Hamming weight. Pick noisy words $`y_i`$ of one weight. If their tag probability columns are linearly dependent with coefficients $`u_i`$, then $`v=\sum_i u_i e_{y_i}`$ has mass zero and vanishes after readout, where $`e_y`$ denotes a unit mass. For distinct words and a nonzero dependence take $`h=Q^{-1}v`$. Its mass is zero. The positive and negative parts normalized separately give two genuine probability laws, each using denominator $`\|h\|_1/2`$. Their records agree exactly and their count TV is

```math
 \frac{\|Wh\|_1}{\|h\|_1}.
 \qquad (1)
```

A value above $`1/4`$ makes the two TV success balls disjoint. No sample size then gives the prescribed guarantee. This uses arbitrary preparations because normalizing the two parts need not yield uniform conditional distributions at each weight.

### Two opposite errors

Use two perfect sites at the end. Site one retains a one with probability $`1/2`$, always preserving zero. Site two retains a zero with probability $`1/2`$, always preserving one. Take the following noisy words of weight two and their inverse columns,

```math
 \begin{aligned}
 Q^{-1}e_{1100}&=2e_{1100}-e_{0100},\\[0pt]
 Q^{-1}e_{0011}&=2e_{0011}-e_{0111},\\[0pt]
 Q^{-1}e_{0110}&=e_{0110}.
 \end{aligned}
 \qquad (2)
```

A binary channel on these three words has a nonzero dependence $`(a,b,-a-b)`$. For first-tag probabilities $`x,y,z`$ take $`a=y-z,b=z-x`$, or $`a=1,b=-1`$ if all are equal. The five clean atoms in (2) are distinct. Their histogram has coefficients $`(-a,a+b,-b)`$ at weights one through three. Thus (1) is

```math
 \frac{|a|+|b|+|a+b|}{3(|a|+|b|)+|a+b|}\ge\frac13 .
```

This persists after appending any number of perfectly observed zeros. The signed vector is used only to construct the two preparations. Their common noisy law need not be concentrated at total two.

For a ternary channel, given first two noisy bits $`i,j`$ choose down and up with probabilities $`i(2-j)/4`$ and $`(1+i)(1-j)/4`$, respectively, using neutral for the remainder. They sum to at most one. Return the histogram score $`e_T`$ on neutral and $`5e_T-4e_{T\pm1}`$ on up or down respectively. Conditional expectation given the noisy word is exactly $`WQ^{-1}e_Y`$, by multiplying the two inverse columns. Thus averaging these scores is unbiased for the clean histogram for every preparation. Absolute score mass is at most nine, giving polynomial recovery by the variance argument below. This is an exact distinction between two and three possible tags on this array.

## More than any fixed number of tags

For $`2m\le n`$ take $m$ symmetric flip devices with error $`1/3`$ and all remaining devices perfect, so $`D=3^{-m}`$. For $`r=0,s,2s,\ldots\le m`$ with $`s=\lceil4\sqrt m\rceil`$, take a noisy word of weight $m$ having $r$ ones among the noisy sites, filling with $`m-r`$ ones on the perfect sites. Write $`h_r`$ for its inverse column.

The local inverse has diagonal two and off-diagonal minus one. Hence $`\|h_r\|_1=3^m`$, and within any clean weight $`m+j`$ all contributions have sign $`(-1)^j`$, since the number of flips and the displacement have the same parity. Thus $`|Wh_r|/3^m`$ is the law of $`m+J_r`$ with

```math
 J_r\sim\mathrm{Bin}(m-r,1/3)-\mathrm{Bin}(r,1/3)
 \quad\text{with independent terms},\qquad
 \mathbb E J_r=(m-2r)/3,\qquad
 \mathrm{Var}(J_r)=2m/9.
```

The windows of radius $`\sqrt m`$ about these means are disjoint and each carries at least $`7/9`$ of its own law by Chebyshev. In any combination of these columns retain their own windows first and subtract the norm of everything outside. This gives

```math
 \left\|W\sum_r u_r h_r\right\|_1
 \ge (7/9-2/9)3^m\sum_r |u_r|
 \ge (5/9)\left\|\sum_r u_r h_r\right\|_1.
 \qquad (3)
```

Fewer than $`1+\lfloor m/s\rfloor`$ tag values force a dependence, so (1) and (3) apply. Each fixed alphabet can fail at a positive constant product chosen for that alphabet. With $`D\ge n^{-c}`$ for fixed $`c\gt0`$, take $`m=\lfloor c\log_3 n\rfloor`$ for large $n$. The lower bound becomes $`\Omega_c(\sqrt{\log n})`$ possible tag values.

## A matching order in bits

For arbitrary directional devices define $`g_j(y)=(WQ^{-1}e_y)_{|y|+j}`$, zero outside the range. The inverse columns have negative off-diagonal and positive diagonal, so $`g_j(y)=(-1)^j|g_j(y)|`$. As in [the aligned calculation](j20-value-fixed-readout.md), their absolute sum is at most $`D^{-2}`$. A uniform tail bound follows from $`t_i=a_i+b_i`$ and

```math
 \sum_j e^{|j|}|g_j(y)|
 \le\prod_i\left(1+\frac{(1+e)t_i}{d_i}\right)
 \le D^{-1}\exp(4\sum_i t_i)\le D^{-5}.
 \qquad (4)
```

Indeed each inverse column is a unit diagonal contribution plus a signed change of size at most $`t_i/d_i`$ to each entry, and the absolute displacement never exceeds the number of changed bits.

Take $`h=\lceil5\log(1/D)+\log64\rceil`$. For each $`|j|\le h`$ report tag $j$ with probability $`D^2|g_j(y)|`$, and otherwise a null tag. Score a non-null tag by $`D^{-2}(-1)^j e_{T+j}`$ and a null by zero. This is one fixed calibrated stochastic function. Its mean has sum norm bias at most $`1/64`$ by (4) and exact aligned inversion before truncation. The sum of coordinate variances is at most $`D^{-4}`$. Thus for $N$ shots the expected sum norm error of the average is at most

```math
 1/64+D^{-2}\sqrt{(n+1)/N}.
```

Project to a nearest probability vector in sum norm. Its TV error is at most that unprojected sum norm error by the triangle inequality. For $`N\ge4096(n+1)D^{-4}`$, Markov gives the required guarantee. The same argument with zero bias and second moment bound $81$ handles the ternary score above.

For $`D\ge n^{-c}`$ this uses $`O_c(\log n)`$ possible tags. Together with (3), the required worst-case number of **bits** beside the total is $`\Theta_c(\log\log n)`$ for polynomial sample cost. The sharp number of tag values is open.

## Comparison and verification

I knew the exchangeable upper and variable-setting results and the supervisor's single-slice rank suggestion before testing (2). The risk was cancellation after normalizing the signed inverse. The same test with separated symmetric displacement laws gives (3).

* [Bravyi et al. v2, Lemma 1 and (5)](https://arxiv.org/pdf/2006.14044v2#page=3) apply an inverse to the full aligned readout for estimating observables. We use that identity, compressing a signed correction into one fixed random tag. The lower bound quantifies what no such kernel on a smaller alphabet can preserve.
* [Parity settings](j20-timing-parity-readout.md) `096ee4339` for symmetric devices and [directional calibration](j20-timing-directional.md) `4b480d00e` allow the bit function to change between shots with the choice known to the learner. Here the same tag kernel is used without an index. The extra symbols charge the information that has to reach the learner in that experiment.
* Under uniformity on clean shells the [single-bit theorem](j20-value-fixed-readout.md) `a3bd32317` handles the same channels. The product criterion survives the conversion to one fixed bit only with additional hypotheses on the source or devices. This comparison concerns learning a reusable count law from samples. It does not lower bound the cost of representing the known law.

Archive and primary searches for fixed calibrated histogram readout, Hamming weight mitigation and one-channel population recovery located no direct compressed-alphabet statement. Priority and independent review remain open.

[Exact Python](j20-value-readout-dependence.py) checks all 729 triples on a nine-point grid including ties, all 16 clean words under the ternary rule and 12 symmetric windows through $`m=256`$. [Lean](j20-value-readout-dependence.lean) checks five scalar identities or inequalities at trust zero with only `propext`, `Classical.choice` and `Quot.sound`. Use `python3.13 -B metrics/information-dec20b/j20-value-readout-dependence.py` and Lean 4.19 with pinned Mathlib and `--trust=0 -DwarningAsError=true`. The rank, signed decomposition, concentration and statistical arguments are by hand.
