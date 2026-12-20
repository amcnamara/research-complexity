# Recovering an always-valid fallback from approximate validity

**COINS · i20-coins-regular · 20 December 2026.** When a common observation occurs with positive probability at every input, an exact block auxiliary must always admit a valid report at the all-common observation. This note shows that an approximate auxiliary can be extended to meet **that constraint** at negligible normalized information cost. Unlike [the rectangle argument](i20-coins-regular-support.md), this permits structural zeros in the observation channel. It does not enforce the exact report probabilities or validity of every other decoder branch.

## Statement

Let $`A_x`$ be finite observation rows with $`A_x(b)\gt0`$ for every $x$ at some fixed observation $b$. Let $E$ be an allowed relation between finite input and report letters with a nonempty allowed set at every input. Consider **any** sequence of priors on $`X^n`$, even correlated, and any finite auxiliary $J$ drawn given $`X^n`$. Independently given the input, generate $`Y^n`$ through the product observation experiment. A decoder uses only $`J,Y^n`$ and private randomness to give $`Z^n`$. Suppose

```math
\frac1n\sum_i\Pr((X_i,Z_i)\notin E)\to0 .
```

Then there are deterministic functions $`W^n=W^n(X^n,J)`$ such that

```math
(X_i,W_i)\in E\quad\text{at every site},\qquad H(W^n\mid J,Y^n)=o(n). \qquad (1)
```

Validity holds on every input and auxiliary pair by defining the function arbitrarily subject to validity off the prior support. The entropy statement uses the given prior.

For an exact auxiliary as in [the sufficient region (4)](i20-coins-conversion.md#independent-products-and-a-simple-sufficient-region), take $`E=\{(x,z):B_x(z)\gt0\}`$. Any report possible under $`J=j,Y^n=b^n`$ must be valid at every compatible input word. In the approximate setting, (1) lets us append a fallback $`W^n`$ to $J$. This adds only $`o(n)`$ to $`I(X^n;J\mid Y^n)`$. With the original decoder it adds **zero** to $`I(Z^n;J\mid X^n)`$. Using the fallback at $`b^n`$ makes that branch always valid. If $`\max_x A_x(b)\lt1`$ the overwrite changes row TV by at most $`(\max_x A_x(b))^n`$ and both normalized report entropies by vanishing amounts. The existence of a fallback holds without this upper bound.

## Increasing the information slightly

Fix $`0\lt d\lt \min_x A_x(b)`$ with $`d\lt1`$ and a positive integer $K$. Use levels $`0=t_0\lt t_1\lt\cdots\lt t_K\lt t_*=d`$. At strength $t$ the observation distribution is

```math
C_x^t(a)=(A_x(a)-t\mathbf1_{a=b})/(1-t).
```

Write $`T^k`$ for the whole word at strength $`t_k`$, and similarly $`T^*`$. Thus $`T^0`$ is the actual observation. A higher strength $u$ degrades to a lower strength $t$ by retaining each letter with probability $`(1-u)/(1-t)`$ and otherwise replacing it by $b$. This rule is independent of the input.

Couple any fixed number of higher observations over one lower observation. First generate the lower word. Then generate the higher words independently given that lower word and the full input, each with the backward conditional law of its degradation. Conditional on the full input this is a product across sites. At each site the joint higher letters have full support on the product of their respective supports. Indeed the lower letter $b$ has positive probability and can be obtained from each higher letter by replacement.

Here is the only reverse inequality needed. For functions $`f_j`$ of the separate higher words with values in the unit interval, some finite $`a\ge1`$ independent of length satisfies

```math
\mathbb E\prod_j f_j\ \ge\ \left(\prod_j \mathbb E f_j\right)^a . \qquad (2)
```

Here the input is fixed, as are any extra parameters of the functions. To see this for two words, the conditional law of the second letter given the first dominates a fixed positive fraction of its own marginal at every site, uniformly over the finite set of state letters. Apply the [refresh proof of (2) in the support note](i20-coins-regular-support.md#an-observation-refinement-and-a-product-inequality) using this fraction, restricted to the actual supports. Its external input is [Mossel, Oleszkiewicz and Sen, v5, Corollary 6.4](https://arxiv.org/pdf/1108.1210v5#page=15). For more words group the last words into one higher-dimensional letter, then apply the two-word bound and induction. All the exponents are fixed before taking length to infinity.

## Flags for possible forbidden inputs

Choose a uniform site $i$ independently. For each report letter $z$ set

```math
\begin{aligned} F_z&=\mathbf1_{(X_i,z)\notin E},& G_z^k&=\mathbb E[F_z\mid i,J,T^k],\\ D_z^k&=\mathbb E[G_z^k\mid i,J,X^n],& H_z^k&=\mathbb E[G_z^k\mid i,J,T^*]. \end{aligned}
```

In the last expectation the lower observation $`T^k`$ is obtained by degrading $`T^*`$. Thus $D$ is computable by Alice with the auxiliary and $H$ is computable with the highest observation. We may compute both using the known prior. Consider the joint law of all $`F,D,H`$ with the same $`i,J,X^n,T^*`$, and pass to a weakly convergent subsequence on their fixed compact cube. In its limit define binary flags

```math
a_z^k=\mathbf1_{D_z^k\gt0},\qquad c_z^k=\mathbf1_{H_z^k\gt0},\qquad 1\le k\le K.
```

We prove three almost sure properties.

**First, $`F_z\le a_z^k`$.** At finite length, for $`v\gt0`$,

```math
\Pr(F_z=1,D_z^k\le v^2) \le \Pr(F_z=1,G_z^k\le v)+\Pr(G_z^k\gt v,D_z^k\le v^2)\le2v .
```

The first term uses the posterior identity, the second conditional Markov. Pass to open thresholds from below and let $`v\downarrow0`$.

**Second, for each $k$ some $`a_z^k=0`$.** Couple one $`T^k`$ for each $z$ over the same actual observation, using the backward construction. Evaluate each $`G_z^k`$ on its own word. Conditional on the input, site and auxiliary, (2) bounds the expected product below by $`(\prod_z D_z^k)^a`$. On the other hand the product is at most $`\sum_z G_z^k f_z`$, where $`f_z`$ is the decoder probability of letter $z$ given the actual observation, site and auxiliary. Each summand has expectation $`\mathbb E[F_z f_z]`$, since the actual observation is a degradation of that higher word. The sum of these expectations tends to zero by the assumption. Thus $`\prod_z D_z^k=0`$ in the limit.

**Third, $`a_z^{k+1}\le c_z^k\le a_z^k`$ for $`k\lt K`$.** Suppress $z$. For the right inequality, $`\mathbb E[H^k\mid i,J,X^n]=D^k`$ by the input-independent degradation, so $`\mathbb E[H^k\mid D^k]=D^k`$ persists in the limit.

For the other direction, couple $`T^{k+1},T^*`$ over $`T^k`$ by the backward construction. Although both higher observations are conditionally independent given the input and the lower observation, they need not be independent given just the lower observation and $J$. Use the split

```math
\begin{aligned} \mathbb E[G^{k+1}\mathbf1_{H^k\le v^2}] &\le \mathbb E[G^{k+1}\mathbf1_{G^k\le v}] +\Pr(G^k\gt v,H^k\le v^2)\\ &\le 2v . \end{aligned}
```

Indeed $`\mathbb E[G^{k+1}\mid i,J,T^k]=G^k`$ by degradation, and $`\mathbb E[G^k\mid i,J,T^*]=H^k`$ by definition. Apply (2) conditionally to the two factors on the left. For fixed $`w\gt0`$ this gives

```math
\Pr(D^{k+1}\gt w,H^k\le v^2)\le (2v)^{1/a}/w
```

by Jensen's inequality. Pass to the limiting law using open thresholds and let $`v\downarrow0`$, then $`w\downarrow0`$. This proves the other direction.

## Extracting a word

For every $z$ the number of disagreements between the two flags over the first $`K-1`$ levels is at most one, by telescoping the third property. For $`K\ge2`$ choose a common level $k$ at which the chance of any disagreement is at most $`|\mathcal Z|/(K-1)`$. Alice chooses the first letter in a fixed order with $`a_z^k=0`$. It exists and is valid by the first two properties. A predictor with the highest observation chooses in the same way using $`c_z^k`$, with any default.

To implement this at finite length, replace every positivity threshold by a small common positive threshold that is not an atom of any relevant limiting variable. The probability of changing any flag in the limit tends to zero as the threshold decreases, and the finite probabilities at the chosen thresholds converge. Alice corrects any missing or invalid choice to any valid letter. Thus along this subsequence the expected fraction of disagreements can be made at most $`|\mathcal Z|/(K-1)`$ plus arbitrarily small slack. The site rule defines the word simultaneously by evaluating it at every site.

For mean disagreement $e$, conditional subadditivity and a mismatch indicator give

```math
H(W^n\mid J,T^*)\le n(h_2(e)+e\log_2|\mathcal Z|).
```

Passing from the highest observation to the actual one adds at most

```math
I(X^n;T^*\mid J,Y^n)\le I(X^n;T^*\mid Y^n)\le n(h_2(d)+d\log_2|\mathcal Y|).
```

The first bound uses the conditional independence of $J$ from the two observations given the input. The second follows by specifying the replacement mask and the replaced letters. The coupled degradation also ensures $`W^n-(J,T^*)-Y^n`$. Choose $d$ arbitrarily small and $K$ sufficiently large before taking subsequences. If the infimum of the normalized conditional entropy over valid functions were bounded away from zero on any subsequence, these choices and a further compact subsequence would contradict that bound. This proves (1).

## Checks and remaining issue

[Python](i20-coins-regular-fallback.py) checks 480 support cells in couplings of two and three higher observations for a four-symbol observation experiment with structural zeros. It verifies both conditional expectation identities used in the split and its bound on 289 positive coupled records at 16 thresholds. [Lean](i20-coins-regular-fallback.lean) checks `Fallback.small` and `changes` with `propext`, `Classical.choice` and `Quot.sound`. The reverse-product application, limit extraction and entropy argument are handwritten. Independent verification and priority are open.

The obstruction at the all-common observation alone cannot force a nonvanishing extra information cost. The proof does not give a decoder that clips every forbidden report while preserving the entropy of the main decoder. Nor does it convert a TV estimate into simultaneous exact probabilities on the allowed pairs.

```sh
python3.13 -B metrics/information-dec20/i20-coins-regular-fallback.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-coins-regular-fallback.lean)
```
