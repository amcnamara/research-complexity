# Which limit would give one summand for the continuum?

The [fixed-contrast menu result](contraction.md) allows a different summand for each finite menu. The following gives an exact test of the remaining uniformity issue for the positive-only question. Fix **one size** $n$. No polynomial bound in $n$ on the quantity below is required.

Take any nonempty compact price family $W$ with a common optimal point $p_0$ of a polytope $C$. Include every word vertex and all points of the chosen added polytope as columns. Take a sequence of nested nonempty finite menus $F_m$ with union dense in $W$. Put $`U=\mathop{\mathrm{span}}W`$. Let $r(W)$ denote the minimum common nonnegative width over all nonempty polytope additions. Write $r_B(F)$ for the analogous minimum on $F$ when the diameter of the orthogonal projection of the addition to $U$ is at most $B$. Then

```math
 r(W)=\min_{B\lt\infty,\ B\ge0}\ \sup_m r_B(F_m).                    \qquad (33)
```

This uses no negative lift. In the right side, diameter can equivalently be replaced, up to constants depending on the chosen spanning prices, by the largest added deficit on **all** columns at a basis of $U$ chosen from the union of the menus. Indeed maximal deficit at a fixed price is the width of the projected set in that direction. Ignore finitely many initial menus before that basis has appeared. An arbitrary translation of the addition cancels out of the paired entries.

## Proof without any loss in width

Restriction from a full witness proves one inequality at its finite diameter. Conversely suppose every menu has a witness of width at most $r$ at the same $B$. Pad factors with zeros as needed. Project each addition to $U$ and translate it to contain zero, preserving the entries by choosing preimages. It lies in a fixed ball.

We may first reduce each addition to at most $2^r$ points and their convex hull. Indeed use the [outer lift in (18)](walls.md#an-arbitrary-common-winner) **before adding a bounding box**. In its lifted space, each tested price has a nonempty optimal face, and there are at most $2^r$ such faces, indexed by their sets of tight inequalities at relative interiors. For each distinct face take a maximizing point $z$ of the addition at one representative price. A lift of $p_0+z$ belongs to that face, so it is optimal at every price with the same face. Since $p_0$ is a common winner and the original supports are exact, this same $z$ maximizes the addition at all those prices. Thus shrinking to the hull of the selected points preserves tested supports. Restrict to the selected columns and interpolate their factors for convex combinations. The hull may lose zero, but stays in the ball.

Repeat selected points to obtain exactly $2^r$ labels. Now each witness has a fixed finite number of point coordinates and a fixed finite list of column factors, for all word vertices crossed with these labels. Normalize each factor so that the largest of its column entries is one, or use a zero row and column when it contributes nothing. Every row coefficient is uniformly bounded by the maximum table entry since a column attains the value one and all other terms are nonnegative. This maximum is bounded independently of the menu by compactness of $W$, boundedness of $C$ and the ball bound.

Pass to a common convergent subsequence of the selected points and column vectors. For each $w\in W$ choose prices from the corresponding menus tending to $w$. Nestedness and density allow this even on a boundary. Extract a further subsequence of the bounded row vectors for that one $w$. The limiting identity holds at all point labels because the support of the finite hull is the maximum of finitely many continuous evaluations. Different rows may take different subsequences **after** the columns have been fixed. The hull of the limiting points and interpolation of the same columns give one polytope and one factorization on $W$. This proves (33), including attainment.

## Consequence for the next test

Apply (33) to the closed constant-width box in [the contraction proof](contraction.md) with all fractional assignments. Use, for example, rational weights and splits of increasing bit lengths for rational bounds and penalty. If the full width exceeds the integer budget from (28), then at that budget **every** sequence of successful finite constructions must have projected diameter tending to infinity as the menus grow. Even a bounded subsequence would suffice for (33). Thus a proof of a larger full width has to survive arbitrary scaling and the order of quantifiers over the menus. In the other direction one could try to bound just the diameters of appropriately chosen witnesses, allowing arbitrary growth with $n$. Bounding the number of vertices or inequalities alone leaves (33) unproved for the constructions. A single growing segment already has two vertices and two inequalities.

This criterion does not show that diameter growth is necessary for (28) in the actual family. Nor does it imply that a finite witness suffices at unrestricted scale. The [wall criterion](walls.md) offers a different exact test up to additive dimension, without choosing a sequence.
