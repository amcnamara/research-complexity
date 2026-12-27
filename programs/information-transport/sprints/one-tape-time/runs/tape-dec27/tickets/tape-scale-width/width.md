# One accepting certificate across all interruptions of a query

**SCALE · candidate · [physical movement at small thresholds](../../../../../../OBLIGATIONS.md).** I extend the [two-level source](../../reports/2026-12-27-104544-chunks.md) at `1ae9ef5f800ba2efa2b2a06691c092dcbf8a1a58`, using [group substitution](../tape-reuse-many/groups.md) at `6fca8b3ca759e71b0876dac3f0b02825c6762d67`. The extra information needed at a visit boundary is the position on one accepting path for the actual reply. Calls contained entirely within a visit cost no boundary bits.

The [one-polarity test](polarity.md) defeats the bound for this source. The [individual-cut test](cuts.md) defeats a proposed proof by cheap compatible labels. See the [audit](audit.md) for prior work, verification and limitations.

## Claim and quantifiers

Use binary logs, $`N=2^n`$, $`\ell=\lceil\log n\rceil`$ and integers $`256n\ell\le S\le n^2`$. Write $Y$ for all truth tables in increasing binary address order with circuits of at most $S$ binary AND, binary OR and unary NOT gates. Inputs, fan-out and output selection are free. Constants may be free or cost one each.

There is **one law for each length and threshold**, specified below, supported on $Y$. Fix a machine $M$ and a constant $`C\ge 0`$. For all sufficiently large $n$, uniformly in the indicated thresholds, common preparations and eligible oracles, the following holds for some $`a_0\gt0`$ depending only on $M,C$. Put $`L=\lfloor N^C\rfloor`$. The law gives mass at most $`2^{-\Omega(S)}`$ to the existence of an accepting path satisfying both

```math
\text{every submitted length is at most }L,\qquad
D\lt a_0 N(S/n)^{1/3},
```

where $D$ counts all unit work-head moves through the decision. This includes a path selected with knowledge of the entire table. No cap applies to pauses, work after the input, the number of submissions or an unsubmitted tail.

* Use fixed finite control, a local work tape with fixed finite alphabet, one head writing only the scanned cell and moving by at most one, and a separate pausable one-way input with permanent end marker. Initial state, work head and arbitrary initial work tape are common to the entire domain at the parameters. One verdict at halt. Every YES has an accepting path and every accepting path on the full domain is sound. Choices may be nondeterministic. There is no clock, external position signal or reset.
* Add one initially empty invisible append-only binary word. Submitting it gives the true Boolean reply of the fixed stateless oracle and clears it. The machine may use replies adaptively. Local actions can coincide with input and work steps, including a write to the old work cell and a crossing. Oracle actions within a step have their prescribed order. No reading of private oracle state, buffer contents or length.
* For each $`m\le L`$ and each $`r\in\{0,1\}`$, fix a layered nondeterministic branching program with one edge per bit in natural order and width at most $U$ at each layer. It has an accepting path on exactly the words of length $m$ with reply $r$. Take $`U\le N^C`$. The programs can be nonuniform and ambiguous. Oracle behavior on longer words is immaterial to the paths being counted.

## Why one boundary label suffices

Annotate an actual path using the following labels immediately before and after each visit. They are available to the proof alone.

1. **Empty** means the word is empty. Submission here gives the true reply on the empty word and leaves the label empty.
2. On the first append of a word that will be submitted, use the final length $m$, the realized reply $r$ and **one** accepting path in that program on that entire word. After $i$ appends the **live** label is $`(m,r,i,v)`$, with $`1\le i\le m`$ and $v$ the vertex at layer $i$. The first edge starts at an initial vertex. Every later append follows an edge in the same program. Only an accepting vertex at layer $m$ permits submission, giving $r$ and returning to empty. In particular a full word may wait before submission.
3. On the first append of a nonempty word never submitted, enter a **tail** label. Appends preserve it. It forbids submission. No length is recorded.
4. Silence preserves each label. The final decision may ignore the word. An intra-step sequence of events uses these rules in order, without adding a visit, a physical head step or a new observation to the machine.

Given any sequence of such visit traces starting empty with successive labels matching, all its claimed replies are legal on the concatenation. Induct on the events, carrying the actual buffer. In live mode it has length $i$ and labels a path from an initial vertex to $v$ in the indicated program. At submission that very path certifies the claimed reply on the **mixed** word. This proves the negative case even if every contributing visit came from a different execution. Clearing destroys all obligations for that call. Tail mode needs no constraint on the bits. This reasoning handles consecutive empty submissions, boundaries across which no bits are emitted, and a call crossing arbitrarily many boundaries. There is no need to align call numbers.

Number vertices separately at each layer. The number of labels is at most $`2+2(L+1)^2 U`$, taking $`U\ge1`$. Thus the cost is $`O(1+\log(L+1)+\log U)`$ bits per boundary. The proof uses no time to simulate an oracle on the work tape.

## Rechecking the full source

Use the supervisor's parameters

```math
k=\left\lfloor (S/(256n))^{1/3}\right\rfloor,\quad
a=2^{\lceil\log(nk/\ell)\rceil},\quad
q=2^{\lceil\log(k\ell)\rceil},\quad
t=aq,\quad f=\log a,\quad j=\log q .
```

Here $`k\ge\lfloor\ell^{1/3}\rfloor\to\infty`$, $`k\le(n/256)^{1/3}`$, $`\ell/2\le f\le2\ell`$, $`1\le j\le2\ell`$, $`nk^2\le t\lt 4nk^2`$ eventually. Split an address as $`(u,x,y)`$ with low fields of widths $`f,j`$. Each high word $u$ selects a consecutive chunk. In fixed polynomial bases, read $u$ in successive $f$-bit blocks as polynomial coefficients over the field of order $a$, with high zero padding. Evaluate at $x$. Treat the resulting $f$ bits as successive $j$-bit coefficients over the field of order $q$, padding again, and evaluate at $y$ to get $`c_u(x,y)`$. Use independent uniform bits $`V_{x,y,z}`$ for the $tq$ triples. Return $`V_{x,y,c_u(x,y)}`$ at the address.

**Gate budget.** Multiplication of two $b$-bit field elements needs $`b^2`$ bit products and at most $`b^2`$ XORs each for summation and fixed reduction. In reduction the low bits pass directly, each with fewer than $b$ higher terms added. A four-gate XOR suffices. Allowing $`14b^2`$ per Horner stage including addition, at most $`n/f`$ outer and $`f/j`$ inner stages use $`28n\ell+56\ell^2`$ gates or fewer. Binary indicator trees for the position and symbol cost $`O(t+q+\ell)`$. Partition symbol indicators into batches of size at most $`w=\lceil\ell/2\rceil`$. Compute all subset ORs in a batch by adjoining one element at a time, using a shared zero. This costs $`O(k\sqrt n)`$ overall since $`\lceil q/w\rceil\le 4k+1\le6k`$. For each position OR the subset outputs specified by $V$, mask and combine. This adds at most $`24nk^3+2t`$ gates. Even at the lower endpoint the total divided by $S$ is at most $`52/256+o(1)`$, since $`t/S=O(1/k)`$ and $`\ell^2=o(n\ell)`$. Direct storage of the $tq$ seed bits as separate gates would lose this accounting.

**Coordinates.** Distinct high words have distinct coefficient lists. The root bound gives agreement on a fraction at most $`n/(fa)\le2/k`$ of first arguments. For each other first argument the second lists differ, so the fraction of matching second arguments is at most $`f/(jq)\le 2/k`$. Chunks thus share at most $`4t/k`$ coordinates per pair. Within a chunk each position has a different pair $`(x,y)`$. For $`K=\lfloor k/8\rfloor`$ every $K$ distinct chunks see at least

```math
Kt-\binom K2\frac{4t}{k}\ \ge\ Kt/2,\qquad
h=\lfloor Kt/2\rfloor=\Theta(nk^3)=\Theta(S)
```

distinct bits. The subtraction covers each occurrence after the first. The floor in $k$ loses at most a constant factor in this range. This argument permits choosing the chunks after seeing a path. No claim of uniformity conditional on that choice is needed.

## Charging motion on one path

For each seed having an accepting path in range with $`D\le N^2`$, select one and annotate it as above. Paths above this move cutoff already satisfy the desired lower bound. Drain any unread input silently after the verdict with no work moves or oracle events. This is bookkeeping with a frozen verdict and a separate drain flag.

**Tiles and groups.** Use $g$ bits per work symbol, $`g\ge1`$, and tiles of $`W=\lfloor h/(32g)\rfloor`$ cells. Pick a translate for this path with $`W X\le D`$, where $X$ counts crossings. Each move crosses for one translate. Assign positions to tiles at their advancing step, using the old work head. Of $`B=N/t`$ chunks at most $X$ have advances in several tiles. Each such chunk has a crossing between its first and last advances, in disjoint step ranges. Sort intact chunks by tile then cursor. Form $G$ groups of $K$ in order, with fewer than $K$ left over. Then

```math
 B\le X+K(G+1). \qquad (1)
```

When two successive groups use the same tile, mark the last advance of the earlier group there. Count leftovers as another group for cutting. There are at most $G$ marks. A tile portion extends between its marks or the initial and final boundaries. Each full group takes all visits in the corresponding portions, including every other advance there. Chunks discarded for splitting thus pose no restriction. Other portions stay with the reference. End visits with crossings, marks or the final stop, coalescing simultaneous boundaries. This gives at most $`X+G+1`$ visits, including visits with no advances.

**Records.** For each full group encode the shift, list of portions with tile and portion indices and the visits in each, in order. Include visit ordinals and both endpoints with control, head position including the landing cell, cursor, visible symbol, event and terminal flags, and the oracle label above. Include the contents of the tile just after any mark starting or ending the portion. A mark requires at most two snapshots overall. Relative head and tile positions, list lengths, cursors and ordinals all take $`O_M(n)`$ bits by the move cutoff, even if the common start is far away. Counts first and fixed-size fields with flags for snapshots give a prefix code for **one** record at fixed parameters. Each listed portion has a visit. With $`F=O_M(n+\log(L+1)+\log U)`$ sufficiently large, the lengths satisfy

```math
\sum_i b_i\le F(X+G+1)+2gWG . \qquad (2)
```

**All groups at once.** Let $`P_R`$ be the set of distinct patterns on positions consumed by record $R$ over all its occurrences among the selected paths. Fix one reference path. For every full group independently choose any pattern in $`P_{R_i}`$ and one donor realizing it. Use that donor's entire list of visits for the group, in the corresponding slots of the reference. The other visits keep their own traces. The consumed intervals partition the input and specify the mixed word.

* For each tile the first visit starts from common contents or an agreed incoming snapshot. Within one portion the donor visits occur in their own order and nobody else can write that tile between them. A crossing writes only the old cell. An ending mark supplies the agreed outgoing contents even on a simultaneous crossing.
* A visit with cursors $p,s$ consumes $`[p,s)`$ and may also read position $s$. The endpoints agree with the reference. Through any number of empty visits at $s$ the same visible symbol propagates to its consuming visit or to the permanent marker. Thus all reads match, including across stays. The drain ensures a complete word even for an early verdict.
* Control, heads and flags match across visits. The concatenated oracle events satisfy the boundary-label induction, including at unchanged visits. Hence each local choice can be replayed with its actual observations. The final verdict is accepting. The mixed path need not follow the grouping rule or satisfy a time cutoff.

Different lists of patterns yield distinct inputs. Full-domain soundness gives

```math
\prod_{i=1}^G |P_{R_i}|\le |Y|\le 2^Z,\qquad
Z=\lceil\log |Y|\rceil=O(S\log(n+S)). \qquad (3)
```

The catalogue estimate lists gates, predecessors and output. It can exceed $h$ by a growing factor.

**Exceptional seeds.** Fix one record of length $b$. Its consumed positions are fixed by the visits and include $K$ intact chunks. Each prescribed pattern there has original seed probability at most $`2^{-h}`$, even with repeated coordinates. Occurrence of this record implies one of $`|P_R|`$ patterns. With $`e=\lfloor h/8\rfloor`$, any record satisfying $`\log |P_R|\lt h-b-e`$ therefore occurs on mass at most $`2^{-b-e}`$. Sum over such records using the prefix code. Except on mass $`2^{-e}`$, every group on the selected path satisfies the opposite inequality. This uses unconditional seed probabilities and costs no union bound over possible paths, query histories or label choices.

**Absorption.** By (2) and (3), $`G(h-e-F-2gW)\le Z+F(X+1)`$. Here $`F=O_{M,C}(n)=o(h)`$ and $`2gW\le h/16`$. Thus $`Gh\le2Z+2F(X+1)`$. Substitute in (1) and use $`WX\le D`$ to obtain

```math
WBh \le WK(h+2Z+2F)+(h+2KF)D . \qquad (4)
```

Uniformly, $B$ is exponential while $`K,h,Z,F`$ are polynomial, so the first term on the right is negligible. Also $`KF=O(h)`$. Hence $`D=\Omega(WB)=\Omega(Nk)`$, proving the claim by taking $`a_0`$ sufficiently small. This gives factors of order at least $`\ell^{1/3}`$ and $`n^{1/3}`$ over $N$ at the two endpoints.

## Scope

The same calculation permits $`\log(L+1)+\log U=O(t)`$, with a fixed implied constant. Indeed $`F=O(t)=o(h)`$ still has $`KF=O(h)`$. Information is charged at visits even if a word stays in progress for almost the entire computation. Width is an existential property of the oracle. No new storage or observation is given to the machine.

The gain remains a fixed power of the threshold. Sound circuit guessing with verification is covered, so the proof supplies no deterministic separation from that benchmark and no uniform gain against every simulator degree. A free table with unbounded control states could hold the whole input prefix without moving. Its states violate (2). This is a hand argument, pending independent review.

[Witness.lean](Witness.lean) verifies the oracle induction. `Width.simultaneous` turns any list of certified visits with matching tags from empty into a real oracle trace with exactly those events. It assumes sound final vertices and the existence of the chosen certified visits. Choosing the certificates by completeness, pricing them, and constructing the work-tape and input traces remain mathematical arguments. The [existing finite calculation](../tape-reuse-many/Groups.lean) proves (4) conditional on the combinatorial premises, with its arguments `C`, `T` and `t` set to $`X,D,e`$ respectively.
