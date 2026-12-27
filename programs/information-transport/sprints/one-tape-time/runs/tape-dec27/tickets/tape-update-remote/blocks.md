# Separated changes on the same accepting path

**Stronger location test · candidate.** Use the [address model](remote.md) at `c7be5ac27b8fdf15b9d1036902391a9e5dc59975`. Let $`m=2^d`$, $`h=\lfloor m/d^5\rfloor`$, $`r=\lceil m/d\rceil`$. Fix $`0\lt\delta\lt1`$ and put $`W=2^{\lfloor\delta d\rfloor}`$.

* With at most $`2^{d^2}`$ moves take $`R=h`$. The resulting separated sites are also outside the requested smaller radius $`\lfloor 2^{\gamma d}\rfloor`$ for any fixed $`0\lt\gamma\lt1`$ eventually.
* With unlimited moves take $`R=\lfloor 2^{\gamma d}\rfloor`$ for any fixed $`0\lt\gamma\lt1`$.

There exists $`\beta\gt0`$ depending only on the fixed machine and $`\delta`$, and in the second case also on $`\gamma`$, with the following property for large $d$. Outside an array exception of probability at most $`2^{-dr/2}`$, for every common preparation law with the required error and all but fewer than $r$ addresses, the positive query has probability at least $`1/3-2/d`$ of the joint event below.

1. The machine accepts and changes symbols at more than $`\lfloor\beta d\rfloor`$ distinct blocks of width $W$ outside radius $R$. On each side start the blocks immediately next to the free interval. **Only an actual change charges a block.** Once charged, all its cells can be used freely.
2. The same run also meets every scale of the [supervisor's spread bound](../../reports/2026-12-27-101544-spread.md) at `9d61c3754f39e104857f57546cbaab6ef81da050`. Namely outside radius $h$, for each dyadic width $`1\le B\le m/d^{c+6}`$, more than $`\lfloor(m/(B d^6))^{1/c}\rfloor`$ blocks contain a change or a genuine choice. Here $`c=6Q+2`$ for $Q$ states and a choice means the two coin outcomes give different actions.

Taking an actual changed position from every other charged $W$-block in spatial order gives at least $`\beta d/2`$ changed sites pairwise at distance at least $W$. Even across the center, an intervening occupied exterior block has width $W$. These same positions work at all smaller separations. For example $`\delta=1/2`$ forces linearly many real changes separated by at least $`2^{\lfloor d/2\rfloor}`$. At this same width, under any linear cap on total changes, exponentially many further blocks in part 2 must witness genuine choices.

## Exposing a whole block at its first change

Put $`n=2d`$, $`H=2R+1`$, and count changed blocks with budget $`e\le n`$. Apply the [description lemma](interface.md) at `1b467f0765af64bcd4ac8007a552d1f1bf36cc4d` with the following modifications. Use its $`L,F,t,N,K`$ and charge cap unchanged, with $e$ now counting blocks. Round the trimmed interval outward at block boundaries.

The live part consists of the center and all previously charged blocks, each with its entire current word. Gaps contain whole untouched blocks. Continue to use kernels on **individual positions** within a gap, including the scanned position of the first change. The conditional event law, pieces, pauses and proposal bounds therefore have no increase in label count. A pause alone leaves a block uncharged. At a first change, destroy the gap, install the entire block containing the sampled position and insert the changed symbol at its offset. Keep the pending move. All its other symbols are exactly their initial values. Future live steps run individually on this block, even if the initial assignment is later restored.

The two surviving gaps begin at block boundaries, with empty children allowed. The number of splits is at most $e$ on a retained path. The [independence and range proof](interface.md#fixed-samples-for-splits-and-numbered-pauses) still applies because no split can use the destroyed gap again. There is no need to sample which symbol the head will first use on a future visit to that block.

For fixed samples the [tree description](interface.md#counting-the-reachable-part) still determines all reachable sets of live blocks. Starting with a known gap, the key retrieves a position and hence uniquely determines its block and offset. Thus **no offset is required to identify the key** or name the next gap in that tree. Any trip that later leaves a live block enters the next gap at one of its two ends. Even a complex computation within that block can pass only a control and held letter there. This bounds the number of real parameters by $`2^{O_M(F)}`$ independently of $W$.

The actual finite description must supply the data for each sampled split. Include the full initial block word, offset, insertion rank, new symbol and adjacency flags. The extra cost per such response is $`O_M(W+\log(W+1))`$ bits for the word and offset. The current assignment on the at most $`eW`$ exposed exterior cells and the head offset are part of the live state. In particular the size and support hypotheses for the no-cap argument hold with

```math
D_*=G^{H+eW}(H+eW+1)2^{O_M(F)} .
```

This multiplier affects the state count, without multiplying the number of real entries. There is no copy of the probability tables for each live assignment. The positive-history lift still charges one actual work move per departure into a gap. Consequently the [rounding and fixed-support counts](remote.md#counting-profiles-with-a-move-bound) give the following bounds on log family size for uniform error $`1/n`$ in acceptance with at most $e$ charged blocks.

```math
\begin{array}{ll}
H\log_2 G + W\,2^{O_M(F)} & \text{with the cap},\\[0pt]
(H+n+eW+W)\,2^{O_M(F)} & \text{without the cap}.
\end{array}
```

In the second line the sign argument uses $`\log D_*`$, and the extra $W$ term also covers discrete data when $`e=0`$. Choose $`e=\lfloor\beta d\rfloor`$. As in the [profile count](remote.md#from-profiles-to-the-positive-addresses), $`F/d`$ has limit tending to zero as $`\beta`$ decreases to zero. In the first line take the exponent hidden in $`2^{O_M(F)}`$ below $`(1-\delta)d/2`$ eventually. In the second use $`(1-\max\{\delta,\gamma\})d/2`$. Both log counts are $`O_M(m/d^5)`$ for sufficiently large $d$.

## Combining with spread without a second error allowance

Two lower bounds of $`1/3-2/d`$ for different subevents of acceptance could have disjoint witnesses. Instead count **one** event that contains both ways of failing while accepting.

Fix a preparation. Let $C$ be acceptance with at most $e$ charged $W$-blocks. Use the [retention list](../../reports/2026-12-27-101544-spread.md#combining-all-failures-without-adding-their-probabilities) consisting of the supervisor's center and union of block balls at the scales of part 2. Write $U$ for acceptance with all events on that list. Any acceptance failing part 2 belongs to $U$. The list has $`O_M(m/d^5)`$ cells. Every change is itself an event, and all intervening gap travel on retained runs is deterministic and silent.

The same list describes the probability of $`U\setminus C`$ **exactly** with two extra bits per listed cell. In spatial order mark whether the cell lies outside radius $R$ and whether it starts a new exterior $W$-block among the listed cells. This works also for $`R\ne h`$. Listed cells from each such block occur contiguously on this list even if some intervening positions are unlisted. During the retention calculation remember the groups with actual changes, including any change on a terminal step. Count acceptance only above the budget. The decoder's memory and running time are unrestricted in this count.

On each word use

```math
\Pr(C\cup U)=\Pr(C)+\Pr(U\setminus C).
```

Add the approximate first profile to the exact second one and clip to the unit interval. This retains uniform error $`1/n`$ and log family size $`O_M(m/d^5)`$. The equality concerns the original physical runs. The first description may use trimming and the second may keep the full line. They need no synchronized coin stream.

For an arbitrary law, use the [common sample argument](remote.md#from-profiles-to-the-positive-addresses) on the actual union profiles, giving error $`2/n`$ after replacement with a list of $`O(n^3)`$ vectors. The list costs $`O_M(m/d^2)`$ bits, eventually at most $`dr/2`$. Every declared pair with mean above $`1/3+2/n`$ is correct since the union always implies acceptance. Agreeing lists declaring at least $r$ addresses therefore have total array probability at most $`2^{-dr/2}`$. Elsewhere the union costs at most $`1/3+4/n`$ on the remaining positives. Subtracting from completeness gives both conclusions on the **same run**, as claimed.

## Why the coefficient can depend on separation

Even with the move cap, one fixed machine can use $`O(1+\log_2(dm/W))`$ changed blocks on every path for the displayed exponential widths. Use the [binary group selection](controls.md#recovering-a-block-through-repeated-silent-returns) at `e1793005d82fb864844cd0f9232a35814b083bdd`. This time take the smallest $a$ with $`d2^{d-a}\le W/C_0`$ for a sufficiently large constant $`C_0`$. Prepare a delimited writable area in each group record for a copy of the remaining address, a countdown and a row cursor. Including its literal rows, the entire record fits in width $W$ eventually. There is no requirement to align a record with a block.

Store the whole address centrally. After the selection check, shuttle the remaining bits individually to the selected record using a cursor in scratch and another in the record. Use the [literal cursor search](radius.md#realizations-inside-the-free-interval) within that record, and compare the row with the paused second field. All new exterior changes after selection are confined to a single record and thus at most two blocks. On selection failure reject without this step. Space for central scratch is available at either radius. The selection uses at most $`5a+35`$ changed exterior sites, so the count of changed blocks is at most $`5a+37`$. All paths still cost $`2^{O(d)}`$ steps and the error is at most the selection failure probability. Here $`a=(1-\delta)d+O(\log d)`$. Since a $W$-block contains at most one member of any set of sites pairwise separated by at least $W$, a positive coefficient uniform in $`\delta\lt1`$ is impossible even for this one machine.

## Finite location checks

Run `python3 -B locations.py` in this directory. The [replay](locations.py) is an author check of the added bookkeeping.

* Exhaust 90,368 histories of four edits with two blocks per side at widths two through four. The sorted live words agree with the physical tape after every step including 34,448 restorations. Recovering the charged blocks from the two split trees agrees without the chronology of disjoint splits.
* Check 78,732 combinations of sparse retention lists, changes, radii and widths on an eleven-cell line. These include 12,680 instances with holes inside a listed block. The two flags recover the charged count. Every other occupied block supplies witnesses with the required separation.
* Exhaust 6,561 assignments of integer weights zero through two on the eight atoms of acceptance, low cost and retention. Directly adding cheap acceptance and retained acceptance overcounts in 4,374 cases. Restricting the second term to acceptance above budget always gives the union exactly.

These finite checks leave the [proof of the retention list](../../reports/2026-12-27-101544-spread.md#one-graph-per-scale), the probability descriptions, the asymptotic count and the selection construction to the hand proof.
