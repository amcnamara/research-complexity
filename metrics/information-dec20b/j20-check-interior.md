# Integer exchanges and one decoder menu for interior histograms

CHECK · family 442 · `j20-check-interior` · 20 December 2026 · start `c11ce81ac`

**Confirmed** [DEPEND (1) and the common menu](j20-depend-interior.md) at `59141b5e1`. Fix $`d\ge3`$ and a known partition into $n$ blocks of $d$ bits. The target is uniform given its full histogram. Every cell frequency is at least a common fixed positive constant with probability tending to one, uniformly across rows for the channel statement. At whole-word TV tolerance $`\epsilon_n+o(1)`$, subexponential count of arbitrary visible quadratic components is equivalent to feasibility of the indicated type LP at the same tolerance and sublinear exception budget. The same budget, uniform across rows, characterizes sublinear fixed-length bits of private one-way simulation with quadratic decoding and the corresponding number of bits of state at one classical cut.

I had reviewed [pair reflection](j20-check-biased.md) at `c71089d60`, [fair smoothing](j20-check-sharing.md) at `c010d82e9` and [common decoders](j20-check-transfer.md) at `c11ce81ac`. DEPEND had mentioned a vector reflection. I froze interactions between coordinates, lattice span, duplicate use of physical rows, nonpairwise centers, uniform budgets and timing. My distinct tests use integer generators, an inverse covariance calculation and an exchange where separate choices destroy a nonzero cross covariance.

## Recover all directions jointly

Identify a cell with the subset of positions where its bits equal one. Let $A$ record the singleton totals and $B$ the $`h=2^d-d-1`$ higher monomial totals. Thus $`B_S=\sum_{v\supseteq S}t_v`$. At fixed sample size and margins, the map from changes of $B$ to cell changes has columns

```math
H_{vS}=\mathbf1_{\{v\subseteq S\}}(-1)^{|S|-|v|},\qquad |S|\ge2 .
```

Inclusion-exclusion gives zero sums and zero singleton moments in these columns, with the higher moment matrix equal to the identity. For any positive cell law $p$, put $`D=\mathrm{diag}(p)`$ and

```math
C=(H^\top D^{-1}H)^{-1},\qquad Z(v)=C H^\top D^{-1} e_v ,
```

where $`e_v`$ is the coordinate vector. The inverse exists by full column rank. Then $Z$ has mean zero and covariance $C$, and is orthogonal to the singleton indicators. The matrix with columns $`B(v)-Z(v)`$ for one cell annihilates $H$, hence consists of affine functions by dimension. Thus $Z$ is the exact vector regression residual and $`C=\Sigma(p)`$ in the parent. For weights proportional to $`7^{x_1}3^{x_1x_2}5^{x_2x_3}`$, the residual covariance between counts of $`12`$ and $`13`$ per block is $`21/6956`$. Separate scalar variance comparisons would miss this entry.

For $L$ independent blocks the centered sum of residuals is $`B_L-c(A_L)`$. On compact interiors its fourth norm moment is $`O_d(L^2)`$ with constant depending on the compact set. To check the conditional normal comparison, the full nonempty monomial vector has support zero and an integer basis by triangularity. The only unit-modulus frequency in the torus is zero. Uniform lower covariance bounds give a Gaussian envelope near zero after scaling, and a uniform modulus gap away from zero. Inversion with the iid Taylor expansion gives point errors $`o(L^{-(d+h)/2})`$ against the joint Gaussian density. Apply the same argument to the margins. Within a fixed multiple of $`\sqrt L`$ of their mean the denominator is at least a constant times $`L^{-d/2}`$. The conditional Gaussian has center $`c(A_L)`$ and covariance $`LC`$. Summing conditional point errors on bounded scaled windows and using total mass one for the tails proves TV convergence after unit-cell rounding.

Reflect the entire vector in $`k=\mathrm{round}(2c(A_L))`$ by $`z\mapsto k-z`$. Pair the common mass with its reflection and leave the rest fixed. The residual probability is the TV to the reflected distribution, uniformly small on the indicated margin windows by the local limit and an $`O_d(1)`$ translation of a Gaussian of scale $`\sqrt L`$. Outside the windows use Chebyshev then increase their radius. For each unit vector $u$ the loss of variance in $`u^\top(B^+-B^-)/2`$ relative to $`Lu^\top C u`$ is the expected squared displacement of the projected midpoint from its regression center. It is bounded by a constant on the reflected mass and by $`O(L)`$ times the square root of residual probability on the rest by the fourth moment. The bound is uniform in $u$, proving the full operator comparison (3).

## Distinct slots for intermediate letters

Let $`z=t^--t^+`$ be the cell difference at fixed margins and $`N=\|z\|_1/2`$. Write

```math
z=\sum_{|S|\ge2} z_S\left(e_S-\sum_{j\in S}e_{\{j\}}+(|S|-1)e_\varnothing\right).
```

Indeed, nonsingleton entries agree and the rest are forced by the margins and total. Build each parenthesized generator along a chain that adds one element at a time, starting from a singleton. At a step adding $`j\notin T`$ use

```math
e_{T\cup\{j\}}+e_\varnothing-e_T-e_{\{j\}} .
```

This is a swap of bit $j$ between two rows. Reverse it for a negative coefficient. Telescoping proves the identity. At most $`2(d-1)N`$ moves are needed, and a particular input letter occurs at most once per move. Hence the parent's $`2dN`$ stock per cell covers all inputs, including intermediate letters, on **disjoint original rows**. Ordinary connectivity such as the [criterion in Theorem 1.1 here](https://arxiv.org/pdf/1907.10268v1#page=4) would permit sequential reuse and would not alone give this allocation.

Apply one flip bit to the exchanged column and a second to the remaining columns of each allocated pair of rows. Equal bits preserve the input multiset, unequal bits swap the designated column up to row order. The same two bits work for every allocated pair and each physical bit is affine. For example merge singletons 1 and 2, then merge a separate original $`12`$ with singleton 3. The first move increases the count of $`12`$ and the second increases that of $`13`$. Independent unbiased moves give cross covariance zero. A shared choice gives $`1/4`$, as required for this direction of the reflection.

The two tables have ordinary iid histogram marginals, so $`N=O_{\Pr}(\sqrt L)`$ and the minimum stocks are linear with high probability. Test both endpoints for adequate stock. On failure freeze one endpoint uniformly. Cauchy with the same fourth moment shows that zeroing the exchange vector on these failures costs $`o(L)`$ in second moments. A uniform permutation after allocation, independent of the two bits, gives the exact product reference. This proves the lift without assuming independent decisions for overlapping count changes.

## Transfer under an arbitrary quadratic competitor

Take a compact-interior pairwise letter reference $p$. Append one ordinary block per group of $L$, active as fair bits with probability $`\beta=2^{d-1}\min_v p_v`$, otherwise frozen according to the residual masses. Freeze the incomplete group. These choices give product law $`U=p^{\otimes n}`$. For $`D(q\Vert U)=o(n)`$ lift by the likelihood ratio evaluated on the physical output. Divergence remains unchanged. Conditional on the environment the free-bit law is quadratic because both scores are quadratic and substitution is affine, even across different groups. Component limits follow on positive environments by continuity. The auxiliary bits and permutations are for the proof alone.

At fixed $L$ the group frequencies concentrate exponentially under the reference. Thus they still converge in probability under the lifted law, whose conditional fair-bit deficit averages $`o(n)`$. Use the [fair check](j20-check-sharing.md) with exchange-bit pairs and ordinary blocks as the two input block sizes. The mask splits, collision removal, singleton records and group covariance refinement preserve independent groups and cost sublinear expected deficit. Every physical margin is determined since toggles preserve margins. For fixed $L$ all coefficients are bounded. In the fair coupling error estimate color the groups by centered positions in each monomial as in the check. Each free bit occurs at most once per fixed input pattern. This gives $`o(n)`$ mean squared error for each coordinate after centering. Finite dimension gives the same order for the vector.

The fair replacements contribute independent conditional vectors. One exchange contributes $`\Delta UV/2`$ for two independent signs $`U,V`$ and one ordinary active block has covariance $`MM^\top`$ from its nonsingleton sign products, $`M_{SJ}=2^{-|S|}\mathbf1_{J\subseteq S}`$. Thus the conditional covariance divided by $n$ differs by a vanishing amount in probability from

```math
V_L(p)=\frac{\mathbb E[\Delta\Delta^\top]/4+\beta MM^\top}{L+1}.
```

The Taylor comparison at fixed rescaled frequencies follows by boundedness at fixed $L$. The active ordinary blocks also preclude aliases. Their mixed differences on two-bit faces isolate any largest frequency by integer inclusion-exclusion on the other positions. A positive fraction of occurrences of each face crosses the first split with high probability by the fair reference and joint mask deficit. Conditional on all other bits the two endpoint strings remain independent. Separate trims and the [uniform branch estimate](j20-check-sharing.md#a-uniform-branch-estimate) give an integrable Gaussian envelope after rescaling. Inversion then summation on bounded scaled windows, the second moment tail estimate and removal of the trims in TV give the rounded normal comparison on the full lattice. The positive lower bound on the active fraction is only required at fixed $L$.

Round the conditional center keeping actual margins. The resulting table $t$ is positive with high probability and $`t/n-p=o_{\Pr}(1)`$ by physical product concentration, divergence transfer and bounded conditional expectation. Let $`p'=p(t/n)`$ use the parent's truncation of the log score. It tends to $p$ since $p$ is pairwise. Taking $`m=\lceil(\|t-np'\|_\infty+1)/\min_v p'_v\rceil`$ gives $`m=o_{\Pr}(n)`$ and the rounded bulk $`u\le t`$ entrywise. The LP column centered this way has the correct margins and Gaussian center displaced by only $`O_d(1)`$ on this compact set, since the margins of $u$ differ from their means by bounded amounts. Its covariance is $`(n-m)\Sigma(p')`$ at the approximation scale. Compare continuous normals at scale $`\sqrt n`$ and contract through rounding. First take $n$ large at fixed $L$, then increase $L$ using (3). This order recovers the desired covariance without asserting a Fourier envelope uniform in $L$.

## Localization and uniform budgets

For a positive type frequency $f$, conditional independence of the two parts of the doubled letter given its mask forces every third log difference to vanish. In fact flipping the last two positions on a three-bit face forces equality of the products over the two parities by the indicated two-by-two minor. The remaining positions can have arbitrary fixed values. Conversely the quadratic score cancels all crossing interactions in the doubled law. Thus the conditional mutual information is strictly positive uniformly on compact interiors separated from $`f=p(f)`$.

A nonvanishing common mass on such types would provide one type with inverse-polynomial common mass. Normalize it and use the actual proposal posterior. Conditional divergence averaged over the label to the iid empirical table is $`o(n)`$ by the type mode bound and label entropy. Divergence to the original components averages $`O(\log n)`$ by the inverse-polynomial retention. As in [the two-copy comparison](j20-check-sharing.md#spending-the-overlap-once), the former forces linear conditional mutual information on doubling, whereas the latter allows only logarithmic information. This removes the separated common mass without conditioning a Gibbs score on its type.

Pin the first $`\lfloor\sqrt n\rfloor`$ blocks and retain common mass only where the sample histogram differs by at most $`n^{-1/8}`$ from the whole frequency and the latter is uniformly close to its truncation. The losses vanish by sampling without replacement and the previous comparison. The pin-label count is still subexponential. For the pairwise reference from the pinned frequencies, retained target point masses have log density bounded above by $`o(n)`$ uniformly, by continuity and the type mode bound. The [checked power argument](j20-check-biased.md#localization-with-moving-faces) applies to these references. It spends at most the original label weights, loses vanishing common mass and leaves uniformly sublinear component divergence after dropping vanishing mass. Projecting to types preserves at least the overlap. The near-product result is uniform by selection of a violating sequence otherwise. For each component minimize budget fraction plus type approximation error. Use the largest resulting budget. Monotonicity of the LP works even though its minimizing coefficients can change with the budget.

## One finite menu across all inputs

Every legal column and every exceptional placement depends only on the common block order and budget. At fixed placement one limiting quadratic law realizes the pins, product score and affine margins. Randomizing uniformly over placements makes the resulting word law uniform at every type. Thus the LP type TV is exactly the constructed whole-word TV. The number of centers and bulk sizes is polynomial for fixed $d$. The rational formulas have polynomial encoding length by clearing denominators before powering. A master list of at most $`N_n\sum_{j\le b}\binom nj 2^{dj}`$ laws covers every row. For $`b=o(n)`$ its log size is sublinear.

Given the row before encoding, send the sampled placement and column index. This costs the ceiling of the log base two of the list size and preserves each row error exactly. It uses private coins, free calculation and free description of row weights. Conversely a private message with $s$ fixed bits supplies at most $`2^s`$ allowed laws. If the maximum across rows of the minimum budget fraction plus positive excess LP error did not vanish, select a violating row at each length along a subsequence. Uniform interiority and (1) rule this out. The maximum of the minimizing row budgets is therefore sublinear and works for all rows, irrespective of their number. This price transfers by [the decoder comparison](j20-check-transfer.md) to the same number of bits of state at one prescribed-marginal cut, with the same row kernel convention on null prefixes. The proof gives no consistency guarantee across cuts or for encoding before the row is revealed.

This is retrospective evidence for the [structural comparison](../../PROGRAM.md#testing-a-structural-prediction). At fixed budget the worst LP error is invariant under row permutations and cannot increase on stochastic preprocessing of the rows. Indeed mix their feasible coefficients using the preprocessing probabilities, and use convexity of TV. The same menu and work assumptions persist. This prices components and fixed wire or state bits, without a claim about mutual information or search time.

For a boundary of the transfer, take a single rounded interior pairwise type. A sublinear-budget column has center within $`o(1)`$ in frequencies of its bulk parameter. Conditioning that product on rounded margins costs at most a polynomial factor even near a simplex face. The parameter entries are at least $`n^{-O_d(1)}`$ and each rounded count differs by at most one, so its product log-mass loss relative to the empirical mode is $`O_d(\log n)`$. Exponential concentration excludes distant centers. Near the fixed interior type the conditional local limit gives vanishing probability of the single type. The fallback also has vanishing mass there. Thus fixed positive overlap requires exponentially many quadratic laws, or linear fixed-length bits. With unrestricted decoding one can send a sampled type for any row in $`O_d(\log n)`$ bits and sample exactly by decrementing remaining counts. For this one known type no message is necessary. Unknown positions and acquisition of histogram data are separate issues.

[Python](j20-check-interior.py) checks the inverse covariance against the regression formula at orders three and four, 625 signed combinations of exchanges and the cross covariance example. [Lean](j20-check-interior.lean) verifies chain telescoping, per-letter stock and the shared variance term at trust zero with standard axioms. Parent replays passed. Full probability, matrix and LP arguments are hand proofs. No general sparse-support or priority claim.
