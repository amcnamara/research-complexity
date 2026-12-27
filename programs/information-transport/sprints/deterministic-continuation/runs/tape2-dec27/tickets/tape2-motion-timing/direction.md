# Many complete passages on one side of an actual edit

**MOTION · candidate for [update](../../../../../../OBLIGATIONS.md).** The [two controls](controls.md) rule out the requested two-sided statement. There is a positive alternative. The direction can be chosen **once for a whole collection on both verdicts**, after the common local histories are known. The argument gives repeated complete traversals of the blocks. This is stronger than a count of crossings accumulated separately on different edges.

## Quantifiers

Use the [field marginal, threshold, model and marker convention](https://github.com/amcnamara/research-complexity/blob/d65c8685777ba022b76bdd6428acfd1d6456d38f/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-edits/edits.md#exact-statement) of edits.md. Thus

```math
\begin{aligned}
N&=2^n,\quad B=N/2,\quad F=0^B,\quad S=\lfloor N^\mu\rfloor,\quad
Z=S\lceil\log_2 S\rceil,\quad 0\lt\mu\lt1/8,\\[0pt]
Q&=2^{\lfloor(\log_2 Z)/2\rfloor-8},\quad
t=\lfloor Q/\sqrt n\rfloor,\quad H=Q\lfloor Q/t\rfloor .
\end{aligned}
```

For fixed rational $\mu$ and all sufficiently large $n$, there is a single choice of a genuine NO $Fz$ within $33Z$ suffix positions of the planted YES $Fy$ on every seed, before specifying a particular machine. It may change the earlier choice of $z$. For every fixed exact deterministic full-domain decider in the [sprint model](../../../../SPRINT.md#target-and-failure-tests), except on original seed mass $`2^{-\Omega(H)}`$,

1. **Both runs** make $`\Omega(B\sqrt S)`$ unit work moves from the cut just after advancing off $F$. The real preparation from blank is charged separately without restriction.
2. If the YES read from this cut through the advance onto the permanent marker uses at most $AB$ work moves for fixed $A$, the NO read uses the same number. There are $`\Omega(B)`$ common disjoint blocks of bounded length in the read span. In each block choose a common marker difference relative to the actual tape at the cut and a common transition changing a work symbol in the block strictly after arrival. They need not be at the same site.
3. On a **single** side in time of all these chosen edits, either strictly before the respective edit or strictly after it, every block has $`\Omega(H)`$ separate complete passages on each run during the marker phase. A complete passage travels from one outside neighbor to the other, inside the block in between. In particular both incident edges of each edited site and all edges of its block, including the bounding edges, have $`\Omega(H)`$ crossings on this side. The edit step itself is excluded. The passages agree between the two runs as local histories, possibly at different times.

The direction and collection can depend on the index of the machine and the seed. Constants may depend on the fixed machine, exponent and read cap. A restoration or stationary symbol change counts. A same-symbol write does not. Each selected edit has its own departure site. If charging movements across blocks, take only internal edges, or disjoint departures from the selected sites. Never add the edit count to moves as an extra time charge. The guarantee has no conditioning of the exceptional probability on the read cap.

## A common time interval for all edges of a block

Keep the enumeration and scales in [edits.md, (1)–(2)](https://github.com/amcnamara/research-complexity/blob/d65c8685777ba022b76bdd6428acfd1d6456d38f/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-edits/edits.md#use-one-stopping-rule-for-all-the-local-charges). For clarity, a sufficiently large integer $C$ gives $`j=Ci`$, $`G=2^{2i+10}j`$ at index $i$. The normalized decider there has at most $`2^i`$ states and work letters each. Include all exact indices with $`1\le i\le n`$, $`j^{13}\le t`$ and $`G\le\sqrt n`$. The law uses semantic filtering for existence. Every fixed decider is eventually included.

Observe each YES read through $`R=\lfloor Bt/j^{12}\rfloor`$ moves or first marker arrival, with the move stop preferred on a tie. Let $`p=\min(P^+,R)`$, $`a=1+\lfloor p/B\rfloor`$, $`\ell=\lceil\log_2(2a)\rceil`$. Use

```math
\begin{aligned}
W&=j^4aH,\quad V=j^3W,\quad \beta=W/j^2,\quad L=\lfloor H/(nj^3)\rfloor,\\[0pt]
u&=\lceil32H/j^3\rceil,\quad s=\lfloor H/(j^4\ell)\rfloor,\quad
b=G j^8a,\quad h=\lfloor H/(G j^4)\rfloor,\quad M=\lceil B/j^2\rceil .
\end{aligned}
```

Use tiles of $W$ work sites. Each eligible tile independently freezes at the first configuration with at most $s$ differences from the common starting tape of the read. Test at marker arrival and after every transition, including stationary edits. Until then use the current observation, counting the step causing any freeze. Partition cells $`[1,W-1)`$ of the tile into consecutive full blocks of $b$ cells and a remainder, numbering cells from zero. Edge $e$ has right endpoint $e$.

Define
```math
m=\left\lfloor\frac{H}{j^4 b}\right\rfloor .
\qquad (1)
```

Call a block **complete** through the local observation if it has $m$ successive disjoint periods of marker transitions, each crossing **every** incident edge at least $b$ times. Use all $`b+1`$ edges. Take the earliest possible end of each period starting immediately after the previous one, from arrival. This greedy rule maximizes the number, since delaying a previous end cannot allow an earlier next end. The predicate is monotone. The bound $`b/H\le4/(j^4\sqrt n)`$ ensures $`m\to\infty`$ uniformly and $`mb\ge H/(2j^4)`$ eventually.

For each block $J$ use the score
```math
w_J=\begin{cases}
\min(e_J,\ell d_J)&\text{if complete},\\[0pt]
0&\text{otherwise},
\end{cases}
```
where $`d_J`$ counts differences at arrival and $`e_J`$ counts distinct sites actually edited after arrival through the local endpoint. This changes the block test in the parent. The separate tile test still uses at least $`\lfloor\beta/2\rfloor`$ internal edges with at least $u$ later crossings each.

**Timing consequence.** Any edit on such a complete block meets at most one of the disjoint periods. At least $`\lfloor m/2\rfloor`$ periods are wholly on one side of it. Each crosses both bounding edges and thus contains a complete passage, by taking the last exit from one outside neighbor before first reaching the opposite neighbor. There are also at least $`b\lfloor m/2\rfloor=\Omega_i(H)`$ crossings per incident edge on that side. At fixed load $`m=\Omega_i(H)`$ up to a cap-dependent factor. With growing $a$ the corresponding passage count is $`\Omega_i(H/a)`$.

The remaining question is whether we can force sufficiently many complete blocks. A long series of oscillations on each of many different edges in succession could have large total counts but very few complete periods.

## A short record when few passages are complete

The new local argument replaces only the low-score case of the parent. In this case the entire eligible tile comes from the donor during the read. At marker arrival the substituted tile therefore contains its donor's marker image. Other tiles have their own sources. A crossing can change only the departing site.

### Two boundaries with a small number of changes

For an incomplete block, cut its observed return at the ends of its greedy complete periods. Use also the last, possibly empty, remainder. There are at most $m$ pieces. In a completed period choose the edge crossed on the last step. Its count in this period is **exactly** $b$, by minimality and unit increments. In the remainder choose an edge with fewer than $b$ crossings. Thus the chosen boundary moves at most $`m-1`$ times and has at most $mb$ crossings in all during its periods of use. A switch in location is purely a choice of the record. It induces no work step. Charge the last real crossing to the old period, then switch. The head at a switch lies in this block or on one of its outside neighbors.

Take the first and last incomplete full blocks of the tile. If they are the same or adjacent, give their exact marker contents and use no middle. In these cases there are at most two incomplete blocks. With none, also use no middle. Otherwise use one moving boundary in each of these two disjoint, separated blocks. The current middle consists of the cells between the chosen edges, including the cell just to the right of the left edge and ending just to the left of the right edge. It always contains every block strictly between the two distinguished blocks.

Merge the two lists of switches in chronological order. At most $`2m-1`$ periods result. Splitting the other boundary's period at a switch adds no crossing. Total crossings in use are at most $`2mb`$. A switch occurs just after a crossing incident to its own distinguished block, so no two of these separated blocks can switch at once. If a switch is at the endpoint, one may retain an empty last period.

### Description

Record the two distinguished locations, the region types and the local endpoint convention in the header. Encode the following.

* For the distinguished blocks and a one-cell margin on the outside of each, give the exact marker symbols. For convenience give the entire marker symbols of immediately adjacent full blocks as well. Always give both tile end cells and the remainder. Give exact marker symbols in any full block containing the head at arrival or at the local observation end. Exact data on a permanent middle piece may simply be ignored. This takes $`O(n+ib)`$ bits.
* For each merged period give the two edge offsets within the distinguished blocks. At every switch give the index of the switching side, and the landing site relative to its block, state and **full contents of both distinguished blocks** immediately after the preceding step. Use $`O(ib+i+\log(2b))`$ bits per period, including delimiters. These are snapshots of fixed physical cells.
* Give all visits of the fixed middle for the duration of this period, in order, including ones split by the period ends. Entries and exits at ordinary boundary crossings have sides and states. Include whether the head begins or ends inside and any landing without a following action. Record start, end, halt and split flags. The marker phase is fixed. Each ordinary visit costs $`O(i)`$ bits, including a continuation bit. Initial and final interior positions for the whole description fit $`O(n)`$ additional bits. All intervening split positions are given by the switch data. No elapsed times or absolute remote head positions are sent.
* Use the parent's whole sparse image at a sparse handoff. On every remaining exterior full block use the parent's [cheaper marker or gap description](https://github.com/amcnamara/research-complexity/blob/d65c8685777ba022b76bdd6428acfd1d6456d38f/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-edits/edits.md#exterior-code-for-the-score-case). Each such block is complete. Its visits are complete as visits too, since head endpoints are set aside. No switch occurs inside any gap-coded block.

There are at most $`2mb+O(m)`$ listed middle visits by counting entries and initial fragments. A switch does not require an $n$-bit position per split. Within a distinguished block the relative position needs only $`O(\log(2b))`$ bits. The full new price, excluding the existing sparse image and regular exterior descriptions, is at most

```math
O(n+ib+imb)=O(n+iH/j^4).
\qquad (2)
```

On regular exterior block $J$ the marker option gives exact differences at cost $`O(1+d_J(i+\log(2b)))`$. The other option gives the initial and final symbols of edited cells by rank and all unchanged gap tables at cost $`O(G(1+e_J))`$. Since $`\log(2b)=O(G\ell)`$, the minimum over the two, summed on these blocks, costs $`O(G(W/b+\sum_J w_J))=O(H/j^4)`$ when the score test fails. Thus the cost stays small even if the exterior is large.

### Replay at a moving boundary

Use the reference chronology of calls to the middle, and within a period use the donor's own middle visits in order. At the start of the first period the middle has the donor's initial contents. The portions of the two distinguished blocks on the exterior have the exact reference symbols. Suppose these invariants hold after any earlier switches. Up to the next switch, a visit uses its own earlier updates, since entering a region does not write it. Each completed call rejoins at the same state and physical side. At a split in a middle visit the donor fragment ends at the recorded control and landing site. A crossing triggering a switch is included in full, even if it writes just as it leaves. At a split outside the middle the nearby exterior is exact and the step can run on the reference. This includes the case where the head has just landed outside the distinguished block.

Immediately before changing the two edge choices, the parts of the distinguished blocks inside the old middle are on the donor, and the parts outside are on the reference. Equality of both snapshots makes **each entire distinguished block** equal to both versions. The cells changing membership are contained in their union. Hence after the change the new middle is on the donor throughout, and its new exact exterior is on the reference. The head has the matched state and site even if ownership of the currently scanned cell changes without movement. This proves the induction without synchronizing visit durations or replaying the intervals between two visits on the donor's clock.

For the remaining exterior, the [ordered gap replay](https://github.com/amcnamara/research-complexity/blob/d65c8685777ba022b76bdd6428acfd1d6456d38f/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-edits/edits.md#complete-visits-to-a-block-with-relocated-edited-sites) matches a finite exit for each call to an unchanged gap. The corresponding edited symbols start alike and undergo the same steps in rank order. At a sparse handoff the extra final symbol list makes the mixed block equal to the actual donor block in donor coordinates. The sparse snapshot then restores the reference image. The current middle likewise has the donor's actual local endpoint image. Exact exterior pieces already agree. Resume the reference throughout the tile. A sparse end may interrupt a visit, including on a stationary change. Include its triggering step and match the endpoint control and location if inside. At a global end with no sparse handoff only the terminal or artificial stop needs matching.

Other tiles can switch or return control at their own stops. A switch requiring alignment of heads occurs inside its own tile, since the distinguished blocks have a one-cell margin. Visits in other tiles can have different durations. We require no correspondence of absolute times between different donors. The reconstructed run need not select these same switches or stop under the same observer. Its steps must be legal, and a true halt must be preserved.

## Fitting this into the same joint law

Here are the accounting and replay dependencies to ensure that the new descriptions still give a common choice of genuine NO. Use the [parent's reading geometry](https://github.com/amcnamara/research-complexity/blob/d65c8685777ba022b76bdd6428acfd1d6456d38f/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-edits/edits.md#reading-geometry-and-discarded-advances) unchanged.

* Split the input suffix into intervals of $H$ whole-chunk positions. Discard the remainder and the interval of each exposed unconsumed letter at a read stop. For each machine choose its own grid. Every surviving consumed interval has its advances in the central cells $`[\beta,W-\beta)`$ of a single eligible tile. No eligible tile contains a read extremum. Its total read advances $v$ satisfy $`H\le v\lt V`$, its read visits number at most $`\min(V/Q,L)`$, and it has fewer than $`\beta L/2`$ internal read crossings. These conditions precede any return test. The estimates still use $`V/H\le 2t/j^5`$, $`p/W\le B/(j^4H)`$ and $`nt\le2H`$. In particular the full-portion exceptional set from the read has mass $`2^{-\Omega(H)}`$.
* For a below-stop read, mark an eligible tile once its high-edge count reaches $`\lfloor\beta/2\rfloor`$ and its new score reaches $h$, both before or at its local endpoint. Stop globally at marked weight $M$ or earlier halt. A step can complete a period only for a block with an incident edge crossed on that step. Even at a shared block boundary only **one tile** is affected because the scored edges are internal. The same holds for a stationary edit. Discard all intervals using marked tiles. This costs at most $`M+V`$ original advances including overshoot, irrespective of jumps of the score. Together with the unchanged read losses this leaves at least $`B/(2H)`$ intervals common to the entire list, as in the parent.
* If a remaining tile fails the high-edge test, use the parent's two bandwidth restrictions. In each band of $\beta$ end edges some edge has fewer than $L$ read crossings and fewer than $u$ later crossings. Otherwise the edges reaching these thresholds, fewer than half a band each, cover that band. Donate between the chosen edges for both read and return through the tile's local endpoint. A below-stop tile failing only the score test uses the new moving-boundary record, with a whole-tile read. A read reaching $R$ merely uses the whole tile for the observed read.
* Always specify **all** read visits in that region, including visits without advances. Record cursors, held letters, states, sides, positions relative to the cut head, both work extrema, movement totals and endpoint flags. Include writes at departure and the exposed letter at a read stop. Charge $`O(n)`$ per visit and ordinary header, since $`p\le N^2`$. The marker phase has only the permanent marker. The first case uses at most $`1+2L`$ read and $`1+2u`$ return visits. The other cases use at most $L$ read visits. Give an exact sparse snapshot when needed by subset rank and at most $s$ symbols relative to the real cut tape. By (2) the overall cost per machine per input interval is at most
```math
O\left(n+nL+iu+\frac{iH}{j^4}+
 \frac{H(i+\log(2j)+\ell)}{j^4\ell}\right).
```
The sum with interval index is at most $`H/16`$ for sufficiently large $C$ then $n$, since $`n^2=o(H)`$ and the powers of $j$ are summable. This bound is per interval, including every switch for the entire tile.

For completeness, on this marginal the $`Q^2`$ independent fair field bits are read in chunks of $Q$ distinct coordinates with pairwise intersection at most $`d=\lceil4/\mu\rceil`$. All seed words $Fy$ are YES by the [parent source and gates](https://github.com/amcnamara/research-complexity/blob/00a6203de16fc16c67f955a248179fc6786e8963/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/joint.md#source-and-sizes) for either constants convention. Padding gives at most $`2^{8Z}`$ full YES words. For a fixed joint record, side positions are those other letters consumed in the chosen read regions. Their locations are fixed by the ports. Each machine's positions meet at most $`3V/Q`$ chunks, using the containing tile's read limits even for a cropped region. Thus at least
```math
H-d(H/Q)^2-\sum_i 3dHV_i/Q^2\ \ge\ 3H/4
```
target positions have unique bits absent on the sides. Fix only the seed values on the sides. If fewer than $`2^{H/2}`$ patterns occur with that record and those sides, the conditional probability of the record is at most $`2^{-H/4}`$. Average over the side values and union over all short records. This costs $`2^{-\Omega(H)}`$ original mass even with the adaptive observation. No independence of the chosen periods or machines is presumed.

Pick $`r=\lceil32Z/H\rceil`$ surviving intervals with no containing tile in common at any consuming index. Each choice excludes at most $`1+\sum_i V_i/H=O(1+t)`$ and $`B/(Zt)\to\infty`$. For each pattern use one witness supplying the joint record and reference side letters on every index. The matched ports make the read legal, even during held letters and on the final advance. A change to an unread interval is beyond the protected letter. After arrival use the replay above. Every index receives the identical word. The product yields at least $`2^{16Z}`$ distinct words within $`rH\le33Z`$. A below-stop reader halting short must have accepted all these mixtures, contrary to the catalogue. Thus each included reader reached its required fragment. Each is deterministic, so it must run that fragment on each mixture. With guesses one could also provide an immediate rejecting branch on every word.

Fix orders once and choose the first genuine NO from the product for each good seed. On exceptional seeds vary the first $33Z$ positions and take a NO by counting. All seeds keep their original weight. This law need not be computable. Each reference and each of its certified mixtures pay the move stop or, from at least $`M/V`$ marked tiles, at least $`(M/V)\lfloor\beta/2\rfloor u\ge BH/j^{10}`$ actual later internal moves. Thus the unconditional order is $`\Omega(B\sqrt S)`$ on each verdict, using $`t=\Theta_\mu(\sqrt S)`$. This gives no improved time exponent.

### Extracting one direction

Marked tiles are untouched on **all** the mixtures. Their symbols at arrival and their ordered departing steps agree, including the first sparse test through the witnessing fragment. A step elsewhere cannot change a tile's contents. The greedy periods use only internal crossings there, so an edit has exactly the same relative placement among its periods even if the two full runs take different times.

Each marked tile has at least $`h/b`$ positive-score blocks since $`w_J\le b`$. For fixed index and $`P^+\le AB`$ there are at least $`M/V=\Omega(B/H)`$ such tiles with $`h/b=\Omega(H)`$ blocks each. Select a marker difference and one edited site per positive block, then one actual edit there. Keep the majority direction from the timing consequence, with a fixed tie rule. This yields the stated common collection without ever counting an edit step toward its own earlier or later crossings.

More generally below $R$, the score gives at least $h$ distinct edited sites and $`h/\ell`$ pairs of differences and edits with no repetition on either side per marked tile, as in [the parent extraction](https://github.com/amcnamara/research-complexity/blob/d65c8685777ba022b76bdd6428acfd1d6456d38f/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-edits/edits.md#extracting-disjoint-charges). For each selection separately one can keep a majority direction. This gives $`\Omega_i(B/a)`$ distinct edits or $`\Omega_i(B/(a\ell))`$ matches within distance $`O_i(a)`$, with $`\Omega_i(H)`$ crossings per incident edge on the selected side. No assertion that these two majorities coincide is needed.

## Even the direction for a fixed decider may depend on the seed

Combine the [two controls](controls.md) in a single fixed exact machine. Use the second control's common prepared layout with a further guard of $k$ fixed sites to the left of the first data position. Blank space remains beyond it. The first letter in each new array is remembered in finite control, resetting this field at every new preparation. Reads on all nonzero suffixes have $P=4B$. At the marker, if this remembered letter is zero, take the early local transfer. All edits near marker differences have only $`o(H)`$ earlier crossings per edge.

If it is one, retire data sites right to left as in the first control. Pass over all nondatum tags without changes. The leftward carrier crosses the guard and deposits in the growing copy beyond it. Return to the first retired data tag, then search left for the next live one. A first-data tag terminates the transfer. No right incident edge is crossed again after a retirement. Thus later edits within distance less than $k$ of the marker differences have no qualifying future. The suffix and its length determine the initial zeros, so unrestricted exact decision can stay in the far left extension. The fallbacks outside the displayed family are unchanged.

The first suffix bit is a fair seed coordinate. The all-zero exception has mass at most $`2^{-H/2}`$. Each direction fixed solely from this machine and length therefore fails even on the YES alone on mass at least $`1/2-2^{-H/2}`$, irrespective of the coupling. The common direction obtained from the actual histories is essential.
