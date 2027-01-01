# What a single dictionary has to cover

**GLUE · [slack](../../../../../../OBLIGATIONS.md) · candidate, unrestricted verdict open.** Fix the [direct price family](../../../../MODEL.md) and its zero winning word. A factorization on the union of the **final** closed cell vertices is exact by interpolation. This includes all columns at ties. A proposed saving by paying on the original cells and adding a body to support the payment fails. The added body can create an exponentially expensive cell, even when all of its losing columns were included at every original vertex.

## Results in order of scope

| Scope | Conclusion | Evidence |
|---|---|---|
| All mixtures, arbitrary redesign | $`B(n)\ge(4-o(1))r^2\log_2 r`$, where $`r=\lfloor n/12\rfloor`$. At polynomial joint width the negative deficits alone and the joint factors each pay at least $`(2-o(1))r^2\log_2 r`$. | [Incomparable negative winners](blocks.md) and [support ranks](orders.md) |
| Every simultaneous dictionary | Either $`b=\Omega(n^3/\log^4 n)`$ or exponentially many disjoint simplex faces acquire nonpure cell vertices. This rules out the proposed saving by using only original mask prices as cell vertices. | [Private pairs on marked triples](simplex.md) |
| Negative winners determined by mask means and $`MW`$, where $`M=\mathbb E aa^\top`$ is the second moment of the mask and $W$ has at most $`(r-5)/2`$ columns | A single closed cell needs width $`(3/2)^r`$, even with just its defining negative vertex in the columns. There is no bound on the cost of the negative lift in this implication. | [Identical observations](fiber.md#common-projected-moments) |
| All mixtures of moment rank at most $d$ | One body and dictionary cost $`D\,2^{O(d^2)}`$, polynomial through $`d=O(\sqrt{\log n})`$. This includes every simplex supported on at most $d$ masks. | [Binary patterns in a basis](patterns.md) |
| Guarded uniform cross pairs and correlated selector choices | A common $`O(D\log D)`$ payment survives factorially many disjoint negative winner lists at fixed label frequencies. For a variable pair distribution supported on one edge a cubic common-vertex charge falls to $`O(D)`$ with changing winners. | [Shared comparisons](guards.md) and [edge payments](pairs.md) |

Here $`D=n(n+1)/2`$. For the first row the two costs are separate summands in $B$. No overlapping support ranks have been added. The lower bounds permit arbitrary signed changes to certificates preserving nonnegativity and every entry. The [transfer and layout checks](cells.md#which-finite-test-is-exact) include unbounded fibers and the fixed-order scope. The counting bound is derived within the table itself.

## The failed extension

Start with a [dyadic body](cells.md#one-frequency-all-its-optimizer-cells) that changes winner on every edge of the price polytope. Every original cell vertex uses at most two masks. Add the rank-two body from the fourth row. At total negative lift cost $`O(n)`$ the sum admits a common width $`O(D)`$ on **all** original cell vertices with its own actual deficits. Yet the new vertices of just one of its cells require at least $`(3/2)^r-O(D)`$ factors by [the projection bound](fiber.md#a-supplement-that-fails-on-its-own-new-vertices). Repricing the old list and counting the two lifts therefore cannot justify the desired global interpolation.

The next useful test is a body whose winners genuinely use many unrelated pair readings, which subdivides the marked simplices. To improve the unrestricted lower bound, one must charge those new rows to distinct indices or force a hard cell without the projection hypothesis. For an upper bound the same body and all its actual columns must survive the final subdivision. Merely counting scalar formulas or changes of winner is insufficient by [the interval separation](cells.md#a-count-that-cannot-be-charged-to-width) and the fifth row above.

## Verification

Each linked note gives its proof, source comparisons, command lines and limits. Eight exact Python replays passed, along with 47 Lean axiom reports using only standard axioms. The complete counting, geometry and asymptotic conclusions remain hand proofs. The [independent review of the earlier profile test](../om-check-patterns/review.md) at `ed91402ecaccf0d4e955e51fd655cd6822818b95` concerns that input alone. Independent review of these results and priority remain open. No statement here gives a class conclusion or a positive result for prices beyond the specified mixtures.
