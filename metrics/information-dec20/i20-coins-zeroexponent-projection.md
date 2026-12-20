# Which fluctuations can a repeated decoder correct?

**COINS · i20-coins-zeroexponent · 20 December 2026.** For any finite legal block design with correct **mean** counts and exact support, one covariance matrix determines whether the pooled reserve method can achieve vanishing TV. It is the residual after subtracting the best sum of an input-side function and a decoder-side function. The converse allows arbitrary such corrections and changes to the conditional input law of sublinear divergence. Observation zeros are allowed. It uses a conditional expectation operator at growing power to retain the variance of interactions carried by the actual observation.

This resolves a repair question for a fixed core. It leaves open whether every zero exponent admits suitable redesigned cores. The [Gaussian bound for separate randomized words](i20-coins-zeroexponent-gaussian.md) at `3c328cb87` allows a different class of perturbations, including changes in the decoder itself when conditional total correlations are small.

## A finite design and its projection

Fix an iid prior $`\pi`$ on finite states with observation channel $A$ and target channel $B$. At a fixed block size $k$, take a law

```math
X\sim\pi^{\otimes k},\quad U\sim P(\cdot\mid X),\quad Y\sim A^{\otimes k}_X\text{ independently of }U\text{ given }X,\quad Z\sim V(\cdot\mid U,Y).
```

The letters $`X,Y,Z`$ denote blocks. Write $C$ for the counts of state-report pairs. Assume $`\mathbb E C_{xz}=k\pi_xB_x(z)`$ in all cells. This forces support on allowed pairs. Ignore states of zero prior and zero target entries, and omit one reference report per active state. All formulas for counts below use these reduced coordinates. Let $`N_x(X)`$ be the number of sites with state $x$. Put

```math
D=C-(N_x(X)B_x)_x,\qquad \Sigma=k\bigoplus_x \pi_x(\mathrm{diag}(B_x)-B_x B_x^\top),\qquad W=(Y,Z).
```

The covariance matrices on the right are restricted to the retained cells. Thus $`\Sigma`$ is positive definite unless there are no retained cells, in which case the covariance tests are vacuous.

Project each component of $D$ in the finite probability space onto the sum of the two spaces of functions of $`(X,U)`$ and of $`(W,U)`$. Write

```math
D=f(X,U)+g(W,U)+h(X,W,U),\qquad \mathbb E[h\mid X,U]=\mathbb E[h\mid W,U]=0,\qquad G=\mathbb E hh^\top. \qquad (1)
```

The decomposition of the fitted part need not be unique. The residual is unique. In every direction its squared norm is minimal over choices of the two terms. In particular $`G=\mathbb E\,\mathrm{Cov}(C-g\mid X,U)`$.

**Upper bound.** Under $`G\preceq\Sigma`$, the limiting budgets

```math
kR\ge a=I(X;U\mid Y),\qquad k(R+S)\ge a+k H_{\pi B}(Z\mid X_1)-H(Z\mid X,U) \qquad (2)
```

give vanishing TV at the fixed iid prior. In the one-letter entropy on the right $`X_1`$ is the single state and the report has the single target row. Alice sends one fixed-length message, the seed is independent and uniform, only Bob sees the observations, and TV tests the input-report pair. For arbitrary finite $G$, the same budgets give at least a fixed positive overlap. In the latter assertion the overlap can depend on the entire fixed design.

**Lower bound for corrections keeping the core.** Use $m$ core blocks. An external variable $J$ specifies the list of auxiliaries $`u_1,\ldots,u_m`$, with empirical frequencies converging in probability to $`P_U`$ and only positive-probability auxiliaries used. Allow

```math
\mathbb E D_{\rm KL}\left(P_{X^m\mid J}\ \Big\Vert\ \bigotimes_{j=1}^m P_{X\mid U=u_j}\right)=o(m).
```

Given $`J,X^m`$ generate the $`W_j`$ through the original independent observation and core decoder channels. Consider any correction of the normalized count difference

```math
m^{-1/2}\sum_j D_j+F_m(X^m,J)+L_m(W^m,J). \qquad (3)
```

The corrections are arbitrary, and can include independent private randomness. If (3) converges in distribution to $`N(0,\Sigma)`$, then $`G\preceq\Sigma`$. Thus no sequence of such corrections can achieve vanishing TV of the target counts when this inequality fails. This covers a sparse reserve whose input counts are fixed by the arrangement, with report counts chosen from the decoder record, even with a different random arrangement at every length. It does not restrict the wire price of the corrections for the lower bound. The core observation and decoder law conditional on the input is important.

## Coding with a pooled correction

Here are the changes to [the covariance construction](i20-coins-regular-covariance.md#pooling-corrections-before-applying-them) at `ccec3283e`, checked at [`32a39edb2`](i20-check-covariance.md). Fix a small $`\rho\gt0`$. At overall length $N$ use $`m=\lfloor N/((1+2\rho)k)\rfloor`$ core blocks. Fix the multiplicities of pairs $`(X,U)`$ in the core at $m$ times their law rounded with bounded errors, using only its support. On input types within $`N^{-1/4}`$ of $`\pi`$, the remaining state counts are $`2\rho mk\pi_x+o(m)`$ and all fit for large $N$. Include in the auxiliary the type, uniform compatible arrangement of the input and list of auxiliary values, with the reserve inputs sorted. On other types send the inputs and use fresh targets. Their iid probability tends to zero.

In the ideal auxiliary law at a typical type, conditional on the type, permutation and list, the core inputs are uniform over the assignments with these prescribed joint counts. Indeed all compatible original words have the same prior and the same number of arrangements. This is the reference product of the input posteriors conditioned on those counts. The type probability is inverse polynomial or larger by multinomial estimates at the rounded counts, so the conditional divergence in the lower bound is logarithmic. This comparison is on the auxiliary law before coding it into a message.

Run the independent core decoders in the arranged positions. The projected input sum $`\sum_j f(X_j,u_j)`$ is a known constant by the prescribed multiplicities. In the reserve put counts equal, before rounding, to the row targets for the reserve minus this constant minus $`\sum_j g(W_j,u_j)`$, plus an independent centered Gaussian of covariance $`m H`$, where

```math
H=(1+2\rho)\Sigma-G\quad\text{if }G\preceq\Sigma,\qquad H=\Sigma\quad\text{otherwise}.
```

Round in the reduced coordinates, complete the reference cells and use an arbitrary valid assignment if any entry would be invalid. The proposed counts have means within bounded distance of the reserve targets, since the expected residual vanishes at each fixed prototype and the core **total** expected $D$ is $`O(1)`$ by the multiplicities. Each active cell has linear slack at fixed $`\rho`$, and the random shift has variance $`O(m)`$. The probability of fallback tends to zero. Observation and decoder data in the reserve are not needed to compute the correction.

Up to this vanishing error the total reduced count law is the rounding of the target center plus the sum of independent centered residuals and the independent Gaussian. Indeed the integer core count passes unchanged through rounding. The normalized residual sum has limiting law $`N(0,G)`$ by the bounded independent central limit theorem. Convolution with $`N(0,H)`$ for fixed positive definite $H$ gives convergence in TV by pointwise density convergence and Scheffé's lemma. The target counts are within vanishing TV of their corresponding rounded normal by [the multinomial smoothing argument](i20-check-covariance.md), uniformly on these types. Thus the TV tends to zero in the first case. In the second, the limiting overlap is bounded below by that of $`N(0,G+\Sigma)`$ and $`N(0,(1+2\rho)\Sigma)`$, positive uniformly as $`\rho\downarrow0`$. Uniform arrangement gives uniform reports within each conditional count class under the input stabilizer, so this count comparison suffices for word TV.

The [likelihood bounds (5)–(6)](i20-coins-regular-covariance.md) use only the prescribed arrangement and the independent core probabilities. Here the first log ratio is bounded with high probability by

```math
NH(\mathrm{type})-mH(X)+ma+o(N),
```

using the posterior auxiliary proposal for each core observation and a uniform permutation and type proposal. The second is at most $`N H_{\pi B}(Z\mid X_1)-mH(Z\mid X,U)+o(N)`$ by the target counts and the core report marginal. The conditional word probability is at most the probability of its core because the reserve is appended afterward. The two thresholds are therefore payable at (2) with $`O(\rho N)+o(N)`$ extra message bits by [the two likelihood tests](i20-coins-conversion.md#a-finite-test-charging-both-resources), retaining the same overlap up to $`o(1)`$. Let $`\rho`$ decrease on sufficiently long ranges. This gives the upper assertions at the stated limiting rates.

## A conditional expectation operator at growing powers

Fix a real direction of (1) and write $h$ for the scalar residual. Absorb the two fitted terms into the corrections in (3). At one value of $U$ split the bipartite support graph of $`X,W`$ into connected components of positive mass. The component label is determined separately by each variable. Within a component, the conditional row kernel is unchanged and $h$ is centered in each argument.

Let $`p=p_m\to\infty`$ with $`p/m\to0`$. At fixed real $t$ consider the complex operator

```math
T_m b(x)=\mathbb E[e^{\mathrm i t h(X,W)/\sqrt m} b(W)\mid X=x].
```

Using the component's conditional marginal laws in the $`L^p`$ norms, and $`v=\mathbb E h^2`$ there, we have

```math
\ln\|T_m\|_{p\to p}=-t^2v/(2m)+o(1/m). \qquad (4)
```

The estimate is uniform over the finitely many components and auxiliary values in the fixed design.

For the lower bound use the constant function one. The row modulus is $`1-t^2\mathbb E[h^2\mid x]/(2m)+O_t(m^{-3/2})`$ by centering. Raise to $p$, average, then take the log divided by $p$. The condition $`p/m\to0`$ gives the claim in this direction.

For the upper bound let $b$ be a maximizing function of norm one, $`r_w=|b(w)|`$, $`s_x=\mathbb E[r_W\mid x]`$, $`z_x=|T_m b(x)|`$. The two nonnegative gaps

```math
\mathbb E[r_W^p\mid x]-s_x^p,\qquad s_x^p-z_x^p
```

are each $`O(p/m)`$ for every $x$ by the lower bound and positivity of the finitely many row weights. First $`r_w^p\to1`$ at each vertex. Take a converging subsequence of the bounded vector $`r^p`$ with limit $a$. If all neighbors of a row have positive limits then $`s_x^p`$ tends to their weighted geometric mean by expanding $`r_w=\exp(\ln(r_w^p)/p)`$. If some limit vanishes then $`s_x^p`$ tends to zero by upper bounding each $`r_w^p`$ by $`a_w+\epsilon`$ first and sending $`\epsilon`$ to zero. Equality of arithmetic and geometric means in the limit forces a common value within each row. Connectivity and normalization give one throughout.

It follows that $`s_x^p,z_x^p\to1`$. The mean value theorem in the second gap gives $`s_x-z_x=O(1/m)`$. Write $`b(w)=r_w e^{\mathrm i\phi_w}`$. With independent neighbors $`W,W'`$ conditional on $x$,

```math
s_x^2-z_x^2=\mathbb E[r_W r_{W'}(1-\cos(\phi_W-\phi_{W'}+t(h(x,W)-h(x,W'))/\sqrt m))\mid x].
```

Every term is nonnegative. Hence phases of neighbors of any given row differ by $`O(m^{-1/2})`$ modulo a full turn. Along a fixed spanning tree remove one common phase and take representatives $`\phi_w=\lambda_w/\sqrt m`$ with uniformly bounded $`\lambda_w`$. Taylor expansion of the same identity and division by $`s_x+z_x\to2`$ give

```math
s_x-z_x=\frac{1}{2m}\mathrm{Var}(\lambda_W+t h(x,W)\mid x)+o(1/m).
```

Taking powers multiplies this by $`p(1+o(1))`$. In the averaged variance the cross term vanishes by both centerings, so the averaged variance is at least $`t^2 v`$. Dropping the first nonnegative gap gives $`1-\|T_m\|_{p\to p}^p\ge p t^2 v/(2m)+o(p/m)`$, proving (4).

## From (4) to the converse

Under the reference product given $J$, the component labels are independent. Under the perturbed input law their conditional divergence from this product, averaged over $J$, is $`o(m)`$ by data processing. Thus the average component variance tends in probability to the scalar projection of $G$. Condition on $J$, apply Hoeffding under the reference, then binary divergence to the exceptional event as in the [Gaussian obstruction](i20-coins-zeroexponent-gaussian.md). The reference means converge by the assumed frequencies of the auxiliary list.

Append the component labels to $J$. By the divergence chain rule the expected divergence of the conditional input density $r$ relative to the resulting product is still $`o(m)`$. Choose $`b_m\to\infty`$, $`b_m=o(m)`$, sufficiently large that the perturbed probability of $`\ln r\gt b_m`$ tends to zero. Indeed the expected positive log density is at most the divergence in nats plus $`1/e`$ by integrating the negative part against the reference. Now take $`b_m/p_m\to0`$ and $`p_m/m\to0`$. The truncated density has conditional $`L^{p/(p-1)}`$ norm at most $`\exp(b_m/p)`$.

For the vector $`S_m`$ in (3), the conditional characteristic function in a direction $`v_0`$ integrates the input density times an input-side phase against the product of the operators in (4) applied to a decoder-side phase. Private coins can be averaged to give two functions of modulus at most one. Drop the exceptional input mass at vanishing average cost. The product operator norm is bounded by the product of norms by applying the one-coordinate inequalities successively on slices and summing powers of order $p$. Hölder and (4) therefore give

```math
\limsup_m\left|\mathbb E\exp(\mathrm i t v_0^\top S_m)\right|\le\exp(-t^2 v_0^\top G v_0/2). \qquad (5)
```

A limiting normal with covariance $`\Sigma`$ implies $`v_0^\top\Sigma v_0\ge v_0^\top G v_0`$. Neither connectivity within each component nor tensorization requires all observation probabilities to be positive.

## Controls and scope

For a singular cycle take uniform $X$ modulo three, $`Y=X+E`$ with a fair independent bit $E$, and report $`Z=Y`$ with no auxiliary. For the count score of forward steps minus one half, the full residual is $`E-1/2`$. Its mean given either end is zero and the variance is $`1/4`$. If Bob instead observes $`(X,E)`$ and reports the same $Z$, the residual vanishes. Both have the same report marginal given input. The observation law matters for **correcting** the count.

In the fair paired parity example, on a two-letter block let $U$ be the input parity and draw the report pair uniformly at that parity. Take the score $`X_1Z_1+X_2Z_2`$ on signs. With constant observation the score has zero expectation given $`X,U`$ and given $`Z,U`$. Its residual variance is four against the target two. With a fully revealing observation and the very same output rule, the score is entirely observable by Bob and the residual becomes zero. In fact all count components are now observable. The projection test accepts a core whose raw conditional covariance violates the earlier bound. This is a strict difference at the level of a **given core**. For these channels there are also other designs.

Thus a single legal finite mean design always gives fixed positive overlap. Achievability of vanishing TV by corrections of the form (3) at the stated frequencies has the additional projected covariance test. The lower bound does not restrict other protocols that change the core decoder or alter its product structure. It does not convert sublinear decoder dependence to a legal design.

[Python](i20-coins-zeroexponent-projection.py) checks exact residuals and phase variances and evaluates two test functions on the singular cycle. These are controls, not numerical optimizations of the norm. [Lean](i20-coins-zeroexponent-projection.lean) checks `CountProjection.phase`, `residual`, `reserve` and `neighbors` with `propext`, `Classical.choice` and `Quot.sound`. The operator limit and coding proof are handwritten and await independent verification. No priority claim.

```sh
python3.13 -B metrics/information-dec20/i20-coins-zeroexponent-projection.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-zeroexponent-projection.lean)
```
