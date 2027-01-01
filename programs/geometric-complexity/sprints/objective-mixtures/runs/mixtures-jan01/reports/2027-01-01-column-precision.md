# How much precision can a shared winner hide?

**Supervisor · mixtures-jan01 · 1 January 2027 · [slack and pin](../../../../../OBLIGATIONS.md).** Structural alignment at `d2c7bbc09cc1d2cefb71c953caa450655dbba345`. Use only the [fixed common winner](../../../MODEL.md), $`r=\lfloor n/12\rfloor\ge2`$, $k=3r$, $D=n(n+1)/2$. Write $G$ for target losses, $T$ for negative deficits and $`d=\binom k2`$ for ordinary target rank. A convex target column is a distribution on words, fixed over the rows. It has exactly the corresponding average loss. All price mixtures keep the zero word tight.

**Finding.** At every physical body, one winner can accommodate an entire positive box of dimension $`\Theta(D)`$ on convex target columns. Even a common row scale, strict gaps, two words per column and mixtures of full support are compatible. Conversely a polynomial addition can force any such crossing to use **both** tiny target weights and tiny normalizing scales. The precision thresholds can be set in advance to any polynomial number of bits. The second direction uses SWITCH's structural input. It does not require a joint table as input. If one exists the addition preserves polynomial joint cost including all losing columns.

This distinguishes the normalized grouped tests from a lower bound on $B$. It does not complete arbitrary abstract offsets on a physical body. The [separate completion question](2027-01-01-completion.md) still requires one dictionary on all columns at once.

## A positive box at every negative body

Let $`N=\binom{2r+2}2-1`$. For **any** polytope $Q$ and $`0\lt \delta\lt 1`$, one negative vertex and a number $`\alpha\gt 0`$ work for both statements.

1. There are $N$ fixed convex columns, each using a pair word and the zero word. The normalized losses $`G/\alpha`$ on full-support mixtures sharing this vertex contain the entire box $`[\delta,1]^N`$.
2. There are $N$ fixed such mixtures. The normalized losses of convex columns on them contain the same box.

Hence every finite table with entries in this interval and at most $N$ rows **or** at most $N$ columns occurs at a single winner, with actual negative losses zero there. Other negative columns stay in the model. This dimension is sharp in order since each box has linear span of dimension $N$ and the whole target has rank $d$. This is a statement about the freedom of convex columns. It supplies no simultaneous upper bound.

Fix a core of $r-2$ labels. The remaining pairs $`e_0,\ldots,e_N`$ give masks $`A_i`$ by adjoining the core. A word $`x_j`$ in mode $00$ with just pair $`e_j`$ lit has loss $`\mathbf1_{i=j}`$ on mask $`A_i`$ by the direct formula $`\binom{|A_i\cap e_j|}2`$. Use the vertex face of $Q$ maximizing the reading of $`A_0`$, then within it that of $`A_1`$, and so on. Break remaining ties by a fixed full-support mixture $`\rho`$ generic among the distinct reading profiles. Any vertex in the last face will do.

Put $`\xi=\delta/(4N)`$, $`t_j=c^j`$ for $`1\le j\le N`$, and $`\tau=c^{N+1}`$. For sufficiently small $`c\gt 0`$, all $`z\in[\xi,1]^N`$ occur simultaneously as follows. Include mass $`\tau`$ of $`\rho`$, put additional masses

```math
 m_j=t_j z_j-\tau G_\rho(x_j)\quad (1\le j\le N)
```

on $`A_j`$, and all remaining mass on $`A_0`$. Each $`m_j`$ lies between $`\xi t_j/2`$ and $`t_j`$, and the remaining mass exceeds $1/2$. For each competing vertex the first nonzero difference in the ordered list of readings is positive in favor of our vertex. At position $j$ its weighted contribution is bounded below by a positive constant times $`c^j`$ and all later terms are $`O(c^{j+1})`$, uniformly in $z$. At the final tie breaker there is no later term. There are finitely many vertices. Thus this entire box has the same winner, unique up to identical price readings. The mixtures are strictly positive on every mask. Their losses on $`x_j`$ equal $`t_j z_j`$ exactly.

Take $`\alpha=t_N/(4N)`$. Giving $`x_j`$ mass $`\alpha/t_j`$ and the rest to zero proves the first statement. These masses may even be rational by choosing rational $c$. For the second take the $N$ mixtures whose $z$ has a one in one position and $`\xi`$ elsewhere. Given a desired column $`y\in[\delta,1]^N`$ put

```math
 b=\frac{\xi\sum_j y_j}{1+(N-1)\xi},\qquad
 v_j=\frac{y_j-b}{1-\xi},\qquad
 \pi_j=\frac{\alpha v_j}{t_j}.
```

Here $`0\le b\le\delta/4`$, $`0\lt v_j\le2`$, $`\sum_j\pi_j\le1/2`$ and $`\xi\sum_jv_j=b`$. Give $`x_j`$ mass $`\pi_j`$ and the remainder to zero. At row $i$ the normalized loss is $`(1-\xi)v_i+b=y_i`$. This proves the box assertion. In particular all logical subset columns with prescribed positive hit level and unit misses fit on any list of at most $N$ logical rows. The whole subset cube obtained this way has only logarithmically many bits. Zero hits are excluded.

## A uniform order when positive masses have a floor

Fix $`0\lt e\le1/4`$, $`0\lt \mu\le1`$ and any finite $`W\ge0`$. Call a target column **covered** if its losses on all mixtures have a word representation with every positive mass outside the zero word at least $`\mu`$. We include the zero word for free when filling unused mass, since its loss is identically zero. There exists one addition $K$ with

```math
 p=\mathrm{xc}(K)\le\mathrm{poly}\big(n,\log(1/\mu),\log(1/e)\big)
```

such that for any $Q$ and any point of $Q+K$, all rows sharing this point at negative deficit at most $`W\alpha_\lambda`$ admit a single order of **all** covered columns. Here $`\alpha_\lambda\gt 0`$ are arbitrary. In that order

```math
 X\preceq Y\quad\Longrightarrow\quad
 G_\lambda(X)\le(1+e)G_\lambda(Y)+e\alpha_\lambda .                 \qquad (1)
```

The cost is in inequalities, without a bound on real coefficient sizes. One may take $Q$ to be a point. With a supplied joint table of cost $a+b$, the new bills are at most $a+p,b+p$ by [common addition](../tickets/om-group/model.md#three-different-changes-of-body). Fix a decomposition of each sum vertex and concatenate the old columns with the slacks of one preimage of the added component. Support deficits add for every mixture and every loser. Free equations and unbounded fibers do not alter the finite attained dual values. There is no constraint on old kernel corrections.

**Input and parameters.** Use [SWITCH (2)](../tickets/om-switch-local/local.md#positive-coefficients) and its [input check](../tickets/om-switch-local/checks.md) at `44004eeb7de810d77bfb8cfa4e45a647eddef017`. This text differs from the review pin `f3280aebbcf669d73a6d2855a89386d02aa496e0` in wording, the projection at $r=1$ and the final support explanation. The relevant formulas at $`r\ge2`$ agree. My parameter choice and deductions are separate from that review. The external input is the polynomial dependence on the **bit length** of the power of two $U$ in [Black et al., v1, Proposition 8.5](https://hexagonmath.org/pdf/2612.00451v1#page=21), using the same zero function and fixed mixture frequencies as SWITCH. Set

```math
 J=(n+2)^2,\quad H_0=2dJ,\quad U\ge J/(e\mu),\quad C=2(16dU+1)
```

with the least such power of two. Increasing the coefficient allowance leaves the zero function eligible. The comparison lift of SWITCH costs polynomially in $n$ and $`\log U`$. Denote its body by $K_0$. The integer word vectors $`b_x`$ in the pair formula still have $`\|b_x\|_1\le H_0`$, independent of $U$.

**Order proof.** On each nonempty closed vertex cell SWITCH gives fixed positive integers $`q_i`$ and integer vectors $`v_i`$, $`\|v_i\|_\infty\le q_i`$. At every row there, $G$ is a nonnegative combination of levels

```math
 F_0(x)=0,\qquad F_i(x)=Cq_iF_{i-1}(x)+b_x^\top v_i.
```

The first nonzero value for any word is a positive integer. The later increments can have either sign. On a covered column the first positive value is at least $`\mu`$, by nonnegativity on the entire support. Each increment has absolute value at most $`H_0q_i`$.

Put all-zero columns first. Sort the rest by **later** first positive level first, then by increasing value at that level. Break ties arbitrarily. For $`X\preceq Y`$, both values vanish before $Y$ starts. At its first positive level,

```math
 F_i(X)+e\mu\le(1+e)F_i(Y).
```

The inequality persists. At the next step the margin is at least $`q_{i+1}(Ce\mu-(2+e)H_0)\ge e\mu`$, even at opposite extreme increments. Thus (1) holds without additive error on that entire cell. In particular this is simultaneous over the continuum of admissible convex columns.

**Near winners.** Use the [finite subdivision argument of GROUP (28)](../tickets/om-group/ratio.md#uniform-passage-to-near-winners) at `e369c054a234d0b4adf918ffb56320a6892b1165`. Let $g$ be the minimum strictly positive vertex deficit of $K_0$ over the vertices of all its closed optimizer cells in the mixture simplex, defaulting to one. Use $K=M K_0$ with $`M\ge 1+J(D+1)W/(eg)`$. At the given point fix one decomposition and a vertex of the unscaled component with convex weight at least $1/(D+1)$. Its unscaled deficit is at most $`(D+1)W\alpha_\lambda/M`$. On a cell containing the row, interpolate through its vertices. Discard where the chosen vertex loses. Its deficit is affine there, so at most $`(D+1)W\alpha_\lambda/(Mg)`$ mass was discarded. Each target loss is at most $J$, including convex columns. The surviving terms all use one cell order, even if their mass is zero. The discarded contribution is at most $`e\alpha_\lambda`$, as claimed.

## What a grouped test would have to spend

Use [GROUP (29)](../tickets/om-group/ratio.md#immediate-consequence) with convex target columns and arbitrary translations fixed per column in each group. At misses require target loss at least $`\alpha_\lambda`$, at single hits at most $`(1-4e)\alpha_\lambda`$, and at single hits require negative loss at most $`W\alpha_\lambda`$. Take the layer $`h=\lfloor m/2\rfloor+1`$ on $m$ logical labels. Any two distinct rows intersect, so their shared singleton gives a common near winner. Two covered singleton columns in opposite set differences would force opposite orders by (1), which is impossible.

* If at most $t$ singleton columns in each group are uncovered, the group contains at most $`2^t`$ layer rows. Two of them agreeing on all uncovered positions would have opposite differences among the covered ones. Thus $`L2^t\ge\binom mh`$ for $L$ groups.
* With **arbitrary** convex columns a group contains at most one layer row of scale $`\alpha_\lambda\ge (D+1)J\mu/e`$. Indeed represent every column by at most $D+1$ words by convexity in moment space. Send each mass below $`\mu`$ to zero, losing at most $`(D+1)J\mu\le e\alpha_\lambda`$ on these rows. Compare the resulting covered columns. The original miss would be at most $`((1+e)(1-4e)+2e)\alpha_\lambda\lt \alpha_\lambda`$.

For example, for any prescribed bit budget $P$, columns with rational losses of denominator at most $`2^P`$ on each of $d$ independent pure rows are all covered by taking

```math
 \mu=\big(2^{dP}(d+1)!\,J^{d+1}\big)^{-1}.
```

Indeed the $d$ coordinates determine the entire loss profile. Express them in an affinely independent simplex of word columns. In the augmented matrix select an invertible square minor, of order at most $d+1$. Its entries are integers of absolute value at most $J$. Cramer's rule gives the claimed lower bound on each positive coefficient by clearing at most $d$ denominators. This includes all binary words and permits the chosen distributions to be unknown when the body is fixed. One can decrease $`\mu`$ further to make the scale threshold at most $`2^{-P}`$, still at cost polynomial in $n,P,\log(1/e)$. This is a family of additions indexed by the prescribed precision. No one finite precision excludes every real test.

**Boundary.** GROUP's real redesign and [local result](../tickets/om-group/local.md) start with a successful joint table. [SWITCH](../tickets/om-switch-local/local.md) addresses local rank and nested zeros. Here a polynomial addition independent of the input table controls positive gaps on convex columns, and the box shows precisely why the freedom to use small masses matters. The argument permits translations to vary by column, but it needs the target itself to pay misses. If translations pay the gap, or the tests recompute the support on a different body, the group count does not follow. There is no counting-order cost preservation or unrestricted growth verdict.

## Verification

[MixtureOrder.lean](MixtureOrder.lean) checks initial and propagated margins, the strict crossing contradiction, pair dilution and the transposed box arithmetic. Five trust-zero axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. [Exact controls](mixture_order.py) check 88,620 inequalities on 211 toy convex level lists with opposite signed increments, including equality in the margin parameter bound. They also check 24,576 normalized entries in both directions at all 1,280 box corners of two small displays, with a full-support tail and strict common winner. Geometry, size dependence on the external preprint, quantifiers and group counting are by hand. Comparison focused on the pinned SWITCH and GROUP proofs and the cited source. No independent verdict or priority claim for this note.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/reports
python3 -B "$d/mixture_order.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/MixtureOrder.lean")
```
