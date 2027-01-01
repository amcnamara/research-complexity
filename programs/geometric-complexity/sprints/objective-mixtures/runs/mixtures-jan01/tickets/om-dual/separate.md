# An exact price for separate word and translation repairs

**DUAL · [slack](../../../../../../OBLIGATIONS.md) · adverse example after adaptive additions.** For the [actual mixture table](../../../../MODEL.md) let $G$ be the pure target deficits, with all words as columns, and $`R=\mathrm{rank}_+(G)`$. The following holds for $`r=\lfloor n/12\rfloor\ge2`$.

Start with **any** successful solution of lift cost $a$ and width $b$. There is a single new physical body of cost $`a+O(D)`$ and, at any requested positive relative tolerance, a fixed dictionary of width $`b+O(D)`$ with the following properties.

* Every pure row factors. Every mixture has a common payment exact on all words at every winning translation and within the tolerance entrywise elsewhere, including all ties. All errors are overpayments.
* See this entire body and dictionary, then add **any** translation-only factors and fewer than $R$ arbitrary word-only factors. Choose all mixture coefficients again. There is still a single combination of columns $z$ with total mass one, $`\|z\|_1\le2`$, nonnegative on every factor simultaneously and strictly negative on one true mixture. It uses **one losing vertex and two masks**.
* More generally the same conclusion holds for arbitrary added joint factors $`H_j`$ admitting, on the marked columns below, a common nonnegative word representation of width $`w\lt R`$,

```math
             H_j(x,q)=\sum_{l=1}^w a_{jl}(q) W_l(x),\qquad
             a_{jl}(q),W_l(x)\ge0.                                  \qquad (1)
```

  Translation-only additions are still free. In particular restrictions on the number of added factors alone are unnecessary in this statement. No condition is imposed on the old dictionary's word representation.
* Exactly $R$ word-only functions suffice with translation-only payments. Alternatively **one** additional joint factor of word width $R$ suffices with the existing dictionary. Thus the distinction applies even to one new factor of small ordinary matrix rank.

Here $`(3/2)^r\le R\le\binom{3r}r`$. The lower bound follows by varying all subsets of $r$ free labels, padding each to a mask of size $r$ with inert labels, and taking words with the distinguished bits $`(0,1)`$ and payload supported on the free labels. The loss is one on disjoint pairs and zero on singleton intersections. Each factor covers a rectangle avoiding the latter and contains at most $`2^r`$ of the $`3^r`$ disjoint pairs by the [Kaibel–Weltge bound, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3), also proved in the [direct induction](../../../../../cost-of-convolution/runs/convolution-dec31/tickets/cv-check-target/review.md#what-the-positive-support-determines) at `495474b10c2286363154359abe58c33057adac47`. The upper bound uses one word function per mask.

Taking a minimizing input gives the failing dictionary at $`B(n)+O(D)`$. **The marked vertices never win.** We use an unread bit to retain them as genuine vertices. They can be discarded in a redesign. In contrast with the [two-cube example](corners.md) at `c2cb493c3982eba3c0801de8e56b0a15553ae9d8`, here even unlimited translation-only augmentation fails. This extends that test to adaptive word additions, at the cost of allowing permanently losing vertices.

## A uniform gap before the dictionary is chosen

Write $`k=3r`$, $`d=\binom k2`$, and $y$ for pair inclusion probabilities. The direct price has constant and pair slots, and singles are the incident sums divided by $`r-1`$. Thus every affine function of $y$ has a linear representative in a fixed section and the target deficit has form

```math
                   G_y(x)=L_0(x)+\sum_{i=1}^d y_i L_i(x).
```

Set $`U=(r+2)^2`$, which bounds every pure target deficit. Choose $`\delta\gt0`$ so the closed entrywise radius $`4\delta`$ around $G$ contains no matrix of nonnegative rank below $R$. Such a radius exists. In any fixed-width sequence of nonnegative factorizations of converging matrices, normalize every nonzero word function to maximum one. The corresponding row coefficients are bounded by the largest matrix entry. Set unused terms to zero. Compactness then gives a factorization of the limit. This argument needs no uniform conditioning assumption. The quantitative variant below gives an explicit radius for the exponential threshold alone.

Choose $`0\lt t\lt1/4`$ with $`tU\le\delta`$. For each mask $A$ choose a different mask $`A'`$ obtained by exchanging one label. Let $`k^A`$ be the pair vector of the mixture $`(1-t)\delta_A+t\delta_{A'}`$. Each coordinate belongs to $`J=\{0,t,1-t,1\}`$, and at least one is fractional. Fix a fractional position $`j(A)`$. The vectors are distinct by thresholding at $`1/2`$ and reading the pairs of $A$. Every $`G_{k^A}`$ is within $`\delta`$ of $`G_A`$ entrywise. Fix $`0\lt\epsilon\le\min(t,\delta)`$ with $`\epsilon/\delta`$ at most the requested tolerance. These choices precede all augmentations.

## One physical body and all the losing columns

Project the old body to the fixed section as in [the model check](prefix.md#checking-the-model) at `bbfd4ed2fa631d030ac1e80fcbba52c364e445d3`. Call it $`Q_0`$. Its width $b$ still pays $`G_y+T^0_y`$ on every word and old vertex, by taking one original vertex over each projected vertex. The fixed section has zero value at an unused singleton word coordinate, called the marker. Its unit vector has zero reading at all our prices.

Choose $`N\ge1+2\max_{i,x}|L_i(x)|`$ and $`M=N+1`$. Use the functions

```math
 B(z)=\sum_{j\in J}|z-j|,\qquad
 \ell_a(z)=\sum_{j\in J}\mathrm{sign}(a-j)(z-j),\qquad a\in J,
```

where the sign at zero is zero. Then $`B(z)-\ell_a(z)\ge|z-a|`$, with equality to zero exactly at $`z=a`$. This follows term by term, keeping the term $`j=a`$.

Make a first branch at marker zero by adding $`4d`$ segments with endpoint readings $`\pm M(y_i-j)`$ for all $`i,j`$. Its support is $`M\sum_i B(y_i)`$. Make a second branch at marker one by adding $d$ convex hulls of four points each with readings $`M\ell_a(y_i)`$ and translating by the constant reading $`-\delta`$. The sums have readings indexed by $`u\in J^d`$. The marker one is applied just once to the whole second branch. Take the convex hull $P$ of both branches, and use

```math
                             Q=Q_0+P.
```

The first branch always gives the support. Every second-branch point loses by at least $`\delta`$. Products of the segment and simplex descriptions, two homogeneous branch weights, and the old lift cost $`a+O(d)`$ inequalities. Equations are free and old unbounded fibers are allowed. The marker face is exposed by a coordinate of the body. At price $`k^A`$ on this face the second-branch optimizer is unique in the added summand, since only $`u=k^A`$ gives equality in every term. Take an arbitrary old vertex maximizing at this price, denoted $`q_A^0`$. The sum $`q_A`$ of these two points is a vertex of that face, hence of $Q$, since the maximizing part in the face is a translate of an old face. The selected vertices are distinct. Indeed a vertex of a sum has unique summand points, as is seen by any strictly exposing functional, and the selected points of the second branch differ by their strict comparisons. The true loss on the whole marked column block is

```math
 S_y(x,q_A)=G_y(x)+T^0_y(q_A^0)+\delta+
       M\sum_i\big(B(y_i)-\ell_{k^A_i}(y_i)\big).                     \qquad (2)
```

In particular $`S_{k^A}(x,q_A)=G_{k^A}(x)+\delta`$.

## A single dictionary, with no factor per marked vertex

On **all other** vertices take an old vertex and a vertex of $P$ summing to the given vertex. Pay the true row by the old solution and fixed lift slacks of $P$. On each selected $`q_A`$ let the very same old factors use their **zero word** columns at $`q_A^0`$, paying precisely $`T^0_y(q_A^0)`$ with the same mixture coefficients. Extend the new lift slacks by zero on selected columns. These payments use width $`b+O(d)`$ by support duality, as in [the model check](prefix.md#checking-the-model).

The remaining functions below are zero outside selected columns. Include their common block indicator and the one function

```math
                       F_*(x,q_A)=G_{k^A}(x)+\delta+\epsilon .         \qquad (3)
```

For each coordinate $i$ group the selected vertices by $`a=k^A_i`$ and the bit $`e=1_{\{i=j(A)\}}`$. Within each such group use the functions $`N+L_i(x)`$, $`N-L_i(x)`$ and one, extended by zero on the rest. This uses at most $`24d`$ functions.

Write $`p=y_i-a`$. Pay the two slope functions with coefficients $`\max(p,0)`$ and $`\max(-p,0)`$. This supplies $`N|p|+p L_i(x)`$. Use the group constant with coefficient

```math
       M(B(y_i)-\ell_a(y_i))-N|p|-\epsilon e\,1_{\{\lambda\ {\rm pure}\}} .
```

This is nonnegative since the first difference is at least $`M|p|`$ and on pure rows at the designated position $`|p|\ge t\ge\epsilon`$. With coefficient one on (3) and zero on the block indicator, the total equals (2) plus $`\epsilon`$ on nonpure mixtures and equals (2) on every pure row. This proves the claimed relative precision since the marked columns always cost at least $`\delta`$. There is no error at any winning vertex.

**One additional joint factor.** Use $`G_{k^A}(x)`$ on the marked columns and zero elsewhere. Set (3) to coefficient zero, use the block indicator with coefficient $`\delta`$ and omit the pure deduction. This pays (2) exactly. The new function factors in the word variable through $R$ nonnegative word functions by mixture linearity, and has ordinary rank at most $`d+1`$. The lower bound below forces word width at least $R$. Separately, $R$ purely word-dependent factors for $G$ plus translation slacks of the whole lift suffice even without the starting dictionary.

## One signed vector against every added factor

After seeing all additions choose their common word functions $`W_l`$ in (1). A purely word-dependent addition uses just itself. The cone of the $`W_l`$ must miss the closed radius-$`4\delta`$ box around some row $`G_A`$. Otherwise one point from each intersection would give a matrix of nonnegative rank below $R$ in the forbidden neighborhood. Separate this compact box strictly from the closed finitely generated cone. With the separating vector $u$ normalized to $`\|u\|_1=1`$ this says

```math
             W_l^\top u\ge0\quad(\text{all }l),\qquad G_A^\top u\lt-4\delta.
```

Indeed the supremum on the box is $`G_A^\top u+4\delta`$. Hence $`G_{k^A}^\top u\lt-3\delta`$. With $`0`$ denoting the common zero word put

```math
          u'=\tfrac12\big(u+(2-\mathbf1^\top u)\delta_0\big).
```

This passes all $`W_l`$, has mass one and norm at most two. The target pairing is still below $`-3\delta/2`$. Interpolate $`u'`$ with $`\delta_0`$ to obtain $`\nu`$ of mass one and norm at most two with

```math
                     G_{k^A}^\top\nu=-\delta-\epsilon/2 .
```

Use $`z=\nu`$ at $`q_A`$ alone. Every translation-only row sees its nonnegative value at $`q_A`$. All added rows in (1) pass by nonnegativity. The old factors see their nonnegative zero-word values. The new slope rows see at least $`N-2\max_x|L_i(x)|\ge0`$ whenever present. All other rows restricted here are constants except (3), which sees $`\epsilon/2`$. Thus **one** $z$ passes the final dictionary entrywise, but by (2) its true pairing at $`k^A`$ is $`-\epsilon/2`$. This excludes every correction, with no restriction on representations of the pure rows. The signed translation loss is $`\delta\gt0`$. This failure concerns the fixed scale and makes no claim of a [centered obstruction](center.md) under unlimited dilation.

## Explicit scale and a single negative column below the exponential threshold

For the weaker width condition $`w\lt(3/2)^r`$ the radius choice can be made explicit and only **one negative word** is needed. Set

```math
   b_0=\lceil(3/2)^r\rceil,\quad \gamma=(4 b_0 U)^{-1},\quad
   C=3+b_0/\gamma,\qquad 0\lt\delta\le 1/(16C).
```

Use the same $`t,\epsilon`$ conditions. Drop zero functions and normalize each $`W_l`$ to maximum one. In the padded submatrix use the rectangle of test words where $`W_l\ge\gamma`$ and rows having no singleton hit among these words. Some disjoint pair $`(A,x)`$ is uncovered by the same rectangle count. Start with mass $`-1`$ at $x$ and $`4`$ at the zero word. For each $l$ with $`W_l(x)\ge\gamma`$ add mass $`1/\gamma`$ at a singleton-hit word where $`W_l\ge\gamma`$. For each other $l$ add mass $`\gamma`$ at a word attaining its maximum. Every test passes. The target loss at $A$ pairs to at most $`-1+b_0\gamma U=-3/4`$.

Normalize by the mass, which is between three and $C$. The norm is at most $`5/3`$. The normalized pairing is at most $`-3/(4C)`$, and moving to the two-mask anchor changes it by at most $`2\delta`$. Interpolating with the zero word now gives the same $`\nu`$ as required above, with at most $`w+1`$ positive words and exactly one negative word. One can shrink the nonexplicit radius for the threshold $R$ to satisfy this condition too. No estimate on the radius for exact $R$ is inferred from the explicit bound alone.

## Comparisons and checks

The [old pure control and disjunct additions](prefix.md#an-inexpensive-pure-control-and-a-limit-on-sparse-witnesses) at `bbfd4ed2fa631d030ac1e80fcbba52c364e445d3` keep the **whole** width below the order threshold. Here the starting width may be large. The adversary can add every translation-only test and choose the word functions adaptively. The [two-cube example](corners.md) instead makes even the witness translation barycenter optimal and caps translation additions. The [supervisor's residual test](../../reports/2027-01-01-residual.md) at `d18d2ad76ada49116deded4b2f97bf459647e19c` fixes a rule subtracting old losses at new columns. This test fixes a column dictionary, uses all mixtures, and permits arbitrary refitting and additions of the stated form. These distinctions are essential to the bounds.

[Separate.lean](Separate.lean) checks seven local statements including the tangent inequality, diagonal reserve, signed slopes, padding, interpolation and the total variation payment. Lean 4.19.0 with zero trust reports only `propext`, `Classical.choice` and `Quot.sound`. [separate.py](separate.py) checks 238,080 exact active word entries at $`r=2`$ for two error sizes, with every pure row, 15 two-mask anchors and the uniform mixture. Its one-vertex signed controls have losses $`-1/64`$ and $`-1/2000000`$. The controls test the local formulas at illustrative parameters. They do not estimate the compactness radius or test the asymptotic rectangle count. Compactness, geometry, all-size separation and costs are hand arguments. No independent or priority claim.

```sh
t=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual
python3 -B "$t/separate.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Separate.lean")
node graph/github_math.cjs "$t/separate.md"
```
