# Capped sentence and adverse tests

[compiler.py](compiler.py) takes a finite tile machine, with no size parameter. It reuses [the reader and tests](../logic-path-radix/language.py), [tile translation](../logic-path-radix/tiles.py) and [syntax](../logic-path-radix/syntax.py) from `cfad8bd783934af14f5aa207414ef4dde196b6a7`. The selectors and markers vote as in [the counting proof](bands.md).

## Expansion into ordinary syntax

All terms denote unary sets. Closed truth is represented by the entire current domain. Build the inner reader using the actual singleton. Only while constructing the selector tests bind the selector name to $J$. The outer translation maps the inner domain to $P$, the singleton to $`P\cap F`$, and unions, intersections and differences to the corresponding set operations. Take each quantified constructor on the translated arguments, intersecting its output with $P$. For example the ambient universal-neighbor test ignores vertices outside $P$ since its antecedent is a subset of $P$. The existential tests use a translated set for the same reason. Singleton tests count that set in the ambient graph. Induction gives exactly the induced-domain value at each subterm whenever $`F\subseteq P`$. On any other start the outer guard fails.

The added `covers` constructor uses the two names in either order and allows equality. `Capped.write` prints the ordinary expression tree by recursive expansion with an explicit stack. Each of the $K$ shared terms expands into at most three earlier term calls plus bounded literal text. A tree of depth at most $`K+1`$ thus costs $`O(3^K)`$ fragments up to a fixed factor. Charge even the costs of term indexing, stack handling and sending all output to an inspector. They are computably bounded in the fixed description. The following are exact character counts by the printer's length recurrence.

| Tile set | $d$ | Shared terms | Characters after expansion |
|---|---:|---:|---:|
| Stationary, 12 tiles | 7 | 4,801 | 261,514,239,436,756 |
| Moving, 138 tiles | 8 | 19,216 | 31,884,625,351,177,864 |

The checks print the 480-character guard into memory, compare length and count parentheses. They evaluate the full term lists with sharing. They do not write the enormous full trees. The mathematical simulation pays for doing so.

## One graph at a time

[cases.py](cases.py) assigns fresh labels sampled across the ambient domain. Implicit vertices are actual isolates. A full-domain result includes them, even for the singleton test. The formula receives only adjacency, domain size and one first point. At the inner center, first selector and last marker in every test graph, each translated subterm is compared to the corresponding bit-set evaluation on the induced graph with its old labels.

* For every graph and start through five vertices, 5,405 cases, the guard agrees with direct counting of nonisolated neighbors. Adding an edge between two isolates in the large graph destroys the hub. Adding a second universal point instead leaves two candidates. Both changes block the guard. A star has the unique hub but an edgeless interior which fails the reader.
* On the stationary graph with 511 active vertices at size 261,121, checking every active start gives exactly 18 true. These are the first two steps on seven arms, two selectors and their two markers. The hub and an isolate give false. All isolates are interchangeable. At sizes 261,120, 261,121, 262,143 and 262,144 the same 18 sites still vote. At the first size only degree fails, and at the last only the true threshold fails.
* At 512 active vertices and size 262,144, duplicating the level-two primary zero word preserves both pairs and adds no vote. The threshold is 19. Duplicating the second marker instead loses the second pair. Neither marker can vote there.
* With three levels, the final position axis fails the end test. There are 18 votes against a requirement of 20. With four levels, deleting just the second selector's edge to its marker leaves pairs one, three and four valid. There are 20 votes against 22.
* A permanently rejecting machine with two levels loses only the last pair. At 1,024 total vertices, 1,023 active, 18 votes pass the logarithmic threshold of 11 on both sides. The degree is 1,023 against an allowance of 32. This is a false positive if one forgets to impose the cap. Padding to the first legal size raises the threshold to 20.
* The moving machine writes, moves right and returns left into acceptance. Two levels allow only one transition and lose the last pair. With four levels and 4,095 active vertices at size 16,769,025 the accepting branch obtains all 24 votes. Choosing the rejecting loop instead leaves 22.

Only the first 511-point test scans every active start. Other fixtures check all intended and potentially duplicated voting sites, the inner center, the hub and an isolate when present. Their vote totals use the role argument to exclude unsampled sites. The controls exercise supplied histories. The characterization for arbitrary graphs is the hand proof.

```sh
p=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-cap
python3 -B "$p/compiler.py"
python3 -B "$p/cases.py"
```
