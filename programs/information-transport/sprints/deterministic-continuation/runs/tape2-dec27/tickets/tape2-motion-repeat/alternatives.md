# The same prefix with expensive rejecting completions

**MOTION · extension of [the repeated-block bound](https://github.com/amcnamara/research-complexity/blob/6860c84bc69740525c465d37d129d5910360952e/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-repeat/repeat.md).** Matching and rejecting continuations can be forced to pay on the **same edges** of the old span. A further test charges departures from actual nonblank sites of the prepared tape. The rejecting inputs in these statements can depend on the machine. The [prescribed-column controls](controls.md) explain the importance of that order.

Use the identical row distribution, notation, one-head machine from blank and two cuts in [repeat.md](repeat.md#the-family-and-cuts). No feedback, one deterministic final verdict, no supplied length, arbitrarily expensive preliminary work permitted. Fix the machine after the law. Except for $`2^{-\Omega_M(m)}`$ of the uniform rows, the following claims hold for sufficiently large $n$. Take the tests separately. The sets of witnesses need not coincide between tests.

**Record correction.** The first version at `943cdc171` used an absolute entry position at II. The present version matches earlier advances in the complementary region, at the same bit cost. See [the counterexample and stronger result](anchor.md#one-progress-count-suffices).

## Common edge counts

From either cut the matching YES and at least $`2^{\Omega(m)}`$ different NO completions have a **common** list of at least

```math
\Omega_M(m\min(R,m))
```

crossings internal to the old span $V$. A list consists of an edge and an ordinal on that edge for each charged move, without repeated pairs. At cut II the list uses no edge more than $m$ times. At cut I the counts need not be clipped. One list works on all the indicated runs from the same entire configuration. The order between different edges may vary. No distance upper bound between different inputs is needed here.

### Stop when the budget is reached

Choose $`w=\lfloor\alpha m\rfloor`$ and $`u_0=\lfloor\eta m\rfloor`$ as in the [two-boundary test](repeat.md#two-boundaries-inside-the-old-span), with the small constant adjustments below. Observe the accepting path after the cut. At I count all internal old moves. At II count only the first $`u_0`$ per internal old edge. Stop on reaching

```math
T=\left\lfloor\lambda w\min(R,u_0)\right\rfloor
```

for a small fixed $`0\lt\lambda\lt1/8`$. The proof of (1) in repeat.md ensures this stop on the good paths, including at II with this clip. Indeed a high band supplies $`wu_0`$, and the first $`\min(R,u_0)`$ slab segments in the other case supply at least $w$ distinct edges apiece. This is an observation of the machine, with no stop signal. Include a zero-step terminal record at the landing site.

If fewer than $`R/2`$ active slabs of the last half have been completely consumed, the final $m$ bits are uninspected for large lengths. There are $R$ ordered active slabs and the last ends with these bits. Replace them arbitrarily, keeping all other bits fixed. Every change gives a NO by dependence on $D$, preserving the whole observed path.

Otherwise, against just the observed counts, choose the two low boundaries as in repeat.md. No entire band can be high, since that alone would exceed $T$. Among the first $`\min(\lfloor R/2\rfloor,u_0)`$ completed slabs of the last half, some slab is processed entirely in the exterior. Otherwise each of those disjoint segments supplies at least $w$ different old edges by the payload width test. This exceeds $T$ even with clipping.

### Match the budget without sending every move

Record the exterior visits through the observation endpoint, including the total progress of the input, the final exposed letter, and the total number of exterior advances. A crossing at the last move can yield an empty visit on its destination side. Include the endpoint region. No absolute remote endpoint in an unbounded exterior is needed.

At I use [the center counts and witnesses](repeat.md#cut-i-on-a-uniform-machine), which cost $`O_M(n+k\log(m+2))`$ bits beyond the basic record. Only the completed donor slab and the $k$ earlier witnesses need aligning. The witnesses have already been read because their addresses precede that slab. The bound (5) holds since the observed raw payment is at most $`m^2`$. At II name the completed active slab and its covering exterior visit, and give the total number of **center** advances preceding this one visit. Its whole slab then lands correctly, since all previous exterior advances come from the donor, and the number of center advances before this visit is the same in both records. No cursor is needed at any other visit at II.

Add one field to preserve the paid edges. Center-internal moves persist on the reference and the two boundary counts are specified. Index the remaining internal old edges on the two rays by distance from the boundaries. These edges number at most $`4w`$. Their eligible counts $`z_e`$ at the stop have sum at most $T$. Record

```math
b=\lfloor T/(8w)\rfloor,\qquad \lfloor z_e/b\rfloor
\quad\text{for each such edge.}
```

For large $n$, $`b\ge T/(16w)\ge1`$. The quotients sum to at most $`16w`$ and unary codes including terminators cost at most $`20w`$ bits. Matched quotients preserve at least $`b\lfloor z_e/b\rfloor`$ counts on each such edge. Together with the center and boundary counts this retains at least $`T-4wb\ge T/2`$ eligible crossings on the original physical edges of the reference. In particular an arbitrarily long computation inside one ray need not be described.

### Many actual NO words

Take $`\alpha`$ sufficiently small also for the extra $`20w`$ bits, then take $`\eta`$ small. As before there are at most $`2^{m/2}`$ possible records for each fixed $A$ eventually, using strict slack in the constants. Select one record per relevant row. Discard classes with fewer than $`2^{m/4}`$ members, losing at most $`2^{-m/4}`$ additional mass. This argument counts exceptional **rows**. There is no conditioning on reaching the budget at a particular input position.

In a surviving class keep each reference prefix and center, replaying every other member's exterior visits through the stop. Append the unconsumed reference tail. The total progress and exposed letters justify this even for a stop in a hold. The matched ray lengths on the old span ensure that the recorded counts apply at the same old locations after translation. No assertion about the donor's absolute head position is needed.

The donor's distinct payload occurs at the named address, giving distinct words. At I the preserved witnesses imply cost at least $`c+k`$ for a different nonconstant block. At II a different completion alone suffices. Thus these words really are NO, and each exhibited fragment belongs to its actual deterministic rejecting computation. Their own first hitting times can differ from the reference's. Only the physical moves in those fragments are counted.

This use of observation before invoking the catalogue or rejection criterion overlaps the [supervisor's stopped-path argument](https://github.com/amcnamara/research-complexity/blob/5ca7ff84271b80e1587f4ffd45a74407260a0b46/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/reports/2026-12-27-151842-rejection.md) and [the earlier MOTION result](https://github.com/amcnamara/research-complexity/blob/111510bc41dfb3b1f7ecfb2fee0b2e0b6d991498/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion/opposite.md). Here a single aligned replacement suffices. There is no claim of a product of fresh independent payloads.

## Common departures at retained nonblank cells

The preceding edges can border blank cells. The next test forces repeated payment on **sites holding changes at the cut**. Fix any constant $`C\ge1`$. Assume either that prefix movement is at most $`N^C`$ or that the matching run moves at most $`N^C`$ times after the cut. Only the reference needs this alternative. Both costs cannot be hidden in a location of unbounded address length under this hypothesis. If both exceed the cap, both phases already cost more than the chosen power of the input length. The unconditional old-edge result above has neither cap.

Let $F$ consist of all sites nonblank at the cut, and let $`p_x`$ count **departures by a unit move** from site $x$ after the cut. In this test take

```math
s=\lfloor\delta m/n\rfloor,\qquad
r=\begin{cases}
\lfloor\eta m/n\rfloor &\text{at I},\\[0pt]
\lfloor\eta m\rfloor &\text{at II}.
\end{cases}
```

For sufficiently small constants depending on $C$ and the machine, the matching YES and at least $`2^{\Omega(m)}`$ NO completions from the same cut have common nonnegative integer lower bounds $`a_x`$ with

```math
a_x\le\min(r,p_x)\quad(x\in F),\qquad
\sum_{x\in F}a_x\ \ge\ \Omega_{M,C}(s\min(R,r)).
\qquad (6)
```

These are actual moves, disjoint by departure site and ordinal. In particular the position held a nonblank symbol before its first possible subsequent write. Its original symbol may have been overwritten by later visits. The assertion concerns the locations. It requires neither repeated recovery of a particular value nor repeated writes.

### An interval with few stored changes

On a matching acceptance, observe until the sum in (6), with $`a_x=\min(r,p_x)`$, reaches $`T'=\lfloor s\min(R,r)/16\rfloor`$, or until an earlier halt. For an early halt normalize by draining as usual. The case of a stop with fewer than half the active slabs completed gives the same free last $m$ bits as above. Otherwise proceed as follows, including the possibility of a purported early accepting halt.

Call a site of $F$ high if it has at least $r$ departures through the endpoint. At most $`T'/r\le s/16`$ are high. Among the first $`\min(\lfloor R/2\rfloor,r)`$ completed active slabs, at least one segment has departures from fewer than $s$ distinct sites of $F$. Otherwise one departure per site per segment would already exceed the budget. Each selected segment includes just the steps from its start through advancing off its final bit. It cannot overlap another selected segment.

Let $I$ be the smallest spatial interval containing all work positions of this segment, including its landing. Every site of $I$ except possibly the final site has a departing move in the segment, by locality. Thus $I$ contains at most $s$ sites of $F$. On either side of $I$ take the nearest **nonhigh** member of $F$, if any. Put the two boundaries just inside these two sites, excluding them. Allow an unbounded end when there is no such site. The resulting region $J$ contains all of $I$ and at most $`s+s/16`$ members of $F$. Any extra one has to be high. Each boundary has at most $`2r+1`$ crossings, since its crossings alternate direction and those entering $J$ are departures from that nonhigh site.

Use coordinates relative to the head at the cut. Under the prefix cap all changes and all finite endpoints are at coordinates of $`O_C(n)`$ bits. Under only the matching post-cut cap, intersect $J$ with the interval of positions visited after the cut through the endpoint, adding boundaries just outside this interval where necessary. These extra boundaries have no crossings, and all the needed coordinates again take $`O_C(n)`$ bits. In this version nothing beyond the clipped interval is donated.

### Switch the one interval

Specify $J$, all its cut nonblank addresses and symbols, and the exact capped departure counts there at the observation endpoint. A ray outside this list is initially blank. Record the visits inside $J$ in order, positions at an internal start, crossing directions, states, exposed letters, start and endpoint flags, and total progress in the region and overall. The final exposed letter is included. At I include absolute cursors at all its boundary events. At II include the number of advances outside $J$ preceding the named visit containing the entire selected slab, as for the ray exchange above. Name the slab in both versions. Stationary pauses and an endpoint inside the region require no duration field. The price is at most

```math
O_{M,C}\left(n(1+s)+
\begin{cases}
nr &\text{at I},\\[0pt]
r &\text{at II}
\end{cases}\right).
```

Indeed $`\log(r+1)=O(n)`$, and the two crossing lists together have $`O(r)`$ entries. Choose $`\delta,\eta`$ small enough for the total to be below $`m/2`$ with slack.

For each reference exchange all visits to $J$ with a matching donor, leaving the two complementary pieces with the reference. Matching initial contents and the same absolute region in cut-head coordinates allow the donor's internal steps. Outside departure counts are unchanged. The capped counts inside were specified, so the **whole** list is preserved, even if the mixture's actual endpoint time differs. The aligned slab gives a different payload. At I the absolute cursors also preserve all guard zeros. The mixed word must therefore be NO. At II uniqueness gives the same conclusion.

A true accepting halt below the threshold can have no distinct donor, and such rows fit the short-record exceptional bound. For the other records discard small classes as above. Remaining references have the claimed common payment and number of NO continuations. All exceptions are counted against the original denominator, even for the cost-capped assertion. Adding the finitely many exceptional masses leaves $`2^{-\Omega_{M,C}(m)}`$. There is no addition of (6) to any edge or stream bound.
