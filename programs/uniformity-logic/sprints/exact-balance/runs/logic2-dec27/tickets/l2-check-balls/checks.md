# Independent checks of short cycles and closed walks

These are tests of [the pinned proof](https://github.com/amcnamara/research-complexity/blob/7bd9e92156e8085512f2dcb1de2c77b53924a1dc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-replace/proof.md) for `logic2-dec27/l2-check-balls`. The first checks the key obstruction by a separate finite enumeration. The second gives a different way to transfer a short closed walk, with the transfer on block walks checked in Lean.

## Can all seven edges belong to two selected cycles?

In the [shortest-path lemma](https://github.com/amcnamara/research-complexity/blob/7bd9e92156e8085512f2dcb1de2c77b53924a1dc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-replace/proof.md#L11-L39), let the path be $`x_0,\ldots,x_n`$ and set $`e_i=x_ix_{i+1}`$. Test the edges with $`2\le i\le n-3`$. Consider only the cycles witnessing that each of these edges belongs to at least two members of the selected family. Deleting any other edges can only increase distances, and the entire path is kept. Add private leaves for missing third neighbors of internal path vertices.

[geodesic.py](geodesic.py) uses the following exhaustive description, independent of the proof's propagation argument.

1. Enumerate partitions of the third neighbors $`y_1,\ldots,y_{n-1}`$ by equality. No class spans more than two indices, since the two attached path vertices are then at distance at most two. Assign a new integer to each class on its first occurrence. A later occurrence can repeat only a label from the last two positions that appeared nowhere earlier.
2. A cycle of length at most five has diameter at most two. Its intersection with the path, if it witnesses a tested edge, is one edge or two consecutive edges. A third vertex must be immediately outside the tested edge and must use the path edge to it, since its other path neighbor is too far away and it has at most one off-path neighbor. The margins exclude the two endpoints of the whole path.
3. A two-edge intersection centered at $`x_i`$ forces the unique return through $`y_{i-1},y_{i+1}`$, equal or joined by an edge. A one-edge intersection at $`e_i`$ forces either a triangle or the three-edge segment $`y_i,x_i,x_{i+1},y_{i+1}`$. At most one selected cycle can use that intersection, by the hypothesis about common paths. Mark the two-edge intersections by bits for $`2\le i\le n-2`$. Two consecutive zero bits leave a tested edge without two witnesses.
4. Where a tested edge has two marked intersections, any one-edge witness for it can be discarded. Where it has just one, add a one-edge witness. For distinct third neighbors its return is either direct or through one more off-path vertex. That vertex can be any existing off-path vertex distinct from the two neighbors, or a fresh vertex. This includes all coincidences with earlier choices. An off-path vertex used later can be given its name now. No future edge can repair a degree violation, a common three-edge path or a shortcut, so reject these immediately.

| Path length | Tested edges | Partitions | Bit patterns | Choices passing the two-edge tests | Surviving choices |
|---:|---:|---:|---:|---:|---:|
| 9 | 5 | 179 | 21 | 35 | 4 |
| 10 | 6 | 370 | 34 | 29 | 0 |
| 11 | 7 | 765 | 55 | 37 | 0 |

The last column counts constructions in this enumeration, with no quotient by graph isomorphism. For a positive control at length nine, take distinct $`y_i`$. Use the four pentagons centered at indices three through six by joining $`y_i`$ to $`y_{i+2}`$ for $`2\le i\le5`$. Add squares on the first and last tested edges by joining $`y_2`$ to $`y_3`$ and $`y_6`$ to $`y_7`$. The total path remains shortest. The length-eleven result is the one needed here.

## Transferring closure without rotating a vertex instruction

The most delicate case of [restoration](https://github.com/amcnamara/research-complexity/blob/7bd9e92156e8085512f2dcb1de2c77b53924a1dc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-replace/proof.md#L105-L128) is a short closed walk in the new graph whose block walk has a nonempty reduction. The difficulty is that the first surviving edge after cyclic reduction might be in the middle of a vertex instruction. Copying the walk from the *original* starting block has no general guarantee of closure.

Label a directed block edge by its two ends, each consisting of the decoration and port number there. Call this label a token. Reversal swaps the two ends. From a given block a token specifies at most one next block. On any actual walk, consecutive swapped tokens are genuine inverse traversals by uniqueness of the arrival port at the shared block. This remains true after removing such a pair, even for parallel edges with the same endpoint blocks. Thus the tests for ordinary and cyclic reduction use just the tokens. Decorations travel with the walk.

Write $`\bar p`$ for reversal of a word $p$ with each token swapped. Let $w$ be the new closed block trace, of length at most $L$. Ordinary reduction followed by removing inverse pairs at its two ends gives the form

```math
w\ \longrightarrow\ p c \bar p .
```

The arrow denotes ordinary adjacent cancellations only. The word on the right is the ordinary reduced word, factored to expose its cyclically reduced middle $c$. When the ordinary reduced word is nonempty, $c$ cannot be empty because that would leave an adjacent inverse pair in the middle. Determinism and reversibility make $c$ itself a loop. By the [pairing lemma](https://github.com/amcnamara/research-complexity/blob/7bd9e92156e8085512f2dcb1de2c77b53924a1dc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-replace/proof.md#L66-L103), every realization of this cyclically reduced loop in the new system traverses only frozen edges, and hence is an old loop at the same base.

Lift the cut before $c$ to a split $`w=uv`$ with $`u\longrightarrow p`$ and $`v\longrightarrow c\bar p`$. This is possible by reinstating removed pairs in reverse order, placing each wholly on one side. Let $z$ be the new intermediate block. Starting at this same block $z$ in the old graph, separately replay $`\bar u`$ and $v$. Both exist by the views of depth $L$. Reverse the first replay to obtain an old walk from some $b$ to $z$ reading $u$. Its reduction shows that $`\bar p`$ from $z$ ends at $b$. The second replay reduces to $`c\bar p`$. Since $c$ is an old loop at $z$, the second replay also ends at $b$. Concatenating gives an old **closed** walk reading $w$ in the original order.

Each step has the same endpoint decorations, including at the join. Restore all vertex instruction boundaries at their original offsets. Multiple zero-length instructions at an offset keep their order and slot data. When $w$ is nonempty every offset has its decoration from an adjacent step. Even a split inside one instruction is therefore harmless. The first and last slot agree, so an old closed vertex walk of length at most five has this nontrivial block reduction. This contradicts the short-cycle projection. If $w$ itself is empty, there is no re-basing issue. Execute the instructions in the same starting block.

## Formal coverage and replay

[Anchor.lean](Anchor.lean) treats arbitrary deterministic reversible systems of paired tokens. `Run.shrink` proves endpoint preservation under adjacent cancellation. `Shrinks.cut` lifts the cut through any such reduction. `empty_returns` gives closure in the empty case. `anchor` and `closed_replay` prove the two-sided replay above. The latter assumes bounded trace replay from each block, the factored ordinary reduction and transfer of the middle loop at every base where it closes. It does not assume that replay of the whole word from a specific starting block closes.

Run at the repository root.

```sh
set -e
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-balls
python3 -B "$here/geodesic.py"
(cd lean && "$HOME/.elan/bin/lean" -t0 -j1 -DwarningAsError=true --stdin < "../$here/Anchor.lean")
```

Lean 4.19.0 with `Std` reports no axioms for `Run.shrink` and `empty_returns`, and only `propext` and `Quot.sound` for `Shrinks.cut`, `anchor` and `closed_replay`. The path enumeration is executable evidence. Its coverage argument, graph hypotheses, reduction to the token model, marked instructions, projection, pairing and arithmetic consequences remain outside the formalization.
