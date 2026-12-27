# What reordering can save on the positive marginal

**Quantitative barrier · LAYOUT · [reuse](../../../../../../OBLIGATIONS.md).** The total move lower bound already follows from [MOTION's large field](https://github.com/amcnamara/research-complexity/blob/111510bc41dfb3b1f7ecfb2fee0b2e0b6d991498/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion/field.md) with [the independent check](https://github.com/amcnamara/research-complexity/blob/5715da9d1367e615b5f11b021493d141dd735091/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-check-joint/review.md). Its positive marginal is precisely [the one here](recovery.md#a-family-of-possible-descriptions). In the review $`Z=O(D)`$ and $`B=N/2\ge 2^{14}Z`$ eventually. The common starting configuration after $F$ can be arbitrary. Every fixed decider, outside seed mass $`2^{-\Omega(D)}`$, pays at least order $BQ$ during the read or at least order $BD$ afterwards on the YES. No selection of negatives enters that conclusion.

Here is a finer statement about **all the places within a chunk where acquisition is local**, including separate concentrations from the same chunk. It develops the [one representative per name estimate](https://github.com/amcnamara/research-complexity/blob/79972a714f7be3dd35087fe12e14b4300e4bdde8/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-prefix-density/density.md#one-representative-per-name-allowing-partial-copies). On this source it is possible to count repeatedly because disjoint pieces of one physical chunk have disjoint coordinates. This argument would fail for repeated full copies of the same data.

## Statement

Fix the actual field and padded coefficient convention, then draw the $`Q^2`$ seed bits uniformly. Use the [same model](machine.md), even allowing a free common configuration at the cut after $F$ before inspecting the next symbol. Normalize any early answer by draining without moving or changing the work tape. Let $P$ be work moves from there through arrival at the marker. Let $R$ be work moves from the marker through halt. For an edge $e$ inside the span from the cut to marker arrival, including the landing positions in the span, write $`H_e`$ for its crossings after arrival. Put $`X_W=\sum_e\min(W,H_e)\le R`$.

Let $g$ bits encode a work symbol. For any integer $`n^2\le s\le Q`$ put

```math
K=\lfloor s/(4d)\rfloor,\qquad h=\lfloor Ks/2\rfloor,\qquad W=\lfloor h/(128g)\rfloor.
```

For each suffix position $i$ take the work site **departed on its advancing step**, including stationary steps. Define $`\delta_i(s)`$ as the smallest diameter of these sites over $s$ positions of the same field chunk **including** $i$. Count repeated sites with multiplicity. For each fixed full-domain decider $M$, for sufficiently large $n$ except on seed mass $`2^{-\Omega_{M,\mu}(s^2)}`$,

```math
\sum_{i=1}^{B}\left(1-\frac{\delta_i(s)}W\right)_+
\ \le\ C_{M,\mu}\left(D+\frac{nP+X_W}{W}\right). \qquad (1)
```

The constants can be taken uniform over these scales. By union, all scales $`s\ge s_0\ge n^2`$ work together off mass $`2^{-\Omega_{M,\mu}(s_0^2)}`$. Positions are numbered locally in the suffix. There is no restriction on storage format, head reversals, pauses, off-span work or the order of internal calculations. The external input order stays fixed.

## Consequences

For $s=Q$, all positions of each chunk share its diameter. On any run with $`P+R\le A BQ`$ for fixed $A$, the fraction of field chunks of diameter at most $W/2$ is

```math
O_{M,\mu,A}\left(D/B+n/Q\right)=o(1)
```

outside the stated exceptional mass. All other chunks require $`\Omega_{M,\mu}(Q^2)`$ work moves **between their own first and last advances**, since the head visits the extreme sites. Those time intervals are disjoint. Thus nearly every chunk bears the charge on a near-optimal path. Taking $A=1$ and allowing the alternative of larger total motion gives $`P+R=\Omega_{M,\mu}(BQ)`$ unconditionally on this event. In particular the $`\sqrt{\log S}`$ between $`B\sqrt S`$ and $`B\sqrt D`$ cannot be saved on the marginal, even at a fixed positive success probability.

For $`2s\le Q`$ consider **any disjoint collection** of input intervals of lengths between $2s$ and $Q$, selected even after seeing the trajectory. An interval meets at most two field chunks, so at least half its positions come from one chunk. If all its advancing sites have diameter at most $W/2$, each of those positions contributes at least half in (1). Such intervals therefore contain at most

```math
O_{M,\mu}\left(D+(nP+X_W)/s^2\right)
```

letters altogether. The same estimate applies to arbitrary disjoint subsets of size at least $s$ **inside** individual field chunks with that diameter bound. At $`P+R=O(BQ)`$ this is $o(B)$ whenever $`s^2/(nQ)\to\infty`$. This is a statement about positions concentrated anywhere along the work line, even in several different places in a single chunk. It gives no additive time charges across overlapping windows or across scales.

## Counting all the concentrations

If $`P\gt N^2`$ the right side of (1) already dominates $B$. Otherwise take **any** translate of the grid of width $W$ relative to the cut head. Let $C$ be its reading crossings and $V$ the sum of clipped later crossings on its boundaries inside the reading span. For each tile and each chunk, list in time order the positions of that chunk advancing from the tile. Count **every position** in lists of size at least $s$, for a total $`A_*`$. Split each such list into consecutive packets of size $s$ and discard its final short remainder. If the number of packets is $J$, then

```math
A_*\le 2sJ.
```

In order by tile and then time, take $`G=\lfloor J/K\rfloor`$ full groups of $K$ packets. Within a tile the packets never interleave. The $s$ positions in a packet use distinct coordinates. Two packets from one chunk use disjoint $x$ sets. Different chunks give two distinct formal polynomials of degree at most $d$ and hence at most $d$ shared seed coordinates. The union in one group therefore has size at least $`Ks-d\binom K2\ge h`$. These facts hold for arbitrary choices by the trajectory.

Use the marked portions and marker exchange of the [crossing argument](https://github.com/amcnamara/research-complexity/blob/433714846563795d56a6ec797a863a6516b18706/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/reports/2026-12-27-144842-crossings.md#a-price-for-the-part-of-the-tape-already-traversed), detailed here to specify what the repeated count costs.

* Where successive groups share a tile, mark its local history just after the earlier group's last selected advance there. Include a possible remainder group for this rule. There are at most $G$ marks. Give each full group all visits in the corresponding portions, including unselected letters and pauses. Unowned portions keep the reference execution. A crossing and any simultaneous write or advance belong to its departure tile. Split visits at boundaries, marks and marker arrival. There are at most $`C+G+1`$ nonempty reading visits.
* A group record names the shift, its tiles and portions, incident marks and its reading visits in local order. Record each entry and exit with control state, relative head position, input cursor, held symbol and flags. Include at most two full tile snapshots per group at its incident marks. A marked interior split names its actual offset. A landing has yet to write. Positions and counts take $`O_M(n)`$ bits by the cap, regardless of pauses. There is **no need to encode a packet selection**. The entire set of positions advanced in the group's portions is determined by the cursors. It contains a union with at least $h$ distinct coordinates, so all its prescribed bits together have probability at most $`2^{-h}`$.
* A group owning the last reading portion of a tile must also permit the later work. On the extreme tiles of the read span, or if an incident internal boundary has at least $W$ later crossings, specify the full marker snapshot. These cost at most $`2gW+2gV`$ bits in total. Keep the reference continuation on these tiles. Else give the ordered marker visits with entering and leaving sides, states and flags. Each visit costs a constant except for naming counts, an interior start or a halt offset. There are at most $`2V+1`$ such visits summed over these tiles. The head may work arbitrarily far outside the span. No visit data are needed for tiles whose contents remain fixed.

With counts before lists the total length of the group records satisfies

```math
\sum_E |E|\le 2gWG+O_M\big(n(C+G+1)+V+W\big). \qquad (2)
```

For one record $E$ take all patterns on its **entire consumed position set** over all occurrences at this length and scale, including all grid choices. Call the pattern set $`\mathcal P_E`$. Occurrence probability is at most $`|\mathcal P_E|2^{-h}`$. The count is unconditional under the seed, even though the machine chooses where to go. A union over strings of length at most $h/4$ costs at most $`2^{1-h/4}`$ mass for any such occurring record with fewer than $`2^{h/2}`$ patterns.

On a remaining accepting reference all groups can choose their patterns independently. Substitute a donor's visits for that group using reference order across tiles. In local order, the common tape or an equal marked snapshot starts each portion. No other tile writes it. Controls and sides match on crossings, and the recorded held letters agree through chains of pauses until the advance consuming the letter. At arrival the snapshot tiles match, and the other replaced final portions have their own donors' contents and corresponding later visits. The only remaining input is the marker. This realizes acceptance on the mixed word. Distinct products give distinct words by the disjoint consumed position sets. No promise that mixtures are themselves projected is used.

Padding circuits gives at most $`(n+S+2)(3(n+S+2)^2)^S\le2^{8D}`$ accepted words. Thus there are at most $`16D/h`$ short groups. Each other group costs at least $h/4$ bits in (2). Absorb the marks using $`8gW\le h/16`$ and the headers using $n=o(h)$. It follows that

```math
Gh=O_{M,\mu}(D+nC+V),\qquad
A_*\le 2sK(G+1)=O_{M,\mu}(D+nC+V).
```

Finally, for **each position** choose a set realizing its minimum diameter. The whole set lies in one tile on at least $`(W-\delta_i(s))_+`$ shifts, by the residue of the leftmost site. The position counts on each such shift, even if its packet was a discarded remainder. The means of $C$ and $V$ are $P/W$ and $`X_W/W`$ since each edge is a boundary exactly once. Averaging proves (1).

## Checks and limits

[clusters.py](clusters.py) tested all four-site rows on five signed sites for nine parameter pairs and 400 larger samples. Over 19,096 grids there were 41,289 full groups, including 29,669 with repeated chunks. The shifted mass bound was strict on 882 of 6,025 paths. A separate 1,000 tests used partial linear projections over a prime field to check the repeated-chunk intersection step. Run `python3 -B clusters.py` here. These tests cover finite grouping and averaging. The probability argument and exchange are by hand. This strengthens the accounting of **locations** on the YES. The total order is already reviewed. The common paired NO bound is a separate question owned by [SOURCE](https://github.com/amcnamara/research-complexity/blob/527111a8c28c08518b68944a2e1e7aeed3f5824b/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/trade.md).
