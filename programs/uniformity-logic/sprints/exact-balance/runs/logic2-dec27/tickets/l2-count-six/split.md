# Splitting just the spare pairs invisible to the row set

COUNT · [joint construction](joint.md) · [separate witness-count error](weights.md) · [replay](split.py)

The [two lifted graphs](https://github.com/amcnamara/research-complexity/blob/c79bfd3fce883c40b62b45dede05fd3202aa8486/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-five/controls.md#why-the-scores-differ) show a change in $`\phi_6`$ preserving the ordinary rank-four record. Here is the exact loss at the **full labelled middle** for a particular local simplification, without having to assume that the simplified contacts come from any graph.

At a fixed root take $`A,B,C,K,H`$ from [the plain proof](plain.md#a-region-with-at-most-two-edges-leaving) and $P$ from [the record test](joint.md#reducing-the-record-tests). Among the spare points $`x\in H`$ select exactly those having two distinct parents $`u,v\in P`$ at distance four in the induced $K$ and with $`|P|\gt2`$. The two occurrences of such a cubic $x$ are in different short-comparison blocks. Replace its parent set $`\{u,v\}`$ by two separate spare contacts with parent sets $`\{u\},\{v\}`$. Leave all other contacts unchanged. Score the same nonempty common-parent condition on the resulting list.

The exact two-ball and every rank-four row set stay unchanged. Each of the two separate contacts has the very same row as the original one, touching only $P$, missing a member of it, and spare. A root at which any split occurs now fails because the two singleton sets are disjoint. A graph can therefore gain middle membership only from **above** the middle. In LOCAL's order-34 pair the short-cycle side drops from twelve successes to ten and the long-cycle side stays at ten.

## A complete classification at order eight

Any split uses a root, at least two first neighbours since the parents do not share one, at least three members of $B$, the cubic $x$, and its extra neighbour $y$. The latter is outside $K$, since $`x\in C`$ and $y$ is outside $B$. At order eight these exhaust the vertices, and no split occurs below that order. Name the root 0, first neighbours 1 and 2, parents 3 and 4 respectively, the third member of $B$ by 5, and $x,y$ by 6 and 7. All three second-layer vertices lie in $P$, hence each has just one first-layer neighbour. Swap sides so that 5 touches 1.

Write two digits for an edge. The forced edges are

```math
 01,\ 02,\ 13,\ 15,\ 24,\ 36,\ 46,\ 67.
```

An edge 12, 34 or 45 would give a shorter path inside $K$ between 3 and 4. No edge from 7 to layer zero or one is possible. The remaining options in bit order from least significant are 35, 37, 47 and 57. Require the degree bound, a neighbour of 5 outside layer one, and a successful vote at 0 before splitting. The four bits give exactly the following cases. For instance if 35 is present then 37 is impossible and one can add neither, one or both of 47 and 57, but 57 alone makes 0 fail. Without 35 one needs 57 and exactly one of 37 and 47.

| Mask | True successes | After splitting |
|---:|---|---|
| 1 | 0, 2, 4 | 2, 4 |
| 5 | 0, 1, 2, 4 | 1, 4 |
| 10 | 0 | none |
| 12 | 0 | none |
| 13 | 0, 2 | none |

The table follows by intersecting the spare parent sets at each mark. [The finite check](split.py) uses both all sixteen masks and a separate pass over all graph classes. Only mask 5 can change middle membership. No graph can enter from above. For counting, forget the root and count this one graph up to relabelling, regardless of how many roots or presentations witness a change.

It consists of the six-cycle in order $`0,1,3,6,4,2`$ with triangles on edges 13 and 46 separated by edge 36. The automorphism group has order two. The two triangles can be interchanged. Within each triangle the vertex of degree two, the vertex joined directly to the other triangle, and the remaining vertex are distinct roles. This also determines the two vertices outside the triangles. The interchange swaps 0 with 2, 1 with 4, 3 with 6 and 5 with 7. Thus

```math
 [z^4](P_8-P_8^{\mathrm{split}})=8!/2=20\,160.
```

The [true middle](weights.md#no-filter-on-the-hosts) is 798,840 and the split middle is 778,680. This test concerns deleting information at the **original** record step. A procedure with other short comparisons after contraction might still recover those contacts. In particular the two triangles here can be shortened. This loss is separate from counting covering choices with multiplicity and from deleting length-six terms for the older rank-four sentence. It is no obstruction to the region algorithm.
