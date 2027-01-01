# How many row labels must be used together?

**Adverse test on supplied descriptions.** The [degree test](attachment.md) on inverse facets survives hidden directions, but the number of labels needed for it depends strongly on the lift. Splitting each marked slack into $L$ nonnegative parts multiplies the minimum required sublist length **exactly by $L$**. It costs at most $`b+La`$ rows on the two lifts. Already $`L=2`$ kills every cohomology map from strictly changing the mask with no forced face. Maps in the window variable at a fixed mask can persist, with a shift.

This is an author result about the sensitivity of tests to an allowed change of lift. It assumes the given real descriptions. No optimization, coefficient-size estimate or construction of an unknown pair is used.

## Face projections at all windows

Use [the labeled pairs](maps.md#observations-in-the-original-product) for one bounded presentation, with $b$ positive and $a$ negative rows. Let $`s_j(u)\ge0`$, $`j\in J`$, be the negative slacks except for inequalities tight throughout. Turn the latter into free equations. Replace each remaining inequality by

```math
 s_j(u)=\sum_{\ell=1}^L z_{j\ell},\qquad z_{j\ell}\ge0,\qquad L\ge1.
```

Call the resulting lift $`B'`$ and the forgetful projection $p$. Compactness follows from the bounds on the slacks. The equal-parts section is affine, so $`p(B')=B`$. Use $`W'=W\circ p`$ and leave $`A,U`$ alone. Thus $`R,Q`$ and the exact answer for all signed objectives and ties stay fixed. The count is $`b+L|J|\le b+La`$. No new variable is identically zero. When $`L\ge2`$ each of the split inequalities is a true facet, since above a relative interior point its coordinate can vanish while every other one is positive. In affine hull coordinates the dimension is $`d+(L-1)|J|`$, by the block equations and a strictly positive fiber. Duplicate old rows have separate blocks. For a point with no marked rows the operation changes nothing.

For a set $I$ of new labels, let $`F(I)`$ be the old labels whose entire block belongs to $I$. The exact equality

```math
 p(B'_I)=B_{F(I)},\qquad L\,|F(I)|\le |I|
```

holds including empty faces. Complete blocks force zero slack. In each incomplete block the slack can go into a remaining coordinate. The size bound uses disjointness. Conversely the full inverse image of $`B_H`$ is defined by all copies of the labels in $H$, costing $`L|H|`$ tight labels. These identities hold inside each product window by leaving the positive variable alone. In particular **every** intersection of fewer than $L$ labels projects onto the whole old lift, even if no individual old label did.

## An exact scaling law for the visible degree

Assume $`R=C+Q`$ and $`q=\dim Q\gt0`$. Let $h$ be the least upper bound on sublist length permitting the following witness, minimizing over all finite choices. Take a union $`U_0=\bigcup_i B_{I_i}`$ of faces, $`W(U_0)\subseteq\partial Q`$, with $`|I_i|\le h`$. On a finite diagram of exterior windows use the removed spaces

```math
 X_P(U_0)=D_P\cap(A\times U_0).
```

Require that the map from their homotopy colimit to $`\partial Q`$ by $W$ on the second coordinate induce a nonzero map on $`\widetilde H_{q-1}`$ over a field. This concerns maps of spaces built from labeled intersections before projection. The [inverse-facet argument](attachment.md#a-labeled-map-which-survives-the-wedge) shows that a witness exists and $`1\le h\le d-q+1`$.

Write $`h'`$ for this integer after the split. Then

```math
 h'=Lh .
```

* For any witness upstairs, project each chosen face by $p$ and take their union. The map to the boundary factors through the old diagram for this union, with exactly the same windows. Nonzero homology of the composite forces nonzero homology of the last map. All projected faces use at most $`\lfloor h'/L\rfloor`$ labels. No assumption about how intersections of the projected faces behave is necessary.
* For the other direction take the full inverse image of each old face in a witness. Its presentation uses whole blocks. The equal-parts section restricts to the corresponding spaces at **every** window and commutes with inclusions. The old map factors through the new one, hence its nonvanishing persists at length $`Lh`$.

Both arguments hold also for a prescribed family of windows whenever it admits a witness. They do not charge the enumeration of sublists to separate inequalities. Replacing $h$ by the number of **faces in the union** would give a different statistic.

## What happens to the cohomology maps?

Force a set $I$ of split labels tight and remove the union for a mask $S$ of split labels. If $`S\cap I\ne\varnothing`$, the entire closed part is removed. Otherwise let $`m_j`$ be the number of unforced copies in block $j$, and $`r_j`$ the number of its copies in $S$. For every fixed $I,S$ the following comparison is natural in all compact convex windows and their inclusions.

1. If any $`0\lt r_j\lt m_j`$, all relative groups vanish. For nonempty closed part the marked nerve is a cone on any chosen masked copy in that block. Adjoining this copy to a simplex cannot complete the block, so the hit is unchanged. An empty closed part gives zero directly.
2. In the remaining case put $`H=\{j:r_j=m_j\gt0\}`$ and $`e=\sum_{j\in H}(m_j-1)`$. Then

```math
 H^t(D'_{P,I}, L'_{P,I,S};k)
 \simeq H^{t-e}(D_{P,F(I)},L_{P,F(I),H};k).
```

Indeed project the complement of the marked union to the old one. On $H$ the old slack is positive and every remaining copy must be positive. Normalize by that slack to identify these factors with a **fixed** product of open simplices of total dimension $e$. For the unselected blocks retain closed simplex fibers, possibly collapsed to points when a slack is zero. The projection with just those closed blocks is proper, since it is the compact closed correspondence restricted over the old open complement by base change. Its fibers are nonempty compact convex, hence its proper direct image of constants is constant by the unit as in [the audit](audit.md). The open product contributes the compact-support shift $`[-e]`$ after one orientation choice. Restrictions to smaller closed windows use the same normalization and unit. Equivalently the same argument can be made over translation space before taking sections, so these isomorphisms identify the window arrows and all their composites.

In particular with $`I=\varnothing`$, a nonempty mask with nonzero cohomology must be a union of complete blocks, and its shift is $`(L-1)|H|`$. For $`L\ge2`$, **all arrows between distinct nested masks are zero on relative cohomology** here, also when the window changes at the same time. If neither end already vanishes, the inclusion of masks factors through a partial block by adding just one copy from a new block. The intermediate pair has zero relative groups. This proves vanishing of the induced arrows and does not discard possible higher compatibility of a diagram of complexes.

More generally if at most $s$ labels are forced and $`L\ge s+t_0+2`$, every nonempty mask has zero relative groups in degrees $`0\le t\le t_0`$. Either the cone or equal-pair case applies, or at least one selected block contributes $`m_j-1\ge L-s-1\gt t_0`$. Thus tests bounded in both face depth and raw cohomological degree by prescribed polynomials in the target size can be neutralized at polynomial row overhead. A mask of size zero still records closed hits. Relative degree measured from the **new** dimension is a different test.

There are two essential limits. First, at fixed complete-block masks, window maps reappear in the shifted degrees, including the [large identity control](maps.md#crossing-diameters-in-the-product). Second, forcing all but one copy of every block leaves a face affinely isomorphic to the original lift. All old masks and maps occur on this face without shift. No erasure result for arbitrary depths and degrees follows.

## Consequence for the decision

The simultaneous price in [the attachment test](attachment.md) can be used only when its short-list hypothesis has been established. For example, the inverse image of the boundary of a segment $`Q=B=[0,1]`$ already has $`h=1`$. Taking $`C=[0,1]`$, $`R=[0,2]`$ and splitting yields $`h'=L`$ at total price $`2+2L`$ while preserving this same segment projection. In general every member of a polynomially priced family of supplied pairs can undergo the same test with any prescribed polynomial $L$ at polynomial price. The cost of the original pair never drops out of the accounting.

These counterexamples address universal claims about every cheap presentation. They leave open a claim limited to row-minimal presentations, or a theorem ensuring a short witness after some affordable simplification. Splitting need not preserve a fixed row cap. Nor can one assume that every lift with a long witness list arose by splitting. The missing step for correlation is a price on the necessary **joint incidences** after arbitrary redesign, or a proof that every affordable pair can be brought to a restricted regime where one of the conditional prices is large. The map data add no independent constraint once all labeled hits have been fixed, by [the simultaneous comparison](maps.md#simultaneous-determination-by-the-euler-data).

## Verification and attribution

* [Blocks.lean](Blocks.lean) proves the simultaneous existence of nonnegative split slacks with given tight sublist exactly under the complete-block equalities. It also checks both finite cardinality counts. Use the [pinned invocation](maps.md#verification-and-prior-art) with `Blocks.lean`. All three declarations at trust zero report `propext`, `Classical.choice` and `Quot.sound`. The topology, witnesses, homotopy colimits, dimensions and scaling theorem use hand proofs.
* Run `python3 -B blocks.py` here. For the segment example the four parameter points are $`1/2,-1/2,3/2,3`$. The script checks 29,520 disjoint choices of forced labels and masks across these points for $`L=1,2,3,4`$, including the empty closed fiber, cone condition and signed Euler shifts. It also checks the partial intermediate mask on deleting a copy. It does not infer the cohomology maps from an Euler value on one mask.
* The combinatorics is the established simplicial wedge construction. See [Bahri, Bendersky, Cohen and Gitler, Definition 2.1 and Construction 2.2](https://arxiv.org/pdf/1011.0094#page=5) for the rule on missing faces. [Ayzenberg, Corollary 6.2](https://arxiv.org/pdf/1301.4459#page=12) compares the composition to a join and [Lemma 7.5](https://arxiv.org/pdf/1301.4459#page=17) addresses induced subcomplexes. With simplex boundaries as factors these explain the suspension and cone behavior. The proof here treats the relative shifts and their restriction maps directly, including missing faces and empty cases. The use of the visible degree to price label lengths is a separate deduction.
* I checked these primary arXiv texts and queried references and citations under both preprint IDs and the journal DOIs [10.4310/HHA.2015.v17.n2.a8](https://doi.org/10.4310/HHA.2015.v17.n2.a8) and [10.1090/S0077-1554-2014-00224-7](https://doi.org/10.1090/S0077-1554-2014-00224-7). Coverage was sparse, with neither DOI resolving in the local CS index. See [search limitations](maps.md#verification-and-prior-art). No novelty claim or outside verification is implied.
