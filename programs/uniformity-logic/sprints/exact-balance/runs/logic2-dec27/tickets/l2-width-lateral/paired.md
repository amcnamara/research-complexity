# When the two triangle corners need different witnesses

WIDTH · [realization](../../../../../../OBLIGATIONS.md) · candidate hand proof

Continue with cubic live inputs and the [triangle reduction](triangle.md). Call a triangle **paired** if two different corners each have the remaining dangerous configuration there, with the **same** pentagon using their common edge. Vertices outside the triangle and pentagon on the two witnessing seven-cycles need not be distinct.

**Theorem.** For each fixed Boolean combination there is an effective absolute separation bound $b$ such that every balanced cubic live input with distinct paired triangles at distance greater than $b$ has an unrestricted balanced witness at the prescribed order with computably bounded component sizes. Here distance between triangles is the minimum vertex distance. Arbitrary other triangles, pentagons, and encounters between them are allowed. As before, isolates are allowed. In the [quantitative estimates](groups.md) it suffices to keep only marks on paired triangles within $b$ of **another** paired triangle.

The proof has two steps. For one request at a triangle we choose the split of a four-exit union. For two we need a new map, and we must allow the outside paths to meet one another. Only the second step uses separation.

## Choosing sides

Use the notation of [the reduction](triangle.md#the-root-is-on-a-triangle). Use one witness per remaining dangerous mark. The chosen segment at $r$ is $`v,s,r,a,t`$. Write $J$ for the triangle $D$ together with the pentagon $`r,s,w,z,d`$. This is a four-exit piece. Make the preliminary three-exit contractions as in [the four-exit proof](four.md#keeping-the-original-short-returns), calling the block of $D$ by the name $U$. For any still unresolved request $U=D$, since any enlargement consumes two exits of $D$. The edge $ra$ has contracted, so a single additional shortening suffices.

Consider the four-exit overlap union containing the image of $J$. The image of $`s,r,a,t`$ after the preliminary step uses the square edge $sU$ followed by $Ut$. If either continuing edge $vs$ or $Ut$ is covered in this union, two consecutive steps lie in the covered part and shorten under the four-exit construction. This also holds if either has already collapsed. In the remaining case $U,s$ each carry a free incidence. We request that they go to the same side.

Here are details guaranteeing the square description in the remaining case. The vertex $s$ cannot have entered a preliminary nonsingleton block, for such a block avoiding $r$ would use $sv$. If either $w$ or $z$ enters one, the two enter the same block since $s,D$ are unavailable and they have just one outside port apiece. This block extends outside $J$ and meets $J$, so the union of the two subgraphs has at most three exits by the overlap count. The preliminary block itself has at most three exits by that count in the three-exit stage. Thus the image of $J$ has at most three free incidences. With two of them free in the whole overlap union it cannot be properly enlarged there. A new vertex would require two crossing edges, and any extra internal edge would use two incidences. Hence it collapses completely under the small-union rule. We may therefore take $s,w,z$ all singleton and the square $`U,s,w,z,U`$ intact.

A request is now on an adjacent pair of free vertices. The centre $U$ is a triangle block, the other endpoint a singleton. At $s$ the second covered neighbour is the singleton $w$, so no distinct request can share $s$. At $U$ the covered neighbours are just $s,z$. A second request sharing $U$ must use the same square, or the two different fourth vertices would give three common neighbours of $s,z$ in the covered union, contrary to their being free at the requested ends. More explicitly, a request at $z$ requires it to be free, leaving it and $s$ each just two covered incidences, one already used at $U$. A duplicate at $s$ likewise has no choice. The two distinct requests require both original corners $r,d$, as the exit at each specifies its corner. In this case $U,s,z$ are all free in the overlap union. It must be the single square, since the square itself now has at most one other incidence available for enlargement.

* At a bounded union with four exits and disjoint requests split off any one requested pair as a side of two vertices. The remaining side is connected, since there are just two edges to it and each component requires two by bridgelessness. The two free incidences on each side are at distinct vertices. Thus all requests are met and the additional incident-contraction property holds. Use the old split when there are no requests.
* At a long union group the layers [away from free incidences](leaves.md#realizing-the-pairs), using intervals of 8 to 63 layers. This keeps adjacent requested pairs together. The incident-contraction or common-neighbour-image property from [the four-exit proof](four.md#compressing-four-exit-pieces) only needs these lower and upper size bounds and the connected sides of cuts. Use the bounded case below 64 layers.
* Leave a square with two distinct requests **unchanged** at this stage, including all four of its vertices.

Simplify to a simple graph $H$. In the last case write $t$ for the image of the remaining external neighbour of $U$. The two desired returns in $H$ have length at most six. All other previously established shortenings using four-exit pieces still work. In detail, the only omitted compression is on one square. Any original four-exit piece using edges there has image contained in the square, since otherwise it enlarges the overlap union. A simple seven-cycle still needing two steps of saving that meets this square can be checked as follows.

* If it meets $U$, the old cycle used a triangle edge. If the dangerous mark itself was on this triangle, the [triangle-root analysis](triangle.md#the-root-is-on-a-triangle) still applies. An old four-exit piece forcing the second loss by covering two consecutive steps there must either extend the square or use a two-step segment of the square. In particular the extra two-edge path via the **chosen** child would require the angle $`U,s,w`$. We only need the previously chosen witness at each marked corner. At the two requesting corners these have already been specified. At the third corner $a$ the only witness requiring attention would have to use $at$ as well as a triangle step. Every four-exit test at a triangle corner in that proof includes the exit at the marked corner itself. Thus for $a$ the extra piece could not be contained in the square, since $Ut$ is free. A further request from $a$ likewise needs that exit in a square. A witness using two triangle steps already shortens twice.
* At a dangerous mark **off** its triangle the proof in [the preceding note](triangle.md#the-root-belongs-to-no-triangle) used only three-exit pieces and a possible low-degree shortening. This includes marks off every triangle even when the seven-cycle itself meets a triangle.
* For a mark on another triangle needing a second loss through a four-exit piece at that triangle, that piece contains the other triangle and two of its exits. Its image cannot be confined to the square, whose only nonsingleton block is $U$. If one of those exits already contracted it has its second loss. This argument only concerns a piece providing a second loss **at that mark**.

## Two requests

For each such square we have two returns, using $`t,U,s`$ and $`t,U,z`$ respectively. We can perform the following maps at any set of these centres with pairwise disjoint radius-four balls in $H$. Each map replaces a bounded set of vertices by a bounded number of vertices, every edge becoming a point or an edge. Keep every other edge between images and simplify. We will give the free-incidence counts for subcubic degree, including any unused edges inside each set.

Ignore a return if it has already shortened to five, is nonsimple or has a chord. A chord splits a six-cycle into returns through five. If at most one remains, contract two opposite edges of the square including the requested one, if any. If there are none one can also just do nothing.

Otherwise write the paths in the two simple six-cycles as

```math
 s,L_1,L_2,L_3,t,\qquad z,R_1,R_2,R_3,t.
```

They avoid the rest of the square. Indeed an occurrence of $z$ on the first path would give the chord $Uz$. An occurrence of $w$ could only be next to $s$ to avoid a chord, whereas $`L_1`$ is the image of the other child $v$ and $w$ is a singleton. The reflected argument is identical.

If $`L_i=R_j`$ with $i\lt j$, the first cycle already follows from returns through five. Switch to the shorter suffix of the other path. This reduces the cycle length, and the comparison of the two suffixes has length $`8-i-j\le5`$. Reflect for $i\gt j$. Thus one can again use just the single requested edge if an unequal-index coincidence occurs. If $`L_1=R_1`$, take the complete bipartite piece with sides $`\{s,z\}`$ and $`\{U,w,L_1\}`$ and contract it. There are at most three free incidences and both cycles shorten. If the second interior points coincide while the first do not, their next neighbours must agree by degree, having excluded unequal-index coincidences. This leaves the following cases.

**Disjoint interiors.** Send the vertices to the indicated positions of a five-vertex path in order.

| Position | Vertices | Maximum free incidences |
| --- | --- | ---: |
| $-2$ | $`L_1,L_2`$ | 2 |
| $-1$ | $`s,L_3`$ | 1 |
| $0$ | $`U,w,t`$ | 1 |
| $1$ | $`z,R_3`$ | 1 |
| $2$ | $`R_1,R_2`$ | 2 |

All listed edges go to a step or a point, and both turns now cancel. This is why it can help to include vertices outside the square. On the square alone three requested free ends cannot all be sent to one side of a two-plus-two split.

**Two common interior points.** Write $`p=L_2=R_2`$ and $`q=L_3=R_3`$. Use a three-vertex path with consecutive blocks

```math
 \{s,w,L_1\},\quad \{U,z,p,R_1\},\quad \{t,q\}.
```

There are at most two, one and two unused incidences respectively. Each listed vertex has an incident contraction. Both cycles cancel.

**One common last interior point.** Write $`p=L_3=R_3`$. A first option is a three-leaf star with centre block $`\{U,s,z,p\}`$ and tip blocks
$`\{L_1,L_2\}`$, $`\{R_1,R_2\}`$ and $`\{w,t\}`$. There are at most two free incidences per tip and none at the centre. Again both cycles cancel. One terminal check at $w$ may require changing this option, as follows.

## Old six-step comparisons

All these maps precede the low-degree passes and rank-four projection. They preserve previously achieved shortenings. In a cubic live graph it suffices at this stage to check saturated triples. Indeed the active first layer has three vertices. If it contains a triangle edge, that triangle contracts a chosen first step of any covering pair as the pair uses distinct first steps. Without such an edge the argument in [the preceding note](triangle.md#the-root-belongs-to-no-triangle) gives at least three members of $P$ unless a complete bipartite piece already shortened the comparison. Thus we need check only saturated triples **still unresolved**.

Before our new maps an unresolved saturated terminal has all its neighbours used by the three arms and is a singleton. Indeed the preliminary contraction at that terminal would shorten an arm. In a four-exit piece either an arm contracts or all penultimate images agree. Both situations settle all comparisons through five. The reserved squares did not move. A terminal directly adjacent to a triangle cannot be unresolved. The arm via that neighbour must go through a triangle edge in the next step, unless the terminal itself lies in the triangle, in which case an incident step already contracts. In particular $s,z$ cannot be such terminals, and neither can $t$. For $t$ this uses that an unresolved terminal there would be a singleton, the original neighbour of $a$.

We need one of the following at each remaining terminal.

* One of the arm edges contracts or all penultimate images coincide.
* The images of its penultimate points exhaust its new neighbours.

Indeed in the second case the ordinary projection still applies by the [saturated-contact argument](four.md#keeping-the-original-short-returns). If a shortening or shortcut appears all paths agree through five. Otherwise the contact remains saturated at distance three and is handled by that argument, also when some parents merge. An additional low-degree pass uses connected fibres and so cannot absorb a terminal without contracting an incident step.

The single-edge choice on a square and the complete bipartite contraction give incident contractions. In the five-vertex path the only points requiring inspection apart from $s,z$ are $`w,L_3,R_3`$. Each sees the two path neighbours of its image, and the only possible remaining port at that image is its own spare incidence. In the three-vertex path all vertices have an incident contraction. In the star the first two tips have internal contractions, $U,s,z$ have contractions, and $p$ sees all three tips. This leaves only $w$ to check, since $t$ was excluded.

Assume a comparison is still at risk at $w$ for the star. In $H$ the three length-three arms run out from $w$ to a common mark $x$. No arm may go via $U$, because entering the old triangle on a through route uses a contracted edge. More explicitly, $U$ is precisely that old triangle, and a third-layer route using a triangle vertex internally must use a triangle edge. The two arms via $s,z$ must therefore continue to $`L_1,R_1`$ respectively. The final step of either of these two arms cannot go to $`L_2,R_2`$ on its own side since that step contracts under the star. We have a path $`L_1,x,R_1`$ and the third arm $`w,h,k,x`$.

Let $B$ denote the square with both six-cycles, using only the listed edges, so there are six free incidences, one each at $`w,t,L_1,L_2,R_1,R_2`$. If $B$ has a chord in $H$, add it and use the [small four-exit map](four.md#compressing-four-exit-pieces) on this enlarged bridgeless graph. Its order is bounded and there are at most four free incidences. This gives the incident contractions and cancels the cycles. Otherwise $x$ is outside $B$ by the two steps just examined. Adding the path $`L_1,x,R_1`$ leaves at most five free incidences. If $h$ or $k$ is already in the enlarged graph, a chord or a two-edge attachment now gives at most four. Indeed $h$ is neither $s$ nor $z$ and is new by the chord test and distance three to $x$. If $k$ is old use the two-edge attachment $`w,h,k`$. Apply the same small four-exit map. All attachments preserve bridgelessness.

In the remaining case use the three-vertex path with first block $`\{t,p,L_2\}`$, last block $`\{h,k\}`$, and all other vertices of this enlarged picture in the middle. There is no edge between end blocks among the listed edges. The unused ports occur only at $`t,L_2`$, $`R_2`$ and $`h,k`$, respectively. Each vertex has an incident contraction. This resolves the risk without adding any ordinary requirements. All vertices used in these choices are within four steps of $U$ in $H$, including the extra arm.

For clarity, at a low point formerly needed in a seven-cycle with one other shortening, the same check suffices. Either one of its two edges contracts, both neighbours have the same image, or the new vertex still has degree at most two. In the five-vertex path this follows from the two-neighbour check with the spare port absent. In the star a low $t$ or $w$ sees only the centre. The low-degree passes therefore supply any outstanding shortening.

## Separation and cost

Choose the preceding maps only at centres whose radius-four balls are disjoint from the balls of all other double requests. Use the identity at the other double squares for now. All new assignments are bounded and nonexpanding, even across different sets since external edges are reinstated individually before simplification. Every new block has bounded inverse distance in $H$. Apply the low passes and ordinary projection. All required ordinary returns cancel and dangerous witnesses outside the omitted double requests are protected. In particular the disjointness hypothesis is on the centres **before** these additional maps.

The [inverse distance calculation](localized.md#controlling-the-geometry-of-the-target) works up to $H$. A closed four-exit union without free incidences already maps a component into a path and requires no double request. On the rest write $D_0$ for a uniform common-or-adjacent inverse distance bound. Centres whose radius-four balls meet have their original triangles at distance at most $`9D_0`$. Thus one can take $`b=9D_0`$. The sizes of the maps are independent of the formula. This proves the separated assertion by [the one-sided criterion](balance.md#a-finite-test-for-the-other-case). Otherwise one can pay for the remaining traces as in [the quantitative version](groups.md), with the effective distance bound enlarged to include the new maps. Interactions of overlapping pairs are not resolved by simply performing the path folds independently.
