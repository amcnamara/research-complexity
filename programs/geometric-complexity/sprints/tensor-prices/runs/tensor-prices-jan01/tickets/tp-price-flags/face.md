# One face with two anchors carries the full price

**PRICE · [slack](../../../../../../OBLIGATIONS.md) · author reduction.** On the **prescribed** flags body one can discard all but a single face's open winners. On the other list keep just one incident row per bad facet *within* that face. Even the slots can be restricted to ties at one genuine mixture. The cost of one simultaneous change on these shorter lists decides polynomial affordability of the full problem **at the same size**. This does not determine which side wins.

Use [the actual coordinates and supports](wires.md#actual-coordinates) of $H$ with $p$ inequalities. Write $X$ for the convex hull of pure pair vectors, $K$ for its cone, $m$ for mass and $`P_i`$ for singleton readings. Work in pair coefficient space throughout. Write $`A_x(w)=w^\top a_x`$ for each [word loss](../../../../../objective-mixtures/MODEL.md). Use $`r\ge3`$, $`k=3r`$, $`d=\binom k2`$. Choose once:

* two anchors $`a,b`$,
* $`l=2r-2`$ data labels $D$,
* $r$ filler labels.

Let $`\mathcal T`$ consist of the zero word and the mode $01$ words selecting **both** anchors and an arbitrary subset $S$ of the data. Let $`B_{\mathcal T}`$ minimize the same joint price as $B$ with these words, retaining **every** mixture and every vertex of the chosen negative body. Repetitions of the same loss are immaterial.

## Exact smaller lists

Take a generic strictly positive mixture $u$ of all masks of the following two types.

1. One anchor and at most one datum.
2. Two anchors and no data.

Complete each mask to size $r$ using fillers. Each label has positive marginal. Genericity here excludes a finite union of proper subspaces in the span of these masks, specified below. Put $`G=H^u`$, the face exposed by $u$. The smaller price $`\lambda_G`$ is the [same cone price (1)](../tp-price-shrink/supports.md#price-at-a-prescribed-lift) as $`\lambda`$ on the original lists, with precisely these restrictions.

* Keep the open winning vertices of $H$ in $G$.
* For every relative facet of $G$ take one facet $F$ of $H$ inducing it. Keep that row if $`n_F^\top a_x\lt0`$ for some $`x\in\mathcal T`$, with outward normal $`n_F`$. Retain the actual branch gaps, without recentering.
* Use only slots with $`\Delta_i(u)=0`$. Fix the original maximizing preimages once per vertex.

All matrices and dimensions are charged simultaneously. The outer cost $p$ is still paid. With a polynomial $P$ independent of any witness, I obtain

```math
 \begin{aligned}
 \lambda_G&\le\lambda, \qquad B_{\mathcal T}\le 2p+\lambda_G,\\[0pt]
 B&\le 2p+\lambda,\qquad
 2p+\lambda\le P(n)(1+B_{\mathcal T}).                              \qquad (1)
 \end{aligned}
```

In particular this is a lower test for **every redesign** and also suffices for an upper bound. An upper bound on $B$ does not upper bound $`V(C_n)`$. The polynomial overhead is material for quantitative rates.

## The face and its genuine directions

Define the linear map $R$ to the following $`e=1+l+\binom l2`$ readings on an array $Y$:

```math
 c=m-P_a-P_b+Y_{ab},\qquad
 h_i=P_i-Y_{ia}-Y_{ib}\quad(i\in D),\qquad
 z_{ij}=Y_{ij}\quad(i,j\in D,\ i\lt j).
```

The word for $S$ reads $`c-\sum_{i\in S}h_i+\sum_{\{i,j\}\subseteq S}z_{ij}`$. Its coefficient vectors span the image of $`R^\top`$ by taking sets of size zero, one and two. These words vanish at every mask used in $u$.

**Span.** Those mask vectors span exactly $`\ker R`$ and $R$ has rank $e$. To see this take a linear form on pairs vanishing on all those masks. First ignore terms involving data. On the $`r+2`$ other labels, the masks of size $r$ are indexed by a deleted pair. The matrix of all their pair indicators is invertible. Indeed if all readings vanish, summing them first forces the total coefficient sum zero, by constant positive multiplicity. Summing over masks omitting a fixed label similarly forces the sum off that label zero. Thus every incident sum is zero and deletion of two labels leaves just their mutual coefficient, also zero.

Of these masks only deletion of both anchors was omitted from the center. Subtract a multiple of $c$ to clear the entire nondata part, since $c$ reads one on just that omitted mask. For each datum $i$, test masks using $i$, one anchor and $`r-2`$ fillers. All coefficients on pairs from $i$ to fillers must agree by swaps. The coefficients to the anchors both equal $`-(r-2)`$ times this value. These are exactly the proportions in $`h_i`$. Subtracting the corresponding multiples leaves only data pairs. This argument also gives independence in the stated order.

**Dimension.** On every vertex normal cone of $H$, each integral form of one-norm at most $`H_0`$ has a weakly consistent sign by [flags, Section 3](../tp-escape/flags.md#3-a-polynomial-lift-refining-all-the-required-signs). This applies also after the extra maxima, which refine the cones. In particular it applies to the $`\mathcal T`$ forms scaled by $`r(r-1)`$. Since $u$ is relatively interior to the normal cone of $G$, their zeros at $u$ imply vanishing throughout that cone. Thus its span lies in $`\ker R`$. Choose $u$ outside the span of every normal cone whose span does not contain $`\ker R`$. This is possible by the span calculation, positivity and finiteness, first using unnormalized weights. Consequently

```math
          \mathop{\mathrm{lin}}\nolimits(G-G)=\mathop{\mathrm{im}}\nolimits R^\top,
          \qquad \dim G=e=2r^2-3r+2 .                                \qquad (2)
```

Every relative facet comes from some ambient inequality by restriction to the affine hull. The restricted normals from any two choices differ by positive scaling as functionals on this direction space. Thus the marking is intrinsic for $`\mathcal T`$.

**Projected prices.** Translate $G$ by one of its points and use the coordinates of $`R^\top`$ in (2). The available price cone in these coordinates is exactly

```math
 R(K)=\mathrm{cone}\{(1,\mathbf1_J,\mathbf1_{\binom J2}):
                         J\subseteq D,\ |J|\le r\}
                 +\{(0,-v,w):v,w\ge0\}.                             \qquad (3)
```

Here the last indicator is on pairs lying in $J$. A mask with no anchors gives the first ray, and every such ray is realized using fillers. One or two anchors give zero constant, nonpositive singletons and nonnegative pairs. Two anchors and one datum realize the negative unit of that datum. One anchor and two data realize the positive unit of that pair.

The retained winners are exactly the vertices of $G$ winning strictly for some price in (3). One direction restricts a strict exposure of $H$. For the other, perturb $u$ toward the exposing mixture by a sufficiently small positive fraction. The strict gaps to vertices outside $G$ persist and the tie in $G$ breaks as prescribed. These winners support $G$ at **every** genuine direction by density, since (3) spans and only finitely many ties between distinct vertices must be avoided. Thus all retained vertices can be found arbitrarily close to $u$, also at full-support laws by a further sufficiently small perturbation.

## From a simultaneous change to every direction

A slot with positive gap at $u$ has zero flow at every retained vertex by the gap identity. Deleting such empty rectangles after restricting the rows and columns proves $`\lambda_G\le\lambda`$ for any original choices. Conversely given one change costing $`\lambda_G`$, pad its signed terms and nonnegative excess by zero at unselected rows. Use [the centered displacement construction](../tp-price-shrink/supports.md#price-at-a-prescribed-lift). This pays a common strictly positive decrease on the selected rows alone, leaving every other row unchanged, at width at most $`p+\lambda_G`$. These are actual terms, including every generator for the excess.

As in [facet shrink](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-facet-shrink.md#from-a-shifted-matrix-to-every-physical-column), equate the resulting shifted slack vector of a variable point to a nonnegative combination of the left factors. Impose membership in the supporting hyperplane of $G$ by an equation. The projected body $Q$ is in $G$, retains every specified winner and avoids the selected facets. For any $`x\in\mathcal T`$, translation by $`-a_x/\gamma`$ is parallel to $G$ by (2). At each unmarked relative facet it moves weakly inward and at each marked one the common shift covers it for one sufficiently large finite $`\gamma`$. Hence

```math
       \gamma q-a_x\in\gamma G\quad(q\in Q,\ x\in\mathcal T),\qquad
       h_Q(w)=h_G(w)\quad(w\in X).
```

Use $`\gamma Q`$ as negative body and the $p$ inequalities of the lift of $`\gamma G`$ for all translated columns. Fix one preimage for each, including at extra vertices. Supporting multipliers at $w$ pay exactly $`A_x(w)+\gamma(h_Q(w)-w^\top q)`$ at every column. This proves the second inequality of (1) with all ties and losers. No different body is chosen for different directions. The full-list bound $`B\le 2p+\lambda`$ follows by the same argument with $H$ and all words.

## From the small word table back to the full lists

It remains to turn a single witness of cost $`B_{\mathcal T}=a'+b'`$ into a polynomial number of copies in the original flags constraints. The following use of the [threshold list, Section 2](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-thresholds.md#2-a-fixed-polynomial-list-of-threshold-vectors) at `18c5ee4c4` retains the moving optimizer of the small word table.

Test signed grid arrays $Y$ as in [ESCAPE, Section 1](../tp-escape-residual/grid.md#1-from-any-solution-on-the-grid-to-the-binary-test). Accept zero. Otherwise require $`m\gt0`$, $`Y\ge0`$ and $`0\le P_i\le m`$. On the normalized marginals of total $r$, that threshold list gives polynomially many sets $I$ of size at most $`2r+4`$ covering, by containment, **every** set of marginal sum at most two. The same fixed list works on every input. Compute the displayed flags in that proof by exact rational comparisons, skipping a list member if any flag is fractional or if its size exceeds the cap. Its coverage proof applies to every input passing the present bounds.

For each surviving $I$, use all subsets $`J\subseteq I`$ of size $`\min(l,|I|)`$. There are polynomially many, deleting at most six positions. They cover all subsets of $I$ of size at most $l$. For the remaining subsets of $I$ test their losses directly, since each omits at most five positions. These choices and tests have polynomial Boolean size by index order and bounded deletions. We now pay **all** subsets of each $J$ at once.

Copy the labels of $J$ in order into $D$, padding with zeros. Omit both anchors. On a pure mask with $j$ copied labels choose $`r-j`$ uniform fillers. This is possible even at zero or $r$ hits. The resulting array $`Y'`$ is a linear function of the original readings for this choice of $J$. For example a copied bit $`x_i`$ paired with a filler, and two distinct fillers, have conditional expectations

```math
          x_i(r-j)/r,\qquad (r-j)(r-j-1)/(r(r-1)).
```

These are quadratic on the bits with squares reduced to singles. The formulas use mass for constants. At any genuine array $`Y'`$ is genuine, and at **any** input the loss of selecting the anchors and any copied subset equals its original mode $01$ loss. Indeed the linear identity holds on pure masks and they span pair space by [the triangle review](../tp-check-contacts/review.md#how-one-vertex-sees-a-full-triangle). The map depends only on the input and the current list, never on the subset being tested.

Clear fixed positive denominators and encode $`Y'`$ in signed bits, of polynomial length on this grid. Use the lift of the small witness's negative body $`Q_0`$ and its column vectors $`f_{xv}`$ in the constraints

```math
   q\in Q_0,\qquad t=(Y')^\top q,\qquad C\ge0,\qquad
   C^\top f_{xv}=(Y')^\top(a_x-v)+t\quad(x\in\mathcal T,\ v\in\mathrm{vert}(Q_0)).
```

Use pair coefficient space and rescale $`Y'`$ by the cleared denominator throughout if necessary. On binary inputs the score equation costs four inequalities per bit by the linked grid argument, using finite bounds on projected coordinates only. The remaining cost is $`a'+b'`$ plus equations. Genuine inputs work by homogeneity with a maximizing point. Conversely feasibility at binary input makes $t$ the true support by the zero word, then using a winning vertex forces all the selected signs. Circuit operations before this lift are implemented by the usual linear AND and complement constraints exact on binary inputs. Skipped tests use the zero array. Thus there is one polytope in the grid cube of cost at most $`\mathrm{poly}(n)(1+B_{\mathcal T})`$.

All required signs now follow. For larger marginal mass use the identity

```math
 \sum_{i\in V}F_{V\setminus\{i\}}=(|V|-2)F_V+2m-\sum_{i\in V}P_i .
```

Induction from sets of size at most two proves all mode $01$ inequalities. Other modes use just nonnegative singles and pairs. This binary separator therefore accepts every required encoding and excludes every forbidden one.

Finally impose this separator on **every initial block** in the original flow lift as in [the fixed-body comparison](../../reports/2027-01-01-patches.md#one-fixed-outer-body-from-all-initial-blocks) at `8bd9ff454`. This costs $p$ plus one copy per graph and length and polynomial linkage. All open winners survive, and on contact the last live binary prefix in a positive-weight graph excludes any marked facet. Supporting multipliers and one constant pay the full shifted matrix. By [the necessity comparison](../tp-price-shrink/supports.md#price-at-a-prescribed-lift), at most another $p$ terms suffice to obtain $`\lambda`$ on **any fixed original supports**. This proves (1).

The earlier [local scaling](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-outer-incidence/center.md) and [rare-label transfer](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-rare.md) compare optimized neighborhood tables. Here the charged object is one induced pair of lists on a prescribed lift. The fills restore the original size, and the projected genuine cone (3) identifies precisely the remaining geometry. A superpolynomial bill for this restricted cone or a polynomial change paying it is still needed. The argument is by hand and has no independent review.
