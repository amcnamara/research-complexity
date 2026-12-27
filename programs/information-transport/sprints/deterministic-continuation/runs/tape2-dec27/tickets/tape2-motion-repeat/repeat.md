# Repeated copies force movement on the old work span

**MOTION · candidate at [update](../../../../../../OBLIGATIONS.md).** Once the prefix has been prepared, the matching column forces $`\Omega(m\min(m,R))`$ work moves on **edges already visited**. Here $m$ is the length of one payload and $R$ counts disjoint copies of that **same** payload in half of the last block. This is a bound on one execution of an exact deterministic machine from blank. It allows unlimited prefix cost and arbitrary storage, including a complete sequential copy. The time can fit a single scan of the last block. We also give a version for sound guesses.

## The family and cuts

Use [SOURCE, crossed.md at c84c83f65](https://github.com/amcnamara/research-complexity/blob/c84c83f65b2f928ee26f1b5ff192483c34b193fa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source/crossed.md). Compare this repeated row with the separate [matching string with paired choices](https://github.com/amcnamara/research-complexity/blob/c84c83f65b2f928ee26f1b5ff192483c34b193fa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source/late.md). The latter does not supply the repetitions here. The original steering supplied a qualitative sparse compatibility condition. For the quantitative transfer here the published repeated family gives **zero** crossed YES entries between distinct identity indices.

Use binary logs and full tables in increasing binary order. For $`N=2^n`$ let the schedule have integral $`256n\lceil\log n\rceil\le S\le 2^{n/8}`$ eventually. Count one gate per binary AND or OR or unary NOT. Inputs, output and sharing are free. Either convention for constants works by propagation in nonconstant functions. Put

```math
h=n-\lfloor n/2\rfloor,\quad L=2^{n-h},\quad
k=\lfloor n/32\rfloor,\quad d=n-h-1-2k,\quad c=S-h-k .
```

A high address $H$ of $h$ bits selects one block of length $L$. In each block the order is $D,X,z$, with one bit $D$, $k$ pairs in $X$, and $d$ bits in $z$. Independently choose $A$ uniformly by selecting one coordinate per pair, and draw $`u\in\{0,1\}^m`$ uniformly. Use SOURCE's exact $m$, with $`m\sim S\log S`$. The fixed nonconstant core $`g_u(z)`$ has minimum size $c$ and its last $m$ entries are $u$. Write $`X_A`$ for the conjunction of the selected inputs and $`f_{A,u}=X_A\land g_u`$. It ignores $D$. Let $p$ be $`2^h-1`$ copies of this block. The matching input is $`p f_{A,u}`$.

We use the following consequences of [SOURCE's one-wire rule](https://github.com/amcnamara/research-complexity/blob/c84c83f65b2f928ee26f1b5ff192483c34b193fa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source/crossed.md#why-an-extra-gate-matters).

* $`C(f_{A,u})=c+k=S-h`$. The matching block is YES. Any **different nonconstant** final block of cost at least $`c+k`$ is NO. Thus among the identity columns $`f_{B,v}`$ precisely $`(B,v)=(A,u)`$ works.
* A final block depending on $D$ or an unselected coordinate is NO. In particular changing anything within just **one** of the two identical halves gives NO. This applies to arbitrary changes, including changes made by exchanging computation segments.
* The question columns $`X_T`$ have YES exactly when $`T\subseteq A`$. They are legal alternatives, but the repeated-copy bound is for the **matching** column.

There are two cuts. Cut I is after $`N-L`$ advances. Cut II is after $`N-L/2`$ advances on the match, thus including its entire $`D=0`$ half. Neither cut inspects the next symbol. At cut II **only one completion** works. Each deterministic prefix has a single history and full configuration for all its possible completions. The row law, core choices and cuts all precede the machine. No efficient sampler is required.

### What counts as one copy

The general version takes all $d$ bits of $z$ together. A more numerous version is available when the core uses only the low $a$ bits of $z$. Always $`a=d`$ works. To use the more numerous version specify the positions in the published construction in advance. Take the fresh bits of the exact-size padding successively above the low $j$ bits, so that $`a=3j+3\le d`$ suffices by [the core calculation](https://github.com/amcnamara/research-complexity/blob/c84c83f65b2f928ee26f1b5ff192483c34b193fa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source/crossed.md#many-exact-cores-with-a-prescribed-ending). This fixes a permissible placement for that version. If the placement is unspecified use $`a=d`$. Here $a$ denotes the number of low bits used in this test.

For every $X$ with $`X_A=1`$ and each value of the remaining high $`d-a`$ bits of $z$, one **slab** of $`2^a`$ consecutive entries contains the whole reduced core and ends with the same $u$. There are

```math
R=2^{k+d-a}
```

such disjoint slabs per half. Restricting the ignored high inputs preserves the minimum $c$. All $R$ payloads together have entropy exactly $m$ conditional on $A$. Treating them as $`Rm`$ fresh coordinates would be invalid.

## Claim

Use [the uniform machine in stream.md](stream.md#precise-uniform-statement), with no feedback, fixed finite control and alphabet, one local work head and one separate pausable forward input, one decision, no clock or other storage. At the chosen cut let $V$ be the interval between the extreme work positions so far, including the start and landing cells. Let $P$ count the pre-cut work moves. Thus $`|V|\le P+1`$. A unit work move crosses one edge. Count moves after the cut through halt, including pauses and work on the permanent marker. Write $`t_e`$ for this crossing count and $`T_V=\sum_{e\subset V}t_e`$ for moves internal to the old span, where both endpoints must belong to $V$.

For each fixed machine, for sufficiently large lengths outside original row mass $`2^{-\Omega_M(m)}`$, at **each** cut on the match,

```math
T_V\ \ge\ \Omega_M(m\min(m,R)).
\qquad (1)
```

There is no hypothesis on $P$. If $`T_V\le m^2`$, the same bound holds with every crossing count clipped at $m$. At cut II clipping is unconditional for deterministic machines. In particular the clipping statement charges distinct old edges even if computation outside $V$ is much more expensive. At cut I the unconditional total estimate also holds when $`T_V\gt m^2`$ simply by its definition.

For a locally nondeterministic recognizer with soundness on all accepting paths and a witness on each YES, on every accepting path from blank we get at both cuts

```math
\sum_{e\subset V}\min(m,t_e)\ \ge \Omega_M\big(m\min(R,m/n)\big).
\qquad (2)
```

One may use a different path at each word. A common exceptional set suffices over all paths in (2). The path need not share its work layout with a guessed solution on any different continuation.

Both sides in these claims are movement **after** a particular prefix, not a difference of running times. Each real path costs at least its own $`P+T_V`$ steps. The prices at cuts I and II cannot be added. With $`a=d`$, (1) already gives $`\Omega(m\min(m,2^k))`$. With the low placement above, $`R=2^{15n/32-3\log m+O(1)}`$. Thus $`R\ge m`$ eventually at every fixed rational $`0\lt\mu\lt15/128`$ for $`S=\lfloor N^\mu\rfloor`$, giving $`\Omega(m^2)`$ old-span motion.

## Why a whole core cannot be processed outside

Fix $A$ throughout the counting argument. Let $g$ be the work alphabet size and $`b=\lceil\log g\rceil\ge1`$, increasing it to one if necessary. Choose small positive constants $`\alpha,\eta`$ depending only on the machine. Use $`w=\lfloor\alpha m\rfloor`$. We will give descriptions with fewer than $`m/2`$ bits for every exception, including all necessary tags. They need only distinguish payloads of length $m$ for fixed parameters, so no decoder for the choice of a minimum circuit is needed. All counts use the original $`2^m`$ denominator for each $A$.

### One occurrence needs width

On an accepting matching computation, consider the segment beginning immediately before a particular run of $m$ payload bits and ending at the advance off its last bit. It includes all intervening work. If its head span including both endpoints has fewer than $`2w+2`$ cells, send the entering and leaving states, relative endpoints and first and last work words on that interval. Include the exposed input letter at each end, using the marker when appropriate. Specify the occurrence using $`O(n)`$ bits. This costs at most $`2b(2w+2)+O_M(n)`$ bits.

Equal descriptions on different payloads would permit replacing that whole segment by the other's, translated to its starting work position. Outside the interval nothing was changed. Starting and ending symbols handle pauses at either port. The accepted input now differs in **one half only** of the last block, which is impossible. This argument allows all choices of path. Outside the resulting exceptional set, every such segment traverses at least $`2w`$ distinct work edges on its own path.

### Two boundaries inside the old span

If $`|V|\le4w+2`$, give the cut state, position relative to the left end and whole word on $V$. The rest of the tape is blank. Replaying an accepting continuation on another row with the same record contradicts the identity at cut I or unique completion at cut II. This costs $`b(4w+2)+O_M(n)`$ bits. Discard these rows as exceptions.

Inspect the $w$ old edges at depths $`w+1,\ldots,2w`$ from each end of $V$, numbering the first internal edge one. Fix a crossing threshold $u_0$. If **all** edges in either band have at least $`u_0`$ subsequent traversals, that band alone supplies $`wu_0`$ distinct moves, using at most $`u_0`$ on each edge. Otherwise choose a bounding edge of low count in each band. The work cells strictly between the two edges form the center. The exterior consists of the two infinite rays, each including at most $`2w`$ old cells. Every central position is at distance at least $w$ from leaving $V$.

We will rule out an **entire active slab processed in the exterior**, meaning all steps from just before that slab to the advance off it depart from exterior cells. The last transition is allowed to land in the center. Use the $`D=1`$ half at either cut. A slab processed in the exterior has a single covering visit to one ray.

If no slab is so processed, each slab segment visits the center. If it also leaves $V$, it crosses at least $w$ distinct old edges in between. If it stays in $V$, the preceding payload test gives even more. Thus each of $R$ disjoint time segments contains at least $w$ distinct internal edges. Charge one transition per such edge in only the first $`\min(R,m)`$ segments. This gives

```math
\sum_{e\subset V}\min(m,t_e)\ \ge\ w\min(R,m).
\qquad (3)
```

The same edge may occur in different segments. Its charged transitions have different times, and the clipping in (3) is respected.

### The exchange record

A visit consists of consecutive steps departing from one region, including the step crossing to the next region. After the cut give both exterior tape words up to the previously visited limits, in local coordinates measured from the two boundaries. Beyond them the symbols are blank. Send the sides, initial region, initial state and, for an exterior start, the offset from its boundary. This offset is at most $`2w`$. The center need not have the same size on two runs.

Send an ordered record of all crossings between center and exterior through halt. Include the ray, direction, arriving state, exposed letter and terminal information. A stationary final step separates halt from a crossing. The initial exposed letter is included even on a pause. Let $J$ denote the number of crossings. This costs in total at most

```math
4bw+O_M(J+n),\qquad J\lt 2u_0 .
\qquad (4)
```

The number of stays and the distances traveled inside a ray are unrestricted. Include the **total** number of post-cut advances in the exterior, with $`O(n)`$ bits. Allow the additional fields in the three applications below.

Take a reference run and another run with the same record. Keep the reference's prefix and all its center visits. Substitute the donor's exterior visits, translating each ray separately to the reference boundary. Initially the rays agree. Repeated visits on one ray retain precisely the preceding donor changes there. The center retains precisely its own changes. Every crossing writes only on the departure side. The arriving state and position agree at each join. Take the consumed input fragments from their respective suppliers in this visit order. If a letter was tested during a hold, the port letters carry it across any intervening empty fragments to its actual consumption. The total length agrees, and the marker cannot be followed by a new bit. Thus this is **one accepting computation** of the same length and with the reference prefix. Neither absolute times nor equal durations are required.

### Cut I on a uniform machine

Use $`u_0=\lfloor\eta m\rfloor`$. We need this case only for $`T_V\le m^2`$. Each center visit containing $p$ work moves advances at most $`Qg(p+1)`$ input places. Indeed all snapshots immediately after its advances fall into at most $`p+1`$ groups according to cumulative moves, as in [stream.md](stream.md#interval-accounting). All moves departing the center are internal to $V$. Therefore the number of advances in **all** center visits is at most

```math
Qg(T_V+J+1)=O_M(m^2).
\qquad (5)
```

Suppose some active slab is processed entirely in the exterior. Name it. We align that one slab and $k$ zero witnesses. Number post-cut input positions from zero.

1. For the slab give the ordinal of its single exterior visit and the cumulative **center** advances before that visit. In the hybrid the donor's exterior advances before that visit are unchanged, and the reference contributes exactly the donor's preceding center count. Hence the visit starts at its donor input position. The hybrid has that whole slab, equal to the donor's reduced core.
2. Choose a common low address in the named slab where the donor's core is one, by including such an address in each record. For each selected coordinate of $A$ mark the position with just that coordinate cleared, keeping the other address bits fixed. Those positions have value zero on every matching block for this $A$.
3. For each mark at position $t$ give the ordinal of the consuming visit. If exterior, give the preceding total center advances as in step 1. If central, let $E$ be the preceding total **exterior** advances and give $`t-E`$. This is the number of center advances before the marked bit, including earlier advances of its own visit. By (5) this is small. Equality of this field fixes $E$ itself because $t$ is fixed. Hence a reference center visit containing a mark also starts at its reference position. All marked zeros survive, even when their suppliers differ.

These extra fields cost $`O_M(n+k\log(m+2))=o(m)`$. In fact $`k\le n`$, $`m\sim S\log S`$ and $`n/S=o(1)`$. Simply sending the absolute cursor at **every** crossing could have lost a factor of $n$.

For a donor payload $v$ different from the reference payload $u$, the resulting block differs from $`f_{A,u}`$ on the prescribed slab. Each selected coordinate remains essential when the earlier ones have been restricted to one, by the common one and its marked zero neighbor. Removing the $k$ coordinates successively by restriction to one saves at least one gate each, since each remaining function is nonconstant and still contains the nonconstant donor core on the specified slice. Further restriction of all other fields to this slice leaves a function of minimum cost $c$. Thus the block costs at least $`c+k`$, contradicting acceptance of a different block. Equal records force $`u=v`$. This proves the desired exclusion in this case.

### Cut II on a deterministic machine

Again use $`u_0=\lfloor\eta m\rfloor`$, without any restriction on $`T_V`$. The reference prefix now admits only its own remaining input. Hence the hybrid produced by (4) has **exactly the reference word**. By determinism all visits of the hybrid consume exactly the reference fragments. Their order is determined by the two fixed reference edges. In particular the concatenation of exterior fragments is identical for the donor and the reference, even though (4) sent only the total exterior length.

If a full slab was processed in the exterior, the concatenation contains its $m$-bit payload. Include the starting offset of one such substring in the concatenation for $`O(n)`$ bits. Equal records again force the same payload. This proof of clipping does not use the uniform length lemma. A nondeterministic machine on the same input need not reproduce the same visits.

### Sound accepting paths at either cut

Use $`u_0=\lfloor\eta m/n\rfloor`$, which tends to infinity. Include the absolute cursor at each crossing in (4), and name an active slab processed entirely in the exterior. The extra cost is $`O(n(J+1))`$. Now every fragment has the original position. The hybrid has the donor slab and is zero whenever a selected coordinate is zero, since both suppliers have this property at those same positions. The witness argument at cut I therefore applies without (5). At cut II one can directly invoke uniqueness of completion. Since even a single accepting path on a NO would violate soundness, equal records once more force the same payload. No common nondeterministic choice across columns has been used.

### Constants and mass

Fix $`\alpha`$ so the raw word terms are below $`m/8`$ for large lengths. Then fix $`\eta`$ so the crossing terms, even with the extra cursor in the last case at its smaller threshold, are below $`m/8`$. All remaining fields are $`o(m)`$. Counts or end flags make each record decodable. Tagging the finitely many tests keeps lengths below $`m/2`$ eventually. There are fewer than $`2^{1+m/2}`$ binary strings of these lengths. For fixed $A$ each exception yields some record that identifies its $u$. This argument covers every occurrence and every eligible grid, pair of boundaries and path with no conditioning on how a record was selected. Averaging over $A$ gives the advertised mass. If there is no exception, either a whole band pays or the disjoint slab segments pay by (3). This proves (1) and (2).

## Exactly what is reused

The argument accounts for a full copy, a sparsely encoded summary, preparation of arbitrarily many duplicates, and delayed verification. None of (1) or (2) assumes that the head must return to a fixed representation of $u$. The post-cut code uses only a short exposed part of the old **span** and a crossing list. Motion in the far exterior cannot be substituted for these crossings merely by making it longer. For the high-crossing alternative the moves can all occur after the marker. For the slab alternative the charged segments end by the last input advance. These alternatives are not added.

A single deferred scan of the last stored block can have $`\Theta(L)`$ old moves. Here $`m^2=o(L)`$, so the result does not exclude that scan. In particular a bounded number of sweeps of just an $`O(m)`$-cell old summary, followed only by work off the old span, cannot suffice on the match. A sharper comparison with a fixed wrong column and the actual cost of one scan is given in [the controls](controls.md).
