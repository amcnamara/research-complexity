# Removing the pentagon restriction

WIDTH · [realization](../../../../../../OBLIGATIONS.md) · candidate hand proof

**Theorem.** Every balanced input of girth at least five and without leaves for a fixed Boolean combination of ordinary rank-four two-name singleton votes and $`\phi_7`$ admits a simple subcubic balanced witness of the same order and computably bounded component size. Isolates are allowed. This removes the restriction on consecutive degree-two corners in [the four-exit result](four.md). As there, the output can leave the input class. This proof is for exact half, without simultaneous preservation of the individual votes.

## The private mark and the three exits

Use [the one-sided criterion](balance.md), including the eight [majority examples](cubic.md). Only the case of small lists with just one sign of nonzero totals remains. Take a minimal cover of the dangerous true roots lacking nonsimple witnesses by simple seven-cycles as in [the cover test](proof.md). Each selected cycle has a private such root, where the cycle witnesses and no other **selected** cycle witnesses.

Start with the projection of [the four-exit proof](four.md), including the low-degree passes. The comparisons we will keep are the original simple cycles through length five, every original exceptional comparison and all selected seven-cycles. At this girth an exceptional comparison is a six-cycle between two branches. A saturated triple gives each of the three pairs of its paths. We include all three comparisons. Each branch has its own first-layer point by the triangle and square bans. These are the only six-cycle requirements here. The initial projection is allowed to fail on selected seven-cycles at this stage.

Consider a selected cycle $Z$ whose image does not already cancel. Use a private root $r$. The four-exit analysis leaves only a BC label with the vertices of letter B forming one or more disjoint edges. Indeed any longer path or a case protected by a shorter comparison would already suffice. Take one such edge and write the resulting pentagon as

```math
 D=(r,a,b,c,d,r),\qquad \deg b=\deg c=2 .
```

Each of $a,d$ is a first-layer parent. If both first steps of $Z$ belong to $D$, they contract in the preliminary three-exit operation and we are done. Otherwise use symmetry to take them towards $a$ and a third neighbour $s$ of $r$. They cannot both use the same branch. Write $t$ for the next point after $a$ on $Z$, necessarily of letter C. Thus $Z$ uses $`s,r,a,t`$ consecutively, in one orientation.

The pentagon $D$ collapses to a point in the preliminary contraction. It must have three exits, for otherwise it yields a degree at most two on the surviving cycle and a further shortening. More explicitly, if the preliminary block enlarged $D$ it would use at least two exits of $D$ by bridgelessness, thus at least one of $rs,at$ in addition to $ra$. If a degree-two image on the remaining six-cycle belongs to a four-exit piece, both its edges are covered there and the two-step segment reduces to length at most one. Otherwise the low-degree pass shortens it. The same argument shows that a degree-two point elsewhere on the surviving cycle suffices to finish. Write $z$ for the outside neighbour of $d$. It too has letter C. Otherwise another B-letter edge uses a child of $s$ and one of $d$, since $a$ has both children accounted for. This gives a second overlapping three-exit pentagon and the preliminary contraction shortens both first steps.

In short, $D$ has exactly the exits $`rs,at,dz`$ with distinct exterior ends, called respectively the first, second and third exits below. Every child of $s$ has letter C as well. All these assertions concern the original graph. In particular $s$ cannot touch $t$ or $z$ by the square ban, and $t,z$ are not adjacent. The relevant property of the letter C is that leaving that point away from its first-layer parent necessarily leads into the third layer.

## What can use the exits?

Every simple cycle using one exit of $D$ uses exactly two by parity. Its interior segment is one of the two arcs of the pentagon. A selected seven-cycle using the first exit and either other exit must use the single edge from $r$ inside the pentagon. The long arc would leave just one edge between $s$ and $t$ or $z$, impossible. With the single edge it witnesses at $r$, since both three-step arcs have gone via children of letter C. So by privacy this can only be $Z$.

For the second and third exits the two interior arcs have lengths two and three. A selected seven-cycle using the length-two arc would again witness at $r$, so none does. With the length-three arc it uses a path of length two from $t$ to $z$ outside. Similarly, no cycle of length at most five can use any exit. With the first exit this would require a path of length at most two from $s$ to $t$ or $z$ outside, putting a neighbour of the latter in layer two in the length-two case. With the second and third it would require $t,z$ equal or adjacent. A six-cycle via the second and third exits is possible only via the length-two interior arc with a two-edge path outside from $t$ to $z$.

Consequently any other requirement using the second exit must be a six-cycle via the first and second, or provide a two-edge path $`t,h,z`$ outside $D$. In the latter event $D$ with the path $`a,t,h,z,d`$ forms a bridgeless piece with at most four free incidences. It has eight vertices and nine edges, with two degree-two points. This piece contains $at$. We will use it together with a piece containing $rs$. It need not by itself save both steps.

For clarity about this last operation, if intersecting four-exit pieces of size at most eleven together contain the three-edge segment $`s,r,a,t`$ of $Z$, the **whole segment** reduces to length at most one. In the preliminary contraction the pieces each continue as covered pieces or points. They still meet. Thus the segment is a covered walk of length at most three in a single overlap component, to which the layer grouping of [the lemma](four.md#compressing-four-exit-pieces) applies. All later substitutions preserve the resulting cancellation of $Z$ by the through-five requirement.

## Six-cycles at the first exit

Write any required six-cycle via the first and second exits as

```math
 (r,a,t,x,v,s,r).
```

Here $v$ is a child of $s$. With the first and third exits interchange $`(a,t)`$ and $`(d,z)`$. The two cycles are analyzed by the same rule unless indicated.

* If any vertex of the six-cycle has degree two, its union with $D$ has nine vertices, ten edges and at least three degree-two vertices. It is a bridgeless piece with at most four free incidences. This contains $rs$ and the other exit used. In particular a covering pair with a spare edge is accounted for since its mark has degree two.
* Otherwise this required comparison can only be from three internally disjoint paths of length three, a saturated triple. Its endpoints are opposite on the displayed cycle. They cannot be $a,v$ since the third path would have to start $`a,b,c,d`$, ending at $d$.
* If the endpoints are $r,x$, the third path goes $`r,d,z,x`$. It cannot use the degree-two points of $D$ since $x$ is outside. The union of $D$ with the three paths has ten vertices and twelve edges, with $b,c$ of degree two. It is a bridgeless four-exit piece containing **all** the exits. This argument also works after the interchange.
* If the endpoints are $s,t$, the two paths other than $`s,r,a,t`$ use both outside neighbours of $t$ and both children of $s$. In particular the third-layer endpoint of the witnessing path via $`r,a,t`$ on $Z$ also has a path of length three via $s$. Use that path instead. The same lateral edge now has a nonsimple witness at $r$, contrary to its selection.

We have proved that **no** required six-cycle can use the first and second exits together in the unresolved case. Every other requirement using the first exit is therefore a six-cycle using the third as well. For this other angle, the interchanged last case, a triple between $s$ and $z$, must still be checked. Both neighbours of $z$ other than $d$ are then adjacent to children of $s$. If the second exit also has a competing requirement, we have the path $`t,h,z`$ found above. Thus $h$ is adjacent to a child $v$ of $s$. This gives the three paths

```math
 r,a,t,h\qquad r,d,z,h\qquad r,s,v,h .
```

They give the very same ten-vertex piece already counted. If instead the six-cycle via the first and third had a degree-two vertex, its nine-vertex piece and the eight-vertex piece from $`t,h,z`$ intersect on $D$ and together contain $`s,r,a,t`$. Both alternatives would cancel $Z$.

## Simultaneous edits

It follows that for every unresolved $Z$ either $rs$ or $at$ lies on **no other** selected cycle, on no simple cycle of length at most five and on no exceptional comparison. Choose such an original edge. Replace its image by the current image of the complementary path on $Z$ with the same endpoints, using the inverse for reversal. Do this simultaneously, since no other requirement uses the chosen edge. This multiplies the edge-length bound by at most six and changes neither target degree nor fibres. All old returns through five remain protected by splitting into simple cycles and retracings. All exceptional comparisons are kept. All selected cycles now cancel. This proves the one-sided hypothesis and hence the theorem.

The private-root argument concerns just the chosen cycles. It does not require the absence of additional unchosen seven-cycles or the preservation of all their shorter contacts beyond the ordinary rank-four requirements.
