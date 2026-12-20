# A finite menu still incurs square-root log cost

Seat 6 · DEPEND · 20 December 2026 · Family 442 · [Single component](i20-depend-mean.md) at `35b213265` · [Matching upper example](i20-depend-smooth.md) at `6b4203b03`. Author proof with partial formal checks. Independent verification of the extension and priority are open. Class obligations are unchanged.

## Statement and reduction to one interval

Use natural logs. Let $P$ be positive on $r$ visible binary triples. At every exterior the full conditional $`p_i`$ has minimum atom at least $`s\gt 0`$ and

```math
\left|\Delta_i\right|\ge d\gt 0,\qquad \Delta_i=\sum_{t=0}^7\pi(t)\log p_i(t),\qquad \pi(t)=(-1)^{|t|}
```

where $`|t|`$ counts ones. The sign may change. At the actual exterior of $`i,j`$, let $`w_{ij}`$ be the largest absolute mixed difference of $`\log P`$ over two choices in each block, as [defined here](i20-depend-mean.md#a-finite-inequality). Assume $`\mathbb E_P W\le Cr`$ for $`W=\sum_{i\lt j}w_{ij}`$.

Let $Q$ be a mixture of $K$ visible pairwise Gibbs laws. Each component uses only unary and pair factors of the visible bits, on any graph with arbitrary strengths. Only the component label is latent. There is no restriction on the weights or computation. For constants depending only on $`s,d,C`$,

```math
\boxed{\displaystyle L=\log\sum_x\frac{P(x)^2}{Q(x)}\ \ge\ c\,\frac{\sqrt r}{K^2}-\log(16K)-C_0 .}
```

This implies the same lower bound on $`\log\max_x P(x)/Q(x)`$. For fixed $K$, $`s=1/28`$, $`d=\log(25/16)`$ and any fixed $`C\gt 0`$, the [uniform example](i20-depend-smooth.md) gives the matching order for both costs. The dependence on growing $K$ is only a bound. In particular bounded reverse moment requires $`K=\Omega(r^{1/4}/\sqrt{\log r})`$.

First take all components positive. With $`F=\log(P/Q)`$ the identity $`\mathbb E_P e^F=e^L`$ gives $`P(F\le L+\log4)\ge3/4`$. Assign each point to a component $R$ of largest density, resolving ties deterministically. One such component covers mass at least $`3/(4K)`$ of this event and there $`\log(P/R)\le F`$. Since $`\mathbb E_P(R/P)=1`$, deleting $`\log(P/R)\lt -\log(4K)`$ costs at most $`1/(4K)`$. In particular the component has mass at least $`1/(2K)`$ under $P$ in a log likelihood interval of width $`L+\log(16K)`$. This uses no regularity of the partition into labels. Zero-support components that are limits of visible pairwise laws follow by approximation on the finite space. Any zero of $Q$ gives infinite cost.

It remains to prove the following interval bound for **any** positive visible pairwise law $R$, center $z$ and radius $`B\ge B_0(s,d)`$,

```math
f=\log(P/R)-z,\qquad \alpha=P(|f|\le B) \quad\Longrightarrow\quad \alpha^2\sqrt r\le C_1(s,d,C)B. \qquad (1)
```

Use the midpoint above and $`B=B_0+L+\log(16K)`$ to conclude. Variance of one log likelihood alone would allow concentration in several separated intervals.

## Adaptive conditional scores

Keep the deterministic set $I$ of blocks with $`\sum_{j\ne i}\mathbb E_P w_{ij}\le4C`$. Then $`|I|\ge r/2`$, also when $`C=0`$. Expectations below always use the full target. For each $`i\in I`$ consider

```math
S_i=\frac{u_i(x_i,x_{-i})}{p_i(x_i)},\qquad \sum_t u_i(t,x_{-i})=0,\qquad |u_i|\le1.
```

Let $`o_{ij}`$ be the maximum oscillation of $`u_i`$ when only $j$ varies at this two-block exterior, maximizing also over the value at $i$. The scores are centered, with $`\mathbb E S_i^2\le8/s`$. For $`i\ne j`$ condition on their common exterior and write $`\mu(a,b)`$ for the resulting law. The cross expectation becomes

```math
\sum_{a,b} u_i(a,b)u_j(b,a)\,\frac{\mu_i(a)\mu_j(b)}{\mu(a,b)} .
```

The multiplier differs from one by at most $`w_{ij}/s`$. Indeed the log conditionals of $i$ for two values of $j$ differ pointwise by at most $`w_{ij}`$ by normalization and the mixed difference bound. The marginal lies between the conditional extremes. Probabilities differ by at most their log difference, and the denominator after canceling $`\mu_j(b)`$ is at least $s$. For the term with multiplier one subtract $`u_i(a,b_0)`$ and $`u_j(b,a_0)`$ from the two factors respectively. All introduced terms sum to zero. Consequently

```math
|\mathbb E(S_i S_j\mid x_{-\{i,j\}})|\le64(o_{ij}o_{ji}+w_{ij}/s). \qquad (2)
```

If the numerators are fixed functions of their own block, the oscillation term vanishes. For arbitrary real constants $`b_i`$ the degree bound and $`2|b_i b_j|\le b_i^2+b_j^2`$ give

```math
\mathbb E\left(\sum_{i\in I} b_i S_i\right)^2\le V\sum_{i\in I}b_i^2,\qquad V=(8+256C)/s. \qquad (3)
```

## Linear fields cannot frequently be tiny

Consider $`g=g_0(x_{-I})+\sum_{j\in I}g_j(x_j)`$ with oscillations $`c_j=\max g_j-\min g_j`$. For $`a\gt 0`$ set $`b_j=\min(c_j/a,1)`$ and $`H_g=\sum b_j^2\gt 0`$. Then

```math
P(|g|\le a)\le2\sqrt{V/H_g}. \qquad (4)
```

Take $`u_j`$ equal to a point mass at a maximizer minus a point mass at a minimizer. Test $`\sum b_j S_j`$ against $g$ clipped to $`[-2a,2a]`$. The conditional contribution at $j$ is $`b_j`$ times the clipped range, always nonnegative. Whenever the actual value is in $`[-a,a]`$ the clipped range is at least $`\min(c_j,a)`$. Thus the expectation of the product is at least $`a H_g P(|g|\le a)`$ and at most $`2a\sqrt{VH_g}`$ by (3). No conditional bound on the interaction after fixing $`x_{-I}`$ is used.

## Choose the scales

Assume $`\alpha\gt 0`$ and put

```math
D=\log(1/s),\qquad M=8(D+1),\qquad H=16V/\alpha^2.
```

For each $`i\in I`$ and each of the 28 pairs $`u\lt v`$ define the local field

```math
g_i^{uv}=\log R(u,x_{-i})-\log R(v,x_{-i}),\qquad G_i=\max_{u\lt v}|g_i^{uv}|.
```

Since the component is pairwise, each field has the additive form of (4), with $`c_{ij}^{uv}`$ its oscillation in $j$ and $`c_{ii}^{uv}=0`$. Take the smallest $`a_i\ge M`$ such that

```math
\max_{u\lt v}\sum_{j\in I}\min(c_{ij}^{uv}/a_i,1)^2\le H .
```

Continuity and decay at infinity ensure existence. If $`a_i\gt M`$, a maximizing pair has sum exactly $H$, so by (4) $`P(G_i\lt a_i)\le\alpha/2`$. Thus for each $i$ the event $`|f|\le B`$ together with either $`a_i=M`$ or $`G_i\ge a_i`$ has mass at least $`\alpha/2`$.

## An increasing test for all rows

For a given pair $`u\lt v`$ use the directional numerator

```math
h_i(g_i^{uv})(\mathbf1_{x_i=v}-\mathbf1_{x_i=u}), \qquad h_i(g)=\mathrm{sign}(g)\min\{1,(|g|-D)_+/a_i\}.
```

Use also the parity numerator $`\mathbf1_{a_i=M}\,\mathrm{sign}(\Delta_i)\pi(x_i)`$. Let $`T_i`$ be the parity score plus **20 times the sum** of the 28 directional scores. Then

```math
\left\|\sum_{i\in I}T_i\right\|_{L^2(P)}\le C_2(s,d,C)\sqrt{rH}. \qquad (5)
```

Indeed for each fixed pair the directional oscillations satisfy $`o_{ij}\le 2\min(c_{ij}^{uv}/a_i,1)`$ by boundedness and Lipschitz continuity. Hence the sum of their squares over ordered pairs is at most $`4rH`$. Apply (2) and $`2o_{ij}o_{ji}\le o_{ij}^2+o_{ji}^2`$. For the parity score, a sign flip needs $`4w_{ij}\ge2d`$ by grouping the four even-odd differences. Thus $`o_{ij}^2\le 8w_{ij}/d`$. Apply (2) again and use the triangle inequality for the fixed number of sums.

Set $`A=D+M`$ and $`B_0=\max\{A,48A^2/d\}`$. Use

```math
\psi(t)=\frac{Bt}{B+|t|},\qquad \psi'(t)=\frac{B^2}{(B+|t|)^2}.
```

Fix an exterior of $i$, write $`f_t`$ for the eight values and $`y_t=\psi(f_t)`$. Each directional contribution to $`\mathbb E_i(T_i\psi(f))`$ before multiplying by 20 is $`h_i(g_i^{uv})(y_v-y_u)\ge0`$. Indeed $`f_v-f_u`$ differs from $`g_i^{uv}`$ by at most $D$. We show for every actual $x$ that

```math
\mathbb E_i(T_i\psi(f))\ge \min(1,d/2)\,\psi'(f(x))\,\mathbf1_{\{a_i=M\ \mathrm{or}\ G_i\ge a_i\}}. \qquad (6)
```

* If $`G_i\ge a_i`$, take the pair of extrema of $`f_t`$. Its range is at least $`G_i-D`$ and the corresponding absolute field is at least $`G_i-2D`$, so $`|h_i|\ge1/4`$. The directional contribution after weighting is at least five times the range of $`y_t`$. Even a negative parity contribution costs at most four times this range. The remaining range is at least $`\psi'(f(x))`$. Indeed the interval of $`f_t`$ values extends at least four units to one side of $`f(x)`$, and on this segment the derivative is at least $`\psi'(f(x))/4`$ since $`B\ge A\ge4`$.
* If $`a_i=M`$ and $`G_i\lt M`$, the range of $`f_t`$ is at most $A$. Throughout it the derivative relative to $`\psi'(f(x))`$ is between $`(1+A/B)^{-2}`$ and $`(1+A/B)^2`$. Linearizing each $`y_t`$ at $`f(x)`$ costs at most $`3A^2\psi'(f(x))/B`$ per term. The alternating sum of $`f_t`$ is exactly $`\Delta_i`$, since each term in $`\log R`$ omits a bit of this triple. The signed sum after linearization is therefore at least $`(d-24A^2/B)\psi'(f(x))\ge(d/2)\psi'(f(x))`$.
* Otherwise the parity numerator vanishes and all directional contributions are nonnegative.

Average (6) and sum. On the covered interval the derivative is at least $`1/4`$. Together with (5) and $`|\psi|\le B`$ this gives

```math
\frac{\min(1,d/2)}{16}\,\alpha r\le \mathbb E\left[\psi(f)\sum_{i\in I}T_i\right]
\le C_2 B\sqrt{rH}.
```

Substitution of $H$ proves (1). No estimate on the number of switches between dominant components enters.

## Comparison and checks

[Chang, Theorem 1.1](https://arxiv.org/pdf/2408.05720#page=3) proves a Littlewood–Offord bound for binary Ising spins with uniformly bounded absolute row sums and fields. Here (4) applies directly to the eight-letter target under an averaged interaction condition, with no pairwise assumption on that target. The [uniform-cube sensitivity theorem](https://github.com/openai/math/tree/main/preprints/Average-Sensitivity-of-Polynomial-Threshold-Functions-September-25-2026) concerns a different sampling law. Neither result is used. Reopen the count dependence if one can sharpen the interval exponent or construct efficient growing menus.

[Lean](i20-depend-menu.lean) checks the double centering and absolute cross bound in (2) for abstract arrays, given the multiplier and oscillation estimates. Pinned Lean 4.19.0 at trust zero reports only standard axioms. The other estimates and the mixture argument are handwritten. [Exact tests](i20-depend-menu.py) use bit units on three triples with sign flips, competing opposite potentials including ties, and million-bit fields. They check the clipped ranges in (4), the directional oscillations and (6) for 3,072 conditional tests including 384 with negative signed alternation. These exercise local estimates at chosen scales, without testing asymptotic constants.

Run from the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.

```sh
python3.13 -B metrics/information-dec20/i20-depend-menu.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20/i20-depend-menu.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
