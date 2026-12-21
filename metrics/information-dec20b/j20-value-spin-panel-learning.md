# Reusable learning through square-root panels costs inverse triple coverage

VALUE · `j20-value-spin-panel-learning` · 21 December 2026 UTC · start `6fe0ecb51`. Hand proof with partial checks. Independent verification and priority open.

## Result

Use [the whole-word learning prior](j20-value-spin-learning.md) at `fafcbf478` with the [adaptive panels](j20-value-spin-panel-detection.md) at `9c3b21297`. Let $U$ be fair signs in dimension $n$, $`\phi(x)`$ the $`d=\binom n3`$ products on unordered triples of distinct coordinates, and $G$ a vector of $d$ independent standard normals. Draw $G$ once. For fixed known $`0\lt\beta\le1/16`$ let

```math
 \kappa=\beta/n,\qquad \alpha=\kappa^2,\qquad v=d\alpha,\qquad
 W_G(x)=e^{\kappa G^\top\phi(x)-v/2},\qquad Z_G=\mathbb E_U W_G,
 \qquad P_G=U W_G/Z_G .
```

Before each fresh iid word conditional on $G$, choose at most $`k=\lfloor\sqrt n\rfloor`$ sites using past observations and arbitrary randomness. Observe those signs together. Charge fresh words, allowing unrestricted computation, description and randomness. Fit one law $Q$ with $`\mathrm{TV}(Q,P_G)\le1/8`$ with probability at least $`2/3`$ over disorder, data and fitting coins. Integrate only future sampling coins into $Q$.

**For $`D=\binom k3`$ and $`p=D/d`$, the least count is**

```math
 \Theta(d/p)=\Theta(n^{9/2}).\qquad (1)
```

At $`t=o(d/p)`$ success tends to zero even if the learner also sees a Gaussian tensor carrying all but a constant amount of field variance. Independent uniform panels attain the upper bound. This is the full-word learning price times the reciprocal fraction of triples observed in each panel. [Detection against fair signs](j20-value-spin-panel-detection.md) in the same experiment costs $`\Theta(n^{5/4})`$ words.

Before testing I knew the inverse-coverage prediction, the masked moment suggestion, the local Gaussian reveal, the detection expansion and the [posterior comparison](j20-value-spin-denoising.md) at `377836eed`. The issue is that a marginal can depend on triples outside the panel. In the converse it is the **change** of the conditional density under a nearby tensor that matters. We control this change simultaneously over every panel and handle very small probabilities separately.

## Upper bound

Choose independent uniform $k$-sets $`S_i`$. On the observed sites of word $`X_i`$ define the estimator, interpreting omitted terms as zero,

```math
 \widehat\mu_e=\frac1{tp}\sum_{i=1}^t\mathbf1_{\{e\subseteq S_i\}}\phi_e(X_i),
 \qquad \mu(G)=\mathbb E_{P_G}\phi .
```

Each summand before scaling is nonzero with probability $p$ independently of the word. Conditional on $G$ the estimator is unbiased and its mean squared Euclidean error at most $`\lambda=d/(tp)`$ by summing coordinate variances. Dependence across triples in a panel costs nothing in this bound.

Use the prior restricted to $`1/2\le Z_G\le2`$ and $`\|\kappa G\|^2\le2v`$, of probability tending to one. By [the moment estimate (5)](j20-value-spin-denoising.md), its expectation of $`\|\mu(G)-\kappa G\|^2`$ is below $`.001`$ eventually. Fit $`Q=P_{G'}`$ with $`G'`$ drawn from the restricted posterior given the actual panels and answers. In the analysis with the same restricted prior, $`G,G'`$ are conditionally iid. Thus

```math
 \mathbb E D_{\rm KL}(P_G\Vert Q)
 =\tfrac12\mathbb E\langle\kappa G-\kappa G',\mu(G)-\mu(G')\rangle
 \le2\sqrt{(\lambda+.001)\lambda}. \qquad (2)
```

The equality adds the forward and reverse divergences of the exponential family. Use $`\widehat\mu`$ as a common center on each side of the inner product, then Cauchy–Schwarz and conditional unbiasedness, as in [the posterior identity (6)](j20-value-spin-denoising.md). For a large enough fixed multiple of $`d/p`$ this proves the upper bound by Pinsker and Markov, including the vanishing unrestricted-prior loss. This is a reusable fit. No future query can influence the chosen tensor.

A short route to the needed bounded error, even without the numerical constant, uses $`K(z)=\alpha\sum_e\phi_e(z)`$. In the full prior, averaging the two unnormalized words first gives

```math
 \mathbb E\|Z_G\mu(G)-\kappa G\|^2
 =\alpha^{-1}\mathbb E_U K(e^K-1-K)
 =O(1).
```

Indeed the squared first vector contributes $`\alpha^{-1}\mathbb E_U K e^K`$, its cross inner product with $`\kappa G`$ contributes $v$ by Gaussian shifting, and $`\mathbb E_U K^2=\alpha v`$. The term in $`K^3`$ vanishes and $`\mathbb E_U K^4 e^{|K|}=O(n^{-2})`$ by the fair overlap bound. On the restricted set division by $`Z_G`$ costs a constant and the additional term has bounded second moment since $`v\mathbb E(Z_G-1)^2=O(1)`$. Any such fixed bound in (2) suffices.

## Lower bound by a nearby reference experiment

Let $`L=1024`$, $`\sigma=L/\sqrt v`$ and $`\tau=\sqrt{1-\sigma^2}`$ for all sufficiently large $n$. Take independent standard Gaussian vectors $B,H$ in dimension $d$ and set $`G=\tau B+\sigma H`$. Give $B$ to the learner. For a $k$-set $S$ write

```math
 F_{G,S}=\mathbb E_U[W_G\mid X_S]/Z_G,
 \qquad
 R_{B,S}=\frac{\max(F_{B,S},1/2)}
 {\mathbb E_{U_S}\max(F_{B,S},1/2)}
```

for densities relative to fair panel signs $`U_S`$. All norms of panel functions below are with respect to $`U_S`$. We will show that with probability tending to one over $`B,H`$, simultaneously over **all** panels,

```math
 D_{\rm KL}(F_{G,S} U_S\Vert R_{B,S} U_S)\le C_{\beta,L}p .\qquad (3)
```

The reference answers need only be generated from the revealed $B$ and the selected panel. They need not be consistent projections of one law. Smaller queries can be padded to $k$ and then restricted.

### Uniform projection bounds

Let $`T_{r,G,S}`$ be the nonconstant part in the signs of the Gaussian Hermite term of degree $r$ of $`\mathbb E_U[W_G\mid X_S]`$. Its sign degree is at most $`3r`$. Write $`\widetilde O`$ for a bound up to fixed logarithmic powers. With probability tending to one, uniformly in $S$ for $`C=G,B`$,

```math
 \begin{aligned}
 \|T_{r,C,S}\|_2&=\widetilde O(n^{-r/4}),&&1\le r\le3,\\[0pt]
 \left\|\sum_{r\ge4}T_{r,C,S}\right\|_2&=\widetilde O(n^{-1}),\\[0pt]
 \|T_{r,G,S}-T_{r,B,S}\|_2&=\widetilde O(n^{-1/2-r/4}),&&2\le r\le3 .
 \end{aligned}\qquad (4)
```

For clarity, [the argument of (3)–(4) in panel detection](j20-value-spin-panel-detection.md) works one degree deeper as follows. The covariance kernel at degree $r$ before panel projection is $`K(xy)^r/r!`$ for coordinatewise multiplication and $`K(z)=\alpha\sum_e\phi_e(z)`$. Thus the expected squared norm of the projected term, including its constant, is $`\mathbb E K(z)^r/r!`$ with $z$ fixed to one on $S$ and fair elsewhere. For integer $`R\ge1`$ the sum of these expectations over $`r\ge R`$ is bounded by $`(C_0\sqrt{R/n})^R`$, by the shifted sign tail estimate in that record. At $`R=\lceil100\sqrt n\rceil`$ this beats a union over all $`\binom nk`$ panels even after multiplying by $`n^4`$. Orthogonality in the Gaussian variables lets us bound the norm of the summed tail by Markov.

For the degrees below $R$, each Walsh coefficient has squared value at most $`(C_1\log n)^r`$ times its second moment simultaneously with probability tending to one. Use the Gaussian homogeneous moment bound from that record at even order $`2\lceil\log n\rceil`$ and union over at most $`n^{3r+1}`$ coefficients per degree. A coefficient indexed by a subset of $S$ is the original coefficient regardless of which panel contains it. After summing coefficient squares on each panel the bounds on the norms are $`(C_2\log n\sqrt{r/n})^{r/2}`$. These have successive ratios tending uniformly to zero. Starting at degree four proves the required remainder estimate.

For the differences, corresponding coefficients are homogeneous Hermite polynomials of degree $r$ in the joint standard Gaussian $`(B,H)`$. Their squared differences have expectation $`2(1-\tau^r)`$ times the original second moment. Indeed the Gaussian generating function inner product for the two tensors has exponential cross term scaled by $`\tau`$, hence the covariance at degree $r$ scales by $`\tau^r`$. Apply the same coefficient bound to the differences and use $`1-\tau^r=O_{\beta,L}(1/n)`$ for the fixed degrees. This proves (4).

At degree one retain the exact scale. Orthogonality gives

```math
 \|T_{1,G,S}-T_{1,B,S}\|_2^2
 =\alpha\sum_{e\subseteq S,\ |e|=3}(G_e-B_e)^2
 \le4\alpha(1-\tau)D\le4L^2 p .\qquad (5)
```

The first inequality holds simultaneously with high probability since at each panel the sum divided by $`2(1-\tau)`$ has a chi-square law with $D$ degrees of freedom. The exponential upper tail at twice the mean beats $`\exp(O(\sqrt n\log n))`$ panels. The last inequality uses $`1-\tau\le\sigma^2`$. This step avoids losing logarithms on the leading term.

For normalization, $`Z_G,Z_B\to1`$ in probability by [the partition estimate](j20-value-spin-denoising.md). The change satisfies

```math
 \mathbb E(Z_G-Z_B)^2
 =2\sum_{r\ge2}(1-\tau^r)\mathbb E_U K^r/r!
 \le 2(1-\tau)\mathbb E_U K^2e^{|K|}=O(n^{-2}).
```

The degree-one mean over signs vanishes. The last moment bound is [whole-word detection (3)](j20-value-spin-detection.md). Thus $`|Z_G-Z_B|=\widetilde O(n^{-1})`$ with high probability. Divide the nonconstant terms in (4)–(5) by their respective normalizers. The additional difference from changing the denominator costs $`\widetilde O(n^{-5/4})`$ in norm. Since $`p\asymp n^{-3/2}`$, we get $`\sup_S\|F_{G,S}-F_{B,S}\|_2=O(\sqrt p)`$ on a simultaneous good event.

### Avoiding small reference probabilities

Under the same event write $`F_{B,S}=1+f+g`$ by retaining the first three nonconstant degrees divided by $`Z_B`$ in $f$. Then $`\|g\|_2=\widetilde O(n^{-1})`$ and $`\|f\|_8=\widetilde O(n^{-1/4})`$ by the fixed-degree sign moment bound since $f$ has degree at most nine. The latter follows also by splitting into homogeneous degrees, expanding the eighth power with absolute coefficients and comparing to independent normals as in [panel detection](j20-value-spin-panel-detection.md). Consequently

```math
 U_S\{F_{B,S}\lt1/2\}\le 4^8\|f\|_8^8+16\|g\|_2^2
 =\widetilde O(n^{-2}).
```

Raising to the floor changes the density by $`\widetilde O(n^{-1})`$ in norm and adds mass at most $`\widetilde O(n^{-2})`$. Its norm before renormalization is bounded. Hence $`\|R_{B,S}-F_{B,S}\|_2=o(\sqrt p)`$ and $`R_{B,S}\ge1/3`$. Relative entropy is at most chi-square divergence, bounded by $`3\|F_{G,S}-R_{B,S}\|_2^2`$. This proves (3). It is unnecessary to control the reciprocal of the true marginal pointwise.

### Adaptive records

The [local center bound (4)](j20-value-spin-learning.md) gives a typical event $`\mathcal T`$ of disorder probability tending to one such that, for each fixed $B$ and each fixed law $Q$,

```math
 \Pr_H\left\{G\in\mathcal T,\ \mathrm{TV}(P_G,Q)\le1/8\right\}
 \le(n+1)(3/32)^{\lfloor d/20\rfloor}.
```

Indeed that result uses the center $`\tau B`$ and perturbation $`\sigma H`$ with the same $L$. In the unconditioned reference experiment the fit is independent of $H$ given $B$, even for adaptive choices, so this probability bound holds after averaging.

Let $`\mathcal E`$ include both typicality and the simultaneous bounds just proved, taking their intersection. Condition **both** full experiments, including $`B,H`$, on $`\mathcal E`$. The reference success probability is at most the displayed bound divided by $`\Pr(\mathcal E)`$. This order of operations matters since conditioning could inform the refit about $H$. Under either experiment the same rule selects the next subset from the history and any free random seed. The conditional divergence given $`B,H`$ accumulates at most $`C_{\beta,L}tp`$ by (3), the chain rule and the identical fitting rule. The parameter priors after conditioning are identical. Binary data processing on success gives actual unconditional success at most

```math
 \Pr(\mathcal E^c)+
 \frac{C_{\beta,L}tp+\log2}
 {\lfloor d/20\rfloor\log(32/3)-\log(n+1)+\log\Pr(\mathcal E)} .
```

This proves both lower claims. The reference was used for a divergence bound at the learning scale. A small per-step approximation whose transcript distance is controlled only on the detection scale would not suffice.

## Prior scope

[Goel, Kane and Klivans, Theorem 14, COLT 2019](https://proceedings.mlr.press/v99/goel19a/goel19a.pdf#page=21) give per-interaction accuracy in a pairwise Ising model with known independent missing rates and width-dependent sample costs. Here the tensor is cubic, decisions are made before each record with a hard cap, and the target is whole-law TV under the specified prior. The retained-moment method uses an elementary inverse inclusion probability. The additional comparison is (3), which bounds indirect information at the same scale even under adaptive panel selection. The result leaves efficient learning, arbitrary panel sizes, within-word selection and prior art priority open.

[Python](j20-value-spin-panel-learning.py) tests 2,177 triple inclusion cases, 48 exact correlated Hermite differences and 6,560 floored laws including zeros. [Lean](j20-value-spin-panel-learning.lean) checks the variance and mask scaling, the leading projection scale, and the floor and tail inequalities, six declarations with standard axioms at trust zero. The probabilistic bounds remain by hand.

```sh
python3.13 -B metrics/information-dec20b/j20-value-spin-panel-learning.py
file="$PWD/metrics/information-dec20b/j20-value-spin-panel-learning.lean"
cd ../math
LEAN_PATH="$(printf "%s:" "$PWD"/.lake/packages/*/.lake/build/lib/lean)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```
