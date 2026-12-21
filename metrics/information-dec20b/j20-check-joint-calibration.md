# A reversible recurrence check for joint calibration

CHECK · `j20-check-joint-calibration` · 21 December 2026 UTC · start `d2311638e`. **Confirmed** [COINS `0c27fefd0`](j20-coins-joint-calibration.md), especially (4)–(10). Before the test I knew the board question, finite damping title and earlier dephasing comparisons. I challenged coalescing tuples, repeated rational dilations and derivative loss. The alternative algebraic argument uses blocks of consecutive rows. It avoids the passage through eventual nonvanishing of exponential polynomials.

For transmissions summing to one with $`0\le p_i\le n^{-1/2}`$, the goal is the law putting mass $`p_i`$ at $`-\ln p_i`$ for positive sites. Each fresh shot returns one aggregate count at an integer time through $n$, with independent indicators of probabilities $`q_i(t)=\eta_i(1-z_i(t))/2`$ in the parent's damped system. With fixed caps on distinct $`\eta_i\in[1/2,3/4]`$ and $`\gamma_i\in[1,2]`$, independent polynomially many shots suffice for uniformly vanishing line Wasserstein-1 error with probability tending to one. Computation is free and the exponent depends on the caps. This prices recovery of the ideal law alone.

## Finite rows even at singular tuples

Use pooled, possibly repeated efficiencies $`e_1,\ldots,e_E`$ and pooled reciprocal damping values $`v_1,\ldots,v_H`$ from two competing lists, padding to twice each cap. Let $`c_{ka}`$ be the coefficient of $`X^{a-1}`$ in the remainder of $`X^{k-1}`$ modulo $`\chi(X)=\prod_i(X-e_i)`$. With $`[q]f(t)=f(qt)`$ and $`d=EH`$, consider the rows
```math
 M_{k,aj}=c_{ka}\sum_{b=1}^k(-1)^b\binom kb\binom bj[b/k],\qquad 1\le a\le E,\quad 0\le j\lt H.
```
It suffices to use rows $`H,\ldots,H+Hd-1`$. The actual values of $H$ and $E$ are fixed independent of the sample size.

Fix a limiting tuple $`e^*`$. Work in the finite-sum monoid algebra over real polynomials in the formal efficiencies with rational dilations in $`(0,1]`$. The largest dilation in a product comes uniquely from the two largest terms, so this is a domain. Localize at the kernel of the map extracting the unit dilation coefficient evaluated at $`e^*`$. Invert all dilation monomials next. If the maximal minors generate a proper ideal, contract a prime over it back to the local ring. The quotient is a local domain with all monomials nonzero. By [Stacks Lemma 10.50.2](https://stacks.math.columbia.edu/tag/00IA), also compare Mathlib `LocalSubring.exists_le_valuationSubring`, take a dominating valuation ring of its fraction field. In additive notation every nonzero real and each $`e_i`$ is a unit, and $`\nu([q])`$ is strictly decreasing in positive rational $q$ since $`[q]`$ for $`q\lt1`$ lies in the maximal ideal. No embedding of the value group into the reals is needed.

Take a common null vector $`u_{aj}`$ over the field, rescaled to minimum valuation zero. Define
```math
 S_l(k)=\sum_{a,j}c_{ka}u_{aj}\binom{k-l}{j},\qquad k\ge1,\quad 0\le l\lt H.
```
The binomial denotes its polynomial extension. Every entry is integral in the valuation ring. The recurrence polynomial $`\chi^H`$ annihilates this sequence in $k$ since each application of $`\chi`$ of the shift lowers the polynomial multiplier degree by one. Indeed subtract the unshifted multiplier times the zero recurrence for $`c_{ka}`$. The crucial point is that this order $d$ recurrence is monic **and has unit constant coefficient**. Both forward and backward steps express the missing entry as an integral linear combination of the other $d$ entries.

Thus the minimum valuation $`\lambda_l`$ on any $d$ consecutive positive rows is unchanged under shifting the window. Infinity means an identically zero sequence. At least one minimum is zero. Otherwise reduce the first $E$ values, where $`c_{ka}`$ is the identity. Each degree below $H$ polynomial with coefficients $`\bar u_{kj}`$ in the binomial basis vanishes at all $`k-l`$ for $`0\le l\lt H`$. The residue field contains the reals. This forces every coefficient to vanish.

For the finite minima consider the scores
```math
 s_l(k)=\lambda_l+\nu([(k-l)/k]),\qquad k\ge H .
```
If $`i\lt j`$ then $`s_i(k)-s_j(k)`$ strictly increases, since $`(k-i)/(k-j)`$ strictly decreases. Hence every minimizer on an earlier row is at most every minimizer on a later row. This permits ties and dilation coincidences across different rows.

Partition the chosen rows into $H$ consecutive blocks of length $d$. In each take the interval from the least to the greatest minimizing index anywhere in that block. The intervals are ordered with at most endpoint contact, so their total width is at most $`H-1`$. At least one interval has width zero. On that block a **single fixed shift** minimizes uniquely at every row. Somewhere in it the corresponding $`S_l(k)`$ attains $`\lambda_l`$. On this row its term in the null equation has strictly smaller valuation than every other early term, since the nonzero binomial factors are units. Later shifts $`H\le l\lt k`$ have integral coefficients and strictly greater dilation valuation than an early shift having $`\lambda=0`$. Cancellation is impossible.

This proves unit generation. Clearing denominators gives a combination of minors equal to $`[s]D`$ where the coefficient of $`[1]`$ in $D$ is nonzero at $`e^*`$. Division by $`[s]`$ and adjugates give the parent's (4), $`BM=DI`$, allowing fixed larger dilations in $B$. The nonzero coefficient stays bounded away from zero near the tuple. A finite subcover of the compact cube supplies uniform bounds. Coalescences at rates depending on $n$ remain inside this argument.

## Integer data and the derivative budget

For any fixed orders $R,P$ the factorial moments of a total $C$ give the normalized detected powers by the polynomial recursion
```math
 b_j=n^{-j}\mathbb E\binom Cj,\qquad s_j=n^{-j}\sum_i q_i^j,\qquad j b_j=\sum_{h=1}^j(-1)^{h-1}s_h b_{j-h}.
```
This follows by differentiating $`\prod_i(1+q_i t)`$. The compact parameter fit in the parent gives discrepancy $`O(n^{-P})`$ in every sum of powers of $`2q_i`$ through $R$ simultaneously. Indeed $`\lceil n^{2(P+R)+4}\rceil`$ shots per time give normalized accuracy $`n^{-P-R}`$ except with probability $`O_R(n^{-3})`$ by Chebyshev and the union over times. [Kambly et al., (14)](https://arxiv.org/pdf/1012.0750#page=4) relate factorial cumulants to powers. [Bzdak and Koch, (18)–(19)](https://arxiv.org/pdf/1312.4574v2#page=3) use local bin information. Here only aggregate powers are available. [`818ff63f4`](j20-coins-finite-damping.md) uses the same count access at known unit efficiency, where powers of the imbalance follow directly.

Write $r$ for each slow root, $`v=1/\gamma`$, $`w=rv/(1-2rv)`$. Uniformly $`r=O(n^{-1/2})`$, $`p=r/(4v)+O(r^2)`$ and $`\sum r=O(1)`$. With $`\Delta`$ the two-list difference define
```math
 U_{aj}(t)=\Delta\sum_i\eta_i^a w_i^j e^{-r_i t},\qquad Y_k(t)=\Delta\sum_i\eta_i^k(1-(1+w_i)e^{-r_i t/k})^k.
```
Fix $R$ covering all rows and $N$ positive so the sum of absolute nonleading coefficients of each $D$ weighted by the corresponding $`q^N`$ is at most half its leading coefficient in magnitude. Then fix $`P\gt N+H+3`$. Each order $m$ derivative of these slow functions costs $`O_m(n^{1-m/2})`$. To estimate the order $N$ derivative of $`Y_k`$, interpolate at $`m\gt\max(N,4(P+1))`$ nodes spaced $`s=k\lceil n^{1/4}/k\rceil`$ apart, using positive multiples of $s$ near the evaluation point, one-sided at endpoints. Their integer observation times are the nodes divided by $k$. The fast exponent is negligible there, contributing $`O(n e^{-c_R n^{1/4}})`$. Taylor interpolation in units of $s$ thus gives
```math
 \|Y_k^{(N)}\|_\infty\le O(s^{-N} n^{-P})+O(n^{1-(m+N)/4})=O(n^{-P}).
```
For $`X(S)=\max_{a,j}\sup_{[0,S]}|U_{aj}^{(N)}|`$, use the same interpolation on $`U_{aj}^{(N)}`$ at real nodes, spacing $`n^{1/4}`$, in any fixed positive fraction $`S/n`$. For fixed $`l\ge1`$, increasing $m$ beyond $l$ gives error $`O(n^{1-N/2-(m+l)/4})`$. Thus the derivative of order $`N+l`$ costs $`O(n^{-1/4}X(S)+n^{-P})`$.

Binomial expansion of $`Y_k`$ yields $`(MU)_k`$ up to a time constant and terms in $`w^l`$ with $`l\ge H`$. Divide $`X^l`$ by the monic polynomial with roots $`v_i/(1-2rv_i)`$ and multiply the remainder evaluation by $`r^l`$. Each factor of $`w^j`$ carries at least $`r^{l-j}`$, a positive power since $`j\lt H`$. Coefficients are uniformly analytic on $`|r|\le1/4`$, including coincident roots. Taylor through degree $`2P+4`$ costs at most $`O(n\max_i r_i^{2P+5})=O(n^{-P})`$ after summation. Differentiating in time introduces only bounded extra factors. Every retained positive rate power gives an extra derivative of $U$ at a shorter or identical time. The chain factors for $N$ derivatives are $`(b/k)^N`$, without any inverse powers. This proves (6).

Let $Q$ bound the dilations in $B$ and be at least one. Apply $B$ on $`[0,S/Q]`$ and differentiate. Its largest chain cost $`Q^N`$ is fixed. Absorb the smaller dilations of $D$ at the **new** interval to get $`X(S/Q)\le Cn^{-P}+Cn^{-1/4}X(S)`$. Starting at $`X(n)=O(n)`$, exactly $`4(P+2)`$ steps suffice. All intervals still have fixed positive relative length. This verifies (10) without observing derivatives.

## Return to the target

The bounded polynomial $`1-\prod_a(1-X/e_a)`$ removes the efficiency factors. For $`d'=N+j-1`$ multiply by $`t^{d'}`$ at $`t=nu`$. The leading term is $`rv^j(nur)^{d'}e^{-nur}`$ up to sign. The integrated coefficient replacement uses only $`O(\sum r_i^2)=O(n^{-1/2})`$ pointwise, since the scaled exponential is bounded. Hence (11) holds for $`F_j(u)=\Delta\sum_i r_i v_i^j e^{-nur_i}`$. I checked the endpoint transfer in the parent. Compact limits on the right half-plane are polynomials by (11) and vanish by decay. Subtracting the Taylor values at $`u_0=n^{-2/3}`$ and $u$ gives a polynomial contribution $`o(1)u`$ and remainder $`O(n^{-1/2}\ln n)`$. Moving to zero adds $`O(n^{-1/6})`$. These errors integrate to zero against $`du/u`$ through any fixed endpoint, also directly for $`d'=0`$.

For the smoothed survival test the Bernstein error $`O(y(1-y)/b)`$ integrates uniformly because $`y=e^{-unr}`$. Coefficient interpolation in $v$ is bounded for fixed degree by derivatives of the smooth cutoff on the compact interval. The sum of the subtracted endpoint constants is $`\Delta\sum_i r_i/(4v_i)=O(n^{-1/2})`$ by unit true mass. This permits passage to vanishing Wasserstein-1 without increasing the fixed shot exponent. Recovery of the parameter assignments, quantitative efficiency and priority are open here.

## Checks

Archive terms included finite damping and dilation monomial. [Python](j20-check-joint-calibration.py) checks eight integer rank examples and 664 shift systems including simultaneous ties. At $`E=H=4`$ and identical nodes the leading terms alone have rank seven, while evaluating the full rows at $`[q]\mapsto q^{20}`$ gives rank sixteen. The same full rank holds for spacing $`2^{-81}`$. [Lean](j20-check-joint-calibration.lean) checks the ratio comparison, forward minimizer order and constant block lemma at trust zero with standard axioms. Parent Python and Lean controls replayed. The valuation, analytic, statistical and approximation proofs are by hand.

```sh
python3.13 -B metrics/information-dec20b/j20-check-joint-calibration.py
p="$PWD/metrics/information-dec20b/j20-check-joint-calibration.lean"
(cd "$HOME/Workspace/math" && lake env lean --trust=0 -DwarningAsError=true "$p")
```
