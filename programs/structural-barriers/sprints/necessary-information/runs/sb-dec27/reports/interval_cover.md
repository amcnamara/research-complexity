# Width at every cap on table intervals

**Supervisor supplement · 15:50 UTC staffing · [REDESIGN](../../../../../OBLIGATIONS.md).** Candidate hand proof. The [two-interval report](https://github.com/amcnamara/research-complexity/blob/4728b27b2d75b9f3d15ee38a42b893b333166246/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-intervals/proof.md) pays for one table bit at each gate of a short window. The [growing-cap proof](https://github.com/amcnamara/research-complexity/blob/4728b27b2d75b9f3d15ee38a42b893b333166246/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-path-intervals/proof.md) charges simultaneous subtrees at decreasing widths. Combine them by covering the **layers** of relevant address tests with short windows. This gives the missing factor in the [earlier count by ordinal](marked_layers.md) uniformly, including between the fixed and growing caps.

## Claim

Let $`n\ge2`$, $`h=2^n`$. For any positive integer cap $K$, put $`k=\min(K,n)`$. On all pairs of $n$-bit addresses $x,i$ and arbitrary $h$-bit tables $V$ indexed from zero compute $`[x=i]V_i`$. Every path reads every wire once, one wire per layer. The public seed, layer and state determine the wire and how its bit updates the state. Every path uses at most $K$ maximal nonempty runs of table reads. Descriptions and layer numbers are free. Width counts all control and output, maximized across layers and seeds.

The minimum width for public coins with success at least $2/3$ per input fixed before the coins, and the minimum exact deterministic width, satisfy

```math
W_{\rm pub}=\Theta\!\left(k(2^n/n)^{1/k}\right),
\qquad W_{\rm ex}=\Theta\!\left(k(2^n/n)^{1/k}\right).
\qquad (1)
```

Constants are absolute. In particular one interval costs order $h/n$, two cost order $`\sqrt{h/n}`$, and $`\lceil n/\log_2 n\rceil`$ cost order $`n^2/\log_2 n`$. At $`K\ge n`$ the cost is linear. The lower bound permits arbitrary adaptive order, including the order within a table run. The upper bound scans the table in increasing order. Global restrictions on the set of possible starting layers are a different condition.

## Covering the marked layers

Consider a finite rooted graph layered at integer times with width at most $`W\ge1`$. Edges advance one layer. Unmarked vertices have at most one successor. Along each path at most $`D\ge1`$ vertices are marked, in at most $`b\ge1`$ runs. The set of times containing reachable marks is covered by at most

```math
r(W,b)=\binom{W+b-1}{b-1}
\qquad (2)
```

intervals of $D$ consecutive layers each, possibly truncated at the end.

Keep one incoming edge from a reachable predecessor at every reachable nonroot vertex. The resulting tree keeps all reachable vertices, and every path still satisfies the bounds. Strip the common unmarked prefix. If no mark remains we are done. Otherwise the first mark is the root at relative depth zero. Use one interval on depths zero through $D-1$. This suffices when $b=1$ because a later mark would require either a gap or more than $D$ marks.

For $`b\ge2`$ cut at depth $D$. For a mark in any cut subtree, its path from the root contains at least $D+1$ vertices. A gap must occur between the root and this mark. In particular the suffix including the cut vertex has at most $b-1$ runs on every path with a suffix mark. Indeed if the cut is still in the first run then there are already $D+1$ marks. If the cut is unmarked or inside a later run, the first run has ended.

Order the cut subtrees by decreasing last occupied layer. Subtree number $j$ has width at most $W-j+1$ because each earlier subtree occupies at least one place on every layer it reaches. Apply induction, allowing the intervals from different subtrees to overlap. The total is at most

```math
1+\sum_{v=1}^W r(v,b-1)=r(W,b).
```

To obtain disjoint windows, take the earliest uncovered marked time, cover the next $D$ layers starting there and repeat. The selected times are at least $D$ apart, so no interval in the original cover could contain two of them. This also gives a direct way to certify the number of windows.

## A report per window and gap

Fix a seed and table. Keep the prescribed table edges and both address edges from the source. Every path is realizable on the full domain because the two addresses are independent inputs and the next address wire is always fresh. Stop at table exhaustion. This is a property of the layer and state at a fixed seed. Complete unread wires by zeros in any two histories meeting there. Their future gates and replies then coincide and must exhaust both complements. Thus the sets of remaining wires agree.

Mark the address gates of the stopped graph. Every run of marks is followed by a different table run. Apply (2) with $D=2n$, $`b=\min(K,2n)`$ and write $r=r(W,b)$. Return to the graph with **all** incoming edges for the following replay. The tree was only used to cover times.

Let $N=h+2n$ be the terminal layer and pad each layer to $W$ states. The report for one table and seed has three parts.

1. Send the sorted disjoint window starts, padded to $r$ entries with sentinel $N$. The end of each window is known from its start.
2. Within each window send one bit per state per gate layer, the reply at a table gate and zero at an address gate. Pad to $DW$ bits per window.
3. For each of at most $r+1$ gaps, including the initial and final gaps, give an exit for every state at its start. Follow table gates until the end of the gap or the first address gate, whichever comes first. Record the resulting layer and state. A zero-length walk is allowed. Pad unused slots arbitrarily.

A diagonal reader knows both addresses from $i$. It uses public transitions and the recorded bits in windows. In gaps it resumes at the stated exit. If the exit is an address gate before the end of the gap, even at the starting layer, then the table must be exhausted, since every earlier address gate was covered. It can execute the entire address suffix directly. This remains true if a window contains some address tests after exhaustion. Induction on the replay gives the actual fixed-seed output on every diagonal. Only the reader of this report skips layers.

For each seed the number of possible reports is at most

```math
M=(N+1)^r\,2^{2nrW}\big((N+1)W\big)^{(r+1)W}.
```

Use an independent uniform table. The report and seed predict each bit with average error at most $1/3$. Bound each conditional bit entropy by the entropy of its prediction error, then use subadditivity and seed independence. With binary entropy $`H_2`$ and $`W\le h`$,

```math
(1-H_2(1/3))h\le\log_2 M\le10nWr.
\qquad (3)
```

Here $`\log_2(N+1)\le2n`$. Widths above $h$ already meet the required lower bound.

**Uniformity in the cap.** First $`W=\Omega(n)`$ independently of $K$. Otherwise, whenever $`W\le n/16`$,

```math
r\le\binom{W+2n}{W}
\le \bigl(e(1+2n/W)\bigr)^W
\le (33e)^{n/16}.
```

The middle expression increases with $W$ by differentiation. Its final exponential rate is strictly below two per bit, contradicting (3) at all sufficiently large $n$. This settles $`K\ge n`$.

Now $`K=k\le n`$. Write $`c=(1-H_2(1/3))/10`$. From (3),

```math
c h/n\le W\binom{W+k-1}{k-1}
\le k\binom{W+k}{k}
\le k\big(e(1+W/k)\big)^k .
```

Since $`(c/k)^{1/k}\ge c/2`$, we get $`W\ge k((c/(2e))(h/n)^{1/k}-1)`$. If $`(h/n)^{1/k}\ge4e/c`$ this gives the desired order directly. Otherwise the target is $O(k)$, already covered by the linear lower bound.

## Exact scan

Choose $`B=2^\ell`$ to be the largest power of two at most $`\max(1,n/(2k))`$. Put $`m=n-\ell`$. We have $`m\ge k`$, $`B\gt n/(4k)`$ and $`B\le m/k`$. For $`n\ge2k`$ use $`\ell\le B\le n/(2k)`$ and $`m\ge n/2`$. Otherwise $B=1$ and $m=n$.

Partition the first $m$ bits of each address in order into $k$ groups of positive sizes differing by at most one. Use the [grouped scan](https://github.com/amcnamara/research-complexity/blob/4728b27b2d75b9f3d15ee38a42b893b333166246/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-path-intervals/proof.md#exact-deterministic-scan) with final block length $B$ and the [delayed suffix](https://github.com/amcnamara/research-complexity/blob/4728b27b2d75b9f3d15ee38a42b893b333166246/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-intervals/proof.md#exact-scan-with-two-starts-chosen-along-the-path). Read corresponding address bits in pairs, the bit of $i$ first, retaining agreement so far. Mismatches never change the schedule.

For a group of $a$ bits followed by $s$ more positions including the low suffix, form digit $j$ of $i$. The table cursor starts at a multiple of $`2^{s+a}`$. Having read $n-s$ pairs, at layer $t$ the next table cell is $z=t-2(n-s)$. Read and discard until $`z\bmod 2^{s+a}=j2^s`$. Exactly $`j2^s`$ cells are skipped. The new cursor is a multiple of $`2^s`$ as needed for the next group. At equality read the first bit of the next group immediately or, for the last group, the first bit of the selected block.

Save all $B$ bits of that block, then finish scanning the table. The final skip, block and remainder form one interval. Earlier groups contribute at most one each. Read the final $`\ell`$ address pairs, keeping the selected half of the saved block at each step and updating agreement. Return the remaining bit conjoined with agreement. All wires are read exactly once.

Each radix $`R=2^a`$ costs at most $8R$ labels for proper prefixes, pending comparisons and waiting, including the agreement flag. Use disjoint labels for different groups. Block prefixes, the saved block and pending suffix comparisons together cost at most $`8\cdot2^B`$ labels. The layer gives the suffix length, and the terminal labels can reuse the saved labels. With $`R_* = 2^{\lceil m/k\rceil}`$ we have $`2^B\le R_*`$. Thus

```math
W\le8(k+1)R_*
\le32k(h/B)^{1/k}
\le128k(h/n)^{1/k},
```

using $`(4k)^{1/k}\le4`$. This proves (1).

## Evidence and limits

[IntervalCover.lean](IntervalCover.lean) proves the separated-mark bound for a binary layered plan under depth and block hypotheses. It adapts the earlier fan and window arguments to charge one selected test for an entire window and handles shared descendants directly. [Run the check](interval_cover.sh) with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. At trust zero the axiom report uses only `propext`, `Classical.choice` and `Quot.sound`. The stopped-program interpretation, report encoding, information estimate, exact scan and asymptotics are hand arguments.

[Python controls](interval_cover.py) tested 78,125 width-two restricted graphs of four layers on every query, including 3,072 needing two greedy windows. They also tested 12,500 replays on 500 longer graphs. The scan harness checked all 49,680 inputs and caps through $n=3$, and 204 larger samples through $n=16$. The graph tests count restricted graphs separately from legal read-once programs. Replay from the repository root with

```sh
sh programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/interval_cover.sh
python3 -B programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/interval_cover.py
```

Independent review, optimal constants and priority remain open. The lower bound uses the read-once guarantee on arbitrary address pairs. It does not directly apply to a promise restricted to equal addresses, repeated probes or general computations.
