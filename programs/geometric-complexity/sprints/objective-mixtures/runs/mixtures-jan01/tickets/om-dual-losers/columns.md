# The exact extreme columns of the fixed table

DUAL · [slack](../../../../../../OBLIGATIONS.md) · [Direct mixtures](../../../../MODEL.md) with $`r=\lfloor n/12\rfloor\ge3`$ and the supplied reversed-slot SWITCH body $H$. Assume the homogeneous zero-function intermediate premise in [the sign calculation](payment.md#2-one-orientation-per-word-on-each-normal-cone) at `a6465cc9e4db66a32aa18ebc4c62b15cc588ec23`. The [prior price and transfer checks](payment.md#1-price-and-controls) apply unchanged.

**Improvement.** At every fixed positive dilation, exactly one **actual word column per vertex**, up to identical word copies, gives the same convex column hull and hence the same nonnegative rank as the whole table. No added lift cost or dilation change is needed. Every vertex contributes, including every strict loser. When dilation is free one can first restrict the word list to zero and a list defining facets of the actual mixture cone, again with no width cost. The unshifted word part of the selected boundary-only columns already has the full nonnegative rank of $G$. The combined width remains open.

## 1. Exact equality before any change of scale

Let $X$ be the full word list or a sublist containing zero. Use $`b_x=L a_x`$, $`L=r(r-1)`$, $`G_\lambda(x)=w^\top a_x`$ and $`T_z=h_H(w)-w^\top z`$ as in the first note. Write $`S_\gamma^X`$ for the restriction to words in $X$ paired with every vertex at scale $`\gamma`$. The membership of a column in a convex hull can be tested on the pure mask rows alone. Indeed each column's pure average differs from its true mixture entry by exactly the **same** amount

```math
 \gamma\left(\sum_A\lambda_A h_H(w_A)-h_H(w)\right).
```

This amount cancels in convex identities. Equality of column vectors also extends from pure rows.

Take the finite-dimensional pure column space. For each vertex $z$ consider the cone of its linear functionals $f$ satisfying $`f(T_z)\le f(T_j)`$ for all vertices $j$. Here and below a functional only tests separation of the finite columns. There are no extra price rows. With $`y=\sum_A f_A w_A`$ the inequalities are exactly $`y\in N_z`$, and $`f(G_x-G_{x'})=y^\top(a_x-a_{x'})`$.

The key observation is that the [same orientation argument](payment.md#2-one-orientation-per-word-on-each-normal-cone) applies to every **difference** $`b_x-b_{x'}`$. The single entries of $`b_x`$ have absolute value at most $`2+2r+r(r-1)\le U_0`$. Thus the integer difference has norm at most $`2dU_0=H_*`$ in the one-norm. Its pairing has a fixed weak sign on the whole cone. Consequently the comparisons $`f(G_x)\le f(G_{x'})`$ holding throughout this cone form a total preorder of the finite list. Denote a least class by $`x_z`$. This is a statement about fixed columns without a choice depending on the mixture. Any two representatives have identical profiles, since the pure vectors span pair space and the vertex cone is full dimensional.

For **every** $`\gamma\gt0`$, the extreme columns of $`S_\gamma^X`$ are precisely

```math
                D_\gamma^X(z)=\gamma T_z+G_{x_z},
     \qquad \mathrm{rank}_+(S_\gamma^X)=\mathrm{rank}_+(D_\gamma^X). \qquad (1)
```

Indeed any strict separator putting an omitted column below all displayed columns would belong to the cone of at least one $z$, by finiteness of the zero-word columns. There it takes its least value on the entire table at the displayed column for $z$, a contradiction. This proves convex inclusion. Conversely the cone for a specified $z$ has an open subset where its zero-word value is strictly least, since $z$ is a vertex and the pure vectors span. Avoid the finitely many equality hyperplanes between unequal word profiles there. The displayed column is then strictly separated from all other distinct columns. This also proves that no two distinct vertices yield the same displayed column.

One convex expression per omitted column extends any nonnegative factorization of the displayed columns by the same combinations of their column factors, preserving the full mixture row factors. Thus all ties, actual losses and any signed kernel refits are included. At any actual mixture where $z$ wins, the displayed word has zero loss since the list contains zero and all losses are nonnegative. For a full winner the displayed word profile therefore vanishes identically. The convex-hull statement shows exactly why deleting a never-winning vertex and keeping only convex combinations of other original columns cannot work at this dilation. It leaves free factor redesign available.

The [centered test](payment.md#4-centered-variations-on-the-vertices-alone) now applies with $`U_z=G_{x_z}`$ and no word padding in its witness. At the chosen mixture the uniform probability on winning vertices is supported on zero displayed entries. A signed perturbation as in that test has the same negative pairing at every scale, using just one actual word per vertex. Conversely absence of such perturbations on all finite cell extremes gives width at most the proposed width plus $`\mathrm{xc}(H)`$ by the affine residual argument there and (1).

## 2. A list of actual facet profiles suffices

Take $k=3r$. Let $Y$ consist of zero, the individual pair columns $`w_{ij}`$ in mode $00$, and the mode $01$ columns $`g(|A\cap V|)`$ for $`2\le|V|\le2r`$, extended by mixture averaging. For the full list $X$,

```math
     \min_{\gamma\ge1}\mathrm{rank}_+(S_\gamma^X)
      =\min_{\gamma\ge1}\mathrm{rank}_+(D_\gamma^Y).                  \qquad (2)
```

To check this, every word loss is in the nonnegative cone of $Y$. The modes other than $01$ need pair probabilities and single probabilities. The latter are incident sums divided by $r-1$. The constant one is the full pair sum divided by $`\binom r2`$. An absent-pair probability is precisely a two-label mode $01$ column, and each absent single is an incident sum of these divided by $2r-1$. This handles empty and singleton sets in mode $01$. For $`|V|\gt2r`$, put $`W=[k]\setminus V`$, $`c=r-|W|\ge1`$, $`m=|W\setminus A|`$. Then

```math
 g(|A\cap V|)=g(c+m)=g(c)+(c-1)m+\binom m2 ,
```

using just the constant and absent singles and pairs. Every identity extends to all actual rows. Choose a common $`M\ge1`$ at least all coefficient sums. Pad with the zero word to coefficient sum $M$. Applying the same nonnegative combinations to columns at the same $z$ pays the full list at $`M\gamma`$ from the smaller list at $`\gamma`$. The reverse bound is restriction. This proves (2) by (1). The choice of least class in the smaller list can differ from the choice in the full list.

### Every nonzero profile in the list is a facet

The cone of the pure pair vectors has full dimension $`d=\binom k2`$. For a pair indicator the masks omitting at least one endpoint span the vanishing hyperplane. Indeed masks omitting both force all remaining pair coefficients of an annihilating array to vanish by exchange. Masks with exactly one endpoint then force its cross coefficients to vanish by exchange, leaving just the indicated pair.

For the mode $01$ profiles the [tight-mask proof](payment.md#5-why-a-separate-payment-costs-exponentially-much) applies unchanged through $`|V|=2r-1`$ since there are at least $r+1$ outside labels. The endpoint $`|V|=2r`$ needs another calculation. Let $`c_{ij}`$ annihilate all one-hit and two-hit masks. The cross coefficients for each outside label $j$ still have a common value $`d_j`$ by exchanging the single inside label on all outside $`(r-1)`$-sets. All inside pair coefficients are equal to some $e$ by testing two inside labels with the same $`r-2`$ outside labels.

For $`r\ge4`$, use the two-hit equations **first**. The size $`r-2`$ subsets of the $r$ outside labels have full pair incidence rank by exchange, so the outside coefficients are forced to be

```math
              c_{jl}=-\frac{2(d_j+d_l)}{r-3}-\frac e{\binom{r-2}2}.
```

Indeed this gives sum $`-2\sum_{j\in B}d_j-e`$ on any such set $B$. Now the one-hit equations give a constant plus $`-(r-1)/(r-3)`$ times the sum of $`d_j`$ on every $`(r-1)`$-set. Hence the $`d_j`$ coincide and the equations fix $e$ from that one parameter. At $r=3$ the two-hit equations instead give $`e+2d_j=0`$ for each outside label. The one-hit equations then determine each outside pair directly. In each case the annihilator is one dimensional, since the given profile is nonzero. Thus all the claimed inequalities define actual facets.

## 3. Where the full unshifted cost survives

Fix any nonzero profile $a$ of $Y$ and take a generic positive mean of the masks on its tight facet. As in the [boundary argument](volume.md#1-from-volume-to-distinct-missing-vertices) at `700ee43c77b819e7151c358449b89f45ed569bf9`, the exposed face of $H$ is an edge parallel to $a$, with a boundary-only endpoint $z$. This argument uses just the span of tight masks, the full winner sign property and the nonzero profile. It does not require the volume estimate, which would need a nonzero coefficient at the dropped coordinate.

At that endpoint the least profile in (1), for either list $X$ or $Y$, is a multiple $`\alpha a`$ with $`\alpha\ge1`$. Indeed its nonnegative loss vanishes at the positive mean because zero is available. It vanishes separately on every tight mask, so the facet calculation gives proportionality. The ordering against $a$ on the cone of $z$ forces the multiplier to be at least one, since $a$ has strictly negative pairing somewhere on that cone.

Consequently, for either list, the unshifted part of just the **boundary-only** displayed columns satisfies

```math
        \mathrm{rank}_+\,[G_\lambda(x_z)]_{\lambda,z\ \mathrm{boundary\ only}}
            =\mathrm{rank}_+G.                                       \qquad (3)
```

The chosen columns are word losses. In reverse, rescaling supplies every profile in $Y$ and nonnegative combinations then give all words. This sharpens the [standalone displacement lower bound](payment.md#5-why-a-separate-payment-costs-exponentially-much) as well. The same facet proof forces a positive multiple of each nonzero profile in $Y$ for any displacements satisfying those inward and standalone nonnegativity hypotheses. Such charges have at least the width of $G$ even on the boundary alone. This conclusion does not allow subtraction of the actual $`\gamma T_z`$ from a refitted dictionary. The first missing step is payment or a width obstruction for the **sum** in (1) on all vertices, including those having no contact with the simplex.

## Checks, provenance and scope

The exposed-column argument is the familiar normal fan refinement fact in finite column coordinates, compare [Olarte and Santos, Definition 3.1 and the following paragraph](https://link.springer.com/article/10.1007/s00029-021-00722-6). I checked [KERNEL's radial comparison](../om-kernel-radial/radial.md#equality-of-orders) at `0a56ead5c12c0c94102c3ef8e96f16f0c804d887` before the refinement here. It prompted the least-word test. That comparison uses another centered body and normalized profiles with an additive lift cost. Here the uncentered SWITCH bound on the integer differences permits the exact column-hull statement for all scales. The earlier aggregate and support tests [remain valid](contact.md) at `f1b87864983e3a38c79374621cf80d03c950fbcd`. No word identification procedure, broader price family or result after changing the physical body is claimed.

[Columns.lean](Columns.lean) verifies the convex containment by strict separation given the least-class property, common subtraction, conic padding and two scalar identities. All five axiom reports at trust zero use only `propext`, `Classical.choice` and `Quot.sound`. [Exact controls](faces.py) use the earlier [rank routine](checks.py). One representative of every facet type at $r=3,4,5$ has tight-mask rank 35, 65, 104 respectively. Permuting labels preserves rank. The conic checks cover 114,453 omitted-word entries across the three sizes using one pure mask up to permutation. The separate convex fixture uses four direct losses at $r=3$ including zero, two pair words and the constant mode $01$ empty word. For the hull of the negatives of these profiles plus a segment switching on a difference of single frequencies, the matching word at each endpoint sum gives the convex identity. There are 457,216 tests, 146,032 zeros and 114,304 tests on the strict constant endpoint. The arithmetic uses pure masks and their mixtures, including denominators above $`10^{55}`$. This tests interpolation without instantiating the comparison graph.

The geometric sign transfer from the external [Hexagon v1 intermediate premise](payment.md#2-one-orientation-per-word-on-each-normal-cone), the facet proof, the rank comparisons and assembly are hand arguments. Program, historical and semantic searches included common refinements and convex column hulls. I also checked references and citations for arXiv 1906.05764 and DOI 10.1007/s00029-021-00722-6 with the [earlier coverage limits](payment.md#6-verification). The historical index warned of staleness. Priority and independent verification remain open.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dual-losers
python3 -B "$d/faces.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" \
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Columns.lean")
node graph/github_math.cjs "$d/columns.md"
```
