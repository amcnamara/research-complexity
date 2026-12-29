# Formal scope of the cut bound

[ThreeRows.Plat.cut_bound](Cuts.lean) proves the sufficiency direction of the [shadow criterion](proof.md#a-criterion-for-the-shadow) in the combinatorial model below. From the repository root, run

```sh
"$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/linear-diagram/Cuts.lean
```

Lean 4.19.0, importing only `Std`, reports `[propext, Quot.sound]` for each of `ThreeRows.pinned`, `ThreeRows.four` and `ThreeRows.Plat.cut_bound` via `#print axioms`.

## From crossings to the formal statement

Take a different vertex for each individual crossing. In each end row leave just the outermost occurrence of each even index, nearest its caps. All other occurrences go in the middle word. This is possible because within the row different indices use disjoint columns. Regrouping those crossings does not change any order on any column. In the model, `first k` and `last k` are the retained end vertices at index $2k$, for $`1\le k\lt b`$. Values outside that range are unused. The function `gen` is the one-based index on the middle vertices. The hypotheses `Fits` are exactly

* $`b\ge2`$,
* each middle index lies between $1$ and $2b-1$ inclusive,
* for $`0\lt j`$ and $`j+1\lt b`$, the middle has a vertex at $2j+1$.

Here pairs are numbered from **zero**. The inserted odd row supplies the last hypothesis. The argument does not require distinct indices, alternation, a degree bound on the word length or one knot component.

For pair $j$, `walk` takes the middle visits to positions $2j+1$ and $2j+2$ in order and inserts the appropriate end vertices on the columns meeting neighbors. `track k` filters the middle to indices $k$ and $k+1$, which touch position $k+1$. A cap joining two nonempty columns is subdivided at a copy of one endpoint, chosen from the left column for $`j\gt0`$ and the right at $j=0$. This splits the cost into zero plus the original cost. If an outside column is empty, the two caps and that column give a single edge between the other column's end vertices. The model assigns its cost to the empty column. Thus `total`, the sum of changes on both paths from the copied top to the copied bottom in each pair, equals the number of cut edges with multiplicity. Each uncut vertical interval is counted once, as is each cut interval.

## What Lean proves

The vertex type, the coloring to two values and the middle list are arbitrary. Given `Fits`, if `total` is positive then it is at least four.

1. `Plat.locate` isolates one walk by position in the list. `Plat.valid` verifies the neighbor visits and private visits of that walk using the printed index pattern. Every vertex on a column with a neighbor either occurs on that neighbor or occurs on both columns of its own pair. Both end visits occur on that neighbor. At an outside column every visit occurs on the other column.
2. `small` shows that a walk of cost at most one is monochromatic. If the whole cost is at most three, a walk of cost at least two can only have monochromatic neighbors.
3. `pinned` shows why every visit common to the two columns must then agree with the neighbor. Otherwise the column facing that neighbor pays at least two changes between its two end contacts, and the routes to the opposite visit through the two caps pay at least two more. `pair` unifies the colors of the columns using the common private visit when there are two neighbors.
4. `four` sums the result for every walk, so a budget of three forces cost zero. `Plat.cut_bound` applies this to the constructed list.

The identification with the plane projection and the accounting for copied endpoints above are by hand. Lean does not prove the converse separator, the topology theorems, the surgery or transport statements, or correctness of the Python implementation.
