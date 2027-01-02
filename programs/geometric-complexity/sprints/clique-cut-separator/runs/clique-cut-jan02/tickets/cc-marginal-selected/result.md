# Choosing one law still leaves a cost for sharing it

MARGINAL · [cover](../../../../../../OBLIGATIONS.md) · author candidates for [the registered signed grid](../../../../MODEL.md). The decision is negative for the selected-law interfaces below. Their required cost exceeds every quasipolynomial. The unrestricted price remains open.

A private block sees all decoded pairs and a common vector $w$, and may use arbitrary private real variables. At every required encoding **one** genuine law has to give a simultaneous feasible $w$ by its true unordered inclusion masses, or even by any prescribed affine statistics of that law. At forbidden encodings **every** vector must fail. No other feasible point has to be interpretable as a law. The cost is the number of inequalities. When the private description is allowed to change freely with a specified local bit pattern, also charge one per block. All lower bounds hold for arbitrary real coefficients and nonuniform redesign.

| Additional access in each private block | Candidate lower bound | Proof |
|---|---|---|
| One complete raw edge | $`\exp(\Omega(r))`$, already for two masks at one mass | [Condition on one edge](edge.md) |
| Up to $`r/(128\log_2 r)`$ raw edges | $`\exp(\Omega(r))`$ | [Preserve readings and average sparse rigid inputs](thin.md) |
| Up to $`r^{2-\delta}`$ raw edges, plus arbitrary direct rows on all bits and $w$ | $`\exp(\Omega(l))`$ for $`l=\lfloor r^{\delta/27}\rfloor`$ | [Rigid states](states.md) and [the dense price estimate](dense.md) |
| The same graphs and up to $`l^{1/4}`$ fixed linear readings of all bits **inside** each private lift | $`\exp(\Omega(\sqrt l))`$ | [Carry intervals](band.md) and [simultaneous affine predictions](sketch.md) |

Here $`0\lt\delta\le1`$ is fixed. In the last two rows one can instead take $`l=\lfloor r^{1/14}\rfloor`$ if each raw graph is covered by at most $`l/32`$ labels. The extra linear readings enter affinely, with no free branching on their values. The central exact cone description costs $`\exp(O(r))`$ and works on the full grid.

## What changed

At `40d790857fd93590e367000b2fee15cab73212bc` the [earlier obstruction](../cc-marginal-coupling/coupling.md) required validity on every generating measure. Its [ten-label countertest](../cc-marginal-coupling/choice.md) can indeed encode bits by selecting the measure in its boxes. On those examples there is a paid polynomial branch. The simulation on the wider embedded grid still has to pay for a supplied separator. The ordered construction uses additional information unavailable here.

The obstruction here uses other required inputs. Two-mask laws are forced by the pairs. For one observed edge, conditioning any measure on presence or absence and taking independent samples from the two classes gives an exact average of these rigid inputs. Thus a block has to admit the desired vector even when completeness at the comparison input selected another measure. The argument works **separately** in each block, and all the resulting comparisons use the same signed vector at the eventual forbidden input. Larger observations require preserving more entries during averaging. The last two bounds only need rigid examples of support $`O(l^{24})`$ at one integer mass.

An ordinary paid union of $`O(r^2)`$ fixed choices of two distinguishing labels handles every two-mask input in polynomial size. Its freely shared scaled input copies matter. For polynomially many polynomial-size one-edge blocks the necessary number of freely chosen shared real coordinates beyond the true statistics is $`\Omega(r/\log r)`$ [without dense rows](thin.md#extra-unrestricted-shared-coordinates), and still $`\Omega(r^{1/56})`$ [when arbitrary dense direct rows can use those coordinates](sketch.md#freely-chosen-switches). This last result addresses switches within the same polyhedron as the private choices. The argument stops when the blocks have too many joint observations or too much freely shared information. In particular an unrestricted private lift reading the whole input escapes.

## Checks and review priority

Start independent review with [the two-mask conditioning and transfer](edge.md#why-selection-disappears-at-one-edge). For the strongest statement check that the [weighted placements](states.md#weighted-placements-and-averaging) recover the entire law, the [background](band.md#spacing-and-stability) keeps each relevant carry distribution away from the endpoints, and the [affine predictions](sketch.md#affine-prediction-on-the-moving-edges) permit one lift per common column before the unfrozen row is known. The [failed level construction](states.md#weighted-placements-and-averaging) explains why recovering the old pair vector alone would be insufficient.

The [control replay](edge.md#common-controls-and-checks) covers the equal-pair parity laws, the $t=2$ tie, losses $`-2^{-b}/8`$ through near the field limit, the free $t=5/2$ example and 393,216 cut readings on the earlier fixed-mass ties, defects and positive neighbors. Genuine ties are retained. The proof leaves the free gap alone and uses the original common winner and signed inputs with cancellations. The new controls do not turn coverage of these examples into full completeness.

All six Python replays and the sprint and earlier comparison checks passed. The six Lean files check 21 supporting statements at trust zero. Axioms reported were `propext`, `Classical.choice` and `Quot.sound`. The main bounds are hand arguments. The linked notes give commands, primary-source comparisons and coverage limitations. Priority and independent review remain open. No algorithm for the unrestricted problem, uniform upper bound from a simulation, or class conclusion follows.
