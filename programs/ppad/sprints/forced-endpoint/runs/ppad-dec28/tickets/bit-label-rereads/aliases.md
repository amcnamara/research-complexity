# The leading cost survives arbitrary numbers of copies

Suppose each old edge is visible in at least one physical coordinate, and any number of other coordinates are literal copies of individual old edges or constants on the legal images. This includes arbitrary reversible [copy padding](padding.md#copies-including-one-high-use-flag) followed by a permutation preserving zero and colour. We show that the [plain lower bounds](plain.md#consequences-for-the-two-graph-constructions) hold with the same leading coefficient and asymptotic loss. Merely checking that the covering number has the same order would not give that coefficient.

We allow an additional class of auxiliary bits, each determined on the images by at most $a$ old edges. Let $P$ count **distinct** auxiliary names read more than once. For each edge $e$ put all physical names copying that bit, including the visible occurrence, in its group. Let $`r_e`$ be the number of reads beyond the first of **each individual name**, summed over the group. Put $`R_L=\sum_e r_e\le R`$. There is no charge to $`r_e`$ for reading many different copies once each. Charge all actual repeats, including those of auxiliaries and constants, in $R$ as usual.

For the same $`B,\delta`$ as [inequality (2)](plain.md#count-block-incidences), the following weaker constants suffice.

```math
(1-\delta)M-2n
\ \le\ (1+\delta)R_L+5aP
+ 52\cdot2^{13}
  \left(\frac{M+2R_L}{B}\log w+2\right).
\qquad (9)
```

In particular, to save a positive fraction of $n$ from the leading reread count at polynomial width on these graphs while keeping all old edge bits visible, one must reread linearly many **distinct** auxiliaries outside the copy groups. Even an arbitrary number of one-use auxiliary checks cannot produce this saving.

## Only some occurrences need marks

Again append skipped reads once. In each edge group designate one read. Mark that read and **all occurrences** of every physical name in that group read at least twice. There are at most $`M+2R_L`$ marks. Partition time into $q$ blocks of at most $B$ marks each, so $`q-1\le(M+2R_L)/B`$. Other positions remain in the computation.

For each edge $e$ let $`D_e`$ be the blocks containing its marks. Join two such blocks if they read the same physical name from the group. Write $`l_e`$ for the size of a spanning forest in this graph. Then

```math
1+l_e\le |D_e|\le1+2r_e,\qquad l_e\le r_e .
```

Indeed, all blocks of a single name with $t$ occurrences can be connected by at most $`t-1`$ links. Doing this for every name preserves the components, which proves the last bound. Different copies never supply a link merely because they are supposed to agree.

## Delete expensive vertices and count their boundary correctly

Flag all edges with $`r_e\ge5`$, and all old edges used by the $P$ repeated auxiliaries. Write $H$ for the number of edges with $`r_e\ge5`$. Delete the set $U$ of both endpoints of all flagged edges in the **count**. At most $`5(H+aP)`$ edges have a deleted endpoint, since the two ends of one edge meet at most five edges in all. Let $`E_0`$ be the edges with no deleted ends and $`E_1`$ those with precisely one. Set $`L_i=\sum_{e\in E_i}l_e`$ for $`i=0,1`$. Then

```math
L_0+L_1+5H\le R_L .
```

For each surviving vertex $v$ take the union of the three or fewer graphs on $`D_e`$ over **all** its incident edges, including $`E_1`$. Write $`s_v`$ for its vertex count, which is at most $`3(1+2\cdot4)=27`$. The component count $`c_v`$ satisfies $`s_v\le c_v+\sum_{e\ni v}l_e`$ since each constituent graph can first be replaced by its spanning forest. If $X$ surviving vertices have $`c_v\ge2`$, this gives

```math
\sum_{v\notin U}s_v\le2n+26X+2L_0+L_1 .
```

Apply the forest condition within each time block just to edges of $`E_0`$ marked there. These are at most $B$ distinct old edges. Summing and using the distinct-block lower bound gives

```math
(1-\delta)(M-5(H+aP)+L_0)
\le (1-\delta)\sum_{e\in E_0}|D_e|
\le\sum_{v\notin U}s_v .
```

Thus $`(1-\delta)M-2n\le (1+\delta)R_L+5aP+26X`$. An edge with just one surviving end contributes to the upper incidence count only once. This is why it can pay for its links even though that edge was dropped from the lower incidence count.

## A splice can fail by inconsistency

Colour all time blocks by independent fair bits. A surviving vertex counted by $X$ has at least two components. The probability that its components are each monochromatic and both colours occur is at least $`2^{-13}`$. Indeed, making each component monochromatic costs $`s_v-c_v\le\sum_{e\ni v}l_e\le12`$ independent equalities, and conditioned on them the probability of using both colours is at least half.

For a fixed colouring, vary the separated left labels except for the [two-label freeze](plain.md#two-colours-of-time-blocks), fixing everything else. Every physically repeated name whose value can change is a copy of an edge at a varied vertex. A repeated auxiliary has all its input edge ends in $U$, so its value cannot change. By construction all occurrences of a changing repeated name have one time colour. Thus two assignments with the same boundary states may be spliced by time colour to give an accepted word.

If their labels differ at a separated vertex, some marked copies at that vertex come from each assignment. After offset correction these values differ. They may even be two copies of the same edge. In that case the word is inconsistent. Otherwise either it is inconsistent somewhere else, or the old left equality fails at the vertex. The frozen pair still excludes the other layer on any consistent word. All possibilities contradict acceptance. This argument does not impose any agreement on one-use auxiliary values.

As before the number separated on each shore is at most $`(q-1)\log w+2`$ for each colouring. Hence $`X\le2^{13}\cdot 2((q-1)\log w+2)`$, proving (9).

For copies and constants alone, $`P=0`$. The width and graph estimates in [the plain proof](plain.md#consequences-for-the-two-graph-constructions) now give its stated lower bounds. For the upper bounds, insert every additional copy next to the first read of its designated visible edge and test agreement there. Check constants once. These additions use a constant number of state bits and no further rereads. They work also in the [short-cycle schedule](plain.md#saving-repeats-by-keeping-short-cycles). The same leading conclusion therefore holds for the original coordinates, their permutations and arbitrary literal copies.
