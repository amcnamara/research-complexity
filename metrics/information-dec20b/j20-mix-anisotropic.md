# Two weights can change polynomial mixture size to exponential size at the same stable rank

MIX · `j20-mix-anisotropic` · start `fa54cc41e` · 20 December 2026. Hand proof using [equal-weight resolution](j20-mix-resolution.md) at `d53b9ee31` and [its independent check](j20-check-resolution.md) at `6668d3182`. Partial formal and arithmetic checks below. Independent review of the extension and priority open.

## Model and prediction

Take $`m=m_1+m_2`$ pairs of disjoint groups, each group holding $r$ fair independent signs under $U$. The sums in pair $i$ are $`A_i,B_i`$. There are $`m_j`$ pairs of known class $`j\in\{1,2\}`$ with common positive weight $`a_j`$. Write

```math
 T_j=a_j\sum_{i\in j} A_i B_i,\quad S_j=a_j r\sqrt{m_j},\quad F=\{|T_1+T_2|\le w\},\quad P=U(\cdot\mid F),\quad w\gt0 .
```

All parameters including the grouping and measured bit are supplied. For fixed $`0\lt\epsilon\lt1`$, let $`K_\epsilon`$ be the minimum number of visible quadratic Gibbs laws on the whole sign cube whose mixture is within TV $`\epsilon`$ of $P$. A component has arbitrary fields and pairwise interactions, with closure allowed. The label is the only hidden variable. Precision, normalization, random bits and time are free for this count. Each target requires one component if restriction to the given level is free in [the level comparison](j20-representation.md).

Suppose $`m_1,m_2,r\to\infty`$ with **zero on each class lattice**, meaning $r$ is even or both $`m_j`$ are even. The weights may be arbitrary positive reals changing with the problem size. Define

```math
 h_j=\min\{\sqrt r,\max\{1,S_j/w\}\},\qquad L=\sum_j m_j\log h_j .
```

With natural logs we have

```math
 L/m\longrightarrow\infty\quad\Longrightarrow\quad \log K_\epsilon=(1+o(1))L .\qquad (1)
```

Thus the cost adds across both classes even if one has reached lattice resolution and the other needs only coarse estimates. A common scaling of widths and weights preserves the bound, as do permutations respecting the grouping and sign recodings with corresponding changes to the score. Errors in independent centered score estimates add in variance before conditioning. The proof handles the change in probabilities from conditioning on **one joint event**. Neither a product of the two conditioned laws nor separate error guarantees would suffice.

One equivalent leading description minimizes $`\sum_j m_j\log h_j(u_j)`$, replacing $w$ by $`u_j`$ and requiring $`u_1^2+u_2^2\le w^2`$ with positive $`u_j`$. Monotonicity gives the lower bound $L$ and taking each $`u_j=w/\sqrt2`$ costs at most $`L+(m/2)\log 2`$. For equal weights, substituting $`r a_1\sqrt m`$ for both $`S_j`$ changes $L$ by at most $`\sum_j (m_j/2)\log(m/m_j)\le m\log(2)/2`$. This recovers the earlier formula where the shared hypotheses hold.

**Prior exposure.** The equal-weight theorem was known before the first checkpoint. The prediction for unequal weights was a joint squared-error budget. Failure tests included an arbitrary retained proposal that correlates strong and weak coordinates, and a lattice edge where a tiny omitted weight still affects many words. The comparison below was specified before the finite tests.

## Equal rank, variance and width

Take even $m$, $`r=m^2`$, $`w=r`$ and $`k=\lfloor\log m/\log\log m\rfloor`$. In both systems take $`a_1=1`$ and

```math
 E=4k+k^{-2},\qquad a_2^2=\frac{E-m_1}{m-m_1}.
```

Compare $`m_1=2k`$ and $`m_1=4k`$. The cross matrix on individual signs has singular values $`r a_j`$ with multiplicities $`m_j`$ and otherwise zeros. Both systems have rank $m$, operator norm $r$, squared Frobenius norm and score variance $`r^2 E`$, and stable rank $E$ (or its floor under the rounded convention). In each, a vanishing fraction of pairs have unit weight, and each smaller pair contributes standard deviation $`o(w)`$. Yet

```math
 \begin{aligned} m_1=2k:\quad &\log K_\epsilon\sim \tfrac12 m\log\log m,\\[0pt]
 m_1=4k:\quad &\log K_\epsilon\sim 2\log m . \end{aligned}\qquad (2)
```

In the first case $`S_2/w=\sqrt{2k+k^{-2}}`$, so (1) applies. In the second $`S_2/w=1/k`$. We justify dropping the weak class directly since (1) need not apply. The local estimates below give $`\Pr(|T_1|\le w)\ge c w/S_1`$. Conditional on $`T_2`$, changed membership requires $`T_1`$ in two intervals of length at most $`2|T_2|`$ around the endpoints, with total chance at most $`C(|T_2|+1)/S_1`$. Thus the relative change in the indicator in $`L^1(U)`$ is $`O(1/k+1/w)=o(1)`$. Normalizing gives TV $`o(1)`$ to the band for the first class times independent fair signs. The equal-weight result gives log cost $`\sim 4k\log\sqrt{4k}\sim2\log m`$ at every fixed interior tolerance. Its lower bound still applies on the enlarged cube. For a mixture approximating a product with independent fair signs, use common mass. If joint overlap is $`\alpha\gt0`$, the average conditional overlap weighted by the sum of the two exterior marginals is at least $`\alpha`$, since each joint common mass at an exterior value is bounded above by that sum times the conditional overlap. Hence some positive proposal section has overlap at least $`\alpha/2`$. Fixing those exterior signs leaves a mixture of at most the original count on the first class. The upper bound simply appends fair signs.

Both targets have **exact polynomial expected bit time sampling** from the supplied parameters. Store integer counts by the unweighted sum of products separately per class. Each pair contributes values $uv$ with multiplicity the product of the two binomial counts for sums $`u,v`$. Convolve, retaining intermediate tables. There are at most $`2mr^2+1`$ values per table and $`O(mr)`$ bits per count. Enumerate score pairs passing the band by comparing one rational plus a rational square root times an integer to the two bounds using signs and squaring. Draw a passing pair proportional to the product of its counts and backtrack by the counts down to sums and then individual words. At each choice rejection of out-of-range binary integers costs fewer than two trials in expectation with fresh fair bits. The grouping in canonical order and the parameters in (2) use $`O(\log m)`$ bits with $k$ supplied. Thus on the **same** word and accuracy task, converting the known sampler to unrestricted visible mixtures in the first example needs exponentially many labels in $m$. No such bit-complexity claim is needed for arbitrary real inputs. No samples, parameter fitting or identification of labels are involved.

## Local estimates and interval comparison

Write $`p=U(F)`$. For one full class the lattice step is $`4a_j`$ for even $r$ and $`2a_j`$ for odd $r$. At any lattice point of magnitude at most $`S_j`$ the probability is at least $`c a_j/S_j`$ by [the local estimate (2)](j20-mix-simulate.md#local-mass-by-reserving-a-few-pairs) at `284e608f3` with the fair background. At every point it is at most $`C a_j/S_j`$ by [(3) for physical bands](j20-mix-physical.md) and [the convolution check](j20-check-physical.md#local-upper-estimate-by-an-independent-convolution) at `0e532f4bd`. The upper bound applies also to any fixed positive fraction of the pairs, with possible lattice translation. It strengthens to

```math
 \Pr(T_j=t)\le C(a_j/S_j)(1+|t|/S_j)^{-2}.\qquad (3)
```

Indeed split the class into comparable independent halves. At least one half must have magnitude at least $`|t|/2`$. Pay its variance tail and the other half's maximum atom. This proof also works for the sum over half a class by splitting again.

Call a class pinned if $`S_j/w\ge\sqrt r`$. If both are pinned then $`p\ge c/(r^2\sqrt{m_1m_2})`$ by hitting the two zeros. Otherwise take $j$ with largest $`S_j`$ among unpinned classes, let $l$ be the other class and set $`\tau=\min(w,S_j)`$. Then

```math
 p\ge c\frac{\tau}{S_j} D,\qquad D=\min\{1,(S_j+a_l)/S_l\} .\qquad (4)
```

In fact $`|T_l|\le S_j/4`$ costs probability at least $cD$ by counting central lattice points including zero. Center an interval of radius $`\tau/2`$ at $`-T_l`$ for $`T_j`$. It lies inside the central region and contains order $`\tau/a_j`$ points since $`a_j/\tau\le1/\sqrt{rm_j}`$.

For the sum $`T'`$ of a fixed half of each class (round counts either way), uniformly over intervals $I$ of length $`u\ge0`$,

```math
 \Pr(T'\in I)\le C\frac{u+a_j}{S_j}D(1+u/S_j).\qquad (5)
```

Partition the other half-class contribution, meaning the contribution of class $l$ inside $`T'`$, by distance from $I$ in steps of $`S_j`$. Each bin has mass at most $`C\min\{1,(u+S_j+a_l)/S_l\}`$ by the atom bound. At distance between $`b S_j`$ and $`(b+1)S_j`$ the shifted interval has class $j$ mass bounded by $`C(u+a_j)(1+b)^{-2}/S_j`$ by (3). Summing gives (5).

Under (1) we always have $`\log(1/p)=o(L)`$. With any pinned class, $`\log r=o(L)`$ because its count diverges, and the two zero levels suffice. With neither pinned, $`S_l\le S_j`$ and (4) costs only $`O(1)+\log h_j=o(L)`$.

## Upper bound by mixed exact and noisy sums

Use counting measure for pinned left sums and Lebesgue measure for the others. For $i$ in an unpinned class $b$, draw the center $`z_i=A_i+\sigma_b G_i`$ with independent standard normals and

```math
 \sigma_b=\delta\sqrt r/h_b,
```

where $`\delta\in(0,1)`$ will be a fixed small constant. In pinned classes take $`z_i=A_i`$. Integrate the following nonnegative weight over centers and $`v\in[-w,w]`$, writing $`\phi_\sigma`$ for the one-dimensional normal density of standard deviation $`\sigma`$.

```math
 \left(\prod_{i\ {\rm pinned}}1_{\{z_i=A_i\}}\right) \left(\prod_{b\ {\rm unpinned}}\prod_{i\in b}\phi_{\sigma_b}(z_i-A_i)\right) \phi_{\delta\tau}\left(\sum_b a_b\sum_{i\in b}z_i B_i-v\right).\qquad (6)
```

The log of the positive part is quadratic for fixed $`z,v`$, and squares of the pinned affine residuals enforce the equalities in closure. Zero weights can be omitted. Suppose first there is an unpinned class. The integral equals the probability of passing after perturbing the score. Split the pairs by halves as in (5), assigning the scalar Gaussian noise of scale $`\delta\tau`$ to the first half. The two resulting errors $`E_1,E_2`$ are each independent of the opposite half of the original score. Their second moments are at most $`3\delta^2\tau^2`$ since $`S_b/h_b\le\tau`$ on every unpinned class.

For changed membership the initial score is within $`2|E_i|`$ of an endpoint for at least one half $i$. Fix that half and use (5) on the other, with $`u=4|E_i|`$. By (4) and the moment bounds, the $`L^1(U)`$ error relative to $p$ is at most

```math
 C\sum_i \mathbb E[(4|E_i|+a_j)(1+4|E_i|/S_j)]/\tau \le C'(\delta+a_j/\tau) .
```

This comparison prices endpoint atoms even when the weights have radically different lattice spacings.

Restrict $z$ to a ball of squared radius $`C r(m+L)`$. The lost integral under $U$ is at most $`e^{-L}`$ for large fixed $C$. Indeed the independent center coordinates have subgaussian variance proxy at most $2r$, so each has exponential moment $`\mathbb E\exp(z_i^2/(8r))\le\sqrt2`$ by Gaussian integration. The product of counting measure and volume of this ball is at most $`[C'\sqrt{r(1+L/m)}]^m`$ by adjoining disjoint unit intervals to the lattice coordinates and using the Euclidean ball volume bound.

When $`\tau=w`$ the length in $v$ is $`2\tau`$. If $`\tau\lt w`$, then some class is pinned for large instances by $`L/m\to\infty`$. There is just one unpinned class $j$ and $`\tau=S_j`$. At each retained $z$, restrict $v$ to the union of intervals about possible values of the pinned score. There are at most $`2mr^2+1`$ such values. Use radius

```math
 \tau\left(\sqrt{Cr(m+L)}+3\sqrt{L+1}\right).
```

Indeed the unpinned centered score is bounded by $`a_j\|z\| r\sqrt{m_j}=\tau\|z\|`$ on the ball. The scalar Gaussian tail loses at most $`2e^{-9(L+1)/2}`$. The length divided by $`\tau`$ is thus bounded by a polynomial in $`m,r`$ since $`L\le m\log r`$. Its log is $`o(L)`$ in this pinned case. This truncation avoids pricing the ratio of arbitrary real weights.

Sample $`z,v`$ uniformly on the retained domain and multiply (6) by its measure. The random function $Z$ has mean the truncated integral $H$. Its pointwise bound $`D_0`$ satisfies

```math
 \log D_0\le L+O_\delta(m)+\tfrac m2\log(1+L/m)+o(L)=L+o(L).
```

This follows by multiplying the volume bound by the peak densities in (6). Each pinned coordinate costs $`\sqrt r`$ before common factors, each unpinned coordinate costs $`h_b`$. Increase $`D_0`$ to at least one. The expected $`L^1(U)`$ error of an empirical average of $M$ independent copies against $H$ is bounded by $`\sqrt{D_0\mathbb E_U H/M}`$ by Cauchy and $`Z^2\le D_0 Z`$. Taking $`\delta`$ small and $`M=\lceil C_\epsilon D_0/p\rceil`$ large enough gives an average within $`\epsilon p`$ of the desired indicator. Normalizing costs at most that absolute error divided by $p$ in TV. Mixture weights incorporate the individual normalizers. This yields the upper bound of (1).

If both classes are pinned use the same ball for the left sums and pin each class score exactly after fixing these sums. Each score has at most $`2mr^2+1`$ choices and is now affine. Retain passing values only. The log overhead is $`O(\log(mr))=o(L)`$. For the upper bound the same argument also works at zero width by taking all classes pinned.

## Lower bound by the joint volume of two ellipsoids

We give the matrix step explicitly. It extends the deletion argument of `6668d3182`. In $d$ selected normalized coordinates, let $`x,y`$ be parts of independent random vectors, each supported on a translate of the lattice with step $`1/\sqrt r`$. Each full vector has density at most $`D_X,D_Y`$, respectively, relative to a product reference with selected atom bounds $`C/\sqrt r`$. Assume $`\|x\|^2,\|y\|^2\le H d`$ for $`H\ge1`$. Let $A$ now denote a positive diagonal matrix of weights. Suppose

```math
 \Pr\{|x^\top A y+b|\le\sqrt d\}\ge p_0\gt0
```

where $b$ can be any function of the two exterior parts. We claim

```math
 \prod_{i=1}^d\min(A_{ii},\sqrt r) \le D_XD_Y(C_{p_0} H)^d .\qquad (7)
```

All constants here allow the fixed reference atom constant. In the application the lattice step may be twice as large, which still permits the same disjoint cubes.

Draw $4d$ independent columns $`y_j`$ with their exteriors against one common row. Jensen gives simultaneous probability at least $`p_0^{4d}`$. Put $`t=1/r`$ and

```math
 B=\frac1{4d}\sum_j y_jy_j^\top,\qquad V=\sqrt{\det(B+tI)} .
```

Except with probability at most $`p_0^{4d}/2`$, we have $`V\ge c_{p_0}^d/D_Y`$. To prove it, the leverages $`y_j^\top(B+tI)^{-1}y_j/(4d)`$ sum to at most $d$. By symmetry, a low determinant event has probability at most twice its probability intersected with last leverage at most $`1/2`$. Delete that column, retaining the same divisor, to get $`B_-`$. The determinant only decreases and the last column satisfies

```math
 y_{4d}^\top(B_-+tI)^{-1}y_{4d}\le4d
```

by the rank-one inverse formula. Given the other columns, the last one is independent. Smooth it by a cube of side $`\sqrt t`$ about each lattice point. The resulting density is at most $`C^d D_Y`$ and the indicated ellipsoid, enlarged by these cubes, lies inside the same ellipsoid with right side $9d$ since $`B_-+tI\succeq tI`$. Its volume is at most $`C^d\sqrt{\det(B_-+tI)}`$. This proves the assertion by choosing $`c_{p_0}`$ sufficiently small.

For fixed columns of adequate determinant, first pay $`D_X`$ before fixing the row exterior under its product reference. The offsets are now fixed. Every passing row belongs to

```math
 \|x\|^2+\frac1{4d}\sum_j (x^\top A y_j+b_j)^2\le 2Hd .
```

The quadratic has matrix $`I+A B A`$ and nonnegative minimum. Put $`M=(I+A B A)^{-1}`$. After the same cube smoothing, all passing points lie in a translate of an ellipsoid with shape $`M+tI`$ and squared radius $`C H d`$. Indeed in its inverse metric the original radius is at most $`\sqrt{2Hd}`$ and the cube adds at most $`\sqrt d/2`$. The row probability is at most $`D_X(C\sqrt H)^d\sqrt{\det(M+tI)}`$.

### Why only one lattice loss is paid

We need the product of the two volumes for the **same** matrix $B$. For any $`B\succeq0`$ with $`\mathrm{tr}(B)\le H d`$,

```math
 \det(B+tI)\det\big((I+A B A)^{-1}+tI\big) \le \frac{[3(1+H)]^d}{\prod_i \min(A_{ii}^2,r)} .\qquad (8)
```

First cap the eigenvalues of $B$ at one to get $`B'`$. The first determinant loses a factor at most $`\prod_i(1+\lambda_i(B))\le(1+H)^d`$. This replacement only increases the second determinant by inverse monotonicity. Now cap the diagonal of $A$ at $`\sqrt r`$ to obtain $`A'`$. The second determinant again can only increase. Indeed the eigenvalues of $`A B' A`$ are those of $`(B')^{1/2} A^2 (B')^{1/2}`$, which decrease in order when $`A^2`$ is reduced. This uses no commutation with $`B'`$.

Every eigenvalue $`\lambda`$ of $`A' B' A'`$ is at most $r$. Hence $`1+t(1+\lambda)\le3`$. The second determinant after clipping is bounded by $`3^d/\det(I+A' B' A')`$, and

```math
 \det(I+A' B' A')=\det(A')^2\det(B'+(A')^{-2}) \ge \det(A')^2\det(B'+tI).
```

This proves (8), including singular $B$. Applying (8) to the row probability and using the lower bound on $V$ proves (7) by comparison with $`p_0^{4d}/2`$.

## Applying the bound after selection

Suppose a mixture with $K$ labels has overlap at least $`\alpha=1-\epsilon`$ with $P$. We can assume $`\log K\le2L`$. We detail the [retention argument](j20-check-resolution.md#from-retention-to-independence) because direct independence under retention would be false.

Split $`\min(P,Q)`$ by the posterior label under proposal $Q$. Labels retaining less than $`\alpha/2`$ of their original mass contribute at most $`\alpha/2`$. For some remaining label, its normalized retained law $R$ satisfies

```math
 R\le(2/\alpha)Q_j,\qquad R\le(2K/(\alpha p)) U.
```

Take two independent draws from $R$. The mask records which signs agree. Let $`X,Y`$ be the two vectors of group sums in the first copy contributed by agreeing and differing signs respectively, each normalized by $`\sqrt r`$. The copies have normalized sum vectors $`X+Y,X-Y`$. Subtracting the two band tests gives

```math
 \left|r\sum_i a_{b(i)}(X_{i,1}Y_{i,2}+X_{i,2}Y_{i,1})\right|\le w ,
```

where $`b(i)`$ is the class. Conditional on a mask, the doubled original component gives independent sides because all mixed quadratic terms cancel. This passes to limits on positive masks. Under the doubled fair law the mask is fair and the sides have independent coordinates.

Call a pair bad if one of its four fragments has fewer than $`r/4`$ signs. Under the fair mask the probability of at least $u$ bad pairs is at most $`2^m(C e^{-cr})^u`$ by independent binomial tails. Since the retained density costs only $`\exp(O(L))`$, we may require at most $`C_1(1+L/r)`$ bad pairs for a sufficiently large fixed $`C_1`$, with retained failure $`o(1)`$. Choose such a mask whose retained probability is also at least one quarter of each of the original doubled component and fair mask probabilities. Each ratio exclusion costs at most one quarter of the retained mass.

The retained joint law given this mask is dominated by $`16/\alpha^2`$ times the product proposal on the sides, and by $`\Delta=4(2K/(\alpha p))^2`$ times the product fair reference. Write $`f,g`$ for the proposal side densities relative to their fair references. The part with $`fg\gt4\Delta`$ has retained mass at most one quarter by the second domination. Thus the independent proposal gives at least $`3\alpha^2/64`$ mass to passing the slab with $`fg\le4\Delta`$. Exclude either density below a sufficiently small constant at a loss of at most twice that constant. Both remaining log densities on this event are between a fixed lower bound and $`O(L)`$. For fixed $`\eta\gt0`$, bin them in intervals of length $`\eta L`$. Some bin pair carries a fixed positive proposal mass on this event. Restrict the two sides independently to these bins and renormalize. Their joint passing probability is bounded below and their separate density bounds satisfy

```math
 \log(D_XD_Y)\le 2\log K+2\eta L+o(L)
```

by a passing point in those bins, the constant lower bounds on the two bin masses and $`\log(1/p)=o(L)`$.

Select both coordinates for each good pair in classes with $`h_j\gt1`$. Permute the column coordinates by partner exchange. If there were $n$ active pairs before bad pairs were removed, $`L\le(n/2)\log r`$ and $`n\to\infty`$ by the class-size assumption. Since $`1+L/r=o(n)`$, the selected dimension $d$ satisfies $`n\le d\le2m`$ eventually. Every selected coordinate has fair atom bound $`C/\sqrt r`$ by its fragment size. Restrict each side further to squared selected norm at most $`C_2(d+L)`$ at negligible loss. Indeed the independent normalized fair fragment sums have variance proxies at most one and squared-norm exponential moment at exponent $`1/4`$ at most $`2^{d/2}`$. Take $`C_2`$ large compared to the density exponents. This retains a fixed positive passing probability and changes the log density bound by $`o(1)`$.

Use (7) with $`H=C_2(1+L/d)`$ and diagonal $`A_{ii}=r\sqrt d\,a_{b(i)}/w`$, repeating class weights on both selected coordinates and scaling the whole test by $`\sqrt d/w`$. The exterior provides arbitrary offsets. Each selected coordinate contributes at least $`\log h_{b(i)}`$ because $`d\ge m_j`$ for active classes. The loss from discarded pairs is bounded by $`O((1+L/r)\max_j\log h_j)=o(L)`$ as each class count diverges. Hence

```math
 2L-o(L)\le 2\log K+2\eta L+o(L)+d\log(C_{\eta,\alpha} H) .
```

The last term is $`o(L)`$ since $`d\le2m=o(L)`$. Sending $`\eta`$ to zero proves (1).

## Comparisons, significance and verification

* **Primary comparison for concentration.** [Rudelson and Vershynin, v2, Theorem 1.5](https://arxiv.org/pdf/1402.4492v2#page=3) bounds the concentration of a fixed linear image at radius proportional to its Hilbert–Schmidt norm when **independent** input coordinates have a common small-interval bound. Its exponent uses the rounded stable rank with slack. The retained sides here can each have dependent coordinates. We use domination by product references and a determinant for a common row tested against random columns. The equal-rank examples distinguish label costs, without contradicting that concentration bound.
* **Primary comparison for mixtures.** [Montúfar, Theorem 16](https://arxiv.org/pdf/1008.0204#page=11) gives universal sufficiency and a cylinder cover bound for hierarchical models containing all interactions through a fixed order, including the same binary pairwise components at order two. This addresses exact coverage in the closure. It does not match a fixed-TV lower bound on a given band. A two-coordinate cylinder has at most four words, so a literal cylinder cover in (2) would still need exponentially many pieces in $mr$ by (4). Our upper bound uses dense components and permits global error.
* **What changes.** Relative to the equal-weight result, (8) keeps the lattice cutoff for each direction even if the retained covariance has off-diagonal entries. This yields a cost formula for unequal classes and a polynomial versus exponential conversion barrier that the one-number stable rank misses. The resource comparison is for known laws. The paid number of labels differs from the bit length of a formula indexing those labels. The example has equal residual cost within the given level. The large difference is in imposing that level on the whole cube.
* **Verification.** [Exact Python probes](j20-mix-anisotropic.py) check 729 determinant inequalities including 405 singular cases and 284 with mixed saturation and off-diagonal entries, 2,304 interval changes with 103 endpoint hits among the band choices, and 63 equal-energy pairs. [Lean](j20-mix-anisotropic.lean) checks scalar clipping, the row inflation bound, a correlated two-coordinate determinant comparison and the split-error implication at trust zero with standard axioms. The arbitrary-dimensional volume argument, asymptotics and transfer are handwritten. The earlier checks at `6668d3182` and `0e532f4bd` concern the cited input results only. No priority claim.
* **Remaining scope.** Reopen for a cost criterion at total log resolution of order $m$ or below outside the negligible-perturbation control, or for lattices without a common central level. An arbitrarily small positive band can be empty without the latter hypothesis. The two-scale theorem makes no assertion for general interacting backgrounds, unrestricted lists of weights or arbitrary observation protocols.
