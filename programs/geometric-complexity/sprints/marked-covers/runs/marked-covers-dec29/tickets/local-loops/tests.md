# Finite checks of the routes and basings

```sh
python3 -B programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/local-loops/check.py
python3 -B programs/geometric-complexity/probes.py
```

[check.py](check.py) builds **graph data** for [the surgery proof](routing.md). It verifies each supplied earlier path in order, including the unique new pivot, tree structure, path simplicity, length, degrees and inclusion of the mark edges. The last statistic counts the largest load on a transverse sphere, charging one per surgery strand, two per pair mark using that edge and one for a tree tube when present.

| Instance | Host vertices | Host edges | Surgery circles | Max degree | Max load |
|---|---:|---:|---:|---:|---:|
| Cycle of order 3 | 3 | 3 | 1 | 2 | 4 |
| Cycle of order 4 | 4 | 5 | 2 | 3 | 4 |
| Cycle of order 5 | 5 | 7 | 3 | 4 | 4 |
| Cycle of order 31 | 31 | 59 | 29 | 4 | 4 |
| Cycle of order 128 | 128 | 253 | 126 | 4 | 4 |
| Cubic of order 6 | 105 | 322 | 218 | 11 | 6 |
| Cubic of order 30 | 693 | 2,314 | 1,622 | 13 | 6 |
| Cubic of order 96 | 3,825 | 12,643 | 8,819 | 11 | 6 |
| Cubic of order 402 | 19,437 | 65,533 | 46,097 | 13 | 6 |
| Complete of order 7 | 105 | 386 | 282 | 16 | 7 |
| Small cloud construction | 2,577 | 11,484 | 8,908 | 21 | 33 |

* **Order matters.** Reversing the cycle chord insertions on 128 vertices fails the earlier-path check. The [universal construction](scope.md) used permutation routing checked for all 40,347 permutations at sizes 1, 2, 4 and 8. The cubic examples use nine bijections with a fixed test seed. No expansion estimate relies on those samples.
* **Two kinds of shared variables.** The last row uses two square/zig-zag steps on degree-four port graphs with a 16-cycle cloud. It checks that rotations are involutions. After one final squaring it takes two sampled rows per left vertex and all assignments of two bits per row, one variable on each side. One isolate is added per left vertex. All 8,448 distinct disagreement edges have earlier paths of length at most six and some need six steps in the supplied data. The test exercises stays, repeated edges, right-endpoint sharing and the extra level. This small table has no claimed independence, expansion or formulation guarantee. The asymptotic argument uses [the actual layout](family.md).
* **Relative basing matters.** With two active caps fixed at the same double transposition, conjugate only the second by each of the 60 even permutations. Exactly 4 choices move zero sheets in the product, 16 move three, 8 move four and 32 move five. Precisely the centralizing changes retain the correct reading. The example with the 5-cycle in the proof also passes the peripheral checks.
* **Previous control.** The second command at `a5aaee55e9f1cfc20e8d7f804727ce1673a881d6` reproduced 15 cap tables, 254 response vectors through order 7 and 1,099 labeled face checks through order 5.

The checks do not generate a three-dimensional mesh, recognize a manifold or certify the external lower bound. The finite-template triangulation is a mathematical construction. See [formal coverage](formal.md) for the two Lean files.
