# A sharp obstruction for preservation of local assignments

The [writer transfer](writers.md#a-larger-class-covered-by-the-writer-hypothesis) rewires a chronological computation in spatial order. It preserves all original satisfying assignments by using local wires and auxiliary variables. Here is a limitation of that approach, even allowing the **choice** of a successful rewritten proof to depend on the entire input.

Use $m=2t$ for all sufficiently large even custom lengths. Set $`\ell=L(m)`$, $`s=\ell^2`$, $`k=\ell s`$. There are $t$ disjoint intervals, two data cells each. There is one fixed $C$ producer for which the following holds.

- At name retreat $`O(\ell^2)`$ every spatial sweeping rewrite realizing the projection specified below needs $`\Omega(t\ell)`$ traversals, counting both directions. This order is attainable when the number of sweeps is relaxed.
- With the genuine $W$ costs, such a rewrite requires length $`2^{\Omega(\ell^{3/2})}`$. This exponent is also attainable.
- No fixed constants for the [common time partition](writers.md#a-larger-class-covered-by-the-writer-hypothesis) suffice for the original runs.

The first two conclusions are about one auxiliary inner CNF per given computation. There is no restriction on how to find it or how expensive the release verifier is. They require an assignment relation, which a general verifier can discard.

## The relation

Write $a,b$ for the data bits in one interval. Use fresh variables in each interval. Designate $k$ left terminals $`X_i`$, $k$ right terminals $`Y_i`$, $s$ hub bits $`H_j`$ and $ks$ check bits $`Z_{ij}`$. The inner conjunction projects onto exactly the following assignments, independently per interval.

```math
 Y_i=X_i\oplus b,\qquad Z_{ij}=X_i\oplus H_j\oplus a,\qquad 1\le i\le k,\quad 1\le j\le s. \qquad (2)
```

All left terminals and hubs are arbitrary. In particular the relation is always nonempty. Four clauses suffice for each two-input Boolean sum by forbidding the four wrong rows.

In the original producer split the $k$ pairs into $`\ell`$ consecutive groups of size $s$. At the first cell of the interval introduce the hubs, then the first group of left terminals and its checks. At the second cell introduce that group's right terminals and impose their equations. Return for the next group and repeat. Use equality chains for all kept wires. In detail, use a fresh row of $`O(s)`$ consecutive names per update, copying the hubs through the interval and the current group through its left and right processing. Use one update per check if needed, with a fresh check bit in that row. Supply a tautological clause at the designated introduction of any free bit. All clauses use one row or two adjacent rows. Old copies can be forgotten on the next update. Negate the complete conjunction once. There are polynomially many rows, indices, bits and printing steps. Increase fixed constants for time and retreat. The proof head stays during printing, costs $`2\ell-1`$ crossings inside an interval and one between intervals. Work for counters fits logarithmic space. Other lengths give $`\tau`$. One can vary the silent returns by adding one round trip for a final data bit equal to one, within the enlarged constant.

Require that just before each left-to-right group movement there is a last full row of copies, used again after moving. Its $s$ group wires are live at that cut and distinct across groups. Thus a time interval containing all steps of this block incurs a union of at least $k$ at that cut. Splitting each of $t$ disjoint blocks takes at least $t$ time boundaries once $k$ exceeds the proposed union bound. This also works if contradictory final units are appended to give a sound producer. The latter statement concerns just the time partition.

## Precisely which rewrites are tested

Fix the input and **one** auxiliary inner CNF, possibly with arbitrary extra variables, produced in $p$ ordered sweeps. Designate one literal occurrence per terminal in (2), including hub and check bits. Read the terminal value there, allowing fixed complementation. Over all satisfying assignments of the auxiliary inner CNF the set of readouts must be exactly the product relation (2). The occurrences and sweep boundaries are fixed before selecting an assignment. The rewrite may permute other variables and constraints arbitrarily.

For each block in each sweep, all designated left terminals of the block occur before all designated right terminals of that block, or all right before all left. The choice of order is free per block and sweep. There is **no** locality restriction on hub or check bits. This hypothesis follows from visiting the two source regions in spatial order and giving each terminal an output occurrence at its region. It permits repeated uses elsewhere. Use token completion to place each occurrence in time, even across partial tokens. The proof needs just this order, so also applies when the spatial presentation is padded and multiple output streams are verified together.

## What one cut can carry

Suppose the name retreat is $w$. Put $B=w+2$. At any cut of this fixed text, the projected relation is covered by at most $`2^B`$ rectangles, with the designated occurrences before the cut on one side and those after it on the other. Indeed at most $w$ names used by then can recur later. Condition on their values and the two truth flags of the streaming evaluator. The syntax state is determined by the text. Completions on the two sides can be joined freely for each fixed interface. Existentially forget all undesignated values. This works also at a cut with no emitted bits during a change of direction. The flags can be omitted at suitable clause boundaries.

Two consequences will be used.

1. There are at most $B$ pairs with $`X_i,Y_i`$ on opposite sides. For $h$ such pairs choose $`2^h`$ satisfying readouts varying their $h$ independent left bits, fixing other free bits and completing (2). Any two distinct choices disagree at a separated pair. Mixing their opposite sides violates its equation, in either orientation. No one rectangle can cover both.
2. Call a block intermediate at the cut when at least $s$ of its left terminals are on **each** side. There are at most $B/s$ intermediate blocks. For each such block choose $s$ distinct left terminals and pair them bijectively with its hubs, choosing each terminal on the opposite side from its assigned hub. There are enough on both sides. For each chosen pair vary the two free bits together, so its check bit stays fixed. Set other free bits to zero and compute every dependent bit by (2). These choices are independent across all pairs and blocks. Mixing any two distinct readouts breaks the check at a differing pair wherever its check bit is placed. Thus $u$ intermediate blocks give at least $`2^{us}`$ rectangles.

In particular these arguments still work if the two source bits of each block have already been transmitted in full to the verifier. The hard quantity here is simultaneous variation of the projected **assignments**.

## Counting across sweeps

In one sweep of one block at most $3B$ left terminals can be designated. Those whose partners lie strictly earlier or strictly later than the sweep are charged to the two sweep boundaries by consequence 1. For those paired within the sweep take the text cut between the two ordered groups. Again at most $B$ pairs are separated. Empty groups cost nothing.

Let $`a_j`$ count the left terminals of this block through sweep $j$, from $`a_0=0`$ to $`a_p=k`$. Its increments are at most $3B$. If $u$ internal sweep boundaries are intermediate for this block, then

```math
 k-2s\le 3B(u+1).
```

For example, take the last count below $s$ and the first above $k-s$. Every index strictly between them is intermediate. Summing and using consequence 2 at each internal sweep boundary gives

```math
 t s(k-2s-3B)\le 3B^2(p-1). \qquad (3)
```

For $`B=O(\ell^2)`$ this requires $`p=\Omega(t\ell)`$. One forward sweep per block and group, with a full return between them, realizes (2) in the original order with $`O(t\ell)`$ sweeps, polynomial time and the same squared retreat. If $`B=O(L(N)^2)`$ and $`p=O(L(N))`$ at new length $N$, then $`L(N)=\Omega(\ell^{3/2})`$. Indeed below a sufficiently small constant times that scale we have $`3B+2s\le k/2`$. The left side of (3) grows at least as $`tsk/2`$, and the right side is only polynomial in $`\ell`$. Conversely take typed padded lengths $`N=2^{\lceil\ell^{3/2}\rceil}+m`$. In one forward sweep print **all** left groups and checks at the left cell, keeping all $k$ left values and $s$ hubs by row copies, then all right equations at the right cell. The rows of width $`O(k+s)`$ fit. This is a projection realization on typed proofs with zero padding, with host discard available on a late padding failure.

The projection condition can even be weakened to any subrelation of (2) that still contains the displayed independent choices for the tested cuts. With just a nonempty projection there is no such bound. A single assignment with all free bits zero already works.

## A family of rewrites can split the assignments

Allow each auxiliary formula to represent **any subset** of (2). Require only that the union across the chosen formulas covers (2). Each formula may have a different layout, sweep schedule and terminal locations, still obeying the order test. Suppose $`B+s\le k`$ and at most $p$ sweeps are used. Then the number $M$ of formulas, counting distinct readout conventions separately, must satisfy

```math
 M\ \ge\ 2^{ts-(p-1)B}. \qquad (4)
```

In one formula condition simultaneously on the assignment interfaces at all $p-1$ sweep boundaries, adding empty sweeps if necessary. There are at most $`2^{(p-1)B}`$ choices. For each nonempty choice the possible readouts form a product across sweeps. The local evaluation in a sweep has fixed incoming and outgoing data, and any local assignments realizing them can be spliced. No constraint outside the formula may select just a subset of the joined satisfying assignments in this argument.

Consider one block inside such a product. Call a bit variable here if its value actually varies across the product.

- If all hubs are fixed there are at most $`2^k`$ readouts of this block.
- If a hub varies then every varying $`X_i`$ must be in the same sweep as that hub. In fact a varying summand in a check must be in the sweep of its check bit whenever the two summands are in different sweeps. Otherwise changing just its sweep would change the sum and leave the check bit fixed. Thus two varying summands cannot occupy different sweeps. Also every varying $`X_i`$ has $`Y_i`$ in its own sweep by the same independent change test on the pair equation. Inside their common sweep take the cut separating the left from the right occurrences. Refining by this one extra interface gives at most $`2^B`$ possibilities for the *entire* left vector. Indeed in each refined product every separated pair is fixed. When there are no varying left bits this count is automatic. Allowing all hubs gives at most $`2^{B+s}\le 2^k`$ readouts.

Multiply the upper bounds for the block projections, even allowing dependencies. One formula covers at most $`2^{tk+(p-1)B}`$ readouts out of $`2^{t(k+s)}`$. This proves (4). With polynomial padding $`(p-1)B=O(\ell^3)`$, so the exponent loss compared with $ts$ is negligible.

There is a matching family to leading order. Choose all $ts$ hubs on the auxiliary proof, in the corresponding left fields, and impose their values by units. On forward sweep $j$ process group $j$ for **all** blocks, substituting the chosen hub constants in every check. Read the same hub bits on each sweep. The designated hub outputs can all be supplied in the first sweep. Use full returns. The ordinary squared-width rows now suffice and the proof length is polynomial. This gives $`2^{ts}`$ formulas. In particular it is the demand to cover all assignments with few formulas that is expensive. Writing a proof after receiving an actual assignment is a different resource.

## What unrestricted release can discard

For a nonconstant comparison start with **any** $W$ producer $A$ at length $m$. On a successful legal custom output $`\neg F`$, form the string $`\neg(F\land D_x)`$ in flat syntax where $`D_x`$ is the gadget above with names beyond the original clock bound and all its row copies. On other lengths take no extra clauses. Keep the original fallback on failure. This transformation has a $C$ implementation. Simulate the original host and delay the final delimiter, returning to the left marker before the gadget. Discard on any failed prefix by stationary timeout. The extra return costs at most one crossing per cut. Old names no longer occur and the fresh ranges and clock fit enlarged constants. With a valid nonempty prefix on the indicated lengths the gadget still violates the time partition condition.

One unrestricted target under $P(W)$ handles every sound source obtained this way. Check the prescribed construction from the supplied $A,x$ and compare the original filtered string to $V(y)$ before releasing the extension, using the [timed frame](writers.md#release-and-time). The extension is tautological exactly when the original string is. The new conjunction is on disjoint names and has a canonical satisfying assignment obtained by zeroing free bits and evaluating checks and copies. This ensures the original producer is sound whenever the extended one is sound. Its writer therefore supplies $y$. The argument works even with an unsound description trying to pass the release check. Fallback and the fixed branches are handled as before. There is no demand for proofs carrying the entire assignment relation.

In particular the nonempty test relation alone comes from an **unsound** custom example. Appending a contradiction empties the relation and the projection lower bound then has no force. The extension example uses the original outputs with an arbitrary sound prefix and explains positively why large live unions on sound runs are insufficient.
