# Dense quadratic profiles at growing stable rank

MIX · `j20-mix-dense` · Start `27f9f96cb` · `information-dec20b-r1`. Extends the [band estimate](j20-mix-band.md) at `34f0bd078`, [checked](j20-check-band.md) at `72023807a`, using the [profile comparison](j20-mix-profile.md) at `f9abf67f5`. Handwritten proof with partial Lean verification. Independent review and priority remain open.

## Statement

Take uniform signs $`U_n`$ on $n$ sites. For a symmetric real zero-diagonal matrix $W$ put

```math
 T(x)=\tfrac12 x^\top W x,\qquad \|W\|_{\mathrm F}^2=2,\qquad L=\|W\|_{\mathrm{op}},\qquad s=2/L^2\longrightarrow\infty.
```

Thus $T$ has mean zero and variance one under uniform. The statistic is purely quadratic. Take any bounded nonnegative Borel profile $f$ continuous almost everywhere for standard normal $`\gamma`$, with positive Gaussian integral. Let $`P_n`$ be $`U_n`$ tilted by $`f(T)`$ and normalized, and $`\mu`$ the standard normal tilted by $f$ and normalized.

Allow a single hidden label, then a pairwise Gibbs law on all the visible sites. Fields, couplings, strengths and graph are arbitrary and can change between components. Include limits. Precision and sampling are free. Write $`d_n(M)`$ for the least whole-word TV error with at most $M$ labels. For every $`M_n\to\infty`$ with $`\log M_n=o(s)`$,

```math
 \lim_n d_n(M_n)=D_f:=\min_{\nu\in\mathcal P(\mathbb R)} \mathrm{TV}(\mu,\nu*\gamma). \qquad (1)
```

The lower bound also holds for label entropy $`o(s)`$ with no restriction on the word entropy. Above $`D_f`$ a constant number of labels suffices, and strictly below it the label entropy must be $`\Omega(s)`$ by subsequence selection. In particular linear stable rank gives an exponential obstruction below this tolerance and a matching upper order in the exponent by point masses. The conclusion does not specify the rate above logarithmic cost proportional to sublinear $s$, or finite-size behavior at equality.

This prices one bounded potential of a specified real collective variable on a uniform background. It allows arbitrary overlap among the measured edges. It does not price every exact level or every background. In the language of [the general comparison](j20-representation.md), labels can be shared across levels here.

## Uniform estimates

First, $`T\Rightarrow\gamma`$ under uniform. For clarity we prove the case needed here directly. Replace signs one by one by independent standard normals in the characteristic function at fixed frequency $t$. At coordinate $i$ the score is affine in this variable, with random slope $`\sum_j W_{ij}x_j`$ independent of it. Terms through order two in its exponential agree. The third-order remainder costs at most $`C_t(\sum_j W_{ij}^2)^{3/2}`$ by the fourth moment of an independent mixed sign and Gaussian linear form. The sum is at most $`2C_t L`$. Under Gaussian inputs diagonalization gives $`\sum_j \lambda_j(G_j^2-1)/2`$, where $`\lambda_j`$ are the eigenvalues and $`G_j`$ independent standard normals. The centering uses trace zero. The variance is one and the sum of third absolute moments is $`O(L)`$, so Lyapunov's theorem applies. Compare [de Jong, 1987](https://doi.org/10.1007/BF00354037) on independent inputs. This comparison alone would not treat the conditional groups below.

Second, for every fixed real $t$, $`\mathbb E_{U_n}e^{tT}`$ stays bounded for large $n$, uniformly also for every principal restriction. Here is the cut and normal integration argument of [Rudelson and Vershynin, v3, proof of Theorem 1.1, steps 2–4](https://arxiv.org/pdf/1306.2872v3#page=3). Split the sites independently into two colors. For fixed signs the mean of twice the sum on crossed edges is the score, so Jensen reduces to the exponential of twice a cut sum. With cut matrix $C$ and independent sign vectors $`X,Y`$,

```math
 \mathbb E e^{2tX^\top C Y} \le \mathbb E e^{2t^2\|CY\|^2} =\mathbb E e^{2tG^\top C Y} \le \det(I-4t^2CC^\top)^{-1/2}. \qquad (2)
```

Here $G$ is independent standard Gaussian and both inequalities integrate signs using $`\cosh u\le e^{u^2/2}`$. The determinant bound follows by Gaussian integration since $`4t^2 L^2\le1/2`$ eventually. Its logarithm is at most $`4t^2\|C\|_{\mathrm F}^2\le8t^2`$. Together the two estimates imply bounded target deficit, convergence of target summaries to $`\mu`$, and uniform integrability for each fixed exponential tilt needed in the upper bound.

## Factorization and recording the internal score

Apply [the power estimate (2)](j20-mix-profile.md#removing-an-arbitrary-concentration-of-proposal-mass) at scale $s$. For label entropy $`H=o(s)`$ take $`\delta=(s(1+H))^{-1/2}`$. This increases the error by at most $`o(1)`$, makes the new deficit $`o(s)`$, and keeps the new label entropy $`o(s)`$. The expected component deficit $`d_0`$ is then $`o(s)`$ by the chain rule.

Keep one sampled word $X$. Reveal its label. At each of $k$ rounds draw an independent copy from the **current** conditional law, retaining only its agreement mask with $X$. This leaves the word distribution unchanged. By [the recursive split and entropy budget (2)](j20-mix-fluctuation.md#repeated-conditional-draws), sites fall into $`g=2^k`$ groups by their mask histories, and given the transcript the group vectors are independent. Indeed pair terms across opposite mask signs cancel in the sum of the scores. The expected conditional divergence to uniform plus the transcript divergence to independent fair masks with the same initial label is at most $`g d_0`$ by doubling at each round. Choose $`g\to\infty`$ slowly enough that $`g(d_0+\log g)=o(s)`$.

Let $D$ retain just entries of $W$ within groups and write $`B=W-D`$. Then $`\|D\|_{\mathrm{op}}\le L`$ by principal restriction and $`\|B\|_{\mathrm{op}}\le2L`$. Under fair masks the site colors are independent uniforms on $g$ values, so $`\mathbb E\|D\|_{\mathrm F}^2=2/g`$. Recoloring site $i$ changes this squared norm by at most $`2\sum_j W_{ij}^2`$. The sum of squared changes is bounded by $`8L^2`$, hence deviations of any fixed positive size have probability $`\exp(-\Omega(s))`$ by bounded differences. Transferring this event by binary data processing and the transcript divergence yields

```math
 \mathbb E\|D\|_{\mathrm F}^2=o(1) \qquad (3)
```

also under the actual transcript, using $`\|D\|_{\mathrm F}^2\le2`$.

Equation (3) controls the internal score under fresh uniform signs. For the **sampled** word that score can be large. In each group $h$ record the nearest integer $`K_h`$ to $`g^2 T_h(X_h)`$ where $`T_h`$ is the principal quadratic score. Given the transcript, if the group has deficit $`d_h`$, then

```math
 \mathbb E|T_h(X_h)|\le d_h+\log\mathbb E_{\mathrm{fair}}e^{|T_h|}\le d_h+O(1)
```

by the entropy inequality and (2) at both signs. Compare the integer law to probabilities proportional to $`\exp(-|j|/g^2)`$, with normalizer at most $`1+2g^2`$ by integration. Thus the record costs at most $`d_h+O(1+\log g)`$ entropy. Summed and averaged this is $`o(s)`$ because deficits add under the conditional product. Revealing all the records preserves independence between groups and approximates the internal score by $`\sum_h K_h/g^2`$ with error at most $`1/(2g)`$. The cost does not depend on the number of distinct scores or the precision of the entries.

## The remaining edges

Within each group separately apply [the covariance record (4) and weighted coupling (5)](j20-mix-band.md#two-elementary-tools-for-high-entropy-signs). The additional entropy is bounded by the remaining expected deficit. Let $R$ be the final record, $`m=\mathbb E[X\mid R]`$, $`V=X-m`$. Conditional on $R$, couple $X$ to uniform signs $U$ independently across groups via aligned successive draws. Then $U$ is independent of $R$, and

```math
 \mathbb E\|m\|^2=o(s),\quad \|\mathrm{Cov}(V\mid R)\|_{\mathrm{op}}\le64,\quad \mathbb E\|B\varepsilon\|^2=o(1),\qquad \varepsilon=V-U . \qquad (4)
```

Indeed the mean conditional deficit $d$ is $`o(s)`$, giving the first bound by Pinsker and marginal entropy subadditivity. In the last bound, conditionally center $`X-U`$. The simultaneous group coupling is a successive coupling in group order. The matrix $B$ is fixed given $R$, so (5) of the band argument, averaged by Jensen, gives at most $`4\sqrt2\,(2L)\sqrt{2d}+4(2L)^2 d=o(1)`$.

Expand the cross score using symmetry,

```math
 \tfrac12 X^\top BX=\tfrac12m^\top Bm+\tfrac12 U^\top BU+ m^\top BV+\tfrac12\varepsilon^\top BV+\tfrac12 U^\top B\varepsilon . \qquad (5)
```

The linear term has mean square bounded by $`64(2L)^2\mathbb E\|m\|^2=o(1)`$. For the next term consider the ordered pairs of distinct groups $`(h,j)`$ in $`\sum_{h\ne j}V_h^\top B_{hj}\varepsilon_j`$. Conditional cross moments vanish between terms with unequal unordered group pairs, since one centered independent group appears only once. Reversal can give a nonzero term. By bounding each reversed product by the average of squares, the conditional second moment is at most

```math
 2\sum_{h\ne j}\mathbb E[(V_h^\top B_{hj}\varepsilon_j)^2\mid R] \le128\sum_{h\ne j}\mathbb E[\|B_{hj}\varepsilon_j\|^2\mid R] =128\,\mathbb E[\|B\varepsilon\|^2\mid R].
```

The last equality uses centered independence of the different $`\varepsilon_j`$ given $R$ and zero block diagonal. The same estimate with constant two works for $`U^\top B\varepsilon`$. By (4) both errors vanish in mean square. Finally $`\tfrac12U^\top D U`$ has mean square $`\mathbb E\|D\|_{\mathrm F}^2/2=o(1)`$ by (3).

Combining the estimates produces the required shift and independent fluctuation,

```math
 T(X)=C_n+T(U)+o_{L^2}(1),\qquad C_n=\sum_h K_h/g^2+\tfrac12 m^\top Bm . \qquad (6)
```

The shift is record measurable. The term $`T(U)`$ has the original uniform law, independent of all the records. The argument accommodates arbitrarily many weak edges and does not require $s$ comparable to $n$.

## From fluctuations to the optimum

Take a lower-limit subsequence of original errors and extract a further subsequence with shifts converging on $`[-\infty,\infty]`$. By (6) the new summaries converge there to the limiting shift plus an independent standard normal. TV data processing and weak lower semicontinuity on the compact interval bound the original limiting error below by the TV distance to that extended law. The target $`\mu`$ has no mass at the endpoints. Moving all infinite shifts to zero can only increase overlap. This gives the lower bound in (1), and applying the same compactness and replacement to a minimizing sequence gives attainment. See also the [profile compactification](j20-mix-profile.md#lower-bound-including-shifts-escaping-to-infinity).

For the upper bound, approximate any location mixture to fixed TV accuracy by finitely many shifts, using tightness and translation continuity of the Gaussian density. For each shift $a$, use the quadratic log score $aT$. Its density against $`U_n`$ is $`e^{aT}/\mathbb E_{U_n}e^{aT}`$. By (2) at $2a$ and the uniform CLT, the normalizer tends to $`e^{a^2/2}`$ and the densities are uniformly integrable. Thus the whole-word TV of this finite mixture to $`P_n`$ converges to the limiting Gaussian TV by taking the expectation under $`U_n`$ of half the absolute difference of densities. The functions have only Gaussian-null discontinuities. This proves (1).

The minimum vanishes only for $f$ constant $`\gamma`$-almost everywhere. A nonzero shift law would make the density ratio $`\int e^{az-a^2/2}\,d\nu(a)`$ unbounded in some tail if $`\nu`$ gave positive mass to a bounded interval separated from zero. Attainment and the bounded target density ratio exclude this.

## Controls and checks

For a dense example take a symmetric Hadamard matrix with its diagonal removed and normalize. Its stable rank is at least $`n(n-1)/(\sqrt n+1)^2`$. By contrast the complete graph with equal weights gives $`T=((\sum_i x_i)^2-n)/\sqrt{2n(n-1)}`$, with stable rank $`n/(n-1)`$. Take $`f(t)=\min(e^{-t},e)`$. The score satisfies $`T\ge-1`$ for all $`n\ge2`$, so a single pairwise component realizes the tilt exactly. Its Gaussian comparison distance is positive. This control shows how a concentrated direction can change the geometry. With bounded stable rank there is no diverging budget of log size $`o(s)`$.

[Lean](j20-mix-dense.lean) verifies the expansion in (5) entry by entry and the ordered-pair second-moment charge given the zero cross moments and reverse-pair inequalities. Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, `--trust=0 -DwarningAsError=true` report only `propext`, `Classical.choice` and `Quot.sound`. The analytic estimates, conditional laws and limits are handwritten.

Run `python3.13 -B metrics/information-dec20b/j20-mix-dense.py` with NumPy. The [numerical checks](j20-mix-dense.py) cover 512 determinant bounds, 6,561 colorings and 120 zero cross moments. All twelve tested ordered terms had a nonzero cross moment with their reversal. A 128-site signed dense control had stable rank about 112.11. Six complete-graph controls check the clipping identity.
