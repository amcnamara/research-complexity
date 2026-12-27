# Exact accepting times on one connected cubic graph

CLOCK · [two permutations](blocks.md) · candidate

Given a finite nondeterministic blank machine $M$, one can effectively construct a positive integer $`C_M`$ and a **single** ordinary first-order sentence $`\theta_M`$ with equality, adjacency, two reusable variable names and a unary singleton $F$. For $`n\gt0`$ there exists a connected simple undirected graph on $n$ vertices with every degree exactly three and exactly half its singleton choices satisfying $`\theta_M`$ if and only if

```math
 n=C_M(t+1)^2\quad\text{for some exact accepting transition count }t\text{ of }M.
 \qquad (1)
```

All first choices use the same graph. The vertex numbering supplies no predicate. Connectedness and cubicity are conditions on the external witness. No further graph restriction is imposed.

## What is used from the cubic decoder

Use the [SYMMETRY translation](../logic-symmetry-regular/diamonds.md) at `6bccf8a91ff0ad0fd379e548d16a485af53ca1d9` for two **arbitrary** permutations with their inverses and a finite local rule. The particular rule in its [history application](../logic-symmetry-regular/result.md) is replaced. Here is the contract, including how components transfer.

With $`q\ge1`$ physical letters let $k=q+9$. Each cell consists of three hubs, eight arms of $k$ diamonds with a marker and cap on each, and a private capped tail of $8k+18$ diamonds. A diamond has two nonadjacent tips and an adjacent middle pair. Reserve the first two tail diamonds for navigation. The only positions eligible to vote are all four vertices of each remaining tail diamond. Thus

```math
 C_M=3+8(4k+6)+4(8k+18)+5=64k+128,\qquad
 4(8k+16)=C_M/2 .
```

The two internal joins connect the three hubs. The only other joins connect outgoing and incoming tips for a permutation. At a fixed point the two tips are still distinct. For a transposition the two links use four different tips. Two links to the same cell using different permutations also use distinct tips. Clipped blocks therefore need no modification of the diamond geometry.

For clarity, the decoder's argument on arbitrary positive cubic inputs has three steps.

* A first-point test uses distance layers to find a prospective root, reads the finite terminal-depth codes at each hub, and checks exact neighborhoods including the opposite halves of joins. Middle twins are treated as a set. Singleton tests of the resulting unary designations and equality tests of the recovered roots need only two variable names. For a vote, the first point must be in a permitted diamond of the checked cell, and the finite local rule is checked from that root by following bounded physical walks.
* Checked cells agreeing at one actual vertex have the same closest hub, including on returning joins. This follows from the [two-distance argument](../logic-symmetry-regular/diamonds.md#counting-on-an-arbitrary-cubic-input) using the odd hub-to-hub distance and checked continuations. The hub's depth codes determine its role and inward arm, hence the same root and whole cell. This establishes disjointness before assuming that the input has the intended shape.
* If $m$ distinct cells pass the physical checks and $b$ starts vote, then $`2b\le C_M m\le n`$. At equality the cells cover the graph and every one of their voting positions succeeds. Thus the local rule holds at every cell. Exact neighborhoods and checked reverse joins give two permutations on the covered cells. Conversely in an encoding of a satisfying rule the designated starts recover their own roots, and the bound excludes any surplus.

Each cell with intercell edges removed stays connected. At equality no vertices or edges outside the description survive. A physical graph path therefore projects, up to stays, to a path of permutation steps and their inverses. Conversely any such path lifts by using internal paths to the required tips. Thus physical components are precisely the components of the permutation action. This implication needs the coverage conclusion. Imposing it on an arbitrary input before testing balance could discard unparsed bridges.

## What is used from the connected grid rule

Use the cell-level argument of [CLOCK](../logic-clock-connected/squares.md) at `f7531c6fe49f247d65cfa2838e578a4c18265f39`. Replace its entire graph encoding by the preceding cubic decoder and the [local change of directions](blocks.md). Give each letter two parity bits, a sign, digit, multiplier, carry and machine fields. Use all combinations of the finite fields and forbid invalid choices by the rule. One may use the same two bit positions that encoded first row and first column in the total-permutation example. All boundary tests now use actual absence of decoded steps.

By the change of directions the covered cells have partial horizontal and vertical injections, and **the same components**. Require the availability of both vertical steps to stay constant along a horizontal edge and conversely. Require all defined perpendicular pairs to commute. Equivalently for the proof, missing steps can stay, with all four pairs then commuting on the entire set. These tests use only bounded logical walks.

The remainder of the connected argument does not inspect the encoding. The following details specify the rules that survive.

1. Use signs $-,0,+$ with horizontal transitions $(-,-),(-,0),(0,+),(+,+)$. Forbid positive at the first column and negative at the last. Reverse the signs in the vertical rule. Each finite path has exactly one zero, including a singleton, and no cycle contains a zero.
2. Use the [row multiplier and carry test](../logic-clock-connected/squares.md#forcing-a-corner). Digits lie in $`\{1,\ldots,6\}`$. A row has constant pair $(a,b)$ equal to $(2,1)$ or $(1,3)$. Carries in $`\{-1,0,1,2\}`$ agree across horizontal edges. At every upward step require $a$ times the lower digit minus $b$ times the upper digit to equal the outgoing carry minus the incoming carry at the lower cell. If a component has no zero then all of its lines are cycles. Summing on one horizontal cycle gives doubling or division by three on the next. Commutation makes each image a whole horizontal cycle. Returning to the original cycle would force $`2^i=3^j`$ for $`i+j\gt0`$. Positive digits exclude this.
3. A zero has a path in each direction, hence backward endpoints. Commutation gives a common lower left corner. From that corner the rectangle of reachable coordinates is injective by resetting each coordinate with inverse steps and exhaustive by closure and connectedness. [Grid.lean](../logic-clock-connected/Grid.lean) checks these implications under the stated hypotheses. Counting zeros once by rows and once by columns forces the same length $s$ on both axes. No second computation can be joined across a nominal cut. Conversely signs of column minus row and [finite floor differences](../logic-clock-connected/squares.md#realizing-every-side) supply these fields for every square.
4. Use the [exact history rule](../logic-clock-connected/squares.md#machine-and-exact-cost). The tapes begin blank with heads at zero. A simultaneous choice of joint instruction, reads, writes, unit moves or stays, and state change costs one transition. Use a common indexed instruction across a nonlast row. Check reads at heads, legal moves, writes, all unchanged symbols and each next head's exact arrival from a neighbor or the same cell. Missing edges cannot supply head bits. A one-sided tape cannot cross the left end. Two tracks at each absolute position with a shared origin can represent a two-sided tape. Require a legal accepting stop on the last row with no extra transition. A forced halt has no continuation. A state with both an optional stop and instructions may choose either.

[Assembly.lean](Assembly.lean) checks the deduction from local cell hypotheses to the square count. The theorem `Readout.square` starts with a nonempty finite cell set, two permutations whose undirected neighbor sets satisfy the parity decomposition, connectedness of their action, and the four commutations of the decoded steps with stays. It assumes the local sign, digit and carry equations. It derives a zero, a common corner and the square count without assuming any particular block sizes, rectangularity or a marked cell. It uses [the earlier row obstruction](../logic-symmetry-degree/ClosedRows.lean) and the coordinate theorem above.

The rows thus give exactly $t=s-1$ transitions. In the reverse direction every accepting run fits this square since each head travels at most $t$ positions, even including the last move. Complete its logical moves by the two clipped permutations and then realize their cubic graph. This proves (1). At time zero the two fixed points leave a connected one-cell graph of cost $`C_M`$. The initial and final row checks both apply. Dropping connectedness would give all nonempty finite sums by disjoint union.

The compiler, including any expansion of macros into explicit syntax, is computable before receiving $t$. Its full cost depends only on $M$. The positive size map starts at $`C_M`$ and increases by $`C_M(2t+3)`$. From unary $t$, make two rows of $t+1$ marks. For each mark of one, scan the other and rewind, writing $`C_M`$ symbols per pair. Time including writing is $`O_M((t+1)^2)`$.

## Limits of direct composition

Two commuting permutations of one connected cell set act transitively by automorphisms of their undirected neighbor graph. Indeed either permutation carries each generating edge to another edge of the same form, and their inverses do too. Connectedness gives a word sending any cell to any other. All distinct-neighbor counts would coincide. A square of side at least three has counts two at corners and four at interior points. Thus **no** commuting pair on those very cells could preserve that edge set. This explains why one must move the test to the logical steps.

Also, at an interior cell each of the two permutations must contribute two different neighbors in any representation with exactly the grid edges and no extra cells. A cycle of length one or two cannot contribute two. A cycle of length three would put a triangle in the grid. The cycle bound of four in [the construction](blocks.md) is therefore best possible under these representation requirements. This is a bound on permutations of cells, with no assertion of minimality of the graph coding or any inspector running time.
