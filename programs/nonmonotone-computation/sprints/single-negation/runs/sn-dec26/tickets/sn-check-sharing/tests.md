# Adverse tests for shared recovery

These checks implement the tests frozen for `sn-check-sharing`. They were run **after** inspecting the approved source. [The derivation](independent.md) and [Signs.lean](Signs.lean) were recorded earlier. The counts here are finite diagnostics. The proof of the assertion for every graph and every distribution is separate.

## Degree and timing of the samples

[star.py](star.py) uses three leaves, $`n=2`$, $`d=3`$, $`k=24`$ and $`\ell=1024`$. For these parameters the erasure allowance rounds down to zero. Use twelve message bits followed by twelve zeros and let every cell read all 24 positions, padding by a fixed zero position. This satisfies the recovery conditions directly. At each vertex all cells therefore designate the same letter. A projected raw word can be represented losslessly by the data and this letter, dropping the letter if the data are zero. The full projection retains the letter even then.

Use AND with the three rejecting inputs $`00,01,10`$ of relative masses $`1,2,4`$. Each edge has the center first. The program enumerates all original inputs and all triples of four-bit edge labels. For every edge with two nonempty endpoints the port sum must recover the original ordered pair. This rules out an acceptance and a containment failure. With an empty endpoint the check is disabled and the other vertex rejects. The program uses integer weights for every test of independence. It compares the full table with the product of the marginals, including entries with joint mass zero.

| Label choice | Weighted experiment outcomes before combining | Distinct triples of leaf words | Own projection independent | Leaf pairs independent | Leaves mutually independent |
|---|---:|---:|---|---|---|
| Three independent labels | 331,776 | 35,937 | Yes | Yes | Yes |
| Third label is XOR of the first two | 20,736 | 9,313 | Yes | Yes | No |

The second rule keeps all edge cancellations and pairwise independence. But when all three leaves are nonempty, their words reveal the XOR relation on translations up to the common center input. The support is too small for mutual independence. This tests why fresh randomness per edge matters for the stated argument.

## Concentration away from a port

Consider a deliberately weakened layout on a three-vertex path, where the third vertex is empty. Use $`n=3,d=2,p=2,k=24`$, and let $f$ be the first bit. Reserve half of each row exclusively for each port. Suppose a live cell reports a zero value at every bit of its own port and nothing on the other port. The first edge uses port zero at both ends.

Put a full first row at the first vertex. This accepts below the split. Add the twelve port-one cells in each of rows two and three of the middle vertex. The weight is now exactly 48. There is no collision, no nonedge and no third active vertex. The first upper readout has weight one. The second misses the first bit. Both upper clips vanish. The second vertex has supplied no reports on port zero. Consequently its sum with the first port has neither sign on every bit, so for the first-coordinate source with its threshold clips both the positive output and mismatch tests vanish. The switched bit would drop to zero. Giving all 24 cells the ability to report the common list instead supplies zero values on that port and makes the mismatch test fire. This example rules out that simple port reservation. The shared construction passes.

For the repeated-incidence step the same program checks all 7,140 multiplicity patterns of six choices per position for one or two positions and four possible checks. All 4,788 instances of a check hit exactly once survive cancellation. The general reason is that one wire in the chosen set means a single multiplicity one and zeros elsewhere in the set.

## An exhaustive small cube

[cube.py](cube.py) uses **reduced parameters** to exercise the actual two-sign update and the split. Two adjacent vertices have two data rows and two cells per row. The tests are separate from the general existence estimates.

* Six binary positions carry four data bits and two parity bits. The two checks have supports $`\{0,1,4\}`$ and $`\{1,2,3,4,5\}`$. Each of four cells reads the three edges incident to a different vertex of a tetrahedron. Any two cells cover five positions, and every missing singleton has a check.
* With three-bit letters there are eight raw bits per cell, or 64 raw bits across the pair. A cell is summarized as empty, one of eight distinct singletons, or one of the seven weights from two through eight. This last compression is exact because a collision already turns the override on. Weight and occupancy remain available. A one-bit addition sends empty to a singleton, a singleton to weight two or an existing multiple to the next weight.
* The program computes both readouts, total weight, collision and, when needed, all four pairs of recovered signs. It checks each decoding on every honest partial observation. The positive edge test simulates the switched seed with its two signs, including the dual threshold on zero signs. It compares the two clips and switch with the mathematical definition and checks all three outputs on every increase in either block. Whole rows and columns are packed into bytes to perform the componentwise comparisons together.
* Enumeration gives 231 block summaries and 616 images of directed single-bit increases. Crossing the summaries for the four nonconstant increasing two-bit functions and both splits gives 426,888 output triples. All pass, including the ties. All 576 compatible false joins pass as well. This covers the entire reduced cube since both the values and the tests of increasingness factor through the summaries.
* A separate comparison with direct set enumeration checks the prefix and suffix XOR implementation on all 4,096 six-position sign states. The prefix OR tree for a four-bit letter with a repeated position is tested for all 65,536 subsets of letters, allowing a contradiction within one letter.

Run the following commands from the repository root.

```sh
python3 -B programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-sharing/star.py
python3 -B programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-sharing/cube.py
```
