# A common set of expensive rejections for the guarded columns

**PREFIX · candidate for [update](../../../../../../OBLIGATIONS.md).** Yes at the scale $`\Omega(DB/K)`$. One set of $O(RB)$ prefix positions admits $`2^{\Omega(B)}`$ changes, **each** giving an actual MCSP NO with **every** matching column, and each rejected run pays the indicated later motion. The earlier moves and even the earlier running time are exactly preserved. The words can be made NO on *every possible completion*, though the motion assertion is only for the specified columns.

## Quantifiers and stronger form

Use [the guarded construction](../tape2-prefix-guards/guards.md) at `5c7b66a1619ec5eb7a5687129f8af64e00191fdf` and [the first cut](../tape2-prefix-compress/return.md#result) at `f764294eae518ddf7e41a07f1ed1dfafe218ddff`. All logs are binary. Fix rational $`0\lt\mu\lt1/8`$ and real $`0\lt\epsilon\lt1/2`$. Write

```math
\begin{aligned}
N&=2^n,\quad S=\lfloor N^\mu\rfloor,\quad L=\lfloor\log S\rfloor,\quad B=SL,\qquad
k=\lfloor L/16\rfloor,\quad K=2^k,\\[0pt]
R&=32K^4,\quad D=N/R,\quad q=2^{\lfloor(\log(\epsilon B/8))/2\rfloor},\\[0pt]
m&=\lfloor(1-\epsilon)B\rfloor,\quad P_0=2^{\lceil\log m\rceil},\qquad b=m+RP_0/2 .
\end{aligned}
```

The table has increasing binary addresses. MCSP uses at most $S$ gates, binary AND and OR, unary NOT, free inputs, fan-out and output, with free or unit-cost constants. The source, including its cost-$`S-2k-3`$ cores, is fixed before the machine. For each fair field seed $U$ of $`q^2`$ bits, experiment $`\beta`$, payload $u$ of length $m$ and selection $A$ of one bundle per pair, let $p$ denote the full prefix of length $N-b$. The matching columns are precisely the following among the displayed suffixes, by [the parent gate argument](../tape2-prefix-guards/guards.md#label-lower-bounds).

```math
s_T=s_\beta(u,T),\qquad T\subseteq A .
```

All $K$ words $`p\,s_T`$ are YES. Flipping the literal final bit gives NO. The [review](../tape2-check-guards/review.md) at `d359e3139614aac07d72407ef69ec6232240cacc` confirms the underlying labels.

Fix any exact deterministic decider on **all words** in the [sprint model](../../../../SPRINT.md). There is one initially blank work tape with finite alphabet, one local head and one forward input with holds and permanent marker. There is no clock, support feedback, length advice or reset. Count all steps to one verdict, with each work move of distance one charged once. Let $P$ count work moves through the advance to the cut, before inspecting the next letter. Let $I$ contain the edges between the two extreme sites reached through that landing, including the start in computing the extremes. On any continuation define

```math
X(t)=\sum_{e\in I}\min\{B,H_e(t)\}
```

with $`H_e(t)`$ the number of later crossings through instant $t$. This quantity only counts a subset of the later moves.

Fix $`A_0\gt0`$. For all sufficiently large $n$ outside original seed mass $`2^{-\Omega(B)}`$, the following holds simultaneously for every $`\beta,u,A`$ with $`P\le A_0 N`$. For **any** nonnegative integer targets $`r_T`$ satisfying

```math
\sum_{T\subseteq A} r_T\le c DB
\qquad (1)
```

for a sufficiently small fixed $`c\gt0`$, one can choose $`\Omega(D/B)`$ pairwise disjoint sets of prefix positions, each of size $O(RB)$. On each set one may keep the reference or choose any of $`2^{aB}`$ alternatives (rounded up), for any fixed $a\gt0$ specified in advance. All choices on these sets can be combined independently. For any resulting prefix $`p'`$ with a nontrivial choice the following properties hold.

* No continuation of length $b$ gives an MCSP YES. In fact each nontrivial choice pins a forbidden pattern on just $O(B)$ positions of its own set.
* The history through the cut has the original step and move counts, head position, control and work span. The tape may differ. On **each** unmodified $`s_T`$, the actual rejecting computation reaches $`X\ge r_T`$ before its verdict. In particular the cost on each such computation is at least $`P+r_T`$ work moves. The later crossing interfaces on one common translated grid agree through these observations in the sense specified below.

Take $`r_T=\lfloor c DB/K\rfloor`$ and vary one set to obtain the requested rectangle. The sets can depend on the machine, row and targets. Constants can depend on the fixed machine, parameters, cap and, for the size of a set, $a$. There is no conditioning on how many histories meet the cap. Equation (1) allocates a **description budget**. It does not add work on mutually exclusive runs.

## Stop and choose one grid

On each matching run separately stop at the first attainment of its target or at halt if earlier. For zero stop at the cut. This is only an observation, never an extra signal. Include a terminal landing site for a halt. Let $g$ bits suffice for a work symbol. Write

```math
d_0=\lceil 4/\mu\rceil,\qquad l=\lfloor q/(4d_0)\rfloor,\qquad
h=\lfloor lq/2\rfloor,\qquad w=\lfloor h/(64g)\rfloor .
```

Here $`h,w=\Theta(B)`$. Tile the work line by intervals of width $w$. With one shift common to all runs let $C$ be the earlier boundary crossings and let $V$ sum the stopped, clipped counts over old grid edges and columns. Averaging over shifts gives one shift with

```math
C\le 3P/w,\qquad V\le 3c DB/w .
\qquad (2)
```

Indeed the means are at most $P/w$ and $cDB/w$. Use the union bound for the two upper tails, treating a zero mean exactly. This uses the common earlier history, including all pauses and preparation. It places no bound on later work outside $I$.

Use **one fixed physical slice** of the unmasked field, with $z=0$, leading-zero $Z$, $y=0$ and all of $`X,D_1,D_2,r_1,r_2`$ zero in the parent address notation. Here the address field $X$ is unrelated to the clipped count. It has one contiguous $q$-chunk per polynomial name, $M=D/(4q)$ distinct names. Any $l$ see at least $`l(q-ld_0)\ge h`$ independent seed coordinates among their bits. The distinct formal polynomials agree in at most $`d_0`$ arguments per pair. This uses [the field projection](../tape2-prefix-guards/guards.md#count-names-once-then-charge-each-physical-walk) only once per name.

A chunk split across departure tiles uses a crossing between its first and last advancing sites. These intervals are disjoint. Omit at most $C=o(M)$ split chunks since $`Rq/B=o(1)`$. Sort the rest by tile and then input position, making $G$ groups of $l$ with a possible remainder. Thus

```math
G=\Theta(D/B),\qquad Gh\ge c_0D
\qquad (3)
```

for a constant $`c_0\gt0`$ independent of $c$. Unlike a partition by a worst continuation, **every group will use all columns**.

## One earlier portion, many stopped continuations

Use the [density portions](../tape2-prefix-density/density.md#one-representative-per-name-allowing-partial-copies) at `79972a714f7be3dd35087fe12e14b4300e4bdde8`. Between neighboring groups sharing a tile, mark the instant after the earlier group's last selected advance there. Include the remainder in placing these marks. Give each group the whole portions of tile history between marks, through the cut for final portions. Every visit in a portion belongs to it, even when reading unrelated positions, holding or working on another copy. A crossing belongs to its departure tile. Unused tiles and remainders stay with the reference. At most $G$ marks and $C$ crossings split the earlier execution into at most $C+G+1$ visits.

Flag a tile if it contains either earlier extreme or the cut head. On **any** listed future also flag the tile of the observation endpoint, tiles of later advancing departures through that endpoint, and tiles incident to an old grid edge with at least $B$ later crossings in that observation. Drop a full group from substitution if it owns a final portion of any flagged tile. The loss is at most

```math
3+K(1+b)+2V/B=o(D/B)+O(cD/B).
\qquad (4)
```

Each flagged tile has at most one final owner. Earlier portions remain available with endpoint snapshots. For large $n$ and small $c$ the loss is at most $G/8$. An unflagged used tile has both boundaries in $I$. All visits there during each later observation enter and exit with the input stationary. Their total number over unflagged used tiles and columns is at most $2V$. This includes returns from arbitrary excursions on fresh tape.

### Joint record

Use a fixed, unambiguous binary encoding per retained group. At fixed machine and dimension include the grid shift, chosen chunks, portion list with flags, the earlier cut head and state and the two extremes. Use any fixed column order given $A$, recording $A$ and $`\beta`$ in $O(n)$ bits. There is no need to send $u$.

1. Record the ordered earlier visits in each portion, including entry and exit states, relative head positions, input cursors, exposed letters and boundary flags. At a mark include the updated entire tile snapshot on each owned side, also when the marked step crosses an edge. Use a placeholder for the landing at the cut. Give the exact earlier steps, moves and extreme sites of the portion, including landings. All these fields cost $O(n)$ bits each. To see the time bound, a deterministic halting machine cannot repeat a control and scanned work symbol while both heads stay put with fixed input. All stretches with neither head moving thus have bounded length. Earlier steps are $`O_{\mathcal M}(N+P+1)`$.
2. For each owned final portion and **each** column give the list of its later visits through that column's observation. Give the two sides, endpoint states and held letter or marker in constant bits per visit. In addition give the sum of the **clipped crossing counts on internal edges of this tile** in the observation. This is at most $Bw$, even if an internal edge was crossed arbitrarily often. Counts, delimiters and this total cost $O(n)$ per tile and column. No time, length of a fresh excursion, or absolute post-cut position off the old tape is sent.

There are $O(C+G+1)$ portions. Each visit to an unflagged tile after the cut crosses light boundaries. Thus the aggregate number of bits on the reference is at most

```math
2gwG+O_{\mathcal M}\big(nK(C+G+1)+nlG+V\big).
\qquad (5)
```

Here $`nK(C+G+1)=o(D)`$ since $`nKR/B=o(1)`$, and $`nlG=O(nD/q)=o(D)`$. Also $`2gwG\le Gh/32`$. Equations (2) and (3) allow choosing $c$ small enough for (4) and for (5) to be at most $Gh/16$ eventually. At most $G/4$ retained groups can then have length greater than $h/4$.

## One occurrence supplies all the later visits

For a record $E$, let $`\mathcal P_E`$ be the set of selected input patterns in all its occurrences over all rows, budgets meeting (1), retained groups and shifts under consideration. Include only occurrences with the cap. **One occurrence** realizes a pattern with a single earlier history and its own complete list of stopped observations. Visits for different columns are not drawn from separate pools.

For each fixed $E$ the selected physical chunk positions are fixed. Their labels are functions of the same specified seed coordinates for every payload, selection and experiment. Hence an occurrence on a uniform seed has probability at most $`|\mathcal P_E|2^{-h}`$, even allowing an arbitrary witness to the occurrence. Exclude all seeds admitting a record of length at most $h/4$ with fewer than $`2^{h/2}`$ patterns. A union over the short bit strings costs at most $`2^{1-h/4}`$. There is no union multiplier for the choices of budgets, masks, suffixes or payloads.

On a remaining reference row, independently choose any matching occurrence for each short retained group we wish to vary.

* Substitute its earlier visits in the order of the reference interfaces. At the first visit the tile starts from the common tape or a matched snapshot. During this portion other tiles cannot write it. At each mark the outgoing contents match, as do the entry and exit controls and head positions. Visits have the same consumed ranges. Concatenate their letters in cursor order. A held letter at a change of supplier is matched up to its consuming advance, even through a chain of visits consuming nothing. There is no inspection of the suffix on the last prefix advance. Thus **one prefix** is obtained, independent of the column to be used next. The earlier step and move counts agree by summing disjoint portion totals and unchanged visits. Their extremes preserve the old span.
* The landing at the cut has the reference state and head. Each changed tile then has its final owner's donor contents. In any fixed column, run its reference future with visits to these tiles supplied in order by **that same owner's occurrence**, using the corresponding column there. The donor may have a different payload. The replaced visits consume no input and have exactly the reference held symbol, so the reference suffix itself is unchanged. Sides and endpoint states agree at crossings even for adjacent substituted tiles. Writes affect only the departing cell. The cut and observed endpoint are outside all changed tiles. All uninvolved cells, including any fresh work, follow the reference. Once the new prefix is fixed, determinism makes this legal replay the actual history to the matched endpoint.
* In each column every work edge on the translated grid has the same ordered crossings, directions and arriving states from the cut through that endpoint. The crossing counts on tile boundaries agree literally. On interiors of changed tiles the clipped totals agree by the extra field in the record. All other edges have the reference history. Consequently $X$ is exactly preserved at that endpoint, even if durations or individual internal crossings differ. We match an endpoint of the replay, not necessarily its *first* attainment of the target. If the reference had halted, the replay would give that same accepting verdict. If it was nonterminal, no earlier verdict can interrupt this legal history. This also rules out a sentinel that would otherwise reject a changed prefix before paying.

## How many actual bits change?

The support of a group is the union of the input ranges consumed by **all** its earlier visits, determined by the record. These supports are disjoint and have total size at most $N$. Drop groups with more than $8N/G$ positions, losing at most $G/8$. By (3) each remaining support has size $O(RB)$. After (4) and (5) at least $G/2$ groups are short, retained and within this size bound. A single group may give far fewer patterns than the global YES bound. Use a fixed number together.

The log size of the entire positive catalogue, by padded circuit lists including free constants, is bounded by

```math
Z_0=\log_2\!\left((n+S+2)(3(n+S+2)^2)^S\right)
=(2+o(1))B .
```

Choose an integer $j$ independent of $n$ large enough that $`jh/2\ge (a+5)B`$ eventually. Partition the surviving groups into batches of $j$ and discard any leftover. A batch permits at least $`2^{jh/2}`$ different patterns on its $`jlq=O(B)`$ selected bits, since its groups are disjoint. Remove the projection of **all** MCSP YES words on those positions, at most $`2^{Z_0}`$ patterns. At least $`\lceil 2^{aB}\rceil`$ remain. Choose once and for all a realizing tuple of donor occurrences for each such alternative. The support set of the batch is the union of the whole earlier supports, still $O(RB)$. It need not be a contiguous interval.

Each nontrivial choice already forbids every YES completion, irrespective of choices elsewhere. Distinct choices yield distinct prefixes by the disjoint selected positions. The exchange just proved supplies one legal history on each suffix with the same observation. In particular **none** of the original observations can have halted, even exactly on reaching its target. Otherwise a changed prefix would give a genuine NO accepted on that column. This proves the motion and decision assertions. The count concerns actual circuit labels, without assuming a promise on hybrid words.

The forbidden-pattern argument can delete the projections of any additional fixed catalogue of log size $O(B)$ at the same time, increasing $j$ by a constant. This will let us test a comparison machine on the very same negatives. No step asserts that the independent mixed prefixes are a new sample from the original source.
