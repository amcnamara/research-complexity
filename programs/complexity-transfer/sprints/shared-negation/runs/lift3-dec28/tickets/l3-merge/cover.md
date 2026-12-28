# Alternating a negative cover on one fixed graph

**MERGE · reuse · candidate application.** Two circuits can each reject their own piece of the negatives, accept every positive and return **opposite answers** on every live negative. On the ordered split family below the two specified bits cost exactly $k$ NOTs each and exactly $k+1$ together, even allowing arbitrary redesign. Both upper bounds fit the literal $`P^8`$ cap. The direct shared implementation, including the final AND, uses fewer physical gates than the two separate layouts with AND. The [cost table](gates.md#slack-at-the-original-cap) also prices the general [two-circuit replay](merge.md) on those very layouts.

The distinction is what the output must say. The pair identifies which piece rejected. Its AND only separates the two closures. On the negative chain forcing the pair's lower bound, the AND is constant zero. The result gives **no increase** in the known lower bound for the separator and **no growing saving** in its upper bound. A [quantitative test](#how-much-double-rejection-can-remove-a-not) measures how often a cheaper pair must give up that identification.

## One comparison throughout

Use the [frozen brief](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/shared-negation/SPRINT.md) and [ordered split convention](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds). At each sufficiently large order $v$ fix the labelled four-regular graph with its constants, split trees, ordering, matching and first-core-vertex singleton charge before any circuit or budget. There are $P=16v$ input bits, one for each local four-bit tuple at each vertex. Use deterministic nonuniform circuits with free inputs, constants, wires, fan-out and depth. Charge each physical binary AND, binary OR and unary NOT once, including every new input complement.

The positive set $U$ contains every superset of the tuples induced by a common edge-address assignment. The negative set $V$ contains every subset of the tuples enabled by some common two-entry table per edge. A tuple is enabled when the addressed entries sum to the vertex charge over the binary field. Require zero error. No test has access to an assignment, a covering table, the sign or the choice of negative piece.

Use [the reviewed groups of 32 consecutive core cycles](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/independent.md#count-whole-runs-of-core-cycles), with the prescribed owners and fillers. Their sizes are uniformly bounded. Write $`d_i`$ for group $i$'s crossing incidences. The supplied count is $`D=\sum_i d_i\le 9v/10000`$. This even number grows without bound since connectivity forces at least the number of groups minus one crossing edges. These are structural inputs from the construction. No lifting or hardness hypothesis is used.

For each group let $`Z_i`$ be the boundary strings extending to internal addresses with all local tuples present. Put $N=1$ when all lists are nonempty. Let $r$ be the sum of their affine dimensions, assigning zero to an empty list. Let $F$ require $N=1$ and one bit per crossing edge whose restriction belongs to each corresponding binary affine hull.

* On $U$ the witness survives additions. On $V$ each listed string satisfies the sum of its group's table equations, since internal terms cancel. Each two-entry table is affine, so these equations persist on the hulls. A common solution would cancel all crossing contributions against an odd total charge. Thus $F$ separates, including after deletions. It is monotone in the lists.
* On live inputs ($N=1$), $`r\ge D-1`$ implies $F=1$. At most one hull is proper. Take any of its points, extend the crossing bits arbitrarily and use the full spaces elsewhere. Thus all live negatives have $`0\le r\le D-2`$.

## Two outputs and their joint cost

Define $`H=\lceil\log_2 P\rceil`$ and choose the smallest odd number $B$ of nonempty blocks that can cover the $D-1$ ranks with width at most four. Explicitly,

```math
 m=\left\lfloor\frac{D+2}{8}\right\rfloor,\qquad B=2m+1,\qquad
 a_j=\left\lfloor\frac{j(D-1)}B\right\rfloor\quad(0\le j\le B),\qquad
 k=\lceil\log_2(m+1)\rceil .
```

Indeed $`4(B-2)\lt D-1\le4B`$. Use blocks $`[a_j,a_{j+1})`$ and assign ranks above the last block to index $B-1$ too. Write $J$ for the index. Take both $`V_0,V_1`$ to contain the dead negatives ($N=0$), and put a live negative in $`V_i`$ exactly when $`J\bmod 2=i`$. This covers the whole downward closure. The individual pieces need not be downward closed. Specify on the entire cube

```math
 f_i=N\land\big(F\lor[J\bmod 2\ne i]\big),\quad i=0,1 .
```

Both bits accept all of $U$. On live negatives exactly the assigned bit rejects. On dead negatives both reject. The conjunction equals $F$ everywhere. Neither rejecting piece is redundant, as the chain below shows.

The [paid construction](gates.md) selects the last block start of the requested parity at or below the original score. The odd circuit includes a dummy choice before its first block. Each has $m+1$ choices. A shared circuit selects the actual block once and uses the last split bit for its parity. This gives respectively $k$ and $`\lceil\log_2 B\rceil=k+1`$ NOTs since $`2^k\lt2m+1\le2^{k+1}`$ for $`m\ge1`$. In particular,

```math
 B\le (D-1)/4+2\le v/4096\le 2^{H-16},
 \qquad k+1\le H-16
```

eventually, with no exception at powers of two. Both the direct layout and the general replay fit $`P^8`$ eventually. The direct width-four cost is $`O(P^6)`$. The constants depend on the frozen grouping.

## A single column forces all the drops

Pick any crossing edge $e$. Choose tables with slope one there and zero elsewhere. Require address zero at one end and one at the other, and impose no constraint at all on other vertices. To realize this, let the desired right sides be one only at the latter endpoint and zero elsewhere. Their difference from the vertex charges has even total. Choose constant table offsets with these incident sums by setting nontree offsets to zero and satisfying each successive leaf on a spanning tree. The root follows by parity. Adding the slope term on $e$ now gives exactly the desired column.

Fix internal addresses to zero. Start all other crossing incidences at zero and then free them independently, one at a time, keeping the two requirements on $e$. At each vertex include the entire product of the currently allowed address sets. This is an increasing chain below **that same column**. Each local boundary list is a nonempty subcube with dimension the number of freed incidences there. Every rank from zero through $D-2$ occurs. Retain the word of rank $`a_j`$ for each block $j$.

The pair alternates $`(0,1),(1,0),(0,1),\ldots,(0,1)`$. Each coordinate falls $m$ times and their union has $2m$ falling steps. Along an increasing chain the word of inputs to the NOT gates in topological order is lexicographically nondecreasing. At a first difference the preceding substitutes agree, so the current producer can only rise. When the word stays fixed every output is nondecreasing on this step. Thus a circuit with $t$ NOTs admits at most $`2^t-1`$ steps on which any required output falls. The lower bounds match both constructions without any size assumption. They already hold if only the **live negative answers** are prescribed as above.

## How much double rejection can remove a NOT?

Keep all positives and both assignments to reject. Permit extra rejections on the other piece. For every increasing chain of live negatives taking one word in each block, count double rejections among its first $B-1$ words. At least one such chain exists. If this count is at most $b$ on even one such chain, any pair with $t$ NOTs satisfies

```math
 2^t\ge B-b.
```

In fact every source word with only one rejection forces its other bit to drop at the next word, regardless of the next free answer. Thus any pair saving the extra NOT must double-reject on at least $`B-2^k`$ sources on **every** such chain. No behavior in the gap can repair the shortfall. This counts required output behavior, with no assumption on the internal implementation.

For $`0\le b\le m`$ join the first $b$ disjoint even-odd pairs of blocks. The selector now has $B-b$ leaves before padding. On each joined interval suppress the unassigned acceptance on its first block, then release the even output by a positive threshold at the odd start. This gives exactly $b$ double rejections on every tested chain. [The gate count](gates.md#allowing-double-rejections) attains $`\lceil\log_2(B-b)\rceil`$ NOTs with a width-eight estimate at $`P^{11}`$. This last upper guarantee changes degree. It does not certify the original cap for these joins.

There is a matched **width-four test at the original cap** on the same graph. Refine every original block except the last into two consecutive nonempty parts, splitting at its integer midpoint. This is possible eventually since $`(D-1)/B\ge2`$. Alternate the assignments anew on the $`B'=2B-1`$ blocks. This changes the cover, preserving both closures. Join any $b$ of the $B-1$ split pairs, for $`0\le b\le B-1`$. Now no joined width exceeds four. The same negative chain and circuit give the exact optimum $`\lceil\log_2(B'-b)\rceil`$ at $`P^8`$ with the corresponding per-chain overlap limit. In particular the least allowed overlap to go from $k+2$ NOTs to $k+1$ here is $`B'-2^{k+1}`$. The unrestricted separator does not have to meet any such limit.

## Status

[Verification and sources](checks.md) give the formal premises and replay instructions. This application builds on the grouped affine-rank method and the historical joint replay. Its additional claims concern alternating rejection on the actual negative closure, the physical cost comparison and the overlap condition. No independent verdict or priority is claimed. The open step for a lower bound on the original sign is to force an informative distinction from arbitrary correct decisions. A circuit may simply produce $F$ twice and reject jointly everywhere on $V$.
