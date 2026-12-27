# Which starts fail when every head is absent?

Use the original [square rule](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md) and [one-isolate parser](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md). In particular, take the product alphabet before testing the predicates. A corner letter with every head bit zero is a letter. Failing a test on that letter does not make its port code unreadable. Use the one-sided tapes and the forced accepting halt from [the fixed clock](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md). The distinction between the tag and an enabled instruction is essential.

## Put a walk on a square

Fix a walk of $w-1$ indexed joint instructions from the initial state to the accepting halt, matching consecutive target and source states. Only state incidence is assumed. Use $w\ge2$. Rows $0$ through $w-2$ carry their corresponding instruction tags including the source state. Row $w-1$ carries the accepting state and its stop tag. Give every cell the tag of its row, a blank symbol on each tape and **all head bits zero**.

Use coordinates $`0\le i,j\lt w`$, with $h$ incrementing column $i$ and $v$ incrementing row $j$, both modulo $w$. Set $X$ at column zero and $Y$ at row zero. Write $L=h^{-1}u$, $R=hu$ and $U=vu$ at the current cell $u$. A horizontal comparison is cut at $X(R)$ and a vertical comparison at $Y(U)$.

* The maps commute and the flags obey $X(u)=X(U)$ and $Y(u)=Y(R)$. Give $u$ the sign of $i-j$. Across uncut horizontal edges the allowed sign pairs are $`(-,-),(-,0),(0,+),(+,+)`$. A first sign is nonpositive and a last sign nonnegative. The vertical tests use reversed signs. All pass.
* Use the [finite digit and carry fields](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.md). Start the row slope at $`\alpha=1`$. Use $`(p,q)=(2,1)`$ when $`\alpha\le3`$, else $`(1,3)`$, and set the next slope $`\beta=p\alpha/q`$. Both lie in $[1,6]$. At column $i$ use digit $`d_i=\lfloor(i+1)\alpha\rfloor-\lfloor i\alpha\rfloor`$ and carries $`C_i,C_{i+1}`$ where $`C_i=p\lfloor i\alpha\rfloor-q\lfloor i\beta\rfloor`$. Thus $`-p\lt C_i\lt q`$, the digits are between one and six, adjacent carries and multipliers match on uncut edges, and $`p d_i-q d'_i=C_{i+1}-C_i`$ for next-row digit $`d'_i`$. Use an unused successor slope for the last row. Its vertical comparison is cut.

## Check the machine at the current cell

Here are the machine predicates, with the same orientation as the [two-tape executable instance](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/integration.py). They apply to every tape including data, work and timers.

1. Require equal tags at $u,R$ if the horizontal edge is uncut. The tag choice is literally the same joint instruction across the row. The table includes its entire read tuple, write tuple, move vector and target state.
2. If $Y(u)$, require the initial state, every symbol blank and $H(u)=X(u)$ separately for each tape's head bit $H$. The last equality fails just at $(0,0)$, simultaneously on all tapes.
3. If $Y(U)$, require an allowed stop at $u$. The clock's accepting halt is unconditional. There is no transition out of it and no comparison to the first configuration across the cut. Otherwise require an instruction and require the state at $U$ to be its target. This holds by the walk, including on the step into the halt.
4. On each transition let $(r,s,e)$ be one tape's read, write and signed move. If $H(u)$, require symbol $r$ at $u$, forbid $e=-1$ at $X(u)$ and forbid $e=1$ at $X(R)$. Require symbol $s$ at $U$ if $H(u)$ and the current symbol otherwise. Hence even a delimiter write, a nonblank read or a left move on a row with no heads imposes only blank copying on the symbols.
5. Require the next head bit $H(U)$ to equal the arrival

```math
[(e=1)\land H(L)\land\neg X(u)]\lor[(e=0)\land H(u)]\lor[(e=-1)\land H(R)\land\neg X(R)].
```

All three terms are false, even next to the corner. This is why putting heads just at the initial corner could spoil other cells. Timer reversals and control choices are already part of the selected joint instruction. The rule has no separate row-wide test for existence of a head.

## Lift to one uncoloured graph

For alphabet size $Q$ set $k=Q+10$ and $c=3+8(k+1)$. Use the original [port construction](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.md). Three hubs and eight arms with side leaves use $c$ vertices. The tail has $c$ vertices except at $(0,0)$, where it has $c-1$. Attach opposite tips according to the two permutations. Each tip has one external mate. Distinct tips, disjoint cells and the prescribed internal paths give a simple undirected graph of maximum degree three. All joins, including those across cuts, are present.

In the one-isolate mode every tail position is eligible. The root codes $2$ and $9+\ell$ for letter index $`0\le\ell\lt Q`$ remain visible because even the shortened tail exceeds the arm test depth. The parser reads the letter before testing that prescribed length at **each** visited cell. Reciprocal joins, directions, all checked neighbours, walk prefixes and the common destination of $hv,vh$ are correct throughout. Only the cell containing the start must pass its own letter rule. The destination check never calls that rule recursively. This is the distinction between `neighbors` and `allowed` in [the pointed replay](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/pointed.py). By the parser's disjointness and unique roles every nonisolated successful start is on its own cell's eligible tail. The graph is covered, so a failed tail cannot vote via a different parse.

With at least one square and $J\ge1$ isolates the global guards pass. Two nonadjacent nonisolated vertices already occur inside a cell. Exactly one isolate votes if $J=1$, otherwise none. Thus a square contributes $`2cw^2-1`$ vertices and $`c(w^2-1)`$ votes. The failed block loses $c-1$ eligible votes, and the missing final tail vertex was never included. For $k'$ squares of total area $S$ and no other components except the isolates, the exact counts are

```math
n=2cS-k'+J,\qquad b=c(S-k')+[J=1].
```

These are counts on the same graph for every singleton, with the original two variable names. Colours and tags above specify the construction and are encoded by the arms.
