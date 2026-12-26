# Opposite copies can be forced

The proof of [the distributed lower bound](patterns.md#how-many-old-vertices-can-a-set-of-physical-sites-certify) fixes **frequent** links one pair at a time. A consistent global pruning to one link per input would have been stronger. The following fixed placement rules it out, even if the constants could all be redesigned after pruning.

## A four-vertex block

The old vertices are numbered zero through three. Use six physical sites numbered zero through five, with these twelve distinct links. Each pair of digits denotes an unordered pair.

| Old pair | First link | Second link |
|---|---|---|
| 01 | 05 | 45 |
| 02 | 14 | 35 |
| 03 | 13 | 01 |
| 12 | 24 | 03 |
| 13 | 15 | 34 |
| 23 | 02 | 04 |

For a set of physical sites read every old label occurring on an induced link. All sixteen old subsets have representations that read exactly their internal pairs. Use the empty site set for zero or one old vertex, the first link's ends for an old pair, and all six sites for all four old vertices. Here are the remaining cases.

| Old triple | Site set | Physical link reading 02 |
|---|---|---|
| 012 | 035 | 35 |
| 013 | 015 | absent |
| 023 | 014 | 14 |
| 123 | 034 | absent |

In fact **every** site set reading exactly the pairs of 012 must include 35 and exclude at least one end of 14. Every site set for 023 must include 14 and exclude at least one end of 35. The triples share old pair 02 but force opposite copies.

There is a separate obstruction even if all unused copies are replaced by constants. Select one link per old pair. For each triple form the union of the ends of its three selected links. If this union induces a fourth selected link, the [one-use closure test](https://github.com/amcnamara/research-complexity/blob/44bed9ec20d5e1bd5522379771bcb93997a88a14/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-promises/placement.md#the-incidence-test) fails. Across all 64 selections the counts satisfying exactly zero, one, two or three of the triple tests are respectively 10, 31, 22 and 1. None satisfy all four. This tests only the retained links, so changing constants cannot repair the failure. The same old triples can be enforced inside large old cliques with all other members outside this block.

## Realization and number of choices

Take $`g=\lfloor v/12\rfloor`$ disjoint blocks on the old vertices, and give each its own six sites. For every old pair outside the internal pairs of the blocks use two ordinary copies, each on its own set of $v$ physical sites representing individual old memberships. In each copy use the corresponding link. For this example require these indicated positions to be eligible, for instance take $U$ complete.

Use the [addition and padding construction](patterns.md#native-threshold-shift-and-selector) for a $k$-set $S$ with $`k=\lceil v/2\rceil`$. For each block add a part of sixteen records, one per possible intersection of $S$ with the block. Its record assigns the four old membership bits accordingly and six new bits prescribing the chosen site set in the tables. Each of the six site parts offers its actual site requiring its bit high or an alternative requiring it low. As before use compatibility on shared bits and put the variable links between actual sites. A transversal therefore tests exactly all labels inside $S$ and no others. Conversely any clique on $S$ supplies a transversal. The true labels tested by two links still require just the same input bit.

There are at most $`37v+4v+28g\le44v`$ vertices before padding, so $`V\ge64\cdot44v`$ suffices. The graph preserves HC everywhere. The weight is shifted by the very same doubled rule because all $`2n`$ positions have a variable label whether or not a particular clique uses them.

For the lower count, include all $`4g`$ vertices in the free test set of [the pivotal family](patterns.md#pivotal-tests-varying-many-labels-at-once). Within every block independently use 012 or 023. Fix the remaining free bits. Each of these $`2^g`$ old inputs has a unique $k$-clique. In any accepting physical clique the induced links within every block read exactly the interior pairs of its triple by (2). Thus on the $g$ shared pairs 02 it must use the specified vector of copies. A fixed vector can support at most one input from this family. In particular $`2^g`$ distinct vectors are necessary even if the physical clique itself can be chosen separately for every input. This counts simultaneous choices inside a **single** projection. The exhibited graph realizes them at linear enlargement and pays no circuit duplication per vector.

These two separations concern the prescribed placements. Moving the links to fresh positions in a complete eligible graph would allow straightforward one-use placement.

## Verification

[Switch.lean](Switch.lean) verifies the site table, both forced choices over every site subset and failure of all fixed selections. It uses the least significant bit for vertex zero and reads the six old pairs in the first table's order. On Lean 4.19.0 with the [same Mathlib pin](patterns.md#verification-and-comparisons), `decide +kernel` reports just `propext` for each theorem. [switch.py](switch.py) recomputes the histogram and opposite choices with sets. The native construction and the repetition count for $g$ blocks are hand deductions. Replay from this directory with the built project at `mathlib_project`.

```sh
python3 -B switch.py
file="$PWD/Switch.lean"
(cd "$mathlib_project" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
