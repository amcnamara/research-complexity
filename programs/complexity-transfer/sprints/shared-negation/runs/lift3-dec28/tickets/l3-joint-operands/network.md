# Agreeing on the joint operand through all blocks

Use the [common and separate data interface and (28)](bundle.md). This proof shares the common equations of many different senders. It gives every protected receiving version enough correct code positions for a full block, without performing $`p^2`$ changes of projection. Here $`p=(16b)^h`$, $`s=b^h`$ as in [the basic construction](blocks.md#fixed-data-and-good-events), and the alphabet for each of the $h$ routing digits has size $`a_*=16b`$. Fix the budgets

```math
       B=\left\lfloor\frac{s^2}{256p(h+1)}\right\rfloor,\qquad
       K=\text{least odd integer at least }8p/B .                      \qquad (29)
```

These letters denote network parameters locally. As $n$ grows, $`p/s=16^h`$ diverges, $`s/B=2^{O(u/\log_2 u)}`$, $B$ grows as $`n^{1/2-o(1)}`$ and $`K=2^{O(u/\log_2 u)}`$. We use sufficiently large $n$ throughout. A vertex is one version, indexed by a string of $h$ digits. Take the same network at every block start.

## Two fixed sets of directed edges

1. For every vertex fix a list of $K$ sources. We require that, for **every** set $S$ of at most $`s/4`$ unreliable sources, fewer than $B$ lists have at least half their positions in $S$. Independent uniform sources with replacement suffice. For a given such $S$ a bad list has probability at most $`2^K(s/(4p))^{K/2}\le 2^{-K}`$ eventually. Union over $B$ destinations and all source sets costs at most $`2^{2p-KB}\lt1`$. Fix such a graph before the trials. Use a distinct directed edge for every occurrence.
2. Route one contribution from every source to every destination along digit paths. After $i$ stages a path from $x$ to $y$ is at the string with the first $i$ digits of $y$ and the remaining digits of $x$. Thus each vertex has $`a_*`$ outgoing edges at each stage, including a stay. The number of ordered pairs whose path uses a given vertex at a fixed level is exactly $`a_*^i a_*^{h-i}=p`$. For a given edge the count is at most $p$. At a fixed vertex at level $i$ there are only $`a_*^i`$ possible sources. A bit for each such source is sent to **all** next neighbors. For a fixed source at a destination of one step, the preceding vertex is determined, so each requested bit has a designated incoming edge. Use a distinct change for each directed edge of each stage.

Each edge above carries a protected change, using fresh interior choices per occurrence but fixed across blocks. Endpoints are drawn only once per version. For one mask require a good common sequence, at most $B$ faulty versions, and at most $B$ failed changes on edges with good endpoints in the two graphs **combined**. Faults are the [mathematical failures](bundle.md#work-and-probability), including any failure at any relevant prefix, indices or move, determined without using the actual results of the computation. Denote the faulty versions by $`V_0`$ and the failed changes between good endpoints by $`E_0`$.

## A stable set of exceptions

A reliable version must stay reliable at all future physical positions. It would be invalid just to discard a few new receivers at every renewal. Here is a simultaneous choice of versions to trust, used only in the proof.

Given $`V_0\subseteq S`$ with $`|S|\le s/4`$, call a vertex unavailable for the **common data** if it belongs to $`V_0`$, if at least half its first-graph list belongs to $S$, or if it receives any first-graph edge in $`E_0`$. Call this set $`H(S)`$. It has size at most $`3B`$ and increases with $S$. In particular a vertex in $S$ outside $`V_0`$ may be available. Its own stored scan may be unreliable, so its common data will be rebuilt independently of its own accuracy.

Mark a digit path if it touches $`H(S)`$ at any level, including endpoints, or uses an edge of $`E_0`$. The number of marked pairs is at most

```math
                   (3B(h+1)+B)p\le4B(h+1)p .                          \qquad (30)
```

Let $`D(S)`$ be the destinations with at least $`s/4`$ marked paths. Then
```math
                    |D(S)|\le16B(h+1)p/s\le s/16 .
```
Every unavailable vertex is in $`D(S)`$ since all its incoming paths are marked. The map $`S\mapsto V_0\cup D(S)`$ is increasing and preserves the bound $`s/4`$. Start at $`V_0`$ and iterate. The sets increase by inclusion, so they stabilize in the finite vertex set at some $`S_*`$ with
```math
                 S_*=V_0\cup D(S_*),\qquad |S_*|\le s/4.               \qquad (31)
```
No circuit must recognize this set or any good path. At every receiver outside $`S_*`$ fewer than $s$ senders are lost even if we discard all senders in $`S_*`$ **and** all marked paths. There are in fact at most $`s/2`$ lost by these tests. These inequalities work with the real thresholds as written.

## Running the two computations

Assume the scan guarantees at all versions outside $`S_*`$ up to a renewal, in the individual-good-map form of [the interface](bundle.md#interface-for-a-common-calculation). Work at each physical slot of [the residue schedule](price.md#slots). At the prefix all active reliable versions in this slot have exactly the same numerical indices. True indices have a slot where every reliable version is active. The two requested groups are fixed by the rank, including the padded case.

**First build the common data.** On every first-graph edge send only the common fields shortened from the actual source tables, with indices, through the change from the source to the destination. Inactive sources supply all zeros. Vote strictly over the $K$ incoming results for every common flag, including index flags. Require a present count and rank and gate everything by them. At a vertex outside $`H(S_*)`$ strictly more than half the sources lie outside $`S_*`$, every such active source has the right slot interpretation, and each of their changes works. Thus at good destination maps every asserted value is valid. Its supporting good vote has the only possible active indices there. Even if the votes for the two indices or for different bits use different sources, they refer to this one interpretation. The label and the common equations identify the joint pair. At the true indices every required flag is exact. At an incorrect slot the result can be wholly or partly silent. Use these **rebuilt** data at all levels of the digit paths. They never read any separate replies. They may be reliable even at a vertex with a damaged local scan.

**Then carry the separate bits.** Initially a source supplies its own encoded positions of the two groups as separate bits by extraction from its original scan at this slot. At a level, assemble the designated incoming separate flags at their common name, list, map and label. Require matching active count and rank with the rebuilt data. Gate by complete common rows as in the interface, allowing silence for every missing bit. On each outgoing edge use (28) on this common table with the resulting bundle. Forward the destination's two bit flags for each contributing source, with the indices. The new endpoint uses its own rebuilt common data. A missing or unmatched transmission gives silence to the affected bit only. All dependencies go forward in the levels.

For a source outside $`S_*`$ and an unmarked path, induction on levels now proves the reliable bit guarantee at every good map of each successive projection. At the base this is just the source guarantee. At a switch the incoming bit and the rebuilt common fields concern the very same mathematical system. On a good map they can be combined by the interface. No other incoming flags determine the common fields. The edge is good and preserves the reliable bit. This proof allows an intermediate vertex in $`S_*`$ with an arbitrarily bad local scan. Its local scan controls neither the incoming separate bit nor the rebuilt table on which we rely. At the true slot every required reliable bit is exact.

**Use the replies on one joint operand.** At every original receiving version outside $`S_*`$ use the arriving flags that match its indices and the same name, list, label map and label as its original complete row. On a good map all surviving reliable flags refer to the pair of this very row. Fewer than $s$ senders per receiver can violate this conclusion, by (31), simultaneously for all names, labels and both groups. The [positive product decoder](blocks.md#fixed-data-and-good-events) therefore yields safe extensions, exact at the true indices. Require a complete extended row before subsequent use. Here we require correctness only at good receiving maps, so the extended row stays at its present label. No redistribution to colliding maps at renewal is needed.

The initial true-slot guarantees hold by initialization even for the entire set of good versions. The [ordinary steps with individual good maps](width.md#ordinary-steps) preserve them between renewals for every vertex outside $`S_*`$. The same set from (31) consequently works to the end. This proves the renewal assertion for one successful trial, including the upper bound away from true indices. In particular a single wrong source cannot veto all separate answers by sending a contradictory or incomplete bundle.
