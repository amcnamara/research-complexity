# When there must be at least three isolates

CLOCK · [square rule](squares.md) · additional boundary test

A converse to the disjoint-copy obstruction needs a bounded lower comparison even when **all allowed graphs have at least three isolates**. There is no way here to rely on distinguishing three from four at a marked isolate. Instead make all isolates vote false and increase the number of true positions near each computation corner. The main issue is to prevent many false computations from sharing one failed local check.

**Claim.** For this external graph class the inclusive balance test captures inclusive blank acceptance. From $M$ one can effectively give one sentence and $c$ such that

* every accepting time $t$ yields a balanced graph of size $`2c(t+1)^2+6`$,
* every balanced graph of size $n$ in this class gives an accepting time $t$ with $`2c(t+1)^2+6\le n`$.

This pair of claims concerns the **minimum** successful size. It allows other balanced sizes.

## A different tail length

Use [the same disjoint cells](corner.md#changing-the-cell-test), $c$ vertices off the tail. For letter flags $X,Y$ let a corner mean $`X\land Y`$. Use $c+3$ tail positions on a corner and $c$ otherwise, all eligible. Increase the maximum tried depth to $c+3$ and the terminal test radius from the start to $c+3+k$. The shortest tail still exceeds the hub tests. Use the letter-dependent length in each neighborhood check. The singleton definitions, recognition in intended graphs, disjointness and degree cap are unchanged. Keep the guards for some isolate and a pair of nonadjacent nonisolated vertices. Grant no votes at isolated points.

Use the [commuting permutation, flag, sign and computation tests](squares.md), with the following details. At a successful start require checked cells at the four one-step neighbors and at both two-step destinations $hv,vh$, and require $hv=vh$ at its cell. In addition to preserving $X$ vertically and $Y$ horizontally, require at the current cell $a$

```math
 X(h(v(a)))\ \longleftrightarrow\ X(h(a)),\qquad
 Y(v(h(a)))\ \longleftrightarrow\ Y(v(a)).
```

These tests propagate last-column and last-row flags even at a cut, where another cell need not itself pass. They hold on intended squares. The multiplier fields may be kept, although the argument below extracts a corner directly. There is no attempt to infer that the local rules hold everywhere.

Use the finite set of all **checked** cells in the sense of the port construction, regardless of rule success. A cell is live if at least one of its tail positions votes. Otherwise it is dead. From a live cell the $h$ and $v$ steps reach checked cells and each map separately is injective on live sources. Indeed the opposite tip and its reciprocal join are fixed at the destination, so two different checked sources cannot have the same destination in that direction. Extend both maps to the full finite set, using the actual neighbor when checked, and arbitrary values at missing destinations. Every step tested from a live cell follows the prescribed joins, including both sides of the two-step test. No injectivity on dead sources is used.

Let $A$ count live corners, $D$ dead cells, $I$ isolates and $N$ nonisolated vertices. A live corner can contribute at most $3$ to twice the vote minus the size. Any other live cell contributes at most zero. A dead cell costs at least $2c$, and uncovered nonisolated vertices only decrease the total. Hence on a balanced graph

```math
 2b+2cD\le N+3A,\qquad 2b=N+I,\qquad I\ge3.
```

In particular $`A\gt D`$. This also rules out the case of no checked cells.

## One dead cell can spoil at most one corner

For a direction and its mark, start at a marked cell. Follow the direction from a live cell, stopping **before** entering the next mark. Include an unmarked dead endpoint if encountered, and never step out of it. The starting cell is always included, even if dead.

A visited point, possibly dead, determines its starting point and distance uniquely among all such scans in that direction. At distance zero the point is marked, while at positive distance it is unmarked. If two distances are positive, both preceding cells are live, so injectivity identifies them. Cancel steps until one distance is zero. This proves uniqueness and prevents repetition on a scan. By finiteness a scan with no dead endpoint reaches a next mark after finitely many steps.

From each live corner perform the vertical scan starting at $Y$. At every included position perform the horizontal scan starting at $X$. This is legal even if the final vertical position is dead, since every step into that position was from a live cell preserving $X$. There the horizontal distance zero suffices. If two resulting addresses agree, cancel horizontal steps first and vertical steps second. Thus **every visited point has just one owner and one pair of coordinates**. This holds before checking equal widths or commutation. A dead cell on a boundary counts only when included by the scan definition.

If every live corner reached a dead cell, choosing one per corner would inject the $A$ corners into the $D$ dead cells. Hence some corner has only live cells on its scans.

## Reading the surviving computation

From this corner each scan runs to the next mark. The vertical scan gives the first cells of the rows. The horizontal scans give disjoint rows, each with one first column. The first row has $Y$ throughout, and every later row lacks it by horizontal preservation.

Consider two consecutive rows with first cells $a,v(a)$. At each position of the old row commutation gives inductively $`v(h^j(a))=h^j(v(a))`$ up to and including the next boundary. By the first extra test the next horizontal step enters $X$ at the same index in both rows. In detail, take the smaller of the two positive widths. If the widths differed, the mark after that many steps would occur on just one side, contradicting propagation from the preceding old cell. Thus all rows have a common width and vertical comparisons align column by column. The second extra test makes $`Y(v(x))`$ constant across each row, including the last. This is needed also when the vertical successors of the last row are outside the rectangle.

Now the sign rule supplies exactly one zero in each row and column, so the rectangle has side $w$ in both directions. All its cells are live. The machine tests on them give a legal accepting computation of $w-1$ transitions, since comparisons that would cross a boundary are suppressed. Its $`w^2`$ distinct cells cost $`2cw^2+3`$ vertices including one corner bonus. There are at least three further isolated vertices. This proves the lower bound on $n$.

Conversely use a modular square for a legal history and add exactly three isolates. Its only corner supplies the required excess and the graph balances. The precise construction and writing costs are as for [the quadratic map](squares.md#uniformity-and-costs) with a fixed offset of six. Duplicating such a graph also works. Arbitrary numbers of valid squares may pay for other vertices, including a completely extraneous edge.

## Checks

[Failures.lean](Failures.lean) checks the inequality from the vote bound, cancellation through a possible dead endpoint, ownership, a clean corner by finite counting, return to the next mark, and the two propagated flags with equality of consecutive widths. The port checks, supply of these hypotheses and conversion to a legal history are hand arguments. [Partial scans](partial.py) tests live restrictions and actual graphs, including a six-cell example with widths one and two when the right-boundary check is omitted. Its transpose tests the top-boundary check.
