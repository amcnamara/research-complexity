# Between the bottom of one map and the top of another

For the [equal groups](selector.md#parameters-and-promise), let $`Q_i`$ be the host cube of all input words of map $`\pi_i`$, with bottom $`a_i=\pi_i(0)`$, top $`b_i=\pi_i(1)`$ and free positions $`V_i`$. Put $`x_i(Z)=Z|_{V_i}`$ in source order. Every group has $`h\ge2`$ four-regular blocks of the same order $n$. Allow both choices of projection on each layout. Neither edge-disjointness nor distinct variable sites between maps are needed. The following is a property of the **specific** [constants](https://github.com/amcnamara/research-complexity/blob/33e9dac33a3c8a444db4a7df096662c8421acf18/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-shared-binary/fit.md#projection-on-the-guest), including the address zero on unused incidences.

```math
 a_i\le Z\le b_j
 \quad\Longrightarrow\quad
 T(Z)=T(\pi_i(x_i(Z)))=W-M+|x_i(Z)|.                        \qquad (8)
```

In particular, upward padding of an image until it is below some possibly different top does not produce extra counts outside the first image's free coordinates. This gives a common rule on overlapping cones, where the circuit gets no name of a map.

## Fixed local types

At the **top** of a map consider the effective subgraph of the subdivision. In OR keep the whole subdivision. In AND retain the block paths, data and unit trees and their attachments, omitting the top tree and the paths linking it to the unit roots. Ignore all unused edges of the host. The vertices of the effective subgraph have just the following types.

| Type | Nonempty enabled subsets of the incident edges | Empty tuple |
|---|---|---|
| Internal tuple path site | The triple | Yes |
| Even branch of a tree | The three pairs on its three edges | Yes |
| Odd root | Two singletons, one per edge | No |
| Ordinary degree-two vertex | The pair | Yes |

Here an odd root means the top root for OR or one of the unit roots for AND. At the **bottom**, only the ordinary pairs at the first sites disappear. Outside the effective subgraph the empty tuple is enabled. Even if equality is used down subdivision paths of forced-zero links in AND, each such interior point adds at most one pair. It supplies none of the first three types. In particular at every effective vertex, the union of all enabled nonempty subsets at the top is exactly its set of effective edges, with **both** endpoints of every effective edge in this subgraph.

Suppose $`a_i\le b_j`$. The odd roots agree, including their two incident choices. Indeed, the empty tuple is missing only there, and a singleton can only be enabled there. The two conditions give both inclusions. Hence the modes agree since $`h\ge2`$. The triples agree by inclusion and their fixed count $h(32n+16)$. The even branches also agree with their exact edge sets. Three pairs on a triple of edges force the same three pairs in the upper word. The counts agree because a full binary tree with $`l\ge2`$ leaves has $l-2$ internal nonroot vertices. In a four-regular block each of the $4n$ data trees has sixteen leaves, the unit tree has sixteen, and the top tree has $h$ for the group. Thus the even branch count is $h(56n+14)$ in AND, with $h+(h-2)$ additional branches in OR.

## No alternative around a missing pair

Every walk counted from a triple in (1) follows a chain between two of the first three types, with pair vertices internally. In the top word of $i$ an internal-path direction towards another triple stops at that triple with no success. Each exterior direction reaches an even branch or odd root. The two end directions first go through the respective end sites. Along any of these chains there is **at most one** pair lost at the bottom, since the first branch or odd root on the tree side intervenes before any other tuple path. In particular a chain with a missing pair runs from one triple to a tree branch or an odd root.

Every fixed pair on such a chain in $`a_i`$ remains exactly that pair in $`b_j`$. The first three types have already matched everywhere. To see what happens at a potentially missing pair vertex $u$, start from both ends of its chain. The first edge from each end belongs to the effective subgraph of $j$, by the agreement of types and edge sets. Its other endpoint is effective in $j$ too. At each successive internal vertex before $u$, the known pair is enabled and the two edges are effective. Induction from both ends forces **both** prescribed edges at $u$ to be effective in $j$. Since $u$ is none of the first three types, its unique pair at $`b_j`$ is exactly the missing pair of $i$. This argument uses no propagation through an unforced interior of an omitted link.

Between $`a_i`$ and $`b_j`$ the same triple starts are therefore present, and the only possible change on a walk before its success or stop is the bit of $`V_i`$ at that first site. This gives (8). The analysis allows different drawings of the chains, including different choices of the first site when one drawing puts a subdivision point in the place where the other tests an input.

## Consequence even away from individual cubes

If a positive row of [the list comparison](mixed.md) is only above a bottom and below some top, it need not be a literal image. Assign it to one such lower map $i$. Replace it by $`\pi_i(x_i(Z))\le Z`$. This preserves its score by (8) and preserves validity of each directed label that is still used. A directed difference must still exist for the proof of (5) to apply. This last point is automatic if the original row dominates a positive image of $i$, since its replacement then also dominates that image and is legal. Hence (5) applies to rows in the upward closures of projected positives that lie below some map top, allowing the top to depend on the row.

For the joint test with columns in the downward closures of $N$ images, the upper condition on a row can even be dropped at cost $`\ell N`$ in the order bound. If some row $A$ is below no top, choose for each top a position present in $A$ and absent at that top. Every column misses at least one of these positions. For every source vertex one can choose a flat column with just that vertex defective on the given row. Thus the union of the $N$ lists must contain every source vertex and $`t\le\ell N`$. With the two modes on all $b$ groups this is $`O_\ell(\log v)`$.

This extra argument assumes equal profiles of the stated kind. The score identity **on** the individual cubes and the arbitrary-column result (5) on those cubes require no such restriction on the whole family.
