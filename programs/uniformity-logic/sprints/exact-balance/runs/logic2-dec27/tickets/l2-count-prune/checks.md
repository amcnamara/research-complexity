# Evidence and limits

## Finite controls

[ports_test.py](ports_test.py) imports the [pinned uncoloured port generator](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.py) after checking its digest. On three-by-two tori with arm lengths 11, 12 and 17 it checks every possible missing degree occurrence on directed connection walks, 6,192 tests including 432 missing branches. The decoder reads positions only on the other half when one is masked. It also checks 4,095 words of length through five after removing immediate reversals on the actual graph. All 123 zero words ended at their starting root. There were 384 returns of nonzero net displacement. These are tests of the geometry and the direction of the implication. The tori are deliberately short and need not satisfy the letter rules. The [previous ray check](https://github.com/amcnamara/research-complexity/blob/84c3739a5147a3fcb6eeacae11141b6fa589efd6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-orbits/local.py) also passed again at radii 6,930, 7,490 and 10,290, up to 342,079 vertices after a merger, with 5,040 distinguishable ordered matchings on fourteen centres.

[tables.py](tables.py) compares named extension sums, the orbit calculation and actual deletion errors in a finite radius-one fixture on six sites. One family is a true uniformly labelled perfect matching. Another assigns queries to four positions sharing spare neighbours in pairs, then names the surviving sites by injection. Use signed differences between normalized laws, mixing with weight $`1/4`$ on the latter. The fixture uses just one name class and two choices of comparison pattern. Prune answers with two centres sharing a neighbour. This particular filter is only for exercising the arithmetic.

All twelve deletions agreed with the visibility probability calculation by enumerating full named injections. There were 36 placement cases in the orbit calculation, 16 with the new centre already visible and two with more than one site in its automorphism orbit. Combining the signed differences before the absolute value changed the total variation in six comparisons. At the last level the observed error was $`5/48`$ before pruning, then $`2/55`$ with strict comparisons and $`1/11`$ with ties. The [three-class coefficient replay](https://github.com/amcnamara/research-complexity/blob/de79836ba4a894ce417ba13e5aaa143cc7e63e4f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-free/extensions.py) passed again on 1,292 fixed-winner rows, including 700 visible-centre cases. These controls do not simulate the full compiler.

## Formal coverage

[Prune.lean](Prune.lean) checks the summed charge for one rewrite from a bound on the fibres, the normalized one-event inequality, the growth count from two endpoint implications and the sparse-layer criterion. Applying the one-event inequality to the relative complement gives the other sign. All four declarations reported `propext`, `Classical.choice` and `Quot.sound` on Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The fibre recovery, simultaneous extension tests, displacement reading, hierarchy, orbit counts and perturbation are hand arguments. Independent verification is pending.

```sh
set -eo pipefail
tickets=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets
here="$tickets/l2-count-prune"
python3 -B "$here/ports_test.py"
python3 -B "$here/tables.py"
python3 -B "$tickets/l2-count-orbits/local.py"
python3 -B "$tickets/l2-count-free/extensions.py"
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 --stdin < "../$here/Prune.lean"
)
```

## Comparisons

* [The exact inventory-free list](https://github.com/amcnamara/research-complexity/blob/de79836ba4a894ce417ba13e5aaa143cc7e63e4f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-free/cost.md#why-one-can-generate-only-exponentially-many-candidates) and [its predecessor](https://github.com/amcnamara/research-complexity/blob/84c3739a5147a3fcb6eeacae11141b6fa589efd6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-orbits/support.md#full-size-by-two-block-restrictions) need positive extensions and restrictions, including after many individual swaps and rolls. Here the first unsupported operation would be extending a rare positive event to a specified name. The short transport estimate controls its lost mass directly. The list can be larger in support since it permits periods that have no role in the upper bound.
* [Hassidim, Kelner, Nguyen and Onak, Definition 1](https://onak.pl/download/publications/Hassidim_et_al-local_graph_partitions.pdf#page=1) describe deleting a small number of edges to obtain small components. [Blandford, Blelloch and Kash, Lemma 3.2](https://www.cs.cmu.edu/~blelloch/papers/BBK03.pdf#page=5) encode bounded-in-degree graphs with a power-saving separator hypothesis in linear bits. We start with growth only through a prescribed short radius. The first cut costs order $`k/\log(k+2)`$ edges, enough for a linear number of bits but weaker than the power-saving separator hypothesis. The [earlier local volume calculation](https://github.com/amcnamara/research-complexity/blob/956d99050bf7caac34831782a8f2c2a006a9749d/branches/local-descent-on-slowly-growing-native-covers.md#witnessing-the-cuts-by-volume-growth) gives the elementary layer argument. Here we use a growing first scale, smaller scales on recursive parts and a separate description of all visible coincidences and comparisons.
* [SYNTH's transfer](https://github.com/amcnamara/research-complexity/blob/a18a5677f33c0c58eef9ef947fcd2368e85aa447/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-placement/transfer.md#result-and-metric) changes name classes and budgets. The interface used here starts with prescribed winners and a per-set deletion tolerance on the full answers. It takes no mean estimate as input and leaves the level unchanged.

I searched the program and combined semantic indexes for approximate deletion, total variation, short paths, slow growth and separator encodings on 28 December 2026 UTC. The local historical shard warned of stale vectors. Academic title and citation checks used the arXiv metadata window through 25 December, the CS subset of S2AG from 10 November and partial July 2026 Crossref links to arXiv. I inspected the two primary PDFs linked above and checked incoming and outgoing links under `10.1109/FOCS.2009.77` and the compact representation paper's local index key `10.1145/650000/644219`. The local citation lists had 36 and 25 incoming results respectively, with no outgoing records returned in that lookup. I found no matched arXiv version of either primary paper. This is a limited comparison, leaving priority open.
