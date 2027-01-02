# Attaching the difficult comparison to any width

The [explicit polygon example](stress.md) starts with cubic width. Here is a version costing at most
```math
                       a+2l+2,\qquad 2b+2l+3                         \qquad (1)
```
from **any** incoming real triple witness with costs $`a,b`$. The comparison condition in [the lower test](returns.md#an-alternative-with-a-quantitative-cost) requires total degree at least $`2^l`$ for the resulting list. This holds after either of two changes.

* Keep the payments and freely change the nonnegative columns while preserving the whole numerical table.
* Keep the displayed columns and freely choose new payments.

We do not need the two changes in succession here. The comparison cost comes from a single entry. Thus this example by itself does not account for [the growing number of exceptions](branching.md#independent-entries-exceptions-and-the-second-endpoint) needed to avoid increases below cubic width.

If every incoming word-varying entry vanishes in the selected payments on every chord between its [compulsory zeros](anchor.md#result-on-the-same-full-table), the constructed list has this same property. Here include chords of **zero** drop as well. A comparison addition can turn an old zero drop into a positive one. This extra premise is used only for the preservation statement and only for the constructed selection of columns and payments. In particular if a cheap witness with this stronger property exists, it can carry the obstruction at its own order of cost by choosing $`l=m`$.

## A square on one old region

On the unit domain take an open patch of full relative dimension where a fixed old vertex $q$ wins and each old entry has constant membership in the set of chords between its compulsory zeros, endpoints included. Such a patch exists. For each entry the compulsory set is a finite union of polytopes cut out by maximizing a vertex score. The chords form the union of the convex hulls taken two polytopes at a time. Avoid the relative boundaries and lower-dimensional members in these finite lists, together with tie planes of distinct old scores. Identical restricted scores can be represented once. In the ordinary pair coordinates full span of the triples implies such vertices are identical.

Inside the patch choose an affine square $`-1\le u,v\le1`$ where at least one ordinary loss $`U(x)`$ has nonzero $v$ slope. For instance the loss separating label one alone is one minus its incidence, nonconstant already on the unit hull. Take any second independent direction. Extend the square coordinates to affine forms on this hull and homogenize by mass $M$.

On the square replace the old payments by the bilinear interpolation of their four corner values. All numerical columns are affine there since $q$ wins throughout. Hence this is an exact payment even for every other vertex. It preserves vanishing on every prescribed chord set by constant membership there. Outside the square keep the initial selection, using homogeneity on rays. Denote the resulting coefficients by $`c_i`$. Write $I$ for the indices positive at some corner. Those and only those indices are positive throughout the open square. Every $`i\in I`$ has $`F_i(\ast,q)=0`$.

## The payment

Use the [same extra vertex and polygon](stress.md#one-more-vertex) in these coordinates. If necessary rescale the polygon vertically by a fixed positive constant so that $`g\le M/4`$ throughout the true cone. This is possible by compactness on the unit hull. It preserves every open branch on the square. The telescoping lift works for unrestricted real $u$, and the scaling only changes its projection and the deficit payments. Add this hull to the old body by Minkowski sum. Use
```math
                   A=(g-v)_+,\qquad B=(v-M/2)_+,\qquad C=(v-g)_+-B .
```
Write $`q_0`$ for the added point scoring $v$ and $r$ for a polygon score. Work on all sums of vertices and restrict to the actual extreme points. Each of $`q+q_0`$ and $`q+r`$ really is an extreme point by simultaneous unique exposure in the patch. Every such sum that is extreme has a unique decomposition, since any functional exposing it uniquely must expose each summand uniquely.

Leave $`i\notin I`$ unchanged on all sums. For each $`i\in I`$ split its payments as follows, using a common $`\kappa\gt0`$ so small that $`1-\kappa\sum_{i\in I}F_i(x,q')\gt0`$ on all old columns. There are finitely many.

| Payment | Column at $`q'+q_0`$ | Column at $`q'+r`$ |
| --- | --- | --- |
| $`c_i+\kappa A`$ | $`F_i(x,q')`$ | $`0`$ |
| $`c_i+\kappa B`$ | $`0`$ | $`F_i(x,q')`$ |
| $A$ | $`1-\kappa\sum_{i\in I}F_i(x,q')`$ | $`0`$ |
| $B$ | $`0`$ | $`1-\kappa\sum_{i\in I}F_i(x,q')`$ |
| $C$ | $`0`$ | $`1`$ |

The last three payments occur once each. Add the $`2l`$ word-independent products for $`g-r`$ at polygon columns only. At each sum the old table is recovered plus exactly the added deficit, proving (1). Every positive star on a split entry at a winner requires an old compulsory zero there. If the incoming property holds and this entry varies in the word, $`c_i`$ vanishes on the corresponding chords. Its added payment vanishes there too since $`A,B`$ are convex, nonnegative and zero when used by the respective winners. These same facts handle the two separate entries $`A,B`$. This proves preservation including at ties. Set all payments to zero at zero mass.

## Why the contrast survives

**New columns at fixed payments.** On the square the star at $`q+q_0`$ pays precisely $A$. In the open region $`v\gt g`$ every payment other than $A$ which is used anywhere on the square is positive somewhere. For the polygon products vary $u$, and for $`B,C`$ take $v$ close to one. Thus the star coefficient on $A$ must be one.

If its coefficient at $`(x,q+q_0)`$ were at least one for the word above, subtract one there to get a nonnegative expression for $`U(x)`$ on the square. Fix an interior $u$ and regard this as an identity in $v$. At $`v=g`$ the payments $`A,C`$ and every $`c_i+\kappa A`$ have a strictly upward slope jump. All other terms have zero jump there by the bilinear interpolation. Hence none of these jumping terms can be used. At $`v=1/2`$ the remaining $B$ and $`c_i+\kappa B`$ have strictly upward jumps, so these cannot be used either. What is left is independent of $v$ or identically zero on the square, impossible. Thus the same entry gives a strict star contrast. Its payment is convex, so the chord exception cannot apply even with endpoints off the square.

**New payments at fixed columns.** The displayed star coefficient on $A$ at $`q+q_0`$ is one, and at the chosen word it is strictly smaller since $`U(x)`$ is positive somewhere in the patch. Any compulsory zero for the displayed $A$ implies $`v\ge g`$ by its column support, including at ties. Therefore every chord between compulsory zeros satisfies $`v\ge g`$. On the square itself at $`v\lt g`$ take a winning $r$. At $`q+r`$ every unchanged payment with $`F_i(\ast,q)\gt0`$ is forced to zero. All split entries have zero star value at $`q+q_0`$ since they use indices in $I$. The star deficit there can now be paid **only** by $A$, so its payment equals $`g-v\gt0`$ for every selection. No chord between compulsory zeros is possible there.

In either case the successful comparison signs must separate $`v\gt g`$ from $`v\lt g`$ on the square. The same [polynomial factor argument](stress.md#why-the-comparisons-must-resolve-every-edge) gives $`2^l`$ total degree, with no factor two loss because the square is affine. All scale choices are nonuniform and the proof is by exact identities. Changing both sides of a factorization freely, including adding new entries, is still allowed in the price. Even preserving the old witness and adding this polygon purely as support-only terms would avoid the new word coupling.
