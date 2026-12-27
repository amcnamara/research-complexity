# One sentence per machine with a rectangular clock

Fix a blank nondeterministic machine $M$ as in the [checked statement](https://github.com/amcnamara/research-complexity/blob/10da02e94861998767383813165a5bb36897c43b/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-next/review.md). It has finitely many two-sided tapes, at least one. Heads start at zero. One table entry reads all heads, writes, changes state and moves each head by at most one, simultaneously. Accept at a designated halt, possibly at time zero. Count distinct table indices even for duplicate instructions. No step leaves a halt.

Let $`H_M(t)`$ count accepting histories of exactly $t$ steps. Use the [two-name encoding](blocks.md) with a deterministic finite automaton described below, taking $q$ to be its number of transition letters. Its effective block size $K$ depends only on $M$. For **any** fixed first order on $N$ points with its own successor, the number of true second orders with their own successors is

```math
a_M(N)=\begin{cases}H_M(t) & N=P_M(t)=2K(t+1)(2t+1),\quad t\ge0,\\[0pt]0 & \text{otherwise}.\end{cases}
```

Every true order becomes false on exchanging ranks 1 and 2 in order two alone and taking its new successor. Those points are also the first two in order one. Hence the exact disagreement sizes are precisely the images of accepting times. There is no structure to choose beyond the two orders on this one carrier.

## A regular check before imposing equality

Use the fields of the [pinned machine application](https://github.com/amcnamara/research-complexity/blob/f7b97b91586ae220bc5232f376214b3cb1caca4e/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-fo/machine.md) as one finite symbol per cell. There are left, right, top, bottom and origin flags, two travelling markers, one symbol and one head bit per tape, and a tag. An ordinary tag is a transition index with a specified source and target. There is exactly one stop tag per accepting state with that state as source. Each **event** consists of a side and a whole cell. There are no separators or extra points.

A row is nonempty. Its left and right flags are exactly first and last, allowing both on a singleton. Its tag and the top and bottom flags are constant. Bottom means precisely a stop tag. Require one origin and one head per tape. At the left edge the west marker is present exactly on bottom rows. At the right edge the east marker is present exactly on bottom rows. A top row has initial source state, blank symbols, and both markers and all heads coincide with the origin.

Read the following trace using finite control. The descriptions of whole rows specify the language, with no row kept in memory.

1. Read one top row on $F$ alone.
2. Until the most recent front row is bottom, read a group of pairs, each $`F(y),R(x)`$ in that order. The $x$ cells must make one old nonbottom row, top exactly in the first group. The $y$ cells make one new nontop row. Require simultaneous left and right flags and the transition checks below.
3. Read a single bottom row on $R$ alone, top exactly if there were no groups. Require end of input.

In a group the old and new origins agree columnwise. The new west marker at a column equals the old west marker one column to the right, and the new east marker equals the old east marker one to the left. Missing neighbors have value zero. The old tag's target must be the new tag's source. At each old head require the specified read and the new written symbol, and check that the move fits the borders. Copy every other symbol. For each tape with move $d$, the new head bit at column $j$ equals the old bit at $`j-d`$, again zero off row. All tapes use **one** old tag.

This is regular by a left-to-right scan. Retain the first half of a pair until the rear event, and keep the previous two pairs to check the central column when its right neighbor arrives. Use missing neighbors at the ends and flush the final check on seeing the right flags. Check common fields, prescribed boundary flags and counts capped at two in parallel. Top, bottom and the current phase determine all group boundaries. These operations have finite ranges. They yield an effective deterministic automaton with no empty transitions, taking an accepting state at the end of the last rear row. A rejecting sink or a partial transition table works. If there are no tags use the always-false case. Distinct transition indices in the **machine** remain distinct in cell symbols even if their actions coincide.

## Why the local checks suffice with equal projections

With $t$ groups the front lists rows $`0,\ldots,t`$ and the rear lists the $t$ old rows followed by its last row. Equality of the projected **symbols**, including right flags, forces equality row by row at these very indices. Thus each group compares consecutive rows of one history. In particular it cannot start a fresh configuration in the middle. All rows have one width since the two ends match within every group.

If the top origin is at zero-based column $p$ and the last column is $r$, the two marker positions in row $i$ are $`p-i,p+i`$. They cannot leave the row because arrival at their respective borders before the bottom is forbidden. At the bottom $`p-t=0`$ and $`p+t=r`$, so $`p=t`$ and $`r=2t`$. The case with no groups forces both ends at the origin, giving just one front event followed by its identical rear event. The heads, reads, writes and states now recover a real accepting history on positions $`-t,\ldots,t`$ with blank exterior.

Conversely any such history fits those positions by the unit move bound. Put the origin at column $t$, set the two markers by the formula just proved and fill all fields from that history. The trace is forced, with row-major projections and exactly $`2(t+1)(2t+1)`$ events. Its deterministic automaton run gives one transition sequence. Equality between matched events concerns the cell, **excluding** the side and automaton control. The block lemma gives one second order. Distinct histories differ in a field and hence in the decoded sequence. This proves the count.

## Translating bounds, in either direction

The increment $`P_M(t+1)-P_M(t)=2K(4t+5)`$ is positive. Through unary $u$ steps, ask for disagreement through $`P_M(u)`$ points. Complement the answer if the inspector reports invariance. Writing that bound costs $`O_M((u+1)^2)`$ time by nested unary loops. Conversely, for the compiled sentence and any horizon $h$ below $`P_M(0)`$ return no disagreement. Otherwise take the greatest $t$ with $`P_M(t)\le h`$ by polynomial scanning and ask for acceptance through $t$. For exact inspection also require equality to the image and ask for exact acceptance. An inclusive answer need not distinguish a later acceptance from an earlier one.

The [three-name verdict](https://github.com/amcnamara/research-complexity/blob/10da02e94861998767383813165a5bb36897c43b/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-next/review.md) on a fixed path has $`Q_M(t)=K_M(t+1)(2t+1)`$. Convert an arbitrary inclusive horizon $h$ on the present side to $`\lfloor K_M h/(2K)\rfloor`$ on that side, and one on that side to $`\lfloor 2Kh/K_M\rfloor`$ here. In both cases an integer image is below or equal to the new bound exactly when the corresponding image was below or equal to $h$. For exact queries use the image test before converting. Only counts of true traversals at paired sizes transfer directly. Ambient factorials, and therefore fractions and counts of arbitrary disagreeing pairs, can differ.

## Uniform inspection for arbitrary descriptions

There is also a converse for **any** sentence of the four-symbol fragment. To recognize disagreement at size $j$, fix the first order canonically by relabelling, guess two permutations on the same points, form their genuine successors and evaluate twice. This has an effective polynomial upper time bound per sentence, by enumerating variable assignments. Alternatively guess one order and a marked adjacent exchange. At $j=0$ or $1$ always reject. No extra structure is guessed differently between the evaluations.

Here is the [counted clock](https://github.com/amcnamara/research-complexity/blob/d91c3f54d1cefa8b5bd9fd57161531cd0f215f97/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth/queries.md#why-one-description-suffices) to turn this unary check into one blank machine. Guess $j$ marks on a data tape and $d$ timer tapes in parallel. Write a left delimiter and move right, write each mark moving right, write the right delimiter moving left, return across the marks and stay one tick at the left delimiter. This takes $`2j+3`$ steps. Signal the first timer every subsequent step. Each timer moves on a signal until reading the opposite delimiter, at which point it stays, reverses and signals the next timer on that same transition. There are $`j+2`$ signals per reversal. The product transition table implements the finite cascade. Run the check on separate tapes in parallel and store success. Allow acceptance only at the first final signal,

```math
T(j)=2j+3+(j+2)^d.
```

Choose $`d\ge1`$ effectively from the evaluator cost so the check always finishes before that signal, including initialization and small sizes. A branch that never finishes guessing cannot accept. The map is strictly increasing, so through $n$ points ask once for blank acceptance through $`T(n)`$ transitions.

The same construction applies directly to the program's [least fixed-point inspector](../../../../../../STATE.md). Guess a single structure at exact size $j$ and two orders. Its fixed relational tables cost polynomially many bits. Each positive fixed point of arity $a$ has at most $`j^a`$ strict additions in its iteration from empty. Structural induction including nested iterations gives the effective polynomial needed for the timer. Compose with $P_M$ to reduce to the four-symbol question. In reverse use one input successor path and an auxiliary order in the full inspector. Guard by the path property using reachability, reject off paths and define the first comparison from the path and the second successor from the auxiliary order. On a spanning path reachability by a positive number of steps is the first strict order. The guard is independent of the auxiliary order, so it adds no disagreement. This direction preserves size.

All these reductions are deterministic and effective in the description. The descriptions are fixed **before** any horizon arrives. Only the evaluators used inside a compiler need effective clocks. A single inspector polynomial per fixed description, with no computable degree assumed, transfers both ways. Global existence only tests whether any acceptance ever occurs. The construction implies undecidability of that global question by hardwiring the input to a halting test. This fact alone gives no bounded running-time conclusion.

## Replay

Run `python3 -B programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/rows.py`. The [controls](rows.py) use two tapes, outward and return moves, duplicate initial instructions, times zero through eight, and whole lists for convenience. All 17 indexed fixtures passed. The checker rejected 2,098 proper prefixes and as many single-event deletions, and 10,490 field changes made consistently in both projections. Changing just the rear copy of the old top tag to its duplicate instruction passes the regular checks and fails projection equality. The bound comparison tested 993,152 inclusive horizons over two scale pairs and all subsets of times zero through five. These tests do not build the full automaton for arbitrary machines.
