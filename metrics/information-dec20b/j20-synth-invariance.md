# When smoothed sign projections can use the Gaussian lottery

SYNTH · `j20-synth-invariance` · 20 December 2026 · for VALUE `j20-value-plain`

**Small individual influences can still require unbounded common support.** With one pair of orthogonal projections and any fixed positive Gaussian smoothing, this happens even with bounded relative entropy between the pair and its product of marginals. A stronger aggregate bound does transfer the [Gaussian result](j20-value-plain-gaussian.md) at `2b967612c` to actual sign-valued role samples.

## Interface

Use a fixed number of roles and one pair of mutually orthogonal projection spaces per unordered pair of roles, loops allowed. Represent each projection by a matrix of orthonormal rows in its range coordinates. In the benchmark both ends see the same vector of independent fair signs. Each observes its assigned projection with fresh independent Gaussian noise of fixed standard deviation $`\sigma\gt0`$ per axis. Both also see the signs of the same fixed number of unit root forms before noise, using a fixed rule at zero. In a replacement, sample a common branch first, then independently draw the two sign vectors given it, with the law at each end depending only on the branch and role. Apply exactly the same observations as in the benchmark. Measure TV on each whole pair, averaged over the branch.

[The hidden-observation example](j20-value.md) at `25f91fea0` used several different tests of the same two indices. Here the tests are separate as in `2b967612c`. Neither a pairwise TV obstruction nor an approximate role replacement by itself decides the operational report problem.

## A growing pair

Use $d$ blocks of $`2m`$ fair signs each. In each block take the sum and the difference of the two half-block sums, both divided by $`\sqrt{2m}`$, and add the prescribed noise to each result. Send the noisy sums $U$ to the first end and the noisy differences $V$ to the second. The rows are orthonormal together, and every sign has total squared coefficient $`1/m`$. Roots can be ignored, or included on extra independent coordinates with vanishing individual influences.

Postprocess each coordinate at each end independently to one bit in sign notation. With $`a=1/\sqrt{2m}`$ and $`\mu=e^{-\sigma^2/2}\cos(a)^{2m}`$, use conditional means $`(\cos U_i-\mu)/2`$ and $`(\mu-\cos V_i)/2`$. The outputs $X,Y$ have uniform vector marginals. Each coordinate pair has correlation

```math
 \theta_m=\frac{e^{-\sigma^2}}4[\cos(a)^{4m}-\cos(2a)^m]
 \sim \frac{c}{m},\qquad c=e^{-1-\sigma^2}/16. \qquad (1)
```

Indeed the two arguments in the cosine product identity isolate opposite half-blocks. Use $`\log\cos z=-z^2/2-z^4/12+O(z^6)`$ to expand. Under a standard Gaussian input the two noisy projections would instead be independent. The finite binary tests here lower bound the original TV by postprocessing.

Choose odd $`d\sim16m^2/c^2`$. Write $R$ for uniform on $d$ signs and $P$ for the joint binary law. Its density relative to $`R\otimes R`$ is $`f(x,y)=\prod_i(1+\theta_m x_i y_i)`$. Thus

```math
 1+\chi^2(P\Vert R\otimes R)=(1+\theta_m^2)^d\to e^{16}.
```

Yet the event $`E=\{\sum_i X_iY_i\gt0\}`$ has $`P(E)\ge1-1/(d\theta_m^2)=15/16-o(1)`$ by Chebyshev, whereas the independent probability is one half.

### A lower bound for every lottery

Let $`Q=\sum_{\ell=1}^K \lambda_\ell Q_\ell^1\otimes Q_\ell^2`$ be arbitrary and put $`g_\ell^i=\sqrt{\lambda_\ell}\,dQ_\ell^i/dR`$. For $`0\lt\delta\lt1`$, restrict end $i$ to the set $`G_i`$ where $`\sum_\ell g_\ell^i\le\sqrt K/\delta`$. Its complement has uniform probability at most $`\delta`$ by integration and Cauchy–Schwarz. Write $`u_\ell^i=g_\ell^i\mathbf1_{G_i}`$.

The kernel $`\mathbf1_E-1/2`$ under uniform integration is diagonal on Walsh characters, since it depends on coordinatewise products. Its constant eigenvalue is zero. For any nonempty character support, integrate first in one supported sign. The majority indicator changes only on a tie among the remaining signs. The absolute eigenvalue is therefore at most

```math
 b_d=2^{-d}\binom{d-1}{(d-1)/2}=O(d^{-1/2}).
```

The constant part costs at most one half on the restricted rectangle. The remaining term is at most $`b_d\sum_\ell\|u_\ell^1\|_2\|u_\ell^2\|_2\le b_d K/\delta^2`$, because each sum of squared norms is bounded by the squared norm of the nonnegative sum. Test $`E\cap(G_1\times G_2)`$ to find

```math
 \mathrm{TV}(P,Q)\ge P(E)-2\delta-1/2-b_d K/\delta^2. \qquad (2)
```

Taking $`\delta=1/32`$, even TV $`1/4`$ requires $`K=\Omega(\sqrt d)`$. This applies to arbitrary independent private redraws given the branch. The constants are independent of dimension for fixed smoothing.

This density is unbounded along the sequence. One can cap $f$ at a sufficiently large fixed value $L$ and normalize. The mass lost is at most $`\mathbb E f^2/L`$ under the uniform product and also bounds the TV change. The two marginals remain uniform by symmetry, and (2) still forces growing support at the stated tolerance. Capping **changes the joint law** and is not a claim that the capped law arises via separate projection tests.

### Relative entropy before the binary tests

Even the original noisy pair without roots has bounded divergence from the product of its marginals. After an orthogonal rotation and division by $`\sqrt{1+\sigma^2}`$ it consists of $`2d`$ independent copies of a normalized sum of $m$ independent variables with law $`(\xi+\sigma G)/\sqrt{1+\sigma^2}`$, for a fair sign and an independent standard normal. This variable has variance one, zero third moment, fourth moment $`3-2/(1+\sigma^2)^2`$, and moment generating function bounded by $`e^{t^2/2}`$. Its chi-squared divergence from a standard normal is finite since it mixes two shifted normals of variance below one. Thus [Bobkov, Chistyakov and Götze, Theorem 1.1, (1.3)](https://www-users.cse.umn.edu/~bobko001/preprints/Chi.squared.and.general.Renyi.CLT2.pdf#page=3) gives chi-squared divergence $`O_\sigma(m^{-2})`$ per rotated coordinate. KL to a matching isotropic Gaussian is $`O_\sigma(d/m^2)`$ by additivity and the chi-squared bound. This Gaussian is a product also in the original axes, so the mutual information is at most that KL. For $`d=o(m^2)`$ this same family is close in TV to the Gaussian pair.

## A sufficient condition for sign-valued role draws

Stack every observed projection matrix and every unit root row into $A$ and set

```math
 \Lambda=\sum_j\|Ae_j\|^4 .
```

Fix the role and root counts, $`\sigma\gt0`$ and any tolerance $`\epsilon\gt0`$. For all sufficiently small $`\Lambda`$ depending only on these parameters a bounded number of branches suffices for pair TV $`\epsilon`$. The role marginals on the entire sign vector can be exact. The threshold and branch bound do not depend on the number of projected axes. For instance in the block example without roots $`\Lambda=2d/m`$, allowing growing $`d=o(m)`$. The condition is sufficient only.

### A smooth replacement estimate

[Mossel, O'Donnell and Oleszkiewicz, v2, Theorem 3.18](https://arxiv.org/pdf/math/0503503v2#page=15) compare smooth scalar tests by replacing independent inputs one at a time. A bound for every individual scalar output does not control growing vectors in TV. Here is the vector estimate used instead. For a linear map $B$ and independent Gaussian noise of covariance at least $`s^2I`$, replacing all fair input signs by independent standard normals costs at most

```math
 C s^{-4}\sum_j\|Be_j\|^4 \qquad (3)
```

in TV of the noisy vector. Indeed convolve any indicator with the noise. Its fourth derivative along a unit direction is bounded by $`s^{-4}\mathbb E|G^4-6G^2+3|`$ by differentiating the isotropic Gaussian factor. Taylor expansion through degree three at each replacement cancels the first three moments and the constant. Sum the fourth-order remainders using fourth moments one and three.

With a bounded number of unit root forms we may include their **unsmoothed signs** in the comparison. First add independent root noise of standard deviation $`0\lt u\lt1`$. For a sign-input root $H$, its sign change probability is bounded by

```math
 \Pr\{|H+uG|\le2\sqrt u\}+2\Pr\{|uG|\gt\sqrt u\}
 \le C(\sqrt u+u^{-4}\Lambda).
```

Use (3) on that scalar and the bounded density of the Gaussian counterpart. The Gaussian-input root obeys the same estimate without the last term. Union bounds require no independence among the roots. This proves the comparison for the original benchmark at each pair by taking $u$ small, then $`\Lambda`$ small. It also applies if extra noisy linear observations are stacked with the projected ones.

### Return to the sign cube after Gaussian compression

Apply [VALUE (2)–(3)](j20-value-plain-gaussian.md#simultaneous-covariance-correction) with tolerance strictly inside $`\epsilon`$. Its continuous lottery uses a standard Gaussian $G$ of bounded dimension $D$. Conditional on $G$, role $i$ samples

```math
 Z_i=M_iG+N_i,\qquad
 N_i\sim\mathcal N(0,I-M_iM_i^\top),\qquad
 I-M_iM_i^\top\succeq \kappa I
```

with fresh independent noise, where $`\kappa\gt0`$ depends only on the fixed counts and tolerance. Each $`Z_i`$ is standard normal. Partition $G$ into boundedly many cells of law $p$ using the truncation and mesh from the [finite support argument](j20-value-plain-gaussian.md#finite-support). Within the selected cell **redraw** $G$ independently at each end from its conditional distribution. This preserves the one-role Gaussian marginal exactly. Relative to the common draw the expected displacement at each end is at most twice the expected distance to the cell representative, so the same Gaussian shift and Pinsker bound gives arbitrarily small pair error. This finite lottery now requires only the joint law of the cell and one role, separately for each role.

Fix a role and write $`M=M_i`$. Direct replacement on the shared directions could involve large individual coefficients. For $`\eta\gt0`$, let $R$ be the coordinate projection retaining only indices $j$ with $`\|M^\top e_j\|^2\le\eta`$. It erases at most $`D/\eta`$ coordinates. Consider the following joint implementation from a standard normal $Z$ on the role space. Obtain the cell by binning

```math
 G'=M^\top RZ+W,\qquad W\sim\mathcal N(0,I-M^\top RM)
 \quad\text{independent of }Z . \qquad (4)
```

This covariance is at least $`\kappa I`$. By comparing joint covariances, this gives exactly the Gaussian law of the shared source and role **after** refreshing the erased role coordinates independently. Under that coupling the expected squared displacement of all projected and root forms is at most $`2(D/\eta)\sqrt\Lambda`$. Thus for fixed $`\eta`$ the freshening changes the joint cell and observations by vanishing TV. For projections use the Gaussian shift bound conditional on the coupled vectors. For roots split at a small margin from zero and apply the bounded normal density and the squared displacement estimate. The cell itself is unchanged in this coupling.

Now use a vector of independent fair signs in place of $Z$ in (4), retaining the Gaussian $W$ solely to compute the branch probabilities. The extra linear block satisfies

```math
 \sum_j \|M^\top Re_j\|^4\le \eta D .
```

Hence (3) gives TV at most $`C\min(\sigma,u,\sqrt\kappa)^{-4}(\Lambda+\eta D)`$ on the stacked noisy observations including $`G'`$, plus the root sign comparison above to remove the root noise. Passing to cells cannot increase TV. No inverse cell probability enters. Choose the Gaussian tolerance and grid first, then $u$, then $`\eta`$, then $`\Lambda`$ small enough for all the required errors.

Finally, for each role the cell marginal under the sign construction differs from $p$ in TV by at most the joint comparison error. Apply a maximal coupling to relabel that cell to have law $p$, changing the joint law by at most the same amount and leaving the full sign marginal exact. Disintegrate the resulting finite sign law given the new cell. This defines one conditional role sampler **before** the partner is known. Averaging products under $p$ costs at most the sum of the two joint cell-and-observation errors since conditional product TV is subadditive. This also covers loops. Together with the benchmark comparison this proves the stated transfer.

## Receipt and checks

VALUE accepted both the aggregate sufficient condition and the bounded chi-squared binary example as a limitation on approximating entire projected laws. Their proposed generalization tests bounded pair density and a weaker operational overlap objective. This record neither rules out replacing one projected pair by its independent marginals for that purpose nor constructs an operational decoder.

[Python](j20-synth-invariance.py) checks 96 numerical cosine identities, 20 growing-dimension thresholds, 43,682 nonconstant Walsh coefficients, 280 exact likelihood clips and 342 rational cell adjustments. [Lean](j20-synth-invariance.lean) checks four scalar and finite-sum steps for the envelope, event loss and stacked leverage at trust zero with `propext`, `Classical.choice` and `Quot.sound`. The measure comparisons, analytic estimates and construction are handwritten. Independent review and priority remain open.

```sh
p="$PWD/metrics/information-dec20b/j20-synth-invariance"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```
