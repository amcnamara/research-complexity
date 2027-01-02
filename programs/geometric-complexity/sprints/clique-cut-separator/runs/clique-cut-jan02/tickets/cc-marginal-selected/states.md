# Forcing a law while holding whole stars fixed

MARGINAL · [cover](../../../../../../OBLIGATIONS.md) · supporting lemma for [the selected interface](edge.md#precise-interface). A rigid array has exactly one nonnegative measure with its pair readings. Our construction recovers the desired common readings of an arbitrary measure by averaging **rigid** arrays. All the mass is on unordered masks of a common size. The averaging can avoid changing any edge touching specified labels. The locations where changes are possible will also matter for pricing individual inequalities.

## Extension and locations of changes

Let $l$ be the old mask size on $3l$ labels. In this note $q$ is any nonnegative **integer** measure on those masks. Take powers of two

```math
 p=2^t\in[l^3,2l^3),\qquad b=2^u\in[l^6,2l^6),\qquad
 L=2^{2t+u}=p^2 b.
```

Use sufficiently large $l$ and final mask size $`r\ge l^{14}`$. We describe a fixed extension $E$ to $r$-masks on $3r$ labels. The reference measure has one copy of each old atom with unchanged weight at each of $L^2$ auxiliary states. The map is linear on signed measures as well. An old cut on just the original labels has its unnormalized loss multiplied by $L^2$.

There are $b$ choices indexed by $c$. For each choice fix a set $`F_c`$ of potentially changing edges, independent of $q$. The following properties hold.

1. For each $c$, $E(q)$ is a convex combination of nonnegative integer measures with rigid pair arrays and at most $L^2$ atoms each. Each has the same total and the same pair readings as $E(q)$ **outside** $`F_c`$. The combination restores the measure on every mask, including all high-order statistics.
2. Each physical label is incident with edges of at most three sets $`F_c`$. In particular fewer than $b/3$ specified labels leave a choice avoiding all their stars. Only $`O(l^{13})`$ labels are variable. All others have prescribed membership.
3. At the reference, all pairs are linear combinations of the old mass, singletons and at most one old pair. The reference values on $`\bigcup_c F_c`$ depend only on the mass and singletons. The coefficient of an old pair, if nonzero, has magnitude $`L^2`$, $`L^2/2`$ or $`L^2/4`$.

## The physical labels

Let $U,V$ each range over all binary vectors of dimension $2t+u$. Write $`P_f(U)=f\cdot U\bmod 2`$ for a parity bit and $`\chi_f=1-2P_f`$ for its character. The prescribed reference uses all $(U,V)$ equally at each old mask. Write $`x_i`$ for the old label indicators. Retain the old labels. For each auxiliary bit listed next include **two** labels with exactly one chosen, according to its value.

* Include all nonzero parities on $U$ and on $V$ separately.
* For each parity indexed by $f$ of Hamming weight at least two, split $`f=g+h`$ by removing its lowest nonzero bit $g$. Include the product of the two smaller parity bits at $g,h$ on that same side.
* Include the products $`x_i P_f(U)`$ for each old label and each nonzero $f$. They occur only on the first side.

This takes $`O(lL)=O(l^{13})`$ new slots. Fill the remaining slots by fixed labels and leave all excess labels unused. If there are $k$ auxiliary slots the number of used labels is $`3l+2k+(r-l-k)\le3r`$.

All these truth tables are forced by pairs on every array made with these labels. Indeed the total and singletons follow from pairs on a fixed-size slice. Expected squares of affine forms are known. Thus the exactly-one constraints, the old size and all fixed indicators hold at every positive atom of a competing law. A product bit $`d=az`$ is forced by zero mass on $`d(1-a)`$ and $`d(1-z)`$ and equality of the masses of $d$ and $az$. The identity $`P_f=P_g+P_h-2P_gP_h`$ then holds by its squared discrepancy, using the product label. Induction leaves precisely the prescribed parities of the singleton bits of $U,V$.

The complete state law of $(U,V)$ is now determined. Every mean of $`\chi_f(U)\chi_g(V)`$ is a pair reading or an affine combination of readings. This includes zero indices using constants. Likewise **all** means of $`x_i\chi_f(U)\chi_g(V)`$ are known because $`x_i\chi_f(U)`$ is linear in the physical labels. Products of characters span all functions of $(U,V)$. Explicitly the indicator at $`(u_0,v_0)`$ is

```math
        L^{-2}\sum_{f,g}\chi_f(u_0)\chi_g(v_0)\chi_f(U)\chi_g(V).
```

This equals one at the stated pair and vanishes elsewhere by pairing terms differing in a mismatched coordinate. Consequently, **whenever the old mask is deterministic at each positive state**, every conditional singleton is forced to zero or one, and the whole measure is unique.

## Choosing where correlations occur

Use binary polynomials with addition modulo two on coefficients. For each of the $b$ polynomials $c$ of degree below $u$, embed the $t$-bit vectors $a$ by

```math
                      J_c a=(a,ca).
```

Use $t+u$ coefficient positions for the ordinary product, padding high zeros. Each map is linear and injective. Two images share only zero since two distinct polynomials cannot have equal products with the same nonzero polynomial. Let $`\pi_c`$ be its transpose. It maps onto the $p$ colors, the $t$-bit vectors, and satisfies $`\chi_a(\pi_c U)=\chi_{J_c a}(U)`$.

For a label using $U$ write down the nonzero frequencies in its character expansion at fixed old mask. These belong to a fixed list of at most three frequencies even if some coefficients vanish. For instance a parity product uses $g,h,g+h$. A data product uses one. Complementing preserves the list. Use the analogous list for $V$. Pure old and fixed labels have empty lists. Put an edge in $`F_c`$ only between a first-side label and a second-side label whose lists share a nonzero frequency from the image of $`J_c`$. Each label meets at most three choices by disjointness. At the reference, independent states give a constant times the mass or one singleton on these edges. A pair involving two distinct data labels has an old pair coefficient determined by averaging a constant, one parity bit or two parity bits on the first side, up to sign and the scale. This gives property 3. Each individual physical label involves at most one old label.

## Weighted placements and averaging

Apply [the two-sided support reduction](thin.md#preserving-a-list-of-integer-readings) at `529f9d80efdba195e39b44f19b443cab56726649` to $q$ with the constant, old singletons and **all** old pairs. The support bound is $`O(l^2\log l)\le p`$. The resulting measures have the same reference pairs after extension. It suffices to handle one such measure.

Assign each positive old atom $A$ a distinct color $`a_A`$. For a translation $z$ of the colors, use a state $(U,V)$ for $A$ exactly when

```math
                     \pi_c(U+V)+z=a_A .                          \qquad (1)
```

At that state place $`p q_A`$ units, where $`q_A`$ now refers to the thinned measure. Unassigned colors have zero mass. Each old atom receives $`L^2/p`$ states. The total is right and every occupied state determines the old mask, proving rigidity. For each fixed state and atom exactly one of the $p$ translations places it there. The uniform average thus gives $`q_A`$ units **at each state**. Averaging also over thinning proves the full assertion on the measure.

For fixed $A$, the density in (1) relative to uniform states is

```math
             p\mathbf1[\pi_c(U+V)+z=a_A]
              =\sum_a \chi_a(z+a_A)\chi_{J_c a}(U)\chi_{J_c a}(V).
```

The constant term is one. Every nonconstant term has the same nonzero frequency on the two sides. A pair of labels can detect such a term only if one label uses each side and both frequency lists contain that frequency, by character orthogonality. These are precisely the permitted changes. In particular every singleton is unchanged.

**Failure test.** Using uniform occupied states with a separate visible weight level can preserve all the original pair readings while failing on a higher moment. If a rare mask has less total mass than one slot of the heavy level, it is absent at that level under every such calibration. A target independent of the level has positive mass there. Allowing the state weights themselves to change in (1) avoids this error. No order information is used.

## Verification and comparison

[states.py](states.py) tests four choices and all translations with 4,096 states, an unused color and weights $`1,13,2^{96}+3`$. It checks 729,872 pair readings on the two sides with 6,616 changes, the exact location condition, character inversion, parity identities and the full barycenter. Complement labels follow by subtraction. [States.lean](States.lean) proves conditional pinning, evaluation at recovered state indicators and the translation identity. Lean 4.19 at trust zero reports `propext`, `Classical.choice` and `Quot.sound`. The character expansion, dilation and general assembly are manual.

```sh
D=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-marginal-selected
python3 -B "$D/states.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/States.lean")
```

Character inversion is standard, see [de Wolf, 2008, §1, p. 2](https://toc.cs.uchicago.edu/articles/gs001/gs001.pdf#page=2). The support argument is [credited separately](thin.md#preserving-a-list-of-integer-readings). I compared the [neighborliness source and offline coverage](edge.md#common-controls-and-checks), searched for unique recovery and parity moments in the shared index, and checked DOI 10.4086/toc.gs.2008.001 in the same offline snapshots. It gave 45 citing records, no references and no separate preprint identifier there. The use of disjoint frequency images to restrict where the pair readings of a rigid calibration can change is a deduction here. Priority and independent review are open.
