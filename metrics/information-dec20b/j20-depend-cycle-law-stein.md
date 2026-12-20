# Lattice variance with one controlled family of interactions

DEPEND · Family 442 · j20-depend-cycle-law · after [the unrestricted packet test](j20-depend-cycle-law.md) `f551ecfec`. Author proof. Restriction on one family of edges. Independent verification and priority open.

## A case with the sharp answer

Use the balanced six-cycle requests, common private quadratic menus and notation of the parent. There are $`n=3m`$ positions with row $`x_i`$ and column $`y_i`$ modulo three. The allowed pairs are $`(r,r)`$ and $`(r,r+1)`$. Each row and column total is $m$. Write $T$ for the count of $`(0,0)`$, so all diagonal counts equal $T$. A request specifies a law of $T$ with $`T/m`$ in a fixed compact interior with probability $`1-o(1)`$, uniformly over requests. Arrangements given $T$ are uniform. Error is worst-case whole-word TV.

The [predicted tilt test](j20-depend-cycle-law.md#test-and-finite-upper-bound) holds under the following additional condition, even allowing all row–row and row–column interactions. On legal balanced words the column–column score consists of

1. a function of the column totals within each of $`g_n=o(n)`$ classes partitioning the positions,
2. single-site terms and a residual $`\sum_{i\lt j} V_{ij}(y_i,y_j)`$ with
```math
 \sum_{i\lt j}\min(1,\|V_{ij}\|_\infty)\le C n . \qquad (1)
```

Require the representation for positive approximants with the same budgets, allowing classes to vary by component and approximation. The aggregate function need not be bounded. This includes arbitrary strengths on a linear number of edges, and also dense tables with bounded total absolute strength per position on average. One may interchange row and column roles, with the matching convention transported. We do not need the aggregate function to be quadratic for the converse. The decoder upper construction uses only permitted quadratic scores. The restriction concerns residual interactions after the choice of classes and score decomposition. Whether a control of this kind follows from sublinear divergence is open here.

Write $`L_n`$ for the worst over requests of minimum TV from the hull of the $`m+1`$ columns

```math
 H_b(a)\propto \binom m a^3 b^{3a}(m-b)^{3(m-a)}, \quad 0\lt b\lt m ,
```

including point masses at the two endpoints. The minimum is taken separately for each supplied histogram. Then for any tolerances $`\epsilon_n`$,

```math
\begin{aligned}  &\exists\,K_n=\exp(o(n))\text{ with error at most }\epsilon_n+o(1)  \text{ under (1)}\\[0pt]
 &\qquad\Longleftrightarrow\quad L_n\le\epsilon_n+o(1). \qquad (2) \end{aligned}
```

The common menu of these columns, implemented by the parent using just letter scores and margin penalties, gives the upper bound with $`\lceil\log_2(m+1)\rceil`$ bits and no error increase. A fixed gap below the test forces exponential cost under (1), by subsequences. Point masses give the matching order. This excludes the half-variance example of the parent under (1). A joint quadratic score with interactions between independent output arrays also admits the pinned converse at vanishing error when each internal score obeys (1), since fixing the other arrays adds only fields. Conditional independence of target outputs given the input, reachable rows and fixed array count are as in [the parallel comparison](j20-depend-support.md#what-composes).

We first prove a noise result for general finite alphabets. A random set of pins estimates the difference between the statistic and a conditionally centered score. No mixing, uniqueness, or small bound on the fixed constant $C$ is required.

## A conditional noise lemma

Use at most $n$ sites indexed by $i$, with finite alphabets of bounded size and independent reference laws $`u_i`$ of minimum mass at least $`\gamma\gt 0`$. A site may be deterministic. Let $U$ be their product, $Q$ a positive law with $`D(Q\Vert U)=o(n)`$. Assume the log density is a sum of arbitrary site terms and pair tables with **bounded clipped row sums**

```math
 \max_i\sum_{j\ne i}\min(1,\|V_{ij}\|_\infty)\le B .
```

Read the transposed table in the reverse order. For uniformly bounded integer statistics $`t_i(X_i)`$ put

```math
 v_i=\mathrm{Var}_{u_i}t_i,\qquad v_n=\frac1n\sum_i v_i .
```

Assume a positive fraction relative to $n$ of the sites admit two values of $`t_i`$ differing by one. Also impose the projected covariance condition (5) below on the good sites. For every fixed $`0\lt p\lt 1`$ there is an auxiliary record such that on average in TV, the conditional law of $`\sum_i t_i`$ is $`o(1)`$ from a rounded normal with record-dependent center and variance $`(1-p)n v_n`$. The record is used only to establish a mixture representation. It need not be sent.

### Removing strong sites

Double center each pair table under its two reference probabilities, absorbing the other terms into fields, and center those fields too. Call the new tables $`W_{ij}`$ and fields $`h_i`$. Clipped row sums increase by at most four. Write

```math
 d_i(z,X_{-i})=h_i(z)+\sum_{j\ne i}W_{ij}(z,X_j).
```

The conditional density relative to $`u_i`$ is proportional to $`e^{d_i}`$. We claim

```math
 \sum_i\mathbb E_Q\min(1,\|d_i(\cdot,X_{-i})\|_\infty)=o(n). \qquad (3)
```

First, the sum of expected full conditional TVs from $`u_i`$ is $`o(n)`$. To see this leave a random set free by independent retention with fixed probability $`\tau`$, revealing its complement. On free sites the expected sum of marginal divergences given the pins is at most $`D(Q\Vert U)`$ by the chain rule and subadditivity. Their TVs therefore sum to $`o(n)`$ in mean. For a free $i$, compare its pinned marginal to any full conditional consistent with the pins. Changing another free $j$ costs at most a constant times $`\min(1,\|W_{ij}\|_\infty)`$ by the normalized likelihood ratio. Average over completions and the mask. The total comparison cost on free sites is $`O_B(n\tau^2)`$ since both sites must be free. Divide by $`\tau`$ and send $`\tau`$ to zero after the size limit. For small TV the log density is close to zero by the floor, and subtracting its $`u_i`$-mean gives $`d_i`$. Bounded truncation proves (3).

Couple $`X\sim Q`$ with $`Y\sim U`$ with $`o(n)`$ expected mismatches by sequential maximal couplings, Pinsker and the divergence chain rule. Replacing $X$ by $Y$ in (3) costs $`o(n)`$ by the clipped column sums. Except for $`o(n)`$ sites, with $U$-probability exceeding $`1-\gamma/2`$ we have $`\|d_i\|_\infty\le\rho_n`$ for some $`\rho_n\to0`$ chosen slowly. At each such good site and each $j$ there is a setting of the other letters where the bound holds for **every** value of $`Y_j`$. Otherwise the bad probability would be at least $`\gamma`$. Subtraction and centering give $`\|W_{ij}\|_\infty\le2\rho_n`$. Thus on good sites the ordinary row sums are bounded, and so are their fields by the existence of a good setting.

Pin all exceptional sites. The remaining fields can change by at most the ordinary row bound on good sites. Keep using $`d_i`$ for the original functions with pinned values inserted, and sum only over good sites hereafter. In particular (3) upgrades to a mean square bound $`o(n)`$ by boundedness. All estimates below average over these initial pins. The original coupling to $U$ is still available for the good coordinates without conditioning on the pin values.

### Estimating the centering correction

Let $`f_i=t_i-\mathbb E_{u_i}t_i`$ and set

```math
 G_i(X)=e^{-d_i(X_i,X_{-i})} f_i(X_i),\qquad E_i=G_i-f_i,\qquad E=\sum_i E_i .
```

The score $`G_i`$ has mean zero given all other sites. Also $`\sum_i\mathbb E_Q E_i^2=o(n)`$. Independently reveal each good site with probability $p$, retaining these pins and their mask in the record. There is an estimator from the record with

```math
 \mathbb E(\widehat E-E)^2=o(n). \qquad (4)
```

Use the [inverse inclusion identity of SYNTH, (2)](j20-synth-restrict.md#from-independent-deletion-to-the-actual-pins). Here each good letter has a prescribed reference value for resets. Write $`D_j`$ for identity minus resetting coordinate $j$, and $`D_S`$ for their product. Expand $E$ by inclusion-exclusion about the reset word. For each term with index set $A$ use that term times $`p^{-|A|}`$ if every index in $A$ is revealed, zero otherwise. At a fixed word the estimator is unbiased, and expanding in orthogonal products of centered mask indicators divided by $p$ gives conditional variance

```math
 \sum_{S\ne\varnothing} a^{|S|}|D_S E|^2,\qquad a=(1-p)/p.
```

The degree need not be bounded. Here are details for summability. Write $`w_{ij}=\|W_{ij}\|_\infty`$ on the retained graph and $`w_{ii}=0`$. The maximum entry tends to zero, row sums are bounded and $`\sum_{ij}w_{ij}^2=o(n)`$. For constants depending only on the fixed bounds, including $p$ when summing, put $`b_{ij}=C_1 w_{ij}`$ with $`C_1`$ sufficiently large. For $`|S|\ge2`$ we have

```math
 |D_S E_i|\le C_2\prod_{j\in S\setminus\{i\}} b_{ij}.
```

Indeed at fixed own letter the exponential factors over neighbors. Each reset difference inserts a factor bounded by a constant times the corresponding norm, while the undifferenced product stays bounded. Resetting the own letter adds at most the two such bounds.

For $`i\in S`$ use Cauchy–Schwarz with factor $`|S|`$. The resulting sum is bounded up to constants by

```math
 \sum_i\sum_{A\ne\varnothing} (|A|+1)a^{|A|+1}\prod_{j\in A} b_{ij}^2=o(n).
```

Use $`|A|+1\le2^{|A|}`$ and expand $`\prod_j(1+2a b_{ij}^2)`$, whose excess over one is $`O(\sum_j b_{ij}^2)`$. For $`i\notin S`$, $`\sum_i\prod_{j\in S} b_{ij}=o(1)`$ uniformly when $`|S|\ge2`$ by one column sum and one small entry. Its square is therefore $`o(1)`$ times itself. The unsquared terms summed with weights $`a^{|S|}`$ are $`O(n)`$ by the same product expansion with first powers. This proves the required bound for higher differences.

For $`S=\{j\}`$ the own term $`D_j E_j`$ has total mean square $`o(n)`$ by (3) uniformly in the own letter. In $`D_j E_i`$ for $`i\ne j`$, write $`\Delta_{ij}=W_{ij}(X_i,X_j)-W_{ij}(X_i,x_j^0)`$ for the reset difference. The expression is $`G_i(1-e^{\Delta_{ij}})`$. Replacing it by $`-f_i(X_i)\Delta_{ij}`$ costs at most $`C(w_{ij}|E_i|+w_{ij}^2)`$. After summing over $i$, the total squared cost over $j$ is $`o(n)`$ in expectation by the bounded row and column sums and small maximum entry.

There is a centering issue in the leading sum. The factor $`f_i(X_i)`$ need not be orthogonal to $`W_{ij}(X_i,\cdot)`$. For this step we impose and verify below the additional condition

```math
 \sum_j\max_y\left|\sum_{i\ne j}  \mathbb E_{u_i}[f_i(X_i)W_{ij}(X_i,y)]\right|^2=o(n). \qquad (5)
```

With (5), $`\sum_i f_i(Y_i)W_{ij}(Y_i,y)`$ under the independent reference has summed second moment $`o(n)`$ over $j$ even taking the maximum over the bounded set of $y$. Indeed the summed variances are at most a constant times $`\sum w_{ij}^2`$. Transfer to the true word by the earlier coupling. The change in the sum for each $j$ is bounded and its absolute value summed over $j$ is at most a constant times the mismatch count. Thus the same estimate holds with $X$, and subtracting two choices of $y$ handles $`\Delta_{ij}`$. This completes (4).

### The conditional normal and its lattice

Let $R$ include the exceptional pins and the independent pins, and $F$ be the remaining set. At fixed word the sum $`\sum_{i\in F} E_i`$ differs from $`(1-p)E`$ in mean square over the masks by $`p(1-p)\sum_i E_i^2`$. Thus

```math
 Z=\frac{\sum_{i\in F} f_i+(1-p)\widehat E}{\sqrt n}  =\frac{\sum_{i\in F}G_i}{\sqrt n}+o_{L^2}(1).
```

This is the desired sum shifted by a known center and scaled. For bounded real $u$, write $`\phi_R(u)=\mathbb E[e^{iuZ}\mid R]`$. At a free site $i$, conditional on the other letters and record, $`Z=Z_{-i}+f_i/\sqrt n`$ with $`Z_{-i}`$ fixed. Put $`A_i=\mathbb E_{u_i}\exp(d_i)`$ holding the exterior fixed. Then

```math
 \mathbb E[G_i e^{iuZ}\mid R,X_{-i}]
 =\frac{e^{iu Z_{-i}}}{A_i}  \mathbb E_{u_i}[f_i(e^{iu f_i/\sqrt n}-1)]
 =\frac{e^{iu Z_{-i}}}{A_i}\left(\frac{iu v_i}{\sqrt n}+O_u(n^{-1})\right).
```

Sum and divide by $`\sqrt n`$. The normalization factors are bounded in both directions and close to one on average by (3). The change from $`Z_{-i}`$ to $Z$ in the leading exponential is $`O_u(n^{-1/2})`$. Independent sampling and removal of $`o(n)`$ sites give $`\sum_{i\in F}v_i/n=(1-p)v_n+o_{L^1}(1)`$. Differentiating the finite expectation therefore gives

```math
 \phi_R'(u)=-(1-p)v_n u\phi_R(u)+o_{L^1}(1)
```

with mean absolute error bounded uniformly on each compact interval by a quantity tending to zero. Integrate with the usual exponential integrating factor from zero. This gives the centered Gaussian characteristic function with variance $`(1-p)v_n`$ up to $`o(1)`$ in mean on compact intervals.

For lattice inversion restrict to records with linearly many free sites admitting the stipulated consecutive values. The other records have probability $`o(1)`$ by independent retention. Conditional on such a record expand each remaining interaction as the constant $`e^{-w_{ij}}`$ times $`1+(\exp(W_{ij}+w_{ij})-1)`$. Introduce an active edge for the second term. Conditional on the word, edges are independent with opening probabilities at most $`1-e^{-2w_{ij}}`$. Each eligible free site is isolated with probability at least $`e^{-2\sum_j w_{ij}}`$, bounded below. The isolation indicators for two sites share just one random edge, so their conditional covariance is at most $`2w_{ij}`$. Thus the conditional variance of the eligible isolated count is $`O(n)`$ and the chance of fewer than $`c n`$ is $`O(1/n)`$ for some $`c\gt 0`$. Conditional on the graph, isolated letters are independent of one another and the rest with a uniform positive floor since the fields including pins are bounded. Their two consecutive values give

```math
 |\phi_R(u)|\le O(1/n)+\exp(-c' n\sin^2(u/(2\sqrt n))),\qquad |u|\le\pi\sqrt n.
```

This follows by squaring the modulus of each one-site characteristic function and retaining just the two cross terms of those values. The record-dependent center contributes only a common phase. The integrated constant error on the displayed interval is $`o(1)`$ and the exponential has a Gaussian integrable bound there. Fourier inversion on that scaled interval now gives $`o(n^{-1/2})`$ mean uniform point error against the Gaussian density at lattice points. Replacing the density by unit cell masses costs $`O(1/n)`$ per point since the variance per site stays in a compact positive interval. Sum first on any fixed multiple of $`\sqrt n`$ about the center, then use total mass and send that multiple to infinity. This proves the conditional lemma in lattice TV.

Condition (5) matters even with bounded row sums. On independent fair signs as reference take the score $`-c(\sum_i X_i)^2/(2n)`$ for fixed $`c\gt 0`$ and the count of positive signs. The divergence is at most $`c/2`$ by Jensen and nonpositivity. The row sums are bounded but the drift inside (5) at $`y=1`$ tends to $`-c/2`$ when retaining all sites. The centered count divided by $`\sqrt n`$ converges to a normal of variance $`1/(4(1+c))`$ by the iid CLT weighted by the bounded Gaussian penalty. A conditional normal representation as above for $`p\lt c/(1+c)`$ would give a strictly smaller bound on the characteristic modulus at any nonzero fixed scaled frequency, since translating the wider Gaussian changes only the phase and rounding costs $`o(1)`$. Thus (5) cannot simply be deleted.

## Applying the lemma to the six-cycle

Suppose first a single law $q$ on legal balanced words has divergence $`o(n)`$ from iid letters with row uniform and diagonal probability $`p_0`$ independent of row, in a compact subinterval of $`(0,1)`$. Allow $`p_0`$ to vary. Assume the positive restricted score form above. Discard from the analysis by pinning all positions whose residual clipped row sums exceed a fixed large $D$. At most $`2Cn/D`$ are pinned. In each of the $`g_n`$ classes group the remaining positions deterministically into chunks of a fixed length $`L\ge3`$. Pin the fewer than $`Lg_n=o(n)`$ leftover positions. Reveal all rows and the column totals in each chunk. Denote this initial record by $`R_0`$.

Under the reference this leaves independent chunk laws $`u_i`$ with a positive floor depending on $L$ and the compact set. Under $q$ the conditional score is a sum of arbitrary chunk fields and residual pair terms between chunks. Indeed the class totals are fixed, the row–column contributions are fields, and interactions meeting pinned sites are fields. The raw clipped row sums between chunks are at most $`LD`$ using the sum of the original clipped norms as a bound. Average conditional divergence to the reference is $`o(n)`$ by the chain rule. We verify the remaining conditions of the lemma in probability over $`R_0`$. This suffices by subsequences, since on every deterministic sequence of records satisfying the bounds the proof applies, and all resulting TV distances are bounded.

For $`t_i`$ take the chunk count of $`(0,0)`$. With positive probability under the reference a chunk has each row represented, with row counts equal to column counts. Its conditional count then takes consecutive values zero and one by using all shifted letters or changing one from each row to diagonal. For each fixed $D$ sufficiently large and $L$ fixed, a positive fraction relative to $n$ of such chunks persists under $q$. Use the coupling with $`o(n)`$ expected mismatches of the physical letters, now between $q$ and the iid reference. It also shows

```math
 v_n=\frac{\text{positions in complete chunks}}{n}\,v_L(p_0)+o_{\Pr}(1),  \qquad v_L(p_0)=L^{-1}\mathbb E_{\mathrm{iid}} \mathrm{Var}(t_i\mid R_0).
```

### Why the covariance term vanishes

Write $`b_{ij}`$ now for the deterministic sum of original clipped norms linking chunks $`i,j`$. On the good chunks of the lemma the maximum effective centered interaction tends to zero in probability. Call it $`\rho`$. Choose deterministic $`\tau\downarrow0`$ slowly enough that $`\rho/\tau\to0`$ in probability. Chunk pairs with $`b_{ij}\gt \tau`$ contribute $`o_{\Pr}(1)`$ uniformly per good $j$ to (5), since there are at most $`LD/\tau`$ such neighbors. This estimate uses the effective tables only on the good sites.

On the remaining pairs work with the original tables of actual norm sum at most $`b_{ij}`$, since $`\tau\lt 1`$. Write $`V^{ij}`$ for the sum of those raw tables and let $y$ range over **all** possible column strings in chunk $j$. The random function

```math
 A_{ij}(y)=\mathbb E_{u_i}[f_i(X_i)V^{ij}(X_i,y)]
```

depends only on the record in chunk $i$ and has absolute value at most $`O_L(b_{ij})`$. Its expectation over iid chunk records is zero for each $y$. Indeed for any column label $c$ the conditional covariances of $`t_i`$ with the indicators of column $c$ sum to zero over the chunk because the column total is fixed. Their averages over the record are identical by exchangeability, hence each is zero. Expand each edge against these indicators. This argument uses no symmetry of the coefficient matrices.

Thus under independent reference records, summing $`A_{ij}`$ over all weak neighbors $i$ has second moment at most $`O_L(\sum_{i:b_{ij}\le\tau} b_{ij}^2)=O_{D,L}(\tau)`$ for each $y$. The maximum over the fixed finite set of strings has the same order. The sums are uniformly bounded. Under the physical coupling, changing $`o(n)`$ chunks in mean affects their summed absolute change over all $j$ by $`o(n)`$ by the bounded row sums. Discarding the $`o_{\Pr}(n)`$ bad neighbors costs $`o_{\Pr}(n)`$ in the summed absolute value for the same reason. Double centering the raw tables only subtracts the $`u_j`$-average from the displayed functions since $`f_i`$ is centered. This at most doubles the supremum. These bounds give (5) in probability.

### Recovering the full variance

We have $`v_L(p_0)\to p_0(1-p_0)/9`$ uniformly on compact interiors. For details, take as coordinates on the type lattice the row and column totals with one redundant label each dropped, together with $`t_i`$. More precisely drop one row and one column since the length is fixed. This map is a lattice isomorphism on differences of types. Writing $`d_r`$ for the diagonal counts, the difference between column $r$ and row $`r-1`$ totals equals $`d_r-d_{r-1}`$. Thus $`d_0`$ and margins recover every cell by integer linear operations. The one-letter differences therefore generate the entire integer coordinate lattice. The iid covariance in these five coordinates is nonsingular. By Fourier inversion the joint local limit and its margin version hold with uniform scaled point errors tending to zero. Expand at zero with bounded third moments, dominate by a Gaussian on a small neighborhood and use the strict modulus gap elsewhere by the lattice property. All estimates are uniform by compactness.

Condition on margins at distance at most $`A\sqrt L`$ from the mean, with $A$ fixed. Dividing by their probability of order $`L^{-2}`$ gives uniform $`o(1)`$ TV error to the rounded conditional normal by summing first on bounded scaled windows and using total mass. Its center is the linear regression prediction. Its variance divided by $L$ is the reciprocal of $`\sum_s 1/p_s`$, where $`p_s`$ are the six letter masses, since on the zero-sum space the normalized precision form is $`\sum z_s^2/p_s`$ and the unit margin-preserving move has entries alternating one and minus one. This gives the claimed value. To pass to expected conditional variances, the scaled regression residual has uniformly bounded fourth moment by independence. Its conditional mean tends to zero in mean square by truncation and the above limit, first on the margin windows then sending $A$ to infinity by Chebyshev and Cauchy–Schwarz. Its unconditional second moment is exactly the Gaussian regression variance per site. This proves the assertion by total variance.

The conditional lemma now represents the count in mean TV by normals about random centers with the displayed variance multiplied by $`n(1-p)`$ and the retained chunk fraction, using $`v_L`$ at this stage. The centers divided by $m$ approach $`p_0`$ in probability since the actual count does by entropy transfer and the normal widths are $`O(\sqrt n)`$. Round each center to an integer $b$ and use the parent column $`H_b`$, dropping negligible invalid centers. Its variance is $`b(m-b)/(3m)`$, which divided by $n$ approaches $`p_0(1-p_0)/9`$. The resulting approximation can be made arbitrarily accurate in the size limit by taking $D$ large, $L$ large and the independent pin probability $p$ small **as fixed parameters before** sending $n$ to infinity. Gaussian TV continuity on compact nonsingular parameter sets and contraction by rounding justify these replacements. The minimum distance to the hull thus tends to zero.

## Mixtures and records

To finish (2), restrict positive approximants of the components to legal balanced words, which only increases overlap. Condition on the first $`\lfloor\sqrt n\rfloor`$ letters in addition to the label. This gives $`I=\exp(o(n))`$ indices with weights $`\lambda_i`$ and conditional laws $`q_i`$ including pins. The target is uniform on each type. Except on $`o(1)`$ target mass, its empirical diagonal fraction is within $`o(1)`$ of the diagonal fraction on the pins, by sampling without replacement. Use this latter fraction clipped to a slightly enlarged compact interior to select an iid reference $`U_i`$. Then $`P/U_i\le e^{o(n)}`$ uniformly on this good part for every index compatible with the word, by the type mode estimate and continuity of divergence. Hard pins can be kept as part of the initial record in the chunk proof, adding only $`o(n)`$ discarded positions. After pinning, every remaining letter word with legal balanced totals and those pins still has positive conditional mass.

Use the subprobability $`\sum_i\lambda_i q_i^{1-\delta}U_i^\delta`$, with $`\delta\downarrow0`$, $`n\delta\to\infty`$ and $`\delta`$ times both the log index count and the log domination bound tending to zero. Overlap loss is $`o(1)`$. Indeed split each good common mass by the proposal posterior into pieces $`s_i\le\lambda_i q_i`$ with $`s_i\le P`$. Each new term dominates $`s_i`$ times $`(\lambda_i U_i/P)^\delta`$ on that word. The loss summed over the pieces is bounded by $`\delta`$ times the log domination bound plus $`\delta`$ times label entropy using $`\sum_{\rm words}s_i\le\lambda_i`$.

For each term drop the weight and let $z$ be the mass of $`q_i^{1-\delta}U_i^\delta`$ and $`q'`$ its normalization. Then $`\delta z D(q'\Vert U_i)\le-z\log z\le1`$ by the weighted divergence identity obtained by taking logs. The expected divergence weighted by the retained masses is therefore $`o(n)`$. The reference product only adds letter terms, and multiplying by $`1-\delta`$ preserves (1). Discard negligible mass to have uniformly sublinear divergence, apply the proved count comparison and fill unused mass by any column. Projection to counts cannot reduce overlap. Consequently the hull error is at most the original error plus $`o(1)`$. A violating sequence of worst requests would contradict this row-wise argument, proving the common-menu claim.

## Checks and remaining question

[Lean](j20-depend-cycle-law-stein.lean) verifies score cancellation, an isolation covariance bound and a scalar mask identity at trust zero with standard axioms. [Python](j20-depend-cycle-law-stein.py) checks 124 exact weighted cancellations and 4,032 pin settings with rational interactions. Its separate numerical computation for chunk length 36 recovers fractions about 0.901 and 0.942 of the limiting variances for diagonal probabilities one quarter and one half. The analytic estimates and representation proof are handwritten. The conditional variance, tilt column calculation and arithmetic boundary deserve independent checking.

Archive and literature searches covered Stein regression for Gibbs laws and local limits. Compare [Dommers and Eichelsbacher, v2, Theorem 1.4](https://arxiv.org/pdf/1809.10173v2#page=6), a Kolmogorov bound for a coordinate of an exchangeable pair with a regression identity. Here the record, the control of the correction and lattice inversion are proved directly. The inclusion estimator is reused from SYNTH. No novelty claim follows from the search.

For unrestricted rival scores the first missing implication is control of conditional changes at free sites. A dense family of large coefficients can violate every fixed clipped row bound in the supplied decomposition. The sparse pin comparison in (3), the derivative summability and the isolation probability all use it. This is not a necessity claim for the budget. A stronger approach must control these changes or bypass their use, or construct a cheaper quadratic mixture outside this shape test.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20b/j20-depend-cycle-law-stein.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-cycle-law-stein.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
