# How soon can the old intervals be cleared?

**Strengthening of [the common-interval theorem](return.md#result).** Count internal unequal neighboring symbol pairs in an interval at any step boundary. On the same hypotheses, there are constants $`\theta,\lambda,\kappa\gt0`$ and a common collection of $`\Omega(D/B)`$ disjoint intervals of length $`\Theta(B)`$ with these properties on **each** listed continuation.

* In each interval the blocks, edits and crossings in the theorem are already witnessed by the first instant after or at the cut with at most $`\theta B`$ unequal pairs there, or by halt if the interval never becomes that simple. The crossing count includes any move on the step producing that configuration. In particular this local observation requires $`\Omega(B^2)`$ later internal moves in that interval.
* The machine must make more than $`\lambda DB`$ later moves. At **every** instant up to and including that many moves there are at least $`\kappa D`$ nonblank sites inside the common intervals. The intervals still carrying these symbols can change with time and with the continuation. The statement includes stays, excursions in fresh space and configurations before marker arrival.

The sparse stopping idea follows [the supervisor's weighted return argument](../../reports/weighted-returns.md#two-records-for-an-unmarked-tile) at `fe7179d28968a451b208a3bdc72169903355d5ed`. That result treats a pair on a different field source. Here the stop is defined by **changes between neighbors**, and we need to combine the sparse snapshot with several types of local substitution in one tile, starting before the payload.

## Truncating the tile record

Work from the outset with the modified records in [the physical bound](return.md#describing-the-cut-in-a-tile). Keep the same slicing, translate, flagged tiles, labels by worst future and full-domain products. As there, omit the final owners of tiles that contain a later advancing departure or the halt location for any listed path. This guarantees stationary interior visits. It costs only $`o(D/B)`$ groups, including when the suffix is long. Apply the local observation independently in each remaining tile and on each path. The cheap edges and later edits for the block classification now count only through that tile's observation. No stopping instruction is given to the machine.

If the observation runs to halt without becoming sparse, keep exactly the original later record. Otherwise set a sparse tag and give the **entire** tile at the first sparse instant. For $r$ unequal pairs, store the first symbol, the number and rank of the $r$ internal change positions and the successive new symbols. With $`w_0=\Theta(B)`$ sites and $g$ bits per symbol, the cost is at most

```math
O(n)+g(1+r)+\log_2\binom{w_0-1}{r}
=O\big(n+\theta B(g+\log_2(1/\theta))\big)
\qquad (0\le r\le\theta B).
```

Use the empty subset for $r=0$ and take $`\theta`$ sufficiently small. The bound follows from $`\binom{w_0}{r}\le(e w_0/r)^r`$ for positive $r$. The sum over owned final portions still fits the arbitrarily small budget in [the count](return.md#a-different-comparison-for-each-label) by (1) there. Fix the other constants for half the budget, then choose $`\theta`$ for the other half.

For a sparse tag we can replay **all exterior cells by the reference** from the cut. Constant blocks, remainders, endpoint cells and blocks of the third kind already have exact initial symbols in the record. In an unedited block the donor made no changes up to its own observed instant. Its cut symbols therefore equal its sparse snapshot there. The reference has the same snapshot and the same no-edit tag. Thus those cut symbols also agree before replay. No partial passage through an unedited block needs to be inferred from an exit relation.

For the middle between cheap edges use the donor's visits up to its own observed instant. They match the reference interfaces through the reference observation. If the head is inside the middle at the stop, include the one possibly interrupted last visit, giving its final relative position, state and held symbol. Allow a zero-step fragment on entry. This costs $O(n)$ extra bits. A visit that exits uses the usual ports, including when that departure produces the sparse snapshot. If the observation ends outside the middle there is no interrupted middle visit. The cut head starts outside the entire tile. A stop right at the cut requires no visits.

At the reference observation the middle has the donor's observed contents by local replay, hence exactly the reference contents by the snapshot. The exterior is already running the reference. Resume the reference throughout this tile, with the matching position and state if the observation interrupted a visit. Continuations may spend different amounts of time inside matched visits. The handoff is at the specified interface on the reference path, with no elapsed time sent. Other tiles can still be following their own records. A move writes only its departure site, so landing at a neighboring changing region creates no conflict. There is no need for the hybrid to reach its **own first** sparse instant there. We only need a legal accepting hybrid.

This proves the same substitution and product bounds with the smaller observation periods. The bit-string count for short records still gives $`2^{-\Omega(B)}`$ exceptional original seed mass. If using both versions together take the union of their two exceptions.

## Simultaneous retention

Take at least $`c_1D/B`$ common good tiles, each with at least $`c_2 B^2`$ internal unit moves by its local observation, for fixed positive $`c_1,c_2`$. Use only moves on internal block edges. By any time with at most $`\lambda DB`$ moves after the cut, at most $`(\lambda/c_2)D/B`$ tiles can have reached their observations, by disjointness. Choose $`0\lt\lambda\lt c_1 c_2/2`$. Halt is impossible by that time. The remaining tiles each have more than $`\theta B`$ unequal pairs. A nonblank site accounts for at most two such pairs. Thus $`\kappa=c_1\theta/4`$ works. This is a lower bound on simultaneous occupancy during one run. It does not assert that any particular symbol must survive unchanged, and it cannot be added to the work-move count.
