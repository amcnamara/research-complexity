# Grouping intact chunks across many orders

**REUSE · candidate.** Use the [model and packing](base.md#model-and-shared-packing) and binary logs throughout. A chunk is a fixed nonempty consecutive interval of physical positions within one slot. Choose $`B`$ pairwise disjoint chunks before seeing the seed or the machine. The same set of seed coordinates can occur in several chunks. For some fixed $`\rho\gt0`$ and positive integer $`K`$, require

```math
\text{every }K\text{ different chunks together read at least }h=\lfloor\rho m\rfloor
\text{ distinct coordinates of }U. \qquad (1)
```

There is no requirement on what one or two chunks read. In particular two chunks can be identical.

Suppose $`B/K\to\infty`$. Let $`\lambda=\lceil\log(2+rm)\rceil`$. For **every** fixed $`X`$, every valid free preparation before the suffix and all sufficiently large lengths, except for a fraction at most $`2^{-\lfloor h/8\rfloor}`$ of seeds, a single accepting run makes at least

```math
\Omega_{M,\rho}\left(\frac{m B}{1+K\lambda/m}\right) \qquad (2)
```

unit work-head moves from that preparation through halt. Even the total catalogue has $`\log|Y|\le D+12SH\le 3m`$ eventually. This is why no prefix exception is needed in (2). The [two-slot proof](base.md#two-slots) uses the sharper conditional count to see a smaller excess.

An accepting-path version holds for sound local guesses from the **same** configuration. For a machine guessing even before the cut, charge all its moves from the blank start instead, and take $`\lambda=\lceil\log(2+N)\rceil`$. The exception now covers seeds with **any** too-short accepting path. These claims need no imposed running time, bound on pauses, or intermediate answer. In both cases $`\lambda=O(n)=o(m)`$.

## From chunks to visits on one execution

Take one accepting execution per seed under consideration, choosing a shortest in movement if comparing paths. It suffices to consider executions with at most $`(rm)^2`$ moves since $`B\le rm`$. Failing a lower bound of the indicated order implies this cutoff for a sufficiently small implicit constant. The mixed paths used below have no cutoff. Let $`g\ge1`$ bits suffice for a work symbol. Use tiles of width $`W=\lfloor h/(32g)\rfloor`$. Choose a shift with $`WC\le T`$ for $`C`$ crossings and $`T`$ moves on this execution. Every unit move crosses for one shift. Tile locations are relative to the common starting head.

Assign each input position to the tile of its advancing step, before the move. Work after input ends is included. Discard chunks whose positions have multiple tiles. There are at most $`C`$ of these, since each contains a crossing between the old heads at its first and last advances and these time intervals are disjoint. A pause outside a tile followed by a return before advancing can leave a chunk intact.

Sort intact chunks by tile and then input position. Divide the list into $`G`$ full groups of $`K`$ chunks, leaving fewer than $`K`$ at the end. Thus

```math
B\le C+K(G+1). \qquad (3)
```

Cut a tile between successive groups within it by marking the advance past the last chunk of the earlier group. Treat leftovers as another group for making cuts. There are $`J\le G`$ marks, including any that coincide with crossings. A window consists of the visits to one tile between successive marks there, with the obvious initial and final portions. Assign it to the group of its intact chunks. Windows without such chunks and those for leftovers may stay with the reference run. Even when visits interleave, the order within one tile makes this assignment possible. In particular every full group controls all the advances in its $`K`$ chunks. The assignment also gives it every other advance in its windows, including any from discarded chunks. These extra positions only increase the number of distinct seed coordinates it sees.

A visit ends **with** the next crossing or mark. Include a last visit through halt, possibly empty. At most $`C+J+1`$ visits occur in total. For a full group record its own windows with the following fields.

* Include the shift, tile and window identifiers and the ordered visits in each window. At each visit give entry and exit controls, head positions, consumed counts, currently visible input symbols at both ends and event flags. Positions include the landing cell on departure. Use a separate halt flag. Include pauses and visits with no advances.
* For a window following a mark, include the incoming tile contents just after that mark. For a window ending at a mark include the updated contents as well. The initial contents of an unmarked first window are common. No snapshot is needed where this tile is never used later.

A group record fixes the physical positions it consumes and therefore the seed indices seen there. The mark count is bounded by $`B`$. Positions relative to the starting head are bounded by the movement cutoff, and cursor counts by $`rm`$ or by $`N`$ for the blank-start comparison. All headers, visit fields and list lengths thus use $`O_M(\lambda)`$ bits apiece. Specify the window count, then visit counts within each, then the fields in a fixed format, with flags for the two snapshots. This is a prefix-free binary code for a **single** record at the fixed parameters. Across full groups, with $`F=A_M\lambda`$ for a sufficiently large fixed integer $`A_M`$, the lengths obey

```math
\sum_i l_i\le F(C+G+1)+2gWG. \qquad (4)
```

Every full group and every window listed has a visit. An internal mark needs at most two snapshots in total. No elapsed times or absolute start coordinates enter this price.

## Independent donors without a shared future

Range over all selected executions at the fixed prefix, including their chosen shifts. For each occurring full group record $`R`$, let $`S_R`$ be the distinct input patterns on its consumed positions among occurrences. There may be strong correlations between this record and other records of each donor.

Fix one reference execution. Select an arbitrary pattern in $`S_R`$ for each full group of that reference, using one witnessing execution per group. Replace just its listed visits, in the order of the **reference**, by the corresponding visits of its witness. Leave the other windows with the reference. The consumed intervals define the mixed input. Each chosen visit has the prescribed old head, state and cursor. Its tile starts as in the donor, either from the common initial tape, from the matched incoming snapshot, or from the preceding visit in the very same window. Nothing writes that tile between those visits. A departing move writes only its old cell and an ending mark supplies exactly the required outgoing snapshot. Both facts hold on a simultaneous crossing and mark.

A visit consuming $`[a,b')`$ sees that interval and possibly position $`b'`$. The exit symbol agrees with the reference and so does the next entry symbol. A string of empty visits at the same index propagates the agreement up to the visit that consumes it or to the permanent marker. This also works for unchanged reference visits. The last visit supplies the accepting halt. Thus induction pastes a legal accepting execution even if the donor visits occurred at different times, with different intervening visits elsewhere. In the blank-start version all pre-suffix positions remain the fixed prefix. The mixed execution need never recover the grouping rule.

Different pattern lists give different suffixes by disjointness and the fixed prefix. Soundness, including on malformed pairs and all other off-source inputs, gives

```math
\prod_i |S_{R_i}|\le |Y_P|. \qquad (5)
```

The compatible sets in (5) use only each group's record. Matching all records jointly could reduce the available choices drastically.

## Charging the distinct coordinates again

Fix a record $`R`$ **before** taking probability. On the original uniform $`U`$, each prescribed pattern on its positions has probability zero or $`2^{-d_R}`$, where $`d_R\ge h`$ counts distinct seed coordinates there. Duplicates need consistent values. The event that a selected execution has this record has probability at most $`|S_R|2^{-h}`$, with the original denominator $`2^m`$, even for adaptive records and a selection restricted to fast paths.

Set $`t=\lfloor h/8\rfloor`$. A record with $`\log |S_R|\lt h-l_R-t`$ occurs with probability at most $`2^{-l_R-t}`$. Sum over distinct records using the prefix code. Except on at most $`2^{-t}`$ of the seeds, **every** occurring full group is therefore large enough. This argument pays for the local records separately. It never multiplies the probabilities of seeing them.

For each remaining selected execution, (4) and (5) imply, writing $`Z=\lceil\log|Y_P|\rceil\le 3m`$,

```math
Gh\le Z+F(C+G+1)+(2gW+t)G .
```

Eventually $`F+2gW+t\le h/2`$, so $`Gh\le 2Z+2F(C+1)`$. Combine this on that same execution with (3) and $`WC\le T`$.

```math
W B h\le W K(h+2Z+2F)+(h+2KF)T. \qquad (6)
```

Here $`W,h=\Theta_{M,\rho}(m)`$, and $`B/K\to\infty`$ absorbs the first term on the right. This proves (2). The witness for the many crossings and for the many hard groups is one seed and one path, with all preprocessing after arrival and all later motion included.

## Relation to earlier records

The independent local splice, catalogue product and marginal probability charge have close predecessors in [Thistlethwaite, ``2–4](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L84-L173) and [Khanukov, v1.0.2, ``2–6](https://github.com/khanukov/mcsp-adaptive-splicing/blob/c98b0f6e4bee36ea14909ed381137e19aa0bcef6/paper.tex#L57-L185). The first uses small block projections, the second requires the projection price only on cheap records. See also the [version comparison](../tape-window/comparison.md) at `be8904f75b59f21cf2090cd195ea8581ce76433e`. Here a group can contain many tiles and many repeated coordinates. We require coverage only for a **full group across tiles**, use its distinct-coordinate count, and handle the final partial group by dropping it once. A pair of equal chunks can already violate joint uniformity on two chunks. This is a use of separate record prices consistent with the [joint entropy limitation](../tape-window-joint/joint.md) at `ef3909e55d7eb07fa088085c8a83b7cb22454ec9`. The product in (5) pays for one catalogue. It does not evade the [priced-interface ceiling](../tape-window/ceiling.md) at the version comparison revision.
