# How much does one wrong read cost?

Use the [receiver's port construction](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.md) unchanged. A cell has $`c=3+8(k+1)`$ positions on its tail and $c$ elsewhere, with $k$ at least the alphabet size plus ten. For a labelled simple graph on $n$ vertices let $b$ count first vertices making the ordinary two-variable sentence true. At a nonnegative integer slack $s$ require both $b$ and $n-b$ at least $`\max(1,\lceil n/2\rceil-s)`$. All starts see the same edges.

## The exact reserve needed for this rule

A **checked cell** passes the receiver's second structural test, including its four external joins. Distinct checked cells are disjoint even when the whole graph is malformed. This is the part of the proof using the unique nearest degree-three hub without a leaf neighbor, then its uniquely coded arms. A true start belongs to the tail of one such cell. Call the cell voting if it contains at least one true start. Write $g$ for their number. Then

```math
  1\le b\le cg,\qquad 0\le n-2cg\le n-2b\le 2s .
```

If $`s\lt c`$, no further checked cell can exist, even though some junk vertices or some false tail positions may remain. Include the four one-step walks in the receiver's list of tested walks. In particular this applies to the [square rule](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.md) with these redundant checks. Each neighbor reached from a voting cell is checked and hence voting. The two successor maps therefore close on these $g$ cells and the checked reverse joins give inverses. Each cell's own successful tail start certifies its rule. This recovers a nonempty exact solution in at most $n/(2c)$ cells.

Conversely an exact solution on $g$ cells gives $2cg$ vertices and $cg$ votes of each sign. Thus the receiver's inclusive size comparison survives every fixed allowance by setting $k$ once so $`c\gt s`$. Arm recognition still works since all codes stay at most $k-2$ and the tail is lengthened with the arms. Exact sizes need not be preserved when spare positions are available.

## Sharpness at one tail

Consider a blank one-tape machine with states running and accepting. Its two instructions from running are

* read zero, write zero, stay, keep running,
* read one, write zero, stay, enter the accepting halt.

There is no accepting computation. For any $`w\ge2`$ use the receiver's $w$ by $w$ modular square, cuts at zero, sign of column minus row and its finite digit and carry decoration. Use a zero tape with the head at column zero throughout. Give all rows before the penultimate row the loop instruction. Give the penultimate row the second instruction and put the halt on the last row. All state, head, symbol, boundary and row agreement tests pass. The read is wrong **only** at column zero of the penultimate row. The receiver checks the rule at the source and checks the structure at the other visited cells. Thus exactly the $c$ tail starts of that one cell are lost. All other tails pass. The hubs and arms can supply no extra true starts by checked-cell disjointness.

This is one connected simple graph of degree at most three, since the modular grid is connected and every cell joins all its ports internally. Including every auxiliary point gives

```math
 n=2cw^2,\qquad b=c(w^2-1),\qquad
 \min(b,n-b)=n/2-c .
```

The test succeeds exactly at $`s\ge c`$. For $`s=\lfloor\sqrt n\rfloor`$ this is $`2w^2\ge c`$. It succeeds at unbounded sizes for **every fixed choice** of the arm length. More generally this works for any allowance tending to infinity, or one at least $c$ on infinitely many of these sizes. Mere unboundedness away from those sizes need not suffice for this calculation.

Even the clock convention permits an empty source. Take the order-independent constantly false input and run the [timed evaluator](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/result.md#forward-translation-and-cost) with an extra stationary blank tape. Allow the final rejecting instruction to enter the accepting halt instead on a read of one on this tape. This changes no genuine computation, accepting time or clock. For every guessed positive size use that alternative final instruction with the actual tape contents, changing the last state accordingly. Only its phantom read fails. This describes an allowed implementation, with no assertion about unreachable instructions in every implementation.

[Finite check](seam.py) tests the unclocked example and the exact threshold. This failure concerns the single grid and its local tests. The argument supplies no impossibility for another translation.
