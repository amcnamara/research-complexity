# One comparison passes and fails on the same walls

**Structural failure test for signed reuse.** The comparison already printed in the [brief](../../../../SPRINT.md#what-could-break-the-lower-bound) passes a simultaneous test on $`2^{n-1}`$ actual correlation walls. It agrees on open neighborhoods, including the ties. On a different part of **each of these same walls** it gives the wrong parity for $`n\ge3`$. Thus counting genuine wall contacts, even with a correct neighborhood per contact and two even child lengths, cannot charge the physical gate by itself. Global validity remains a substantially stronger premise.

## Exactly which walls can the published comparison meet this way?

Use a singleton $j$ as anchor and let $I$ contain **every** coordinate except that singleton, including the pairs incident with $j$. The last comparison of [control 2](../../../../SPRINT.md) is between $`w_j`$ and $`P=\sum_{i\in I}\max(0,w_i)`$. It is the output, so the comparison is reached. This control has $`2D-2`$ physical gates for $`D=n(n+1)/2`$ and $`n\ge2`$.

For **each** word $x$ omitting $j$, including the empty word, put $`S=\mathrm{supp}\,p(x)\subset I`$. Take the following strict inequalities.

* Prices are positive on $S$ and negative on $`I\setminus S`$.
* All pairs incident with $j$ have prices strictly below $-P$.

They are feasible since the incident pairs are outside $S$. These inequalities leave $`w_j`$ free. They make $`w\cdot p(x)=P`$. Every other word omitting $j$ loses strictly to $x$ because its support differs. A word using $j$ and another bit loses strictly to the singleton, since the remaining positive contribution is at most $P$ and one incident pair already costs more. So throughout this open set the control agrees **exactly** with the true support. The cut $`w_j=P`$ is a relatively open patch of the prescribed wall, with the same agreement on both sides. All lower comparisons are strict. The two children expose points, the terminal edge has primitive length one and its mixed residue for any split of the nonanchor bits is the full matrix $`ab^\top`$ when $x$ has bank words $a,b$.

Conversely, on any relatively open wall patch where the terminal comparison switches with point children, its oriented jump is $`e_j-\mathbf 1_T`$ for some $`T\subseteq I`$. To be parallel to a correlation edge it must equal the oriented primitive difference since the singleton coordinate is one and all entries in a word are binary. The endpoint with $j$ on cannot have any other bit on. Its corresponding incident pair would give another positive entry. The other endpoint omits $j$. Thus the count is exact for this comparison. Lower-dimensional accidental intersections are excluded.

## A unit parity failure for every such wall

For $`n\ge3`$ fix two distinct nonanchor bits. On nonanchor fields use magnitudes four on singles and two on pairs with the signs prescribed above, except that the pair of these two bits has **opposite sign and magnitude one**. The target $x$ beats every other nonanchor word by at least three. A changed single loses four, all regular fields weakly favor $x$, and the exception can gain at most one. The price sum $`q=w\cdot p(x)`$ satisfies $`P=q+1`$ because exactly one field disagrees in sign. Keep the incident pairs below $-P$. At the integer price $`w_j=q`$ the same two words tie strictly above all others. The terminal comparison is strict and returns $`q+1`$. Strict margins preserve this mismatch of faces under small movements in the wall. The unit value discrepancy is at the specified integer prices.

This directly tests the additional quantifier one would need. Asking for one correct patch per anchored pair fails to distinguish even a single comparison. Asking that a fixed graph work **throughout** those walls defeats this control. It does not imply that a single gate must work throughout any wall.

## Changing representatives and the other controls

On either type of patch choose two distinct incident pair coordinates $u,v$. Both prices may vary below $-P$ in either order without moving the winning labels. In the allowed even addition take $`Q=\mathrm{conv}\{e_u,e_v\}`$. The representative on the $x$ side changes by $`2(e_u-e_v)`$ between the two orders, with the analogous shift on the singleton side. This already breaks uniqueness inside each of these open cones. At every integral price every lattice addition $`2Q`$ is invisible to parity, so it preserves both the success and the error in this test. No bound on the size of $Q$ is involved. Its circuit cost, when relevant, cannot be ignored.

* **Invisible terms.** For the [first control](../../../../SPRINT.md), the middle term of $`\max(0,t,2t)`$ is never strictly best. Every residue is present in the expanded padding, though all its generic slopes are even. For $`D\ge3`$ the formal residue support is the whole binary cube, where any nonzero difference has many representations. A Sidon argument requiring the inside property for that set loses its premise.
* **Matching.** In the published [disjoint four-cycle control](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/grid-faces/calls.md#an-exact-control-on-the-same-type-of-integer-grid), incidence vectors of independent cycle choices on two groups of components are additive. Four distinct corners have zero mixed difference. Correlation has a nonzero product of the two differences for every rectangle with distinct rows and columns. This is the step unavailable in the matching example. There is no general comparison lower bound for matching here.

## Evidence and attribution

All repository comparisons here use `c691460ccd4b460f8770211cf61912e67aab2ca0` on published main. The comparison and padding are from the sprint. The contribution tested here is the exact anchored wall family, including a failing patch per wall. [Jukna's inside-set condition, Theorem A](https://web.vu.lt/mif/s.jukna/tropical/sidon-inside.html) concerns the generated set in a Minkowski circuit. The example with residues does not refute that theorem. Priority is open.

[Exact replay](walls.py) checks dimensions 3 through 9, all 508 anchored pairs, 1,016 good and 1,016 bad prices after changing the representative, and 694,944 strict third-word inequalities. The script only checks prescribed prices, supports and gaps. [Lean](Patches.lean) checks the equality with the positive sum, strict loss for a distinct nonanchor support, loss through one penalized pair and the unit error from one exceptional coordinate. The application to word supports, converse jump, perturbations and even additions are hand arguments. Lean 4.19.0, sibling Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero. The four printed declarations use only `propext`, `Classical.choice` and `Quot.sound` collectively.

```sh
t=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-construct
python3 -B "$t/walls.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Patches.lean")
node graph/github_math.cjs "$t/walls.md"
```
