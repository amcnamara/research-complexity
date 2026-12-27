# A common layout for the smaller binary blocks

Both projections do fit at a smaller scale. On **every** sufficiently large simple $v$-vertex host of maximum degree $`\Delta`$ and edge expansion at least $`\alpha\gt0`$, take any list of connected simple two-address source graphs $`G_i`$, with arbitrary odd charges. Write $`d_u`$ for a source degree. Choose one vertex $`z_i`$ per block. Define

```math
W=\sum_i\sum_{u\in V(G_i)}2^{d_u}(d_u+\mathbf 1_{u=z_i}).
```

If $`13W\le\gamma v/\log_2 v`$ with $`\gamma=\gamma(\Delta,\alpha)\gt0`$ as in [the minor theorem](https://arxiv.org/pdf/1901.09349v2#page=3), the same subdivision in the host implements **either** the partial OR or the partial AND of the full binary closures. The two maps have different constants. Each source port goes to just one host port, in the same position for both. This is a direct variant of the [common charge tree](https://github.com/amcnamara/research-complexity/blob/60de8f6c624eb7fd450db1a1a07b83c8b1d8a19e/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-global/projection.md#projecting-the-blocks) and [separate block test](https://github.com/amcnamara/research-complexity/blob/412aac754b4b12c3178fad13e1deec8530644a1c/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-circuit/descent.md#a-fixed-projection). Splitting every tuple into a path permits arbitrary source degree. The cost includes its full port count.

For the proof use singleton charge at $`z_i`$ in each block. Changing from any other odd charge leaves the column words unchanged as a set. Add to both table cells on each edge the same bit of a fixed edge word whose boundary is the even difference of charges. Rows are unchanged.

## Layout

For every tuple at $u$ make one path on $`d_u+\mathbf 1_{u=z_i}`$ vertices. Each of its vertices has a single exterior link, one for each incident edge and one extra at the distinguished vertex. A connected one-vertex graph has a path on one vertex.

1. Give a link for an incident edge the label consisting of block, edge and the tuple's address bit there. For each label put a rooted full binary tree with one leaf per link of that label. Join the links to their assigned leaves. Call it a data tree.
2. Within each block attach all extra links in the same way to one unit tree. Denote its root by $`o_i`$.
3. Make one top tree with $r$ leaves. Link each $`o_i`$ to its own leaf. The root of this tree is $o$. A tree with one leaf consists just of its root.

The guest is simple and subcubic. Paths have $W$ vertices and the data and unit trees have $W$ leaves in all, hence fewer than $2W$ vertices. The top tree uses at most $`2r\le 2W`$ more vertices. Order plus edge count is at most $`(5/2)5W\le13W`$. The minor theorem and the median construction in [the rank proof](rank.md#entering-at-an-arbitrary-singleton) give a subdivision. Use one such subdivision for both maps.

## Projection on the guest

* At each path vertex enable the all-zero tuple. Enable the all-one tuple at the **first** vertex exactly by the corresponding source port and always enable it at the other path vertices. Disable every other tuple.
* At data trees enable precisely even-weight tuples. For OR apply this same rule to the unit and top trees except that $o$ requires odd weight.
* For AND set the links from the top tree to the unit trees to zero at both ends, and require all top-tree addresses zero. Unit trees require even weight except that each $`o_i`$ requires odd weight on its remaining edges.

**Positives.** In OR take one positive block. In AND take all the blocks. For each such block choose a coherent row contained in its word. Set all path incidences of the selected tuples to one and the others to zero. Each selected data label then has exactly two active links at its two selected endpoints. Join their leaves by the tree path. Unused data trees are zero. In the unit tree route the unique active extra link to $`o_i`$. In OR continue to $o$ through the corresponding top link and path. In AND stop at each $`o_i`$. All unspecified addresses are zero. Each vertex uses an enabled tuple. This gives one coherent row even if the unselected OR words are arbitrary.

**Negatives.** First describe a guest column with an effective singleton charge. For OR the singleton is $o$ and every block is tested. For AND it is $`o_i`$ for one chosen negative block, the only tested block. Use tables $(0,b)$, calling $b$ the slope.

* In a tested block take a Bob column covering its word. Put the indicated table cell on the slope of every edge and exterior link of each data tree. Unit trees and their extra links carry slope one. In OR continue slope one over all top links and the top tree. In AND use zero on all top links, all top-tree edges and all edges of the untested blocks. At an untested root an odd tuple evaluates to zero as required by its zero effective charge.
* On each tuple path let $`b_1,\ldots,b_a`$ be the slopes of the exterior links in order. On path edge $j$ between sites $j$ and $j+1$ put $`\sum_{\ell\gt j}b_\ell`$ modulo two. All-zero tuples evaluate to zero everywhere. All-one tuples evaluate to zero after the first site. At the first site the all-one value is $`\sum_j b_j`$. In a tested block, when this port is enabled, its source tuple satisfies the incident table equation. The extra one at $`z_i`$ therefore makes this sum zero. In an untested block all slopes are zero.

At the trees the enabled tuples have the required parity under the assigned common slope, ignoring forced-zero links. In particular the OR construction gives one column for **all** negative blocks simultaneously. Every enabled tuple is covered, regardless of membership in any row.

## Host and cost

At subdivision representatives use the indicated rule on used incidences. At interior path points enforce equality of the two path addresses. Require zero on every unused incidence, including at vertices outside the model. A coherent guest row repeats each address to give a host row. Repeat each guest table down its path and put zero on unused edges. The two equal addresses at an interior point contribute twice and cancel. Correct the temporary singleton to the host's **original fixed charge** by adding a fixed bit to both cells on each edge, with boundary the difference of the two charge vectors. This changes no enabled input rule. The witness column for AND may use the correction for its own chosen negative block. The OR correction is common. Constants and copies require no physical gates in either projection.

Thus for degree bound $D$ and a sufficiently small $`c=c(\Delta,\alpha,D)`$, **every** list with $`\sum_i n_i\le c v/\log_2 v`$ fits. In particular at $r$ of order $`v/(\log_2 v)^2`$ we can take all $`n_i`$ of order $`\log_2 v`$. They can be four-regular expanders, for example from the [existence argument](https://github.com/amcnamara/research-complexity/blob/051917bbc37d93f6ab199eea2298e612e431ae2a/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-general/hosts.md#one-family-with-three-simultaneous-properties). Under the assumptions of the [checked simultaneous theorem](https://github.com/amcnamara/research-complexity/blob/a5152c21b5bcc4cd3d59f9aecc257d41ff818359/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md), one may instead use copies of that already specified family at these source orders and obtain linear zero-NOT log size **in the block order**. Neither choice calls for a change of the actual comparison host or its charge.

## A sharp control for the communication tests

Even without a DAG lifting premise, at this scale the two **tree** tests used in (6) have sharp worst-host order $`\log_2 v`$ in the minimum over blocks. The upper bound follows by the same averaging as in (17). If $`n_*\ge\log_2 v`$, both $m/L$ and $`m/n_*`$ are $`O(\log_2 v)`$. Otherwise send a smallest row and an answer. In AND this statement concerns the singleton product depth.

For attainability, take the subcubic tuple network inside [the tree lower bound](rank.md#entering-at-an-arbitrary-singleton) for a multiple $t$ of six of order $`\log_2 v`$, with the constant chosen sufficiently small. On its vertex set overlay any simple four-regular graph from the expanding sequence above, counting a common edge once. The resulting simple graph has degree at most seven, fixed positive expansion and order between $`tQ^3`$ and $`4tQ^3`$. The network is already a subgraph. The first-contact proof works at any singleton and forces tree depth at least $t$ for one-bit product and therefore for full two-address search. Use $r$ copies of this graph as the binary blocks. The bound on $W$ fits with the chosen constant. This proves the control for both directions and every host in the projection lemma. Tree depth alone gives no monotone **circuit** lower bound here.
