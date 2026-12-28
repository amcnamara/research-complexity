# Actual cell marginals can miss a linear obstruction

This is a structural test of the [square history rule](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md#transition-counts-including-zero). Fix a blank one-sided multitape machine. Fix the two coordinates of each cell of the modular square of side $s$, with the horizontal and vertical cuts entering column and row zero respectively. Keep the entire finite letter. In particular each row contains its **indexed joint instruction** at every column, or its accepting stop. The first row is the blank initial configuration, there are $`s-1`$ transitions, and the last row must stop. No configuration update wraps around. We may use deterministic sign and digit witnesses from [the square construction](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md#why-a-corner-exists-before-balance-is-used) at every side, independently of the history.

Write $r$ for the maximum local rule arity, including the tests of the boundaries and horizontal tag equality. For $`k\ge r`$, give **every** subset of at most $k$ cells a joint probability law on its letters. Impose restriction to every subset, and probability zero for every forbidden tuple of each contained rule. This includes the unique empty law and gives agreement on intersections even for scattered sets. For a rejected side let $`K(s)`$ be the least such $k$ for which no family exists. Every true history supplies point masses at all levels. A joint law on the entire square forces an actual history in its support.

**Claim.** One fixed machine accepts exactly sides $`3N+6`$ for integers $`N\ge1`$. On **every sufficiently large** side $`s=3N+5`$ it has

```math
K(s)=\Theta(s).
```

One component of this machine, with no accepting computation whatsoever, will also be a fixed table for the universal test. Its input never needs to specify a graph.

## A bounded number of ordered lists

Use [Bourgain and Yehudayoff, *Monotone expansion*, Theorem 0 and pp. 1–2](https://arxiv.org/pdf/1108.2555#page=2). For every $N$ take two ordered sets $L,R$ of $N$ vertices each. There is a bipartite graph with its edges partitioned into constantly many increasing partial matchings and a fixed $`0\lt\epsilon\le1`$ such that

```math
|\Gamma(A)|\ge (1+\epsilon)|A|
\quad (A\subseteq L,\enspace |A|\le N/2).
```

Here are the details ensuring the matching and size conventions. Partition the unit interval into $N$ equal open intervals up to endpoints. For each increasing map in their theorem join intervals when the image of the first overlaps the second in positive length. For the union of the left intervals in $A$, the measure of the union of all images is at most $`|\Gamma(A)|/N`$. The continuous expansion gives the bound. The uniform derivative bounds there, above and away from zero, bound both degrees per map independently of $N$. Split each map's edges greedily into at most $`2\Delta-1`$ matchings for degree bound $`\Delta`$, since each edge meets at most $`2\Delta-2`$ others. Strict increase precludes inversions within any matching. We only use existence and may leave some matchings empty.

Add a separate identity matching of colour zero. Parallel edges have separate bits. Fix $D$ colours in total, independent of $N$. Each colour can be read in exactly the order in which it was written, with omissions allowed at **both** ends. This order is what permits a linear transition count. The graph is connected. Every component contains a left vertex and, by the identity matching, equally many right vertices. In a disconnected graph the smaller left part of some component would violate expansion.

## Moving one parity defect

Require odd incident sum at the first left vertex and even sum everywhere else, over the field of two elements. The system is impossible by summing. Nevertheless any set $F$ of edge bits with

```math
|F|\lt\epsilon N/8
```

gets a law as follows. The graph after deletion of $F$ has a unique component containing strictly more than half the **left** vertices. Otherwise take a union of components with left size $a$ between $`N/4`$ and $`N/2`$, by taking one such component or accumulating smaller ones. Its right size is at most $`a+|F|`$ by the identity edges. At most $`|F|`$ additional right vertices can be original neighbours. This contradicts $`\epsilon a\le 2|F|`$. For nested deleted sets the component for the larger deletion is contained in that for the smaller one.

Pick a defect vertex in this component. Toggle its required parity and take the uniform law on **full** bit assignments meeting all modified equations, then restrict to $F$. Such assignments exist by eliminating leaves of a spanning tree with arbitrary off-tree bits. The final equation holds by even total parity. Moving the defect along a simple path outside $F$ toggles the path bits. This gives a bijection of full solution sets preserving each restriction to $F$. Hence the law is independent of the choice. Restriction from a larger observed set works by using its defect for both sets, by nesting. For $`N\ge3`$ any vertex whose entire star is observed is isolated after deletion, hence cannot be the defect. Its true equation holds with probability one. These are exact dyadic laws, since the off-tree bits parameterize each full fibre.

This argument uses the established parity obstruction. Compare [Thapper and Živný, Theorem 7.1 and Lemma 7.4](https://arxiv.org/pdf/1606.02577#page=33) on torus instances and [*On Small-Depth Frege Proofs for Tseitin for Grids*, Lemma 3.2](https://ieee-focs.org/FOCS-2017-Papers/3464a097.pdf#page=3) for moving an inconsistency. Here each observed set can choose its own defect, while the induced **probabilities** must coincide on overlaps.

## From laws on bits to laws on letters

Suppose each output variable has a fixed set of at most $B$ input bits and a fixed function of them. For a set $S$ of outputs take the law on the union of their sets and apply all their functions jointly. Thus $`Bk\lt\epsilon N/8`$ suffices for all requested laws. Restriction commutes with this operation since the functions do not depend on $S$. A rule holds if, whenever all its outputs are observed, the input law on their union almost surely forces the rule. Dependencies may be padded by a whole star for this purpose. In particular this argument does not assert the existence of one bit assignment satisfying all stars.

## A single fixed table

Use one tape per colour. A blank and a delimiter are distinct from the two bit symbols. The following finite instructions describe the **bad** mode. The number $N$ is the eventual number of writes on colour zero. The machine does not know it.

| Phase | Moves | Joint action |
|---|---:|---|
| Start | $1$ | Require all blanks, write delimiters at zero and move right. |
| Write | $N$ | Choose a subset including zero and one bit per chosen colour. Require odd sum on the first tick only, even thereafter. Append those bits by writing on blanks and advancing just the chosen heads. Choose whether this is the last write. |
| Return | $`N+1`$ | Until all heads see delimiters move each head seeing a nondelimiter left, holding the others. Preserve the tapes. |
| Reset | $1$ | When all see delimiters move all right. |
| Read | $N$ | Choose a subset including zero. Consume a present bit on each chosen tape by advancing without changing it. Require even sum of the consumed bits. Hold the other heads. |
| Finish | $1$ | Only when all heads see blanks, enter the accepting halt. |

Every write and read subset and every last-write decision fits a finite joint table. Reads include the symbols on idle tapes. A missing instruction rejects. Return takes the stated number of moves since tape zero advanced every time. On any accepting path tape zero forces exactly $N$ read ticks, and finish forces every written bit to have been consumed exactly once. This contradicts total parity, **for every possible pair of subset schedules**, even if unrelated to an expander. The bad mode alone gives a fixed table $`e_-`$ rejecting every input, as a nonempty initial word also fails start.

For the two-mode machine add one alternative initial tick which stays on the blank tapes and routes to a copy with all write sums even, including the first. This good mode accepts for every $`N\ge1`$ by using only colour zero and all zero bits. Every acceptance takes $`3N+5`$ moves by the same tape lengths. No other acceptance or delayed stop is available. Hence every $`3N+5`$ **side** is rejected, including by this machine with infinitely many yes sides.

## The joint laws on actual cells

On such a rejected side of large enough size prescribe the bad mode. Use the active colours at successive left vertices for the write schedules, the corresponding right vertices for reads. The final write flag is fixed. Monotonicity means that the bit at each read head is precisely the edge bit written at its other endpoint. All head locations, stages and tape lengths are fixed. At any time the symbol in any one tape position is prescribed by geometry and time or is a single specified edge bit. This includes positions passed again on return and reset. The first row has the genuine blank data and heads at zero. The furthest position is $`N+1`$, within the square. All heads see blank at finish. The last row is the accepting halt with stop, and uses no outgoing move.

For each nonfinal row prescribe its single indexed instruction from the schedule, its full tuple of scanned symbols, and the bits chosen on a write. Use precisely that index at **every** column. Within the table choose a fixed representative if rows are repeated. On inputs failing the required parity use any total default letter for the function. Include the entire parity star in the dependencies of each cell of this row. Those inputs have zero probability in every such law. In addition to the at most $D$ bits in a star, at most $D$ scanned and $D$ stored bits suffice per cell, so take $`B=3D`$. All other fields can be fixed, including all geometric witnesses.

To check any scope, use the common edge assignment on its dependency union. In each mentioned row the instruction exists with probability one by the star test, or is unconditional given the indicated symbols. At a head its read and write are those for that bit and that step. Elsewhere symbols persist. Arrival flags and state changes follow the fixed schedule, including the turn at the delimiters and the last move. The next configuration fields used by the rule are defined from the **same** bits. Tags agree along the row. These verifications require no choices at intermediate unobserved rows. Repeated visits and identical configurations with different future choices cause no identification of distinct coordinates. This proves support and overlap for arbitrary sets of actual letters. Thus $`3Dk\lt\epsilon N/8`$ suffices even though no history exists.

## Upper bound and a deterministic control

We use two elementary facts also useful for a universal clock.

* Conditioning on a positive event at one cell gives consistent laws of level one less. For each remaining set adjoin the conditioned cell, restrict to the event, divide by its common probability and project. Keep the cell in the system. Every old local zero is preserved.
* Any singleton field forced with probability one is forced jointly in every available scope containing it. Thus row equality propagates a fixed tag or any fixed part of it for free. If a configuration is fixed, every head can enforce the read and boundary test there, and the tag distribution is identical across the row. It is supported on the intersection of those finitely many restrictions. A fixed instruction then forces the entire next configuration field by field through the separate update scopes. These arguments apply already at level $r$.

Starting with the forced blank configuration, choose one positive tag at column zero per row by conditioning as necessary. At level $`r+s`$ this leaves at least $r$ throughout. All configuration fields and tags are now forced, including the stop. Supply the independent geometric witnesses if needed. This proves $`K(s)\le r+s`$ on every rejected side, and completes the order bound. If every reachable configuration has at most one possible instruction and a stop is tested only on the required final row, no choices are needed, apart from immaterial copies of a stop or identical instructions. For instance a blank machine taking one forced stationary move to its halt is exact at level $r$, including on side one. This upper argument uses the row-wide tag of this rule.
