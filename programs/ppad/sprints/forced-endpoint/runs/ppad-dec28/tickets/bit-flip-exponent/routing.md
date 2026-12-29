# Routing genuine surplus units by estimates on a tree

The construction below gives a partial matching of **actual** positive and negative surplus terminals inside a box. Counts on internal edges of a tree need only be estimates. They influence which units get matched. They do not create vertices or require reliable signs.

## Local data

Let $`p=\lceil\log_2 S\rceil`$ for box side $S$. Choose

```math
m=\max(1,\lfloor(\log_2 p)/3\rfloor),\qquad
n=2^m,\qquad b=n^3,\qquad h=n^2 .
```

Thus $`n=\Theta(p^{1/3})`$ and $`b=\Theta(p)`$. Cut the box into squares of side $b$ with short final intervals allowed. Call the resulting rectangles blocks. In groups of $n$ consecutive block rows by $n$ consecutive block columns build full quadtrees of height $m$. Fill missing block positions of the final groups with empty placeholders. A node of height $i$ covers a square of $`2^i`$ by $`2^i`$ block positions, intersected with the real grid. This is a rectangle or empty. No group crosses a box boundary.

Orient every rectangle perimeter counterclockwise from the southwest corner. A unit edge reading $`01`$ contributes $`+1`$, one reading $`10`$ contributes $`-1`$, all others contribute zero. At a node $v$ let $`q_v`$ be the resulting integer. For an empty node set it to zero. The number of edge positions is at most $`N_i=4b\,2^i`$. In particular $`|q_v|\le N_i`$. Opposite readings cancel on shared edges, so

```math
q_v=\sum_{w\text{ child of }v}q_w.
```

This permits sampling a high node directly on its perimeter. Computing all descendants' counts would be too expensive.

At a leaf, form a terminal for every nonzero perimeter entry, labelled by its edge and block. Match positive to negative entries by equal rank in their two perimeter lists up to the shorter length. Retain the surplus, $`|q_v|`$ actual terminals of the sign of $`q_v`$. Give them indices $`j=0,\ldots,|q_v|-1`$ in surplus order. Those with $`j\bmod h=c`$ belong to channel $c$, with slot $`\lfloor j/h\rfloor`$. Their signed count $`f_{v,c}`$ differs from $`q_v/h`$ by less than one. All counts, ranks and inverse ranks at this leaf are available by one perimeter scan.

## Internal counts

Use $h$ channels numbered $0$ through $`h-1`$. Every nonroot node $v$ of height $i$ has an interface to its parent. At a leaf this is exactly the allocation above. For $`1\le i\lt m`$ put

```math
r_i=\left\lfloor\min\left(\frac{3i}{2},\frac{m+i}{2}\right)\right\rfloor,\qquad
T_i=2^{r_i},\qquad d_i=h/T_i .
```

Thus $`1\le T_i\le n\le d_i`$. Pad the node's perimeter at the end to exactly $`N_i`$ entries, a multiple of $h$. Use the [fixed affine samples](sampling.md#construction) with $`d=d_i,T=T_i`$ to give its integer counts $`f_{v,c}`$. At every nonroot node, defining $T_0=1$, we have

```math
E_v=\sum_{c=0}^{h-1}|f_{v,c}-q_v/h|
\le h+2N_i\sqrt{T_i/h}. \qquad (2)
```

Indeed (1) in [the sample bound](sampling.md) applies above the leaves and the leaf error is at most $h$. In particular, no assumption on how signs are arranged in neighboring blocks is needed.

In channel $c$ give the interface of $v$ exactly $`|f_{v,c}|`$ slots numbered from zero, all going **up** if $`f_{v,c}\gt0`$ and all going **down** if $`f_{v,c}\lt0`$. Zero gives no slots. Both ends compute the same signed count, using $c$ as an integer even when the field changes. No parent interface exists at the root. Put $`f_{\mathrm{root},c}=0`$ just for the junction formula.

## Partial matching by rank

Work in each channel independently. At every nonleaf node list its incident interfaces in order southwest, southeast, northwest, northeast, parent. Order slots within each by number. A child positive slot enters this junction and a child negative slot leaves it. At the parent interface these conventions are reversed. Pair entering and leaving slots of equal rank up to the shorter list length, by running from the entering to the leaving slot. The number left hanging here is

```math
\left|\sum_{w\text{ child of }v} f_{w,c}-f_{v,c}\right|. \qquad (3)
```

Trace from a leaf surplus terminal, in either direction as appropriate, using the same slot at both ends of each interface. There is at most one continuation at a junction. All slots of an interface run the same way in this channel, so a pair never returns along the edge on which it arrived. The walk projects to a simple tree path, with at most one change from ascent to descent. It ends either at a hanging slot or at a genuine surplus terminal of opposite sign. Reversing the trace gives exactly the same pairs in reverse order.

**Make a direct matching arc only in the second case**, from the positive terminal to the negative one. In the first case leave the starting terminal unmatched. No internal slot or junction becomes a graph vertex. In particular if the entire box has no surplus, arbitrary nonzero samples in the tree cannot expose an answer. Even a path between two hanging slots has no effect. Each unmatched leaf terminal accounts for a distinct hanging slot because the pairings are injective. This handles all components at once.

## Total number left

Let $U$ be the total number of unmatched genuine terminals in a group after both matching stages. Sum (3) over channels and junctions. For each nonroot junction, subtract $`q_w/h`$ from each child count and $`q_v/h`$ from its own count. The difference is unchanged by the exact addition rule. At the root this gives an additional term $`|q_{\mathrm{root}}|`$ after summing channels. Each nonroot error appears at most twice. Therefore

```math
U\le |q_{\mathrm{root}}|+2\sum_{v\ne\mathrm{root}} E_v. \qquad (4)
```

There are $`n^2/4^i`$ nodes at height $i$. Since $`T_i\le 2^{3i/2}`$ and $`N_i=4n^3 2^i`$, (2) gives

```math
\sum_{\mathrm{height}(v)=i} E_v
\le n^4\left(4^{-i}+8\,2^{-i/4}\right).
```

These two geometric sums converge, and $`|q_{\mathrm{root}}|\le 4n^4`$. Thus $`U=O(n^4)`$ uniformly in the labelled input. One box has $`\lceil S/n^4\rceil^2`$ groups and hence

```math
O\!\left(n^4\left\lceil S/n^4\right\rceil^2\right)
=O(S^2/p^{4/3}) \qquad (5)
```

unmatched terminals. Here $`n^4=O((\log S)^{4/3})`$ and $`(\log S)^{4/3}=o(S)`$. All short boundary groups were charged as full ones.

## Queries for a specified terminal

Read its block perimeter to determine the local matching, or its surplus index and channel. At a visited junction compute the signed counts of just the incident interfaces in this channel. Their signs and magnitudes give all ranks and inverse ranks by at most five interval lengths. Moving to an actual leaf uses a full block scan to recover the terminal name. A hanging slot instead returns the absence of a mate.

A node of height $`i\gt0`$ needs at most $`N_i/T_i`$ edge reads to give its channel count. Use $`N_0`$ for a leaf. Each edge uses at most two vertex labels. There are at most two visited junctions at any one height, even if the route is followed backwards. A level's counts are requested by at most two junctions of that level and at most two junctions of the next level, with at most four children apiece. Include the initial and final leaf scans. Even without caching this costs at most

```math
24\sum_{i=0}^{m-1} N_i/T_i
=96b\sum_{i=0}^{m-1}2^i/T_i
=O(b). \qquad (6)
```

Indeed $`2^i/T_i\le 2(2^{-i/2}+2^{-(m-i)/2})`$. The second geometric tail permits the field projection all the way up the tree without an extra logarithmic factor in queries. Empty regions and padded entries use no labels.

Equation (6) prices a full match lookup from either end. The auxiliary paths serve only to compute a direct arc. There is no graph search to be paid by a subsequent answer verifier.

## Scope of the checks

[Junctions.lean](Junctions.lean) checks the accounting in (4) given an injection into the hanging slots. Orient the edges for accounting from child to parent irrespective of slot sign. Put $`z_{c,v}=f_{v,c}-q_v/h`$ on the edge of $v$ and put $`q_{\mathrm{root}}/h`$ at the top in each channel. Then (3) is the absolute value of collected incoming errors minus outgoing errors, plus the top term **inside** the absolute value at the root. Give the leaves zero hanging slots, which meets the inequality premise even though their error may be nonzero. The Lean argument applies the triangle inequality and counts each edge at both ends. The geometric and rank arguments provide its premises.

Run `python3 -B routing.py` with Python 3.10 or later and assertions. [The audit](routing.py) constructs the expanded graph on all slots and compares its connected components with direct rank lookups from every surplus terminal. It uses all counts in memory for the comparison, charging the full interface read cost at each request. The actual lookup needs only the current path. The tests cover $`74`$ groups, including short groups, adjacent isolated pairs and a circulation. Of $`14140`$ actual surplus terminals, $`12962`$ are paired and $`1178`$ left unmatched. There are $`1224`$ hanging slots and $`23`$ paths with no leaf end, consistent with $`1178+2\cdot23=1224`$. In the circulation each leaf has charge zero but some estimates are nonzero. All $`40`$ hanging slots in this example disappear in paths with no leaf end. The test uses signed edge arrays and includes several small block sizes to vary the rounding regime.
