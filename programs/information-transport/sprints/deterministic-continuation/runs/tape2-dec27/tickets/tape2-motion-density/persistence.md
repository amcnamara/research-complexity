# Common regions stay dense through a long interval of moves

**MOTION · strengthening of [the fixed-pair result](density.md).** We can choose the pair so that, after a linear read, a single collection of $`\Omega(B/H)`$ disjoint tiles of width $`\Theta(H)`$ each stays above $`\Omega(H)`$ differences throughout the first $`\Omega(BH)`$ post-marker moves on **both** verdicts. Every such tile has $`\Omega(H)`$ common changed sites at the marker, each still owing $`\Omega(H)`$ later departures at the end of that interval. These departures occur strictly before the tile first becomes sparse, if it ever does. Constants may depend on the machine, fixed cap and exponent.

Use the same marginal, index list, costs, exceptional probability, radius, cut and thresholds as in [density.md](density.md#law-and-costs). Differences are measured against the actual tape just after the first half, including its preparation. The assertion holds on the original event with the hypothesis $`P^+\le AB`$ for any fixed $A$. More precisely we refine the rule for choosing the NO below, **keeping all the conclusions of density.md on this one choice**. There is no intersection of two separately selected sets of NO answers. The collection can be kept for all the certified mixtures at once. Individual symbols may turn over. Summing the number of differences over post-marker move times costs $`\Omega(B^2 H)`$ on each run separately, with no such assertion for the number of edits.

## Two different stopping rules in a specified order

Keep (1)–(2) of density.md, including $`W=j^4 aH`$ determined by read load. For reads below $R$, set

```math
s=\left\lfloor H/(j^4\ell)\right\rfloor .
```

For a fixed index under a linear cap, $`s=\Theta(H)`$. The [local stopping idea](https://github.com/amcnamara/research-complexity/blob/a4a4a133dd9824b8bcca3c8596683e0584f2b48c/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/reports/2026-12-27-172733-local-stops.md) counts only crossings through a tile's first sparse state. We must combine it with a shift chosen to control clipped motion. Avoid choosing a shift by a statistic that already depends on that shift.

1. First examine the **ordinary** clipped sum $X$ on edges internal to the read span, with clip $W$ per edge and no local truncation. Let the provisional endpoint be first attainment of $`2D`$ or earlier halt. This point and $X$ are grid independent. Average over shifts against the read crossings and the clipped counts at this provisional endpoint, exactly as in density.md. Fix the shift. At a read stop use only read crossings.
2. On each tile independently check its number of differences at marker arrival and after every later transition, **including stationary writes**. Freeze that tile's counts through the first configuration with at most $s$ differences. If there is no such configuration yet, use the current counts. Include a crossing that triggers clearing. Count edge crossings at that tile's own endpoint. Call a site paid when it differs at marker arrival and both incident edges are internal to the tile and have at least $u$ crossings under this convention. The count is monotone even if contents change.
3. As in density.md, end the global observation when both $`2D`$ ordinary clipped crossings and $`2r`$ paid sites have been attained, or earlier at halt. When the span rule is selected, this is exactly the provisional endpoint. This includes a halt at which the clipped target is missed. The old estimate (3) then applies with the shift already chosen. When the site rule is selected there are at most $`2r+1`$ paid sites. The read crossing bound still holds, and we require **no** control over total crossings now.

Only steps of the true trajectory are used. These stopping rules are for a proof observer. The machine never sees a grid or a new signal.

## Extra data at a local endpoint

For the site rule use the two extreme low **internal** edges through each tile's own endpoint, truncated also at the global observation endpoint. A low edge has fewer than $u$ such crossings. If fewer than two exist take the empty interior. As before the advancing tile is replaced throughout its whole read history. Outside this interior give exact marker differences. At most four exceptions per tile are needed for unpaid exterior sites, the two tile ends and the two fringe cells. These take $`O(n)`$ bits per used tile. Every other exterior difference is paid in that tile by its own endpoint, so (4) still holds.

Give the interior visit list through the local endpoint. At most $`1+2u`$ visits need listing. If the tile clears by the global endpoint, give the exact **interior** image at its clearing time. The sparse image uses at most $s$ differences from the common starting tape. Store the count, subset rank and symbols. The cost of this extra data in one interval record for one index is

```math
O\big(n+s(i+\log(eW/s))\big)
= O\big(n+H(i+\log(2j)+\ell)/(j^4\ell)\big)
```

because $`W/s\le2j^8 a\ell`$ eventually. Each input interval calls for at most **one** such image per index. Summed over intervals and indices, the new price is at most

```math
O\left(n^2B/H+B\sum_i (i+\log(2j)+1)/j^4\right).
```

It is an arbitrarily small fraction of $B$ by increasing $C$ before taking $n$ large. The lists for these interiors have the same direct per-interval price as in (5). Neither the heavy-tile nor the side-coordinate bound changes. If the span rule is selected, keep exactly its former description. The site rule need not be replayed on changed tiles in that case.

### Local handoff when visits have different lengths

The [whole-tile read replay](density.md#why-the-records-suffice) retains every input cursor and currently held symbol at joins, including the advance onto the permanent marker and a possible landing without a next step. On the later visits only the marker phase is possible. Include an endpoint kind recording a sparse handoff or observation end and a flag for a true halt. When the two endpoint kinds coincide one can stop with the observation end. Give the initial and split offsets, state and marker phase when inside, and sides and states at each crossing. There is no need for an absolute time.

On the reference partition the return path by the donor interiors, splitting inside an unfinished visit at its handoff. Through its own stop each replaced interior uses the donor's visits in order. Each starts on the donor's local tape, since incoming crossings only write outside. All remaining pieces use the reference, with the following joins.

* If a sparse stop cuts an interior visit, the actual step causing it has been included. The landing position, state, phase and sparse image match, so the rest of this visit can use the reference immediately. Stationary edits are covered by the same split.
* A crossing from the interior to the outside can cause sparseness. Its local update is included, and the image at exit suffices. If the clearing step was outside the interior, there has been no intervening write to the interior since its last completed departure. Its image at that departure already suffices to return control of this region. With no such departure the initial interior image suffices. A crossing landing inside without a further action writes on the arriving head's previous cell only.
* With no earlier handoff use the list through the global endpoint, with the appropriate final control if the stop is inside. There is no later local access to justify in the observed fragment.

At each interior boundary the reference order, sides and states match. At a local handoff the maintained image changes from donor to reference by equality. These are the hypotheses of the [separate-endpoint induction](https://github.com/amcnamara/research-complexity/blob/a4a4a133dd9824b8bcca3c8596683e0584f2b48c/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/reports/TileStops.lean#L41-L54). The observer's local stop times can change their relative order on the mixture. A genuine halt still proves acceptance, so the same product argument excludes a deficient halt.

Outside all selected tiles the histories agree in the **same chronological order** up to ignored work in the changed regions. In particular first clearing on an untouched tile depends only on its initial contents and its own departing steps. Thus the removal of the selected tiles and their fringes in density.md preserves at least $r$ common paid sites and $D$ clipped old crossings, on the very same mixtures. An untouched paid site has at least $u$ departures by its local endpoint, by unit flow. Take the first $`u-1`$. These occur strictly before any clearing step.

## A common collection throughout the interval

Fix the machine and cap. Retain any $r$ common sites from the preceding proof. Each supplies $`q=u-1`$ distinct moves from the site. The schedules give $`r=\Omega(B)`$, $`q=\Omega(H)`$, $`s=\Omega(H)`$ and $`W=\Theta(H)`$. Form **one common ordered list** of the $`rq`$ selected departures in reference order. A move belongs to exactly one site. This list is a subsequence of the post-marker moves on every mixture, with the same site identities. No synchronization of the two runs' clocks is used.

Write $`K=\lfloor rq/4\rfloor`$. Examine the first $K$ entries of the common list. At most half the sites have used at least half their entries, by summing multiplicities. Fix the other sites. In **any** of the runs at most a prefix of these first $K$ entries has been paid by its own $K$-th move. Thus each fixed site still owes more than half its departures and its tile has stayed above $s$ differences throughout. The same holds at all pauses up to the next move, since the list cannot advance there and a clearing would invalidate the later required departures.

There are at most $`(P^++1)/W+2=O(B/H)`$ read tiles, and each holds at most $W$ of the remaining sites. With $T$ the number of read tiles, discard tiles with fewer than $`r/(4T)`$ remaining sites. Fewer than $`r/4`$ sites can be lost that way. At least $`r/(4W)`$ tiles remain, each with $`\Omega(H)`$ such sites. If desired remove the two extreme tiles. The rest lie wholly inside the common read span. This proves the simultaneous claim and its sum over moves. It does not assert agreement of symbols at equal elapsed times after the marker.

## Relation to the weighted return

The [supervisor's common-region transfer](https://github.com/amcnamara/research-complexity/blob/fe7179d28968a451b208a3bdc72169903355d5ed/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/reports/weighted-returns.md) keeps the width of order $Z$ at a fixed index. It gives simultaneous density of order $`B/(t\log(2t))`$ through order $BH$ moves **throughout the larger read regime**. The new choice uses width of order $H$ at bounded load and obtains order $B$ in that case. This result counts paid sites globally and uses an independent clipped target for time. The supervisor's protection by original advance weights covers a different regime and was not needed for the global density proof. The first-sparse stopping idea is shared. The present argument does not infer the stronger density at an arbitrary growing load.

For each other schedule $`t\to\infty`$, $`t\le Q/\sqrt n`$, the same proof applies with **one pairing per schedule**. Indeed (2), $`nt\le2H`$, $`Q/H=o(1)`$ and $`Zt^2\,\mathrm{poly}(n)=o(B)`$ still hold. Each verdict has the unconditional $`\Omega_{\mathcal M,\mu}(Bt)`$ alternative, and the persistence result under a fixed linear cap uses its corresponding $H$. The maximum schedule is the one giving the stated $`B\sqrt S`$ unconditional order.
