# The exact square clock

CLOCK · [corner construction](corner.md) · candidate

For a finite nondeterministic blank machine $M$, let $`A_M`$ be all its legal accepting transition counts. Given $M$ we obtain an integer $c$ and a single ordinary two-name sentence $`\theta_M(E,F)`$ such that on simple undirected graphs of maximum degree at most three

```math
 \{n\ge1:\exists G\text{ on }[n],\ 2|\{f:(G,\{f\})\models\theta_M\}|=n\}
 =\{2c(t+1)^2:t\in A_M\}. \qquad (2)
```

All qualifying graphs have **one isolated vertex and one connected nonisolated component**. Neither is an external promise. The two-isolate version of the same theorem adds two vertices to every displayed image and has two isolated vertices and one nonisolated component. No claim of unique witnesses or preservation of their number is needed.

## Why a corner exists before balance is used

Use the [finite rule](../logic-symmetry-degree/squares.md) at `65c92b2356fd6c203e4bb7815879cd642ee42c06`. We spell out the parts needed to avoid a hidden inference from the desired geometry. On cells require the horizontal and vertical permutations $h,v$ to commute. Require column flag $X$ invariant under $v$ and row flag $Y$ invariant under $h$. Cut horizontal comparisons entering $X$ and vertical comparisons entering $Y$. A **corner** means a letter with both flags.

In each orbit of the two permutations, either every horizontal cycle has an $X$ or none does. Indeed $v$ permutes the horizontal cycles transitively there and preserves $X$. The same holds vertically for $Y$.

1. On each uncut horizontal edge allow successive signs $`(-,-),(-,0),(0,+),(+,+)`$. At a horizontal first cell forbid positive, at a last forbid negative. Vertically reverse the signs and apply the corresponding tests. A cut segment has exactly one zero, including at length one. A cycle without cuts has no zero. Hence one direction alone cannot have cuts in an orbit.
2. An orbit with no cuts would permit a constant sign. Use also digits $`D\in\{1,\ldots,6\}`$, a multiplier pair $`(p,q)\in\{(2,1),(1,3)\}`$ and carries $`A,B\in\{-1,0,1,2\}`$. Along uncut horizontal steps keep the pair constant and pass $B$ to the next $A$. On an uncut vertical step from $x$ require $`p(x)D(x)-q(x)D(vx)=B(x)-A(x)`$. If all comparisons are uncut, summing on a horizontal cycle forces its positive sum to double or divide by three on the next cycle. Commutation and bijectivity give that entire next cycle. On return, $`2^a=3^b`$ with $`a+b\gt0`$ is impossible. See the pinned [row proof](../logic-symmetry-degree/ClosedRows.lean).
3. Thus in **every** orbit there are both kinds of cuts. From any cell one can go horizontally to $X$ and then vertically to $Y$, retaining $X$. In particular the rule has the nonempty-system property needed in [the balance inference](corner.md#why-the-allowance-cannot-pay-for-a-failure). A second unmarked orbit cannot avoid this reasoning.

These fields exist on a modular square of any positive side. Mark column and row zero, and take the sign of column minus row. For the digit fields, start the row slope at $`\alpha=1`$. Double if $`\alpha\le3`$ and divide by three otherwise, keeping the next slope $`\beta=p\alpha/q`$ in $`[1,6]`$. At column $j$ take $`D_j=\lfloor(j+1)\alpha\rfloor-\lfloor j\alpha\rfloor`$ and the carries at $`j,j+1`$ from $`C_j=p\lfloor j\alpha\rfloor-q\lfloor j\beta\rfloor`$. Cancellation gives $`-p\lt C_j\lt q`$, and differences give the required step. The final row can compute an unused successor slope. The [multiplier construction](../logic-symmetry-degree/squares.md#extraction-and-realization) only uses these rationals to supply witnesses. The local rule tests finite tables.

## After balance there is exactly one square

The [one-corner theorem](corner.md) applies to the product rule, including the machine payload below. Let $z$ be its unique corner in a balanced graph. Since every orbit has a corner, all cells belong to one orbit. Put $w$ and $u$ equal to the least positive periods at $z$ of $h$ and $v$ respectively. Then

```math
 (a,b)\longmapsto h^a v^b z,\qquad 0\le a\lt w,\quad 0\le b\lt u
```

is a bijection. The following argument rules out a shifted identification even if edges across cuts were chosen freely.

* Every cell has a horizontal predecessor carrying $X$, possibly itself. That predecessor has a vertical predecessor carrying $Y$ and still $X$, so the latter is $z$. Reduce the two step counts modulo the periods, using commutation.
* If two pairs give the same cell, undo the second pair's horizontal displacement. The common cell after that move has $X$. Undo the first pair's vertical displacement, preserving $X$. From the first expression the resulting point is on the horizontal cycle of $z$, so has $Y$. It is $z$. Hence the original horizontal displacements agree modulo $w$, and then the vertical ones agree modulo $u$.
* In these coordinates $X$ holds exactly at column zero. In fact any flagged column would be flagged also on row zero, making another corner unless the column is zero. The same argument applies to $Y$. The horizontal and vertical cycles therefore have exactly one cut each. Each row and column contains exactly one sign zero. Counting these zeros gives $w=u$, and the cell count is $`w^2`$.

[Grid.lean](Grid.lean) proves distinctness and coverage from the marked-cycle hypotheses, using the actual least periods of the two maps. Its last theorem uses the one-zero property to give the square cardinality. The marks, cuts and rule satisfaction are derived by hand. The cells are internally connected and the two permutations are realized by edges between them. One orbit therefore gives one connected nonisolated component.

## Transition counts, including zero

Use a fixed finite number of initially blank tapes with heads at the origin and a finite instruction table. A simultaneous transition reads the head symbols, selects one enabled instruction, writes, moves each head by at most one and updates state, all for one tick. On one-sided tapes a left exit at zero is illegal. A legal accepting stop costs zero further ticks. Forced halts have no outgoing instructions. A rejecting halt, a stuck nonaccepting state or an infinite run gives no hit. If acceptance is optional at a state with outgoing instructions, represent the stop as a possible final tag there and permit a continuation only on a genuine instruction. No time is added at the end. These conventions include initial acceptance and the special case of a designated accepting halt without outgoing instructions.

Use row $j$ for the configuration after $j$ transitions. Each cell has a symbol and head flag per tape. The tag, constant on a whole row by equality on uncut edges, gives the state and one indexed **joint** instruction or an accepting stop. Require a stop on the last row and an instruction on every earlier row. Check the following on the fixed neighboring walks.

* At $Y$ use the start state, all blanks and one head per tape precisely at $X$.
* On each nonlast row check each read at its own head and forbid moves past the left or right boundary. Require the next row's state to be the target. A symbol is updated by the joint instruction at its head and copied elsewhere. A head bit in the next row must be exactly arrival from the preceding column, the following column or the same column according to the move. Ignore any predecessor outside the cut segment. Never compare a configuration to the next one across a vertical cut.
* Require the stop to be allowed, checking scanned symbols too if the stop is guarded. Initial and last constraints both apply on a singleton square.

Induction gives one actual history, since heads start uniquely, move legally, and are all controlled by the very same indexed transition. There are $w-1$ transitions. Conversely in $t$ steps no head can visit a column beyond $t$, even on the final move. The blank suffix stays blank. All rows and columns fit side $t+1$, including one cell for $t=0$. The required test is finite before any bound is known.

Two-sided tapes also fit **without changing the transition count**. Store the two tracks for positions $j,-j$ in column $`j\gt0`$ and a single symbol at column zero. Record the head side in the common row tag and check its origin case against the head column. In the origin case read and write that single symbol and move to column one on the indicated side for a nonzero move. Away from zero use the signed direction on the folded tape, preserving the other track. A move onto zero sets the arrival to the origin case. The destination can check the arrival side from its own boundary flag and the incoming move. Every condition concerns the same three-column neighborhood and adjacent rows. This is a change of fields only.

## Uniformity and costs

Form the product alphabet of the finite tests and choose an enumeration, adding an always-forbidden letter if needed for a nonempty alphabet. With $q$ its size, take $`c=3+8(q+11)`$ as in the port construction. Its checks, all singleton definitions, table disjunctions, and the map program can be fully expanded and written by an effective finite computation on $M$ alone. Charge this setup and writing time as a constant for that description. Edges, block sizes and the isolated vertices are all included in (2).

For $`i=1,2`$ the map on **every** nonnegative integer is

```math
 F_{M,i}(t)=2c(t+1)^2+2(i-1).
```

It starts at $`2c+2(i-1)`$ and increases by $`2c(2t+3)`$. On unary input write $t+1$ marks between delimiters on two work tapes, and for each outer mark sweep the inner marks and output $2c$ symbols per pair, returning the inner head each time. Append the fixed offset. Including setup at invocation, input and the entire unary output, this takes $`O_M((t+1)^2)`$ time. No evaluation of the inspector, history search or polynomial for an unknown inspector occurs in the map.

The two directions give (2) on **all positive sizes**. In particular if a sum of smaller square sizes happens to equal an image numerically, balance there still requires an actual single history at its inverse time. No sums, arbitrary padding, or alternative witness lengths enter the spectrum.
