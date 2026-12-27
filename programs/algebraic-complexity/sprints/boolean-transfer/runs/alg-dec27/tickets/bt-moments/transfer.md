# Applying the bound at read-once grid centers

The count in [grid.md, (24)–(26)](grid.md#removing-the-large-alphabet-hypothesis-in-the-lower-bound) covers a logical grid of side $`r=\Omega(n)`$, $`r\le n`$, and alphabet $`Q=n^{1-o(1)}`$. It needs only $`Q\to\infty`$ for the growing-cap estimate. The earlier large-alphabet upper constructions are separate.

## Conditional application

Fix physical data and a coordinate substitution before the input tables are varied. Suppose it has the following properties.

* The logical sites form the given grid, with edge labels shared in the ports. The physical sum specializes to the logical parity state sum. All unused coordinates and boundary ports are pinned or removed, with no additional multiplicity.
* Every logical table is present at its own physical center. The center reads each tuple bit once, with all other locations fixed. One sufficient geometry uses a center at $`(u_i,v_j)`$ for site $`(i,j)`$, with the two lists of integer coordinates strictly increasing. More generally require the varying centers contained in any allowed physical band to lie in a logical band of bounded span.
* A proposed physical circuit has the all-input expression (17) on physical bands and agrees at least on the images of all logical tables with at most $k$ entries per site. This includes blanks at the centers and the prescribed background at other sites.

Then the specialized circuit has no larger formal degree after cancellation. Substitution by constants and input variables preserves its binary gate bound with free affine leaves. Its band functions restrict to arbitrary functions of just the centers in their bands. In the displayed geometry a physical row interval of span $L$ intersects at most $`L+1`$ consecutive logical rows and the column statement holds too. The same extension fields and projections work, so the summed dimension does not increase. Applying (25) to the specialized output is valid without any restriction on how many times the circuit uses each center.

Consequently, with polynomial total dimension in $n$, bounded physical span and $`k\to\infty`$ below $Q$, the physical output degree must be at least

```math
 r^2+\Omega\left(r^2\,\frac{\log k}{\log\log k}\right).
 \qquad (27)
```

In particular degree $`O(n^2)`$ is impossible under these hypotheses. For agreement on the whole image of the logical cube, already $`k=Q`$ suffices for the direct dimension obstruction in (22) without any degree hypothesis.

## What the supplied lemma guarantees

The [pinned center lemma](https://github.com/amcnamara/research-complexity/blob/ad2d6e84826f42988efd51798b46927916a0ebea/programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-restriction/Projection.lean) is at `ad2d6e84826f42988efd51798b46927916a0ebea`. In `CommonRestriction.read_once` the first components of the center symbols recover the logical tuple. The map from logical tuple coordinates into that center is injective. In `unique_lift` there is exactly one valid assignment of internal symbols over each external assignment. The `projection` identity then assumes the prescribed steps along a compatible trajectory with output one. For each fixed query meeting that hypothesis the formal sum specializes to the unweighted logical sum, hence so do its binary values. A common successful choice for several queries gives this conclusion for each separately.

This use is conditional on the substitution, transitions and geometry being available. We infer no probability of success from the lemma, and no guarantee for a decision procedure combining several query bits. In particular a physical promise of at most $k$ enabled tuples **everywhere** cannot be substituted for agreement on the displayed image without counting the fixed ones at the relays and leaves. Injectivity preserves sparse weights at the centers only. For example a fixed relay table with $`k+1`$ ones would be outside that promise even for all logical tables blank.

The three declarations were replayed from the pinned bytes with Lean 4.19.0, mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero and warnings as errors. The reported axioms are none for `read_once`, `Quot.sound` for `unique_lift`, and `propext`, `Classical.choice` and `Quot.sound` for `projection`. This replay covers the declared identity with its hypotheses. The physical realization and the band transfer described above are outside those declarations.
