# Repeated tests inside one history

Use the [two lists and moving-defect laws](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/streams.md), the [unary universal scan layout](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md#fixing-the-universal-scans) and the [one-isolate named-ball representation](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/graphs.md) at `e886a6afa418c785bc597c14cd853b41d5f3b114`. These are premises from a candidate, so the details used below are explicit. The present argument changes the **described** table in a universal input. The physical universal machine, timer exponent, graph alphabet and sentence stay fixed.

## Shared source of the choices

Use the ordered bipartite expanders of [Bourgain and Yehudayoff, Theorem 0 and pp. 1–2](https://arxiv.org/pdf/1108.2555#page=2) at size parameter $N$. As in [the matching reduction](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/streams.md#a-bounded-number-of-ordered-lists), use their increasing maps on equal intervals and bounded degrees to split into constantly many order-preserving partial matchings. Add a distinct identity matching, colour zero. There are $D$ colours in total, $N$ vertices on each side and at most $DN$ edges. Parallel edges have separate bits. For every set of at most half the left vertices, the neighbourhood is at least $`1+\epsilon`$ times as large, for a fixed positive $`\epsilon`$.

Demand odd sum at the first left vertex and even sum elsewhere. Total parity makes the demands incompatible. To recall why every small set of edges can still receive probabilities, let $L$ be the largest integer strictly less than $`\epsilon N/8`$. Delete a set $F$ of at most $L$ edges. There is a unique component containing more than half the left vertices. Otherwise take a union of components with between a quarter and half of them, taking one or accumulating smaller ones. If the left size is $a$, the right size is at most $`a+|F|`$ by the identity mates, with at most $`|F|`$ more original neighbours. This contradicts expansion. The components so chosen nest under more deletions. Before any deletion the graph is connected, since identity mates keep both sides equal in each component and a smaller component would violate expansion.

Toggle one demand at a vertex of the large component and project the uniform law of full solutions of the changed system onto $F$. The changed total is even, so arbitrary off-tree bits extend by elimination along a spanning tree. Moving the toggle along a path outside $F$ flips its path bits and preserves the projection by a bijection. Nesting now proves exact restriction to any subset. No observed full incident star contains the defect at its centre for $`N\ge3`$, since such a centre is isolated after deletion. The support on $F$ is a coset of $`C|_F`$, where $C$ consists of all edge assignments with even sum at **every** vertex. Indeed the difference space of the full solutions is $C$ for every defect. Each fixed addition from $C$ preserves all the observed star tests. Use these same source laws throughout a square.

## A fixed table with a clean return

Use one one-sided tape per colour and a single accepting halt. Call the table $P$. Begin with one stationary move to state $`Q_0`$ on all blanks. In either $`Q_0`$ or $`Q_1`$ all heads are at zero and all tapes blank. Allow stationary waits and the following excursions.

* A real test can start from either state by one stationary move into the **same** entry state. Allow any number of stationary waits there. Execute the [bad stream test](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/streams.md#a-single-fixed-table) with its first odd write, subsequent even writes and all even reads. Explicitly, write delimiters at zero and move right. At each writer choose a subset containing colour zero. Write one bit and advance on each chosen tape, holding the others. Check the prescribed parity of the written bits and choose when to finish writing. Rewind to the delimiters, each tape holding once there, then move all right. At each read advance on a subset including zero, requiring a present bit on each and even parity of the consumed bits. Leave all symbols intact during the read phase. Finish by one stationary tick requiring all blanks under the heads. This tick enters cleanup.
* For cleanup rewind again to the delimiters, erasing every nondelimiter as it is left, and hold at the delimiters. When all are there, erase all delimiters in one stationary tick. Allow waits in the common exit state and one stationary return to $`Q_1`$.
* From $`Q_i`$ also allow a dummy copy with separate states, even writes throughout, the same motions and cleanup, and return to $`Q_i`$. There is one stationary accepting transition from $`Q_1`$ only. The start state never accepts.

Every rule here is a finite list of joint instructions, including the reads of idle tapes and all simultaneous direction choices. Only a real test could first reach $`Q_1`$. On **any** completed real test every appended bit would have been consumed exactly once. The mandatory tape gives the same positive number of writers and readers. Finish excludes leftovers. Odd total written and even total consumed contradict one another for all possible subsets. So $P$ has no genuine success, irrespective of elapsed time.

To give the direct control infinitely many yes sides too, take a separate machine $`P^+`$ adding the option at the very initial state to halt successfully in one move or to make a pair of blank stationary moves back to that initial state. The original alternative still enters $`Q_0`$ and never returns to the initial state. Hence $`P^+`$ accepts exactly the positive odd move counts. The universal input below uses $P$.

## Exact timing of a slot

Take an integer $G$ for waits, to be chosen after the graph radius is fixed. It is a chosen history length, never encoded in the machine. In one slot use $G$ entry and $G$ exit waits. For $N$ writes and $N$ reads choose the left and right incidence masks in their given orders. Each tape is a list ordered identically at both ends of its matching. On a real test use its assigned edge bits, translated by one fixed member of $C$. On a dummy use zeros. The active and dummy head paths are identical. The two rewinds each need $`N+1`$ moves, since the mandatory tape ends both scans at position $`N+1`$. The time per slot is

```math
\ell=1+G+(3N+4)+(N+1)+1+G+1=4N+8+2G.
```

For a total move count $H$ use one initial move, $G$ initial waits, $m$ slots, the remaining waits in $`Q_1`$ and the final accepting move. Set

```math
m=\left\lfloor\frac{H-2-2G}{\ell}\right\rfloor .
```

The final waits number at least $G$. There will be a nonempty set of real slots. Thus the proposed sequence reaches the final halt on exactly move $H$. It has only local probabilities inside the real tests, with no genuine full computation. The dummy state before and after the first real test can differ. This difference is deterministic once the schedule is chosen.

## Direct history letters

For every sufficiently large even $H$, use side $`s=H+1`$ for $`P^+`$. The actual machine rejects at this side. For any selection of active slots use the initial transition into $`Q_0`$. Prescribe each real slot as follows, first in the unshifted bits.

Each head position, state and mask is fixed. A given symbol in any configuration is fixed or is a particular edge bit. The complete indexed transition uses at most $D$ currently scanned bits plus a whole incident star of at most $D$ bits for an append or read. Repeat the same index at every column of the row. In the cell's own column add at most $D$ stored bits. Pad every nontrivial transition by its entire tested star even if a smaller part would identify the index. Put arbitrary defaults on impossible local patterns. Any observed full star satisfies its required parity with probability one. It follows that all reads, arrivals, copies, erasures and legal moves hold on their respective scopes, even on a rewind with idle heads. A symbol visited twice refers to the same translated bit. The initial state is blank with heads at zero and the final row stops, with no update into the first row. The furthest position $`N+1`$ fits. This gives a constant $`B_0=3D`$ for the dependence of an entire cell. The dummy and waiting parts are deterministic.

No bit remains on any tape after cleanup. The only dependence on the entering ready state is outside the actual test and separated from it by the entry waits. The first and last active slots need no distinguished payload tag. These facts will allow a common comparison of active blocks.

## The same physical universal clock

Use the actual [CLOCK framing and ledger](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md) with the [full scans fixed in the marginal construction](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md#fixing-the-universal-scans). For the fixed encoding $e$ of $P$, use

```math
f(w)=1^{|w|}0w,\quad y_a=f(e)f(\varepsilon)1^a,\quad H=2^a,
\qquad j_a+1=JH .
```

Here $`j_a`$ has binary expansion $`1y_a`$, and $J$ is one plus the integer with expansion $`1f(e)f(\varepsilon)`$. Appending $a$ ones gives the identity. Use the exact side

```math
s=2j_a+4+(j_a+2)^d.
```

The integer $d$ belongs to the **previously fixed** simulator. The inner budget includes the configuration reached on move $H$. The sequence above uses its last permitted move. No inner path really accepts, and the outer schedule is strictly increasing in its positive guess. Thus this side rejects. Neither a different word at the same time nor an optional later halt of the outer machine is possible.

There are two locality issues. A scheduled slot must occupy the same physical interval in all the comparisons. And a physical letter there must have bounded dependence on source bits. Both use properties of the fixed scans.

1. The table scan passes every padded record, with a select-or-skip choice and a scratch sweep and return at every record. Every successful local step uses exactly one selection. All equality tests on padded fields run to markers and keep only failure information. The full buffer passes and head-mark updates depend in their routing at most on framing, counter, head marks and movements. The two bit values cost the same ticks. Neither the index of the chosen record nor the simulated state code affects the length of a successful nonterminal step with these paths. Simulated head paths agree even between a dummy and a real test. All simulated transitions before the final one are nonterminal. Therefore the physical block boundaries are fixed by the common schedule. Preparation, the outer unary guess, timer directions and relays are unchanged.
2. At each physical block simulating one move start with the canonical buffers and cleared scratch for the prescribed configuration. The proposed record, read comparisons and control choices use at most the current star and the scanned simulated bits. Include all of them regardless of the physical column. A symbol field away from a simulated head stores at most one old bit of payload. Copy and erasure do not accumulate payload information. Temporary copy registers have bounded delay, and the remaining comparison flags are fixed on valid local choices. There are constantly many physical heads, including the timers, so their simultaneous reads, the **indexed physical instruction** and all the symbols at any one column have a fixed dependence bound $`B_0`$. As in [the block argument](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md#locality-at-a-physical-tick), one can union over the constantly many local record possibilities. A whole star is included in each source cell of a block that needs it. For every allowed local pattern the block ends in precisely the next canonical configuration, even though there need be no single assignment legal in every block.
3. The old buffer and scratch are erased and temporary registers reset between simulated moves. Once the simulated cleanup has erased the delimiters the canonical buffers therefore have **no** earlier random bits in them. Likewise after the common entry move for a real test the former ready state has disappeared. The state code, buffer roles, loop counts, nominal time and timer positions at a fixed active interval are independent of all the other activations. Identical simulated positions through the dummies matter here. An implementation retaining a log of earlier data would require a different argument.
4. Preparation and the final hold are deterministic. The bound on all scans through $H$ inner moves applies to the prescribed locally successful blocks, since their lengths obey the same pass bounds, and answer storage precedes the final relay strictly. On that relay the proposed success enters the physical accepting halt. The final stop, first blank row, one-sided boundaries and all row tags obey the same rules as on the direct square.

Thus in either setting, bit dependence in a slot lies between the start of its stream test and completion of its cleanup, measured in **physical** rows. These boundaries can be fixed in advance. For the universal machine the first and last blocks in that interval include every tick that could still see a dirty buffer. The proof requires the stated scans of the published instantiation. A spectrum-equivalent test can change these properties.

## Graph blocks and actual unlabelled counts

Use the [original one-isolate construction](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md), [square proof](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md) and the [named-ball observations](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/graphs.md). For each of the two fixed outer machines choose its prescribed radius $`R=10c(W+5)`$ and then $`G=2R+4`$. Here $c$ is the number of off-tail positions per cell and $W$ bounds the walks of the rule. Neither the machine nor the compiler needs $G$ in its description. The number of names is exactly

```math
n=2cs^2.
```

Put cuts at the two zero coordinates. Use the sign of column minus row and the [fixed digit and carry witnesses](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md#why-a-corner-exists-before-balance-is-used) for this entire side. This fixes the single corner. Repeating a **time interval** never introduces a new cut or an additional corner. Keep the same slot names at each coordinate in all observations. The shortened corner contributes its last tail name to the sole isolate. Put that isolate at name one and all $`cs^2-1`$ genuine tail positions next, followed by all off-tail positions. Only the attachments coding the letters vary.

A full named induced ball depends on the square patch of grid offsets from $-R$ to $R$ at its block, using modular coordinates. Each graph edge crosses at most one grid step. The patch determines every internal edge, including between boundary vertices, all leaf positions and any visible tail. Set

```math
B=(2R+1)^2 B_0 .
```

For a proposed slot, take as its block of **graph names** all positions in rows from the beginning of its potentially bit-dependent physical interval through its end, padded by $R$ rows on both sides. No such block touches the vertical cut. An entire patch for one of its names stays within the interval padded by $2R$. The entry and exit waits last at least $G$ physical ticks each, so the patch stays clear of the incoming ready-state choice and the outgoing decision. It sees the same prescribed active template irrespective of every other activation. This includes tests on both sides of the horizontal cut and paths meeting the diagonal. Distinct blocks are disjoint. All names outside active blocks are deterministic for the chosen schedule, including those near both ends of the full history.

For each block name take the **union** of the padded dependence sets of the letters in its patch. This set has size at most $B$. Its function records the whole named ball, then the type calculation forgets the names. The unshifted response vector in [the counting lemma](balance.md) therefore includes precisely the geometric fields and true neighbourhoods at this absolute time. No equality of slopes, histogram of row signs, or row lengths of visible blank regions between copies has been assumed.

For any set of at most $k$ names with $`Bk\le L`$ take the law on the combined source set, translating inside each active block by its fixed circulation. On a shared patch the actual letters coincide, by the common functions in that slot. Patches from different slots can meet only on deterministic data. The star tests remain valid after translation. Every positive outcome extends simultaneously to a simple subcubic graph on the same names by filling other cells with letters having the prescribed flags. This extension is required to realize the observed balls, without any requirement on the missing ballots. All port cells are geometrically checked even in this completion. Every observed tail sees its whole starting rule and passes. No off-tail name can pass, by the compiler's disjointness argument. The isolate passes. This proves the exact assigned votes and hence exact balance of their indicators. The [counting lemma](balance.md#conditional-identity) adds one common nonnegative **integer** inventory for all the unlabelled types, including after conditioning on up to $`k-1`$ joint named balls. Summing over types after restriction also gives the corresponding inventory identities at every smaller radius.

## Price and quantifiers

Take the fixed dependence bound $`B\ge1`$ for the chosen outer machine and put

```math
N=\lfloor H^{1/(3B+2)}\rfloor,\qquad
k=\left\lfloor\epsilon N/(16B)\right\rfloor .
```

For large $H$ we have $`Bk\le L`$ and $`m=\Theta(H/N)`$. In both settings $`\log(2n)=O(\log H)`$. The slot threshold is at most a constant times $`N^{3B}\log^2 H`$, and $`H/N\ge N^{3B+1}`$ eventually dominates it. Also $`m\le n`$. The nonempty activation and common inventory therefore exist at every sufficiently large indicated size, with no change to the chosen time, square area or graph size.

By [the all-size compiler implication](https://github.com/amcnamara/research-complexity/blob/fc49d11bdf3fbabbffe70ac59fdcfda44104bbb5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-squares/review.md), a balanced graph at this $n$ would force a genuine accepting computation at this very side. Hence no such graph exists. The tested levels grow as a positive constant times $`n^{1/(2(3B+2))}`$ along the direct sequence and $`n^{1/(2d(3B+2))}`$ along the universal sequence, with the respective values of $B$. There is no sharpness claim. Each sequence uses **one fixed sentence**, one isolate, one corner and a single fixed graph radius. The inventory is chosen for each size and works through the indicated level. The constants need not be remotely small.
