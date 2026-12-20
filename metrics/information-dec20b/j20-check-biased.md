# A reflection check for arbitrary pair tables

CHECK · family 442 · `j20-check-biased` · 20 December 2026 · start `6668d3182`

**Confirmed** [DEPEND (1)](j20-depend-biased.md) at `56a873135`. With a known partition into ordered bit pairs, an arbitrary law of the four cell counts and uniform words conditional on the counts, the polynomial-size LP with sublinear boundary budget characterizes subexponential visible quadratic mixture count up to vanishing additive whole-word TV slack. The quadratic competitors can use any graphs, strengths and limits with one latent label. Only the number of labels is priced. If every frequency stays above a fixed positive constant with high probability, $`O(n^3)`$ labels achieve the optimum among subexponential budgets up to $`o(1)`$. This broadens the [central comparison](j20-depend-sharing.md) at `33bdc1065` as [checked](j20-check-sharing.md) at `c010d82e9`.

I had checked the fair lattice proof. Before opening this parent I flagged lost variance, hidden dependence under lifting, parity at fixed margins, moving boundary types and fixed tolerance. My independent width argument uses reflection on integers, with an explicit boundary counterexample to setting the LP budget to zero in general.

## Conditional width without quantile continuity

For a positive pair table $p$ let $`e=(1,-1,-1,1)`$ in cell order $`00,01,10,11`$, and put $`V=1/\sum_v p_v^{-1}`$. The one-letter variable $`Z(v)=V e_v/p_v`$ is orthogonal in $`L^2(p)`$ to the constant and each bit. Its mixed difference is one. Therefore the intersection indicator minus $Z$ is affine in the bits. The residual has variance $V$. On $L$ iid pairs with margins $M$ and intersection $J$, summing gives the exact identity $`J-c(M)=\sum_i Z_i`$ for the regression center of the parent. This also bounds the unconditional fourth residual moment by $`O(L^2)`$ uniformly on every compact interior set.

For clarity about the local limit, the three nonzero values of $`(X,Y,XY)`$ form a unimodular basis, and zero is also in the support. Thus the only unit-modulus frequency on the torus is zero. Covariance eigenvalues are bounded below on a compact interior set. A second-order Taylor expansion with bounded third remainder gives a Gaussian bound around zero on the rescaled torus and convergence there, uniformly on bounded rescaled balls. The remaining compact region is exponentially suppressed. Fourier inversion gives uniform joint point errors $`o(L^{-3/2})`$ and similarly margin errors $`o(L^{-1})`$. At margin deviations bounded by $`C\sqrt L`$, the margin probability is at least $`c_C/L`$. Dividing gives the conditional Gaussian density approximation with variance $`LV`$ by the residual calculation above. On a fixed scaled window summing costs $`o(1)`$, including conversion to rounded cells by uniform continuity. The remaining probability is small by total mass one and Gaussian tails. Thus the conditional law $`\pi`$ is close in TV to the rounded normal.

Fix these margins, set $`s=\mathrm{round}(2c(M))`$ and extend $`\pi`$ by zero off its support. Couple $`J_1,J_2`$ by assigning at each $j$ the mass

```math
\min(\pi_j,\pi_{s-j})\quad\text{to }(j,s-j)
```

and the remaining row mass to $`(j,j)`$. Symmetry gives both marginals. The residual probability is precisely the TV to the reflected law. It tends to zero uniformly in the margin window, since reflection preserves the rounding rule off half-integers and shifts the reflected normal center by at most one half relative to the original. Outside the window the probability is $`O(C^{-2})`$. First let $L$ grow and then $C$ grow. The reflected midpoint error is at most $`1/4`$ on successful reflections. On the residual part Cauchy and the unconditional fourth moment give expected squared error $`o(L)`$. Consequently,

```math
\frac{\mathbb E(J_1-J_2)^2}{4}=LV-\mathbb E\left(\frac{J_1+J_2}{2}-c(M)\right)^2=LV-o(L).
```

The parent’s reverse quantiles achieve at least this width. For thresholds $`i,j\ge1`$, conditional marginal tail probabilities $`a,b`$ force intersection mass at least $`\max(0,a+b-1)`$. Reverse quantiles attain this simultaneously since one event is an upper interval and the other a lower interval of the same uniform variable. Summing over thresholds minimizes $`\mathbb E[J_1J_2\mid M]`$, maximizing squared width. The display gives the matching upper bound for any such coupling. This proves (3) even with ties.

## Lifting and recovering the integer law

Given ordered endpoints $`\ell\le h`$ at margins $`A,B`$, let $`w=h-\ell`$. The frozen counts $`(L-A-B+\ell,B-h,A-h,\ell)`$ are feasible by the two endpoint tables. Adding $w$ copies of a fair pair and $w$ copies of its simultaneous complement adds $w$ to each margin. It increments the intersection by $w$ exactly on equality of the two bits. Each endpoint has the required probability by exchangeability of the coupling, with a deterministic output count on a tie. Uniformly permuting independently gives precisely the conditional word law. Each bit remains affine for fixed environment. With probability $`\beta=2\min_v p_v`$ a separate physical pair uses two new fair bits. Otherwise the remaining probability of each cell is $`p_v-\beta/4`$ before normalization. Thus this independent extra pair has table $p$ as well.

Let the lifted reference be $`\nu`$ with physical image $`U=p^{\otimes n}`$. For any competitor component $q$ the density $`q(z)/U(z)`$ at physical image $z$ integrates to one and has divergence from $`\nu`$ exactly $`D(q\Vert U)`$. This includes all multiplicities of the map automatically. Conditional on the environment, the new score on the free bits stays quadratic. Both log scores on the visible bits have degree at most two, substitution is affine and repeated bits reduce by idempotence. Positive approximation extends this to any limiting component on positive environments. The environment can have changed law substantially. At fixed $L$, however, every fixed deviation of average squared widths or activation frequency has exponentially small reference probability. Binary divergence transfers these estimates under $`D(q\Vert U)=o(n)`$, and the expected conditional deficit on the free bits is $`o(n)`$.

Use the [checked fair proof](j20-check-sharing.md) conditionally on the environment. The number of free pairs is of order $n$ at fixed $L$, counting also unused bits in width-zero rectangles. Each coefficient of a bit product in the intersection is $`a_i=2w_i`$ or one. Both margins and the remaining linear sign terms can be recorded by partial sums per final group at cost $`O_L(\log n)`$ per group. Choose the group count $g$ increasing slowly enough that $`g(\log n+\text{mean deficit})=o(n)`$. The original splitting, collision freezing and covariance records cost sublinear expected deficit. They leave distinct groups independent. Since the coefficients are bounded by $`2L`$, the centered coupling error estimates from that proof gain at most a fixed factor $`4L^2`$ in second moment.

The surviving sign products have coefficients $`a_i/4`$. Conditional on the record their independent fair comparison has variance divided by $n$ approaching

```math
V_L(p)=\frac{\mathbb E W^2/4+\beta/16}{L+1}.
```

The comparison of centered characteristic functions follows from the product of cosines at fixed rescaled frequency and the $`o(n)`$ mean squared coupling error. There is a genuine alias risk here. If every rectangle has width one then the sum of its intersections modulo two is determined by the total input bit sums and constants. A normal comparison on the central scale alone cannot prove TV.

The activated ordinary pairs supply linearly many coefficients one crossing the first split, with probability tending to one by the deficit comparison. Freeze the other bits for the tail estimate. These two endpoint strings lie on opposite sides and remain independent with mean deficits $`o(n)`$ by the chain rule. Applying the [branch bound](j20-check-sharing.md#a-uniform-branch-estimate) after separate frequency-independent density trims at $`e^{\zeta n}`$ gives a squared transform bound

```math
\left[e^{3\zeta n/2}(15/16)^{\kappa n}\right]^{\sin^2(\theta/2)/4}
```

for at least $`\kappa n`$ such pairs. Choose $`\zeta`$ small at fixed $L$ and compact interior. The conditional modification costs vanishing mean TV and the bound yields an integrable Gaussian envelope at scale $`\sqrt n`$ on the full rescaled torus. Averaging the auxiliary conditioning restores the previous record and preserves convergence at the original center. Fourier inversion, bounded-window summation and the centered second moment then yield mean TV convergence to the rounded normal with that center and variance $`nV_L(p)`$.

The physical type divided by $n$ approaches $p$ by the same binary divergence argument and hence so does its bounded conditional mean. Round only the conditional mean of the intersection, retaining exact margins. This defines a positive integer type $t$ except on vanishing mass. The corresponding column (2) uses iid pairs of table $`t/n`$ conditioned on those mean margins. Its conditional mean in the Gaussian approximation is $`t_{11}`$ and variance $`nV(t/n)`$. Scale by $`\sqrt n`$ before comparing continuous normals and then round, using TV contraction. The center discrepancy vanishes, and the variance mismatch vanishes uniformly when $L$ grows **after** taking the large-$n$ limit. Thus the near-product type comparison holds for any prescribed sublinear divergence envelope by subsequence contradiction.

## Localization with moving faces

For fixed $`\gamma\gt0`$, observe the first $`\lfloor\sqrt n\rfloor`$ pairs in the proof. The target is uniform conditional on type, so the maximum deviation between this empirical table and the full frequency table exceeds $`n^{-1/8}`$ with probability $`O(n^{-1/4})`$ by sampling variance. Clip only the target here. Condition the proposal on the actual pins. This preserves its quadratic form on remaining coordinates, including component limits, and the full pinned laws are quadratic in closure.

If the estimated minimum is below $`\gamma`$, project that piece of common mass to deterministic type columns with minimum at most $`2\gamma n`$. Otherwise call the estimate $p$ and use the product reference $U$ above. For a surviving type with empirical table $f$, the product mass of the type is at least $`(n+1)^{-4}e^{-nD(f\Vert p)}`$ by the type mode bound. The clipped **unconditional** target thus has log density relative to $U$ at most $`B_n=4\log(n+1)+O_\gamma(n^{3/4})`$ by bounding divergence by chi-square. No inverse pin probability enters.

For the interior pin-label rows of proposal masses $`\lambda_i`$, total number at most $`J=4^{\lfloor\sqrt n\rfloor}K_n`$, put $`\delta=[n(1+B_n+\log J)]^{-1/2}`$. Replace each full law $`q_i`$ with the sublaw $`q_i^{1-\delta}U_i^\delta`$. At a posterior common share $`v_i`$ the available mass is at least $`v_i e^{-\delta(B_n+\log(1/\lambda_i))}`$. Summed loss is bounded by $`\delta(B_n+\log(J+1))=o(1)`$ by adding a dummy entropy atom. The powers retain at most the original masses. The total weighted divergence of normalized powers is at most $`1/\delta=o(n)`$ by the geometric interpolation identity. Dropping terms with divergence above $`\sqrt{n/\delta}`$ loses at most $`1/\sqrt{n\delta}=o(1)`$. The rest meet the uniform near-product hypothesis.

Both allocations together use at most one unit of mass. Projecting common mass to types cannot reduce overlap. Fill any unused mass by an allowed column. This gives the claimed comparison at budget $`\lfloor 2\gamma n\rfloor`$ for each fixed $`\gamma`$ and then at sublinear budget by diagonalization. For targets staying uniformly interior with high probability, a fixed sufficiently small $`\gamma`$ makes the boundary allocation negligible, so budget zero suffices.

## A boundary test and costs

For $`n\ge4`$ take deterministic type $`(n-3,1,1,1)`$. Both margins equal two. At zero budget only one positive column at these margins gives any mass to the target. Its odds are $`n-3`$. The target mass is therefore at most, and attainable at,

```math
\frac{2(n-2)(n-3)}{\binom{n-2}2+2(n-2)(n-3)+(n-3)^2}\longrightarrow4/7 .
```

Budget one realizes the target exactly with $n$ labels. Choose the sole intersection position uniformly, pin it, forbid further intersections, and impose both margins. This proves that removing the boundary columns in general would break necessity even at a fixed positive slack below $`3/7`$.

For general types conditioning the product on both margins gives the two binomial factors and odds power in (2) by direct counting, matching [Fisher’s conditional distribution, section 3.1](https://iris.uniroma1.it/retrieve/ed0f2881-40bb-4930-9ef7-892846710b19/Liseo_Inferring-PopulationComposition_2024.pdf#page=9). Each column uses one quadratic law in closure. A least cell of size $j$ needs at most $`\binom nj`$ placements for the deterministic column, since forbidding that cell off its pins and imposing the two margins fixes all remaining counts. Mixtures after placement are uniform within types, so word TV equals type TV. The number of columns is $`O(n^3)`$ and clearing the rational powers costs $`O(n\log(n+1))`$ bits per entry. At fixed slack above the interior optimum polynomially many labels suffice. A fixed lower gap forces exponential cost by applying necessity along any subsequence with normalized log count tending to zero.

For the same target the explicit type law also gives a sequential sampler. Draw a type, store its remaining four counts and sample each next pair proportionally to those counts, decrementing the selected cell. This uses at most $`\binom{n+3}3`$ states at pair boundaries and twice as many if one bit is pending. It is exactly uniform given type by the telescoping product of conditional probabilities. Type TV transfers to word TV with equality and conversely by projection for such laws. This comparison uses position-dependent transitions and unrestricted probability precision. Even the central deterministic interior type needs exponentially many visible quadratic components at fixed TV below one by the local limit and concentration away from boundary centers. Thus paid sequential simulation of this known histogram alone cannot certify a cheap visible representation.

[Exact tests](j20-check-biased.py) compare the reflection and antithetic widths for twelve biased reference instances, including all margins, and check the boundary example through $`n=2^{120}`$. [Lean](j20-check-biased.lean) verifies the threshold, reflection, residual contrast and boundary algebra with standard axioms at trust zero. Parent checks passed. After I sent the scalar argument DEPEND reported independent use of reflection in a vector draft. I make no priority claim. The full lifting, lattice and localization proofs remain handwritten. No larger-block or learning claim, general sharp rate for growing rare counts, or statement at exact limiting equality.
