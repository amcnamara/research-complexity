# One wall, exponentially many disjoint base faces, one small set of ancestors

**UNIFORM · counterexample to adding depth charges.** Assuming the [matching circuit premise](core.md#parameters-and-sources), there are tractable integral supports in $D$ real prices for which all of the following hold. Here $D$ denotes the dimension of the control, independent of the correlation index. The graph model is the [exact signed scalar model](product.md). An abstract version just requires the base gap below.

* The minimum number of binary maxima is $`\Theta(D)`$. Fix **one** output edge $e$ before choosing any graph. There are $`2^{\Theta(D)}`$ pairwise disjoint base faces, each joining with $e$ in an exposed face. The base copies have different affine spans.
* In **every minimum graph**, for each face there is a probe with a unique winner in it. Under **every compatible fractional resolution** there is a negative label with at least $`h=\Theta(\sqrt{D/\log D})`$ distinct proper ancestors in path order. Each of these comparisons reverses strictly on the **same open wall of $e$**, possibly using different pairs of prices. All named labels survive as ties at a central price for that face. The negative probe can be taken on either side of the endpoint equality hyperplane. These probes do not require the endpoints to win.
* There is a common set of labels tied at **all** the chosen centers. At most two named labels per path are outside this set. Even allowing an unrelated choice of mask and witness at each probe, exponentially many faces repeat the **same ordered tuple** of $h$ ancestors and a negative descendant. A single minimum realization can also repeat the whole family of compatible negative-label sets.

Thus high negative influence, actual comparison reversals on a fixed wall, disjoint exposed tests and global size minimality still allow a linear total budget. The example does not assert this for the binary correlation hull. Its extra prices have nonbinary slopes.

## Arrange the moment tests to preserve an apex

Use $h,b,M,B$ from [the core construction](core.md#two-new-price-coordinates-per-step), with $h$ sufficiently large. Let $`P_0`$ be the all-matchings example there, with $`m\le h`$ coordinates, $`g(P_0)\le h`$ and $`\mathrm{xc}(P_0)\gt2(B+3)`$. In fact the argument works with any such integral base having a coordinate ranging from zero to one and polynomial coordinate bits. Write $`e_0`$ for the corresponding price direction. Every step (6) projects exactly to the previous hull.

Make one modification at each of the $h$ steps. With $p$ old coordinates, compute one additional power $`V_{p+2}`$ in (5). Use integer padding $`q_*`$ from the same construction sufficient for all readouts $`\theta\cdot T+\eta V_{p+2}`$ with $`|\theta_i|\le W`$ and $`|\eta|\le1`$, where the integer $W$ bounds the old coordinates. Use

```math
 K=1+(p+3)!\,M^{(p+2)(p+3)},\qquad q=Kq_*+V_{p+2}
```

in (6). This gives support for $`q+\theta\cdot T`$ by scaling the readout with $`\theta/K`$ and $`\eta=1/K`$. It keeps polynomial bit growth since $`\log K=O(p^2\log M+p\log(p+2))`$. The final core $P$ has $m+2h$ prices, and $`g=g(P)\le h+h(3h+3)b\le B`$. The coordinate of $`e_0`$ still ranges from zero to one. The matching base is full dimensional by the empty matching and single edges. At each step the two first bit comparisons have independent raw rows in the new coordinates. With strictly positive widths the triangular extension for each fixed vertex contains an open set, so its image in those two coordinates is full dimensional. Together with projection onto the old hull this proves full dimension by induction.

For any hull $X$ denote by $Y(X)$ the pyramid with apex $(1,0)$ and base $`\{0\}\times X`$. Its apex wins at prices $(r,v)$ with $`r\ge h_X(v)`$. For a step from $X$ to $X'$ the centers

```math
 (q(i,1),-T(i,1),i,1)\qquad (0\le i\lt M)
```

expose faces of $Y(X')$ projecting onto $Y(X)$ by retaining the apex and old coordinates. Any $p+3$ of these vectors are linearly independent. Expanding the determinant in the first column gives an integer multiple of $K$ plus, up to sign, the nonzero Vandermonde determinant for powers zero through $p+2$ on these indices. The latter has absolute value less than $K$ by the permutation expansion. This proves independence even if the original padding alone produced a dependence.

Consequently any graph on this pyramid with at most $B+2$ maxima computing a negative support on just the closed apex cone loses a layer at a suitable center. A first comparison with a nonzero linear row vanishes at at most $p+2$ indices, and $`(3h+2)(B+2)\lt M`$ eventually. An identically zero first comparison may be removed. Use the [closed-cone differentiation argument](correlation.md#recover-the-whole-base-from-one-slice), taking exposed faces of the actual global polytopes at the center and projecting. Here and below the comparison graph used for a layer loss is homogeneous.

## A path to an actually negative label

Consider **any** homogeneous graph with at most $g+2$ labels computing the support of $Y(P)$. Call a label reversing when it takes both strict signs on the open apex cone $`r\gt h_P(v)`$. Consider all terminal labels that are preceded on a path by at least $h$ distinct such reversing comparisons.

There is a price with $`r\lt h_P(v)`$ where **every** compatible resolution is negative on some terminal label. Suppose otherwise and choose one avoiding mask at every strict base price. To do the lift argument only, append a last comparison of the output against $r$. This preserves the scalar at all prices. Select the new apex slot at every other price including equality, so all earlier influences there are zero. At strict base prices all old influences are unchanged. The extra gate has influence one. This proof device costs two more inequalities and earns no path credit.

Apply [ancestor padding (8)](correlation.md#pad-only-ancestors-of-realized-negative-labels) to this selection. The resulting positive lift has at most $2(g+3)$ inequalities. The negative support is computed by the old ancestors including the negative labels themselves. Replace all nonreversing comparisons there by their fixed slots on the closed apex cone. The remaining graph has depth at most $h$. Otherwise its first $h+1$ labels on a path give $h$ reversing proper ancestors of a label in the padded set. That label is negative somewhere or reaches one that is, contradicting the selection.

Use the $h$ moment steps on this cone. At the end the negative support is linear on the closed apex cone of $`Y(P_0)`$. The [terminal slice](correlation.md#recover-the-whole-base-from-one-slice) gives an ordinary lift of $`P_0`$ with at most $2(g+3)$ inequalities, impossible. This proves the assertion. The set where a compatible mask avoids negativity on all the indicated terminal labels is closed by compactness. Thus choose a strict base test with a unique winning vertex and, if desired, locally constant comparison record. The additional apex comparison is no longer present. The proof concerns structural paths to a negative label, with no claim that each ancestor contributes a nonzero path product at that probe.

## Couple many prices to the same matching coordinate

Take $r=B$ extra prices $`y_i`$, with $`c_i=2^{i-1}`$, and two endpoint prices $a,b'$. Define

```math
 L(y)=\sum_i (y_i)_+,\qquad T_0(y)=\sum_i c_i(y_i)_+,\qquad
 F(x,y)=L(y)+h_P(x+e_0 T_0(y)),\qquad
 J(x,y,a,b')=\max(a,b',F(x,y)). \qquad (10)
```

This uses $D=m+2h+r+2$ prices and at most $g+r+2$ physical binary maxima. All $`c_i`$ have at most $r$ bits. The base hull of $F$ is

```math
 \{(\theta,w):\theta\in P,\quad 0\le w_i\le 1+c_i\theta\cdot e_0\}.
```

For fixed $`\theta`$ the widths are strictly positive. Direct maximization gives (10) and all ties, including free choices of $`w_i`$ at zero prices. The full hull adds the segment between the two endpoint units by convex hull in the two new coordinates. This segment is the edge $e$. Its open wall is $`a=b'\gt F(x,y)`$.

For each $`A\subseteq[r]`$, take $y$ with positive set $A$ and all other entries negative. Write $`L_A,T_A`$ for the corresponding linear forms on this orthant. The price

```math
 u_A(y)=(-e_0 T_A(y),y,L_A(y),L_A(y))
```

exposes both endpoints and the entire copy of $P$ given by $`w_i=1_{\{i\in A\}}(1+c_i\theta\cdot e_0)`$. The latter is a face by lowering the endpoint prices. Distinct copies are disjoint by positive widths and have different affine spans since the width varies. All centers are on the boundary of the same open wall. In directions $(v,0,s,t)$ the derivative is $`\max(s,t,h_P(v))`$.

## Exact minimality and common physical labels

First the minimum count for $`\max(s,t,h_P(v))`$ is $g+2$. At $v=0$ and generic $`s,t\lt0`$ the tied labels compute $`h_P`$ by directional restriction. At least two are strict. Indeed on $v=0$ the raw comparison rows span both price coordinates since $`\max(s,t,0)`$ has positive width on every nonzero line. On an open cell, each identically tied row is spanned by earlier strict rows after projecting to this input plane. Thus at least two strict rows are required. Conversely two comparisons suffice beyond a graph for $P$.

Now take a minimum graph for $J$. It is homogeneous after collection by [the origin test](product.md#physical-labels-signs-and-deletion). In each orthant take a generic $y$ so that on the center sheet every comparison is locally strict or locally identically tied. At least $g+2$ maxima tie by the preceding derivative. There must also be at least $r$ strict labels. To see this, let $`u_A`$ denote the same **linear** map on all $y$. The width of $J$ along $`u_A(y)`$ for any nonzero $y$ is positive. Holding any one $`\theta`$ fixed in the hull and varying its independent $`w_i`$ gives width at least $`\sum_i |y_i|`$. The raw comparison rows restricted along $`u_A`$ must therefore span $r$ dimensions. As above, every tied row belongs to the span of earlier strict rows by local vanishing. This proves the lower bound and equality $g+r+2$.

Consequently the $r$ strict labels are precisely the rows increasing the prefix span on this sheet. Write an original raw comparison row as $`(v_i,w_i,\alpha_i,\beta_i)`$ on $(x,y,a,b')$. Its restriction is

```math
 w_i-(v_i e_0)T_A+(\alpha_i+\beta_i)L_A.
```

A row increasing the span here must increase the prefix span of the rows $`(w_i,v_i e_0,\alpha_i+\beta_i)`$ **before** this last linear substitution. The latter pivots are fixed, numbering at most $r+2$. All nonpivots tie at every chosen center. Hence among the $g+2$ tied labels per center at most two are outside the common tied set. No assumption of a block form for the graph is being made.

## Transfer the witnesses, including both sides of the wall

Differentiate at each center in directions $(v,0,s,s)$. This gives one homogeneous graph with at most $g+2$ maxima for $Y(P)$, retaining original labels. The path assertion gives a strict base probe. Lift it back by a small positive step. It has a unique winner in the specified base face. Every compatible mask gives a negative label preceded by $h$ reversing proper ancestors, because the [restriction rule](core.md#a-restriction-rule-for-all-compatible-fractions) preserves the downstream coefficients on retained gates. Each of those ancestors reverses at two lifted open wall prices as close to the center as desired. If strict endpoint winners are wanted at the reversal tests, perturb the two endpoint prices to opposite sides. The strict comparisons persist. These tests can use arbitrary fractions on remaining ties.

At the negative probe itself, moving slightly to **either** side of $a=b'$ preserves its unique base winner and all the strict comparisons. Every compatible mask after this change is still compatible at the original probe. Consequently the same set of eligible terminals suffices on both sides. The $h$ named ancestors and the terminal are original labels tied at that center. Any additional maxima on the original path between named labels earn no extra credit. The middle third of these named ancestors simultaneously have height and remaining distance to the negative label of order at least $h$.

For **any** choice of one compatible resolution and any such witness per face, there are at most $`(g+r+2)^{h+1}=2^{o(D)}`$ ordered tuples. The number of faces is $`2^r=2^{\Theta(D)}`$. Pigeonholing gives the claimed exponential repetition, including the same terminal and hence its full structural ancestor set. This holds after arbitrary redesign at minimum size, even if the selectors know the graph. The subfamily and tuple may depend on the choices.

For an explicit shared choice of the graph, use (10) with any minimum graph for $P$, first comparing the two endpoints and then comparing their winner to $F$. Minima exist since the possible finite counts are integers. In the directional graph above the $y$ gates are strict and the remaining graph is the same for every $A$. Take the same strict base probe direction in every copy. All $y$ gates have nonnegative influences at these probes. Indeed as post-hinge coefficients they are $`1+c_i\gamma`$ where $`\gamma`$ is the formal input coefficient at $`e_0`$ of the core. At a unique winner, arbitrary formal tie fractions require care. On an open cell with all comparisons strict or identically tied, every compatible formal input gradient agrees with the true gradient, since the two local slot functions at each persistent tie agree with their derivatives. Choose such a cell in the open bad set. Then $`\gamma\in[0,1]`$. The endpoint comparison has zero influence. Thus even the entire family of negative sets is identical over the faces. For each fixed compatible core mask the same path can be used throughout.

No global branch replacement or affine simplification saves a gate in these minimum graphs. For bounded absolute error on all real prices, taking homogeneous limits gives the same minimum count. The path and sign tests then hold along sufficiently distant rays by sign inclusion, with the center ties asserted in the homogeneous limit. The exact version gives actual ties at the centers.

## What fails

At unit capacity per physical gate, total assigned path weight times length is at most $g+r+2$ in this family. Exponentially many mandatory high negative probes do not change that upper bound. The [ordered-prefix reuse control](../path-overlap/chain.md) covers disjoint tests in a chosen graph. The [running maximum control](../surviving-jumps/chain.md) forces a common path with visible jumps at every minimum. Here the negative sign is compulsory even under fractional resolutions and global redesign, and the fixed-wall reversals are actual strict comparisons. This example imposes neither the full correlation incidence between **different** walls nor a requirement that the negative probe itself switch a visible wall. It rules out a charge based on the stated data alone.
