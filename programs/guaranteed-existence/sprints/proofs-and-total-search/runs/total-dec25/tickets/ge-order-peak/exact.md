# Exact selection of the Fourier rows

**Separate refinement of [the peak bound](peak.md) at `7dc259d7786f0365906407946d239a1175225214`.** For $`L=\log_2 n`$, the same argument with the modified exposure below gives a candidate lower bound

```math
2^{L^2/4-O(L\log L)}
```

for real coefficient mass. This also shows that one can use the exact Fourier cutoff from [the earlier growth proof](../ge-order-growth/growth.md) with the new [gap arrays](gaps.md). The row laws, averaging and placement arguments needed here are those at the first revision above. This variant is unnecessary for its leading constant.

## The exposure rule

We need to reveal membership of edges in a set $F$ so that all of the following hold on acceptance.

* Every set with a vertex cover of size at most $k$ is accepted.
* The positive queries and the unread edges together have a known cover of size at most $k$.
* At most $4k$ labels belong to positive queries. Conditional on the positive record, the failed queries incident to ordinary slots still factor by slot in the experiment of [the averaging lemma](averaging.md).

Use its first scan unchanged. Let $H$ be the endpoints of the greedy matching of positive answers. Reject if the matching has more than $k$ edges. All edges among labels outside $H$ have now been read and are negative. Query all remaining edges inside $H$.

Maintain a collected set $U$ outside $H$ and a matching of $U$ into $H$ along positive edges, starting empty. At the start of each round all pairs within $Z=H\cup U$ have been read.

1. Let $D$ contain all currently unmatched vertices of $H$. Close it under the rule that if $v\in U$ has a positive neighbor in $D$, add its partner to $D$. Use the least such closed set.
2. In the fixed pair order read unread pairs from $D$ to labels outside $Z$ until the first positive. If there is none, terminate.
3. For this positive pair $hx$, $h\in D$, $x\notin Z$, an alternating path frees $h$. Indeed record, for each added partner, the earlier reachable vertex and the collected vertex giving the addition. Following these predecessors back reaches an unmatched vertex. The intervening matched edges are distinct because partners are distinct. Reassign along the path, match $h$ to $x$, add $x$ to $U$ and finish querying the enlarged $Z$ internally. Repeat.

All choices use only labels of known positive endpoints and their internal data, apart from the scans themselves. Fix deterministic tie breaking by the inherited orders. There are at most $`|H|`$ successful rounds since each increases the size of the matching. Thus $`|Z|\le 2|H|\le4k`$.

## Swapping in the necessary rows

At termination let $B=H\setminus D$ and let $I$ consist of the members of $U$ matched to $B$. Every vertex of $B$ is matched. Every known positive edge touching $I$ goes to $B$ by closure, since there are no positives between vertices outside $H$. The pairs between $I$ and their partners are disjoint. Every unread edge meets $B$ since the final scan exhausted $D$ and the other internal pairs are known.

If the known positive graph has no cover of size at most $k$ in $Z$, reject. Otherwise a cover of that size can be chosen containing $B$. Remove its vertices in $B\cup I$ and insert all of $B$. At least $`|B|`$ vertices were removed because the matching pairs had to be covered, and no incident positive at a removed vertex is lost. This is the usual crown exchange for Vertex Cover, as in [Li and Zhu, §2, Lemma 1](https://www.cs.montana.edu/bhz/temp/tcs17.pdf#page=3). The additional point here is which edges can stay unread while finding it.

Choose such a cover $A$ by a fixed rule on $Z$. It covers all positive and unread pairs. Conversely, if $F$ had a cover of size at most $k$, its positive subgraph could not trigger rejection. The resulting rule sets the coefficient of each character to zero if its edges require more than $k$ vertices, and to the row-law expectation otherwise.

## Record probabilities

For a fixed list of positive replies, the matching and each reachable set are fixed, including the successive stops at new positives. At each scan, simulate all nonrecorded replies as negative. For an ordinary pool label going through this simulation, its possible specified coins are only on edges to the original distinguished set. Whether such a coin is inspected is determined by its priority relative to the recorded stops, whether it was inspected earlier, and whether the other endpoint is being scanned. None depends on a second ordinary label. A failed reply never changes reachability or starts another round. Internal queries on each enlarged $Z$ are all between recorded labels. Conversely these replies suffice by replay of the rounds. When copies repeat in the auxiliary counting experiment, no ordinary label equals a recorded label, so comparisons with the stopping priorities have no ties.

Thus the reservation and failed-query product argument in [the averaging lemma](averaging.md#summing-the-records-of-positive-queries) applies with $K=k$ and $`|Z|\le4k`$. The bound in its (1) now has constant

```math
A'_k=4(m+1)6^k(k!)^2[2(k+1)]^{4k}.
```

This upgrade uses no approximation or cost for a cover enumeration in the column expansion. The computation of a cover is solely part of the specification of the dual and can be performed by exhaustive enumeration.

## Repricing the block

Take $`k=\lfloor L/2-2\log_2 L\rfloor`$, $`d=k+\lceil\log_2(2k+1)\rceil`$ and $`m=2^d`$. Then $`m^2=o(n)`$, and $`\log_2 A'_k=O(k\log k)`$. The two estimates of [the peak proof](peak.md#the-peak-on-actual-columns) still apply with $b=2(k+1)$. In particular the logarithm of the nontrivial large term in (2) there is at most

```math
-k(L-d)+O(k\log k+L)=-L^2/4+O(L\log L).
```

This proves the stated improvement conditional only on the preceding hand arguments. The coefficient gap to the reviewed upper exponent $1/2$ remains.

[Exact controls](fresh.py) compare the resulting cover with exhaustive minimum cover size on all 32,768 edge sets on six labels, running the scans without early rejection. In 3,510 cases a previous match is reassigned. In 1,670 cases some comparisons remain unread. A further 1,600 tests on two varying slots include duplicate labels and check that their queried edges to distinguished labels are determined separately. Run `python3 -B fresh.py` in this directory.
