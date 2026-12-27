# Replaying the connected clock

CLOCK · [spectrum](squares.md) · [multiplication](covers.md) · [edge comparison](switches.md)

## Finite checks

Run from this ticket directory with Python 3.14.0, standard library, assertions enabled.

```sh
python3 -B finite.py
python3 -B replay.py
python3 -B switches.py
python3 -B returns.py
```

* [finite.py](finite.py) enumerated all 620,405 pairs of partial injections without self-steps on one through five labelled cells. With missing steps replaced by stays, 550 pairs were connected and commuted in all four directions. There were 25 connected cases with legal signs and a zero, exactly the singleton and all 24 labellings of a side-two square. The 262 legal sign assignments without a zero had no missing steps. The script separately eliminates cycles of positive row sums through 30 under the two allowed multipliers. This is a check of the need for the row condition.
* [replay.py](replay.py) uses the [reader](pointed.py) on shuffled adjacency lists. It checks the hashes of the generators and payload fixtures in `logic-symmetry-degree` at `65c92b2356fd6c203e4bb7815879cd642ee42c06` before use. No partition, tip indices or vertex colours reach the reader. A common table can halt after zero, one or two transitions. With 13 fixture letters and $c=195$ all three squares give exactly the intended voters. The main count is 28,708 first choices over 17 graphs. Seven graphs balanced, four of these connected. The uncounted extra negative control discards free tips and loses even the singleton. Other controls include a bad sign, missing flags, a bad carry and a bad initial symbol.
* [switches.py](switches.py) checked all 639 two-sheet switch assignments on 20 connected simple subcubic bases up to isomorphism through five vertices. Of the 420 connected lifts, 120 preserved all induced balls of radius one and none preserved all those of radius two. Projection was checked against the distance between lifts, using the sheet exchange symmetry. A separate test used all oriented edges of these bases and samples of longer cycles with optional leaves. At radii one through four it joined 824 matching pairs, 445 of unequal sizes, checking the new edge type, connectedness and 9,768 induced ball isomorphisms by backtracking. It reproduced the failure at cutoff $2R$ and a failure from mismatched endpoint types.
* [returns.py](returns.py) tested the additional return rule on 12,992 first choices. This includes accepted single squares of sides one, two and three, two different or equal squares linked by returns, an omitted return and a return from the wrong row. With $k=24$ the observed girth before return was 392 on sides two and three. The shortest cycles through the return had lengths 147, 441 and 735 respectively on the three sides.

The graph checks use finite alphabets containing the actual fixtures and chosen faults. They implement the designated-set tests directly. They do not enumerate all possible graphs or parse an expanded formula. In particular a positive test is evidence about the reader and the rule on these instances. The mathematical compiler uses the full machine alphabet.

## Switching two squares

For the side-two seam test $k=14$, $c=123$ and the total size of the two copies is 1,968. Deficit means the number of vertices minus twice the number of true starts.

| Change to the pair | Connected | Deficit |
|---|---|---|
| Disjoint pair | No | 0 |
| Cross a tail bridge between copies | No | 0 |
| Cross both horizontal steps between copies | No | 0 |
| Cross one horizontal step on the face | Yes | 1,968 |
| Join a single pair of free horizontal tips | Yes | 984 |
| Join all rows in one direction | Yes | 984 |
| Join the rows also in the reverse direction between copies | Yes | 1,968 |
| Add an edge from a tip to a tail end | Yes | 1,968 |
| Earlier total-permutation rule, exchange returns at the cuts | Yes | 0 |

The last row uses the pinned earlier reader separately from the 17 main examples. The single face switch preserves the induced ball by projection at a switched endpoint through radius 115 and fails at radius 116, exactly $4(2k+1)$. Deficits need not increase monotonically with the number of joins.

## Formal coverage

Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Use the pinned Lean executable with Mathlib and its dependencies on `LEAN_PATH`.

```sh
for f in Grid.lean ../logic-symmetry-degree/Cells.lean \
    ../logic-symmetry-degree/ClosedRows.lean ../logic-clock-squares/Multiples.lean
do
  lean -j1 -t0 -DwarningAsError=true "$f" || exit 1
done
```

All four checks passed. [Grid.lean](Grid.lean) uses total axes whose missing steps stay, inverse laws for nonstays, perpendicular commutation and connectivity by closure. Its `Axis.finish` proves that a finite line starting at a free end stops. `Board.corner` combines two backward endpoints. `Board.distinct` and `Board.covers` give the coordinate bijection. `Board.square` assumes one zero per row and column and gives equality of sides and the cardinality. The corner calculation reports only `propext`. The other four print `propext`, `Classical.choice` and `Quot.sound`.

Reran [coverage](../logic-symmetry-degree/Cells.lean), [row telescoping and exclusion](../logic-symmetry-degree/ClosedRows.lean) and [the residue lemma](../logic-clock-squares/Multiples.lean). All printed axiom lists are subsets of those three. These imported checks take the cell injection, the row sequence or the closure premise as input. The decoder, disjointness proof, sign argument, history semantics, graph switches, rank bound and inspector implications are hand deductions. The finite runs and Lean checks do not constitute independent review.
