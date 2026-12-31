# The forced switch persists in every dimension

The [four-chamber example](switch.md) extends to every $`k\ge2`$ in the [all-wall model](../po-sum-centers/sections.md#quantitative-statement) of `3383abdb236b32a7d2bcea2534994f72bce66141`. From **any** supplied size $s$ graph with full coverage, a graph of size $`O(ks+k^2)`$ still has full coverage but admits **no** stable assignment. A further augmentation can restore stability by [the general theorem](stability.md). The purpose of the restriction is to isolate the same obstruction in large dimensions without assuming sparse, unshared or special input witnesses.

Retain the local comparisons for $`A=\alpha`$, $`y=y_1`$, $`F=\alpha+\max(0,y)-2y`$ and $`v=y_{12}`$ from the example, including the maximum $`D=\max(0,y)`$. The comparison for $F$ is of $`\alpha+D`$ with $`2y`$. Allow also the four redundant comparisons in the replay. These supply $A$ and $`B=\alpha-y`$ on every high chamber by the two local representations. Signed differences stand for the absolute gaps on the indicated winning side.

## All extra words

Partition the other words by the least included $`j\ge2`$ and the choice $`a\in\{0,1\}`$ of bit one. For each of the $`2(k-1)`$ classes restrict a copy of the supplied graph to these linear inputs,

```math
 \alpha'=\alpha-y_j-a(y_1+y_{1j}),\qquad
 y'_\ell=y_\ell+y_{j\ell}+a y_{1\ell}\quad(\ell\gt j),\qquad
 y'_{\ell m}=y_{\ell m}\quad(j\lt\ell\lt m).
```

All remaining ordinary inputs are zero. If $x$ belongs to the class with tail $`u=x\cap\{j+1,\dots,k\}`$, then $`H_xw=H_u w'`$ by expansion. Moreover all words at $`w'`$ reduce to tails, so $`w\in X`$ implies $`w'\in X`$. Use the [signed pairs](stability.md#physical-comparisons) for these linear substitutions. There is one copied gap $`r_i(w')`$ for each old maximum per class, and no extra comparison in the input map. The class uses $`O(s+k)`$ gates, keeping shared occurrences inside the copy.

On any new full chamber meeting $`\mathrm{int}\,X`$ in its interior, the [pullback argument](components.md#two-facts-about-full-chambers) gives the nonnegative identities from a high parent per class, even when zero inputs force ties. No old stability is needed for this step. Together with the two local identities they establish all the wall requirements, by linear extension to the entire chamber. There is no unmodified copy.

## One boundary point excludes every extra supplier

Consider the subspace $`\alpha=y_1=y_{12}=0`$. On this subspace **each map separately** still fills its own entire image. To vary its apex use $`-y_j`$ while setting the pairs involving one or $j$ to zero. Use the later singles and pairs freely. Thus every equality between distinct formal slopes that is nontrivial on a class image cuts a proper hyperplane on this subspace. There are finitely many such equalities over all copies, including every comparison of possible input slopes.

Choose one price $`w_0`$ there with all remaining coordinates strictly negative, avoiding this finite union. Every word containing an additional bit has strictly positive slack there. In a neighborhood of $`w_0`$ in the **full** price space, every copied comparison either remains strict or has identically zero gap. Indeed the relevant slope differences on each image are either identically zero there or have fixed strict signs. In signed pairs both arms use the same offset, so it cancels from the comparison.

Increase only $`\alpha`$ by a sufficiently small positive amount. This gives a point in $`\mathrm{int}\,X`$ with a transverse four-cycle from the independent signs of $`y_1`$ and $`y_{12}`$. In a neighborhood of this new point no other nontrivial comparison changes sign. More explicitly each quadrant in a small box has fixed input winners, which gives a common full chamber, and changing either sign changes a measured maximum slope. All four closed chambers contain $`w_0`$ by taking the positive increase and the two perturbations to zero within these signs, with both perturbations much smaller than the increase.

Now $`B(w_0)=0`$. Thus **every** copied gap positive there has zero coefficient for $B$ on all four chambers. Copied gaps zero there vanish identically on the respective full chambers by linearity and the neighborhood argument. The remaining local form $`|y_{12}|`$ has zero coefficient by comparing the pair coordinate. The [same two equations](switch.md#the-two-feasible-supports-disagree) force weight zero versus at least one half at the comparison for $A$, which remains strict on both links crossing $`y_1=0`$. This works with arbitrary slack in the supplied witness. As with any particular example a new comparison for $B$ can change its feasible sets.

[Lean](Restriction.lean) checks expansion on a finite tail, the right inverse on free coordinates and zero-weight elimination. [Exact replay](restriction.py) tests dimensions two through eight, 56 maps, 308 basis lifts, 15,100 coefficient identities and 1,976 strict inequalities at the four perturbed prices. The geometric, graph and asymptotic claims are written arguments. Priority and independent review are open.
