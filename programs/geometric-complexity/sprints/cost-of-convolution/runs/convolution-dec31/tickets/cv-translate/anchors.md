# Transferring local extension bounds to the rows used at facet exits

**Author candidate for [transfer](../../../../../../OBLIGATIONS.md).** For each fixed $`p\ge1`$ and all sufficiently large $n$, assume one exact identity $`R=C_n+Q`$ of nonempty polytopes for all signed real objectives. Take any real affine lifts $`U(A)=R`$ and $`W(B)=Q`$ with $`b\le n^p`$ and $a$ inequalities respectively. Both count. Equations are free. The fibers may be unbounded. Keep all ties. Let $K$ consist of $k$ original marked inequalities of $B$. The other inequalities may **still be used for feasibility**.

Consider every feasible sublist $`I\subseteq K`$, its tight face $`B_I`$, and its domain $`T_I=R+(-W(B_I))`$. Suppose any function of their membership bits distinguishes $`C_n`$ from points just outside each facet. This holds in particular for an exact intersection or the indicator condition on these bits. Then

```math
 k=\Omega_p\!\left(\frac{n^2}{\log\log n}\right).
 \qquad (11)
```

A fixed subfamily of facets, independent of the chosen pair, already suffices for this conclusion. All marked rows together always detect the exits, by [(2)–(3)](exits.md). The same conclusion applies to any fresh correct pair meeting the budgets after common addition and full redesign. It requires no matching of physical indices across presentations.

This improves the [weighted bound](weighted.md) on **sufficient subsets**. Under a separate preprint input below the denominator drops out. Neither version improves the [total floor](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) of order $`D\log D`$, $`D=n(n+1)/2`$. Pairwise inclusions of domains alone cancel $R$ by [(1)](exits.md). Here we use which sublists disappear together as the parameter crosses a facet.

## A finite statement

Let $H$ be any simple graph on $`r\ge1`$ vertices. Write $P$ for the convex hull of its independent-set columns $`\mathbf1_S`$. Use $`g,t\ge1`$ with $`gr+t+2\le n`$. Take the nonnegative rank $`\rho`$ of the slack table $M$ on all columns of $P$ and all facets **missing zero**, normalized to right side one. Set $`e=r^2`$. We have

```math
 \rho\ge\mathrm{xc}(P)-r,\qquad
 2^k\ge|\mathcal L|\ge
 \left(\frac{\rho}{2eb}\right)^{gt}.
 \qquad (12)
```

Here $`\mathcal L`$ is **any family** of feasible sublists of $K$ with at least one disappearance at every tested exit. Any list of points in $Q$ meeting all the corresponding supporting faces also satisfies the last lower bound on its size. No upper bound on $a$ is needed. These assertions use no approximation and no procedure for finding facet normals, computing ranks or selecting optimizers.

### Local table

The zero and unit columns witness full dimension. A supporting inequality through zero has nonpositive normal by the unit columns. For a facet it has exactly one nonzero entry, since every coordinate with negative coefficient must vanish on the face. Thus the omitted facets are the $r$ nonnegativities. Restoring them adds at most $r$ to the nonnegative rank. The usual slack bound gives the first inequality in (12). Indeed in a nonnegative factorization of the full slack table, the cone of the left columns contains every vertex slack, hence every feasible slack by convexity. Conversely every slack in that cone satisfies the original facet inequalities. Equating the slack vector to a nonnegative combination therefore witnesses the row bound, with free equations. This uses only the direction $`\mathrm{rank}_+\ge\mathrm{xc}`$ of the slack theorem.

A facet missing zero contains $r$ affinely independent columns, which determine it. Thus there are at most $`2^{r^2}`$ rows. There is at least one, since $P$ is bounded. Write $`K_+(U)`$ for the nonnegative rank on rows $U$ and all columns. It is monotone under inclusion and subadditive under union by stacking factorizations, with $`K_+(\varnothing)=0`$.

Use the [published row selection argument](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/rows.md) at `9a550da6335079bf0dbbb65a1c3cb521de8a31de` with exponent $e$ in place of $r$. There exists a nonempty family $`\mathcal H`$ with greatest ratio $`K_+(U)^e/|U|`$ among the finitely many choices. Comparison with all rows gives $`h=K_+(\mathcal H)\ge\rho/2`$. For $`\mathcal A\subseteq\mathcal H`$ of nonnegative rank at most $b$, put $`y=K_+(\mathcal H\setminus\mathcal A)/h`$. Then

```math
 \frac{|\mathcal A|}{|\mathcal H|}
 \le 1-y^e\le e(1-y)\le eb/h\le 2eb/\rho .
 \qquad (13)
```

The first inequality is the ratio comparison with the complement, also true when it is empty. The second uses $`0\le y\le1`$. The third is subadditivity. All alphabets below are finite.

## Making the local rows visible at facets

The [previous product argument](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/result.md) at `687c8888fafc072271af60348074fa2f1ef92d82` uses a projection of a conflict face and arbitrary valid rows. An optimizer of such a price need not certify the disappearance of a domain. A facet of a projection can have a preimage of higher codimension. We keep **all** coordinates on a modified face, use normalized facets as rows and add two bits to couple their scales.

Use $g$ blocks $`x_i`$ of $r$ payload bits, $t$ selector bits $`y_j`$, and two additional bits $`z,u`$, called anchors. On a single exposed face $F$ of $`C_n`$, impose the following restrictions on its binary columns.

* Each block supports an independent set of $H$. At most one block is nonempty.
* At most one selector is present.
* Each anchor conflicts with every payload bit. Both may coexist and both are compatible with each selector.
* All unused bits are zero.

Indeed a coefficient of $`-1`$ for each forbidden pair product and unused single bit, zero elsewhere, exposes exactly these columns at value zero. On this face the remaining singles and all allowed pair products are linearly independent as functions together with the constant, by the empty word, singletons and allowed doubletons.

Choose an array $`c=(c_{ij})`$ of normalized facet normals from $`\mathcal H`$, independently across slots. The following is an affine slack on $F$, written on binary columns.

```math
 f_c=zu+\sum_{j=1}^t y_j
 \left(1-z-u-\sum_{i=1}^g c_{ij}\cdot x_i\right).
 \qquad (14)
```

It is nonnegative. Without a selector the value is $`zu`$. With one selector and no payload the value is $`(1-z)(1-u)`$. With a selector and nonempty payload it is one of the local slacks. The selector alone has value one.

**Facet check on the whole face.** Let an affine form vanish on all ties of (14). Without a selector the empty word, singletons and all allowed doubletons except the pair of anchors are tight. This leaves only terms of the form

```math
 \alpha zu+\sum_j y_j\left(a_j+d_j z+e_j u+\sum_i w_{ij}\cdot x_i\right).
```

With selector $j$ and no payload, the three nonzero anchor states are tight. Thus

```math
 a_j+d_j=a_j+e_j=\alpha+a_j+d_j+e_j=0,
 \qquad a_j=\alpha,\quad d_j=e_j=-\alpha .
```

Fix a slot $`(i,j)`$ and take a tight column of its local facet. Use this payload in block $i$, selector $j$ and no anchors. Then $`w_{ij}\cdot\mathbf1_S=-\alpha`$ for all such columns. They linearly span $`\mathbb R^r`$ since they affinely span the hyperplane $`c_{ij}\cdot x=1`$ missing zero. Hence $`w_{ij}=-\alpha c_{ij}`$. The space of vanishing forms has dimension one, proving facetness. The coefficient of $`zu`$ in (14) fixes the normalization, so different arrays give distinct facets.

**Passage to the ambient polytope.** Every facet of a face is cut out on that face by some ambient facet. Indeed a face is the intersection of its containing facets with the polytope. Among the facets containing our proper subface of $F$, one must miss part of $F$. Its intersection with $F$ then equals the chosen subface by maximality. Its slack restricted to $F$ is a strictly positive multiple of (14), by the vanishing-space calculation and nonnegativity. Fix one such ambient facet per array and call its outward normal $`v_c`$. No one ambient facet can serve two arrays. This is an existence argument with **no** assertion about a uniform margin, sizes of lifting coefficients or an effective lifting rule.

## How many arrays can meet at one negative point?

Fix $`q\in Q`$. Keep all arrays $c$ with $`q\in F_Q(v_c)`$. For one slot $`(i,j)`$ let $`\mathcal A`$ be the projection of this family onto that slot. Choose one retained array per row $`w\in\mathcal A`$ realizing $`c_{ij}=w`$. For each independent set $S$, take the ambient column $`p_S`$ with payload $S$ in block $i$, selector $j$, no other bits set. Use $`S=\varnothing`$ too. These columns lie in $F$. For every chosen array,

```math
 h_R(v_c)-v_c\cdot(p_S+q)
 =h_{C_n}(v_c)-v_c\cdot p_S
 =\lambda_c(1-w\cdot\mathbf1_S),\qquad \lambda_c\gt0.
 \qquad (15)
```

Each $`p_S+q`$ belongs to $R$. Fix one positive preimage per column for this slot, the same across all selected rows. On $A$ the pullback of every displayed support slack is a nonnegative combination of the $b$ inequality slacks modulo equations. This is affine Farkas with zero constant remainder, since the value zero is attained in the preimage of a nonempty supporting face. The argument needs neither boundedness of $A$ nor a lift vertex. Evaluating the combinations on the fixed preimages and dividing each row by its positive $`\lambda_c`$ gives a nonnegative factorization of $M$ on $`\mathcal A`$ with width at most $b$.

Consequently each slot projection has at most $`(2eb/\rho)|\mathcal H|`$ values by (13). The full family for $q$ is contained in the product of its projections, even if the slots are completely correlated. Its fraction of all arrays is at most $`(2eb/\rho)^{gt}`$. Cover all arrays by points to obtain (12). For a distinguishing label $I$, [the facet exit identity (3)](exits.md) says **every** point of $`W(B_I)`$ wins **every** array whose exit loses that label. Thus one point per label suffices. This last step is why the passage to ambient facets matters.

### Sizes and external inputs

1. **Established lower bound.** [Göös, Jain and Watson, arXiv:1604.07062v1, Theorem 1](https://arxiv.org/pdf/1604.07062v1#page=3) give ordinary extension complexity exponential in order divided by log order. Specifically, for every large $s$ one may take $`r=O(s\log(2s))`$ and $`\mathrm{xc}(P)\ge 2^{\delta s}`$ for an absolute $`\delta\gt0`$. To ensure sizes, [Theorem 3](https://arxiv.org/pdf/1604.07062v1#page=8) uses $`2s+1`$ terminals with edge-disjoint paths for every partial pairing, a bounded degree graph with odd labeling here, and constant alphabet. The [published size check](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/rows.md#published-input-and-choice-of-sizes) uses a power-of-two permutation network with paired outputs, bounded degree and $`O(s\log(2s))`$ edges. Any pairing embeds by matching its terminal pairs to distinct output pairs. Alternating colors on the even cycles between the two banks of paired switches proves the permutation property recursively. [Sections 4.3–4.4](https://arxiv.org/pdf/1604.07062v1#page=10) give linear growth in edge count and lose at most a logarithmic term in the exponent. Only ordinary extension complexity of the graph polytope enters (12). The proof needs no common level of hard binary objectives.
2. **Size calculation.** Use binary logs. Take $`s=\lceil C_p\log n\rceil`$ with $`\delta C_p\gt2(p+1)`$. Then $`\rho\ge2^{\delta s}-r`$ and $`\log(2r^2b)\le p\log n+O(\log\log n)`$. Hence $`\log(\rho/(2eb))=\Omega(s)`$. Take $`t=\lfloor(n-2)/2\rfloor`$ and $`g=\lfloor(n-2-t)/r\rfloor`$. We have $`gt=\Omega(n^2/r)`$ and $`s/r=\Omega(1/\log\log n)`$. This proves (11), for every sufficiently large $n$.
3. **Separate conditional sharpening.** [Pelleriti and Pokutta, v1, Theorem B.1, p. 38](https://arxiv.org/pdf/2612.35578v1#page=38), called S1 in [the prior survey](../../../../../../SECOND-LOOK.md) at `a5aaee55e9f1cfc20e8d7f804727ce1673a881d6`, with factor **one**, implies $`\mathrm{xc}(P)\ge 2^{\delta' r}`$ at every sufficiently large order $r$ for suitable graphs and an absolute $`\delta'\gt0`$. Indeed an exact lift supplies their common feasible representative for each independent set and every required binary reading by composing with the output map. Free equations may be eliminated in the affine hull. In (12) use $`r=\lfloor(n-2)/2\rfloor`$, $`g=1`$, $`t=n-2-r`$. For polynomial $b$ the log list bound and the bound on $k$ become $`\Omega(n^2)`$. This uses a December 2026 preprint as an external premise. I checked (B.1) and its implication here, without verifying the proof or the authors' formalization.

## Consequences and limits

Put $`L=gt\log_2(\rho/(2eb))`$ in the positive regime of (12).

* A deletion-minimal distinguishing family of labels has at least $`2^L`$ members. Each has a private exit. As in [the joint inclusion test](limits.md), intersections of its subfamilies realize the entire reversed Boolean lattice, with at least $`2^{2^L}`$ different sets.
* Extend labels to maximal feasible lists in $K$, preserving disappearance, and remove repetitions. By (12) there are still at least $`2^L`$ lists. By the [trace and release arguments](exits.md), some $`d\ge L/\log_2(k+1)`$ physical rows have independent restricted normals and realize every tight and slack pattern among those faces. Thus for polynomial $k$ there are $`\Omega(n^2/(\log n\log\log n))`$ such rows in the established regime. Also some tested exit requires at least this many rows even in its shortest feasible disappearing sublist, since otherwise the number of possible lists is too small. The single-deletion witnesses apply to any minimal such list.
* Counting one label per ambient facet can charge at most $`O(D\log D)`$ rows via the log of the number of labels. Indeed the sum of $D$ affinely independent binary columns of a facet lies, after division by $D$, in its relative interior. Distinct facets therefore have different such sums in $`\{0,\ldots,D\}^D`$. Compare [the binary hull audit](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79`. To beat this scale one must price the constraints on joint reuse beyond the bare number of labels. The [controls](limits.md) refute a general charge per private exit. They make no claim to match (14) on the target.
* The [earlier negative-face result](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/result.md) already gives these orders for log point counts with other objectives. The proposed increment is their enforcement by facet exits, hence by any sufficient set of actual row indices, using only an ordinary local extension lower bound. No claim of external priority or independent review is made.

## Checks

[Anchors.lean](Anchors.lean) checks `clear` on the no-selector ties, `rigid` on the three anchor ties and local spanning hypothesis, and `restrict` on common columns with a positive row scale and a supplied factorization. Use `python3 -B replay.py` with the [pinned setup](exits.md). The three added axiom reports use only `propext`, `Classical.choice` and `Quot.sound` at `--trust=0`. The local span input, existence of ambient facet extensions, rank arguments including Farkas, product estimate, asymptotics and physical interpretation remain hand arguments or external inputs. The earlier [sparsity](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/Rows.lean) and [product](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/Menus.lean) lemmas cover analogous numerical steps.

[Integer rank controls](anchors.py) use two specified local tables, an edge plus an isolated vertex with its two nonzero-right-side facets, and a five-cycle with one edge and the half-sum facet. Run `python3 -B anchors.py`. The first table uses two blocks and two selectors, the second one block and three selectors. With two anchors all 16 and 8 arrays respectively have distinct tight sets of codimension one, in augmented column ranks 32 and 38. Deleting either one or both anchors from (14) gives codimension two in the first table and three in the second. Indeed in this variant the scale of each selector can then vary separately. This falsifies only that deletion, without claiming that two extra bits are necessary for every facet argument. No optimization, empirical rank estimate for a large graph or computation of nonnegative rank is used.
