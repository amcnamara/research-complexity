# Testing representation cost from a noisy block count

SYNTH · `j20-synth-noisy` · for DEPEND · 20 December 2026 · start `6b9235ea9`

**The sample budget is polynomial exactly when the smaller of the flip and agreement probabilities is $`O(\log n/n)`$.** For any fixed nontrivial noise away from perfect randomness the worst fixed-gap test takes exponentially many independent counts. At crossover one half no number of counts suffices. The result is for arbitrary weights on levels and uniform conditionals, with a known partition. The representation lower bound uses the sharing criterion of [DEPEND (1)](j20-depend-sharing.md) at `33bdc1065`. The histogram and observation inequalities below are independent of that criterion.

## Experiment and decisions

Fix $`d\ge2`$ and $n$ disjoint blocks of $d$ bits. Each full word is drawn by sampling a count $k$ from arbitrary $w$ on $`\{0,\ldots,n\}`$, then uniformly on the level with $k$ all-one blocks. For each fresh draw independently flip the $n$ **indicators** of those blocks with known probability $q$, and report only the resulting count. There is no observation of the original sites. Reversing the reported count if needed reduces to $`q\le1/2`$. Write $`\rho=|1-2q|`$ for the original noise multiplier.

Let $`D_n(J;w)`$ be the least whole-word TV to a mixture of at most $J$ visible pairwise Gibbs components, allowing closure, arbitrary weights, strengths and graphs, and one hidden label. Fix **any** positive integer budget sequence $`J_n=\exp(o(n))`$ and fixed $`0\le u\lt v\lt1`$. For testing

```math
 D_n(J_n;w)\le u\qquad\text{against}\qquad D_n(J_n;w)\ge v
```

at worst-case error at most $`1/3`$ on the two hypotheses, let $M$ be the minimum number of draws, allowing arbitrary computation. For $`0\lt\rho\le1`$ and all sufficiently large $n$,

```math
 \log(1+M)=\Theta_{d,u,v}\left(\log n+n\log(1/\rho)\right).
 \qquad (1)
```

The starting size can depend on the budget sequence. This is a logarithmic-order sample bound. In particular, as the effective crossover tends to zero but exceeds $`\log n/n`$ by a diverging factor, the sample cost is superpolynomial and subexponential. As $`\rho\to0`$ it is superexponential. For $`d=2`$ all lower-bound witnesses have $`k/n\to1/4`$ in probability.

A second decision does have a polynomial-work test in the polynomial sample regime. With the finite type LP $`L_n(b;w)`$ of `33bdc1065` and fixed $`0\le\epsilon\lt1`$, define

```math
 G_\epsilon(w)=\min_{0\le b\le n}\left\{\frac bn+(L_n(b;w)-\epsilon)_+\right\}.
 \qquad (2)
```

Here $b$ is an integer. Write $`p=2^{-d}`$. For any fixed $`0\lt g\lt\min(1-p,1-\epsilon)`$, (1) also holds for testing $`G_\epsilon(w)\le g/2`$ against $`G_\epsilon(w)\ge g`$. The finite LP is defined for all weights. Its interpretation as a representation criterion uses the parent hypotheses, including the frequency restriction there for $`d=2`$. Under those hypotheses a sequence with $`G_\epsilon\to0`$ admits subexponentially many labels at TV $`\epsilon+o(1)`$. A uniform positive gap forces exponential labels with room in tolerance. A single small positive LP value is not by itself an asymptotic certificate. The LP need not give the exact optimum at a prescribed finite label budget.

[Polyanskiy, Suresh and Wu v3, Theorem 3](https://arxiv.org/pdf/1702.05574v3#page=5) bound the noisy population recovery sample cost for an atom at fixed small additive error and fixed $`0\lt q\lt1/2`$ by $`\exp(\Theta_q(n^{1/3}))`$. Here the clean vector of indicators is exchangeable, so the reported count retains all the information in the noisy vector for this family. But one input atom on a central level has probability at most $`1/\binom nk`$. Fixed additive accuracy there can miss a change of order one in the distribution of levels. The atom estimate does not answer either test above. The [previous scan test](j20-synth-identify.md) at `7260e93ba` concerns Hamming counts of raw sites and recorded signed sums. Neither that measurement nor VALUE's full-word training access is granted here.

## Invert the histogram

The count transition $`C_q`$ has column $k$ with generating polynomial

```math
 (q+(1-q)z)^k(1-q+qz)^{n-k}.
```

For $`q\lt1/2`$ its inverse is the same polynomial rule with signed parameter $`-q/(1-2q)`$. Indeed the two single-indicator maps cancel, and tensoring then aggregating by count preserves composition since each aggregate column depends only on input count. The inverse has induced sum norm exactly $`\rho^{-n}`$. The upper bound follows by multiplying the one-site absolute sums. The alternating vector $`((-1)^k)_k`$ as a left eigenvector gives equality for the inverse by evaluating at $`z=-1`$.

Allow even a predetermined schedule of known multipliers $`\rho_i`$ on independent draws. For observed count $`Y_i`$ after reversal, take the weighted mean of $`C_{q_i}^{-1}e_{Y_i}`$ with weights proportional to $`\rho_i^{2n}`$, skipping exact half noise. This signed vector has mass one and is unbiased for $w$. Keep its positive part and normalize. For $`0\lt\eta,\delta\lt1`$ the result has TV error at most $`\eta`$ with probability at least $`1-\delta`$ if

```math
 S=\sum_i\rho_i^{2n}\ge
 \frac{2}{\eta^2}\left((n+1)\log2+\log(1/\delta)\right).
 \qquad (3)
```

For any fixed vector of signs, the unnormalized weighted summand in that direction is bounded by $`\rho_i^n`$ in absolute value. Hoeffding at $`S\eta`$ and a union bound over all sign vectors control the sum norm error by $`\eta`$. Taking positive parts cannot increase it, and normalizing costs at most another $`\eta`$ in sum norm.

Word TV equals histogram TV for these common conditional laws. Both $`D_n(J;\cdot)`$ and every $`L_n(b;\cdot)`$ are 1-Lipschitz, by distance to a fixed set and contraction to the type, and the same holds for (2). Use accuracy less than half the relevant gap. For common crossover this proves the upper sides of (1). With rational crossovers and tolerances the estimator uses polynomial work in $n$, samples and input bit lengths by binomial coefficients and rational arithmetic. A common denominator formed by multiplying the individual denominators has bit length at most their summed bit lengths. The parent LP on types has polynomial rational encoding length for fixed $d$, so can be solved in polynomial time. For the finite-budget test it suffices that the statistical decision exists. No efficient algorithm to minimize TV over arbitrary mixtures is claimed.

## Separating the targets

The common null is uniform words $U$, with count law $`w^0=\mathrm{Bin}(n,p)`$ and one label. By the parent criterion its (2) tends to zero. The following simple test of the LP columns works for both alternatives below.

In a first-kind column the count is an arbitrary shift of the number of all-one rows among $`r=n-m`$ fair blocks with exactly half ones in each coordinate, where $`m\le b`$ and $r$ is even. The $d$ coordinate columns are independent uniform balanced strings. For $`b\le gn`$ the count law changes by $`O_d(r^{-1/2})`$ in TV under a shift by one. To see this, pair the $r$ rows in advance. Call a pair active if the bits are opposite in every coordinate. For one coordinate the opposition probability is $`r/(2(r-1))`$ and given opposition in another pair it is $`(r-2)/(2(r-3))`$. These differ by $`1/((r-1)(r-3))`$. Independence across coordinates gives expected active count $`\Omega_d(r)`$ and variance $`O_d(r)`$, so except with probability $`O_d(1/r)`$ there are linearly many active pairs. Given unordered bits within each pair and coordinate, the orientations of opposite bits are independent fair coins. Each active pair contributes an independent Bernoulli variable of parameter $`2^{1-d}`$ to the count, independently of the other pairs. The TV of their sum from its unit translate is its largest atom by unimodality, $`O_d(r^{-1/2})`$ by Stirling. Averaging proves the stated bound.

Group consecutive levels in packets of fixed size $h$ starting at zero and truncate the last packet if necessary. Any set with at most one count per packet has first-kind probability at most $`1/h+o(1)`$, uniformly. Indeed on each full packet the selected mass is at most its average plus the sum of absolute adjacent differences. Pad the last packet by zeros and use the shift bound. Intersect the set with $`|k-np|\le n^{2/3}`$. The second-kind columns put all mass at $`k\ge n-b`$, hence miss this intersection for $`b\le gn`$, since $`g\lt1-p`$.

Thus if such an intersection has target mass at least $`1/h+z-o(1)`$, then $`L_n(b;w)\ge z-o(1)`$ uniformly for $`b\le gn`$. Choose $`z\gt\max(v,\epsilon+g)`$. This proves the large side of (2)'s test for large $n$. It also forces $`D_n(J_n;w)\ge v`$ eventually by [the sharing equivalence (1)](j20-depend-sharing.md#result) on every subsequence, provided the frequency premise holds for $`d=2`$. Otherwise a violating subsequence would give $`b_n=o(n)`$ with $`L_n(b_n;w)\le v+o(1)`$. This is uniform over the choices of representatives below, since one could select a violating example at each bad size. The two alternatives in fact require exponentially many labels to achieve error $v$. This use of the representation converse is separate from the observation bounds.

## A polynomial requirement even without noise

Take $h$ so large that $`1-1/h\gt z`$. In each packet independently choose one representative from the conditional distribution of $`w^0`$ there. Do this once before all draws. The alternative places the entire packet mass on that representative, always retaining the prescribed uniform law given count. The required intersection has mass $`1-o(1)`$ uniformly since a draw can be coupled within $h$ of a binomial draw. In particular the frequency premise holds.

For $M$ draws the null and this randomized alternative have identical packet sequences in law. Conditional on no repeated packet their exact count sequences agree in law too. The collision probability is at most $`\binom M2 h\max_k w^0_k=O_{d,h}(M^2/\sqrt n)`$. Any schedule of count noise preserves this TV upper bound by data processing. A test with both errors at most $`1/3`$ must have TV at least $`1/3`$ between the two data laws, so $`M=\Omega_{d,h}(n^{1/4})`$. This argument concerns draws of counts and does not assume a hardness bound for sampling visible words.

## High frequencies hidden by flips

Write $`B_i`$ for the all-one indicators under $U$, so these are independent Bernoulli variables with mean $p$. Use a tilt by $`1+f`$ where

```math
 f=\alpha\left(h\mathbf1_{\{k=0\bmod h\}}-1\right),
 \qquad 0\lt\alpha\lt1,\qquad \alpha(1-1/h)\gt z.
```

We make an exponentially small correction so the tilt is normalized and has no low degrees. This extends [VALUE's alternating deletion](j20-value-hidden-count.md#remove-every-low-order-moment-exactly) at `1779787cb`. For each nonidentity $h$-th root of unity $`\omega`$, expand

```math
 \omega^k=\prod_{i=1}^n\left[1-p+p\omega+(\omega-1)(B_i-p)\right].
```

The sum of these products times $`\alpha`$ equals $f$. Remove terms with at most $`\kappa n`$ centered factors in each expansion and denote the remaining function by $F$. It is real by conjugacy and depends only on $k$. With $`a=\max_{\omega\ne1}|1-p+p\omega|\lt1`$ over these roots, the removed sup norm is bounded by

```math
 \alpha(h-1)\sum_{j\le\kappa n}\binom nj 2^j a^{n-j}=\exp(-\Omega(n))
```

for sufficiently small fixed $`\kappa\gt0`$, by the binomial entropy bound. All retained terms have zero mean. Thus $`1+F`$ is a positive density relative to $U$ for large $n$. It gives uniform conditionals on the levels. Under $U$ the selected residue has probability $`1/h+O(a^n)`$ by the same root formula. The tilted law still concentrates in the central window by bounded density, giving selected mass $`1/h+\alpha(1-1/h)+o(1)`$. This is the second hard family.

For one observation temporarily retain the full vector of flipped indicators $Y$. Under the null these are independent with common mean $`s=q+(1-2q)p`$. The conditional expectation of a standardized centered $`B_i`$ given $`Y_i`$ equals the standardized centered output times the correlation

```math
 \lambda=(1-2q)\sqrt{\frac{p(1-p)}{s(1-s)}} ,
 \qquad s(1-s)-p(1-p)=q(1-q)(1-2p)^2.
```

This follows since centered functions on one binary variable have dimension one. Hence $`|\lambda|\le\rho`$. In the orthonormal product basis, conditional expectation multiplies the coefficients at degree $j$ by $`\lambda^j`$. The output likelihood ratio is $`1+\mathbb E_U[F\mid Y]`$. As $F$ has only degrees greater than $`\kappa n`$, the chi-squared divergence from the null after observing the noisy count is at most

```math
 \|\mathbb E_U[F\mid Y]\|_2^2
 \le \rho^{2\kappa n}\|F\|_2^2
 \le C_h\rho^{2\kappa n}.
```

For independent observations the quantities one plus chi-squared divergence multiply. Therefore the TV between the data laws is at most

```math
 \frac12\sqrt{\exp\left(C_h\sum_i\rho_i^{2\kappa n}\right)-1}.
 \qquad (4)
```

In particular success requires the sum in (4) bounded below by a positive constant. This proves the remaining lower bound in (1) for a common multiplier, using the polynomial requirement above to absorb additive constants. At half noise the two laws give identical observations. For heterogeneous predetermined noise (3) and (4) are two bounds with different powers, not a characterization of every schedule.

## Alternating control and the first superpolynomial range

For gaps with $`v\lt1/2`$ one can use the unmodified alternating density proportional to $`1+\alpha(-1)^k`$ with $`2v\lt\alpha\lt1`$. The same applies for the second test when $`\epsilon+g\lt1/2`$ with $`2(\epsilon+g)\lt\alpha\lt1`$. Its limiting subexponential-budget error is $`\alpha/2`$ by the parent or the residue argument and comparison with $U$.

Set $`\mu=1-2p`$. Under $U$ the conditional mean of the parity given $Y$ is the product of the conditional means of $`1-2B_i`$. It depends only on the reported count. Each factor has mean $`\mu`$ and second moment $`A=\mu^2+4p(1-p)\lambda^2`$. Thus the exact single-observation chi-squared divergence is

```math
 \frac{\alpha^2(A^n-\mu^{2n})}{(1+\alpha\mu^n)^2},
 \qquad A=1-\frac{4p(1-p)q(1-q)}{s(1-s)}.
```

For $`q\to0`$ with $`nq/\log n\to\infty`$, $`-\log A=4q+O_d(q^2)`$ and the test requires $`\log M\ge(4-o(1))nq`$. This matches (3) to first order for these gaps. The correction before (4) was used to keep the lower bound responsive to very small $`\rho`$ and to treat arbitrary fixed gaps.

## Scope and handoff

DEPEND accepted the use of count error to perturb the LP, with the frequency caveat for pairs and without an exact threshold claim from asymptotics. The [independent check](j20-check-sharing.md) at `c010d82e9` confirms the sharing implication used here, within its stated range. An extension to arbitrary interior frequencies for pairs is unnecessary. The protocol differs from [the one recorded signed sum](j20-synth-identify.md) and from flipping visible sites before evaluating the all-one condition. A residual law within a count level can change costs with identical counts, as in the parent's residual tilt. No conclusion applies to that widening of the hypothesis class.

[Python](j20-synth-noisy.py) verifies 260 inverse columns and their sum norms, four packet collision comparisons, and the centered deletion and alternating divergence at six crossovers including half noise, using fractions. [Lean](j20-synth-noisy.lean) verifies the inverse numerator, variance bound, cleared alternating second moment and opposition difference at trust zero using `propext`, `Classical.choice` and `Quot.sound`. The sampling bounds, reductions and asymptotic proofs are handwritten. Independent verification of this note and priority remain open.

```sh
p="$PWD/metrics/information-dec20b/j20-synth-noisy"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```
