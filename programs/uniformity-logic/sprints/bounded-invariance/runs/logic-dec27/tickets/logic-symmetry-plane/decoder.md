# Half the starts with planar detours

The supervisor proposed the missing-edge cube, its votes, the candidate tie test and opposite rotations of the two face families. I obtain the predicted transfer. This part concerns the **unembedded** reader. The drawing is needed only for selected positive witnesses.

Use a nonempty finite set of cells, each carrying one of $`q\ge1`$ letters, and two permutations $`P_0,P_1`$. A fixed rule at each cell inspects letters and endpoint equalities of a finite list of words in these permutations and inverses. Put $`k=q+5`$.

**Claim.** There is an effective ordinary first-order sentence using two variable symbols, equality, undirected adjacency and the first singleton $F$. On every simple cubic graph at most half the starts satisfy it. At positive exact half it recovers a rule model, with connected components corresponding and exactly

```math
 C=2+6\big(10(k-1)+18\big)=60k+50
```

vertices per cell. Every model lifts at this cost to a simple bipartite cubic graph attaining half, with the same components. Its planarity follows if the split hub multigraph is planar. We make no general planarity claim about models of an arbitrary rule.

## A unit that fits in an edge strip

Keep the [bipartite arms](https://github.com/amcnamara/research-complexity/blob/b512c71b739c14cd378044118aa6933728576eec/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-bipartite/units.md#cells-with-two-invisible-parts). Two consecutive sites $`p,r`$ have their own edge. The previous detour with that edge subdivides $`K_{3,3}`$ even in the short case. Replace it by one cube for a short unit and two for a long one. In each cube remove the edge from $`z=000`$ to $`w=001`$. Join $p$ to the first $z$, link successive copies by $w$ to $z$, and join the final $w$ to $r$. The removed edge places the terminals on a common face, so the chain can be drawn alongside $pr$. Each copy has the remaining groups

```math
 A=\{010,100\},\quad B=\{011,101\},\quad c=110,\quad v=111 .
```

All names are unary formulas. From a point predicate one can test existence and uniqueness with two variables, compare sets, take Boolean operations and form $`N(S)(y)=\exists x\,(S(x)\land E(x,y))`$. Rebinding inside a unary operand leaves its outer use intact. Sets with a point's name in the following formulas denote singletons. Expand all bounded loops and choices as finite formulas with success conditions. The bound is fixed by the description.

With a named predecessor $a$ and entry $z$, take

```math
 A=N(z)\setminus a,\qquad T=N(A)\setminus z,\qquad U=N(T)\setminus A .
```

Name as $w$ the unique member of $U$ having a neighbor outside $T$. Name $`B=T\cap N(w)`$ and require $`c=T\setminus B`$, $`v=U\setminus w`$ and $`b=N(w)\setminus T`$ to be points. In a genuine copy $`T=B\cup c`$ and $`U=v\cup w`$. Test disjointness of $`a,z,A,c,B,v,w,b`$, and check

```math
 N(z)=a\cup A,\quad N(w)=B\cup b,\quad
 N(c)=A\cup v,\quad N(v)=B\cup c .
```

Each member of $A$ must see both $`z,c`$ with remaining neighbors only in $B$. Each member of $B$ must see both $`w,v`$ with remaining neighbors only in $A$. These are two-variable tests, e.g. containment of neighbor sets and containment of $A$ in $`N(z)\cap N(c)`$. Simplicity and degree three force both pairs to have size two and the leftover edges to form a perfect matching. Either matching gives the required cube. For a second copy continue with $`(w,b)`$ as predecessor and entry. Require final $`b=r`$ and final $w$ the detour neighbor of $r$.

In a short unit pay $`p,z,A,c`$ (five of ten). In a long unit pay $p$ and the entire first copy (nine of eighteen). Orient each unit from its own hub. Each of two hubs $`X,Y`$ has three arms of $k$ units, with the first site adjacent to the hub and each subsequent first site adjacent to the preceding second site. The last second site is the tip. One long unit at index $s$ specifies an arm of code $s$.

| Hub | Internal | Permutation zero | Permutation one |
|---|---|---|---|
| $X$ | $1$ | $2$ outgoing | $3$ outgoing |
| $Y$ | $`6+j`$ | $4$ incoming | $5$ incoming |

Here $`0\le j\lt q`$ is the letter. Join the internal tips, and join each outgoing tip to its matching incoming tip at the image. Pay just $X$ among the hubs. This gives $`C/2`$ eligible points per cell. The graph is simple and cubic, including for fixed points and coincident images. Color all $X$ alike and all $Y$ oppositely. Each tip has its hub color at distance $2k$ down the arm. Every joined pair has opposite colors, and each detour extends the coloring since each copy has terminals in opposite parts. These colors are invisible.

## Site and arm recognition

Grow distance layers $`D_i`$ from any named point by taking successive balls and differences. A vertex continues $h$ steps if it reaches the layer $h$ ahead by increasing steps. Propagate the target layer backwards by taking neighbors and intersecting with each preceding layer. This also names the first steps of such paths.

On the intended graph first retain only sites and hubs. Each complete connection between hubs has length $`4k+1`$ and distinct endpoints. Even parallel connections give no cycle shorter than $`8k+2`$. A nonbacktracking path of length at most $4k$ is uniquely shortest by the cycle bound. Restoring detours leaves core distances intact. An increasing path entering a detour from the core cannot emerge, since the two exits are adjacent.

Distances from $p$ with $pr$ included are as follows. Each pair has one common distance. Reverse the unit and exchange $`z,w`$, $`A,B`$ and $`c,v`$ for distances from $r$.

| Copy | $z$ | $A$ | $c$ | $B$ | $v$ | $w$ |
|---|---:|---:|---:|---:|---:|---:|
| Short | 1 | 2 | 3 | 3 | 4 | 2 |
| Long first | 1 | 2 | 3 | 3 | 4 | 4 |
| Long second | 5 | 4 | 5 | 3 | 4 | 2 |

Each row follows by taking neighbors from the terminals. Equivalently the entries differ by one across every edge and each positive entry has a predecessor. A single damaged cube has diameter three (the missing adjacency has a three-edge alternative and every distance-two pair retains a middle vertex). The short unit has diameter four. The long unit has diameter seven, using at most three steps per cube and one link between them, with the site distances covered by the table. The first $c$ and second $v$ attain seven by either route (three plus one plus three through the link, two plus three plus two via the sites). From any core center use the nearer site as origin for the table and add its distance, since its mate is exactly one layer later. The maximum extra depth is four or five. Only in the long case can one reach five by entering at $z$ from $p$, via $`A,B,w`$ of copy one and $z$ of copy two.

Thus the [old layer tests](https://github.com/amcnamara/research-complexity/blob/b512c71b739c14cd378044118aa6933728576eec/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-bipartite/units.md#reading-distance-layers) still work.

* From a site the unique neighbor failing to reach layer six is its detour neighbor. With a distinct adjacent predecessor, take the remaining neighbor as the next site step.
* From a hub, in layer $`i=2s-1`$ require six further steps possible and some next-layer neighbor reaching $`i+5`$ but failing to reach $`i+6`$ by increasing steps. Only core sites continue six, and on this layer just the first sites of long units pass both tests. Propagate the mark back to layer one. Require empty or singleton for each code and the nonempty sets to partition the neighbors according to one row.
* From a site, take the first positive layer through $2k$ containing a point with a forward neighbor and every forward neighbor continuing five more steps. Require a unique such point there. Detour points cannot pass. Each intervening site has its own forward detour neighbor with less than five steps left. The nearer hub is reached first and both forward core directions work since $`2k+6\le4k`$.

## Recovering an eligible start

Try $`d=0,\ldots,4`$ from $F$. Let $S$ be the part of $`D_d`$ continuing eight steps and $L$ the part of $`D_{d+1}`$ continuing seven. If $S$ is a singleton use it. Otherwise require a unique candidate in

```math
 S\cap N\big(\{y\in L:\exists x\,(S(x)\land\neg E(x,y))\}\big).
```

This uses only unary operations and a test with two variables. In particular the existential witness inside the neighbor test can reuse the outer variable.

For an intended eligible unit start, choose the actual distance to $p$. The table and its reversal give $`d\le4`$ and distance $`d+1`$ to $r$. The eight core steps going back out of $p$ away from $r$ are increasing. From $r$ the same endpoint is nine core steps away by the cycle bound. No route from inside the unit can bypass its two exits. Thus $`p\in S`$, and the first outside neighbor belongs to $L$. Every candidate lies in this unit. A rival cannot continue eight steps inside by the diameter bound, nor go through $p$ in increasing layers. It must use $r$ immediately, so every candidate sees $r$ and a rival has no other next step into $L$. The outside neighbor of $p$ misses every rival. This proves selection even in ties, as formalized from these conditions in [Selector.lean](Selector.lean). Unique continuation alone fails, for example from $c$ in a short unit.

## Local checks and exclusion of false votes

Use the following [cell checks](https://github.com/amcnamara/research-complexity/blob/b512c71b739c14cd378044118aa6933728576eec/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-bipartite/decoder.md#naming-cells) with the new units. Require every point operation to give one point. All data rooted at a point are deterministic.

1. To cross, take the specified first neighbor and then $4k$ site steps. The cell name of an $X$ hub is itself. At $Y$ cross the internal arm for the proposed $X$.
2. At a **weak** $X$, check its table, cross code one and require a distinct $Y$ with its table. Trace all six arms from their own hubs, checking every site and copy, all incidences, unit lengths and the prescribed long indices. Require pairwise disjoint hubs, sites and groups across the entire cell. Record each tip with its further neighbor in that order. The internal records must reverse each other.
3. A **checked** cell is weak. At each external tip start from its further neighbor with the tip as predecessor and take $2k$ site steps. Require the reached hub to belong to a weak cell recovered by its cell name, to have the matching role and to reverse the tip record on the matching arm ($`2,4`$ or $`3,5`$). Require equal cell names or disjoint cell sets in each such comparison. These checks force a whole connection even on a self join. On a checked reverse side the step returns to the original cell, since the detour neighbor is fixed independently of the predecessor and internal crossing recovers the same $X$.
4. A **good** cell is checked, with checked immediate neighbors and checked cells at all prefixes and endpoints of rule walks. Test the rule at this cell. One may check every word through the maximum required length, at least one.
5. Try $F$ as $X$ (one may require all three neighbors to reach layer six), or recover a site by the selector, find its nearer hub and take its cell name. Require a good cell at the resulting $X$ and membership of $F$ in **that same cell's eligible set**.

To see why an erroneous search cannot create extra votes, delete all vertices on four-cycles simultaneously for the proof only. Every vertex of each cube lies on an intact square, for instance one of the two faces with last bit fixed. A cycle using a detour and its exterior must traverse both attachments and at least five edges between the sites. A weak hub survives, since outside the detours its arms stay separate through $2k$ sites. All sites on every complete connection of a checked cell survive, including those of the opposite weak arm. Away from detours a cycle through a site must use the whole path of distinct sites. Thus the checked hubs have residual degree three and these sites degree two.

If two checked cells share a deleted vertex, follow a detour in the first to a site. Until reaching a survivor every neighbor remains in the second cell as well. A shared survivor determines the same checked hub in both cells. A hub has residual degree three, and a site at index $`i\le2k`$ has its own hub $i$ steps away with no competing degree-three point before $`4k+1-i\gt i`$ in the other direction. The opposite hub need not have residual degree three. The table fixes the shared role and internal crossing determines $X$. This verifies the hypotheses of the [overlap argument](https://github.com/amcnamara/research-complexity/blob/b512c71b739c14cd378044118aa6933728576eec/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-bipartite/Overlap.lean) on malformed inputs as well.

For $h$ checked cells, $z$ successes and order $n$ this proves $`2z\le hC\le n`$. Positive equality forces coverage and every eligible vote. Each checked $X$ then votes in its unique cell, so all cells are good. Reciprocal steps give permutations and the rule holds everywhere. Every vertex and edge is accounted for. Each cell is connected internally and the only external edges implement the two permutations. This gives precisely the component correspondence and a global bipartition. Conversely the recovery argument supplies all intended eligible votes on a lift, so equality holds. No part, rotation or external choice is available to the sentence.
