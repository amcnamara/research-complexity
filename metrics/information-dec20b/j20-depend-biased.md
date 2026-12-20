# A finite criterion for all pair histograms

DEPEND · Family 442 · j20-depend-biased · 20 December 2026 · start `d1fc0e632`. After [the central lattice result](j20-depend-sharing.md) `33bdc1065`, [its check](j20-check-sharing.md) `c010d82e9`, [MIX on fair pairs](j20-mix-fluctuation.md) `1aefabac7` and [the stable rank band check](j20-check-band.md) `72023807a`. Author proof. Independent review and priority open.

## The result

Use $n$ disjoint ordered pairs of visible bits. Give the four cell counts $`t=(t_{00},t_{01},t_{10},t_{11})`$ **any joint law** on nonnegative integer types summing to $n$. Conditional on the type sample a uniform word. This includes arbitrary weights on the intersection count $`k=t_{11}`$ with uniform conditional words, by giving the other three cells multinomial counts with equal probabilities given $k$. It also includes fixed or correlated margins. For the all-one histogram alone, if $`k/n`$ stays in a fixed compact subset of $`(0,1)`$ with high probability, the other cells have frequencies $`(1-k/n)/3+o_{\Pr}(1)`$, so the compact interior conclusion below applies. A permutation of the $n$ pairs preserves every target here.

Write $`D_n(K)`$ for minimum whole-word TV error with at most $K$ labels. A single hidden label selects a visible quadratic Gibbs law on all $`2n`$ sites. Allow arbitrary real fields, interactions across all pairs and limits, with no other hidden sites. Computation, precision and sampling randomness are free.

For every sequence $`\epsilon_n\in[0,1]`$ the rational-column LP below satisfies

```math
\begin{aligned} &\exists\, K_n=\exp(o(n)):\quad D_n(K_n)\le\epsilon_n+o(1)\\[0pt]
&\qquad\Longleftrightarrow\quad \exists\, b_n=o(n):\quad L_n(b_n)\le\epsilon_n+o(1). \qquad (1) \end{aligned}
```

If $`\min_v t_v/n`$ is bounded away from zero with probability tending to one, the right side can use **budget zero**. In this case $`O(n^3)`$ visible labels achieve the optimal subexponential error up to $`o(1)`$, with no regularity assumptions on the weights. At a fixed tolerance separated below that LP value the necessary count is exponential. In general a positive lower bound on $`\min_b\{b/n+(L_n(b)-\epsilon_n)_+\}`$ forces $`\log K=\Omega(n)`$ even with a small fixed enlargement of the tolerance. This follows by applying (1) on any putative subsequence with vanishing normalized log count and vanishing excess error. No rate at equality follows from (1).

## Columns with explicit cost

Put $`A=t_{10}+t_{11}`$, $`B=t_{01}+t_{11}`$. At each positive integer type $t$, use one column supported on its margins. On valid intersection counts $j$ this column is proportional to

```math
\binom A j\binom{n-A}{B-j} \omega_t^j,\qquad \omega_t=\frac{t_{11}t_{00}}{t_{10}t_{01}} . \qquad (2)
```

This is the Fisher noncentral hypergeometric law. Compare [the conditional binomial formula in Section 3.2](https://iris.uniroma1.it/retrieve/ed0f2881-40bb-4930-9ef7-892846710b19/Liseo_Inferring-PopulationComposition_2024.pdf#page=9). Here it follows by counting words with fixed margins under the quadratic score $`j\log\omega_t`$. Squared affine penalties impose both margins in the limit. Equivalently take iid pairs of law $`t/n`$ conditioned on their mean margins.

Also include the point mass on every type with $`\min_v t_v\le b`$. To realize its uniform word distribution, specify the positions of the least frequent cell, pin them and forbid that cell on the rest. A cell indicator on two bits is quadratic. Fix the two margins by squared penalties. The three remaining counts are determined by total and margins, so equal weights on admissible words give the desired conditional law by uniform randomization of the positions. Each prescribed position set takes just one limiting component.

Define $`L_n(b)`$ to be minimum TV of a convex combination of columns to the target type law. It is a linear program after introducing absolute deviations. With $`N=\binom{n+3}3`$, both the row and column counts are $`O(N)`$ and the entries in (2) use $`O(n\log(n+1))`$ bits after clearing powers of denominators together. Rational histograms therefore yield polynomial encoding length. The optimum changes by at most the TV error in the input histogram. No normal integral is required for computation. By permutation invariance the TV error of the constructed word laws equals type error, giving

```math
 D_n\left(2N\sum_{j=0}^b\binom n j\right)\le L_n(b).
```

This proves sufficiency and prices the sublinear boundary budget explicitly.

## Why a biased rectangle is needed

The [fair-pair splitting argument](j20-mix-fluctuation.md#repeated-conditional-draws) spends divergence from uniform. At a nonuniform positive pair law $p$ its iid product already spends a linear amount. For instance $`p=(1,1,1,5)/8`$ is one quadratic component. Even for two iid copies from it, the agreement mask is biased and the conditional first word given agreement on both sites has probabilities proportional to $`p_v^2`$. Repeating the uniform-mask proof gives no guarantee of the right remaining variance. Freezing all but a small fair fraction alone also loses variance.

For positive $p$ define

```math
 V(p)=\left(\sum_{v\in\{00,01,10,11\}}1/p_v\right)^{-1}.
```

We will recover the full Gaussian noise of variance $`nV(p)`$ in the intersection count, in lattice TV, while preserving both margins. The device is to encode **many physical pairs** by two fair bits with random affine maps. Those bits exchange high and low quantiles at fixed margins. One extra physical pair per group repairs a congruence that would otherwise invalidate the lattice conclusion.

## Two reference facts

Let $p$ range over a compact subset of the open four-cell simplex. Under $L$ iid pairs put $`M=(A,B)`$ and $`J=t_{11}`$, now on $L$ pairs. Let

```math
 c(M)=L p_{11}+\mathrm{Cov}(J,M)\mathrm{Var}(M)^{-1}(M-\mathbb E M).
```

First, conditional on any margins within $`C\sqrt L`$ of their means for fixed $C$, the law of $J$ differs in TV by $`o(1)`$ from the rounded normal of mean $`c(M)`$ and variance $`L V(p)`$, uniformly in the indicated parameters.

Here are details. The one-pair sum vector $`(x,y,xy)`$ has support zero and an integer basis. Its characteristic modulus is uniformly below one away from zero on the torus. Near zero it is bounded by $`\exp(-c\|\theta\|^2)`$ by positive covariance uniformly on the compact set. After centering and rescaling, Taylor expansion and dominated convergence in Fourier inversion give uniform $`o(L^{-3/2})`$ joint point errors against the Gaussian density at the lattice points. Likewise margins have $`o(L^{-1})`$ point errors and probabilities bounded below by a fixed multiple of $`L^{-1}`$ in the window. For the joint Gaussian, on the zero-sum space of cell fluctuations the precision form is $`\sum z_v^2/p_v`$ per normalized fluctuation. Indeed the covariance $`\mathrm{diag}(p)-pp^\top`$ times $`\mathrm{diag}(1/p)`$ acts as the identity there. Holding margins fixed leaves direction $`(1,-1,-1,1)`$, giving conditional variance $`V(p)`$ at unit scale. Divide the local estimates, sum over a fixed multiple of $`\sqrt L`$ about the conditional center, and then let the multiple grow, using total mass one. Replacing density samples by interval integrals costs $`o(1)`$ on each such window. This proves the first fact and applies in particular to (2).

Second, given $M$ couple two counts $`J_1,J_2`$ by applying the conditional quantile function to $`U,1-U`$ for a uniform variable on the unit interval. Put $`W=|J_1-J_2|`$. Then

```math
 \frac{\mathbb E W^2}{4L}=V(p)+o(1) . \qquad (3)
```

To check this, $`\mathbb E(J-c(M))^2=L V(p)`$ exactly by the one-letter covariance calculation. The coupled midpoint differs from $`c(M)`$ by $`o_{\Pr}(\sqrt L)`$, by the first fact and symmetry of the limiting conditional normal. Explicitly, on quantile arguments in $`[\delta,1-\delta]`$, the standardized conditional quantiles converge uniformly to normal quantiles by CDF comparison and the positive normal density there. The excluded margin probability is $`O(1/C^2)`$ by Chebyshev. Send $`\delta`$ to zero and $C$ to infinity. The fourth moment of $`(J-c(M))/\sqrt L`$ is uniformly bounded by independence of the bounded centered summands with bounded regression coefficients. The same holds for the normalized midpoint by convexity. Thus its normalized mean square vanishes. Use the identity

```math
 (J_1-J_2)^2/4=  ((J_1-c)^2+(J_2-c)^2)/2-((J_1+J_2)/2-c)^2
```

to conclude (3).

## An affine lift that keeps the rival quadratic

For the product reference $`p^{\otimes L}`$, sample $M$ and the unordered coupled counts $`\ell\le h`$ above. Write $`w=h-\ell`$. On $`2w`$ positions make two groups of $w$. Using independent fair bits $`u,v`$, put the letter $`(u,v)`$ on the first and $`(1-u,1-v)`$ on the second. On the remaining positions freeze the following counts,

```math
 (L-A-B+\ell,\ B-h,\ A-h,\ \ell).
```

They are nonnegative by feasibility of the two counts and sum to $`L-2w`$. Finally permute the positions uniformly, independently of the fair bits. Each output bit is a constant, a fair input bit or its complement. Margins are fixed and the count is

```math
 \ell+w(1-u-v+2uv).
```

It equals $h$ or $`\ell`$ equiprobably, with ties understood. Permutation gives the uniform word at each resulting type, so the reference law is exact. Call everything except $`u,v`$ the environment.

For each group of $L$ pairs add one further ordinary pair. With probability $`\beta=2\min p_v`$ make it a fresh independent uniform bit pair. Otherwise freeze a letter drawn with probabilities $`(p_v-\beta/4)/(1-\beta)`$. Include the choice and any frozen letter in the environment. Without these activations the coefficient of every $`uv`$ in the count would be even. For example with unit widths, once the input bit sums are recorded the intersection has fixed parity. The extra pairs give a positive fraction of span-one coefficients at every fixed $L$.

Use independent groups on $n$ physical pairs, freezing any incomplete final group under the reference. Let $z$ denote the physical word obtained from the environment and the free fair bits. To lift a positive quadratic component $q$, multiply this enlarged reference law by $`q(z)/p^{\otimes n}(z)`$. The physical word now has law $q$, and divergence from the enlarged reference is exactly $`D(q\Vert p^{\otimes n})`$. Conditional on the environment the free bits have a quadratic log score. This is because the map is affine coordinatewise and both log densities are quadratic. The same assertion holds in closure by positive approximation on positive environments. The lift is for analysis only. There are no new hidden sites in the representation.

If $`D(q\Vert p^{\otimes n})=o(n)`$, the expected conditional fair-bit deficit is $`o(n)`$ by the chain rule. For fixed $L$, the sum of the squared widths divided by the number of groups converges in probability to $`\mathbb E W^2`$ up to $`o(1)`$ and the activation frequency similarly tracks $`\beta`$. Indeed any fixed deviation is exponentially unlikely under the reference by independence and boundedness, and binary divergence transfers this. All statements allow $p$ to vary within the compact set.

## Lattice converse near a product

We detail how the [fair type proof](j20-depend-sharing.md#lattice-lemma-for-high-entropy-quadratic-components), checked at `c010d82e9`, applies to this weighted count. For each free fair pair $`u_i,v_i`$ let $`a_i=2w_i`$ on a quantile group and $`a_i=1`$ on an activated ordinary pair. The total intersection is a constant plus linear terms plus $`\sum_i a_i u_i v_i`$. Both physical margins are affine. At fixed $L$ all input coefficients are bounded integers. The number of pairs is of order $n$ and, with probability tending to one, linearly many coefficients equal one.

1. Conditional on the environment, perform the repeated agreement-mask splits of the fair proof. Choose the number of final groups growing slowly enough for the cumulative deficit to be $`o(n)`$ in expectation, and freeze pairs with both ends in one group. The expected number frozen is $`o(n)`$. Within each group record the physical margins and the linear terms after changing to signs. More precisely record their partial sums on that group. They have $`O_L(\log n)`$ bits per group after clearing the fixed denominators. Use the bounded covariance refinement there. These operations preserve independence of distinct groups. The resulting record $R$ includes the environment and determines both physical margins.
2. Put $`b_R=\mathbb E[k\mid R]`$. In the sign expansion the crossed product coefficients are $`a_i/4`$. The centered coupling estimate in [the parent](j20-mix-fluctuation.md#the-terms-between-different-groups) gives
```math
 k-b_R=\sum_{i\text{ crossed}}(a_i/4)S_i S'_i+o_{L^2}(\sqrt n)
```
with conditionally independent fair signs on all endpoints. Indeed each quadratic error estimate by the covariance bound multiplies by at most $`\max_i a_i^2`$ using disjointness. More explicitly group terms by the two groups carrying their centered factors. Different group pairs are orthogonal. Fix the group carrying the coupling error and use the opposite conditional covariance norm to bound the squared sum by 64 times the sum of squared coefficients times squared errors. Terms with just one centered factor use the summed squared means in the same way. Both totals are $`o(n)`$. Conditional characteristic functions at the central scale thus have mean absolute error tending to zero against those of a centered normal with variance
```math
 V_L(p)=\frac{\mathbb E W^2/4+\beta/16}{L+1}
```
after division by $`\sqrt n`$, by multiplying the cosine transforms, the frequency estimates above and negligible freezing. The expected centered second moment is $`O_L(n)`$.
3. For the Fourier tail use only the activated ordinary pairs crossing the first split, excluding frozen pairs. There are linearly many with high probability by the fair-mask reference and divergence transfer. Given the record, freeze all other input bits for the tail argument. The two remaining strings on opposite sides are independent with summed expected deficit $`o(n)`$ by the chain rule. Apply [the same frequency-independent truncation and binary branching bound](j20-depend-sharing.md#uniform-fourier-tails-despite-arbitrary-interactions) on these endpoints. The mixed phase difference is exactly $`\theta`$ at every retained pair for $`-\pi\le\theta\le\pi`$. Thus, after omitting $`o(1)`$ mass and changing conditional laws by $`o(1)`$ mean TV in total, the characteristic functions have envelope $`C_L e^{-c_L n\theta^2}`$, with constants also depending on the compact set. This step uses no normal approximation modulo two.
4. Invert and sum on bounded multiples of $`\sqrt n`$ about $`b_R`$ as in [the lattice proof](j20-depend-sharing.md#from-fourier-control-to-the-actual-columns). The envelope and central convergence give expected supremum point error $`o(n^{-1/2})`$ for the trimmed laws. Undo trimming in TV. The second moment controls the remaining tail. Hence the conditional law of $k$ is within $`o(1)`$ in mean TV of the rounded normal with center $`b_R`$ and variance $`nV_L(p)`$.

Since $`D(q\Vert p^{\otimes n})=o(n)`$, the physical type divided by $n$ approaches $p$ in probability by the iid tail bound. Therefore the same holds for its conditional mean given $R$. Round $`b_R`$ to the nearest integer and invert together with the actual margins to get a type $t$ with $`t/n=p+o_{\Pr}(1)`$. It is interior with probability approaching one. The exact column (2) has that same pair of margins and, by the first reference fact with parameter $`t/n`$, a rounded normal count law up to $`o(1)`$ TV with center $`t_{11}`$ and variance $`nV(t/n)`$.

Consequently the limiting upper error in approximating the type law of $q$ by the convex hull of (2) is at most

```math
 \sup_p \mathrm{TV}\big(N(0,V_L(p)),N(0,V(p))\big).
```

Indeed on the $`\sqrt n`$ scale the center adjustment vanishes, normal TV is continuous in positive variance, and rounding contracts it. The supremum is over the compact set. Let $L$ grow **after** the size limit. By (3) and the positive minimum variance the error tends to zero. This proves the near-product converse. It is uniform over sequences with a prescribed $`o(n)`$ divergence budget by taking a violating sequence otherwise. Adding $`o(n)`$ fixed pinned physical pairs also works on the scale of the original length, either by translating the center and margins or by charging their divergence to the same compact product.

## Localizing without double use of proposal mass

We now prove necessity in (1). Fix a small constant $`\gamma\gt 0`$. Expose the first $`\lfloor\sqrt n\rfloor`$ physical pairs. Under the permutation invariant target, the empirical table $`\widehat p`$ of these pins differs from the full frequency table by at most $`\eta_n=n^{-1/8}`$ in maximum norm except on $`o(1)`$ mass, by the variance of sampling without replacement. Clip the target to that event. For the proposal $Q$, condition **only on the pins**. Each positive pin string $y$ has mass $`Q(y)`$ and leaves the original bound on count of quadratic components after posterior reweighting and restriction of coordinates. We can extend them back to the full word by deterministic pins.

* If $`\min \widehat p_v\lt \gamma`$, every retained target word at those pins has minimum cell count at most $`2\gamma n`$ eventually. Project the clipped overlap at $y$ to types and cover it by the deterministic columns at that budget using its actual mass, at most $`Q(y)`$.
* Otherwise use $`p=\widehat p`$, in a fixed compact subset of the interior for this step. Every retained target word at these pins has probability at most $`\exp(o_\gamma(n))p^{\otimes n}(x)`$ uniformly. Indeed its point mass is at most the reciprocal of its type multiplicity. Under the product the type has probability at least $`(n+1)^{-4}\exp(-nD(t/n\Vert p))`$ by changing to the empirical parameter, at which that type is a mode. The divergence tends uniformly to zero by the frequency test.

Here are details that allow use of the second case even when proposal weights are tiny or many pins are possible. Index all the interior pin and component pairs by $i$ with their joint proposal weights $`\lambda_i`$ and full laws $`q_i`$. There are at most $`4^{\lfloor\sqrt n\rfloor}K_n=\exp(o(n))`$ of them. For the product reference $`U_i`$ associated to that pin string replace $`\lambda_i q_i`$ by $`\lambda_i q_i^{1-\delta}U_i^\delta`$. Use $`\delta\to0`$ with $`\delta n\to\infty`$ slowly enough in the sense that $`\delta`$ times the sum of the log label count and the preceding uniform log density bound tends to zero. Such a choice exists because that sum is $`o(n)`$.

Split the interior clipped overlap into submasses $`v_i`$ by proposal posterior. The new summand dominates
```math
 v_i\exp\left[-\delta\left(o_\gamma(n)+\log(1/\lambda_i)\right)\right]
```
using the nonnegative uniform log bound and $`v_i\le\lambda_i q_i`$. The total loss is $`o(1)`$ by the label entropy bound. Hölder bounds the mass by the original weight. If $`z_i`$ is the unweighted mass of the geometric power and $`q'_i`$ its normalization, the elementary [power identity](j20-mix-profile.md#removing-an-arbitrary-concentration-of-proposal-mass) gives $`\delta z_i D(q'_i\Vert U_i)\le-z_i\log z_i\le1`$. Thus the weighted divergence sum is $`o(n)`$ and one may drop $`o(1)`$ mass so the remaining individual divergences are uniformly $`o(n)`$. The normalized laws are still quadratic since each reference is a product of two-bit laws.

Apply the near-product result to these components at their respective references. Projecting overlap to types cannot reduce it. We have allocated at most the original total mass across both cases, so fill any unused probability by one admissible column. This proves $`L_n(\lfloor2\gamma n\rfloor)\le\mathrm{TV}(P,Q)+o_\gamma(1)`$. Decrease $`\gamma`$ slowly by diagonalization. If the target type stays in a compact interior with high probability, take $`\gamma`$ small and ignore the first case at $`o(1)`$ loss, proving the budget-zero assertion.

## Consequences and limits

* **Fixed margins and sparse levels.** On types staying a fixed fraction from every face, a target supported on $`o(\sqrt n)`$ intersection values, even with arbitrary weights and margins, costs exponentially many labels at every fixed error below one. For any column centered away from the boundary this follows from the uniform conditional normal approximation. Centers near the boundary contribute vanishing mass to that compact interior. Indeed their product law concentrates exponentially near its own parameter uniformly and the conditioning on mean margins costs at most $`(n+1)^4`$ by the type mode bound. At a deterministic type with a cell of size $`m=o(n)`$, by contrast, at most $`\binom nm`$ labels suffice. This becomes polynomial for fixed $m$. For the original count laws both $`k=o(n)`$ and $`n-k=o(n)`$ ensure a rare cell.
* **Biased oscillations.** Take the iid law of any fixed positive pair table and tilt by nonnegative nonzero periodic weights $`w(k\bmod r)`$ at fixed period $r$. Every subexponential count budget has limiting optimal error equal to the TV of $`w/\sum w`$ from uniform residues. For the upper bound use the original single quadratic product, whose residues become uniform by the binomial characteristic function. For the lower bound restrict to a compact interior neighborhood of the original table and test the residues on which the limiting tilted mass exceeds $`1/r`$. Columns with centers bounded away from the boundary have asymptotically uniform residues by the lattice normal approximation and translation by one. Other centers miss the neighborhood as above. Thus for $`w(k)=1+\alpha(-1)^k`$, $`0\le\alpha\le1`$, the limiting threshold is $`\alpha/2`$. This extends the [central measurement control](j20-synth-noisy.md) at `99d57d6cb` on the label side only. No new observation bound is inferred.
* **Description and scope.** Known positions permit the construction. Permuting the partition together with the law costs no additional labels. Inferring the positions or the histogram is a separate problem. The comparison settles subexponential feasibility with vanishing TV slack. It gives no general sharp count for a rare cell growing sublinearly, and no finite-size threshold at exact equality. A further structural question is whether an affine encoding can recover the full noise in higher-dimensional type directions for larger block backgrounds.

[Python](j20-depend-biased.py) checks 6,169 exact columns, 33,188 affine rectangle corners including ties, three biased or uniform backgrounds, the midpoint identity and the parity obstruction. [Lean](j20-depend-biased.lean) checks the rectangle formula, antithetic identity, precision direction and elementary retained-mass comparison at trust zero with standard axioms. The exact mixture, localization and lattice probability arguments are handwritten. Independent review should particularly test the order of limits, the extra unit coefficients, and conditioning on the lifted environment.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20b/j20-depend-biased.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-biased.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
