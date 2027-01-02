# Missing entries and copies with exact ties

**REFLECT · [slack](../../../../../../OBLIGATIONS.md) · candidate.** For the two shifted squares in [the window test](window.md), allow one common list of $u$ nonnegative products to have arbitrary errors on as many as

```math
 2^{2L-L^{7/9+\delta}}\qquad (0\lt\delta\lt 2/9)                   \qquad (11)
```

individual comparisons at every large size. Elsewhere allow absolute error $`\epsilon/(2(u+3))`$ against the shifted target with a single $`\epsilon\gt0`$ per size. The growth questions for polynomial and quasipolynomial width are **unchanged**. This applies even if the exceptional set is chosen after the products and the shift. Here $L$ is the packed length, with entries counted on distinct decoded arrays, or the raw length, with entries counted on physical names. Neither convention charges unused bit patterns as comparisons.

The embeddings in this note put the entire small signed test in **any** prescribed band of the available field width. The selected large word losses themselves reproduce the old losses up to scale, including every tie. The conclusion needs no hypothesis on any rival factorization beyond the specified entries. The argument gives no absolute bound for the full price.

## From entries to copies

Suppose we have $K$ copies with mutually disjoint row lists and mutually disjoint column lists. Mark an undirected edge between two copies if any crossing entry in either direction has absolute error above tolerance. Omitted entries can simply be charged as errors, completing any absent factors by zero. With $S$ exceptional entries there are at most $S$ edges. A random order retains a vertex when it precedes all its neighbors. This independent set has expected size the sum over vertices of one divided by one plus the degree, at least $`K^2/(K+2S)`$ by Cauchy–Schwarz.

Consequently if

```math
 (u+3)(K+2S)\lt K^2,                                             \qquad (12)
```

there is an independent set large enough for [the missing strip argument](window.md#a-missing-strip-forced-by-the-other-copies). No internal entry counts against this argument. On one copy it returns exact width $`v\le3u+6`$ at half the positive shift. With exact crossing entries it gives $`v\le u`$ at the original shift. When only the actual errors are counted and the rest are exact, the simpler sufficient condition $`(u+3)S\lt K^2`$ follows by choosing a bad entry inside every copy if possible. These distinct rows and columns give a nonzero diagonal in a residual of rank at most $`u+3`$, so [the triangular support estimate](context.md#rank-zeros-and-a-random-set-of-eligible-contexts) applies.

## Background masks that leave the tested losses unchanged

Keep the signed padding in [the window proof](window.md#making-the-tagged-copies-on-signed-inputs) for $`R\ge3r`$. Let $A$ be its integral dilation. The old and large edge counts are $`d,D`$, the field widths are $`w,W`$, and the active padded width is $`w_*`$. Protect the $`3r`$ old labels and the two prescribed pads used for the word tests. Put $`a=3r+2`$. Choose two pins outside all old labels and pads. The remaining $`s=3R-a-2`$ labels are called neutral, including all unprotected pads. Use the following background masks of size $R$.

* With one pin, use at most one protected label.
* With both pins, use no protected label.

Select **both** pins, the prescribed $`1+s_0-v_0`$ pads for controls $`s_0,v_0`$, and the selected old labels in each large test. Every background mask hits once or twice, contributing zero identically. The old pairs are unchanged. All backgrounds are genuine, so the argument for negative entries, all four word readings and survival of every safe input still applies. This holds for every nonnegative sum of the backgrounds.

To reflect cone membership, let $j$ count old hits of a large mask and let $b$ count its pins. Consider the following reading,

```math
 j^2+((2r-1)b-2r)j+r^2 g(b)
 =
 \begin{cases}
 (j-r)^2 & b=0,\\[0pt]
 j(j-1) & b=1,\\[0pt]
 j(j+2r-2) & b=2 .
 \end{cases}
```

As a polynomial of degree two in label indicators it is linear on pair arrays via mass and singleton totals. It is nonnegative on every mask. It vanishes on the entire padded signed subspace by the old span argument and on every allowed background. Thus a genuine representation of an image can use only masks projecting to old cliques or to zero on old pairs. This recovers the old cone exactly. The gap is preserved.

## Independent backgrounds

These masks span dimension

```math
 h=D-1-a-\binom a2 .                                             \qquad (13)
```

Indeed take a linear functional vanishing on all the masks, with edge coefficients $`c_{ij}`$. With a fixed pin $p$ and $`R-1`$ neutral labels, the neutral edge weights

```math
 c_{ij}+(c_{ip}+c_{jp})/(R-2)
```

sum to zero on every such subset. Here $`s\ge R+2`$. The two-swap argument of [the window proof](window.md#making-the-tagged-copies-on-signed-inputs) forces these weights to vanish. Thus $`c_{ij}=u_i+u_j`$ on neutral pairs, with $`c_{ip}=-(R-2)u_i`$ for **either** pin. The $`u_i`$ are unique since pairwise sums on at least three labels determine the summands.

For two pins and $`R-2`$ neutral labels $T$, the equation becomes

```math
 (1-R)\sum_{i\in T} u_i+c_{pq}=0
```

with $q$ the second pin. Swapping one neutral makes all $`u_i`$ equal and then fixes $`c_{pq}`$. This leaves one free scalar. With a protected label $z$, one pin and $`R-2`$ neutrals all contributions already determined are independent of the neutral choice and of the pin. Swaps therefore make $`c_{zi}`$ constant on neutral $i$, and this one value determines both pin coefficients at $z$. Edges between protected labels are unrestricted. Conversely every choice of these scalars extends by the indicated equations, since they cover all mask types. Subtract the nullity to get (13).

## Placing the digits

Take $h$ independent masks. Choose any low and high band lengths $`l_0,l_1\ge0`$ with $`l_0+l_1=W-w_*`$. Put the two padded unsigned fields of the old test in the middle band, scaling the old signed image by $`2^{l_0}`$. In each outer band of length $l$ use independent integer coefficients on the $h$ masks in the range

```math
 0\le z\lt 2^{(l-c)_+},\qquad c=\lceil\log_2(2D)\rceil,
 \qquad x_+=\max(x,0).
```

Put their sum of weighted edge vectors in the positive field there. Each digit value is below $`2^{l-1}`$ for nonempty bands, since there are fewer than $D$ masks. Add the same arbitrary integer below $`2^{(l-1)_+}`$ to **both** fields on each edge in this band. Empty bands contribute zero. There are no carries across bands. The background in the signed array is a sum of the specified masks with nonnegative coefficients.

For raw inputs the bands identify each copy uniquely, since the common cancellations are read from the negative side, and independence distinguishes the coefficients. All old names survive by the injective padding. For packed locations keep the cancellations zero and use one representative per old array. The low band is determined by reduction modulo $`2^{l_0}`$. After subtracting it and dividing by $`2^{l_0}`$, the middle signed value has absolute value strictly below $`2^{w_*-1}`$ by the [width bound](window.md#price-of-the-return). Thus its residue modulo $`2^{w_*}`$ determines it as well, even if negative. The high background is then uniquely determined. This proves disjointness with the counts

```math
 \begin{aligned}
 \log_2 K_{\rm packed}&=h\sum_{i=0}^1(l_i-c)_+,\\[0pt]
 \log_2 K_{\rm raw}&=\log_2 K_{\rm packed}+D\sum_{i=0}^1(l_i-1)_+ .
 \end{aligned}
```

The packed pullback uses the representative factors at all old names of their array. If separate errors are counted on all raw names for a packed table, one may also use the raw copies and the raw length for that error count. The argument then works directly on names.

In the packed test the decoded background is a common translation, and the middle reading remains affine on old bits. In the physical test only fixed wires and their positions have changed outside the middle band. Consequently [the same return](window.md#price-of-the-return) costs at most $`v+4N_r`$ inequalities for packing and $`v+6N_R+O(N_r)`$ for the physical fold. No rounding or uniform generation of the products is used.

## Growth and the boundary of this argument

From the registered widths $`w=\Theta(r^7)`$ and $`W=\Theta(R^7)`$, in either convention $`L=\Theta(R^9)`$ and

```math
 \log_2 K \ge L-O(r^2R^7+R^2\log R).
```

Indeed $`D-h=O(r^2)`$, the active band uses $`O(Dw_*)`$ digits and the headroom for sums costs $`O(D\log D)`$. Choose a fixed integer $m$ with $`2/m\lt9\delta`$ and take $`R=r^m`$ for every sufficiently large $r$. The deficit is $`o(L^{7/9+\delta})`$. For the allowance (11), condition (12) follows for any polynomial or quasipolynomial $u$. The reindexing preserves either growth regime. Conversely a full list passes all these tests exactly at its own shift. This proves the assertion with all constants in the exponent independent of the proposed products. It applies also to exceptional fractions at most $`2^{-L^{7/9+\delta}}`$ among promised comparisons since their count is at most $`2^{2L}`$.

There is a limitation if copies must retain the actual mode $`01`$ ties and the proof needs all incoming and outgoing comparisons among the selected copies. Remove every comparison whose required row ties **any** such large cut. This costs at most $`2^{2L-W+3R}`$ entries. For a fixed subset the homogeneous reading is nonzero as a linear form. A mask can hit at least three if the subset has three labels, or avoid it if it has fewer. Fix all digits except an unsigned field with nonzero coefficient, or its translated block for packing. At most one value makes the reading zero. Union over the subsets. Every copy of the type just proved now lacks the outgoing comparisons at its old zero row. This explains the power $`7/9`$ in the exact-tie method. It does not provide a cheap width after these omissions.

## Evidence

The [strip proof and references](window.md#attribution-and-checks) supply the entry correction and padding. The triangular support bound is treated with [its sources](context.md#sources-and-verification). The two-pin face, dimension count, disjoint packing and exponent are deductions here. No priority or independent verdict.

[Copies.lean](Copies.lean) checks the exposing functional and its vanishing alternatives, the neutral scalar comparison and the last inequality for the independent set. At trust zero the four declarations report only `propext`, `Classical.choice` and `Quot.sound` on Lean 4.19.0. [copies.py](copies.py) uses [window.py](window.py) and certifies 284 independent masks in 351 dimensions by a nonzero minor modulo 101. It checks 436,224 designated ties, 1,248 signed word readings with varying band placement and all 1,024 conflict graphs on five tags. These finite checks use $`r=3,R=9`$ and shortened fields. The dimension proof, estimates, rank implications and preservation for all sizes are by hand.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect-suffix
python3 -B "$d/copies.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Copies.lean")
```
