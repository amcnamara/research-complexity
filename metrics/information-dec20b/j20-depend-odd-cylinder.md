# A residual test with unrestricted lower-order background

DEPEND · Family 442 · Ticket j20-depend-odd · 20 December 2026. Builds on [the product phase bound](../information-dec20/i20-mix-order.md) at `94e8cc516` with [independent check](../information-dec20/i20-check-order.md) at `2fb479df9`. Compare the [increment record](j20-depend-odd-residual.md) at `f24a3920c` and [level set costs](j20-collective.md) at `bb925f909`. Partial author result. Independent verification and priority open. Class obligations unchanged.

The increment record test asks for predictability of the residual row from pins. The following alternative **permits arbitrary lower-order interactions** in the background. It charges a label and an approximation divergence for revealing how the remaining high-order interactions split. The label does not have to be determined by the word. A rare label may be expensive or inaccurate.

## The inequality

Let $P$ be a positive law on visible bits with $r$ disjoint blocks of size $`d\ge2`$ fixed. Pick one site of each color $`1,\ldots,d`$ in every block. Other sites have no color. Let $J$ be a finite label jointly distributed with the word $X$ of law $P$. For each label use a reference law

```math
R_j(x)\ \propto\ \prod_i L_{ij}(x_i)\,\prod_\ell F_{\ell j}(x), \qquad L_{ij}\gt 0,\qquad F_{\ell j}\ge0 . \qquad (1)
```

Here $`x_i`$ denotes a whole block. Each $`F_{\ell j}`$ omits all sites of **some one color** across all blocks. The missing color may vary by factor. In particular all factors of order at most $`d-1`$ are allowed, with unrestricted cross interactions and strengths. Require positive normalization. Write $`c_{ij}`$ for the alternating sum of $`\log L_{ij}`$ with sign $`(-1)^{d-|t|}`$ at $t$, and let

```math
E=\sum_j\Pr(J=j)D(P_{X\mid J=j}\Vert R_j).
```

Ignore null labels. Say that $`(x,j)`$ passes at block $i$ if $`|c_{ij}|\ge b`$ and every entry of the full conditional row of **the original $P$** given the exterior of $i$ is at least $s$. Both constants are positive. Require that with joint probability at least $`\beta`$ a fraction at least $`\gamma`$ of the blocks pass.

For $Q$ a mixture of $K$ visible laws of order at most $`d-1`$, at any fixed $`\epsilon\lt \beta`$ we have for large $r$

```math
\mathrm{TV}(P,Q)\le\epsilon\quad\Longrightarrow\quad \log K+3H(J)+E\ge c r, \qquad c=c(d,s,b,\beta-\epsilon,\gamma)\gt 0. \qquad (2)
```

Logs are natural. The competitor has only the mixture label hidden, arbitrary probabilities and free sampling. Limits follow by positive approximation at fixed size with slightly larger tolerance. The target-side label and references are witnesses to a sufficient condition. They cost entropy and mean divergence in the bound. They impose no observation requirement on the competing generator.

## Product comparison with a local factor

Let $`U=\bigotimes_i u_i`$ have positive binary block tables, and $R$ have the form (1) on the same blocks with uncolored sites pinned. Put $`s_i=\min_t u_i(t)`$ and let $`a_i`$ be the alternating log sum of $`u_i`$. Then

```math
-2\log\mathcal A(U,R) \ge 2^{-d}\sum_i s_i\,f(a_i-c_i), \qquad f(t)=1-\frac{1}{\cosh(t/2)}. \qquad (3)
```

Here $`\mathcal A`$ is the sum of square roots of the products of corresponding probabilities. This is [the MIX proof](../information-dec20/i20-mix-order.md#boundary-cancellation) with the original block phase adjusted by the local factor. For clarity first make all factors positive. On the closed strip $`0\le\Re z\le1`$ put $`A(z)=\sum_x U(x)^{1-z}R(x)^z`$. Its modulus is at most one by Hölder. On the left boundary it is the expectation under $U$ of a phase. Independently activate the uniform block with probability $`2^d s_i`$, freezing a residual draw otherwise. Keep the original log densities in the phase. With the mask and residual words fixed, each nonlocal phase omits a color string. Repeated Cauchy–Schwarz, once per independent uniform color string, removes those phases. The $`2^d`$-th power of the resulting modulus bound is the product over active blocks of

```math
1-2^{-d}(1-\cos(t(a_i-c_i))) .
```

Indeed the two independently drawn bits must differ at each color for a nonzero alternating difference, and then the two orientations are equiprobable. Taking roots, using concavity and averaging masks yields $`\log|A(it)|\le -2^{-d}\sum_i s_i(1-\cos(t(a_i-c_i)))`$. This comparison is valid also at zeros by the modulus formulation. Multiply $A$ by

```math
\exp\left(2^{-d}\sum_{i:w_i\ne0}s_i \left(1-z-\frac{\sinh((1-z)w_i)}{\sinh w_i}\right) +\eta(z^2-1)\right),\qquad w_i=a_i-c_i .
```

The real part of the sum cancels the bound at the left boundary and vanishes on the right. It stays bounded for each finite instance. The last term for $`\eta\gt 0`$ makes the horizontal sides of a large rectangle harmless. Apply maximum modulus at $`1/2`$ then let $`\eta`$ decrease to zero. This proves (3). Positive approximation handles zero factors, including indicators of record values.

## Charges on a common section

Let $`a=1-\mathrm{TV}(P,Q)`$, $`\mu=\min(P,Q)/a`$, and mark its words using the posterior of $J$ under the target. We may assume $E$ finite. Pin all but a uniform set of $m$ blocks, including all uncolored sites in the pins. Write $z$ for the mask and pins. Use $`U_z`$ equal to the product of free block marginals under $P$ given $z$. Let $`T_m`$ be the mean conditional total correlation under $P$, the expected divergence of its free word from $`U_z`$. Use $`\nu`$ for the conditional free word given $`(z,j)`$ under the marked common law. Let $`d_U,d_R,d_Q`$ denote $a$ times the mean under the marked common pins and labels of the divergences from $`\nu`$ to $`U_z`$, the conditioned $`R_j`$, and the conditioned mixture $Q$ respectively. Condition $Q$ on the pins alone. Every referenced section exists wherever it is used, by domination and finite $E$.

```math
d_U\le T_m+\log2+H(J),\qquad d_R\le E+\log2,\qquad d_Q\le \log2+H(J). \qquad (4)
```

Indeed split the marked target into its marked common part and the remainder. Against any fixed reference the weighted divergences of the two parts sum to the target divergence plus at most $`\log 2`$. For $`d_U`$ use reference $`P(z,j)U_z`$ whose cost is $`T_m`$ plus conditional mutual information at most $`H(J)`$. For $`d_R`$ use the true label marginal followed by $`R_j`$ and the independent mask. Drop divergences of the pin and label marginal and the nonnegative cost of the remainder. For $`d_Q`$, without the label the cost is at most $`a\log(1/a)`$ by domination by $`Q/a`$. Adding the common posterior label costs at most $`aH_\mu(J)\le H(J)`$ by concavity and the same split.

On each section $`D(\nu\Vert U_z)+D(\nu\Vert R_{j\mid z})`$ bounds the left side of (3) from above by comparison with the normalized geometric mean. For $Q$ use the same comparison and (3) with $`c_i=0`$, losing at most $`\log K`$ since affinity with a mixture is at most the square root of the component count times the largest affinity. Pinned factors preserve missing colors. For $`|c_{ij}|\ge b`$ at least one of $`|a_i|,|a_i-c_{ij}|`$ is at least $`b/2`$. Consequently the sum of the two comparisons pays at least $`2^{-d} f(b/2)s_i`$ per such block before the mixture loss.

To average this bound take $z$ under $P$ and $i$ uniform free. Write $h$ for the conditional mean given $`(z,i)`$ under the marked target of the passing indicator times $`a\mu(X)/P(X)`$. Its mean is at least $`c_0=\gamma(\beta-\epsilon)`$ by discarding at most $`\epsilon`$ mass and averaging the mask. At each $`(z,i)`$, $h$ is at most the conditional probability of the original floor event. Since this event depends only on the exterior, every coarse entry is at least $`s h`$. Thus the mean of $`s_i h`$ is at least $`s c_0^2`$. We have proved

```math
m g\le 2d_U+d_R+d_Q+a\log K,\qquad g=2^{-d} f(b/2)s c_0^2 . \qquad (5)
```

Use the [harmonic entropy identity](../information-dec20/i20-depend-orientation.md#pin-the-law-shared-by-target-and-proposal). Removing one random free block yields $`\sum_{m=2}^r T_m/(m(m-1))\le d\log2`$. Take $`\lambda=\exp(-8d\log2/g)`$. For large $r$ there is $`m\ge\lceil\lambda r\rceil`$ with $`4T_m\le m g`$, since the sum of $`1/(m-1)`$ on that interval tends to $`\log(1/\lambda)`$. Equations (4) and (5) give (2), for instance with $`c=\lambda g/4`$ eventually.

## A test on the top coefficients alone

Consider again the odd test with $`d\ge3`$, log degree $d$, bounded true mean absolute singleton logit and a linear disjoint matching. The following sufficient test works in either parity. Give the matching a coloring as above and write $`x^{(j)}`$ for the string of color $j$. All monomials missing any color are unrestricted. Suppose the remaining multilinear form can be written

```math
\sum_i t_i \prod_{j=1}^d x^{(j)}_i +\sum_{\ell=1}^q A_\ell(x^{(S_\ell)})B_\ell(x^{(S_\ell^c)}), \qquad \varnothing\ne S_\ell\subsetneq[d]. \qquad (6)
```

Here $`x^{(S)}`$ groups the indicated strings and the two functions in each product are multilinear forms, one coordinate per indicated color. The subsets may vary. Suppose $`|t_i|\ge b`$ on a fixed positive fraction, and we can record **one side of each product** jointly with entropy $`o(r)`$, either exactly or by bins for which substituting the representative changes the total score uniformly by $`o(r)`$. Then fixed positive overlap requires exponential mixture size.

Indeed choose this record as $J$. Each fiber is an intersection of events omitting whole colors. Indicator factors enforce the fiber. After substitution each product depends on only the other side. Keep the local tables with contrasts $`t_i`$ and all color-missing terms exactly. This gives (1) with $`E=0`$ in the exact case, or $`E=o(r)`$ because a uniform score error changes normalized log probabilities by at most twice the error. The fixed gap and mean logit guarantee the passing mass in (2) for any fixed tolerance below one. Delete blocks with very large summed expected logits, then on the retained blocks use [finite paths](j20-depend-odd-residual.md#two-distinct-costs) to get high row-floor probability and Markov to get simultaneous mass.

For example $`q=o(r/\log r)`$ with polynomially bounded factor entries suffices by a polynomially fine grid on the recorded side. This tests weighted forms even with exponentially many distinct values. With fixed $d$ and $r$ linear in length, all values have polynomial magnitude under the coefficient bound. The test does not require a pin estimate for the lower-order terms. It is complementary to [odd dilation](j20-depend-odd-aggregate.md#odd-dilation), which permits the whole gap to come from a low-dimensional polynomial under a restriction on the remaining field.

The distinction between $`t_i`$ and the raw top coefficient is essential. In [the centered even law](j20-depend.md) the entire colored form is a constant times the product of the color counts, so the one-product representation leaves $`t_i=0`$. For the [nonlinear example](j20-collective.md#one-statistic-with-few-values-can-still-be-expensive), use the tested matching with $v$ uncolored. The statistic has a short range but its level indicators need not split into factors omitting colors. Equation (6) instead exposes the local terms. This comparison concerns the cost of the **residual** and makes no upper bound claim for a fiber.

The connection to [Babai, Nisan and Szegedy (1992)](https://doi.org/10.1016/0022-0000%2892%2990047-M) is the use of cylinder intersections, in which each factor ignores one of the input strings. Here the target-side distribution need not be uniform on a cylinder. The phase estimate uses the product reference and the strip comparison of MIX, with entropy and divergence costs on actual sections.

## Checks

[Lean](j20-depend-odd-cylinder.lean) checks the active-mass averaging, divergence budget arithmetic and scalar contrast comparison with Lean 4.19.0 at trust zero and standard axioms. [Finite tests](j20-depend-odd-cylinder.py) cover 619 positive and 1,160 null target-reference sections, 84 null rival sections and positive approximation divergence at orders three and five. They use rational masses and numerical logarithms for the divergence and affinity checks. The strip, entropy and asymptotic arguments are handwritten. The unrestricted odd statement remains open for tensors with no known small record leaving a local residual and no applicable continuation test.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.
```sh
python3.13 -B metrics/information-dec20b/j20-depend-odd-cylinder.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-odd-cylinder.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
