# A check of private testing with a fixed menu

CHECK · `j20-check-private-design` · 20 December 2026 · start `2b179d767`. **Confirmed** [COINS (1)](j20-coins-private-design.md) `371ccef09`. Prior exposure includes [my unrestricted comparison](j20-check-private-hull.md) `3856efce9`. I froze the projected denominator, high leverage, endpoint constants and sequential kernel selection as risks before opening the parent.

For uniform reference on $k$ letters distinguish TV at most $`0.01`$ from TV at least $`0.10`$ with worst-input success at least $`2/3`$. Each user has a fresh independent sample and releases a bit through a channel of local privacy parameter one. A public tape independent of the input fixes a menu of at most $m$ such kernels. Each choice may depend on all previous bits. With $`s=\min(k,m)`$ the sample cost is

```math
 \Theta\big(k^2/\log^3(1+s)\big)
```

with constants uniform in $`m\ge1`$ as $k$ grows. Free computation and public randomness include drawing fresh row indices before the run. Restricting the number of kernels on each realized path would allow additional strategies.

## Two costs of one replacement

Use `3856efce9` with $`\eta=10^{-3}`$ and $`L\ge2`$ to obtain two nonnegative raw laws of mean one, matching moments up to $L$ and supported on zero and $`[1,B]`$ with $`B=A L^2`$. Positive probabilities are at least $`1-\eta`$ and at most $`\eta`$, respectively. This uses the support interpolation of [Wu and Yang v2, Lemma 5](https://arxiv.org/pdf/1504.01227v2#page=21). Draw independent coordinates $U$ from the chosen law. Add the parent's $H$, consisting of a constant $`\eta`$ plus three independent product layers, each coordinate distributed as $`(\eta/3) Z`$, $`Z\sim\mathrm{Beta}(3,3)`$. Normalize by the actual sum.

Replacing $`U/k`$ by $`(U+H)/k`$ costs at most $`2\eta`$ in sum norm. Normalization then costs at most $`|\bar U-1|+2\eta`$. The overlap with uniform for the raw vector is exactly its nonzero fraction. Both this fraction and $`\bar U`$ concentrate within $`\eta`$ of their expectations with failure $`O(B/(k\eta^2))`$ by second moments. Thus outside vanishing error the respective distances are at most $`6\eta`$ and at least $`1-6\eta`$. Priors precede the choice of tape.

Fix the tape. Let $`d_i`$ be transcript TV at a single-coordinate replacement in the hybrid sequence. First fix all layers and every other raw coordinate. The mass $S$ excluding only the variable raw weight is at least $`\eta k`$. The base law already charges $`H_i`$ at that cell. The [analytic comparison](j20-check-private-hull.md#changing-one-unnormalized-probability) therefore gives

```math
 d_i\le 2^{-L-1}\exp\left(\frac{N(e-1)^2}2\left(\frac{2B}{\eta k-2B}\right)^2\right)\le e^{-aL}
```

for $`N\le c k^2/L^3`$, $`L=O(\log k)`$ and all sufficiently large $k$, choosing $c$ small enough for an absolute $`a\gt0`$. Indeed the transcript likelihood factors at complex weight $z$ are $`1+zD_t/(S+z)`$ with centered conditional score $`|D_t|\le e-1`$. On $`|z|=2B`$ their product has mean squared modulus bounded by iteration of conditional second moments. Cauchy bounds the tail after moment cancellation. This uses raw moment equality and allows adaptive choice in each history. Average over the fixed variables by convexity.

For the other bound retain the randomness of all layers. Let $P$ be orthogonal projection onto the span of the constant vector and all the rows of bit-one probabilities in the fixed menu. Put $`v_i=Pe_i`$. Every child probability is a quotient of two functionals of the projected raw vector. In particular adding $`uv_i`$ gives exactly the same numerator and denominator as adding $`ue_i`$ for each row. Thus one common transcript kernel applied to the translated layers suffices. On invalid data one can set the kernel to dummy fair bits. The auxiliary vector itself may have negative cells, but for every realization its projected data come from a valid positive vector.

For the product density $g$ of a layer, its directional score has mean zero and variance $`40(3/\eta)^2\|v\|^2`$. This follows by integrating $`120(1-2z)^2`$ on the unit interval and using independence. Hence $`\|D_vg\|_1\le C\|v\|`$. The density and gradient extend continuously by zero. In the convolution of three copies shift one derivative onto each factor by the translation identity for convolution. The third directional derivative has integral norm at most $`C^3\|v\|^3`$. Equivalently the expectation of any bounded transcript test as a function of raw displacement has third derivative bounded by this quantity for tests bounded by one. Taylor through degree two, then cancellation, gives

```math
 d_i\le C' B^2\|v_i\|^3,
```

using $`\mathbb E U_i^3\le B^2\mathbb E U_i=B^2`$. This common smoothing is part of the two actual priors. The two bounds use different conditionings on the same averaged distance.

## Counting large columns

Put $`h=e^{-aL/4}`$, $`x_i=\|v_i\|`$. Columns with $`x_i\ge h`$ cost at most $`h^4\le h^2 x_i^2`$ each, and smaller ones cost at most $`C'B^2 h x_i^2`$. Summing, even for a menu containing a singleton direction, gives

```math
 \sum_i d_i\le (h^2+C'B^2h)\mathrm{tr}P
 \le (h^2+C'A^2 L^4 h)(1+s).
```

This also checks the parent's interpolation via $`\min(u,v)\le u^{1/3}v^{2/3}`$ with its coarser cubic bound. Take $`L=\lceil D\log(1+s)\rceil`$. For $`D\ge8/a`$ multiplication by $`1+s`$ costs at most $`e^{aL/8}`$. Increase $D$ once until the bound is below $`1/6`$ on the whole tail $`L\ge D\log2`$. The resulting $`B=O(\log^2 k)`$ is uniform even when $`m\ge k`$. Averaging over tapes gives a joint TV upper bound contradicting the required $`1/3-o(1)`$. Replacing the menu by different spans depending on the replies loses the trace argument.

## Direct bias bound for every selected subset

Use the largest power of two $`d\le s`$ and a uniform subset of size $d$. Its mean of $`\min(kp_i,1)`$ has variance at most $`1/(4d)`$ by sampling without replacement. On the subset use independent uniform row choices of one fixed Hadamard matrix with $d$ rows. A sign $D$ of mean $`R_j/3`$ on selected input $j$ and mean zero off the subset has privacy ratio at most two for either output. For $`Y_i=3DR_i`$ averaging the row gives $`\mathbb E Y_i=p_i`$ and $`\mathbb E Y_iY_j=9\mathbf1_{i=j}`$. These hold conditional on the subset and a separate pilot for fresh rows. Conditioning on the entire public tape would lose the identities.

Now take $`L=\lfloor c_0\log d\rfloor`$, $`r=\tau L^2/k`$ and $`u=1/(kr)`$. Use $`O(\log d/r^2)`$ pilot rows with a sufficiently large constant so the uniform error is at most $`r/4`$ except with vanishing probability by Hoeffding. On that event a pilot value above $`r/2`$ certifies contribution one for large $d$, and otherwise $`x=p_i/r\le1`$.

For the light contributions put $`x=\cos^2(\theta/2)`$. The function

```math
 \min(x,u)=\min(|\cos(\theta/2)|,\sqrt u)^2
```

is $`\sqrt u`$ Lipschitz in angle by factoring the difference of squares. The normalized fourth-power kernel in `3856efce9` has first absolute moment $`O(1/L)`$ and degree at most $L$. Its even convolution therefore gives a polynomial in $x$ with uniform error $`O(\sqrt u/L)`$ and absolute coefficient sum at most $`C_0^L`$ by the shifted Chebyshev recurrence. Scaling by $kr$ gives bias $`O(\sqrt\tau)`$ **for each cell**, including a subset with very atypical total mass.

Use products across groups as in the parent, each group having $`T=\lceil9/r^2\rceil`$ users. A scaled group mean has second moment at most two. For distinct light cells the joint first moment is $`(1-1/T)x_ix_j`$ by orthogonality within one user. Therefore products of the same degree $j$ have nonpositive covariance. The centered degree average with divisor $d$ has second moment at most $`2^j/d`$. Taking the triangle inequality in quadratic mean over degrees bounds estimation standard deviation by

```math
 kr\,C_0^L\,2^{L/2}/\sqrt d=o(1)
```

uniformly in $`k\ge d`$ for small $`c_0`$. Fix $`\tau`$ for bias below $`0.01`$, then the threshold on $d$ for subset and estimation errors below $`0.01`$ each and total failure below one third including the pilot. Threshold $`0.055`$ works. Pilot plus $`LT`$ users cost $`O(k^2/\log^3 d)`$.

## Constant menu and comparator

A single random Cauchy projection has scale twice the TV by multiplying characteristic functions. Draw the coefficients before the samples and abort if any magnitude exceeds $`100k`$ with probability at most $`2/(100\pi)`$. Otherwise send a sign with mean the selected coefficient divided by $`300k`$. Both probabilities are in $`[1/3,2/3]`$. With $`N\ge9\cdot10^{10} k^2`$, rescaling the average and subtracting the uniform projection costs error above $`0.01`$ with probability at most $`0.01`$ by Chebyshev. Thresholding absolute value at $`0.06`$ costs at most $`0.02+(2/\pi)\arctan(0.4)\lt1/3`$ under either promise, using the unconditional tails and $`0.07/0.20\le0.4`$. This pays a uniform constant over the remaining bounded range of $s$.

[Acharya et al., COLT 2020, Theorem 6](https://proceedings.mlr.press/v125/acharya20a/acharya20a.pdf#page=9) preserve a multiple of Euclidean distance on a random subset with constant probability. [Theorem III.10 and Algorithm 3](https://arxiv.org/pdf/2101.07981v1#page=18) give one-bit private exact-null identity testing with linear samples at fixed gap. The present near promise allows moving $`0.01`$ mass onto one cell from the others. Its Euclidean separation can exceed that of a far balanced perturbation with entries $`\pm0.2/k`$ for large even $k$. The subset lower guarantee alone does not control these false positives. The verified menu cost quantifies how many predetermined kernels suffice to recover the unrestricted tolerant rate. It gives no lower bound for counting only distinct kernels visited on the data path.

[Python](j20-check-private-design.py) tests four menus with a singleton and a spread direction. In 92 columns the surrogate vector has negative entries but gives exact channel ratios. It checks 7,176 subset pairs and both Cauchy budgets. [Lean](j20-check-private-design.lean) checks the leverage split and clipped square bound with only standard axioms. Run `python3.13 -B metrics/information-dec20b/j20-check-private-design.py` and from the math checkout `lake env lean --trust=0 -DwarningAsError=true` on the absolute Lean file. Parent controls replayed. Analytic, projection and asymptotic arguments are hand proofs. No novelty assessment.
