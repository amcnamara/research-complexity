# Forcing squares, including on disconnected graphs

Use finite nonempty sets of cells with permutations $`h,v`$ as in the [local translation](ports.md). Think of $h$ as rightward and $v$ as forward in time. The test requires them to commute at every cell. Mark first columns by $X$ and first rows by $Y$. Require $X$ unchanged by $v$ and $Y$ unchanged by $h$. Cut a horizontal edge when its **target** is marked $X$ and a vertical edge when its target is marked $Y$. Last columns and last rows are consequently defined by the marks at the respective next cells. These cuts suppress selected constraints. The two permutations themselves are still total.

Our aim is a local rule forcing a disjoint union of finite squares after the cuts. No mark is assumed to exist. Two different obstructions to this aim have different tests.

## One family of cuts is insufficient

In a joint orbit of $`h,v`$, either every horizontal cycle contains some $X$ or none does. Indeed $v$ permutes those cycles and preserves the marks. The analogous statement holds for the vertical cycles and $Y$.

Give each cell a sign from $`-,0,+`$. On uncut horizontal steps allow exactly

```math
 (-,-),\quad (-,0),\quad (0,+),\quad (+,+).
```

At first columns forbid $`+`$ and at last columns forbid $`-`$. For vertical steps and first and last rows use the same tests with signs reversed.

Each cut horizontal segment, including a singleton, now has exactly one zero. An uncut horizontal cycle cannot have any zero. The same holds vertically. Thus an orbit with only one family of cuts is impossible. With no cuts at all, a constant positive sign passes. This is why the next test is needed.

## No unmarked finite orbit

Use the rational multiplier idea of [Kari, pp. 262–263](https://vpoupet.github.io/coursM2/td/ref/kari96.pdf#page=4) and the two multipliers in [Siefken, equation (1) and Proposition 3](https://arxiv.org/pdf/1410.1572#page=4). The finite rule and its entire argument here follow. Each cell has fields

```math
 D\in\{1,\ldots,6\},\qquad
 (p,q)\in\{(2,1),(1,3)\},\qquad
 A,B\in\{-1,0,1,2\}.
```

On uncut horizontal steps require the pair $`(p,q)`$ unchanged and the old $B$ equal to the new $A$. On an uncut time step from $u$ to $`v(u)`$ require

```math
 p(u)D(u)-q(u)D(v(u))=B(u)-A(u).
```

These finite tables have no dependence on the domain size. Suppose an orbit has neither kind of cut. Sum the equation along any horizontal cycle. The right side cancels. The $v$-image of that cycle is another whole horizontal cycle by bijectivity and commutation. Its sum of digits is twice the old sum or one third of it. Iterate until the original cycle returns. No assumption about which of its cells lines up with the starting cell is needed.

If there were $i$ doublings and $j$ divisions, the initial positive sum $s$ would satisfy $`3^j s=2^i s`$. Parity forces $`i=0`$, and then $`j=0`$, contradicting a positive return length. This reasoning is checked in [ClosedRows.lean](ClosedRows.lean) from the row lists and successive sum equations. It applies separately to every orbit, including a single periodic row.

## Extraction and realization

There must therefore be both kinds of cuts in **each** orbit. Go backwards in the horizontal direction to the nearest first column, allowing distance zero. Go backwards vertically to the nearest first row. These two distances are independent of the order of the searches, since each permutation preserves the other marks and commutes with the other permutation. The resulting cell is a uniquely determined corner.

From a corner the positive distances to the next first column and next first row give its width and height. Taking fewer than these numbers of horizontal and vertical steps visits a whole rectangle. All positions recover their corner and both step counts by the backwards searches. Thus there are no identifications inside it, and the rectangles are disjoint and cover all cells. Each row and column of a rectangle contains exactly one zero, so its width equals its height. This gives squares even if the physical connections across cuts join several squares or shift one side.

Every side $`w\ge1`$ occurs. On $w$ by $w$ cells use modular successors, marks in column and row zero, and sign of column minus row. For the other fields start the first row with slope $`\alpha=1`$. If $`\alpha\le3`$ choose $`(p,q)=(2,1)`$, otherwise $`(1,3)`$. The next slope $`\beta=p\alpha/q`$ stays in $`[1,6]`$. At column $i$ use

```math
 \begin{aligned}
 D_i&=\lfloor(i+1)\alpha\rfloor-\lfloor i\alpha\rfloor,\\[0pt]
 C_i&=p\lfloor i\alpha\rfloor-q\lfloor i\beta\rfloor,\qquad
 A_i=C_i,\quad B_i=C_{i+1}.
 \end{aligned}
```

The digits are in range and $`-p\lt C_i\lt q`$ by cancellation of the real parts. Differences give the required vertical equation. The last row may use the same construction with an unused next slope. The equalities across the cuts are not required. This proves existence using only finite labels, even at width one.

## Computation inside a square

Fix a blank nondeterministic machine with a fixed finite number of one-sided tapes, heads initially at zero and simultaneous moves of at most one. No step may go left of zero. Use a distinguished accepting halt with no continuation. There is a further finite rule such that the possible square sides are exactly $`t+1`$ for accepting times $t$.

Row $i$ represents the complete configuration after $i$ steps. A cell carries the tape symbols in that column, one head bit for each tape, and a row tag. Require the tag constant across uncut horizontal edges. A nonlast tag specifies a single indexed transition, including the old and new state and the entire tuple of read, written and movement instructions. The last tag must be an accepting halt. This makes one common nondeterministic choice for the whole row. No row designated as accepting may occur before the last.

* Require the first row blank, the initial state, and exactly the first column marked for each tape head.
* At a nonlast cell check each head's read against that row's instruction. Forbid moves out of the segment. Require the next row's state to be its target. At this column of the next row require the written symbol where the head was present, and the old symbol otherwise.
* For each tape, require the new head bit exactly for arrival from the left, from the right or by staying, as specified by the old bits and instruction. Use no incoming bit from beyond an edge. All links to a next row in these tests are uncut. On the last row enforce just the halt condition and any applicable initial and horizontal conditions.

These are tests at fixed walks, using immediate horizontal neighbors and the next time cell. Induction from the first row gives one head on each tape, correct tape contents and the chosen computation. Conversely a computation of $t$ steps visits only columns zero through $t$, so fits without extra padding and fills all the tags and payloads. In particular a one-cell history works exactly for initial acceptance. The clock used in the [bounded comparison](result.md) has no initial acceptance.

Taking the product of the finite fields gives one alphabet for the graph translation. Every finite nonempty disjoint union of permitted squares is realizable by taking disjoint graphs. Every qualifying graph decomposes into such squares after the cuts. Thus the spectrum in vertices consists precisely of **nonempty finite sums** of $`2c(t+1)^2`$ for accepting times $t$, with repetitions allowed. A single square is sufficient to witness the smallest positive size. No uniqueness of component, labelling, or accepting history is claimed.

[Permutation and carry checks](squares.py) · [History and bound checks](histories.py).
