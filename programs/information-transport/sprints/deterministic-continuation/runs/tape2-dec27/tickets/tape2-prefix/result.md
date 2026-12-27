# Both final bits force repeated crossings of the same intervals

**PREFIX · candidate for [update](../../../../../../OBLIGATIONS.md).** On the [two-level distribution](../../../../../one-tape-time/runs/tape-dec27/reports/2026-12-27-104544-chunks.md), a deterministic decider that spends only linear work motion before inspecting the last bit must subsequently make $`\Omega(NS)`$ moves. In the ordinary model the **same disjoint intervals** of its prepared tape incur this cost for either last bit. The proof counts accepted mixtures separately for each choice of final bit. Both required verdicts are YES.

## Scope

Use binary logs, $`N=2^n`$, $`\ell=\lceil\log n\rceil`$ and integral $`256n\ell\le S\le n^2`$. MCSP accepts exactly the truth tables in increasing binary address order computed by circuits with at most $S$ gates, binary AND and OR, unary NOT, free inputs, fan-out and output selection, and free or unit-cost constants. The source law is fixed for each pair of parameters **before** the machine.

Take a fixed deterministic exact decider on every word of length $N$. One finite control and alphabet, one head on a two-way work tape, one separate pausable forward input with permanent marker. Each step inspects just the scanned symbols, can replace only the scanned work symbol, moves the work head by at most one and consumes zero or one bit. No clock, coordinate signal, rewind, oracle or reset. One verdict through halt, including all delayed computation. Blank start with no length information suffices. The bound even allows any common state, head and tape depending on $`(n,S)`$ for free. Only the stated comparison additionally reveals exact support membership at the marker. Drain after an early decision in remembered states without edits or work motion.

Write $z$ for a draw, $`\beta`$ for its final bit and $`z^*`$ for the word with just that bit toggled. Cut just after consuming bit $N-1$ in one-based numbering, before inspecting bit $N$. Write $P$ for the number of unit work moves up to that cut and $V$ for the integer span of the head through the cut, including the initial and landing positions. Determinism gives the same prefix history, state, head and **entire tape** for both continuations. The external choice of the final bit $b$ ranges over

```math
\mathcal B =
\begin{cases}
\{0,1\} & \text{ordinary machine},\\[0pt]
\{1-\beta\} & \text{support signal at the marker}.
\end{cases}
```

For $`b\in\mathcal B`$ count through the verdict after the cut. Write $`c_b(e)`$ for the number of unit traversals in either direction of edge $e$, and $`E_b(I)`$ for the number of distinct sites of interval $I$ whose symbol changes at least once then, including restorations. Unchanged writes cost nothing in this count. Let $`d(I)`$ count the internal edges where the **difference tape** at the cut has unequal neighbors. Subtract the initial symbol from the current symbol modulo the alphabet size using a fixed numbering. Let $`J(I)`$ count sites still different from initialization, so $`d(I)\le 2J(I)`$.

For every fixed machine and fixed $`A\gt0`$, for all sufficiently large $n$, outside seed mass $`2^{-\Omega(S)}`$, the following holds if $`P\le AN`$. There are $`\Omega_{M,A}(N/S)`$ pairwise disjoint intervals $`I\subseteq V`$, each of length $`\Theta_{M,A}(S)`$, such that

```math
d(I)=\Omega_{M,A}(S),\qquad
E_b(I)=\Omega_{M,A}(S),\qquad
c_b(e)=\Omega_{M,A}(S)
\quad (b\in\mathcal B,\ e\text{ internal to } I).
\qquad (1)
```

In particular $`J(V)=\Omega_{M,A}(N)`$ already at the cut. Each indicated continuation changes linearly many distinct sites later and makes $`\Omega_{M,A}(NS)`$ later moves on these internal edges alone. A move crosses one edge. The time on **each** such run dominates its own prefix plus suffix moves. We never add costs of different runs, or add edits to moves on the same step. The changed sites need not be identical across phases or choices.

There is also an aggregate bound without the fixed linear cap. Put $`k=\lfloor(S/(256n))^{1/3}\rfloor`$. On the same good seeds, for each indicated $b$,

```math
N\le O_M\left(\frac{P}{k}
  +\min\left\{ E_b(V),\ \frac{1}{S}\sum_{e\text{ internal to }V}
                    \min\{S,c_b(e)\}\right\}\right).
\qquad (2)
```

The exception refers to the original seed law, with multiplicities, for this machine. There is no conditioning on having a cheap prefix.

## Source, continuations and timing of the signal

I use [full chunks](../../../../../one-tape-time/runs/tape-dec27/reports/2026-12-27-104544-chunks.md) at `1ae9ef5f800ba2efa2b2a06691c092dcbf8a1a58` and [the flip](../../../../../one-tape-time/runs/tape-dec27/reports/2026-12-27-114544-last-bit.md) at `98b2044922641fc50fe29aaeb3e59590d0fe6f0b`. Here are the needed calculations. Set

```math
a=2^{\lceil\log(nk/\ell)\rceil},\quad
q=2^{\lceil\log(k\ell)\rceil},\quad f=\log a,\quad j=\log q,\quad
t=aq,\quad K=\lfloor k/8\rfloor,\quad h=\lfloor Kt/2\rfloor .
```

The high address word $u$ indexes a consecutive chunk of $t$ positions. At low fields $x,y$ of widths $f,j$, evaluate the polynomial with successive $f$-bit coefficients from $u$ at $x$, then the polynomial with $j$-bit coefficients from that value at $y$, using the same fixed binary polynomial bases and high zero padding. For result $`c_u(x,y)`$ read the fair independent seed bit indexed by $`(x,y,c_u(x,y))`$. Two distinct chunks agree on the outer evaluation at fraction at most $`n/(fa)\le 2/k`$ by the degree bound, and at each other $x$ on at most $`f/(jq)\le 2/k`$ of inner points. Thus **any** $K$ chunks expose at least $`Kt-\binom K2 4t/k\ge h`$ distinct coordinates. Uniformly $`k\to\infty`$, $`t=\Theta(nk^2)`$ and $`h=\Theta(nk^3)=\Theta(S)`$.

Horner stages of width $r$ cost at most $`14r^2`$ gates using bit products and at most $`2r^2+r`$ XORs of four gates each, including linear reduction and addition. At most $`n/f`$ and $`f/j`$ stages cost at most $`28n\ell+56\ell^2`$ eventually. Decode position and value by shared trees, precompute subset ORs in groups of $`\lceil\ell/2\rceil`$ value indicators and mask the chosen OR for each position by its indicator. This adds at most $`24nk^3+O(t+q+\ell+k\sqrt n)`$ gates including a shared zero, since $`t\lt4nk^2`$ and $`q\lt2k\ell`$. The two leading terms $`28n\ell+24nk^3`$ cost at most $`52S/256`$, the rest $o(S)$. A conjunction of the $n$ address bits and a four-gate XOR toggle the last output for at most $`n+3`$ more gates. Both words are YES under either convention. In general constant propagation leaves at most the original gate count for a nonconstant output, and either constant alone can be made in two gates for $`n\ge1`$.

At the final low fields the map from the high word to the inner value is binary linear from $`n-f-j\gt j`$ bits to $j$ bits. A fixed nonzero kernel vector gives an earlier position $p$ repeating $`\beta`$. Use only donors with this same $`\beta`$. Every mixture with final bit $`1-\beta`$ retains $`\beta`$ at $p$ and gets signal zero. Mixtures ending in $`\beta`$ have no such guarantee. This is why the latter choice is used only without feedback.

The [boundary note](../../../../../one-tape-time/runs/tape-dec27/reports/2026-12-27-113044-boundaries.md) at `6059718befd2cb4208b39ceb20b4faf378d04cac` motivates using a base symbol and internal differences. Its read-only stretch estimate requires a factor multiplicity bound on the input and counts observed variations. I do not assume that bound for these untagged chunks or count a persistent boundary anew at every time. Below I encode one endpoint per tile.

## How much must each part of the tape explain?

Use integer tile width $`1\le w\le W=\lfloor h/(32g)\rfloor`$, where $`g\ge1`$ bits encode a symbol. Choose any translate relative to the initial head. Let $C$ count prefix crossings of tile boundaries. Intersect the tiles with $V$. Treat at most three tiles separately, those containing either extreme or the head at the cut. Their clipped cut strings cost at most $`3gw`$ bits. This also handles a landing with no subsequent prefix visit. Let $`\mathcal I`$ contain the other tiles in $V$. They have full width and every site was scanned during the prefix by locality.

For $`I\in\mathcal I`$ put $`D_w(0)=0`$ and $`D_w(d)=d\log(ew/d)`$ for $`1\le d\le w`$, using Euler's number here. Number the edges bounding or internal to $I$ from zero to $w$, so edge $i$ follows $i$ of its cells. Use $`c_b(i)`$ locally for their traversal counts. Define the price

```math
p(I)=\min\left\{w,\ D_w(d(I)),\space
\min_{b\in\mathcal B} E_b(I),\space
\min_{\substack{b\in\mathcal B\\[0pt]0\le i\lt j\le w}}
   (i+w-j+c_b(i)+c_b(j))\right\}.
\qquad (3)
```

The charge for a last portion of this tile is $`O_M(n+p(I))`$ bits. Choose a minimizing bit (either allowed one if immaterial), separately for each tile. Here is why the code permits an accepting continuation when the tile at the cut comes from **one** matching donor, potentially different for each tile.

* **Exact contents.** Send the raw cut string or the first difference symbol, the count of unequal neighboring differences, the rank of those edges among the $`\binom{w-1}{d(I)}`$ choices and the new symbols. The rank uses at most $`D_w(d(I))+1`$ bits. The tile is fixed relative to a common initial head and tape, so equality restores every actual cut symbol. Run the reference continuation there.
* **Sites edited later.** Mark on this tile just those cells edited after the cut on the chosen continuation. Send their **cut** symbols in order and a table for every intervening and end gap, distinguishing empty gaps. For each entry side and state, including whether the final input symbol or the marker is current, give the outcome of proceeding inside this unchanged gap up to first exit, halt, genuine edit or divergence. Record the side and augmented state at exit, or the kind of stop and verdict as applicable. The final bit and marker reply are fixed. Each table has constant size. There are $`E_b(I)+1`$ gaps. No lengths or physical edit coordinates are needed. Match the reference marked cells in order to the donor marked cells. Their initial symbols agree. On each step there the same local transition is possible, even on restorations. Entering a nonempty gap from either side always calls a finite, nonediting outcome on the reference path. Equality supplies that outcome on the donor, possibly after a different number of steps. Empty gaps preserve adjacency. Thus the marked symbols stay paired and every exit through a tile boundary has the right state and input phase. Entry into this tile is always from the outside, since the tile containing the head at the cut was set aside. This argument replays the reference path on the donor's gap layout, without needing the donor to have the same future queries.
* **Visits between two edges.** Send exact cut contents on the outer $`i+w-j`$ cells. On the middle interval give the ordered post-cut visits, each starting at an entry from outside and ending on departure or at the verdict. Give entry and departure sides, states and input phases, or terminal status. Use a terminating flag per list and bounded fields per visit. There are at most $`c_b(i)+c_b(j)`$ visits since the head starts outside. A crossing writes only its old cell. All middle visits can therefore follow that donor's own continuation in order, from its actual cut string, and match the reference at both ends. A move entering a halting state can use a final stationary verdict action on the landing side. No timestamp or long input cursor is needed.

Field tags and indices fit the header. For a tile with a different bit selected we will simply keep the reference when testing this bit. In each test, interleave the substituted visits, gap traversals and unchanged operations in the order of the reference at their interfaces. The input phase is part of the interface even on a paused last symbol. The rest of the tape, including everything beyond both clipped extremes, initially agrees at the cut and can run the reference transitions. The argument does not require the continuation to stay inside $V$.

## One prefix and separate products

Outside seed mass $`2^{-\lfloor h/8\rfloor}`$, **for every** width and offset above on prefixes with $`P\le N^2`$,

```math
N \le L_M\left(Z+h+t(C+1)+\sum_{I\in\mathcal I}p(I)\right),
\qquad Z=\lceil\log |Y|\rceil=O(S\log(n+S)).
\qquad (4)
```

Here $Y$ is the whole YES catalogue. An upper count is $`(n+S+2)(3(n+S+2)^2)^S`$ using free constants and padding.

Adapt the [group construction](../../../../../one-tape-time/runs/tape-dec27/tickets/tape-reuse-many/groups.md) at `6fca8b3ca759e71b0876dac3f0b02825c6762d67`. Assign advances to the old head's tile. Omit the final incomplete chunk of the prefix and at most $C$ more chunks whose advances are split between tiles. Each split needs a crossing between the first and last old positions and those time intervals are disjoint. Assign each tile to its selected bit in (3), choosing any allowed bit for the special tiles. **For each bit separately** sort intact chunks by tile then input order, form groups of $K$ and leave one possible remainder. With $G$ full groups in total,

```math
N\le t(1+C+K(G+2)).
```

Mark the last advance in a tile of the earlier group when successive groups, including a remainder, share that tile. There are at most $G$ marks. Give a group its tile portions between successive marks there, including first and last portions as appropriate. Include all visits in a portion, including pauses and advances on omitted chunks. Tiles without intact chunks and remainder portions can stay fixed. Split visits at crossings, marks and the prefix end. A simultaneous crossing and mark ends one visit. There are at most $`C+G+1`$ visits altogether.

Each full group has its own prefix-free record. Include $`\beta`$, chosen bit, width, shift, relative span, cut head and control, portion identifiers and first and last flags. List its visits in order per portion with both endpoint controls, relative positions, input cursors, exposed symbols and boundary flags. A symbol field at the pre-final cut is just a placeholder for the chosen continuation, since it has not been inspected. Include clipped tile snapshots on both sides of each ownership mark when owned. Only the last portion of a tile gives the code above for the cut. The first portion starts on the common initial tape. No visit writes the cell it merely lands on. Portions, counts and visit fields fit $`O_M(n)`$ bits each by the prefix move cap, even with unbounded stationary time. Send counts before lists and use the delimited payloads above for the unbounded post-cut lists. For record lengths $`l_R`$ on this prefix,

```math
\sum_R l_R\le F_M n(C+G+1)+2gwG+3gw+
  F_M\sum_{I\in\mathcal I}p(I)
\qquad (5)
```

for a fixed constant $`F_M`$. Each owned portion has a visit, so its header is covered. Clipping never omits a written position.

Let $`U_R`$ be the set of consumed bit patterns of a full group with record $R$, over all such source prefixes and choices. Matching the record fixes precisely the consumed positions, even across visits with no advances. Fix a reference prefix and **one** allowed final bit $b$. Independently replace the visits of each group assigned to $b$ by a donor realizing any pattern in its set. Keep all other prefix portions. Each replaced visit starts with the appropriate local contents from initialization, a matched mark or its previous visit. Intervening visits elsewhere never write this tile. Ports restore adjacency and the state. The consumed word is determined in cursor order. At a pause, agreement on the held symbol propagates through any subsequent empty visits to the advance that consumes it. A prefix visit ending on the penultimate advance cannot inspect the last letter.

Thus the head and control at the cut agree with the reference. Each tile either has the reference contents or comes from the matching donor of its last portion. The chosen continuation accepts by the three replay rules above and the signal calculation. Distinct choices make distinct input words by disjointness. Full-domain soundness gives

```math
\sum_{R\text{ assigned to } b}\log |U_R|\le Z,\qquad
\sum_R\log |U_R|\le 2Z.
```

The second inequality adds **counts in logs**. It does not require a mixed run to pass both tests and adds no physical costs.

For a fixed possible record, the occurrence event has original probability at most $`|U_R|2^{-h}`$. Each pattern fixes at least $h$ independent seed coordinates in its $K$ chunks. This implication needs no conditional independence given the record. By the prefix code, the probability that any occurring record has $`\log |U_R|\lt h-l_R-\lfloor h/8\rfloor`$ is at most $`2^{-\lfloor h/8\rfloor}`$. Taking the code across widths, offsets and local choices already covers them simultaneously. On every remaining prefix, sum these lower bounds, use (5), $`2gw\le h/16`$ and $`F_M n=o(h)`$. This bounds $Gh$ by $`O_M(Z+h+n(C+1)+\sum_I p(I))`$. The chunk count, $`Kt=O(h)`$ and $`n=O(t)`$ give (4).

## From descriptions to physical work

For (2), take $`w=W=\Theta_M(S)`$. If $`P\gt N^2`$ the prefix term suffices. Otherwise average (4) over all $W$ translates. Each prefix move crosses a tile boundary for exactly one translate. For any given allowed bit, (3) bounds the price sum by $`E_b(V)`$. It also bounds each price by the sum of the two boundary crossing counts capped individually at $W$, by taking $`i=0,j=W`$ and using the raw alternative. Over all translates each internal edge can appear as a boundary at most twice, once for each adjacent tile. Neither external edge enters since the extreme tiles were set aside. As $`t/W=O_M(1/k)`$ and $`Z+h+t=o(N)`$, this proves (2).

To get the **same** long intervals for both continuations, it would be insufficient to apply (2) twice. The following use of several widths incurs no additional probability loss.

Take $`P\le AN`$ and put $`B=A+1`$, so $`|V|\le BN`$. Use a fixed number $m$ of widths, $`w_0`$ the largest power of two at most $W$ and $`w_s=w_0/2^s`$ for $`0\le s\lt m`$. We choose $m$ below independently of $n$. At each width take a translate with $`C\le P/w_s`$. The term $`t(C+1)=o(N)`$ for any such fixed $m$ since $k$ diverges. Thus (4) gives $`\sum_I p(I)\ge 2\eta N`$ for a fixed $`\eta\gt0`$ depending only on the machine, for example $`1/(4L_M)`$ after increasing $`L_M`$ to at least one. Call a tile expensive if $`p(I)\ge\lambda w_s`$, where $`\lambda=\eta/B`$. At each scale expensive tiles have total length at least $`\eta N`$, since all others contribute at most $`\lambda |V|`$ and $`p(I)\le w_s`$.

For each bit separately, call an edge low when $`c_b(e)\lt \lambda w_{m-1}/4`$, using **one threshold at every scale**. Delete these edges from $V$. If an expensive tile of width $w$ contains a low internal edge, let $i,j$ be its first and last low internal edges. If $`i\lt j`$, (3) implies $`i+w-j\ge\lambda w/2`$. If they coincide the left side equals $w$. In either case one outer interval of length at least $`\lambda w/4`$ lies in a single surviving component and includes its endpoint abutting a low edge. Charge the tile length $w$ to that endpoint.

For a component of length $r$, an endpoint receives at most one charge per width by disjointness, and each charged width is at most $`4r/\lambda`$. Their geometric sum is at most $`8r/\lambda`$. Summed over both endpoints, all components and at most two bits, the total length of defective expensive tiles over **all** scales is at most $`32BN/\lambda`$. Choose a fixed integer $`m\gt64B/(\lambda\eta)`$. Some scale now has at least $`\eta N/2`$ length of expensive tiles with **no** low internal edge for **any** allowed bit.

Each such tile has $`E_b(I)\ge\lambda w`$ for every allowed bit, and $`D_w(d(I))\ge\lambda w`$. Since $`x\log(e/x)\to0`$ at zero, the latter forces $`d(I)\ge c_\lambda w`$ for some positive constant. All selected widths and the common edge threshold are of order $S$ for this fixed machine and cap. This proves (1). Only the selected disjoint intervals contribute to the final movement count.

## Controls and limits

* Storing a copy by a single sweep pays $`P=O(N)`$ and can leave every copied cell different using a blank symbol distinct from both data symbols. A deferred scan or any bounded number of sweeps has bounded crossings per edge and violates (1) on typical seeds if it is the entire remaining work. Unbounded work elsewhere cannot repair that deficit. On just the exhibited YES pairs a constant answer suffices. Full-domain soundness on mixtures does the work.
* With feedback a deterministic decider can copy, accept immediately on a positive signal and otherwise decide exactly from the copy. Thus **no** comparable post-cut claim on $z$ follows in this model. The inference concerns the *same prefix* on $z$ and the later work on $`z^*`$. A nondeterministic recognizer can add a branch draining motionlessly and accepting precisely on a positive signal to a complete exact recognizer. The branch is sound, with zero edits and moves on all source words. It need not support the flip. The [separate-cover example](../../../../../one-tape-time/runs/tape-dec27/tickets/tape-check-cuts/review.md) at `0d93f461d23574e6d8f96f8c7692c1f90ac635f3` has a different oracle. No constancy on our mixtures is supplied by small covers at individual cuts.
* The ordinary one-bit version of the record argument applies also to a sound accepting path. Its gap table may list the finite relation of possible exits and halts without edits. The **common** spatial conclusion needs a prefix supporting both answers. Guessing a circuit or guessing the final bit and checking it can give different prefix tapes. The claim says nothing about a common layout across such guesses. An unrestricted free trie defeats the fixed state cost.
* The unconditional alternative (2) still permits paying $`\Theta(Nk)`$ before the cut and little afterward. A fast prefix is a hypothesis of (1), not a consequence of the model. There is no exponent improvement over the earlier unconditional total bound, no extension here beyond $`S\le n^2`$, and no assertion of a genuine YES/NO split or of priority. A stronger time conclusion needs to charge a machine that has already spent that prefix cost.
