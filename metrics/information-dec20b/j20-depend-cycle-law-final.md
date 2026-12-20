# The six-cycle count law with unrestricted pair interactions

DEPEND · Family 442 · j20-depend-cycle-law · 20 December 2026 · start `ac5d8f935`. Hand proof with partial formal and numerical checks. Independent review and priority open.

## Result

The [prediction recorded before the packet test](j20-depend-cycle-law.md#test-and-finite-upper-bound) holds on the full interior class. **The distance to mixtures of conditional exponential tilts gives the limiting TV price at subexponential private menu size.** No restriction on the graph, magnitudes, ranks or precision of the competing visible quadratics is required.

Take $`n=3m`$ sites. A letter consists of two ternary one-hot vectors, with the six allowed edges $`(j,j)`$ and $`(j,j+1)`$ modulo three. Each row and column total is $m$. Thus the multiplicities are $a$ on each diagonal and $`m-a`$ on each shift. A request is uniform given $a$ and specifies a histogram $w$ of $a$. Assume that uniformly over requests, $w$ puts $`1-o(1)`$ mass on $`[\eta m,(1-\eta)m]`$ for a fixed $`0\lt \eta\lt 1/2`$. Requests may vary with length, share identical levels, or oscillate arbitrarily at unit lattice spacing.

A common menu of $K$ private decoders consists of $K$ laws in the closure of visible Gibbs laws of log degree at most two on the $`6n`$ bits. A label selects one law. The encoder knows the request, the decoder sees only the label and can use private randomness. Each party has free computation. No further hidden variables are allowed in a component. Approximating by mixtures and simulating by these messages are equivalent with zero conversion loss, by using the mixture weights as the message probabilities. Error is worst-case total variation on whole words, including any mass emitted off the legal support.

For $`0\lt b\lt m`$ integral put

```math
 H_b(a)\ \propto\ \binom{m}{a}^3 b^{3a}(m-b)^{3(m-a)},\qquad 0\le a\le m,
```

and take point masses at the two endpoints for $`b=0,m`$. Let

```math
 L_n=\sup_{\text{requests }w}\min_{\lambda\in\Delta_{m+1}}      \mathrm{TV}\left(w,\sum_{b=0}^m\lambda_b H_b\right).
```

For every $`K_n`$ with $`\log K_n=o(n)`$ the best error is at least $`L_n-o(1)`$. At $`K_n=m+1`$ the error is at most $`L_n`$ at each size. This gives a criterion up to vanishing additive error, even at a moving tolerance. A fixed gap below $`L_n`$ forces $`K_n=\exp(\Omega(n))`$, by applying the result on any violating subsequence. Pinned words suffice for the matching exponential order. The corresponding fixed-length private bit orders are at most $`\lceil\log_2(m+1)\rceil`$ for the hull and $`\Theta(n)`$ below it by a fixed gap.

The finite upper menu and the LP encoding are proved [here](j20-depend-cycle-law.md#test-and-finite-upper-bound). In brief, condition iid letters of diagonal fraction $`b/m`$ on the margins by quadratic penalties, using one-site edge fields and hard support in closure. Counting arrangements gives the displayed weights. Each column is uniform on each type, giving equality of count and word TV for these fits. A polynomial-size LP computes the hull distance for each specified rational histogram. This does not give an optimum at a prescribed smaller menu size.

The [rounded half-variance example](j20-depend-cycle-law.md#scope-and-checks) now separates the **unrestricted** model. At $`m/2`$ use a rounded normal of variance $`m/24`$, truncated to the legal interval. Its TV distance from the hull stays above a positive constant, by the central-interval test there. The centered tilt has variance asymptotic to $`m/12`$. Both requests have the same support and a single smooth count profile. One needs exponentially many quadratic components at sufficiently small fixed error for the narrower request. The packet obstruction alone could not detect this difference.

## Proof map

The new step combines local factorizations with **one choice of coordinates shared by all cuts**. Here are the exact inputs from the earlier pins.

1. [Overlap localization](j20-depend-cycle-law-stein.md#mixtures-and-records) `7b5195956` reduces the converse to a single positive quadratic law $Q$ on legal balanced words with at most a short set of pins. The reference $U$ is iid on six letters of probabilities $`p/3`$ on the diagonals and $`(1-p)/3`$ on the shifts with $p$ in a fixed compact interior, and $`D(Q\Vert U)=o(n)`$. We recall the reduction below. No clipped row bound is used.
2. [Unrestricted reduction (1)](j20-depend-cycle-law-cut.md#the-reduction) `064982871` writes the symmetric interaction matrix as $`D+L+E`$ where $D$ is block diagonal by site, $`r=\mathrm{rank}(L)=o(n)`$ and $`\|E\|_F^2=o(n)`$. It uses a low-variance heated score, two replica steps, disjoint minors and Gaussian row prediction. Keep the residual $E$ in the score.
3. [Cut factorization (1)–(3)](j20-depend-cycle-law-cover.md#factorization-on-every-prescribed-cut) `770f7461c` controls every disjoint block of the **original** matrix. It uses the same replica variance calculation, with the exact margins and pins retained, then a shift comparison of sums of signs. After omitting $`o(n)`$ sites per prescribed cut, the cut factors through two linear maps whose entire sign images have covers of size $`\exp(o(n))`$ and Euclidean radius $`o(\sqrt n)`$.
4. The argument below turns 2 and 3 into one low-information Gaussian split on the **full** word. [Gaussian split (3)](j20-depend-cycle-law-gauss.md#gaussian-split) `f7b2fa7f4` and the [affine comparison (1)–(7)](j20-depend-cycle-law-affine.md#result) `e01849392` then yield the specified lattice law. Only the Gaussian completion of squares and its reveal argument are used from `f7b2fa7f4`. No bounded-operator, heated spectral or fixed-rank hypothesis is needed.

The feature $`\phi_i`$ of a letter consists of the two one-hot vectors after subtracting the uniform triple from each and taking orthonormal coordinates on the two zero-sum planes. All site functions can be realized quadratically on the legal letters. Cross-site terms in the original score reduce to bilinear terms in $`\phi_i,\phi_j`$ plus fields. Thus the log score has the form $`h+\phi^\top J\phi/2`$ for the stacked features $`\phi`$, site terms $h$ and symmetric $J$ of dimension $`4n`$. Absorb $D$ in the fields.

Call a map covered when it has the sign-image bound in item 3. This implies $`o(n)`$ information for a unit Gaussian measurement under **any** input distribution on a fixed finite coordinate alphabet by [the covering lemma](j20-depend-cycle-law-cover.md#a-uniform-covering-lemma). It is preserved under restriction of input coordinates, bounded output operators, finite stacking and finite sums. This uses Euclidean balls, with no bound on their centers.

The cut guarantee also holds for $L$. Indeed the residual $E$ admits a factorization $`E=F^\top G`$ with $`\|F\|_F^2=\|G\|_F^2=\sum_j\sigma_j(E)=o(n)`$ by splitting the singular values and Cauchy–Schwarz. Each map is covered by the covering lemma applied to iid fair signs. Subtract its cut factorization from that of $J$ by stacking two maps on each side with a sign change on one side. The block diagonal $D$ never crosses a cut. The sign cover and exception bounds are uniform over choices of cut along a sequence of laws, since a violating choice would itself be a prescribed sequence of cuts.

## Combining the cuts

Write $`L=A^\top B`$ where $`A,B`$ each have $r$ rows of full row rank. If $`r=0`$ there is nothing to prove. The input columns are grouped by sites of size four. We will replace $`(A,B)`$ by $`(T A,T^{-\top} B)`$ with $T$ invertible so that **both** maps are covered. The form $`A^\top B`$ is unchanged. Every mutual information below uses natural logs.

### A matrix carrying the information

For a real matrix $C$ with $r$ rows, use independent uniform input signs $X$, $`Z=CX`$ and an independent standard Gaussian $g$ in $r$ dimensions. Define

```math
 I_t(C)=I(X;\sqrt t Z+g),\qquad  V_t(C)=\mathbb E\,\mathrm{Cov}(Z\mid\sqrt t Z+g),\qquad  K(C)=\tfrac12\int_0^1 V_t(C)\,dt .
```

Use $`I_0=0`$ and include empty input matrices with all three quantities zero. We need the following properties.

* $K$ is positive semidefinite and $`\mathrm{tr}K(C)=I_1(C)`$.
* Adding independent sign columns increases $K$ in the positive semidefinite order. For $`t\gt 0`$, $`t V_t(C)`$ is the expected conditional covariance of the noise $g$ given the output. Adding columns adds independent noise to this observation of $g$. Total covariance gives the order. The increase in trace per site is at most $`4\log 2`$, by conditioning on the added signs and using the information chain rule.
* For any orthogonal projection $P$, $`\mathrm{tr}(P K(C))\le I_1(P C)`$. Estimating $`PZ`$ from the full observation is at least as informative as estimating it from its projection. In the latter experiment the omitted pure noise directions can be supplied independently. Integrate the mean squared error comparison.

For stationarity use the finite functional

```math
 \Psi(C)=\tfrac12\int_0^1 I_t(C)\frac{dt}{t}.
```

For a symmetric $H$ its directional derivative along $`e^{sH}C`$ at $`s=0`$ is $`\mathrm{tr}(H K(C))`$. These identities use the real Gaussian information derivative. Compare [Guo, Shamai and Verdú, Theorem 2, (22)](https://arxiv.org/pdf/cs/0412108#page=3) for the scalar signal-to-noise derivative and [Palomar and Verdú, Theorem 1](https://palomar.home.ece.ust.hk/papers/2006/PalomarVerdu_TransIT2006_gradI_vectorGMMSE.pdf#page=3) for the channel gradient with their complex convention.

Here is a direct check of the normalization. If a finite signal $W$ has velocity $`\dot W`$, the density $f$ of $`Y=W+g`$ has derivative $`-\nabla\cdot(f\mathbb E[\dot W\mid Y])`$. Its spatial score is $`\mathbb E[W\mid Y]-Y`$. Differentiate output entropy and integrate by parts. The derivative is

```math
 \mathbb E[\dot W^\top(Y-\mathbb E[W\mid Y])]
 =\mathbb E[\dot W^\top(W-\mathbb E[W\mid Y])].
```

Here the signal and its velocity are independent of the noise, and the averages are over the original input even at collisions of signal values. The differentiations have Gaussian tails times polynomial bounds locally since the input support is finite. Taking $`W=\sqrt t Z`$ and $`\dot W=Z/(2\sqrt t)`$ gives $`\partial_t I_t=\mathrm{tr} V_t/2`$. Taking $`\dot W=\sqrt t HZ`$ gives the derivative $`t\,\mathrm{tr}(H V_t)`$ for the matrix variation. The bound $`I_t\le t\mathbb E\|Z\|^2/2`$ follows by comparison to standard Gaussian noise. Bounded second moments along a local variation also dominate the integrated derivative at zero. This proves the formulas and continuity of $`\Psi`$.

### Choosing the common coordinates

Let $S$ be a set of sites formed by independent fair choices and $`R=S^c`$. A subscript selects all columns of the indicated sites. Minimize over invertible real $T$ the function

```math
 \mathbb E_S\big[\Psi(T A_S)+\Psi(T^{-\top} B_R)\big]. \qquad (1)
```

It attains its minimum at every finite length. Indeed if $`\|T\|_{\rm op}`$ or $`\|T^{-1}\|_{\rm op}`$ diverges, some transformed column norm becomes arbitrarily large by full row rank and the fixed finite number of columns. A column of norm $b$ is included with probability $`1/2`$. Condition on all other input signs to lower-bound $`I_t`$ by the information in that sign alone. For $`t\ge b^{-2}`$ this is at least the strictly positive information at unit scalar amplitude, by projection and Gaussian degradation. Thus the objective diverges as the larger norm tends to infinity, using the integral of $`1/t`$. Compactness on bounded sublevel sets follows.

Rename the transformed matrices $`A,B`$. Vary on the left by $`e^{sH}`$ with $H$ symmetric. The action on the other side is $`e^{-sH}`$. Vanishing derivatives for all such $H$ give

```math
 \mathbb E_S K(A_S)=\mathbb E_S K(B_R). \qquad (2)
```

The choice balances the **integral** of the posterior covariances on random restrictions. Balancing only at one noise strength would not give the trace identity used next.

### The opposing projections may depend on the cut

For a given cut omit the exceptional sites of item 3 and write $`A',B'`$ for the remaining columns of $`A_S,B_R`$. We have

```math
 (A')^\top B'=F^\top G
```

with both $`F,G`$ covered. There is an orthogonal projection $P$ on $`\mathbb R^r`$ such that

```math
 \|P A' x\|\le\|F x\|,\qquad  \|(I-P) B' y\|\le\|G y\| \qquad (3)
```

for all real inputs. To prove this let $V$ be the image of $`A'`$ and set $`q(u)=\min_{A'x=u}\|Fx\|^2`$ on $V$. This is a positive semidefinite quadratic form, by composing a linear right inverse on $V$ with $F$ and projecting off $`F(\ker A')`$. Take $P$ to project onto **both** $`V^\perp`$ and the eigenspaces on $V$ of $q$ with eigenvalues above one. This immediately gives the first bound. For $`u\in V`$ the factor equality gives $`|u^\top B'y|\le \sqrt{q(u)}\|Gy\|`$. Take $`u=(I-P)B'y`$, where $`q(u)\le\|u\|^2`$, and obtain the second bound. The $`V^\perp`$ part matters, for instance when $`A'`$ has no columns.

Thus $`P A'`$ and $`(I-P) B'`$ factor through the two covered maps by contractions. Indeed the norm bound defines a well-defined linear contraction on each image, extendible by zero on its orthogonal complement. Their unit-noise informations are $`o(n)`$. Returning the omitted sites costs at most $`4\log2`$ per site by conditioning on the returned signs, without any bound on their column norms. Hence by the projection inequality,

```math
 \mathrm{tr}(P K(A_S))+\mathrm{tr}((I-P)K(B_R))=o(n) . \qquad (4)
```

This estimate uses the **same** balanced matrices for all cuts, even though neither the exceptional sites nor the projections need to agree across cuts.

### Removing the cut dependence

Let $`D_S=K(A_S)-K(B_R)`$. Its mean is zero by (2). On adding one site to $S$, the change in $`D_S`$ is positive semidefinite, of trace at most $`8\log2`$. Thus its Frobenius norm is at most that same constant. Expose the mask bits one at a time. The two conditional means at the next fair choice differ by at most this norm, by using the same completion in both cases. The martingale difference has at most half that norm. By orthogonality,

```math
 \mathbb E\|D_S\|_F^2\le n(4\log2)^2 .
```

For any choice of cut-dependent projections $P$,

```math
 \left|\mathbb E\,\mathrm{tr}(P D_S)\right|  \le\sqrt{r\,\mathbb E\|D_S\|_F^2}=o(n),
```

since $`r=o(n)`$. This is where the unrestricted rank reduction is essential. Now (4) gives $`\mathbb E\,\mathrm{tr} K(B_R)=o(n)`$, hence the same for $`A_S`$ by (2). For independent signs the information of the entire input is at most the sum of the informations of the two parts in separate unit-noise channels. In the chain rule for the single combined channel, conditioning on the second part can only increase the first term by independence, and subtracting a known signal leaves precisely the separate channel. Averaging over the fair mask therefore gives

```math
 I_1(A)+I_1(B)=o(n). \qquad (5)
```

### From fair signs to all letters

For either map in (5), call it $C$, the output $`Y=C X+g`$ has expected posterior divergence of the signs from uniform equal to $`I_1(C)=o(n)`$. The expected posterior squared deviation of $`C X`$ about its conditional mean is at most $`r=o(n)`$ by using $Y$ itself as an estimator. Select a posterior with both bounds by averaging their sum. This gives a law of divergence $`o(n)`$ whose image lies in a ball of radius $`o(\sqrt n)`$ with probability tending to one, by Markov at a slowly enlarged radius. The center need not be zero. The [shift proof (1)–(2)](j20-depend-cycle-law-cover.md#a-uniform-covering-lemma) applies unchanged. If the original ball is centered at $z$, every ball in the packing step is simply translated by $`k z`$ for the $k$ summed words. Thus $C$ is covered.

This completes the combination. In particular, at sublinear rank low information on fair signs was upgraded to low information under every distribution on the actual finite feature alphabet. Neither (2) nor (5) asserts the corresponding property of the **exact**, noiseless measurements.

## From measurements to whole-word errors

### The count law of one localized component

For the $L$ part of the score take $`M=(A+B)/2`$ and $`N=(A-B)/2`$. Then

```math
 \tfrac12\phi^\top L\phi=\tfrac12\|M\phi\|^2-\tfrac12\|N\phi\|^2 .
```

For $E$ stack the square roots of its positive and negative parts onto $`M,N`$ respectively. Those roots have squared Frobenius norms bounded by $`\sum_j\sigma_j(E)=o(n)`$ and are covered as above. The combined maps are covered, so for the actual localized input $X$,

```math
 I(X;(M\phi,N\phi)+\zeta)=o(n)
```

with independent standard Gaussian noise $`\zeta`$. No approximation of the Gibbs law was made when changing the score coordinates.

Apply item 4 of the proof map. For clarity, the measurements in that argument are $`M\phi+g`$ and $`N\phi+z`$ with independent standard noises. The future comparison instead uses $`M\phi+g`$ and $`N\phi-z`$. Each pair has low information, and the argument never needs all three at once. The exact report consists of the row and column margins and the pinned one-hot vectors. All report increments, as well as the linear contributions to $`N\phi`$, have equal sums over the three diagonal and three shifted letters at each site. Their alternating sum therefore cancels, while that of the count indicator for $`(0,0)`$ is one. This is the unit translation needed for integer TV in the [affine proof](j20-depend-cycle-law-affine.md#keeping-the-full-lattice). The count itself is used only as a test variable.

It follows that the law of $a$ under $Q$ is within $`o(1)`$ in lattice TV of a mixture of rounded normals with variance $`np(1-p)/9`$ and arbitrary real centers. Also $`a/m-p\to0`$ in probability. Indeed for the count of $`(0,0)`$, deviations by a fixed positive fraction of $m$ have exponentially small probability under $U$, and binary divergence transfers this to $Q$ using $`D(Q\Vert U)=o(n)`$. Hence the random center divided by $m$ approaches $p$ in probability too, since the added noise divided by $m$ tends to zero. Clip and round each center to the nearest column index $b$. Outside a set of vanishing mixing mass, $`b/m`$ stays in a compact interior, the center shift is bounded and

```math
 \frac{b(m-b)/(3m)}{np(1-p)/9}\longrightarrow 1
```

in mixing probability. After standardizing by the original standard deviation the continuous normals then have TV tending to zero, and rounding contracts TV. The [uniform local comparison](j20-depend-cycle-law.md#test-and-finite-upper-bound) replaces each rounded normal by $`H_b`$ at vanishing mean cost. We have proved the count conclusion for every such sequence of single components. This sequential assertion gives uniformity over any list with uniform divergence bound, by selecting a violating component otherwise.

### Why the small divergence requirement costs no fixed overlap

Fix one request with word law $P$. Approximate each decoder in closure by a positive one to arbitrarily small TV. Restrict each to the allowed balanced words and normalize, increasing its probabilities there. Condition further on its first $`\lfloor\sqrt n\rfloor`$ letters. This splits the proposal into components $`q_i`$ with weights $`\lambda_i`$, with at most $`J_0=K 6^{\lfloor\sqrt n\rfloor}`$ indices. Each $`q_i`$ is positive on the legal balanced fiber with its pins. All these steps are for the converse.

For each index use the observed diagonal fraction on its pins, clipped into $`[\eta/2,1-\eta/2]`$, as reference parameter $`p_i`$ for $`U_i`$. On all but $`o(1)`$ target mass, uniformly for compatible indices,

```math
 P(x)/U_i(x)\le e^{d_n},\qquad 0\le d_n=o(n).
```

Indeed, on a target type the pin sample is without replacement. Its diagonal fraction differs from $`a/m`$ by at most $`n^{-1/8}`$ except with probability $`o(1)`$ by the variance bound. Discard also the exterior types. The empirical six-letter proportions then have divergence $`o(1)`$ from the single-letter reference, and the type has at least $`\exp(n H(\text{proportions})-O(\log n))`$ arrangements. Uniformity within type is used here.

Take $`\delta\downarrow0`$ so $`n\delta\to\infty`$ and $`\delta(d_n+\log J_0)\to0`$. Replace $`\lambda_i q_i`$ by $`\lambda_i q_i^{1-\delta} U_i^\delta`$ pointwise. This is a subprobability mixture by Hölder. As in item 1 of the proof map, split the original overlap on good words by the proposal posterior into shares $`s_i(x)\le\lambda_i q_i(x)`$, with $`\sum_i s_i(x)\le P(x)`$. Each replacement dominates $`s_i(x)(\lambda_i U_i(x)/P(x))^\delta`$ on positive shares. The reduction of overlap is at most $`o(1)+\delta(d_n+H(\lambda))=o(1)`$ by $`1-e^{-u}\le u`$ for nonnegative $u$, since each share sums over words to at most $`\lambda_i`$.

Write $`z_i`$ for the mass of $`q_i^{1-\delta}U_i^\delta`$ and $`Q_i`$ for its normalization. Taking logs gives

```math
 (1-\delta)D(Q_i\Vert q_i)+\delta D(Q_i\Vert U_i)=-\log z_i .
```

Thus $`\sum_i\lambda_i z_i D(Q_i\Vert U_i)\le 1/\delta=o(n)`$, since $`-z_i\log z_i\le1`$. Discard vanishing submass to have uniformly sublinear divergence. The new log density is still quadratic on the legal pinned fiber, since interpolation merely rescales the score and adds site terms. The cut and covering statements apply to this **new** score.

Project this submixture to the count. Projection cannot decrease overlap with the target. Replace the retained count laws by hull elements as proved above, losing $`o(1)`$, and fill any missing mass with an arbitrary column. The resulting histogram has TV from $w$ at most the original word error plus $`o(1)`$. This proves the lower bound by selecting arbitrarily close to worst requests on any allegedly violating subsequence. No single choice of pins, projections or Gaussian measurements is needed for different requests. Only the final columns must be common, and those do not depend on the request.

### Composition

Relabeling the support transports the menu and the count coordinate, including reflection $`a\mapsto m-a`$ when matchings are exchanged. Removing requests cannot increase $`L_n`$. On a fixed number of comparable growing arrays independent given the input tuple, products multiply menu sizes and add at most the sum of errors. For a joint decoder permitted to couple all arrays, pinning the other outputs preserves the quadratic form and label bound on positive sections, also by approximation for closure. At joint TV $`\epsilon\lt 1`$ the [overlap bound](j20-depend-support.md#what-composes) gives for each reachable row a pin with TV at most $`2\epsilon/(1+\epsilon)`$. The pin can depend on the row because the lower bound is row-wise. Therefore the joint problem admits vanishing error at sublinear private bit length precisely when each separate hull distance tends uniformly to zero on reachable rows. This gives no exact joint error law at fixed positive tolerance.

## Prior results, scope and verification

The closest column comparison found in the local and primary searches is [Takayama, Kuriki and Takemura, Theorem 4](https://arxiv.org/pdf/1510.02269#page=17). Their local Gaussian ratio for an $A$-hypergeometric law uses fixed positive parameters and an interior integral ray of margins. Applied to the six cells it gives the same quadratic curvature $`3/(mp(1-p))`$ along the alternating cycle, as [calculated here](j20-depend-cycle-law-rank.md#comparisons). This accounts for the natural column variance. The converse here asks what **arbitrary competing** quadratic scores can produce with subexponential label count, measured in whole-word TV even for rapidly varying histograms.

[Klein, Lagnoux and Petit, Assumption 1 and Theorem 1](https://arxiv.org/pdf/1901.09911#page=2) control Kolmogorov distance for iid pair sums conditional on a single integer sum under their scaled probability, regularity and moment conditions. Our proof allows signed interactions across positions, uses a location mixture and controls lattice TV without a convergence rate. [Montúfar, Lemma 4](https://arxiv.org/pdf/1008.0204#page=6) gives exact inclusion tests via facial covers with simplex support conditions. The two smooth profiles in this record have identical support. Their separation concerns a fixed positive TV gap allowing leakage. The Gaussian derivative identities used in (1)–(2) are established results, with the real normalization checked above.

Within the project the [full cube law](j20-depend-interior.md) `59141b5e1`, checked at `f2f379ef8`, and [support extension](j20-depend-support.md) `67c461598` used simultaneous rectangle exchanges. The chordless cycle lacks these rectangles. The [exact-type argument](j20-depend-cycle.md) and [packet test](j20-depend-cycle-law.md) `f551ecfec` did not force the full variance for smooth profiles. The additional implication here combines sublinear rank and all disjoint cut factorizations into a single measurement bound, yielding the unrestricted converse and an exponential change in the required number of components. This answers the stated prediction on the balanced interior class. It does not cover boundary profiles of nonvanishing mass, general supports, arbitrary laws within each type or exact prices for small prescribed budgets. No external priority claim follows.

[Lean](j20-depend-cycle-law-final.lean) checks five steps at trust zero with the standard axioms. They cover diagonal rescaling, the scalar dual bound in (3), the fair split identity, the eigenvalue trace estimate and the adaptive trace bound on finite masks. [Python](j20-depend-cycle-law-final.py) uses NumPy to test 245 factor comparisons including singular restrictions, eight adaptive masks, twelve monotonicity edges and three matrix variations using Gaussian and interval quadrature. An initial projection that omitted $`V^\perp`$ failed on deficient restrictions. Equation (3) and the replay include it. These are local checks. The general proof is handwritten, including the earlier replica lifting, balancing and lattice extraction. The independent review should particularly stress simultaneous recovery of the two factor maps in [the cut argument](j20-depend-cycle-law-cover.md#returning-to-the-visible-matrix), then (3)–(5) with cut-dependent omissions. Independent verification of this chain is pending.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20b/j20-depend-cycle-law-final.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-cycle-law-final.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
