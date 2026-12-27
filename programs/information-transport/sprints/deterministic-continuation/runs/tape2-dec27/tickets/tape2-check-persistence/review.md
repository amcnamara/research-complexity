# Can the tape clear out and refill before the expensive work?

**Confirmed for the joint assertion.** This CHECK covers [persistence.md](https://github.com/amcnamara/research-complexity/blob/88b02dc751164c35f1865fda3d3afd40f1f328b7/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-density/persistence.md#L1-L62) and its [density.md dependencies](https://github.com/amcnamara/research-complexity/blob/88b02dc751164c35f1865fda3d3afd40f1f328b7/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-density/density.md) at `88b02dc751164c35f1865fda3d3afd40f1f328b7`, with $`t=\lfloor Q/\sqrt n\rfloor`$. It addresses [update](../../../../../../OBLIGATIONS.md).

For each length one law, chosen before the individual machine, retains the $`Q^2`$ independent uniform seed bits and assigns a genuine YES and a genuine NO at Hamming distance at most $33Z$ to every seed. Outside original seed mass $`2^{-\Omega_\mu(H)}`$, both executions of each fixed exact deterministic machine eventually cost $`\Omega_{\mathcal M,\mu}(B\sqrt S)`$ moves from the cut. On that event, for each fixed $`A\gt0`$ and sufficiently large $n$, a YES read of at most $AB$ moves gives all of the following.

* The read costs and read spans agree. There are $`\Omega(B/H)`$ common disjoint intervals of $`\Theta(H)`$ cells fully inside that span. Each contains $`\Omega(H)`$ selected sites with identical symbols at marker arrival on the two executions, different from the actual cut symbols. The selected sites total $`\Omega(B)`$.
* Each incident edge at each selected site has $`\Omega(H)`$ strictly post-marker crossings on both executions. Local departure lists through the witnesses agree in order, direction and states.
* On each execution every selected interval has more than $`\delta H`$ differences at every configuration from arrival through $`\lfloor\lambda BH\rfloor`$ further moves, including pauses. Every selected site there still has $`\Omega(H)`$ departures **after** this budget and **strictly before** the first drop to at most $`\delta H`$, or through halt if no drop occurs. Constants here depend only on the fixed machine, cap and exponent.

**Exposure and test.** This session previously checked last-bit retention, intervals, choices, joint motion, shared negatives, the read tradeoff, guards, reader families and [ordinary density](https://github.com/amcnamara/research-complexity/blob/a0259ba59ffe8203729249173c44ef17bbaebc62/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-check-density/review.md). I knew the field projection, clipped accounting, cropped visits, repeated-chunk density and matching-stop issues. I had seen the label “first-sparse” as excluded from the earlier assignment. I [froze the new test and exposure](../../results/tape2-check-persistence.json) before looking up this proof. I tried a temporary erasure followed by restoration, a clearing on the very last paid move, and different delays on the two tapes. Ordinary density by itself allows the work to occur after a refill. The proof below charges departures only up to the first dip, then selects sites by the two actual early counts independently. It uses a different split by read load and a whole-tile handoff image.

## One experiment for all the claims

Use the [assigned source and costs](https://github.com/amcnamara/research-complexity/blob/88b02dc751164c35f1865fda3d3afd40f1f328b7/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-density/density.md#L7-L32). Logs are binary, $`0\lt\mu\lt1/8`$ is fixed rational, $`N=2^n`$, $`B=N/2`$, $`S=\lfloor N^\mu\rfloor`$, $`L=\lceil\log S\rceil`$, $`Z=SL`$, $`Q=2^{\lfloor(\log Z)/2\rfloor-8}`$ and $`H=Q\lfloor Q/t\rfloor`$. The floors give

```math
 2^{16}Q^2\le Z\lt 2^{18}Q^2,\quad
 Q^2/2\le tH\le Q^2,\quad nt^2\le Q^2,\quad nt\le2H .
```

Thus $`t=\Theta_\mu(\sqrt S)`$, $`H=\Theta_\mu(n\sqrt S)`$, $`Q/H=O(1/\sqrt n)`$ and $`Zt^2\mathrm{poly}(n)=o(B)`$.

The [field and catalogue bounds](https://github.com/amcnamara/research-complexity/blob/00a6203de16fc16c67f955a248179fc6786e8963/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/joint.md#source-and-sizes) enter twice. In increasing binary address order, the low address bits run through $Q$ arguments. Each high suffix address gives distinct padded coefficients, eventually of degree at most $`d=\lceil4/\mu\rceil`$ since $`\log Q\sim\mu n/2`$. A chunk uses $Q$ distinct fair seed bits $`U_{x,p(x)}`$, and two chunks share at most $d$ by the root bound. With binary AND and OR and unary NOT, a fixed polynomial basis permits binary convolution, reduction and Horner evaluation in $`O_\mu(n^2)`$ gates. For the lookup divide the $`Q^2`$ entries into rows of length $l$, the largest power of two at most $`L/2`$. Share prefix indicator trees for row and column, precompute all column subset ORs by adding one member at a time, mask by the row indicators and combine. The cost is at most

```math
 4Q^2/l + 2l + 2^l + O(L) \le S/4096+o(S).
```

One high-bit AND gives the zero half $`F=0^B`$. The budget allows unit or free constants, which also give the same catalogue by constant propagation and direct constant outputs for large $S$. With free inputs, fanout and output choice, padding a gate list with unused gates gives at most $`b(3b^2)^S\le2^{8Z}`$ YES tables for $`b=n+S+2`$.

Enumerate normalized descriptions padded so index $i$ has at most $`2^i`$ states and as many work letters. At each length take every exact full-domain decider with $`1\le i\le n`$, $`j=Ci`$, $`j^{13}\le t`$. The integer $C$ is large depending only on $`\mu`$ and coding conventions. This selection is semantic. Every fixed decider appears eventually.

Charge the true preparation on the single two-way work tape from blank through advancing off $F$. The tape may already be nonblank. The cut is before inspecting the first suffix letter, so the configuration is common. A step reads at the two heads, writes only at the current work cell and moves each head by at most one, with forward-only input and permanent marker. There is no clock, position signal, reset, advice, feedback or length signal. Drain a single early verdict with no edits or work moves. Count unit work moves on holds too.

### Independent observer

On each reference YES and each included machine follow the read to arrival or $`R=\lfloor Bt/j^{12}\rfloor`$ moves, with the move stop winning ties. Let $`p=\min(P^+,R)`$. Set

```math
\begin{aligned}
 a&=1+\lfloor p/B\rfloor,\quad W=j^4 a H,\quad V=j^3W,\quad M=V/H,\\[0pt]
 a&\le 2t/j^{12},\quad M\le2t/j^5,\quad V\le2Q^2/j^5,\quad p/W\le B/(j^4H).
\end{aligned}
```

At $`p=R`$ observe no more. For $`p\lt R`$ and $`a^2\gt n`$ observe at most $R$ further moves or halt. In these two cases use width $W$ with a shift giving at most $`2p/W`$ read boundary crossings and, when applicable, at most $`2R/W`$ later boundary crossings. Add counts divided by their mean bounds and average over shifts, omitting zero bounds. Each edge occurs at exactly one shift. These endpoints are independent of the grid.

For $`p\lt R`$ and $`a^2\le n`$ choose a shift with at most $`2p/W`$ boundary crossings using the read alone. Here use

```math
 r=\left\lceil B/(j^{14}a^2)\right\rceil,\quad
 u=\lceil H/j^4\rceil,\quad s=\left\lfloor H/(j^4a)\right\rfloor .
```

For each tile freeze crossings through the first configuration with at most $s$ differences from the cut tape, beginning at arrival. Inspect every transition, including stationary writes. An initially sparse tile freezes immediately. Count a site as paid if changed at arrival and both incident edges are internal to its tile and have at least $u$ post-marker crossings by this rule. Stop globally at $2r$ paid sites or halt. The count is monotone with overshoot at most one. The **local endpoint** is the earlier of the tile's first hit and the global endpoint. There is no time or range bound in this case. This branch covers every fixed linear read cap eventually.

## Can one splice past a tile's first dip?

Give each tile with observed advances a record of **all** its read visits, including those consisting entirely of holds. Include the machine, grid, tile, phase, endpoints, $p$, counts, start and verdict flags. Give both ports of each visit with input cursor and held letter, positions, states, sides, move count and extrema. The departure tile owns a transition. Split at arrival even without a tile crossing, and flag zero-action landings. A read stop protects the newly exposed letter, if any. These headers and visits cost $`O(n)`$ bits each because $`p\le N^2`$ and positions are relative to the cut head. For a later observation capped at $R$ also give these tiles' full later lists with move counts, at $`O(n)`$ per visit.

In the site branch, examine **internal** edges through the local endpoint. Keep as interior the cells between the extreme edges with fewer than $u$ crossings. With fewer than two low edges use the empty interior. Encode the following.

1. Send the marker differences on the exterior. Apart from the two tile ends and at most two cells just outside the extreme low edges, every exterior change is paid. Indeed an exterior cell incident to a low internal edge can only be next to an extreme one. This includes the single-low-edge case. Use header fields for these four possible exceptions.
2. Send interior visits through the local endpoint. The two low boundaries give at most $`1+2u`$ visits. With only the permanent marker, states, sides and flags cost $`O(i)`$ per visit. Interior limits, count, initial or final control and offsets inside, and whether this is a sparse handoff, a global end or a halt fit $`O(n)`$ bits. Never send an unlimited exterior head coordinate or duration.
3. At a first hit send the **whole** tile image there as differences from the cut tape. If a hit and global end coincide the fragment can simply end.

For an explicit code split cells into groups, send an occupancy bit per group, then a count for each occupied group and offsets and new symbols for the listed cells. Use groups of $`j^{14}a^3`$ for the nonexceptional exterior. The tiles occupy at most $`p+1+2W=O(aB)`$ cells and there are at most $`1+2p/W`$ tiles. This uses $`O(1+p/W+r)`$ flags and $`O(r(i+\log(2j)+\log a))`$ other bits over the machine. For each handoff image use groups of $`j^8a^2`$. There are at most $`s+1`$ groups and $s$ differences, so its price is $`O(n+s(i+\log(2j)+\log a))`$. The decoder knows the true cut tape. Even scattered changes on a prewritten layout fit.

### Execute the replacements

Use a donor with matching records for each substituted tile, in the order of visits on the reference. At a read entry, all earlier local writes are those of that tile's own donor, beginning from the common cut tape. The ports give the correct state and position. The consuming cursors specify the replacement strings. Across a chain of pauses the held letter equals the one at the eventual consumption or at the protected endpoint. Thus every read step is legal, preserving move count and extrema. Changes beyond a stopped read's current letter are immaterial. For the capped return use each substituted tile's whole later visits on its own marker contents. The post-marker move count is then exact too.

For the first-hit rule I checked a finer partition. Color a reference step by a substituted interior if based there through its local endpoint. A stationary write counts as based at the scanned cell. Leave all other steps uncolored. Subdivide at every reference handoff, including one between uncolored steps. Replace each maximal colored block with the corresponding donor block. The record supplies its entry and exit controls and locations, even at a split inside a visit. The inductive invariant on every block boundary is that all cells outside active interiors have their reference contents, and each active interior has its own donor contents after its completed blocks. Marker exterior data start this invariant. The one-cell write rule preserves the invariant. Two distinct interiors are separated by their tile ends.

* A hit while inside includes the triggering step, stationary or moving. The sparse image restores equality at that split. If the step exits, it still writes in the interior.
* A hit from outside has made no intervening change in the interior since the last departure there. At the reference split its current donor contents therefore equal the interior part of the transmitted image, also when there were no visits. A crossing landing inside writes only at its source. Give that landing a flag even when the colored block has length zero.
* For an initial hit the sparse image is the marker image. At a global end no later agreement on an active interior is needed. All genuine verdicts in observed fragments are preserved.

This induction aligns by visits. It does not require the hybrid to satisfy an observer trigger at the same elapsed time or in the same order. In particular an untouched tile has the same complete local transition list through the transferred endpoint, including all stationary steps based there. Its first dip depends only on that list and the initial tile contents.

## Paying for a single choice of negatives

I checked the [joint exchange](https://github.com/amcnamara/research-complexity/blob/88b02dc751164c35f1865fda3d3afd40f1f328b7/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-density/density.md#surviving-intervals) with these new records. All parameter sums below use each index's own load.

**Discarding overloaded tiles.** Set aside tiles with at least $V$ observed advances or more than $`V/Q`$ read visits. For the former, split local read histories after every $V$ advances. For a full portion with at most $`V/(16Q)`$ visits, record the read ports including any internal joins and both whole-tile cut images. The width, portion index and all metadata fit in

```math
 2iW + O(n+nV/Q)\le V/16
```

by $`i/j^3\le C^{-3}`$, $`V\ge H`$ and $`n/Q=o(1)`$. The consumed positions are fixed. Losing two partial chunks per visit leaves at least $`7V/8`$ whole-chunk positions and hence at least $`7V/8-d(V/Q)^2/2\ge3V/4`$ distinct coordinates.

A fixed record admitting fewer than $`2^{V/2}`$ patterns occurs with probability at most $`2^{-V/4}`$. Sum over fewer than $`2^{1+V/16}`$ records and all integers $`V\ge H`$. This loses $`2^{-\Omega(H)}`$ mass even with adaptive widths. Otherwise, within one machine the strings for all such short full portions can be varied independently. The two snapshots restore the tape at joins. The unchanged endpoint configuration including the exposed letter permits the original accepting continuation even at a truncated read. Disjoint consumed positions and the YES catalogue limit these portions to $16Z$ advances in total.

There are $`O(1+p/W+B/V)`$ read visits after splitting. Other full portions charge at most $16Q$ advances per visit on average. Remainders at most double the full-portion cost, and other discarded tiles cost at most $Q$ advances per visit on average. The total across all machines is

```math
 O\left(\sum_i[Z+Q(1+p/W+B/V)]\right)=O(nZ+nQ+BQ/H)=o(B)
```

using $`\sum_i j^{-b}\le2/C^b`$ for $`b\ge2`$.

**Short joint records.** Divide the suffix into aligned intervals of $H$ whole-chunk positions. Drop the remainder and intervals containing a read stop's unconsumed exposed letter. Each remaining interval is fully consumed or wholly unread at each machine. Drop intervals whose consuming advances use multiple tiles in any machine. Each split requires its own boundary crossing between advances. Now dropping intervals on discarded tiles charges their full length in discarded advances. Total loss is at most $`(n+1)H+2B\sum_i j^{-4}+o(B)\lt B/4`$.

For each remaining input interval give its index and at each machine an unread flag or its entire consuming tile record. A tile occurs at most $M$ times. Per-interval headers and repeated unit costs sum to $`O(n^2 B/H+t\,\mathrm{poly}(n))=o(B)`$. Write $`J_i=i+\log(2j)+\log a`$. The other costs per index are bounded up to absolute factors by

```math
\begin{aligned}
 M n R/W &= j^3nR/H \le 2B/j^9,\\[0pt]
 M r J_i &\le 2B J_i/(j^7a),\\[0pt]
 (B/H)\big(i(1+2u)+s J_i\big)
 & = O\big(iB/j^4 + B J_i/(j^4a)\big).
\end{aligned}
```

These lines cover read and capped return visits, repeated exterior data, then local lists and images **once per input interval** in the site case. The last two lines are used only in that case. Since $`(\log a)/a`$ is bounded, the total is below $`B/128`$ by taking $C$ large then $n$ large. At least $`B/(2H)`$ intervals have descriptions of length at most $`H/16`$.

**One good event.** Fix one short binary description and its interval $J$. Let $E$ be the union of all other positions consumed on its named tiles. Each machine contributes positions in at most $`V/Q+2V/Q=3V/Q`$ chunks by the two discard thresholds. These chunks are outside the whole chunks of $J$. Counting both ends of internal collisions, the number of coordinates unique on $J$ and unused on $E$ is at least

```math
 H-d(H/Q)^2-3dH\sum_i V/Q^2
 \ge H\left(1-d/t-6d\sum_i j^{-5}\right)\ge3H/4.
```

Condition only on seed coordinates in $E$. For a side value admitting fewer than $`2^{H/2}`$ patterns on $J$ with this description, the probability that the description occurs is at most $`2^{-H/4}`$. Average and union over fewer than $`2^{1+H/16}`$ descriptions. This costs another $`2^{-\Omega(H)}`$ of the original measure. Conditioning on occurrence, the chosen shift or the cheap read would not justify the independent-bit calculation.

Two intervals conflict if any machine consumes both on one tile. Each excludes at most $`1+\sum_i M\le1+2t\sum_i j^{-5}`$ choices including itself. Since $`B/(tZ)\to\infty`$, greedily take $`m=\lceil32Z/H\rceil`$ compatible intervals. For each pattern use **one donor seed** across the machines consuming its interval. The side data preserve all other letters on each such tile. No substituted tile supplies another selected interval. Unread substitutions occur past protected letters. The machines see the same word.

There are at least $`2^{mH/2}\ge2^{16Z}`$ distinct words on $`mH\le33Z`$ mutable positions. If even one reference halted short of its target, replay would accept them all on that machine, violating the catalogue. Thus every included machine meets its chosen target. Resolve all choices by fixed orders and choose the first genuine NO among these mixtures. On exceptional seeds vary the first $33Z$ suffix bits and take the first NO, again possible by counting. This preserves every seed and selects one law per length. It does not require the negatives in any earlier experiment to work. Determinism makes the reproduced prefixes compulsory on the actual NO. A rejecting guessed branch could instead terminate immediately.

## Two clocks, one collection

If the read or later move cap was reached, both runs pay at least $R$ moves. In the site branch discard substituted tiles and one cell outside each end. The lost fraction relative to $r$ is bounded by

```math
 m(W+2)/r=O(Zj^{18}a^3/B)=o(1)
```

because $`a^2\le n`$ and $`i\le n`$. Keep $r$ of the paid sites. Their tiles have equal marker contents across the runs and unchanged local histories through the witnessing endpoint. Both incident edges are internal, so both crossing lists agree, including direction and states. At each site entrances exceed departures by at most one. Therefore at least $2u$ incident crossings give at least $u$ unit departures. Each move has just one source. The resulting lower bound is

```math
 ru\ge BH/(j^{18}a^2)\ge Bt/(2j^{18})
```

on **each** run, proving the unconditional bound together with the cap cases.

A first dip may be caused by the last departure. Use only the first $`q=u-1`$ departures at each retained site. They occur strictly before any first dip to at most $s$. This remains true if the dip occurs later than the observed fragment or never occurs. In particular a temporary dip on a stationary write cannot be undone for this accounting.

Fix a machine and $`A\gt0`$, and set $`A_*=1+\lfloor A\rfloor`$. Eventually $`R\gt AB`$. When $`P^+\le AB`$, the whole read is reproduced, $`P^-=P^+`$, $`a\le A_*`$, and we are in the site case. The following constants work for this independent construction.

```math
 \lambda=\frac{1}{32 j^{18} A_*^2},\qquad
 \delta=\frac{1}{4 j^4 A_*},\qquad
 k=\lfloor\lambda BH\rfloor .
```

Indeed $`q\ge H/(2j^4)`$, $`s\ge H/(2j^4 A_*)\ge\delta H`$, $`r\ge B/(j^{14}A_*^2)`$ and $`8k\le rq`$. For each site $x$ let $`b_x^+,b_x^-`$ count departures among the first $k$ moves on the **respective** runs. Discard sites with $`2(b_x^++b_x^-)\ge q`$. There are at most $`4k/q\le r/2`$ such sites. Each survivor has more than $`q/2`$ departures still due on each run strictly before its tile first hits the threshold. Its tile has therefore stayed above $s$ at **all** configurations through move $k$, even through stationary steps before move $`k+1`$. The first drop to at most $`\delta H`$ cannot be earlier than the first drop to at most $s$. This proves the required strict version without using a common global order of the departures.

There are $`T\le(P^++1)/W+2=O(B/H)`$ tiles meeting the common read span. Use threshold $`g=\lfloor r/(4T)\rfloor=\Omega(H)`$. Tiles with fewer survivors account for at most $`Tg\le r/4`$ sites. Remove both extreme tiles so that every remaining interval lies wholly in the span. Each tile holds at most $`W=\Theta(H)`$ sites and eventually $`16W\le r`$. Thus at least $`r/(8W)=\Omega(B/H)`$ tiles remain. Designate exactly the surviving sites in these tiles for **all** the site conclusions.

## Separate audit of the pinned observer

I also tested the actual [ordered choice of endpoints](https://github.com/amcnamara/research-complexity/blob/88b02dc751164c35f1865fda3d3afd40f1f328b7/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-density/persistence.md#L7-L40) in place of the independent read split.

* The provisional stop uses ordinary clipped crossings of internal read-span edges, reaching $2D$ or halt with $`D=\lfloor BH/j^{10}\rfloor`$. It is grid independent. Average against that count and the read to fix the shift, then freeze sites separately on that grid. If the clipped target is last or missed at halt, its endpoint equals the provisional one, even in a tie. If the site target is last or missed, its count is at most $`2r_0+1`$ and no later boundary average is needed. This handles a deficient halt when both targets are missed, choosing either missed target.
* Here $`\ell=\lceil\log(2a)\rceil`$, $`r_0=\lceil B/(j^{14}a\ell)\rceil`$, $`s_0=\lfloor H/(j^4\ell)\rfloor`$ with the same $`W,V,u`$. In the site record, transmitting only the interior image suffices since exterior steps are reference steps throughout. The four exceptions and two-low-edge visit bound above apply. The product of the exterior subset counts is bounded by the subset count on the union at the total size. The repeated cost is $`O(B(i+\log(2j)+\ell)/(j^7\ell))`$. Since $`W/s_0\le2j^8a\ell`$ eventually, one image needs at most $`O(n+H(i+\log(2j)+\ell)/(j^4\ell))`$ bits. Direct pricing over $`B/H`$ intervals gives a summable cost, including the interior lists.
* In a clipped record, snapshots pay for the two extreme tiles and every other consuming tile incident to a boundary hit at least $W$ times. Each such boundary pays $W$ in the clipped sum and touches at most two tiles. Remaining entries use low boundaries or starts. The additional total before repetition is $`O(iW+i(1+p/W)+iD/W)`$ by the shifted sum bound. Here $`MiD/W\le iB/j^7`$ and $`MiW=iV`$ is negligible. Unchanged tiles retain their local histories under either replay. In particular there is no requirement that substituted tiles become sparse at the original time.
* After exchange, relative losses for the site and clipped charges are respectively $`O(Zj^{18}a^2\ell/B)`$ and $`O(Zj^{18}a^2/B)`$. Both vanish uniformly. Count at most $W$ selected crossings per spoiled edge. Thus both payments survive on the same choices, even though only one controlled description length. They may overlap. The clipped payment alone gives $`D\ge R`$. Under a fixed cap $`r_0=\Omega(B)`$ and $`s_0=\Omega(H)`$, so the two-clock argument applies with these values and smaller fixed constants if needed. The parent's quarter-budget proof also works since all untouched steps occur in the reference order after projecting away substituted work.

This reasoning checks the joint statement at this pin only. It gives neither persistence at arbitrary read loads nor a claim that individual differences keep their locations. There is no demand for agreement after the witnessing lists end.

## Verification and limitations

[FirstHit.lean](FirstHit.lean) models a tile by its full state, a deterministic local update and a difference count. A global transition projects to a local step or disappears. Keep stationary local writes in this projection.

* `lose_one` proves the loss from removing the triggering step. `extend` gives monotonicity under arbitrary continuation. `still_due` takes a retained local prefix, inclusive credit and a low early departure count. It proves density at that configuration and a strict residual count before any first dip, even with more remote steps or later restoration.
* `two_clocks` proves the paired discard estimate and `populated` proves the packing bound with two whole edge tiles removed. The inputs include the per-run charge bounds and the occupancy sums. The printed axioms are `propext` alone for `extend`, `propext` and `Quot.sound` for `lose_one`, `still_due` and `populated`, and these plus `Classical.choice` for `two_clocks`.

[replay.py](replay.py) uses a finite tagged layout with a nonblank baseline, a copying read and actual local scans. It constructs the predicted trajectory by substituting visit blocks, then compares every transition to a fresh execution. The 768 matches include 336 adjacent variable substitutions and 672 mixtures outside the small seed family. The total move count changes in 636 cases and first-hit times change in 744. The tests include an initial hit, a landing without another interior action, an outside write, an interior exit, a stationary split and a split on an internal move.

| Adverse test | Result |
|---|---|
| Sample only after moves | 96 erased and restored states go unseen |
| Demand the last counted departure strictly before clearing | 72 equalities at the clearing step |
| Match ports but omit the handoff image | All 24 controls diverge after the split |

I reproduced the [pinned supporting diagnostics](https://github.com/amcnamara/research-complexity/blob/88b02dc751164c35f1865fda3d3afd40f1f328b7/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-density/checks.md#reproduction), including 3,072 finite observations, 18 ties and four failures of the cheapest read shift alone. Both parent Lean files passed with `propext` and `Quot.sound`. These tests and partial formalizations do not establish the MCSP theorem on their own. Actual machine replay, the trace hypotheses, source and circuit bounds, global counting and asymptotics are hand proofs.

Run from the checkout with Lean 4.19.0.

```sh
set -eo pipefail
d=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-check-persistence
pin=88b02dc751164c35f1865fda3d3afd40f1f328b7
parent=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-density
python3 -B "$d/replay.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -j2 -t0 -DwarningAsError=true "../$d/FirstHit.lean")
git show "$pin:$parent/verify.py" | python3 -B -
for f in Adaptive Density; do
  git show "$pin:$parent/$f.lean" | (cd lean && "$HOME/.elan/bin/lean" --trust=0 -j2 -t0 -DwarningAsError=true --stdin)
done
node graph/github_math.cjs "$d/review.md"
node --test graph/test_markdown_math.cjs
```

### External comparison

[Thistlethwaite's multi-window product lemma](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L119-L142) supplies the catalogue comparison for simultaneous windows. [Khanukov's splicing and counting argument](https://github.com/khanukov/mcsp-adaptive-splicing/blob/c98b0f6e4bee36ea14909ed381137e19aa0bcef6/paper.tex#L99-L125) handles stalls and charges adaptive records on the original sample. [Tadaki, Yamakami and Lin, page 6](https://arxiv.org/pdf/cs/0310046#page=6) discuss crossing sequences for a different tape model. Here the key additional requirement is to resume a local computation after its first sparse image while guaranteeing persistent intervals on both actual decisions. I found no deduction of this joint assertion from those comparisons. Even $BH$ has exponent $`1+\mu/2+o(1)`$ in $N$. This leaves the fixed gain needed at arbitrarily small thresholds in the [STACS 2021 Theorem 1 comparison](https://drops.dagstuhl.de/storage/00lipics/lipics-vol187-stacs2021/LIPIcs.STACS.2021.23/LIPIcs.STACS.2021.23.pdf#page=3) open.

I searched the program, historical and public indexes for work tape, splicing, crossing sequences and persistence. Historical vectors were stale. The academic graph used S2AG CS v2 of 2026-11-10, arXiv 316 with changes through 2026-12-25 and Crossref to arXiv links of July 2026. I sampled references and citations under the [MCSP journal DOI](https://doi.org/10.1007/s00224-022-10113-9) and the one-tape [preprint](https://arxiv.org/abs/cs/0310046) and [journal DOI](https://doi.org/10.1016/j.tcs.2009.08.031). Separate S2AG records for the STACS DOI and Zenodo 25138444 and 25208675 were unresolved. One broad crossing-sequence search exceeded the local temporary-space budget. I used narrower title and identifier queries and the primary texts. Priority remains open.
