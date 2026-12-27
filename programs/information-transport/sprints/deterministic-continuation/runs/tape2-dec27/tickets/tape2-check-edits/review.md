# Can all the later edits be moved away from the stored suffix?

**Confirmed for the two assigned claims together.** This CHECK concerns [edits.md, exact statement](https://github.com/amcnamara/research-complexity/blob/d65c8685777ba022b76bdd6428acfd1d6456d38f/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-edits/edits.md#L5-L30) at `d65c8685777ba022b76bdd6428acfd1d6456d38f` and the [update obligation](../../../../../../OBLIGATIONS.md). There is one pairing per length, chosen before the individual machine. It retains every uniform seed and gives genuine opposite labels within Hamming distance $33Z$.

* For each fixed exact deterministic decider, outside original seed mass $`2^{-\Omega_\mu(H)}`$, **each** execution costs $`\Omega_{\mathcal M,\mu}(B\sqrt S)`$ unit work moves from the cut.
* On that event, for any fixed $`A\gt0`$ and sufficiently large $n$, $`P^+\le AB`$ implies $`P^-=P^+`$. Inside the common read span are $`\Omega_{\mathcal M,A,\mu}(B)`$ disjoint blocks of bounded length. The bound may depend on the machine, cap and exponent, and is independent of length. Each contains a common marker difference and a genuine later edit with the same site, old symbol and new symbol on the two executions. Those two witnesses within a block can occupy different sites. Every internal edge and both bounding edges have $`\Omega_{\mathcal M,A,\mu}(H)`$ post-arrival crossings on both runs.

**Exposure.** Reused CHECK session. I previously checked last-bit retention, intervals, choices, joint motion, common negatives, the read tradeoff, guards, reader families, density and persistence. I knew the projection, clipped movement, substitution and first-sparse arguments. I had seen the edit claim mentioned as outside the preceding review. I [froze this test and exposure](../../results/tape2-check-edits.json) before opening its evidence.

I tried a read-only copy with all scratch space on fresh tape or in sparse holes. Long visits and persistent differences alone do not rule this out. The decisive cost is that a block left unedited has only a finite set of responses to entrances. I give an independent proof for the assigned scope using a **global count of blocks**. It uses whole unedited blocks, with no relocation of edited cells and no switch at a local sparse image. I also checked the pinned proof's different handling of these issues below.

## Source and accounting

Use binary logs, increasing binary addresses, fixed rational $`0\lt\mu\lt1/8`$, $`N=2^n`$, $`B=N/2`$, $`S=\lfloor N^\mu\rfloor`$, $`L=\lceil\log S\rceil`$, $`Z=SL`$. For $`Q=2^{\lfloor(\log Z)/2\rfloor-8}`$, $`t=\lfloor Q/\sqrt n\rfloor`$ and $`H=Q\lfloor Q/t\rfloor`$, rounding gives

```math
 2^{16}Q^2\le Z\lt2^{18}Q^2,\quad
 Q^2/2\le tH\le Q^2,\quad nt^2\le Q^2,\quad nt\le2H .
```

Hence $`t=\Theta_\mu(\sqrt S)`$, $`H=\Theta_\mu(n\sqrt S)`$, $`Q/H=O(1/\sqrt n)`$ and $`Zt^2\mathrm{poly}(n)=o(B)`$.

I used [SOURCE's field and catalogue bounds](https://github.com/amcnamara/research-complexity/blob/00a6203de16fc16c67f955a248179fc6786e8963/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/joint.md#source-and-sizes). Each suffix chunk of length $Q$ uses a distinct padded polynomial from the high address bits and evaluates it at the low argument $x$. Its degree is at most $`d=\lceil4/\mu\rceil`$ eventually since $`\log Q\sim\mu n/2`$. The $`Q^2`$ seed coordinates are independent fair bits and the suffix entries are their indicated projections. Within a chunk the coordinates $`(x,f(x))`$ are distinct. Two chunks share at most $d$ by the root bound.

Horner evaluation by convolution and fixed polynomial-basis reduction costs $`O_\mu(n^2)`$ gates over binary AND and OR and unary NOT. For lookup let $l$ be the largest power of two at most $`L/2`$. Decode row and column indicators with shared prefixes, build all subsets of the columns by adding one indicator at a time to an OR, mask the desired OR by each row and combine. With free inputs, fanout and output selection the lookup costs

```math
 4Q^2/l+2l+2^l+O(L)\le S/4096+o(S).
```

One high-bit AND imposes $`F=0^B`$. Constants fit under either convention. Propagation removes free constants for nonconstant outputs and constant tables fit either budget. Padding by unused gates with $`c=n+S+2`$ available wires as an upper bound gives at most $`c(3c^2)^S\le2^{8Z}`$ YES tables.

Start at the actual configuration just after advancing off $F$ and before suffix inspection. Charge the full preparation from blank separately. The work tape can be nonblank at the cut. Use the stated single two-way work tape and pausable forward input, permanent marker and one exact full-domain verdict. A transition observes the two scanned symbols, writes only on the work cell there and moves each head by at most one. There is no clock, position signal, length, advice, reset or feedback. Drain an early verdict with no work movement or edits. Count work moves on input holds too. The advance onto the marker ends the read, so only transitions **starting** in the marker phase can supply later edits. A stationary change or restoration counts, a same-symbol write does not.

## Independent stopping rule

Pad the enumeration so that normalized machine $i$ uses at most $`2^i`$ states and as many work letters. Take a sufficiently large integer $C$ depending only on $`\mu`$ and the coding conventions. Set $`j=Ci`$, $`G=2^{2i+10}j`$. At this length include the exact deciders with $`1\le i\le n`$, $`j^{13}\le t`$ and $`G^2\le n`$. This semantic filter eventually includes every fixed decider.

On the reference YES stop the read at $`R=\lfloor Bt/j^{12}\rfloor`$ moves or marker arrival, with the move stop winning ties. Use

```math
\begin{aligned}
 p&=\min(P^+,R),\qquad a=1+\lfloor p/B\rfloor,\qquad
 W=j^4aH,\qquad V=j^3W,\\[0pt]
 a&\le2t/j^{12},\quad K=V/H=j^7a\le2t/j^5,\quad
 V\le2Q^2/j^5,\quad p/W\le B/(j^4H).
\end{aligned}
```

At $`p=R`$ end the observation. If $`p\lt R`$ and $`a^2\gt n`$, watch up to $R$ further moves or halt. Tile the work tape with width $W$ relative to the cut head. Choose a shift giving at most $`2p/W`$ read boundary crossings and in this capped return case at most $`2R/W`$ later boundary crossings. Sum counts divided by their mean bounds and average over shifts, dropping zero bounds. Each edge occurs once.

For $`p\lt R`$ and $`a^2\le n`$, choose a shift with at most $`2p/W`$ read crossings using the read alone. This case covers every fixed linear read cap eventually. Put

```math
 b=Gj^8a,\qquad u=\lceil H/j^4\rceil,\qquad
 r=\left\lceil B/(G j^{20}a^2)\right\rceil .
```

Leave the two ends of each tile out, and partition the rest from the left into full blocks of $b$ cells and a remainder. Thus both bounding edges of each full block are internal to its tile. Call a block complete once it contains a difference at marker arrival relative to the cut, has seen a genuine later edit, and every incident edge has at least $u$ later crossings. The two sites need not coincide. Observe until $2r$ complete blocks or halt. Freeze the marker test at arrival. The count is monotone. A transition can complete at most two blocks, since a newly completed block contains its departure or landing cell. Thus at most $`2r+1`$ are complete at the endpoint, without any time limit.

## Replacing a tile

For a tile consuming any observed input give its index, machine, shift, $p$, phase, counts and endpoint flags. Send **all** its read visits, even those containing only holds, with entry and exit states, sides, positions, input cursors and held letters, work move counts and extrema. Include start or stop control, verdict and zero-action landing flags. Split even a continuing visit at arrival. A move stop protects the current unconsumed letter if present. These fields take $`O(n)`$ bits per header or visit because $`p\le N^2`$ and positions are relative to the common cut. For a capped return give all later visits of this tile including move counts at $`O(n)`$ each.

For the block rule take as middle the cells between the first and last internal edges with fewer than $u$ later crossings. With fewer than two such edges take the empty middle. Give the middle's visit list through the global endpoint. There are at most $`1+2u`$ visits, each needing $`O(i)`$ bits for side, state and flags at the permanent marker. Counts, middle limits and possible interior start and endpoint offsets fit the header. No absolute later time or unbounded location is sent.

Give raw marker symbols for the exterior parts of the tile ends, remainder, blocks touching an extreme low edge and blocks containing the head at arrival or at the observation endpoint. There are constantly many such exceptions per tile, including both sides of a lone low edge. The price is $`O(n+ib)`$. Every remaining exterior block has all incident edges high and only complete post-marker visits. Use one tag per block.

1. With no marker difference, use the cut tape itself.
2. With a marker difference but no later edit, send a relation between entrance and exit ports. Each port specifies side and state. Admit exactly finite passages that leave by that port without a single genuine change. Allow stays, same-symbol writes and reflections. This costs at most $`4\cdot 2^{2i}`$ bits.
3. Otherwise send its exact $b$ marker symbols. This block is complete, so the global count pays for it.

This is the [short-block method](https://github.com/amcnamara/research-complexity/blob/f764294eae518ddf7e41a07f1ed1dfafe218ddff/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-prefix-compress/return.md#describing-the-cut-in-a-tile) with a different global budget. The second case permits any number of calls. For each reference entry the equal relation on donor contents supplies a finite passage with the same exit, leaving those contents unchanged for the next call. Since the physical block has the same ends, even a reflection lands correctly. The table makes no promise about an interrupted visit. This is why the endpoint exceptions matter.

For read replacement, follow the reference order of tiles with substituted tiles using their donors' own visits in local order. Each starts with the true cut tape. Only a departing cell can be written, so earlier local steps determine the contents at each entry. Ports give the correct state and position. The consuming cursors fix the new strings, with matching letters across chains of holds all the way to consumption or the protected stop. A simultaneous move and advance protects the newly exposed letter at the join. Read move counts and extrema agree. Letters past a protected stop are free.

After arrival, capped returns use each substituted tile's later visits on its own marker image. In the block case use donor visits on the middle, the matched finite passages on unedited blocks and reference steps everywhere else. Induct on the reference order of these pieces. At every crossing the source writes on its own side, then supplies the agreed landing and control. Adjacent pieces can use different donors. A final crossing with no action on landing is covered. An interior start or unfinished visit uses the recorded endpoint data or the exact block. There is **no later handoff** in this proof. A true halt keeps its verdict. An artificial endpoint need only give a legal fragment, regardless of when the mixture would satisfy the observer. The sequence of actual steps based on any untouched tile agrees, including stationary writes and both old and new symbols.

## Count once on the original seed law

### Discarding excess concentration

I recomputed the [full-portion estimate](https://github.com/amcnamara/research-complexity/blob/88b02dc751164c35f1865fda3d3afd40f1f328b7/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-density/density.md#repeated-use-of-a-small-work-region). Discard tiles with at least $V$ observed advances or more than $`V/Q`$ read visits. For the first group split the local read history after each $V$ advances. For each full portion with at most $`V/(16Q)`$ visits give both join snapshots of the tile and all read ports including cuts inside visits. Machine, width, shift, portion index and all fields fit in

```math
 2iW+O(n+nV/Q)\le V/16
```

by $`i/j^3\le C^{-3}`$, $`V\ge H`$ and $`n/Q=o(1)`$. The record fixes the consumed positions. Losing two partial chunks per visit leaves at least $`7V/8`$ letters in full chunks. Pair collisions leave at least $`7V/8-d(V/Q)^2/2\ge3V/4`$ distinct seed bits.

If a fixed record admits fewer than $`2^{V/2}`$ patterns, occurrence has unconditional probability at most $`2^{-V/4}`$. Union over fewer than $`2^{1+V/16}`$ descriptions per size and all integer $`V\ge H`$ costs $`2^{-\Omega(H)}`$. Elsewhere, within each machine separately, all such short full portions can vary independently. Snapshots restore contents at joins, and the original accepting continuation is available with the original unread tail and protected letter, even for a truncated read. The portions consume disjoint positions, so the YES catalogue limits them to $16Z$ advances in total.

After splitting there are $`O(1+p/W+B/V)`$ visits. Remaining full portions cost at most $16Q$ advances per visit on average. Remainders at most double the full-portion cost. Other discarded tiles cost at most $Q$ advances per visit on average. Summing over indices with their own parameters gives

```math
 O\left(\sum_i [Z+Q(1+p/W+B/V)]\right)
 =O(nZ+nQ+BQ/H)=o(B)
```

using $`\sum_i j^{-k}\le2/C^k`$ for $`k\ge2`$.

### Pricing repeated records

Partition the suffix into aligned intervals of $H$ positions made of whole chunks. Drop the remainder and intervals containing any exposed unconsumed stop letter. At each machine every remaining interval is wholly consumed or unread. Drop any consumed interval whose advancing departures span two or more tiles, charging a distinct crossing between its advances. Now any interval using a discarded tile costs its whole length in the discarded advances. The total loss is at most $`(n+1)H+2B\sum_i j^{-4}+o(B)\lt B/4`$.

For each surviving input interval send its index and at each machine an unread flag or the **whole** containing tile record. A tile recurs at most $`K=V/H`$ times. Over all intervals and indices, headers and raw exceptions cost $`O(\mathrm{poly}(n)B/H+t\,\mathrm{poly}(n))=o(B)`$ since $b$ is polynomial in $n$ where used. Per index, up to absolute factors,

```math
\begin{aligned}
 K n R/W &= j^3 nR/H\le 2B/j^9,\\[0pt]
 K i b(2r+1)&\le 5iB/j^5,\\[0pt]
 (B/H)\big(i(1+2u)+G(1+W/b)\big)
 &= O\big((i+1)B/j^4+GB/H\big).
\end{aligned}
```

The first line handles read and capped return visits. The second repeats exact complete blocks, using $`K b=G j^{15}a^2`$ and $`B/(G j^{20}a^2)\to\infty`$ uniformly in this branch. The third prices one middle list and all fixed-size tags and tables **directly per interval**, using $`GW/b=H/j^4`$. Only the block case needs the last two lines. The sum is below $`B/128`$ for sufficiently large $C$ then $n$. Consequently at least $`B/(2H)`$ intervals have joint records of length at most $`H/16`$.

### Common words and retained blocks

Fix one such binary description, its input interval $J$ and the set $E$ of all other positions consumed on the recorded tiles across indices. At each machine their chunks number at most $`V/Q+2V/Q=3V/Q`$ by the two discard thresholds. They are outside the whole chunks of $J$. Counting both ends of collisions inside $J$, the number of coordinates unique there and unused on $E$ is at least

```math
 H-d(H/Q)^2-3dH\sum_i V/Q^2
 \ge H\left(1-d/t-6d\sum_i j^{-5}\right)\ge3H/4.
```

Condition only on the seed coordinates in $E$. For any side value admitting fewer than $`2^{H/2}`$ strings on $J$ with this description, the chance of the description is at most $`2^{-H/4}`$ by the remaining independent bits. Average, then union over fewer than $`2^{1+H/16}`$ descriptions. This costs another $`2^{-\Omega(H)}`$ in original seed mass. Neither a cheap read nor the adaptive record occurrence has been conditioned on.

Conflict means sharing a consuming tile at any index. Including itself each interval excludes at most $`1+\sum_i K\le 1+2t\sum_i j^{-5}`$ choices. Greedily take $`m=\lceil32Z/H\rceil`$ compatible intervals since $`B/(tZ)\to\infty`$. For each chosen pattern take one witnessing donor seed for **all** machines that consume the interval. Its other consumed positions on the designated tiles match the reference side bits. No such tile supplies a second chosen interval. Unread changes lie beyond all relevant protected letters. This gives one common word for each product choice.

There are at least $`2^{mH/2}\ge2^{16Z}`$ words within $`mH\le33Z`$ positions. If any reference halted short of its target, it would accept all these words by replay, contrary to the YES catalogue. Thus every included index attains its target. Fix all ties in advance and choose the first genuine NO in a fixed order among the mixtures. For each exceptional seed vary the first $33Z$ suffix bits and choose the first NO there, also possible by counting. The resulting law need not be computable. Determinism forces these fragments on the actual NO. A machine with guesses could also offer an immediate rejecting branch.

A read or later move stop supplies at least $R$ moves on each execution. For the block rule discard all blocks on substituted tiles and both extreme tiles of the reference read span. Even counting one block per cell, the loss relative to $r$ is at most

```math
 (m+2)W/r = O(ZG j^{24}a^3/B)=o(1)
```

uniformly since $`G,a\le\sqrt n`$. At least $r$ complete blocks survive. Read extrema agree and unit motion visits the whole intervening span. Each tile holding a surviving block has its reference marker contents and its complete local transition history through the witness on both runs. Both endpoints of every incident edge are inside the tile. Choose one arrival difference and the first genuine later change in each block. The same physical sites and ordered old and new symbols work. Distinct blocks give distinct edited cells.

Charge only each block's left bounding edge. They are all distinct even for adjacent blocks, so each execution pays at least

```math
 ru\ge BH/(G j^{24}a^2)\ge Bt/(2G j^{24}).
```

Together with $R$ this proves the unconditional assertion. For each fixed machine $`R/B\to\infty`$. Under $`P^+\le AB`$ for fixed $A$, eventually the block rule applies with $`a\le 1+\lfloor A\rfloor`$. Thus $`P^-=P^+`$, $`r=\Omega(B)`$, $`b=O(1)`$ and $`u=\Omega(H)`$ with the permitted dependencies. Neither the law nor the exceptional event depends on selecting $A$. Edits can be part of the movement charge and should not be added to it.

## Audit of the pinned route

The following checks address the [parent's own construction](https://github.com/amcnamara/research-complexity/blob/d65c8685777ba022b76bdd6428acfd1d6456d38f/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-edits/edits.md#L47-L174) as used for those same two assertions. Write $`L_r`$ for its read-visit threshold to distinguish it from the circuit logarithm. It uses $`\beta=W/j^2`$, $`L_r=\lfloor H/(nj^3)\rfloor`$, $`u_0=\lceil32H/j^3\rceil`$, $`\ell=\lceil\log(2a)\rceil`$, $`s=\lfloor H/(j^4\ell)\rfloor`$, $`h=\lfloor H/(G j^4)\rfloor`$ and $`M=\lceil B/j^2\rceil`$.

**Which advances can be donated?** For a uniform shift, the forbidden starting residues for centrality have number at most $`2\beta+2`$ plus the head walk length from first to last advancing departure of that interval. These walks do not overlap in time. Hence a shift within four times the two mean bounds for failed length and read grid crossings exists using just the read. For its crossing count $X$ we have $`X\le4p/W`$. Beyond the full-portion exclusion, the lost advances are at most

```math
 2V+V(1+X)/L_r+2Vp/(\beta L_r).
```

The terms with $X$ and $p$ are $`O(B/j^6)`$ and $`O(B/j^4)`$. In each end band of an eligible tile failing the high-edge test there must be an edge low for both phases. Fewer than $`\beta/2`$ edges in total are expensive for reading and fewer than $`\lfloor\beta/2\rfloor`$ high for return. Cutting there preserves all central advances. The donor positions, even with many short cropped visits, remain a subset of positions in the original tile, so the same side-chunk estimate applies.

**Which marks survive?** Marking uses the original observed advance count. One step can newly mark at most one tile, since the counted edges are internal and only the source tile can be edited. On reaching total weight $M$ the removed marked weight is below $`M+V`$. These and the centrality losses sum to $`O(B\sum_i j^{-2})+o(B)`$. All remaining record prices are small **per input interval**. In particular $`nL_r\le H/j^3`$, $`ib/H\le4i/(j^4\sqrt n)`$, and $`W/s\le2j^8a\ell`$ eventually. Sending positions by subset rank and symbols for at most $s$ differences costs $`O(n+H(i+\log(2j)+\ell)/(j^4\ell))`$ bits. All these costs and the $`O(iu_0)`$ port cost are summable over the included list after division by $H$.

**Relocating the edited cells.** On an unmarked tile that passes the edge test, crop the low middle and use the raw exceptions already described. Every other exterior block has high incident edges. With $e$ distinct edited sites and $D$ marker differences there, the score is $`\min(e,\ell D)`$. If $`\ell D\le e`$, the difference positions and symbols cost $`O(1+G\ell D)`$ since $`\log(2b)=O(G\ell)`$. Otherwise send initial and final symbols of the $e$ sites in spatial order plus empty flags and passage tables for all $`e+1`$ gaps. This costs $`O(G(1+e))`$. Total regular exterior cost is $`O(G(W/b+h))=O(H/j^4)`$. A large jump in score can mark only the current tile.

I checked the [handoff](https://github.com/amcnamara/research-complexity/blob/d65c8685777ba022b76bdd6428acfd1d6456d38f/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-edits/edits.md#L180-L194) by following the edited cells by rank. Their ordered symbols agree at entry and each paired mutable step preserves that equality. The empty flags determine adjacency. A nonempty gap has only complete unchanged calls, so the exit side and state transfer despite changed offsets or duration. At a sparse handoff the replayed mutable symbols equal the reference final list, which equals the donor's own final list by the record. The donor gaps are unchanged. Thus the replay now has exactly the donor's final **physical** image, which the sparse snapshot equates to the reference. Merely having matching initial lists would leave this last implication unsupported.

The other donor pieces can switch back at their reference endpoints. Crossing counts and edits for a tile freeze at its first configuration with at most $s$ cut-relative differences, checked after every step, or at the global stop if earlier. Include a triggering write even on a stay or exit. When the trigger is elsewhere the interior has not changed since its last visit. A landing without an action makes no additional write. These arguments include an initial sparse image and a genuine terminal endpoint. No equality of elapsed times is used.

Consequently the catalogue contradiction applies with all marked tiles untouched. At least $`M/V`$ such tiles each give $`\lfloor\beta/2\rfloor`$ high edges, paying at least $`BH/j^{10}`$ moves in total on each run. Under a fixed linear cap there are $`\Omega(B/H)`$ marked tiles, each with $`h=\Theta(H)`$ or more score, and positive score per block is at most the bounded $b$. Taking one pair of witnesses per positive block proves the required result. This verdict excludes other read regimes, spacing and later timing questions.

## Evidence and limits

[Blocks.lean](Blocks.lean) checks the finite accounting on lists of post-marker steps, including holds.

* `jump` bounds a single increase by two from disjointness and the literal completion predicate.
* `paired` transfers a marker witness, the same changing transition and all incident crossing lists from agreement on a region containing the block and both neighbors.
* `movements` charges left bounding edges without counting holds or using a movement twice.

The printed axioms for `paired` are `propext` and `Quot.sound`. The other two also use `Classical.choice`. The formal statements take disjointness, local trace agreement or crossing bounds as indicated. Legality of the actual machine fragments, the code estimates, the source and the joint probability argument are hand proofs.

[blocks.py](blocks.py) enumerates 19,530 words through width six for a local marker scanner. It checks 66,104 complete calls on matched words, with 62,200 reflections, 22,436 duration changes and 14,158 changes of move count. Omitting reflections confuses a bounce with a loop. Two words with equal boundary tables give different exits from an interior start. A loop and a halt can both have no finite exit. In 4,096 synthetic adjacent-block histories, 1,296 achieve the two-block jump on a shared edge. There are 1,024 block instances with disjoint witness sets and 1,920 with stationary edits only. These are local controls, without MCSP labels.

[budget.py](budget.py) tests the actual $`G^2\le n`$ filter. The [parent's size diagnostic](https://github.com/amcnamara/research-complexity/blob/d65c8685777ba022b76bdd6428acfd1d6456d38f/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-edits/checks.md#reproduction) uses a relaxed filter to obtain nonempty samples. I instead choose $`\mu=1/D`$ and $`n=D E`$ with $D$ large enough that $`E=4096`$ hits an admission boundary exactly. Then $`S=2^E`$ fits, while terms divided by $B$ can use $`1/B\le 2^{-4E}`$ without materializing $B$. Across 20 lengths, 42 included indices and 294 loads, the record, projection, loss and both movement estimates passed. These samples with explicit allowances for coding constants are diagnostics only.

I reproduced the scoped parent checks including 106,496 gap substitutions, 3,312 handoffs with relocation, 16,640 geometry cases, 102,570 block lists and 666 sampled loads. The missing-final-symbol control gives a different final image as predicted. Both parent Lean files passed.

Run from the checkout with Lean 4.19.0.

```sh
set -eo pipefail
d=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-check-edits
pin=d65c8685777ba022b76bdd6428acfd1d6456d38f
parent=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-edits
python3 -B "$d/blocks.py"
python3 -B "$d/budget.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -j2 -t0 -DwarningAsError=true "../$d/Blocks.lean")
git show "$pin:$parent/replay.py" | python3 -B -
git show "$pin:$parent/verify.py" | python3 -B -c 'import sys; w={"__name__":"checks"}; exec(sys.stdin.read(),w); [w[f]() for f in ("geometry","counts","budgets")]'
for f in Gap Score; do
  git show "$pin:$parent/$f.lean" | (cd lean && "$HOME/.elan/bin/lean" --trust=0 -j2 -t0 -DwarningAsError=true --stdin)
done
node graph/github_math.cjs "$d/review.md"
node --test graph/test_markdown_math.cjs
```

### Prior work and consequence

[Carton and Dartois, section 2.2](https://arxiv.org/pdf/2103.15651#page=5) supply the four two-way entry and exit behaviors. Here a call must end without any change, even temporary. [Thistlethwaite's product lemma](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L119-L142) and [Khanukov's splicing and unconditional count](https://github.com/khanukov/mcsp-adaptive-splicing/blob/c98b0f6e4bee36ea14909ed381137e19aa0bcef6/paper.tex#L99-L125) are antecedents for the catalogue and projection arguments. The [earlier distinct-edit example](https://github.com/amcnamara/research-complexity/blob/d65c8685777ba022b76bdd6428acfd1d6456d38f/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-update-edits/packed.md) permits edits on fresh tape while reading. [PREFIX's gap method](https://github.com/amcnamara/research-complexity/blob/2314ea47bf190742ada296cf53fb3d2025854276/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-prefix/result.md#how-much-must-each-part-of-the-tape-explain) and the short-block calculation cited above are closer. Here the same physical changes occur after the input ends, near stored differences on both labels of one joint law. I found no implication of that statement from the external comparisons.

The program and historical searches used work-tape edits, gap tables, two-way automata, crossing sequences and splicing. Historical and DOI vectors were stale. The academic graph used S2AG CS v2 of 2026-11-10, arXiv 316 through 2026-12-25 and Crossref to arXiv links of July 2026. I sampled both citation directions for the [transducer preprint](https://arxiv.org/abs/2103.15651) and [CSL edition](https://doi.org/10.4230/LIPIcs.CSL.2015.160) and the [MCSP journal article](https://doi.org/10.1007/s00224-022-10113-9). The STACS DOI and Zenodo 25138444 and 25208675 lacked resolved S2AG IDs. Priority remains open. Even $BH$ gives exponent $`1+\mu/2+o(1)`$ in $N$, leaving the fixed gain at arbitrarily small thresholds in the [STACS 2021 Theorem 1 comparison](https://drops.dagstuhl.de/storage/00lipics/lipics-vol187-stacs2021/LIPIcs.STACS.2021.23/LIPIcs.STACS.2021.23.pdf#page=3) open.
