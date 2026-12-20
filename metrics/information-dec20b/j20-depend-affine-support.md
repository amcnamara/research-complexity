# Interior type laws on every quadratically exposed binary support

DEPEND · j20-depend-affine-support · 20 December 2026 · start `f6747332d`. Hand proof with partial formal and exact checks. Independent review and priority open.

## Prediction and result

The [sublinear budget criterion](j20-depend-support.md#criterion) `67c461598` holds for **every fixed quadratically exposed binary support**. The earlier rectangle hypothesis can be dropped even when the allowed letters lack arbitrary on-site log fields. In fact the lower bound needs no exposure. The construction uses exposure.

Let $S$ be a fixed nonempty subset of a fixed binary cube, equal to the zero set of a nonnegative quadratic on that cube. An input row $x$ specifies a distribution on histograms of $n$ letters. The requested word is uniform given its histogram. Uniformly over the rows, assume that except with probability $`o(1)`$, every allowed letter has count at least $`\eta n`$, for some fixed $`\eta\gt 0`$. The bit totals can vary arbitrarily within a row. There is no bound on the number of rows, taken finite at each size.

Each component belongs to the closure of the laws with a quadratic log score on all visible bits of the word. Allow arbitrary interactions across sites, arbitrary fields of degree at most two, unbounded precision, free computation and private randomness. Only the component index is latent. An encoder observes the row and sends a fixed-length message to a decoder without any side information or shared seed. Given the message the decoder must use one such component. Whole-word TV error is measured in the worst row. For any tolerance sequence $`\epsilon_n\in[0,1]`$ the following are equivalent up to additive $`o(1)`$ in TV.

1. Each row admits a mixture with $`\log K=o(n)`$ labels uniformly, even with separate menus.
2. The rational LP below attains the tolerance on every row with a common exceptional budget $`b=o(n)`$.
3. One shared menu of $`\exp(o(n))`$ components serves every row.
4. The decoder task takes $`o(n)`$ bits.

A menu of $K$ components converts to a message of $`\lceil\log_2 K\rceil`$ bits by drawing the index from the desired mixture weights. Conditioning on the message gives the reverse conversion with no change in TV. Hence the question prices both representation and this restricted one-way simulation. No statistical estimation task is assumed.

Write $A$ for the matrix with columns $`(1,s)`$, and $B$ for the matrix with rows the constant, single bits and distinct pair products evaluated on $S$. Call a positive letter table admissible when its log lies in the row space of $B$. Use integer matrices $C$ whose columns form a basis of $`\ker_{\mathbb Z} A`$, and $F$ whose columns span $`\ker_{\mathbb R}B`$ over the reals. In particular $`AF=0`$. Integer elimination gives both. The two roles differ. $C$ locates all lattice fluctuations at fixed bit totals. $F$ detects missing quadratic fields, even if some of its moves cannot be assembled from rectangles.

The prediction was checkpointed before testing. Prior exposure included the rectangle criterion, the [bipartite joint count proof](j20-depend-support-hull.md) `fda1af52b` and the fixed-tilt local limit cited below. The adverse case sought was a repeated-letter lattice move outside the rectangle span, together with a nontrivial field obstruction. The final example realizes both and tests why sublinear budgets cannot simply be suppressed.

## The finite test

Use the [same LP and implementation](j20-depend-support.md#lp-and-the-constructive-direction) as before. Let $`\phi_j`$ run over the nonconstant monomials used in $B$ (duplicate or dependent rows cause no problem). Form a grid

```math
 p_s\ \propto\ \prod_j r_j^{\phi_j(s)},\qquad r_j\in\{k/n:1\le k\le n^2\}.
```

For each such $p$ and $`0\le m\le b`$, round $`(n-m)p`$ by flooring and distributing the remaining units in fixed order to get $u$ with errors at most one. For every nonnegative integer histogram $t$ of size $n$ with $`u\le t`$ include the column

```math
 t-u+Z,\qquad  \Pr(Z=z)\ \propto\ \prod_{s\in S}\frac{p_s^{z_s}}{z_s!}  \quad\text{on } Az=Au,\quad z\ge0\text{ integral}. \qquad (1)
```

Also include the histogram law of iid uniform letters. If $`\ker A=0`$, include all deterministic histograms at budget zero. The LP minimizes TV to the convex hull of these columns, with value $`L_{n,x}(b)`$ for each row. It has polynomial size and polynomial rational encoding overhead at fixed $S$. For example a common denominator for the grid probabilities has polynomial size in $n$ as an integer, and multiplying the weights in (1) by its $`(n-m)`$th power and $`(n-m)!`$ gives integers with $`O_S(n\log(n+1))`$ bits.

At fixed positions pin the $m$ letters of $`t-u`$. On the rest impose $S$, the bit totals of $u$ and the product of $p$. These are visible scores by exposure, affine squared penalties and the definition of the grid. All hard penalties can be satisfied, giving the claimed law in closure. Uniform random placement of the pinned letters yields exchangeability, hence uniformity given the output histogram. The menu size is at most the number of columns times $`\sum_{j\le b}\binom n j |S|^j`$, subexponential for $`b=o(n)`$. At zero kernel bit totals determine the type, so hard penalties alone also implement the deterministic columns. This proves the upper implications. Assume henceforth $`h=\mathrm{rank}(C)\gt 0`$.

Equivalently the test statistic is

```math
 \max_x\min_{0\le b\le n}\big\{b/n+(L_{n,x}(b)-\epsilon_n)_+\big\} . \qquad (2)
```

Its convergence to zero is precisely condition 2, since the largest minimizing budget works on all rows by monotonicity. If it stays bounded below by a positive constant, even a sufficiently small fixed relaxation of tolerance needs exponentially many labels and linear bits, by applying the equivalence on a violating subsequence. Listing all words gives the matching exponential order. This does not infer a precise number of bits at a smaller prescribed budget.

## Localization without assuming the letter law admissible

Fix a sequence of single rows having subexponential fits. Approximate closure components by positive ones and condition on $`S^n`$, which can only increase overlap with the target. Split each component on its bit totals and the first $`\lfloor\sqrt n\rfloor`$ letters. This costs $`o(n)`$ log indices. For each index choose the empirical pin frequencies as reference $p$ if their minimum is at least $`\eta/2`$, otherwise uniform. Write $`U=p^{\otimes n}`$. These tables need **not** be admissible.

Use the [overlap retention calculation](j20-depend-cycle-law-final.md#why-the-small-divergence-requirement-costs-no-fixed-overlap) separately for each row. On all but $`o(1)`$ target mass the pin frequencies estimate the full table to $`o(1)`$ by sampling without replacement. Uniformity within type and the multinomial size bound then give target mass at most $`e^{d_n}U`$ pointwise for every compatible index, with $`d_n=o(n)`$. Increase $`d_n`$ to dominate the log index count. With index weights $`\lambda_i`$ and laws $`q_i`$, replace each $`q_i`$ by $`q_i^{1-\delta}U_i^\delta`$, where $`\delta\downarrow0`$, $`n\delta\to\infty`$ and $`\delta d_n\to0`$. Splitting good overlap by the proposal posterior loses at most $`\delta(d_n+H(\lambda))`$. For mass $`z_i`$ and normalization $`Q_i`$ of the replacement, $`\delta z_i D(Q_i\Vert U_i)\le-z_i\log z_i\le1`$. Discard negligible weighted mass to retain uniformly sublinear divergence.

A retained law $Q$ is positive on the whole fiber of pins and bit totals. It satisfies

```math
 D(Q\Vert p^{\otimes n})=o(n),\qquad  \log Q(X)=q(X)+\delta\sum_i\log p_{X_i}+\text{constant} \qquad (3)
```

on the fiber, where $q$ is quadratic on the visible bits. This is an auxiliary law. The extra one-site term is retained explicitly throughout.

Take coordinates $`\phi(s)`$ on the span of differences of the letters by translation and an orthonormal basis. These are affine on the bits. Apply [the low-information score argument](j20-depend-support-hull.md#reduction-to-a-low-information-score) to (3). Its assumptions are a fixed alphabet with affine features whose differences span the chosen coordinates, positive reference floor, fixed bit totals and pins, arbitrary site fields, and a bilinear interaction matrix. It uses neither bipartiteness nor free variation of all fields in the model. The [rank reduction](j20-depend-cycle-law-cut.md#the-reduction) and [factor recovery](j20-depend-cycle-law-cover.md#factorization-on-every-prescribed-cut) eliminate all site terms in the two-copy split. The [simultaneous balance](j20-depend-cycle-law-final.md#combining-the-cuts) `2eaddf1a3`, [checked here](j20-check-cycle-law.md) `8bec1a65e`, gives an exact replacement of the cross terms by differences of squared measurements plus block diagonal forms. Consequently, with stacked features $`\phi`$,

```math
 \log Q(X)=\sum_i\big(h_i(X_i)+\delta\log p_{X_i}\big)  +\tfrac12\|M\phi\|^2-\tfrac12\|N\phi\|^2+\text{constant},  \qquad I(X;(M\phi,N\phi)+\zeta)=o(n) . \qquad (4)
```

Here $`\zeta`$ is independent standard Gaussian noise. Crucially every $`h_i`$ lies in the row space of $B$. Changing to affine feature coordinates introduced only lower-degree fields. The only other absorbed terms are site diagonal forms in affine features and are again quadratic. The arbitrary unary terms in the auxiliary proof give no extra free letter parameters in (4).

## Detecting the missing quadratic directions

We prove directly from (3)–(4) that

```math
 F^\top\log p=o(1) . \qquad (5)
```

There is no rectangle decomposition in this test. The key is to compare posterior odds at a **sequence** of states. At a single state, summing over future sites could itself generate nonquadratic log fields.

Let $Y$ be the fixed additive report of totals and pinned bit values. For the count coordinates to be used below, choose an integer matrix $D$ with $`DC=I_h`$. Such a matrix exists. The image of $A$ on integer vectors is a subgroup of a free integer lattice and is free. Lift a basis to integer input vectors. Together with the columns of $C$ this gives an integer basis by subtracting the lifted image and using uniqueness. The first $h$ coordinate rows in the inverse basis give $D$. For histogram $t$ write $`T=Dt`$. For a fixed report the vector $T$ specifies the histogram uniquely.

Use independent standard Gaussian noises $`g,z`$, independent of $X$, and let

```math
 U_+=M\phi+g,\qquad U_-=N\phi+z,\qquad U_*=N\phi-z .
```

Reveal $`U_+,U_-`$ and a uniformly random prefix of a uniform permutation, with length uniform on $`0,\ldots,n-1`$ independent of everything else. Let $`P,i,J`$ be the past sites, next index and remaining future sites. Write $`r=(U_+,Y_P,N\phi_P-U_-/2,T_P)`$ with partial contributions in the latter three entries. Let $`d_i(s)`$ be the displacement of this state on adding letter $s$ at $i$. Its first entry vanishes. All entries except the count contribution $`D e_s`$ are affine on the bits, where $`e_s`$ is the letter indicator vector.

For each partition let $`\mu`$ be the state law, and $`\pi_s`$ the posterior probability of the next letter given the prefix, indices and initial observations. As in [the translation argument](j20-depend-support-hull.md#scores-and-states), in mean over partitions and histories,

```math
 \mathbb E\sum_s|\pi_s-p_s|=o(1),\qquad  \mathbb E_{\rm partition}\|\tau_{d_i(s)-d_i(t)}\mu-\mu\|_1=o(1) . \qquad (6)
```

To recall the proof, (4) bounds the information of either pair $`(U_+,U_-)`$ or $`(U_+,U_*)`$ separately. Given the past and first pair, the divergence cost of the unrevealed sites from the product reference is at most $`D(Q\Vert p^{\otimes n})+o(n)`$ on average. The next site is uniform among them, so divide by their number by subadditivity and use Pinsker, omitting a slowly vanishing last fraction of steps. The reverse estimate uses the future $J$, the second pair and $T$, which costs only $`O(\log n)`$ extra. The next site is uniform outside $J$, and now omit a vanishing first fraction. Weight the updated state by $`1_{X_i=s}/p_s`$. The forward estimate compares its law with the translate of $`\mu`$ by $`d_i(s)`$. The reverse estimate removes the weight because the updated state is determined by $`U_+,U_*,X_J,T`$ and the fixed report. In particular its third coordinate is $`U_*/2-N\phi_J`$. Comparing two letters proves (6). Finitely many sums of these shifts are allowed by the triangle inequality. This part needs no cycle identities.

### Exact odds on a closed path

For a fixed partition and a fixed first observation $`U_+`$ put

```math
 H_i(s)=h_i(s)+\langle U_+,M_i\phi(s)\rangle
```

where $`M_i`$ is the site block. This remains a quadratic letter field. Completing squares as in [the Gaussian split](j20-depend-cycle-law-gauss.md#gaussian-split), the joint density of $`X,U_+,U_-`$ on the fiber is, up to observation constants,

```math
 \exp\left(\sum_j (H_j(X_j)+\delta\log p_{X_j})-\|N\phi-U_-/2\|^2\right).
```

Define $`L(v)`$ for a possible updated state $v$ to be the log partition function of the remaining sites $J$ with the indicated remaining report, their site fields in this display, and penalty $`-\|v_3+N\phi_J\|^2`$. Here $`v_3`$ is the third state entry. The first entry fixes $`U_+`$, and the last entry is ignored. Use zero partition weight on impossible reports. The posterior is a function of the state alone, given by normalizing the weights

```math
 \exp(H_i(s)+\delta\log p_s)\exp L(r+d_i(s)).
```

On states with no positive weights assign a failure flag. They occur with probability zero under $`\mu`$.

Fix one integer column $w$ of $F$. Pair its positive and negative letters with multiplicity, so $`w=\sum_{l=1}^q(e_{s_l}-e_{t_l})`$ for fixed $q$. Start at $`v_0=r+d_i(t_1)`$ and set

```math
 r_l=v_{l-1}-d_i(t_l),\qquad v_l=r_l+d_i(s_l).
```

Each $`r_l`$ is $r$ translated by a fixed sum of single-site differences for this partition. By (6), with probability tending to one all $q$ states are unflagged and all their posterior vectors are within $`o(1)`$ of $p$ simultaneously. Use a sufficiently slowly vanishing tolerance and the union bound. The positive floor transfers this to their log probabilities. These events have positive probability for sufficiently large $n$. On them all terms below are finite and

```math
 \log\frac{\pi_{s_l}(r_l)}{\pi_{t_l}(r_l)}  =H_i(s_l)-H_i(t_l)+\delta\log\frac{p_{s_l}}{p_{t_l}}    +L(v_l)-L(v_{l-1}).
```

The first observation is identical along the path. Since $`Bw=0`$, the $`H_i`$ contributions cancel, and since $`Aw=0`$, the initial and terminal states agree except possibly in the ignored count entry. Thus $`L(v_q)=L(v_0)`$. The sum on the left is $`w^\top\log p+o(1)`$, whereas the right sums to $`\delta w^\top\log p`$. The quantity $`w^\top\log p`$ is deterministic, so one successful path for each $w$ suffices. This proves (5). The argument uses a high-probability event and no moment bounds on the log partitions or the fields.

The row space of $B$ is the orthogonal complement of these finitely many directions. Project $`\log p`$ onto it, exponentiate and normalize. By (5) the resulting positive table approaches $p$ and stays in a compact interior. Choose bounded log parameters by a fixed linear right inverse, then round the exponentiated parameters on the grid to obtain admissible $`p'`$ with $`\|p'-p\|_\infty=o(1)`$. No $`o(n^{-1/2})`$ approximation is needed.

## Full lattice noise and placement of the exceptional letters

Put $`R=C^\top\mathrm{diag}(1/p_s)C`$, $`V=R^{-1}`$. Under (3)–(4), $T$ is within $`o(1)`$ lattice TV of a mixture of rounded normals of covariance $`nV`$. We specify the changes to [the joint fluctuation law](j20-depend-support-hull.md#the-joint-fluctuation-law).

* For row $s$ of $C$ transposed to a vector $`c_s`$, the raw score $`a(s)=c_s/p_s`$ and the innovation score $`Va(s)`$ have zero mean and covariances $`R,V`$ under $p$. The columns of $C$ sum to zero because $A$ includes the constant. Both spectra stay uniformly bounded above and below.
* All state and entropy estimates for (6) apply also with the symmetrized prefix phase of the parent. Its quantized updated value costs $`O(\log n)`$ reverse information. The derivative in direction $j$ uses the signed sum over column $`C_{\cdot j}`$. Pair positive and negative entries **with repetitions** and translate the bounded truncations of the differences along the path just used. There are constantly many terms. The net displacement in report and feature entries is zero by $`AC=0`$, and in count coordinates it is exactly $`e_j`$ by $`DC=I_h`$. These are the only cycle properties needed in [the directional derivative](j20-depend-support-hull.md#one-direction-at-a-time). Here $`e_j`$ is the unit count coordinate. Even at impossible future reports the endpoint difference of bounded count tests is controlled by the one-direction derivative because the report is unchanged.
* The Gaussian extraction with covariance $V$ and the axis primitive on arbitrary joint lattice tests are then unchanged. The scaled count vector need not be tight. In particular the center furnished by [that extraction](j20-depend-support-hull.md#returning-to-joint-lattice-tv) differs from $T$ by $`O_{\mathbb P}(\sqrt n)`$. The zero-frequency axis primitive requires no transverse regularity. A real kernel basis without the integer inverse identity would leave this lattice step unjustified.

Round the random center to the nearest integer vector and invert at the fixed bit totals to get a candidate table $t$. The change from the actual table is $C$ times the integer change in counts. Thus $`t/n-p\to0`$ in probability by (3), product concentration and the center bound. In particular $t$ is feasible with probability tending to one. We need only the bit totals for this inversion, not compatibility with the auxiliary pins.

On this event use

```math
 m=\left\lceil\frac{\|t-np'\|_\infty+1}{\min_s p'_s}\right\rceil .
```

Then $`m=o_{\mathbb P}(n)`$, and rounding $`(n-m)p'`$ gives $`u\le t`$ as required by (1). Restrict to $`m\le b_n`$ for a deterministic $`b_n=o(n)`$ chosen to lose vanishing mixing mass. Use the fallback on exceptions.

For clarity the conditional column in (1) has count law within $`o(1)`$ TV of a rounded normal with center $`Dt`$ and covariance $`(n-m)V(p')`$. Write $`N_0=n-m`$, $`\rho=u/N_0`$. For the exact center parameter $`\rho`$, the [factorial ratio estimate](j20-depend-support-hull.md#lattice-coordinates-and-conditional-columns) applies with $`z=u+Ck`$. The chord row identity there can be replaced by $`\|Ck\|\ge c\|k\|`$ for fixed $`c\gt 0`$ by full column rank. Changing to $`p'`$ multiplies each ratio relative to the mode candidate $u$ by

```math
 \exp\big((Ck)^\top(\log p'-\log\rho)\big).
```

This is $`1+o(1)`$ on bounded square-root windows and at most $`\exp(O(\|k\|/N_0))`$ elsewhere by rounding and the floor. It preserves the summable Gaussian tail bound on the scaled lattice. This proves the local claim, since $`DC=I_h`$ and the deterministic part adds $`D(t-u)`$. The covariance parameter depends continuously on $`p'`$ and converges to the required one after division by $n$ in the sense that their difference vanishes. The center rounding costs $`O(1)`$ in unscaled distance. Gaussian continuity and contraction under rounding now give $`o(1)`$ TV error on average.

All steps apply to every retained sequence with the uniform divergence and floor bounds, so the error and a slowly vanishing budget fraction can be taken uniformly by selecting violating subsequences. Projecting retained overlap to histograms cannot decrease it. Replace each projected law by its column mixture and fill missing mass by the fallback. This gives the row inequality at vanishing additive loss. If (2) failed to tend to zero one could choose offending rows contradicting this single-row proof. This completes the equivalence.

## A repeated move, a missing log direction and a necessary budget

Use six incidence bits to encode edges of two triangles joined by a bridge. Append a seventh free bit. The edges in order, and the signed relation, are

```math
 (01,12,20,03,34,45,53),\qquad c=(1,-1,1,-2,1,-1,1).
```

The letters are the fourteen edge and bit pairs. Exposure follows by squaring the deviation of the first six bits' sum from two and adding products for forbidden pairs. The six vertex equations force every zero-incidence vector to be a multiple of $c$. In particular there is no nonzero four-letter rectangle after projecting onto edges. The affine kernel of the full support has rank seven. A basis consists of $`(c,0)`$ in the two bit slices and the six swaps of bit allocation between edge zero and each other edge. Indeed the edge projection is a multiple of $c$ and the remaining allocations at fixed edges have zero sum. The inverse coordinates may be taken as the total on the first edge and the bit-one counts on the six other edges. Rectangles span just the latter six directions in the kernel.

Within each letter, quadratic fields allow any function of the edge by pair products. The change on toggling the free bit must be affine in the incidence bits. Thus the only missing direction up to scale is

```math
 w=(c,-c).
```

It lies in $`\ker B`$ and no others are needed, since the edge functions have dimension seven and the incidence functions on edges have dimension six. The bridge occurs twice on each side of the paired path. The count derivatives and (5) therefore address different obstructions on the same support.

For instance the iid law with table $`p_s\propto 2^{w_s}`$ has a nonzero limiting contrast $`w^\top\log p`$. Its histogram is interior with high probability. For every sublinear budget its LP distance tends to one. To see this and the finer example below, any grid column has, uniformly, bulk empirical frequencies within $`\rho_n`$ of its parameter with probability tending to one when $`n\rho_n^2/\log n\to\infty`$ and $`m=o(n)`$. Before conditioning this follows by Hoeffding. The conditioning event contains the rounded table $u$ and has inverse polynomial probability. Indeed every grid cell has probability at least $`n^{-O_S(1)}`$ for large $n$. Writing $`N_0=n-m`$, the quantity

```math
 N_0 D(u/N_0\Vert p')=\sum_{s:u_s\gt 0}u_s\log(u_s/(N_0 p'_s))
```

is $`O_S(\log n)`$. For $`N_0 p'_s\ge1`$ the positive summands are bounded using $`u_s\le N_0p'_s+1`$ and $`\log(1+x)\le x`$. Otherwise $`u_s\le1`$ and the polynomial floor suffices. Now apply the multinomial type bound. The deterministic part changes frequencies by at most $`m/n`$. The fallback satisfies the same comparison to uniform. Thus no such column can concentrate near a fixed interior table violating (5), even in a mixture. The iid example requires exponential labels for every fixed TV error below one.

**Sublinear exceptions can be essential even at a uniform limit.** For integers $`k\to\infty`$ take $`m=8k^3`$, $`n=14k^4+m`$. Use a uniform bulk conditioned on the bit totals of $`u_s=k^4`$ and add $`k^3 w_s^+`$ fixed letters of each kind with random placement. This is precisely a column of (1), since $`\sum_s w_s^+=8`$. Hence $`L_n(m)=0`$ for this single row. Write $`t=u+k^3 w^+`$. Its contrast satisfies

```math
 w^\top\log(t/n)=6\log(1+1/k)+2\log(1+2/k)  \ \sim\ \frac{35}{2}\frac{m}{n}.
```

The histogram frequencies concentrate within $`o(m/n)`$ of $`t/n`$ by the preceding bound, for example with $`\rho_n=k^{-3/2}`$. Conversely at any $`b=o(m)`$ all columns concentrate within $`o(m/n)`$ of their own admissible table. A ball of radius $`\rho_n`$ about $`t/n`$ therefore gets uniformly vanishing mass from them. Indeed an admissible table within $`o(m/n)`$ of $`t/n`$ would lie in a fixed compact interior, where the log contrast is Lipschitz, contradicting its displayed value. This proves $`L_n(b)\to1`$ at all such smaller budgets. The contrast disappears in the limit, yet the budget cannot be replaced by zero. This is a separation of LP budgets. It does not claim a matching lower bound on the number of private bits at this finer scale.

## Invariance, composition and external comparison

Relabeling coordinates with the grid and rounding order transported preserves the LP. Complementing individual bits is also a bijection of the representation problem by affine substitution, so preserves the asymptotic criterion even if the finite grids differ. Deleting requests cannot worsen (2). For a fixed number of conditionally independent outputs on comparable lengths with reachable tuples of requests, multiply menus and add at most the sum of TV errors. Conversely pinning the other outputs preserves the quadratic form and component bound at every positive section, including by approximation in closure. At joint error $`\epsilon\lt 1`$ there is a pin giving each reachable row error at most $`2\epsilon/(1+\epsilon)`$ by [the overlap estimate](j20-depend-support.md#what-composes). Pins may depend on the row because the theorem converts separate fits to common menus. Thus at vanishing error sublinear bits suffice jointly exactly when they suffice separately. There is no claimed equality of joint errors at fixed positive tolerance.

Local archive and primary searches used quadratically exposed supports, conditional hypergeometric laws, log-linear membership and mixture decompositions. The transfer distinguishes the following published statements.

* [Takayama, Kuriki and Takemura, v2, Theorem 4](https://arxiv.org/pdf/1510.02269v2#page=17) give a local Gaussian ratio on an integral interior ray with fixed positive parameters. Reduce to independent margin rows and take $`C^\top`$ as the integer kernel basis. Their precision has the same form $`R/N_0`$ in kernel coordinates at a matching tilt. The explicit comparison above handles rounded margins and moving parameters. The main converse covers unrestricted visible quadratic competitors, well outside the individual conditional product family.
* [Rauh, Kahle and Ay, Theorem 10](https://arxiv.org/pdf/0906.5462#page=8) characterize closure in a finite exponential family by circuit equations. In the positive interior, log membership follows directly by linear algebra. The step in (5) is to **force** these equations asymptotically for a product reference from a high-entropy interacting law, despite conditioning, site heterogeneity and unbounded cross interactions. Assuming them before localization would bypass this obstruction.
* [Montúfar, Lemma 4](https://arxiv.org/pdf/1008.0204#page=6) relates facial and simplex support covers to exact mixture inclusion. Here the positive iid table and uniform table on the example share their support. At every fixed error below one the former with the indicated nonzero contrast takes exponentially many visible quadratic components while uniform uses one. The result concerns worst-row whole-word TV with a common menu, allowing leakage.

These comparisons do not establish literature priority. The proof assumes fixed support and interior frequencies with high probability. It gives no boundary law, learning guarantee or optimization at a specified small label count. Reopen if a prerequisite in (4), the simultaneous typicality of translated prefixes, or the full-lattice coordinate comparison fails.

## Checks

[Lean](j20-depend-affine-support.lean) verifies the closed-path odds inequality, the reserve bound, the integer bridge relation and the affine-bit cancellation at trust zero with standard axioms. [Python](j20-depend-affine-support.py) checks all 128 support assignments, the two ranks and 21 rectangles, integral inverse coordinates, 128 exact translated paths and the pin example. The path test uses rational weights from two future completions with squared penalties. All translated products recover the required value. In 95 cases using the same prefix state throughout gives a different answer. An initial exploratory expectation of more than 100 differences was too high. When the extra bit has zero coefficient in the sum of both measurement coordinates, the nonquadratic part in the test no longer depends on that bit and equality follows. The replay checks this identity and the occurrence of both outcomes. The theorem has no numerical frequency premise. The general argument is handwritten with independent review pending.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20b/j20-depend-affine-support.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-affine-support.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
