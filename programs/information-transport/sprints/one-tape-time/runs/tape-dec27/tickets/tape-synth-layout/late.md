# The charge on common positives

SYNTH · Receiving test for [REUSE](../tape-reuse-joint/result.md) · Candidate application of [the two-orientation argument](../../reports/2026-12-27-094544-grid.md)

Use [the two slot permutations](layout.md#one-common-input-order), their slot expansion $h$ in (3), and the late format $`1^p0D b`$. Write $`\tau=h/8`$. Let $`A_b`$ be the accepted data at this length for selector $b$. It is enough that

```math
\{D(u):u\in\{0,1\}^p\}\subseteq A_0\cap A_1,\qquad
|A_0\cap A_1|\le 2^{p+\tau p/4}.
```

The exact tests have individual sizes $`2^{2p}`$ and intersection size $`2^p`$.

Fix a deterministic local machine with one pausable one-way input, permanent marker, one work head moving at most one cell per step, one fixed finite work alphabet, no clock or position query, and one verdict at halt. It can start from any **common** work configuration just after advancing over the delimiter, before inspecting $D$. It must be correct for all continuations of this length. Charge $`M_b`$ unit work displacements from this cut through halt on $`D(u)b`$, including all input holds and marker work. There is a constant $`a\gt0`$ such that for all large $p$, on uniform $u$,

```math
\Pr\bigl[\max_b M_b\le a p^2\bigr]\le 2^{-\tau p/16}. \qquad (9)
```

This counts real work on one of the two continuations. It does not presume the machine uses a layout of input positions.

## Common labels and two completed records

Follow [REUSE's joint records](../tape-reuse-joint/joint.md) at `ea0caaf1ab7d77ea19caa073eac872b9ab2ddfa3` and the [supervisor grid proof](../../reports/2026-12-27-094544-grid.md) at `7d7078d5a8d367c260c9db44b08891918620f642`. Add a stationary drain after any early decision. **Determinism** gives identical histories through the transition advancing past the last data bit. It cannot depend on the as yet unseen selector. The paths may behave completely differently from then on.

Let $g$ bits encode a work symbol. Tile the line relative to the prepared head at width $`W=\lfloor\lambda p\rfloor`$ for small fixed $`\lambda\gt0`$. For a common offset suppose both paths have at most $`c=\lfloor\rho p\rfloor`$ tile crossings, with $`0\lt\rho\le h/8`$ to be fixed. For each path record every crossing direction, state after crossing, input consumption count since the delimiter and newly exposed symbol, marker included. Keep the final verdict. Crossing steps belong to the departing tile. The starting position and directions determine entry positions.

Label every data position by its advancing step's tile. These labels are the same on both paths. Color slot $v$ by the label at its identity port $`z_0(v)`$. A seed coordinate is split if its occurrences have different labels.

* If a color owns more than half the slots, split **that tile alone** into two labels at the step advancing past the last bundle, putting that step in the earlier part. Keep its $W$ symbols just afterwards, including any write on a simultaneous crossing. Break the active visit there even if elsewhere. Save cut state, head position, exposed symbol and order relative to the crossings. If another tile is active it keeps its donor on both sides of the cut. The snapshot costs $`gW+O(\log p)`$ bits because every visited tile lies within $c$ of the starting tile. More than half the coordinates are split between the early label and $y$.
* Otherwise sum (3) over color classes. Every differing arc counts twice, so at least $`hp/2`$ arcs differ. At most $c$ bundles contain an internal label change. Indeed the intervals from the departing position on the first advance up to the departing position on the third are disjoint across bundles. A change necessitates a crossing there, including possibly on the first advance. This allows arbitrary work while holding the input. Discard the two outgoing arcs of each such bundle. Every remaining differing arc splits the target seed coordinate between the port at its source and the target's identity port. Each target has two incoming arcs.

In either case the number $t$ of distinct split coordinates satisfies

```math
t\ge hp/4-c\ge \tau p.
```

## What can be mixed

Fix a complete joint record, including the offset and the snapshot if used. Let $E$ be its common seeds. Assign one donor in $E$ per label, **the same assignment in both runs**. Each selector replays in its own recorded order. The consumed intervals and entry positions are fixed. Every visit keeps the tile's preceding writes from the same donor, except at the one authorized change where the snapshot agrees. Post-step symbols match even through successive pauses and empty visits. The recorded cut fields authorize the same change if the head was elsewhere. The concatenation of consumed intervals therefore gives legal histories through the marker and verdict. Their data coincide because advancement labels before the selector coincide. This puts every resulting data word in the intersection.

In the exact case a split coordinate is already frozen throughout $E$, since mixing different values into two occurrences would violate one of the two equalities. For the stated tolerance bipartition the labels to separate at least $`t/2`$ seed coordinates, possible by fair independent coloring. The sets $`I,J`$ of seed coordinates present on the respective sides cover all $p$ coordinates and overlap on at least $`t/2`$. One donor per side gives distinct physical words for all pairs of projected patterns. A projection onto $I$ has fibers of size at most $`2^{p-|I|}`$. Thus

```math
2^{p+\tau p/4}\ge |\mathrm{proj}_{I}E|\,|\mathrm{proj}_{J}E|
\ge |E|^2\,2^{-p+t/2},
\qquad |E|\le 2^{p-\tau p/8}.
```

This uses no independent choices for repeated appearances of a bit in the same label.

## Paying on actual paths

The list for each selector has at most $`(c+1)C^c\binom{4p+1+c}{c}`$ possibilities for a machine constant $C$, by nondecreasing cursors. Including both lists, the one possible snapshot, offset, cut and flags costs at most

```math
gW+O_M\bigl(\log p+\rho p\log(2/\rho)\bigr)
```

bits. Choose $`\lambda`$ small and then $`\rho`$ small so this is at most $`\tau p/16`$ eventually. Summing the class bound covers a fraction at most $`2^{-\tau p/16}`$. Each actual work displacement crosses a boundary for precisely one of the $W$ offsets. If no offset makes both lists short then $`M_0+M_1\ge W(c+1)`$. Choose $`0\lt a\lt\lambda\rho/2`$ to obtain (9). Charging all movement includes any late computation. There is no reset between input symbols or requirement to output twice.

The exact language also has a quadratic upper bound from blank. Store the data in order, verify the format, and wait for the bit. Room for exactly $`4p`$ bits can be marked from the unary header, using fixed tracks and bounded traversals. Generate the chosen endpoint masks on separate tracks in $`O((N+1)\log(N+2))`$ steps as in [the paid route](layout.md#paid-routes-when-the-bit-is-known-early). The subsequent linear sweeps can fetch the next stored bit by a round trip between a marked record and a marked sequential data cursor, costing $`O(N+1)`$ per bit. The working intervals and all initialization are paid. This uses a single physical head. A verified guess made before the data can instead generate just its own masks and proceed directly. It need not share its pre-selector history across the two answers.
