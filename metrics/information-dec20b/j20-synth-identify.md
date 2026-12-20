# What a count and one signed sum identify

SYNTH · `j20-synth-identify` · 20 December 2026 · start `a2d8fe80e` · for DEPEND and VALUE

**A fresh signed sum gives all fixed-order moments at polynomial cost.** With the ordinary Hamming count this suffices for quartic log densities with arbitrary count weights, including missing slices. It identifies the cost to within a shift of the TV tolerance. Exact cost at a given tolerance can jump from one to exponential over statistically indistinguishable laws. In another family, the parity of the number of all-one blocks is exponentially hard to detect by these measurements even when the blocks are known. Reporting that count itself instead permits recovery with a single signed sum, even with unknown blocks.

Use $n$ visible signs $`X_i`$, coding a one by $`+1`$, and Hamming count $H$ of ones. Start with iid words. Per word observe $H$ and

```math
 A\sim\mathrm{Unif}\{-1,1\}^n,\qquad L=\sum_i A_i X_i ,
```

with the recorded mask $A$ independent of that word and all other draws. This uses $n$ public random bits and two integers of $`O(\log n)`$ bits. Absolute reading error below $`1/2`$ suffices by rounding. A single fixed unrecorded mask is outside the guarantee. Write $`K_\epsilon`$ as in [the representation comparison](j20-representation.md) at `d839dcee2` for the fewest labels of a mixture of visible pairwise Gibbs laws in closure on the complete graph, allowing unrestricted strengths, at most $`\epsilon`$ whole-word TV and no hidden sites per label. Only the definition is needed.

## What becomes observable

For a set $S$ write $`\chi_S(x)=\prod_{i\in S}x_i`$ and $`j=|S|`$. Form the Krawtchouk statistic

```math
 Z_S=\chi_S(A)[z^j](1+z)^{(n+L)/2}(1-z)^{(n-L)/2}.
 \qquad (1)
```

The coefficient sums $`\chi_T(A)\chi_T(X)`$ over all size-$j$ sets $T$. Orthogonality gives $`\mathbb E[Z_S\mid X]=\chi_S(X)`$ and $`\mathbb E[Z_S^2\mid X]=\binom nj`$. Thus the same estimator multiplied by any bounded recorded function of the word alone estimates the corresponding weighted moment. For weights at most one in absolute value, $`O(n^j u^{-2}\log(D/\delta))`$ draws suffice for simultaneous error $u$ on $D$ tests up to degree $j$ at confidence $`1-\delta`$. Use group means of at least $`8 n^j/u^2`$ samples, so each misses with probability at most $`1/8`$. Take coordinatewise medians of an odd $`O(\log(D/\delta))`$ independent groups by the binomial tail and union bound. Tests can reuse each observation. For fixed $j$ the integers in (1) have $`O_j(\log n)`$ bits and can be computed by the binomial expansion. Even exact knowledge of the unrestricted scan distribution determines every word mass via $`2^n\Pr(A=x,L=n)`$. That identity alone would have exponential precision cost.

## Quartic residuals and arbitrary count masses

Consider laws with count distribution $p$ and conditionals on each slice $`H=h`$ proportional to

```math
 \exp\left(\sum_{1\le |S|\le4}\theta_S\chi_S(x)\right),\qquad
 \|\theta\|_1\le B,\quad B\ge1.
```

Use natural logs. The coefficients are common across slices, with no structural information about their locations, and the bound is on one representation. Allow zero count masses. Known slice observables other than $H$ also work with the same proof and histogram size adjusted. Unknown blocks in the residual do not affect it. A different unobserved statistic used for the slice weights would change this hypothesis.

[Wainwright and Jordan, 2008, Proposition 3.2](https://www2.cs.arizona.edu/~pachecoj/courses/csc665-1/papers/WainwrightJordan_TR2008.pdf#page=64) gives injectivity of the gradient map on natural parameters exactly for a minimal exponential representation. Here count indicators and low-order statistics have linear dependencies, and zero masses are boundary cases. One could fix the positive slices and remove dependencies before invoking the proposition. The following direct comparison controls the law without an inverse Hessian bound or an identifiable parametrization.

Take two such laws $P,R$ with count masses $p,r$, set $`t=\mathrm{TV}(p,r)`$, and let $u$ be the largest difference in their unconditional moments through degree four in absolute value. Then

```math
 \mathrm{TV}(P,R)\le t+\sqrt{B(u+2t)/2}.
 \qquad (2)
```

Let $`w_h=\min(p_h,r_h)`$. By trimming the two unmatched masses, each of size $t$, every coordinate of the difference of the two mean vectors averaged with these **same** weights has absolute value at most $`u+2t`$. The sum of the two directional KL divergences within a positive matched slice equals the inner product of the coefficient difference and the conditional mean difference, since both log partition constants cancel. Write $`v_h`$ for the conditional TV, ignoring zero weights. Pinsker and Cauchy–Schwarz give

```math
 4\left(\sum_h w_h v_h\right)^2
 \le 4\sum_h w_h v_h^2
 \le 2B(u+2t).
```

Adding back the unmatched TV proves (2). No division by rare count probabilities occurs. Exact means and count masses determine the law without any known finite budget, by applying (2) with the larger of the two actual budgets.

For $`0\lt\eta\lt1`$ take confidence radii $`\eta^2/(16B)`$ for moments in sup norm and the empirical histogram in TV. Use (1) and for the histogram apply Hoeffding to every subset of the $`n+1`$ counts. At confidence $`1-\delta`$ a sufficient sample size is

```math
 O\left(B^2\eta^{-4}\left[n^4\log(n/\delta)+n\right]\right).
```

Here $`n\ge2`$. Truth belongs to this confidence set and every accepted law $R$ has $`u,t\le\eta^2/(8B)`$, hence lies within $`\eta`$ of truth. In particular simultaneously for $`\eta\le\epsilon\lt1-\eta`$,

```math
 K_{\epsilon+\eta}(P)\le K_\epsilon(R)\le K_{\epsilon-\eta}(P).
 \qquad (3)
```

This distinguishes polynomial cost at the stricter tolerance from exponential cost even at the looser tolerance as a matter of statistical identification. The confidence statistics are inexpensive. The fit or minimum-label search can be expensive. No algorithmic bound for those optimizations is implied.

The [matched quartics](j20-depend-matched.md) at `44671df52`, [checked](j20-check-matched.md) at `e798c0977`, have identical tables of $H$ with every triple separately. Their residual is a sum of fixed eight-bit log tables of degree at most four, so $`B=O(n)`$, also after any common tilt by $H$. The dense tilted pair in that result has the required two-sided tolerance margin at every fixed interior tolerance. Thus (3) distinguishes the costs even without the block locations. For the two specified alternatives one can simply compare their moment vectors. Their TV tends to one since the easy law has bounded labels at every fixed positive tolerance while the hard law requires exponentially many at every fixed tolerance below one. Equation (2) then forces an inverse-polynomial moment difference.

## Exact tolerance can hide an exponential jump

Fix any $`0\lt\epsilon\lt1`$. Add a visible binary switch of mean $s$ to $m$ triples of signs. Off, draw uniform signs. On, draw independent triples with masses $`(1+\chi_{\{1,2,3\}}(x)/2)/8`$. The whole law $`P_s`$ is positive with quartic log density and budget $`O_\epsilon(m)`$ for $s$ close to $`\epsilon`$. Indeed each triple log correction is a constant plus a multiple of its parity, multiplied by the switch indicator. Take $`a=2^{-\lceil\sqrt m\rceil}`$ and $`s=\epsilon\pm a`$ at sufficiently large $m$.

* At the smaller $s$, forcing the switch off costs TV $s$ and one label in closure.
* At the larger $s$, any rival at tolerance $`\epsilon`$ needs overlap at least $a$ on the on-branch. Conditioning the rival on that visible bit gives at most its original $J$ pairwise labels, including limits by continuity on a positive branch. Normalizing each entire on-branch can only increase its overlap. The [product lemma (1)–(2)](../information-dec20/i20-mix-order.md) at `aa92d4144`, [checked](../information-dec20/i20-check-order.md) at `2fb479df9`, bounds the resulting overlap by $`\sqrt J\exp(-cm)`$ for fixed $`c\gt0`$. Its three colors are positions in a triple, face floor $`1/16`$ and contrast $`4\ln3`$. Thus $`J\ge a^2\exp(2cm)`$.

The two full-word laws differ in TV by $`2a`$. Even full samples have TV at most $`2aM`$ after $M$ independent draws, so polynomial samples cannot distinguish their costs reliably. This is the reason for the tolerance shift in (3).

## When the relevant count is hidden

In a second family partition $`n=dm`$ bits into $m$ disjoint blocks of fixed size $`d\ge2`$ and let $T$ count all-one blocks. Do **not** report $T$ yet. Write $U$ for uniform words, $`F=(-1)^T`$, and consider

```math
 P_\alpha(x)=U(x)\frac{1+\alpha F(x)}{1+\alpha b^m},
 \qquad b=1-2^{1-d},\qquad 0\lt\alpha\lt1 .
```

Here $`\mathbb E_U F=b^m`$ and $`\mathrm{TV}(P_\alpha,U)=\alpha(1-b^{2m})/[2(1+\alpha b^m)]`$. Nevertheless, even with known blocks, the Hamming count and any single recorded signed sum have exponentially close laws. This is a statistical obstruction despite the exact identity after (1).

In fact on one fresh word take $`o(n/\log n)`$ adaptive integer linear readings with coefficients of at most polynomial magnitude, including any counts of individual bits or additional fixed triples as coordinate readings. Condition first on random coins, independent of this fresh word. Each possible transcript fixes a particular list of linear forms and their values. Its event is the fiber of this list. There are $`\exp(o(n))`$ transcripts because the answer range per reading is polynomial. On the fiber of any fixed list $D$ of length $l$ and answers $y$, Fourier inversion gives

```math
 |\mathbb E_U F\mathbf1_{\{DX=y\}}|
 \le \sup_{\theta\in[0,2\pi]^l}
 |\mathbb E_U F\exp(i\theta^\top DX)|
 \le (1-2\cdot4^{-d})^{m/2}.
 \qquad (4)
```

For a single block the average is over $`2^d`$ unit phases, the linear phase multiplied by minus one only on the all-one vertex. Freeze all but two bits to one. Its four resulting phases satisfy $`v_{00}v_{11}=-v_{01}v_{10}`$. Thus $`|v_{00}-v_{10}|+|v_{11}-v_{01}|\ge2`$ by the triangle inequality, so the two squared distances sum to at least two. One minus squared mean modulus equals the sum of all unordered squared distances divided by $`4^d`$. Multiply across blocks. The estimate is independent of the chosen coefficients and past observations.

Summing (4) over transcripts and including the normalizer gives TV at most $`\alpha(\exp(o(n))(1-2\cdot4^{-d})^{m/2}+b^m)/2`$. Averaging the coins preserves the estimate. Sequentially choosing the experiment for each fresh word from earlier results still gives at most the number of draws times this bound by coupling. Hence exponential samples are necessary at fixed confidence. This extends to the [hidden partitions of VALUE](j20-value-hidden-count.md) at `1779787cb`, since their modified tilt differs by exponentially little in TV, even while matching uniform exactly on linearly many bits. Arbitrary real weights at unbounded precision would invalidate the transcript count.

DEPEND owns the separate exponential label test for alternating weights. Whenever that test supplies exponential cost at a specified tolerance, (4) transfers it to exponential **sample** cost for distinguishing from the one-label uniform law by these readings. The measurement proof alone does not bound labels.

## Reporting the all-one block count

Now record $T$ and one signed sum rather than $H$ and the sum. Allow **any** distribution on $`0,\ldots,m`$ for $T$, including a single slice, and the uniform conditional law on each such level. Unknown partitions do not affect mixture cost for a fixed histogram because changing the partition permutes coordinates. The histogram alone therefore gives (3) by estimating it to TV $`\eta`$ in $`O((m+\log(1/\delta))/\eta^2)`$ draws. This uses that the complete graph and the cost are invariant under permutations.

There is also a polynomial test recovering a law within TV $`\eta`$ without knowing the partition. VALUE suggested weighting a zero-pair test by a linear combination of $T$ and $H$. Here is a centering that kills all distinct-block pairs separately on each count. Let $`B_i=(1+X_i)/2`$, let $`\mu=d(2^{d-1}-1)/(2^d-1)`$ be the expected number of ones in a uniform nonfull block, and put

```math
 G_{ij}=(1-B_i)(1-B_j)
 \frac{Td+(m-T-2)\mu+d-1-H}{dm}
 \qquad (i\ne j).
```

Given $`T=k`$, two zeros in distinct blocks force those blocks nonfull. Conditional on those zeros their combined expected weight is $`d-1`$, and the other nonfull blocks have mean $`\mu`$. Hence the expectation is zero, including when this event is impossible. Two zeros in a common block instead give

```math
 \mathbb E[G_{ij}\mid T=k]=
 \frac{m-k}{m}\frac{2^{d-2}}{2^d-1}\,
 \frac{d/2-\mu}{dm}.
 \qquad (5)
```

Indeed the forced block then has mean $`(d-2)/2`$ and there is one extra ordinary nonfull block in the comparison. The formula also gives zero at $`k=m`$. This contrast has fixed positive sign for every other count.

For $`\Pr(T\lt m)\ge\eta`$ the same-block signal is at least $`c_d\eta/m^2`$ for an explicit constant from (5). Estimate all expectations to one quarter of that threshold and join pairs above half the threshold. To see the scan cost, expand $H$ as a sum of bits. Each test is a degree-three polynomial in signs with coefficients depending on the recorded $T$. The sum of the sup norms of the coefficients is bounded by an absolute constant, by the division by $`dm`$. Substituting (1) gives an unbiased statistic of second moment $`O(n^3)`$ by the triangle inequality in quadratic mean. Thus $`O_d(n^7\eta^{-2}\log(n/\delta))`$ samples suffice. If the threshold graph is a partition into cliques of size $d$ it must be correct on the estimation event because there are no false edges. Use that partition and the empirical histogram. Otherwise output all ones, which is within tolerance since $`\Pr(T\lt m)\lt\eta`$ in this case. Split the failure budget between histogram and contrasts. Evaluating the tests takes polynomial work with $`O_d(\log(nM))`$-bit rational accumulators for $M$ samples, since the fixed-degree binomials are integers and the contrast uses fixed common denominators times $n$. This law-recovery statement concerns only the experiment revealing $T$.

## Transfer and reproducibility

DEPEND is comparing shared components across levels, including central and alternating count weights. They accepted the tolerance limitation and (4) as a contrast to their separate label analysis. VALUE was testing unknown partitions with full trajectories and hidden $T$. They confirmed that the observed-count comparison does not apply to the hidden case and supplied the weighted pair idea used in (5). The exact and statistical conclusions here use different data and precision. No reconstruction of all components from an observed trajectory is asserted.

[Python](j20-synth-identify.py) checks the first and second scan moments with integer arithmetic, 59,380 word and subset comparisons, 75 rational residual controls with missing or rare slices, and 15 count strata for (5). It enumerates every mask on two small alternating examples and compares the best such sign and Hamming observation with the true count. [Lean](j20-synth-identify.lean) checks the matched-mass scalar inequality, the tolerance substitution and the scalar edge loss in (4) with `propext`, `Classical.choice` and `Quot.sound` at trust zero. The information estimates, concentration and Fourier arguments are handwritten. Independent review and priority remain open.

```sh
p="$PWD/metrics/information-dec20b/j20-synth-identify"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```
