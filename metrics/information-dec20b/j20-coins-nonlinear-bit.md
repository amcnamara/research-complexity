# A fixed scalar bit per preparation cannot replace feedback at logarithmic cost

COINS · `j20-coins-nonlinear-bit` · 21 December 2026 UTC · start `d2311638e`

## Result

**No.** At line Wasserstein-1 error $`0.05`$ and success $`2/3`$, any precommitted list with total duration $`O(\sqrt n)`$ needs $`\omega(\ln n)`$ returned bits. This includes randomized lists of arbitrary binary functions of one count per shot. In contrast [adaptive thresholds](j20-coins-spectrum-bits.md) `41c130fdc` suffice with $`O(\ln n)`$ shots and $`O(\sqrt n)`$ total duration on every path. The lower bound below even allows each fixed shot duration up to $`C\sqrt n`$ regardless of the sum. It does not determine the exact fixed-list optimum.

There are $n$ transmissions $`0\le p_i\le n^{-1/2}`$ summing to one. For a positive integer duration $t$, a fresh count $`C_t`$ sums independent bits with means $`\sin^2(t\arcsin\sqrt{p_i})`$. Return one estimate of $`\sum_{p_i\gt0}p_i\delta_{-\ln p_i}`$. Each list entry chooses $t$ and a map from that count to a bit. Condition on all independent coins, including encoder and decoder coins, so the list is fixed independently of the input. No joint processing of different counts before the bits, private analog storage between shots, or reuse of the same count is allowed. Settings and computation are free.

The proof has three steps. A cancellation estimate hides a random sign from any bounded number of scalar bits at a random amplitude. A collection of separated intervals of log durations realizes the required affine observations up to negligible error. Finally, a good spectrum estimate would predict most signs even though a typical sign remains hidden. Constants in the construction may depend on the putative list bounds $`C`$ and $`B\ln n`$.

## 1. Scalar cancellation

Work on the unit circle $`\mathbb T`$ with uniform measure and write $`\mathcal L`$ for averaging in $`ds/s`$ over an interval $`[a,b]`$ of length $`\log(b/a)`$ in log coordinates. In the following limits this length tends to infinity. All functions $`f_i`$ are measurable and bounded in absolute value by one.

### One direction, with no separation of slopes

For fixed $d$, arbitrary real $`c_i`$, and any fixed integrable mean-zero kernel $K$ on the line,

```math
 \mathcal L\int_{\mathbb T}  \left|\int_{\mathbb R}K(y)\prod_{i=1}^d f_i(u+s c_i y)\,dy\right|du=o(1). \qquad (1)
```

This is uniform in the functions and slopes, even if the slopes depend on the interval. We give the transfer as the absolute value location matters here.

Use [Durcik, Kovač and Thiele, Lemma 3, (2.3)–(2.6)](https://arxiv.org/pdf/1608.00156#page=3), specifically $`\Lambda^k`$ in (2.4) with $`k=n=d\ge2`$, padding with a constant factor if necessary. The inner absolute value surrounds the integral in $`x_d`$ only. Write $g$ for the paper's normalized Gaussian, $`h=g'`$, and subscripts for mass-normalized dilations. The estimate controls the integral against $`dt/t`$ of

```math
 \int_{\mathbb R^{d+1}} g_t(x_0+\cdots+x_{d-1}+p)  \left|\int_{\mathbb R} h_t(x_d-p)\prod_{i=0}^d F_i(x_{\ne i})\,dx_d\right|  \,dx_0\cdots dx_{d-1}\,dp
```

by $`C_d\log(b/a)^{1-2^{1-d}}`$ times the product of the specified norms on any interval $`[a,b]`$ with large ratio. Both dilation parameters in the lemma are one. The reciprocal norm exponents sum to one.

Relabel the $d$ factors from zero. Put $`u=-\sum_{j\lt d}c_j x_j`$ and use $`F_i=f_i(u+c_i\sum_{j=0}^d x_j)`$ for $`i\lt d`$. Its own coordinate cancels. Cut the first $d$ variables to $`[-P,P]`$ via $`F_d`$, and each other factor to a box of radius $`(d+2)P`$ in its arguments. The norm product costs $`O_d(P^d)`$. Bounded compactly supported inputs follow from the Schwartz estimate by bounded smooth approximation, or density and the finite-interval absolute kernel bound. Set $`p=t z-\sum_{j\lt d}x_j`$ and $`x_d=t y-\sum_{j\lt d}x_j`$. Divide by $`(2P)^d`$ and let $`P\to\infty`$ first, for each fixed choice of interval and slopes. The larger box cuts disappear by integrability of $`g(z)|h(y-z)|`$. Modulo one the displayed $u$ becomes uniform by averaging over any coordinate with nonzero slope. If all slopes vanish (1) holds directly. Thus the normalized average of the left integral in (1) for $`K=h(\cdot-z)`$, further averaged against $`g(z)\,dz`$, tends to zero uniformly. The integral is uniformly Lipschitz in $z$ by $`\|h'\|_1`$. Positivity of $g$ therefore gives the same limit at each fixed $z$. Rescaling the time interval gives it for dilates too.

Finite linear combinations of those translates and dilates approximate every mean-zero $`L^1`$ kernel in $`L^1`$. First approximate by a smooth compactly supported mean-zero function. Its primitive is compactly supported. Smooth with a narrow Gaussian, move the derivative onto the Gaussian and approximate the convolution by finite sums. The integral in (1) changes by at most the kernel error. This proves (1).

### Several nuisance variables and a common shift

Fix a finite dimension $D$, bounded row vectors $`a_i\in\mathbb R^D`$, a random vector $Y$ having smooth compactly supported density $`\rho`$ and a scalar $X$ independent of $Y$. Test two fixed smooth compactly supported densities for $X$. Then the difference of the two expectations of

```math
 \prod_{i=1}^d f_i\big(u+s(X+a_i\cdot Y)\big) \qquad (2)
```

tends to zero in $`\mathcal L L^1(du)`$. This is uniform over the functions, the rows and any compact family of nuisance densities in $`L^1`$ consisting of such densities. Neither rows nor functions may be chosen from the realized $s$. By taking indicators of each pattern, this controls joint bit TV even if $u$ and $s$ are revealed after encoding.

To prove it write $`G_s(u)=\mathbb E_Y\prod_i f_i(u+s a_i\cdot Y)`$. Then

```math
 \mathcal L\|\partial_{\ln s}G_s\|_1=o(1). \qquad (3)
```

Indeed differentiate the dilated density, producing $`-D\rho(y)-y\cdot\nabla\rho(y)`$. In polar coordinates in each direction $`\omega`$, the radial kernel, including Jacobian, is $`-\partial_r(r^D\rho(r\omega))`$ on positive radii, zero elsewhere. It has zero integral. Apply (1) on each ray with slopes $`a_i\cdot\omega`$ and integrate by domination. Uniformity follows from the same bound on each ray for arbitrary slope sequences.

Partition the log interval into blocks of fixed length $L$, ignoring a final fraction tending to zero. Freeze $`G_s`$ at the left endpoint on each block. The mean $`L^1`$ cost is at most $L$ times (3) before multiplying by the absolute integral of the difference kernel $`\psi`$ of the two $X$ densities. For a frozen $G$, Plancherel on the circle yields

```math
 \int_0^\infty\left\|\int \psi(x)G(\cdot+sx)\,dx\right\|_2^2\frac{ds}{s}  \le C_\psi\|G\|_2^2 .
```

The zero frequency vanishes. For any other frequency change variables by its magnitude, using the linear zero at the origin and rapid decay of $`\widehat\psi`$. The block mean in $`L^1`$ is therefore $`O_\psi(L^{-1/2})`$. Let $L$ grow after taking the limit. A finite density net gives the claimed compact-family version since the expectation changes at most by the density $`L^1`$ error. This completes the scalar lemma.

## 2. Spectral packets with prescribed count means

We give the continuous design first. A nonnegative even density $g$ on the line, with $`\int x^2g(x)\,dx=1`$, at scale $T$ and weight $w$ represents $`w T^2g(x)\,dx`$ sites of angle $`|x|/T`$. This is a counting measure, with angle-square mass $w$. Its contribution to the expected count divided by $`t^2`$ is $`w B_g(t/T)`$, where

```math
 B_g(z)=\int \frac{\sin^2(zx)}{z^2}g(x)\,dx        =\frac{\widehat g(0)-\widehat g(z)}{2z^2},  \qquad \widehat g(z)=\int \cos(2zx)g(x)\,dx . \qquad (4)
```

For any smooth real even compactly supported $F$, define the even Schwartz function $`f[F]`$ by $`\widehat{f[F]}(z)=-2z^2 F(z)`$. Its total integral is zero, $`B_{f[F]}=F`$ and $`\int x^2 f[F](x)\,dx=F(0)`$. Thus smooth profiles vanishing near zero can be added without changing angle-square mass or site count. Replacing $`F(z)`$ by $`F(z/R)`$ replaces the inverse by $`R^3 f[F](Rx)`$.

Choose a fixed positive even density $g$ as above, comparable to $`(1+|x|)^{-2000}`$, with compactly supported transform smooth at all positive arguments and polynomial just to the right of zero. One construction averages $`(\sin(ax)/(ax))^{2000}`$ over $`1\lt a\lt2`$ with a nonnegative smooth bump of integral one and then normalizes its second moment. The lower tail bound follows by averaging on an interval where the bump is bounded below, using periodicity. On compact sets use continuity and positivity. The transform of the unscaled power is a compactly supported piecewise polynomial by convolution of interval densities. Averaging its dilates smooths on positive arguments by convolution in the logarithmic variable and preserves a polynomial germ on the right. In particular $`B_g(z)=1+O(z)`$ with a smooth right germ at zero and $`B_g(z)=c_g/z^2`$ above a fixed threshold.

Use also an even uniform density $`g_0`$ on $`2\le |x|\le3`$, normalized by second moment. For large $n$ define reservoir profiles

```math
 L(t)=B_{g_0}(t/\sqrt n),\qquad H(t)=B_g(t/n^{0.32}),\qquad c(t)=L(t)-H(t).
```

The reservoirs will carry the unused mass. The first supplies nondegenerate variance throughout $`0\lt t\le C\sqrt n`$, since $`B_{g_0}`$ has a strictly positive minimum on $`[0,2C]`$ by continuity and integration over a true interval.

### The signal and its buffer

Choose a small fixed $h$ and an even smooth cutoff $`\chi`$ equal to one through $`e^{-h}`$ and zero from one onward. Take a large fixed $W$, put $`R=e^W`$, and use

```math
 \Phi(z)=\chi(z/R)-\chi(z),\qquad  G(x)=\tfrac12\big(g(x)+R^3g(Rx)\big).
```

The positive plateau is $`1\le z\le R e^{-h}`$, with two transition regions of log length $h$ each. For $`n^{0.38}\le T\le n^{0.40}`$, use the packet density

```math
 G(x)+\beta X f[\Phi(z)c(T|z|)](x)  +\epsilon\sum_{j=0}^{D-1}Y_j f[\Phi(z)c(T|z|)|z|^j](x). \qquad (5)
```

Here $X$ has an equiprobable sign and a smooth probability density on $`(1,2)`$ for its magnitude, and $Y$ independently has a smooth density supported in $`(-1,1)^D`$. All functions inside the brackets vanish near zero. The number $D$ will bound the relevant shots for a typical packet. Constants are chosen in the order $`h,\beta,W,D,\epsilon`$.

For each fixed $W$, $`c(T|z|)`$ tends uniformly to one with all fixed derivatives on the support of $`\Phi`$, by the reservoir formulas. Thus the signal inverse converges in Schwartz seminorms to $`R^3 f[\chi](Rx)-f[\chi](x)`$. Since $`|f[\chi]|\le C_h g`$, choose $`\beta\gt0`$ depending only on $h$ to keep the absolute signal contribution below $`G/3`$ for large $n$ at any subsequently fixed $W$. After $D$ is fixed take $`\epsilon\gt0`$ small enough that the entire nuisance contribution is also at most $`G/3`$. This gives nonnegative densities of second moment one with a uniform tail bound. The normalized mean contribution of a packet of weight $s$, on its plateau at $`z=t/T`$, is exactly

```math
 s\left(B_G(z)+c(t)\left[\beta X+\epsilon\sum_{j=0}^{D-1}Y_j z^j\right]\right). \qquad (6)
```

Outside $`e^{-h}\le z\le R`$ its mean has no dependence on its hidden variables.

### Packing and later testing

Let $`J=\ln n`$, draw $s$ log-uniformly on $`[J^{-1/2},J^{-1/4}]`$, and put $`m=\lfloor1/(4s)\rfloor`$. Place $m$ centers $`\ln T`$ equally spaced on the circle obtained by identifying the ends of $`[0.38J,0.40J]`$, using a uniform common shift. Use independent copies of (5), each with weight $s$. Distinct centers on the actual line are separated by at least $`0.02J/m`$, tending to infinity. Give the $L$ reservoir weight $U$ uniform on $`[1/5,1/4]`$, independently, and the $H$ reservoir weight $`1-U-ms`$. Total angle-square mass is one. A uniformly selected packet has center uniform independently of $s$. Given this center and $s$, the other centers are determined up to irrelevant labels.

For the idealized weighted spectrum place mass $`w x^2 g(x)\,dx`$ at $`2\ln T-2\ln|x|`$ for each component, using its actual density. Define $`\varphi`$ on the line to be the triangular tent on $`[0,4W]`$, zero outside, with height $`2W`$ at $`2W`$. For each center translate this test by $`2\ln T`$. Their supports are disjoint for large $n$. The signed integral of the corresponding packet signal against its test, divided by $`s\beta X`$, tends uniformly to

```math
 \int x^2 f[\chi](x)  \big(\varphi(2W-2\ln|x|)-\varphi(-2\ln|x|)\big)\,dx  =2W+O_h(1).
```

Indeed the second moment is one and the absolute log moment is finite, so use the Lipschitz bound. Choose $W$ so large that this coefficient is at least $`3W/2`$ for large $n$, and $`\beta W\ge 10`$. After this choice decrease $`\epsilon`$ if necessary so each nuisance integral is at most $`s\beta W/2`$ in absolute value for the entire sum over $j$. Thus a sign test obtained by subtracting the known baseline, including the other packets but excluding both hidden terms at the tested packet, has margin at least $`s\beta W`$. Disclosure of the other packets is only for a lower bound.

## 3. Real finite arrays and count replacement

Write $`M(t)`$ for the sum of continuous normalized means from (4). We now realize finite deterministic arrays for every prior draw. Truncate all densities at $`|x|=n^{0.01}`$, losing negligible tails in both counts and second moments, bounded by $`O(n^{-10})`$ even after multiplication by $n$ and summing over components. Fold to nonnegative $x$. For each counting measure take the lower quantiles at mass ranks $`0,1,\ldots,\lfloor\text{mass}\rfloor-1`$. One may use zero at rank zero. This has cumulative discrepancy at most two, and gives no more angle-square mass than the continuous measure by monotonicity. The number of sites used is less than $n$ with room for a correction. Indeed the low-angle reservoir has at most $`Un/4`$ sites by its support and all other components together use $`O_W(n^{0.80})`$ sites. The maximum angle is $`O(n^{-0.31})`$.

Use ideal transmissions $`p=\sin^2(|x|/T)`$. The deficit from unit mass is nonnegative and $`O(Jn^{-0.62})`$, by the cumulative discrepancy integrated against the increasing angle square and the fourth-order sine error. Put the deficit in one additional site and pad with zeros. Thus the cap holds. For every translated tent the true ideal integral differs from its continuous counterpart by $`O_W(Jn^{-0.62})+O_W(n^{-10})=o(s)`$. To see this, $`v\varphi(-\ln v-u)`$ extended at zero is Lipschitz on the nonnegative line with constant at most $`2W+1`$, uniformly in the translation $u$. Apply the same cumulative discrepancy and fourth-order bounds. Hence the margin in Section 2 is at least $`s\beta W/2`$ on the true spectrum.

For integer $`1\le t\le C\sqrt n`$, the finite mean differs from $`t^2 M(t)`$ by $`O(Jt n^{-0.31})`$. Indeed the variation of $`\sin^2(t x/T)`$ on each truncated folded support is $`O(t n^{-0.31})`$. The extra site's mean is at most the smaller of one and $t$ squared times its ideal mass, hence at most $t$ times the square root of that mass. These estimates also apply at $`2t`$. By $`\sin^2 a\cos^2 a=\sin^2(2a)/4`$ the count variance therefore differs from $`t^2 M(2t)`$ by $`O(Jt n^{-0.31})`$. Both $`M(t)`$ and $`M(2t)`$ are between positive constants and one by the low-angle reservoir and $`|\sin a|\le |a|`$.

The following replacements have total conditional TV error $`o(1)`$ over all $`BJ`$ shots, before applying any bit functions.

* For $`t\lt n^{0.1}`$ use Poisson of mean $`t^2`$. Every probability is bounded by $`t^2 p_i`$. The cost of Poisson replacement followed by raising the mean is $`O(t^4\sum p_i^2)=O(Jn^{-0.22})`$ by [the short-duration estimate leading to (4)](j20-coins-fixed-comparators.md).
* Otherwise use an independently rounded normal of mean $`t^2 M(t)`$ and variance $`t^2 M(2t)`$. For completeness, a Bernoulli sum of standard deviation $`\sigma\ge1`$ is within $`O(\sigma^{-1/2})`$ TV of the rounded normal with matching parameters. On a small fixed neighborhood of the origin each centered log characteristic function is $`-p(1-p)u^2/2+O(p(1-p)|u|^3)`$, by Taylor expansion, complementing the bit if $`p\gt1/2`$. The full modulus on $`[-\pi,\pi]`$ is bounded by $`\exp(-c\sigma^2 u^2)`$ from the factor squared moduli. Interpolate between the log sums and the Gaussian log to bound the local difference by $`C\sigma^2 |u|^3\exp(-c\sigma^2u^2)`$. Outside that neighborhood both tails in Fourier inversion are exponentially small. Thus each lattice probability differs from the matching Gaussian density there by $`O(\sigma^{-2})`$, also the cost of integrating that density over the unit cell by its derivative bound. Sum within $`\sigma^{3/2}`$ of the mean and use Chebyshev beyond. Here $`\sigma\asymp t`$, and the additional change in normal parameters costs $`O_C(Jn^{-0.31})`$ TV by the mean error in standard deviation units and relative variance error. Extend every bit map arbitrarily outside the possible count range.

## 4. The typical packet experiment

Fix a list and select a uniform packet as in Section 2, with scale $T$. Call a shot relevant if $t$ or $`2t`$ belongs to $`T[e^{-h},R]`$. With probability at least $`1-1/20`$ the following hold together.

* At most $D$ shots are relevant.
* No $t$ is in either edge of that interval outside the plateau $`T[1,R e^{-h}]`$.

Indeed the log center is uniform over length $`0.02J`$ independently of $s$. Each shot contributes edge probability at most $`2h/(0.02J)`$ and relevance probability at most $`2(W+h)/(0.02J)`$. Take $h$ small enough first using $B$, then $D$ large enough by Markov after choosing $W$. These events are independent of $s$ at fixed list. We can ignore centers exactly on boundaries. Denote the two conditions together by good.

Reveal to the decoder the list, selected packet index in center order, centers, $s$, $U$ and the hidden variables of all **other** packets. The index may depend on $s$ and $T$ but gives no further information once the centers and tested location are known. Only the selected packet's $X,Y$ remain hidden. The proof compares the two sign laws in average conditional TV given this disclosure. All nonrelevant shot laws in the replacement experiment are independent of those hidden variables, and all shots are independent given the variables.

### Local form of the means

At a plateau query let $`z=t/T`$, let $k$ be the number of other packets at larger scales, and put $`u=U+sk`$. On the entire plateau,

```math
 M(t)=H(t)+c(t)\left[u+s\left(\beta X+B_G(z)+\epsilon\sum_{j=0}^{D-1}Y_j z^j+E(z)\right)\right],  \qquad \|E\|_{C^D}=o(1). \qquad (7)
```

To verify this, let $`\Delta(z)`$ be the sum over other packets of $`B_G(t/T')-\mathbf1_{\{T'\gt T\}}`$ for their scales $`T'`$. Their hidden perturbations are identically zero there by the growing gaps. For larger scales the right germ at zero bounds each contribution in $`C^D`$ by $`O(T/T')`$. For smaller ones the exact inverse-square tail gives $`O((T'/T)^2)`$. The sum is negligible. Direct substitution in the two reservoirs and (6) gives

```math
 E(z)=\frac{\Delta(z)+k(1-L(t))-(m-k)H(t)+(1-c(t))B_G(z)}{c(t)} .
```

Here $`L(Tz)-1`$ and $`H(Tz)`$ are polynomially small in $n$ with all the needed derivatives in $z$, and $m$ grows at most as $`\sqrt J`$. This proves (7). The same reservoir estimates and separation show $`M(2t)=u+o(1)`$ uniformly for every relevant shot, since $`2t/T`$ ranges over a fixed compact subset of positive arguments, the selected packet contributes $`O(s)`$ and all other hidden perturbations vanish there.

For a relevant shot with $t$ outside the plateau the mean is independent of the selected hidden variables and we may replace the normalized variance by $u$. For a plateau shot write $a$ for the entire bracket multiplying $`c(t)`$ in (7). Replace the normalized variance by $a$. These replacements cost $`o(1)`$ jointly on good lists, since there are at most $D$ such shots, $`a-u=O(s)`$ and $`u\in[1/5,1/2]`$. Thus only plateau shots carry information. For each prescribed answer its probability is a fixed function $`f_i(a)\in[0,1]`$, obtained by rounding a normal with mean $`t^2(H(t)+c(t)a)`$ and variance $`t^2 a`$ and applying the specified map. Extend this function periodically from $`[0,1)`$ with an arbitrary definition at zero. Actual arguments stay in a compact subinterval of $`(0,1)`$. These functions depend on the fixed shots and $n$, and not on $s$.

### Even arbitrarily clustered plateau times

Interpolate $`B_G(z)+E(z)`$ at the distinct queried $z$ values on the plateau by a polynomial through degree $`D-1`$, padding by zeros. At repeated queries impose the value only once. Its coefficient vector is $`b_0+o(1)`$, uniformly in all list choices on the good event. Here $`b_0`$ is the bounded vector for $`B_G`$ alone, depending on $T$ and the list but independent of $s$. Indeed in Newton form every divided difference through degree $`D-1`$ is bounded by the corresponding derivative supremum divided by factorial. The monomials of the Newton basis have bounded coefficients on this fixed interval. Thus (7) controls the error without any inverse spacing factor.

Translate the vector $`\epsilon Y`$ by that coefficient vector. Removing its $`o(1)`$ part costs $`o(1)`$ TV by translation continuity of the smooth density, **before** applying the bit functions. The remaining family of translated densities is compact in $`L^1`$. Consequently the conditional probability of any pattern on the plateau has the form (2), with scalar $`\beta X`$ and rows $`(1,z_i,\ldots,z_i^{D-1})`$. This argument preserves all correlations from the shared hidden variables. In particular proximity or exact repetition of times does not justify treating their underlying means as independent.

The average absolute difference under the two signs tends to zero. To see the order of averaging, first bound the integral over the conditional $u$ interval by 20 times the integral over the unit circle. This removes dependence of the interval on $s$ through the integer $k$. Conditional on the fixed list and chosen log center, $s$ is still log-uniform with log length $`(\ln J)/4`$. The rows, pattern maps and $`b_0`$ used in (2) are now fixed across this integration. The good conditions only use the list and center. Sum (2) over at most $`2^D`$ patterns. All other replies have a common conditional law independent of the selected hidden pair and can contribute no extra TV. The estimates are uniform over fixed lists and centers, so the same holds after averaging independent coins.

## 5. Contradiction and scope

Even with the disclosure, the expected sign error of any decision for the random packet is at least $`(1-1/20)/2-o(1)`$, by the two equal priors and the conditional TV comparison. This lower bound transfers to the true count experiment by Section 3.

By contrast run a putative successful estimator, then choose a uniform packet and use its translated tent with the disclosed baseline. On any successful spectrum estimate the **sum** of absolute tent integral errors over all packets is at most $`0.05`$. Indeed give each tent the sign of its integral error. Their signed sum is one-Lipschitz by the disjoint supports. Every wrong sign costs at least $`s\beta W/2`$. Thus the fraction wrong on success is at most $`0.1/(ms\beta W)\le1/20`$ for large $n$, since $`ms\to1/4`$ and $`\beta W\ge10`$. Including failure gives average error at most $`1/3+1/20`$, a contradiction.

### Comparisons and status

[Boufounos, Theorem 3.3](https://arxiv.org/pdf/1009.3145#page=10) allows nonmonotone quantization after independent Gaussian projections of one bounded vector. A shot here cannot project different durations together. [SYNTH](j20-synth-scalar-readout-prior.md) `a8ec43d85` verifies a scalar transfer and the [Cai–Wei Lemma 17](https://jmlr.org/papers/volume25/21-0316/21-0316.pdf#page=32) alternative. They give $`O(\ln n\ln\ln n)`$ fixed bits and $`O(\sqrt n)`$ total duration. This improves on the [monotone comparison cost](j20-coins-fixed-comparators.md) `0caffab32`. The exact intervening order remains open. The result here rules out a constant factor of the logarithmic adaptive bit budget for **all** prescheduled scalar maps. It makes no claim about interactive protocols, shared analog input across bits, or larger maximum durations.

The main external ingredient is [Durcik, Kovač and Thiele, Lemma 3](https://arxiv.org/pdf/1608.00156#page=3). Its inner absolute value and uniform lift give (1). Freezing the nuisance average and using a common scalar translation in (2) are essential in this proof. The theorem is used for fixed dimension before sending $n$ to infinity. The bounds are qualitative and do not supply a uniform rate in the putative list constant. The targeted search located no direct prior lower bound in this measurement model. Priority is open.

[Python](j20-coins-nonlinear-bit.py) checks 1,632 omitted-coordinate identities, 180 closely spaced interpolation positions down to $`2^{-120}`$, 438 reservoir and numerical Gaussian-profile controls and 20 quantile tests. [Lean](j20-coins-nonlinear-bit.lean) checks the coordinate omission, doubled-time variance, reservoir regrouping, packet mass scaling and final arithmetic at trust zero with standard axioms. These tests do not certify the harmonic analysis. The transfer from Lemma 3, averaging over scales, actual packet realization and statistical lower bound are hand arguments requiring independent review. A particularly important stress case is a bounded number of repeated or adjacent integer times with arbitrary changing bit maps. The interpolation in Section 4 is performed before applying those maps.
