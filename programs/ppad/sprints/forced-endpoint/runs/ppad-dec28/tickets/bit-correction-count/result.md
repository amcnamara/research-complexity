# A named, possibly neutral box can force quadratically many corrections

TOPOLOGY · [Alternative obligation](../../../../../../OBLIGATIONS.md) · Candidate

**A linear correction budget is impossible.** With constant label probes for each charged operation, the optimal worst-case number of distinct answers requiring correction is $`\Theta(S^2)`$ for box side $S$. This holds with a separate pure supplied face and without a supplied face. It already holds when the named box contains the known exterior entrance. The lower bound allows arbitrary new graphs and a different unique correction word at each answer. The upper bound uses just one word shared across the board.

[Physical construction](geometry.md) · [Counting lemma](Area.lean) · [Attribution and checks](evidence.md)

## Exact claim

Use the [same promise and resource convention](https://github.com/amcnamara/research-complexity/blob/4eb9cd1ea9ca691a50e096d747ea71cd623458ef/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-neutral-location/result.md#model-and-result) as the earlier linear bound.

* Divide a $`2tS\times tS`$ grid of unit cells into aligned boxes of side $S$ a positive multiple of $`36`$, with $`t\ge 2`$. Use southwest to northeast diagonals. Exterior labels are $2$ except for $`0,1`$ at $`(tS-1,0),(tS,0)`$. Read a full triangle counterclockwise as positive for cyclic $`012`$ and negative for cyclic $`102`$.
* A box has at most three perimeter ports counted counterclockwise, including the exterior port. Entrances read $`01`$, exits $`10`$. Charge is the signed number of full triangles. Each occupied box, meaning one with a full triangle, has nonzero charge. Within each half all nonzero charges have one sign. Only a named box $X$ may have a triple containing both directions. A neutral pair there is allowed. No participation information comes with the address.
* The decision is $`[d\gt 0]`$ for right signed total $d$. Call one red and zero blue. When supplied, the extra data are a full triangle and the parity of its box's port count. The proof allows that box to be promised pure and distinct from $X$.
* Use a finite [source-valid directed graph](../../../../../../CONTROL.md) with mutual proposals. The distinguished source has predecessor itself, a different successor and a mutual outgoing arc. Every non-source vertex with exactly one incidence is an answer. Count **all** such vertices, even in detached components. A loop contributes both incidences. Each answer $v$ has an initial bit $`a(v)`$. At most one word $w$ may pass a test $`C(v,w)`$ for that answer. Require

```math
a(v)\mathbin{\oplus}[\exists w\ C(v,w)]=[d\gt0]
```

at every answer. Bound by $e$ the number of distinct vertices that need a flip on any board where $X$ actually has a mixed triple. Correctness and uniqueness are required also when the triple is absent.

Allow deterministic exact adaptive procedures, arbitrary computation, arbitrary finite widths and advice fixed by size. Apart from public data the only observations are vertex labels. Charge all input-dependent choices, including retained information, graph and word domains, proposals and decoding. Endpoints are quantified over. No cost for finding an answer is used.

| Budget | Worst-case label accesses over the promise |
|---|---|
| $u$ | Common setup including any preprocessing |
| $q$ | After setup, source validity or one specified vertex's answer status and initial bit |
| $r$ | After setup and even given that answer's transcript, verification of one proposed word |

Charge the actual mutual-incidence checks of the represented graph, including the calls to the proposal procedures. For example, four complete proposal pairs plus the initial-bit procedure suffice to test a vertex. If bounds are per output bit, charge both maps and the full vertex width at each evaluation. Put $`p=\max(1,u+q)`$ and replace $r$ by $`\max(1,r)`$. Use the [site parameters](geometry.md#controls-and-disjoint-supports)

```math
\begin{aligned}
 L&=\lfloor S/108\rfloor,& M&=\lfloor(L-2)/3\rfloor,\\[0pt]
 n&=4r+3,& h&=(p+1)(n+2),\\[0pt]
 K&=\lfloor(L-1)/2\rfloor\lfloor(L-2)/(h+1)\rfloor .
\end{aligned}
```

For $`L\ge 2(h+2)`$ and $`M\ge 4(p+r+1)`$ the following holds already for $t=2$ with every full triangle's southwest label fixed to zero.

```math
K\ \le\ e\,p\,2^{4p+1} . \qquad (1)
```

In particular every fixed choice of budgets forces $`e=\Omega_{p,r}(S^2)`$ for sufficiently large allowed $S$. The implied constant can depend on the budgets. A further consequence is that $`p=o(\log S)`$ and $`r=S^{o(1)}`$ still force $`e\ge S^{2-o(1)}`$. The [earlier linear product](https://github.com/amcnamara/research-complexity/blob/4eb9cd1ea9ca691a50e096d747ea71cd623458ef/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-neutral-location/result.md#model-and-result) remains useful for larger raw probe budgets.

## Proof

The geometry supplies $K$ site controls, each with a single positive lower triangle in $X$. The decision there is blue. First force a probe in a different small region for each control, even if the output discards every original triangle and changes every component. Then count how many of those transcripts replay together on one red input.

### Auxiliary inputs with a supply

Use [the top slots](geometry.md#with-and-without-a-supply) and first leave them empty. In the supplied version keep the fixed detached pair and fixed odd parity datum. This auxiliary input violates the promise. Take bounded total extensions of the procedures on impossible transcripts, with the same budgets. They can be defined by the decision trees on promised computations, filling unused branches arbitrarily and normalizing malformed proposals to self. A given setup or raw test on empty can always be replayed on a legal singleton avoiding its at most $p$ probes. In particular setup succeeds and the source check holds there. Mutual proposals define a finite graph with at most one edge each way. Its source path must have a second endpoint, since entry to a cycle would violate the predecessor bound or the source condition. This works on each lower layout in the proof.

For a raw answer on empty, there is exactly one accepting word there if its bit differs from the lower decision and none otherwise. Here are the details of [the empty-top argument](https://github.com/amcnamara/research-complexity/blob/c9f40db8f4e92956dafb3ecf50a2f07bad4f385f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minority-budget/cost.md#removing-the-top-slots-for-the-argument). Fix the setup and raw transcript. At least $`M-p\gt 2r+2`$ slot positions remain. A spurious acceptance or two acceptances survive on some fresh legal singleton of the required direction. If a required acceptance is missing on empty, take an accepting word on each remaining singleton. Each test reads its own slot or it replays on empty. Each reads at most $r$ other slots. Among $`m\gt 2r+2`$ positions there is a pair whose tests miss one another, since $`\binom m2\gt mr`$. They use distinct words. Otherwise both deterministic transcripts would have to replay on their union, despite one reading the first position and the other missing it. Add a third position missed by both. Both words now pass on a promised triple at the very same answer, a contradiction.

Without a supplied face omit the entire upper construction. The empty inputs are already legal, so the same conclusion holds directly.

### Every control answer initially votes blue

Suppose one initially votes red. It has an accepting flip on empty. Together with setup the two tests make at most $`p+r`$ probes. Choose an untouched [two-exit switch](geometry.md#two-exits-and-freely-chosen-internal-edges) and, with the supply, an untouched red singleton above. Keep every internal edge of the original control. The mixed board is legal and red, but the answer with its flip still gives blue. This proves the assertion for **every** control answer.

### A forced probe at each site

Choose one raw answer $`v_i`$ on each site control $i$ with empty top. Its setup and raw transcript must hit that site's protected region. Suppose they miss. Use an untouched row band to [replace the end of the route](geometry.md#testing-a-return-in-the-band) by an inner permutation, deletion or return. For **all** such inner tables at this one placement, the same raw answer still votes blue. The two-record label simulation gives at most $`2r`$ record reads per correction test, since setup and the raw transcript are fixed. On empty there is exactly one accepting word on each permutation and deletion (red) and none on a return (blue).

Apply the [one-deletion exchange](https://github.com/amcnamara/research-complexity/blob/92cf44ec8296170e6aba006b98dceee6d6ef01ce/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-port-parity/exchange.md#exchange-among-several-controls). A successful permutation test must read the forward entry holding zero or it also accepts on a return. For each ordinary symbol $k$ swap $k$ and zero. Deleting $k$ gives identical forward and inverse tables from the two permutations. If both acceptances avoid the forward position of $k$ in their respective tables and the inverse entry for $k$, both replay on the common deletion. They are distinct words, since among the two exchanged positions each test reads precisely its own zero position. This violates uniqueness there.

For each permutation at most $`2r`$ symbols $k$ are touched by its acceptance through either type of read. For fixed $k$ the swap is bijective, so summing the required hits on the two sides over all permutations and all $k$ gives

```math
(n-1)n!\le 2(2r)n!,
```

contradicting $`n=4r+3`$. This proves the forced observation. It includes setup, which can see the protected region even if the later answer check never does.

### Replaying many controls on one mixed board

Use **one distribution independent of the chosen transcripts**. Pick every free internal edge of $X$ by a fair independent bit. Pick a uniform switch $m$ from the $M$ positions. With the supply also use $m$ for the red singleton above. Each outcome is a legal mixed board with red decision, by cancellation. Randomness here is just counting a finite set of board indices.

Fix a site $i$. Ban the switch indices whose lower or upper supports meet its setup or raw transcript. There are at most $`2p`$ of them, so at least half the indices remain. Off those supports each label is determined by at most four internal bits. Fix the union $`U_i`$ of those bits for the original queries to their values in the control. There are at most $`4p`$ such bits. All other labels read are fixed. With probability at least

```math
\frac12\,2^{-4p}
```

the whole transcript replays, by induction on adaptive observations. In particular the same code is an answer, with the same bit blue, and **requires** a correction. There is no need to preserve the face at the old site, its component, or a correction transcript.

The expected number of retained sites is at least $`K/2^{4p+1}`$. On a fixed board, if several retained sites used one physical answer code, determinism gives a **single** setup and raw transcript at that code. It hits all their protected regions. Those closed regions are disjoint, so at most $p$ sites can use this code. There are at most $e$ corrected codes on that board. This gives (1). [Area.lean](Area.lean) proves the finite inequality from the replay and forced-hit conditions.

## Matching upper bound and what changes it

Read directed binary edges between triangles from the side seeing $`10`$ to the side seeing $`01`$ in counterclockwise order. A nonfull triangle contributes zero net flux. A full one contributes its sign. Internal edges cancel, so box charge is entrances minus exits and the half totals are $`1-d,d`$. Sign agreement and integrality imply that at **any** occupied box, the right-half indicator XOR the negative-charge indicator gives $`[d\gt0]`$. An individual full face can have the opposite sign to its box.

Use the [subset graph](https://github.com/amcnamara/research-complexity/blob/270cf7a2ce46cf1dcf2308bf9dbb163a1d57979b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-hidden-ports/result.md#giving-every-endpoint-a-named-port) with the [shared correction](https://github.com/amcnamara/research-complexity/blob/c9f40db8f4e92956dafb3ecf50a2f07bad4f385f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minority-budget/flow.md#two-ways-to-count-answers). Cut at box walls with one terminal at each present port. Copy the cut graph for every nonempty sorted subset of present ports, reversing even-sized copies. Join a singleton's named terminal across its wall or to the source. At every other terminal toggle that port in the subset and join to the resulting copy. These joins are reciprocal, since toggling reverses which incidence is missing. They exhaust all terminal deficits. The source has its one outgoing arc.

Thus every answer is a full triangle paired with a subset, regardless of component. Vote by the half bit XOR the exit flag of the first named port. A sorted list of three present ports of $X$ with mixed signs is unique if it exists. Flip exactly when it verifies and identifies that named port as the minority in $X$. All other occupied boxes are pure. This handles neutral pairs, whose boxes have no full faces. Use canonical padded codes with invalid vertices looping and invalid words rejected. Source setup needs only the public inlet, and membership, proposals, initial votes and the triple test each read a constant number of labels. A triangle has at most seven copies. Only triangles in $X$ can require flips, hence $`e\le 14S^2`$ for arbitrary $t$.

When $X$ has the known inlet one can use **one** unreversed cut graph there instead. Join all its terminals directly to the corresponding external singletons or the source. Give every full face there the inlet vote, using the same triple test. This gives $`e\le 2S^2`$ on that subfamily. The lower bound there rules out blaming the order of growth on redundant subset copies.

* If participation of $X$ is guaranteed, expose just its port vertices with the external joins and omit its internal copies. The ports become answers and at most one is wrong. A truthful participation flag also suffices, using the ordinary graph in the empty case. Exposing a neutral pair without this assurance creates opposite votes.
* A **guaranteed mixed triple**, or a known positive exact port count in a supplied box, gives a unique sorted list with a verifiable bit. The [single-answer graph](https://github.com/amcnamara/research-complexity/blob/c9f40db8f4e92956dafb3ecf50a2f07bad4f385f/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minority-budget/inlet.md#what-the-unique-witness-does-and-does-not-pay-for) then needs at most one correction. Use a fixed source edge to a blue answer, with all other vertices looping, and accept a flip only for a verified list giving red. The supplied lower bound uses both one and three ports, which the odd parity datum cannot distinguish.
* A literal southwest label promised equal to the answer gives it with one read at a supplied face. Without a supply use the ordinary uncut triangle graph and label every endpoint by that colour. Merely fixing the label independently of the decision does neither. The detached supply also shows why using the supplied triangle's individual sign can fail.
* With a supply, reading all $`4S`$ perimeter labels of its box gives the answer by the net charge. Without a supply one can scan the seam of length $`tS`$ for the right total, or scan box perimeters locally at triangle answers at cost $`O(S)`$ per answer. Polynomial side allows the latter local scan at polynomial cost. At succinct exponential side even the population in (1) for fixed budgets grows exponentially in the coordinate width. See [access and printed size](evidence.md#short-label-circuits) for the scope of this statement.

## How much cancellation is needed?

Let $`F_D`$ be the full-triangle population and $`Q_D`$ the charge of a box $D$. Impose a known **cap** $C$ on cancellation within boxes,

```math
\sum_D \frac{F_D-\lvert Q_D\rvert}{2}\le C .
```

Each summand counts the number of opposite-sign pairs that can be removed within that box, regardless of their distance or component. Distinguish this extra promise from a report of the actual counts.

* At $C=0$ every full triangle has the sign of its box. The uncut triangle graph with the half bit XOR the negative-face indicator needs zero corrections, with or without the supply.
* For any cap and a mixed triple, $`\lvert Q_X\rvert=1`$, so $`F_X\le 2C+1`$. The subset upper bound becomes $`7\min(2C+1,2S^2)`$. Even a cap only at the candidate suffices for this bound.
* Conversely, set $`L'=\min(\lfloor S/108\rfloor,\lfloor\sqrt{(C-2)/4}\rfloor)`$ for $`C\ge 2`$. Whenever the two size tests for (1) hold with $`L'`$ replacing $L$ throughout, the same lower bound (1) holds with that substitution. In particular for growing $`C,S`$ and fixed probe budgets the optimal worst-case count is

```math
\Theta_{p,r}\!\left(\min(C,S^2)\right)
```

where the upper bound uses sufficient absolute constant budgets.

Indeed anchor the smaller tiled squares at the seam and at the bottoms of the same boxes. The exterior inlet stays fixed. All new padding has colour $2$. Keep the supply at its old location in that background, far from the changed seam tiles. Use the reduced number of switch and slot positions. On each legal board in the proof there are at most $`4(L')^2`$ full triangles in $X$, since every tile contributes at most four. The only possible cancellation in $Y$ is a single pair on a band deletion. The upper slots add no cancellation, and the detached diagonal adds just one pair. Thus **all** required promised completions obey the cap. A change of top multiplicity or switch need not preserve the actual cancellation count. Disjointness, hits and replay are unchanged. Taking floors loses only constant factors as both parameters grow. This interpolation leaves the exact cost at small positive caps open. [Disclosing the actual global cancellation count](exact.md) preserves the lower bound over a range reaching quadratic counts. The same holds separately for the unsigned global full-triangle population. A single bit recording whether cancellation occurs in the candidate box suffices for at most one correction.
