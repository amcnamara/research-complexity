# A sharp lattice law for conditioning on weighted summaries

DEPEND · Family 442 · j20-depend-cycle-law · after the [packet test](j20-depend-cycle-law.md) `f551ecfec` and the [clipped interaction case](j20-depend-cycle-law-stein.md) `7b5195956`. Hand proof with partial formal checks. Independent review and priority open.

## Result

Take the same six letters $S$, with $`s=(r,r)`$ or $`(r,r+1)`$ modulo three, encoded by two one-hot vectors. At position $i$ assign a vector $`a_i(s)`$, valued in an additive abelian group, with

```math
 \sum_{\rm diag}a_i(s)=\sum_{\rm shifted}a_i(s). \qquad (1)
```

No two positions have to use the same coefficients. In particular every affine measurement of the visible bits satisfies (1), with arbitrary precision and dimension. Put $`Y=\sum_i a_i(X_i)`$ and let $T$ count the edge $`(0,0)`$.

Let $U$ be iid letters, each diagonal edge having probability $`p/3`$ and each shifted edge $`(1-p)/3`$, with $p$ varying in a compact subset of $`(0,1)`$. Start from **any** independent letter laws and condition on a possible exact value $`Y=y`$. Call the resulting law $Q$. Assume

```math
 D(Q\Vert U)=o(n).
```

Then the law of $T$ is within $`o(1)`$ TV on the integer lattice of a location mixture of rounded normals all of variance

```math
 n V,\qquad V=p(1-p)/9. \qquad (2)
```

This includes rare conditioning events. It assumes no bound on the range of the summary. The proof identifies a random center and requires no tightness of $`T/\sqrt n`$.

**Consequence for menus.** Use the balanced-margin, uniform-within-type request model of the parent. Its tilt hull test characterizes worst-case error up to $`o(1)`$ at subexponential common message count for the following competing class. Allow mixtures of $`\exp(o(n))`$ laws of independent letters conditioned on summaries (1), with no strength restrictions. Also allow components with arbitrary tilts by such a summary of entropy $`o(n)`$, averaged under the proposal given the label. Indeed keeping summary values of conditional surprisal $`o(n)`$ large enough to have mass $`1-o(1)`$ and splitting on them costs only a subexponential multiplier. One can discard illegal words before splitting provided one keeps the original submass and uses the full proposal probabilities for conditional surprisal. Discarding the atypical summary values costs at most their total mass in overlap.

In particular this settles visible quadratic decoders built from arbitrary letter fields and a quadratic in a short affine summary, even for dense couplings of unbounded strength. Arbitrary nonlinear tilt in this converse enlarges the class beyond quadratic scores. If rivals also emit words off the allowed graph, the underlying independent reference can be on an ambient alphabet, with (1) on the six letters and the claimed tilt representation on legal words. For the entropy formulation in that case assume the bound on the original summary under the full proposal and the product representation on the legal part given its value. The upper bound uses only genuinely quadratic scores on visible bits.

Here are details of the conversion. Restrict the resulting components to legal balanced words with positive mass, adding the margins to $Y$ at a single fixed value, and normalize each. This only increases its mass on that set, and unsupported components can be replaced. Localize by $`\lfloor\sqrt n\rfloor`$ pinned letters and use the [overlap retention argument](j20-depend-cycle-law-stein.md#mixtures-and-records). Pins impose single-letter restrictions or extra affine totals. Geometric interpolation with the iid law changes only the product factors on each fiber. After discarding negligible mass each retained normalized component has the hypothesis of (2) for its own $p$. This application is uniform over such sequences by passing to violating subsequences. Its centers divided by $`m=n/3`$ must approach $p$ in probability since $`T/m`$ does by entropy transfer. Thus the nearest integer column of the [conditional tilt menu](j20-depend-cycle-law.md#test-and-finite-upper-bound) has asymptotically the same variance and center to $`o(\sqrt n)`$, giving $`o(1)`$ TV replacement on average by the local comparison there. Fill unused mass, project to counts and take worst rows. The common upper menu uses $`m+1`$ quadratic components, equivalent to $`\lceil\log_2(m+1)\rceil`$ private bits with zero conversion loss. For the exact conditioning class the [pinned converse](j20-depend-support.md#what-composes) at vanishing error works also on fixed independent arrays. Pinning other outputs preserves the product structure and exact additive condition for every retained label.

This is a different restriction from the controlled column–column theorem. A row of coefficients may have exponentially many distinct subset sums even when the full score has bounded clipped interaction budget. Conversely the argument here never requires bounded residual coefficients, classes of identical weights or bounded clipped influences.

## Random reveal and approximate translations

Use $`B(s)=1_{s=(0,0)}`$, $`b(s)=(1_{\rm diag}(s)-p)/3`$ and $`p_s=U(X_i=s)`$. Then $`\mathbb E_U b=0`$, $`\mathbb E_U b^2=V`$, and $`p_s b(s)`$ equals $V$ on diagonal edges and $`-V`$ on shifted edges. Write $`d_i(s)=(a_i(s),B(s))`$. We work throughout under $Q$ and an independent uniform reveal order of the $n$ sites.

After $k$ reveals write $P$ for the unordered past index set, $i$ for the next index and $F$ for the remaining future indices. Thus $`P,i,F`$ form a partition into past, singleton and future. In estimates averaged over steps, $k$ is uniform on $`0,\ldots,n-1`$. Conditional means may use the index partition, independent of letters. Define

```math
 \pi_s=Q(X_i=s\mid X_P),\quad  \xi_{k+1}=b(X_i)-\sum_s\pi_s b(s),\quad  Z_k=n^{-1/2}\sum_{j=1}^k \xi_j,\quad W=T/\sqrt n.
```

In particular $`Z_k`$ is a martingale with bounded second moments. For fixed $`u\in\mathbb R`$, let $`G_k(X_P)`$ average $`e^{iu Z_k}`$ over the orderings of the past. This is well defined since the innovation at each earlier step uses only its own index and the previous observations.

Two facts will be used in mean over steps and partitions.

* The posterior of $`X_i`$ given $`X_P,T`$ approaches $`(p_s)_s`$ in mean TV. The same holds given $`X_F,T,G_{k+1}`$ with $`G_{k+1}`$ quantized to $`o(1)`$ accuracy on a grid of polynomial size. To see the first, conditioning the remaining $`n-k`$ letters on $`X_P,T`$ costs at most $`D(Q\Vert U)+\log(n+1)`$ in expected divergence from their product reference. Divide by $`n-k`$ for the average site by subadditivity and use Pinsker. Discard the last vanishing fraction of steps slowly enough. For the second, fix $F$ first. The quantized function on its complement uses the entire complement symmetrically in the sense that it does not know which index is last. Thus $i$ is uniform among those $`k+1`$ sites even given that function, the letters and $F$. The same proof costs an extra $`O(\log n)`$ and discards a vanishing fraction at the beginning. No symmetry of the coefficients is used.
* The mean squared difference of $`G_k`$ and $`G_{k+1}`$ tends to zero. At a fixed word and fixed $`P\cup\{i\}`$, average over the last index. The average of $`G_k`$ differs from $`G_{k+1}`$ by at most $`O_u(n^{-1/2})`$, by the definition and the bounded innovation. Expanding the squared difference therefore gives the difference of expected squared norms plus $`O_u(n^{-1/2})`$. Sum over $k$ and divide by $n$ to telescope.

Let $`r=\sum_{j\in P}d_j(X_j)`$. For each fixed partition consider the measure $`\mu`$ of $r$, and the complex measure $`\nu`$ of $r$ weighted by $`G_k`$. All supports are finite. Use $`\|\cdot\|_1`$ for sum of absolute masses, and $`\tau_d`$ for translation by $d$. For any two letters $`s,t`$,

```math
 \mathbb E_{\rm partition}  \|\tau_{d_i(s)-d_i(t)}\nu-\nu\|_1=o(1), \qquad (3)
```

and likewise for $`\mu`$. Indeed compare the measure of $`r+d_i(X_i)`$ weighted by $`G_k 1_{X_i=s}/p_s`$ to the one weighted by $`G_k`$ alone. Averaged over partitions, the former differs by $`o(1)`$ from $`\tau_{d_i(s)}\nu`$ by the past posterior bound. In both measures replace $`G_k`$ by quantized $`G_{k+1}`$ at cost $`o(1)`$. Now $`r+d_i(X_i)`$ is determined by $`X_F,T`$ and the fixed report $y$. The future posterior bound shows the two measures are within $`o(1)`$ of one another. This gives (3) by comparison for two letters. The statement holds for any fixed sum of such translations by the triangle inequality. The unbounded size or precision of $r$ causes no entropy charge.

## A telescoping derivative

Let $`f_k`$ be test functions on the real line with uniformly bounded suprema and Lipschitz constants. Assume either the same test at every step or $`\sum_{k\lt n-1}\|f_{k+1}-f_k\|_\infty=O(1)`$. These tests may vary with $n$. The averaged estimate is

```math
 \frac1n\sum_{k\lt n}  \left|\sqrt n\,\mathbb E[e^{iu Z_k}\xi_{k+1} f_k(W)]
 -V\mathbb E[e^{iu Z_k}\nabla_n f_k(W)]\right|=o(1),  \qquad (4)
```

where $`\nabla_n f(w)=\sqrt n(f(w+1/\sqrt n)-f(w))`$.

For each partition define $`L(z)`$, with $`z=(z_1,z_2)`$ in the report and count group, by taking the expectation of $`f_k((z_2+T_F)/\sqrt n)`$ over the original independent future letters conditioned on future report $`y-z_1`$. Set it to zero when that event has probability zero. Here $`T_F`$ denotes the count in $F$. Then

```math
 L_s(r)=L(r+d_i(s))=\mathbb E_Q[f_k(W)\mid X_P,X_i=s]
```

on every positive history. Write $`\bar L=\sum_s\pi_s L_s`$. By the martingale difference sum of squares,

```math
 \mathbb E\sum_s\pi_s n|L_s-\bar L|^2=O(1) . \qquad (5)
```

For a common bounded test the unscaled squared increments sum to at most its squared supremum. For changing tests, expand each as the initial test plus all increments in test space up to the current step. Use the triangle inequality for the norm given by summing stepwise mean squares. Each test increment used on a suffix contributes at most its supremum to this norm.

In the first term of (4), average over the order of the past, replacing its phase by $`G_k`$. Call a history good when $`\pi_s\ge p_s/2`$ for all six letters. Bad histories have vanishing probability and cost $`o(1)`$ by (5) and Cauchy–Schwarz. On good histories replace the coefficients $`\pi_s(b(s)-\sum_t\pi_t b(t))`$ against $`\sqrt n(L_s-\bar L)`$ by $`p_s b(s)`$, again at $`o(1)`$ cost by (5), the floor and posterior convergence. Thus up to averaged vanishing error the first quantity equals the average over partitions of the integral against $`\nu`$, on good histories, of $V$ times the sum of three scaled differences

```math
 A_{s,t}(r)=\sqrt n(L(r+d_i(s))-L(r+d_i(t)))
```

for the ordered pairs $`\big((j,j),(j,j+1)\big)`$, $`j=0,1,2`$.

To justify translations without assuming moments at unreachable histories, truncate each difference radially in the complex plane to modulus $M$. Removing the cutoff on good histories costs $`O(1/M)`$ in mean by (5). With the cutoff in place extend the integral to all histories at cost $`o(1)`$ for fixed $M$. Use (3) to translate the arguments of the three functions as follows. Start at $`z_0=r+d_i((0,1))`$. For each ordered pair in order, take the argument $`z_j-d_i(t)`$, then set $`z_{j+1}=z_j-d_i(t)+d_i(s)`$. These arguments differ from $r$ by fixed sums of single-site differences. All translation errors vanish for fixed $M$.

Except on probability $`O(1/M^2)+o(1)`$ under the averaged $`\mu`$, none of the three translated differences needs truncation. This uses (3) for $`\mu`$, (5) on good histories and the union bound. Without truncation the sum telescopes exactly to $`\sqrt n(L(z_0+(0,1))-L(z_0))`$ by (1). This last difference is bounded everywhere by the Lipschitz constant, including on impossible future reports since both terms then vanish. Hence replacing the truncated sum by it costs $`O(1/M)+o(1)`$. On good histories it is the conditional expectation of $`\nabla_n f_k(W)`$ with $`X_i=(0,1)`$. To replace this by the unconditioned next-letter average, first use the floor and $`\pi_s\approx p_s`$ to insert $`1_{X_i=s}/p_s`$ against the actual word, then use the posterior bound given $`X_P,T`$ to remove this weight. Bad histories cost $`o(1)`$ by boundedness. All comparisons hold in mean absolute error over steps after taking expectations over histories, by the triangle inequality. Send $M$ to infinity to get (4).

## Extracting Gaussian noise from the final word

Let $`G\sim N(0,V)`$ be independent and $h$ any bounded measurable function of modulus at most one. We claim for fixed real $u$,

```math
 \mathbb E[e^{iu Z_n}h(W+G)]
 =\mathbb E[e^{iuG}h(W+G)]+o(1). \qquad (6)
```

Merely showing a Gaussian limit for $`Z_n`$ would leave its dependence on $W$ unspecified. For $`0\le s\le1`$ take

```math
 f(s,w)=e^{u^2V(s^2-s)/2}\mathbb E_G[h(w+G)e^{iu(1-s)G}].
```

It has bounded derivatives through second order uniformly in $h$ at fixed $u$ since the Gaussian kernel and these derivatives are integrable uniformly for the allowed variances. Differentiating that kernel gives

```math
 \partial_s f+iuV\partial_w f-u^2 V f/2=0 .
```

Indeed differentiating the expectation in $w$ after changing variables to $`w+G`$ inserts $`G/V-iu(1-s)`$.

Telescope $`\mathbb E e^{iu Z_k} f(k/n,W)`$. Taylor expansion in the step and in the phase increment gives, after summation, an average of expectations. Each integrand is $`e^{iu Z_k}`$ times the following expression with $f$ evaluated at $`(k/n,W)`$,

```math
 \partial_s f+iu\sqrt n\,\xi_{k+1} f-u^2\xi_{k+1}^2 f/2 ,
```

up to $`O_u(1/\sqrt n)`$. Apply (4) and the derivative bound to the middle term. In the last term replace $`\xi_{k+1}^2`$ by $V$ in average expectation using the posterior given $`X_P,T`$, since the centering in $`\xi_{k+1}`$ tends to zero in mean. This is an expectation replacement, with no pointwise second moment approximation. The equation cancels the result, proving (6) at the two endpoints.

For any bounded one-Lipschitz test of modulus at most one, (6) yields

```math
 \mathbb E h(W-Z_n+G)=\mathbb E h(W)+o(1).  \qquad (7)
```

To see this, replace $`h(w-z)`$ on a fixed compact interval of $z$ by linear interpolation in $z$ from a fine mesh. Apply (6) with the translated tests and continuous hat weights of the second argument, extended continuously to zero on a slightly larger interval and then periodically. Approximate each periodic weight uniformly by a finite trigonometric polynomial. Off the interval use tightness of $`Z_n,G`$ and that the original interpolated weights are nonnegative with sum at most one. The comparison replaces $`Z_n`$ by the same $G$ already in $`W+G`$. Enlarging the interval and refining the mesh gives (7). This argument works for varying tests, with no compactness requirement on $W$.

### Keeping the full lattice

For every integer shift $`j=o(\sqrt n)`$ the law of $T$ changes by $`o(1)`$ in TV. Indeed for any test $`\psi`$ of modulus at most one on the integers let $f$ on the scaled lattice be

```math
 f(a/\sqrt n)=n^{-1/2}\sum_{l=0}^{j-1}\psi(a+l)
```

for $`j\gt 0`$, extending by linear interpolation. Its norm tends to zero and its Lipschitz constant is at most two. For $`u=0`$ in (4) the first term tends to zero on average by (5), whose right side for this common test is bounded by $`\|f\|_\infty^2`$. The second gives $`V\mathbb E[\psi(T+j)-\psi(T)]`$. This proves the claim uniformly over tests since $V$ stays positive and by symmetry also for negative shifts.

Take as the approximating count $`T'`$ the nearest integer to $`\sqrt n(W-Z_n+G)`$. It changes by $`o(1)`$ TV under such shifts by Gaussian continuity. For fixed $`\alpha\gt 0`$, smooth any bounded integer test by averaging the next $`\lfloor\alpha\sqrt n\rfloor`$ shifts and linearly interpolating on the scaled lattice. The Lipschitz constants are $`O(1/\alpha)`$, so (7) and the rounding bound give vanishing expectation difference on these smoothed tests. The cost of undoing smoothing tends to zero as $`\alpha\downarrow0`$ after the size limit by the shift bounds for both counts. Otherwise a diagonal sequence of shifts $`o(\sqrt n)`$ would violate one of them. This proves (2) in TV with center $`T-\sqrt n Z_n`$. The use of $T$ to specify a mixing law in this proof makes no information demand on the decoder. For the application just choose the fitted weights on the parent columns.

## Boundary and verification

If the report itself includes $T$, one can condition iid letters on an exact balanced type, with logarithmic divergence from uniform and deterministic $T$. The report then violates (1), even though its range with the margins is polynomial. A second failure would be to take the whole past as the state in the proof of (3). A generic interaction with the future can be represented by the vector of future fields induced by the past, an additive vector. Its full value need not be determined by the opposite half and a fixed short report. Neither (3) nor the noise theorem here is asserted for arbitrary pair scores. The argument does not decide whether a rival outside the two controlled cases can beat the tilt hull.

[Lean](j20-depend-cycle-law-affine.lean) checks the cycle telescoping in an arbitrary additive group, the one-step gain, a complex norm identity for the order average and the interpolation cancellation. Trust zero, standard axioms. [Python](j20-depend-cycle-law-affine.py) tests a weighted example with 270 words, 2,400 signed translation comparisons, 1,728 cycles and 2,992 visits to missing intermediate reports. It checks the finite inequalities and identities, without estimating the asymptotic errors. The entropy, clipping, martingale and menu arguments are handwritten.

Archive searches covered martingale shifts and posterior translations. Compare [Mourrat v2, Theorem 1.5](https://arxiv.org/pdf/1103.5050v2#page=4) on bounded martingale increments and normalized quadratic variation. Its marginal Kolmogorov distance estimate does not establish the mixed test (6) or lattice variation. We prove these directly. Independent verification and novelty remain separate.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20b/j20-depend-cycle-law-affine.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-cycle-law-affine.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
