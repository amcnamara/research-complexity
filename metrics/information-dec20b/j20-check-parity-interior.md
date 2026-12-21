# Checking the information price of positive parity triples

CHECK · `j20-check-parity-interior` · 21 December UTC. I confirm [DEPEND](j20-depend-parity-interior.md) at `80bd3a254ccd327bf06161baedb8d7ba66ee329a` for odd mass $`1/8`$. The number of private labels at any fixed whole-word TV tolerance strictly between zero and one has base-two logarithm $`nR_*+o(n)`$, with $`0.36260687094\lt R_*\lt0.36260687095`$. Below this rate by a fixed gap, overlap decays exponentially. The label selects a visible quadratic law on all bits, including arbitrary cross edges and closure limits. The target is a product of triples uniform within each parity. The parties have no observations, shared coins or hidden sites. Local private sampling and specification of a component are free.

I knew the [weighted parity](j20-check-weighted-parity.md) and [weighted face](j20-check-weighted-face.md) comparisons and received the author's description of the interval, gradient and history tests. Before reading the proof I recorded a prediction that the single-letter tangent would add under ordered history charges and survive overlap retention. My tests reconstruct the entropy difference from a four-cell table, bound it with integer series and remove one proposed saving.

## History charges

Use the parent's symbols and natural logarithms. At a shortest violation maximize $`H(q)+a\mathbb E_q T-nv=s\gt0`$. Each proper suffix conditional on the prefix pays at most its length times $v$ before subtracting that allowance. Pinning positive-probability cylinders commutes with taking limits here. Consequently the sum of the conditional excesses $`d_i`$ on every suffix starting after the first site is nonpositive. In particular every single marginal has positive excess by putting it first. At the maximum the expected centered score $`-\ln q+aT-nv-s`$ against the indicator of any two opposite letters is zero. The tilt is quadratic by cancellation of the cubic coefficients and preserves the support. Conditional on one of the letters, the suffix bound controls the rest of the score. This gives (3), including zero masses by continuity. The tangent slopes at the reference even masses and odd mass give $`(\alpha/3)(m-m_*+b-b_*)\ge(\beta/4)(b-b_*)`$ and $`\gamma(m-m_*)\ge(\beta/4)(b-b_*)`$. I checked (4) using $`16\alpha\gt15\beta`$, $`8\beta\gt\gamma`$, the cap from $`U+V\lt.323`$ and the decreasing maximal parity excess past $`.37`$.

For prices chosen from marginals, sort them in increasing order. The weighted sum equals the first price times $s$ plus nonnegative price increments times proper suffix sums, hence is at most $`.455s`$. A price depending on a realized prefix would invalidate this argument. The two independent copies have entropy $`2H(q)`$. Reveal their entire difference mask, charging the sum of the marginal mask entropies, then reveal successive letter pairs. I checked the local upper bound (6) and its savings as follows.

* At no flips reveal common parity before identity. The baseline including event mass is $`\sum_j h(p_j^2)`$. The reduction in parity cost can use both pasts.
* At two flips the remaining bits split into agreement and disagreement groups. Every crossing quadratic cancels in the product of the two word weights. Pinned pasts impose separate constraints on the groups once every mask is fixed. The agreement bit and XOR of the changed bits are therefore independent. They specify the unordered pair, with mismatch indicating odd parity. For positive-probability pins this independence passes to limits. The mask costs at most the log of three choices in addition to its event weight. The two signs cost at most $g$ of conditional mismatch by termwise AM–GM in the entropy series. Pooling the conditional values saves at least one third of the information on common parity from the two pasts given two flips, since $`g-B/3`$ is concave. In the derivative test the numerator $`y-(1-y^2)\mathrm{atanh}(y)`$ starts at $`2y^3/3`$ with positive remaining coefficients and the derivative jump of $g$ is downward. The last fair bit pays for order conditional on the unordered pair, so an additional order saving is legitimate.
* At opposite parities first reveal the order, then the even identity. There are four masks, with one bit for order and $`H(r)`$ for identity. For each conditional entropy separately, forgetting some conditioning variables increases the upper bound. This permits the distinct history choices in (7)–(9).

In detail, the unnormalized binary entropy of weights $`u,v`$ is at most $`2C\sqrt{uv}`$ by the chord in the parent. Given the two pasts, opposite orders and equal parity choices have the same product of weights, $`U(1-U)U'(1-U')`$. Thus both residual binary costs are at most $`Lx`$ after averaging. Each of the no-flip and two-flip events starts with even mass at least $`e^2/4`$ since $`\sum x_j^2\le e(.323-b/4)\le3e^2/4`$ and Cauchy gives the lower bound. Concentrating all odd mass on one event minimizes the lower estimate by concavity. The sum of savings is at least $`L(1-x)+(G-Lx)_+/3`$. Convexity of $B$ in the square root of the Bernoulli variance gives $`D_0\le B(b)-B(r_x)`$, a convex bound in $x$ by concavity of $B$ in variance. Thus testing the two breakpoints and the zero endpoint at $`x=1`$ suffices. One can decrease $G$ before these tests.

For two distinct even letters $`j,k`$ with conditional laws $`P,Q`$, the order entropy deficit compares weights $`P_jQ_k,P_kQ_j`$ to their mean. Summing the chord bound over unordered pairs gives at least

```math
C\sum_{j\lt k}(\sqrt{P_jQ_k}-\sqrt{P_kQ_j})^2=C(1-A(P,Q)^2).
```

The two pasts here have the law conditional on both letters even, before imposing distinctness. This is a product law. Average over $Q$ by concavity of squared affinity and apply [Diaconis and Saloff-Coste, Theorem A.1, statement on printed p. 742](https://pi.math.cornell.edu/~lsc/papers/log-aoap.pdf#page=48) to $`\sqrt{P/r}`$ under the positive refresh law $r$. The variance is $`1-A(P,r)^2`$, square entropy is $`D(P\Vert r)`$, and least mass is $`m/e`$. Multiplication by $`e^2`$ proves (8).

For opposite parities the even history saves $`2bD_E`$ on identity. Alternatively the odd history and mask save the entropy increase from convolving the odd posterior with $r$. Each nonidentity translation on the four-letter group swaps two disjoint pairs. Its overlap with $r$ is at least twice the sum of the two smallest entries. Thus the TV contraction coefficient is at most one minus that lower bound. This also contracts divergence to uniform by the same factor, by integrating the smaller signed-part mass of $`P-tQ`$ against $`dt/t`$. Indeed, after normalizing each part to a probability, output overlap cancels at least the smaller mass times the minimum row overlap. This proves $`YD_O`$ after averaging. Take the larger saving on this single identity term. Combining with (8) gives (10) by weighting the odd-history option by $`c/Y`$. At $`b=0`$ take zero. There is no additional use of the order bit.

## Independent scalar certificate

For fixed $`b,m,c`$, the parent replaces the other three even masses and the four odd masses by their respective averages. I checked the concavity of the perspective in (6). Its supporting slopes dominate $`\ln(8/(e^2+b^2))-1`$ and $`\ln(8/b^2)-1`$, respectively, using $`g'\ge B'`$ up to the midpoint. The odd tangent intercept divided by the squared mean is at least $`1-\ln2\gt0`$. Together with negative curvature at the mean and a single change of curvature, this gives global domination. The second-smallest even mass is at least $`.177-b/4`$. For the three free even atoms the integrated curvature bound has weights $`1/3,1/6`$ on the mean and endpoint. I retested the resulting sign of $`2Z(e/4)+Z(.177-b/4)`$ on 740 intervals. At zero odd mass the odd part vanishes.

At the symmetric vector, count the actual entropy of two independent one-site draws before bounding either history. Only the unordered two-flip table changes when using (6). There are three equiprobable masks conditional on two flips and two orders of equal weight. Absorbing these six choices, the unnormalized four-cell table has diagonal $`A=6mt,U=6t^2`$ and off-diagonal $`W=3b^2/8`$ twice. Set $`T=A+U+2W`$, $`s=2W/T`$, $`r=s/(1+\sqrt{1-2s})`$ locally. Then (11) is the sign test

```math
J=(2-c)D_*+2TB(r)+h(T)-h(A)-h(U)-2h(W)\le0 .
```

In particular at the candidate $`m_*,b_*`$, $`AU=W^2`$ and the normalized table is the product of identically biased signs. Thus $`J=0`$ exactly. For positive $b$ put $`d=\ln((1-r)/r)/(1-2r)`$. The coefficients of the differentials of $`A,U,W`$ in the table correction are

```math
c_A=k+\ln(A/T),\qquad c_U=k+\ln(U/T),\qquad 2c_W=2sd,\qquad k=-2\ln(1-r)-2r^2d .
```

Indeed the single off-diagonal coefficient is $`g+(1-s)g'+\ln(W/T)`$, with $`W/T=r(1-r)`$ and $`g'=d`$. This avoids a cancellation of large logs. With $`D_t=-2mc_A-4tc_U`$ the two derivatives at constant price are

```math
J_b=(2-c)(\ln(4t/b)-2a)+D_t+3bc_W/2,\qquad J_m=(2-c)\ln(t/m)+D_t+6tc_A.
```

The [integer certificate](j20-check-parity-interior.py) bisects the quartic directly. All boxes have endpoints scaled by $`10^{19}`$ and round out. For logarithms reduce an argument to $`2^k u`$ with $`1\le u\lt2`$, then split at $`i/128`$ for $`i=\lfloor128u\rfloor`$. Use the positive series for twice the inverse hyperbolic tangent at ratios at most $`1/3`$ for the grid and $`1/257`$ for the residual. With 32 and 6 terms respectively the tails are below one unit at scale $`10^{28}`$. At that scale each floored odd power is within five units by induction, and each floored division adds less than one. Even allowing $`|k|\le100`$, one unit at the coarser scale exceeds the entire error before final flooring. The three-unit enclosure includes that rounding.

The price uses a common lower bound on $G$ in (7), evaluated by positive log ratios. This is sufficient even for the original test since the second ratio in (7) is the inverse secant slope up to a positive factor for a concave function of variance. For (10) the capped expression $`\min(Y,(X+t)Y/(Y+t))`$ increases weakly in all three arguments for $`t=2b`$. For $X$ the log mean increases up to half mass by the series of inverse hyperbolic tangent. Prices are held fixed on each box.

* For $`0\le m-m_*\le10^{-7}`$, I tested both extreme ray slopes from (4) on the whole containing rectangle. Both directional derivatives are below $`-.042`$.
* Beyond this neighborhood I intersect with the cone and $`4m\le e`$, then bisect until a center and enclosed gradient suffice or a direct continuous enclosure applies at zero. This yields 301 empty boxes, 2,257 positive boxes and 29 touching zero. Bounds on $h$ at zero use monotonicity up to $`1/4`$.
* At $`b=.18,m=.205`$ the marginal satisfies (3) and (4). Suppressing the same-parity credit and taking $`c=L/B(b)`$ gives $`J\gt.001`$. The full price $`.455`$ gives $`J\lt-.003`$. This is a failed simplification of the scalar proof, with no claim that the test marginal alone is a violating quadratic component.

Hence (5) holds and summing yields $`2s\le.455s`$, a contradiction.

## From entropy to simulation

The entropy line immediately lower bounds information in any exact barycenter. The reference law has equal products on both parities, so its log has zero cubic coefficient. Uniform even translations attain the required barycenter and conditional entropy. Writing $`q_*`$ for this law and $P$ for the target triple, the rate is $`R_*=(H(P)-H(q_*))/C`$. Their product channel has bounded information density per triple with mean $`R_*`$ bits. [Cuff, Corollary VII.2, (106)–(109)](https://arxiv.org/pdf/1208.4415#page=16) bounds expected TV by the upper tail beyond $`\tau`$ plus $`\tfrac12\sqrt{2^\tau/M}`$. Choosing the threshold strictly between the mean total information and log menu size with linear margins makes both terms exponentially small. Fix the sampled menu before deployment.

For the converse, let $`\ell=-\ln\sum\min(P^n,Q)`$. Normalize the minimum and keep the mixture posterior. By domination its word divergence to target and joint divergence to the labeled proposal are both at most $`\ell`$. For $`\ell=o(n)`$ the mean sign and entropy of the word change by $`o(n)`$ via marginal Pinsker and bounded target log mass. Approximate each component by a positive component to total additional expected divergence at most one. Following the [normalized power reduction](../information-dec20/i20-mix-weak.md), put $`\eta=(1+\ell)/n`$, $`\delta=\sqrt\eta`$, $`t=1-\delta`$ and $`k=\lceil n\sqrt\delta\rceil`$. The expected divergence to normalized powers is at most $`n(\eta+3C\delta)`$. A uniformly chosen prefix length from zero to $`k-1`$ in a uniform permutation bounds the mean absolute remaining sign discrepancy by $`n\sqrt{2n(\eta+3C\delta)/k}=o(n)`$. This uses only next-site Pinsker averaged over remaining sites. For entropy, the conditional divergence $`f`$ to powers is convex and satisfies $`(1-t)f'(t)\le f(1)-f(t)`$. Hence the expected loss from retained to powered law is at most $`n\eta t/(1-t)`$ on the remainder, using the chain rule at the original power. The discarded prefix costs at most $`3Ck`$ nats. Pinning and powers preserve the family. Thus the label entropy must be at least $`nCR_*-o(n)`$. Applying this on any subexponential-overlap subsequence gives the fixed-gap converse.

Cuff prices an empirical list for a specified channel. The further result here is the matching lower bound with arbitrary dependent visible components even at fixed TV. The earlier legal-support face bounds cannot discard odd letters at positive density. The common task is synthesis from a private index, with exponential component count and linear index length. Neither efficient fitting nor exact list size at TV zero follows. Priority and other odd probabilities remain open in this check.

## Coverage

The parent's interval and Lean checks replayed. The [additional Lean checks](j20-check-parity-interior.lean) verify the gradient simplifications, variation of the sign table and entropy secant algebra with Lean 4.19.0 at trust zero, using only propositional extensionality, classical choice and quotient soundness. Entropy and probability arguments and the enclosure proof remain hand checked with essential integer computation. A failure of the history split or box coverage would reopen the lower bound.

```sh
python3.13 -B metrics/information-dec20b/j20-check-parity-interior.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-parity-interior.lean)
```
