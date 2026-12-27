# Many different physical boundaries on the selected rejection

There is a stronger result for **one designated cut per input**, including marker arrival. This section takes the original literal condition of [the trace bound](trace.md#what-counts-as-an-eligible-cut), with pins but without the optional extra product. The cut may follow unbounded genuine preparation. Fix the cut rule and machine, and use the same $P,U,M,k,i,w$. Allow any valid names, weights and pinned literals. Let $`1\le a\le Q/n^2`$ be an integer upper bound on the number of copies per row. The code pairs and placements can be chosen for the target as long as item 3 holds with the **one designated configuration** on each comparison input.

Fewer than $`2^{M-Z/32}`$ negatives in the ambient cube qualify for that layout but fail the following assertion. On the actual rejecting continuation after the cut,

```math
\text{at least } Z/1024 \text{ distinct physical edges each have at least }
u=\frac{w}{2^{18}i a}
\text{ crossings}. \qquad (6)
```

For fixed machine and bounded copies these counts are $`\Omega(Z)`$ and $`\Omega_{\mathcal M,a}(Q)`$. Each unit move crosses just one edge. This conclusion cannot be paid by computations far away that cross only a few boundaries often. A separate version below removes the copy bound for **total** moves.

## Two extreme runs determine a common representation

Group the alleged failures by named rows, weights and actual pins as before, at cost less than $`Z/128+o(Z)`$ bits. Their common domain of comparisons is the whole slice with those pins. Put the head at relative position zero separately on each input. The designated configuration of a given comparison word is now the **same** for all targets in this group. The states agree. If it is terminal there is no tape dependence on the continuation, and every comparison must already reject. This is impossible by [the literal bound](https://github.com/amcnamara/research-complexity/blob/cb1f05a645d0f8c70f54a65a6ac82886f7181211/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-witness/literals.md#every-small-restriction-has-a-cheap-positive-completion), since fewer than $Z/10$ positions were fixed.

Each remaining run scans an interval containing zero, using the positions **before** its steps. A final landing without another inspection imposes no condition on the landing cell. Take one target whose scan goes farthest left, another whose scan goes farthest right. On the negative half-line use the first target's interpretation of the cut tape. On the nonnegative half-line use the second target's. This provides one description valid on every scanned cell of the group for **every comparison input**. Indeed in the applicable half-line the chosen extreme run scanned that position, so its exterior symbols there are fixed by the pins, and its strips are literal functions with the promised codes. Both predictions refer to the same designated configuration. No joining of different tapes at different times is permitted.

The combined description uses at most $2a$ copies per row including partial copies. Only strips straddling the origin could be cut, at most one per extreme. The order of all strips and their positions, even if astronomically far apart, are fixed **within this group**. They need no index in the next partition. The group chooses its two witnesses once. This step allows the original target interpretations to differ.

## Spend only crossings of lightly used edges

In each alleged failure color internal strip edges of this common representation by logical coordinate modulo $w$ as in the trace proof. Call a physical edge heavy when it has at least $u$ actual crossings after the cut, including a possible final landing. By hypothesis there are fewer than $`Z/1024`$ heavy edges even counting those outside strips. Some color has fewer than $`Z/(1024w)`$ heavy edges.

Use that shift. Keep the blocks touching logical row ends or wrapping, those containing the start or final head in any copy, and any blocks cut at or touching the origin in the two half-strips. Also keep **both** blocks incident to each heavy strip edge of this color. Keep each such block in all its copies. This preserves at most
```math
(3k+6)w+2Z/1024\lt Z/32+Z/512
```
literal bits. Mark the kept logical blocks by a bitmap. Give the shift and all block weights. These labels use $`o(Z)`$ bits. The cost for fixing the actual *values* of the kept blocks will be paid after grouping.

For every other block, every visit in any copy enters via a light edge of the selected color. The number of potential boundaries of that color is at most $`2akQ/w`$, counting a partial strip as full. Even allowing two visit charges per crossing, the cost of side and state histories at $5i$ bits per visit is at most

```math
5i\cdot2\cdot(2akQ/w)u\le680 Z/2^{18}\lt Z/256.
```

The list delimiters for all copies cost $`O(akQ/w)=o(Z)`$. Give even the empty lists in common spatial order. Neither the number of exterior moves nor the locations of their extrema are sent. A strip entry made by a final halting step is harmless because its logical block is kept.

Hence there are at most $`2^{Z/32}`$ groups with these histories. If the alleged failures number at least $`2^{M-Z/32}`$, one group has at least $`2^{M-Z/16}`$ members. Fix the kept block values by a most frequent choice. The resulting log size is at least $`M-(1/16+1/32+1/512)Z\gt M-Z/5`$. Form the product of surviving block projections. The [visit replay](trace.md#why-a-large-group-would-reject-a-product) works with the common interpretation in the span actually used. The kept regions include the start, the last head and any incomplete blocks. Later work in regions outside the scanned span is never needed. The product would reject a YES by [the circuit estimate](pieces.md). This proves (6).

If the profile has one prescribed physical layout throughout, use that layout on both halves. One can then count just its internal strip edges in the hypothesis of failure. With different possible interpretations the unconditional assertion (6) refers to physical edges of the actual tape.

## Arbitrarily many copies for total movement

Keep one cut rule and the literal pins, and suppose instead the continuation makes fewer than $`T_i`$ moves from (4) with any finite number of disjoint copies. Include the extrema of the **scanned** interval and terminal relative position in the initial grouping. This costs $O(n)$ bits. Now a single member's strip interpretation works on the whole common scanned interval across all comparisons. No placement cost or list of unvisited copies is needed.

Use the shift with fewer than $`T_i/w`$ crossings as in (4). For complete blocks away from the starting and terminal cells the scanned interval determines exactly which copies are visited. In spatial order send those lists alone. Each has at least one entry, so even with one extra delimiter per visit the cost is at most $`12Z/4096\lt Z/256`$. The retained-block and group bounds are then smaller than those just used. The same product contradiction proves the count $`2^{M-Z/32}`$ as a strict upper bound in this variant as well.

[Span.lean](Span.lean) proves the two-extreme description for constant and literal site functions over an arbitrary common comparison domain, and the least heavy-edge count over shifts. Lean 4.19.0 reports `propext`, `Classical.choice` and `Quot.sound` for both lemmas. The passage from trajectories to the interval hypotheses, the price and the replay argument are by hand.
