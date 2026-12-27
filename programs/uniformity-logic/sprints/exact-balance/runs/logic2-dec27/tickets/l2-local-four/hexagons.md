# A rank-four vote with large six-cycle supports

LOCAL · [contact criterion](contacts.md) · [finite checks](hexagons.py) · candidate hand proof

Use the same ordinary language and the same unrestricted class of finite simple subcubic graphs. In particular nothing in the decision problem promises girth, minimum degree or a covering map. We use special graphs as inputs to a proposed scoring rule on this class.

**Claim.** There is a fixed sentence for which identical exact histograms of degree-labelled induced radius-two balls give opposite answers to exact half, even with all shorter return data and arbitrary fixed depth unmarked walk trees. The influential six-cycles can occupy an entire connected graph of unbounded treewidth. In the [COUNT signed sum, Sections 1–3](https://github.com/amcnamara/research-complexity/blob/89212843e0a9841a2b66a3abf2ad777ecc45bd9f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count/supports.md), the full edge set has middle coefficient $`+1`$ on these padded examples, for **every** port numbering. This holds for any extension of that local table correct on complete records. There is no need to conjecture what the table does on impossible inputs.

This lowers the rank of the [COUNT heptagon control](https://github.com/amcnamara/research-complexity/blob/89212843e0a9841a2b66a3abf2ad777ecc45bd9f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count/boundary.md#a-nonzero-large-support-at-rank-five) by one. An odd closed walk was convenient there. A closed walk of length six alone would also see backtracking. The test here uses the absence of an outward edge. The argument concerns retaining or deleting support pieces in this representation. There is a small-component replacement for the unsigned histograms of the balanced examples below.

## A sentence and a first pair

Write $`L_i(x)`$ for exact distance $i$ from the unique $F$, as in the [logical comparison](contacts.md). Use

```math
 \theta=\exists x\,\left(L_3(x)\land
 \forall y\,\bigl(E(x,y)\to L_2(y)\bigr)\right). \qquad (3)
```

Only two names are needed, reusing them in the distance tests. The two conjuncts have rank three. A root wins when some third-layer point has every neighbour in layer two. On two six-cycles and one twelve-cycle exactly 12 of 24 roots win. On two twelve-cycles none do. The radius-two balls in both graphs are identical paths with all degrees two. Even the unmarked walk trees agree at every depth, and there is no simple cycle through length five.

In a graph of minimum degree two and girth at least six, a winning point $x$ for root $r$ has at least two distinct neighbours in layer two. Each has a unique parent in layer one and their parents are distinct, by exclusion of four-cycles. Any pair gives a six-cycle with $r,x$ opposite. A third such neighbour would give different six-cycles sharing this opposite pair. Hence if no distinct six-cycles share an opposite pair, **the winners are exactly the roots opposite a degree-two vertex on a six-cycle**. Indeed such a pair is at distance three by girth, and both neighbours of the opposite vertex are at distance two.

## Overlapping events of unbounded width

Take any connected simple cubic graph $H$ of order $h$ divisible by six. Assign its three incident links at each vertex to indices $`i=0,1,2`$ in any order, using cyclic subscripts. Replace each vertex by a centre $o$ and three hexagons in the following cyclic orders, sharing the spokes by the repeated vertices.

```math
 (o,s_i,a_i,b_i,c_i,s_{i+1}).
```

There are thirteen vertices in this junction. For a link of $H$, use the corresponding sides $`a_i b_i`$ and $`a'_j b'_j`$ at its ends. Add two fresh vertices $z,w$ to make the connector hexagon

```math
 (a_i,b_i,z,a'_j,b'_j,w).
```

Keep only one copy of each side. Call these prescribed hexagons faces. Exactly the $`c_i`$ and the new $z,w$ have degree two. All other vertices have degree three. The connected graph $Q$ has $`13h+2(3h/2)=16h`$ vertices.

**All simple cycles through length six are the faces.** Within one junction a cycle avoiding $o$ must traverse the twelve-edge rim. A cycle through $o$ uses two spokes and an arc of length four or eight. To cross between junctions one must use a two-edge path via $z$ or $w$. The endpoints of all such paths inside a junction are distinct. A cycle using three or more crossings needs at least nine edges, including the intervening steps. One crossing cannot close. Two crossings must use the same link of $H$ by simplicity, and length at most six forces the indicated sides at both ends. Two different faces share at most an edge and its endpoints. Each face has an edge belonging just to it.

The only winner contributed by junction face $i$ is $`s_i`$, opposite $`c_i`$. The two contributed by a connector are $z,w$, opposite one another. All these winning positions are distinct, even between incident faces. Thus $Q$ has $`3h+2(3h/2)=6h`$ winners.

A tip $`s_i`$ has five second-layer points and $z,w$ each have four. All belong to the single class $P$ of (1), since the girth precludes double parents, every first-layer vertex is active, and every second-layer point has a forward edge. No third-layer point can cover the class. The change we will make at these roots affects exactly the **spare edge** entry in (1), with both contact and missing-member entries fixed. There is also a contact with an edge to spare, since the unique winning opposite vertex takes just two of at least four forward sources. This disproves the prediction that coverage or contact with multiple classes is necessary.

Every edge of $Q$ is on one of these faces. Moreover $H$ is a minor by contracting the junctions and using one connector path per link. For unbounded treewidth take a square torus of side $m$, a multiple of three with $`m\ge3`$, and split each site into a four-cycle with a different vertex for each direction. This gives a cubic $H$ with $`h=4m^2`$ and an ordinary square grid minor. In any tree decomposition of the grid the subtrees meeting each row-plus-column cross pairwise intersect, hence share a bag. For the latter fact, root the tree and take a deepest top node among the subtrees. It belongs to every other subtree by the path to a common point. A bag with fewer than $m$ vertices misses both a row and a column. Thus the width is at least $`m-1`$, also before contractions, since contracting an edge merges intersecting bag subtrees. The connected portion even has order quadratic and diameter linear in $m$, so every breadth-first search there has a layer of size at least a constant times $m$.

## Realizing every choice of faces

Pad $Q$ by $`4h`$ vertices on disjoint six-cycles, also called faces. Let $J$ be the result, with $`20h`$ vertices and $`10h`$ winners. Form $G$ from two identical copies of $J$. Its order is $`n=40h`$ and it is balanced.

Keep two vertices above each base point of $J$. For each edge independently, pair its two copies straight or crossed between the sheets. Use the port numbering of the base on both sheets for this comparison. The construction preserves simplicity and all degrees. Each step out of each base point lifts uniquely. Thus every unmarked port walk tree survives, including all backtracking branches. Forgetting ports, each unmarked type obtained by any fixed number of rounds of neighbour multiset refinement retains its entire histogram. Also the degree-labelled induced radius-two ball projects isomorphically, since there are no simple cycles through length five. In particular even the histograms in the [rank-three profile theorem](https://github.com/amcnamara/research-complexity/blob/89212843e0a9841a2b66a3abf2ad777ecc45bd9f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count/profiles.md) agree for every fixed decoration depth.

A simple cycle upstairs projects to a cyclically non-backtracking closed walk, since the edge over a specified incidence is unique. Through length six such a walk must be a simple six-cycle by girth. A face has two lifted six-cycles precisely when it has an even number of crossed edges. Otherwise it has none. Different lifted faces cannot share an opposite pair. **Any subset** of faces can therefore be retained, by crossing a private edge of each undesired face. The winners are exactly the two copies of the positions belonging to the retained faces. This gives separate changes of two votes per junction face and four per connector. For example one private junction switch lowers the count from $`20h`$ to $`20h-2`$. Changing any single edge, including a shared edge, loses at least one whole pair of votes. Opening all unpadded faces loses $`12h`$ votes. These are changes on actual graphs of one order, with one fixed set of edges for all votes on each graph.

The comparison with one private junction switch also tolerates any fixed side information of **capped** unmarked ball histograms at larger radii. For a common cap bound take $k$ at least that large and divisible by three. Add to each side $k$ copies of each of the two graphs and $`4k`$ vertices on six-cycles. This addition is balanced because each switched graph has deficit $`n-2b=4`$. Every rooted type present in either original now occurs at least $k$ times on both sides. The difference of two votes survives.

## The signed middle contribution

Use the complete degree and walk data of $G$ and an arbitrary subset $`L\subseteq E(G)`$ for the simple-cycle flags of COUNT at depth six. Write $`f_G(L)`$ for the power of the vote variable obtained by the local table, as in that sum. For clarity, the table takes the rooted depth-six tree of port words with flags at a node of depth $j$ through remaining length $`6-j`$, and the capped histogram of unmarked depth-three multiset types. Only correctness of the returned bit for complete records on actual graphs is assumed.

Fix a root in one of the two copies of $J$. Use **that copy's** arbitrary port numbering as the base numbering on both sheets of a comparison lift. Retain precisely those base faces wholly in $L$ in this copy. The incomplete record at the root is exactly the complete record above this root in that lift.

* The unmarked histogram agrees, even before capping. The entire rooted port word tree agrees. At every occurrence returns composed of backtracks agree, since the flag recursion includes immediate backtracks and splices shorter returns.
* Every closed walk through length six either reduces by deleting backtracks to the empty walk or is a simple six-cycle. For the latter, the incomplete flag is set exactly for a retained face, exactly when its lift returns. A nonreturn in the base cannot return upstairs. These checks apply at every node within the remaining length bound, regardless of which sheet a prefix reached.

Consequently the bit at this root is forced. The comparison lift serves to prove the value of a **local function**. The signed evaluation still uses a single $G,L$ and a single port numbering over all roots. Repeat the argument in the other copy, even if its numbering and chosen faces differ. The result counts precisely the winners belonging to faces contained in $L$ on their respective copies. Every proper $L$ loses some winning position, since every edge belongs to a face and no other face supplies that position. For the support $`A=E(G)`$ this gives

```math
 [z^{n/2}]\sum_{L\subseteq A}(-1)^{|A|-|L|} f_G(L)=1. \qquad (4)
```

Only the full term contributes. In particular bounding the connected size or treewidth of all nonzero individual supports would lose terms at rank four. This example also forces joint dependence for a decomposition into functions of face flags. On the lifts with independent face choices the middle indicator is the product of all retention bits. The alternating sum over these choices is one, whereas it vanishes for any sum of functions each omitting even one bit, by pairing the values at that bit. This last statement concerns the specified input coordinates.

## How far the obstruction goes

No argument here precludes cancellation across graphs, a different representation or replacement before testing existence. Indeed these particular balanced graphs admit even an exact **record histogram** replacement by bounded components. To see this, in $Q$ every second layer has at least four vertices. At each root (1) consists of the no-contact row, a contact with an edge to spare and, just at the winning positions, a contact without one. All contacts miss some of $P$. For the degree-labelled two-ball list the degrees of the children at each neighbour as a group. The neighbour's own degree is one plus the group length. There are no identifications or lateral edges.

| Root | Child degrees grouped by parent | Wins |
|---|---|---|
| $o$ | $`(2,3),(2,3),(2,3)`$ | no |
| $`s_i`$ | $`(3,3),(2,3),(3)`$ | yes |
| $`a_i`$ | $`(2,3),(2,2),(3)`$ | no |
| $`b_i`$ | $`(2,3),(3),(3)`$ | no |
| $`c_i`$ | $`(2,3),(3,3)`$ | no |
| $z$ or $w$ | $`(2,3),(2,3)`$ | yes |

The padding is unchanged. The positions have fixed multiplicities per base vertex, independent of the arrangement of $H$. Replace each $H$ by $`h/6`$ copies of the complete bipartite graph $`K_{3,3}`$. The table, (1) and all totals persist, so this preserves **every** ordinary rank-four score simultaneously. The connected pieces now have order at most 96. Even for (3) alone the exact-half problem at these orders is easy by taking half the vertices on six-cycles and half isolated, since $n$ is divisible by twelve. An unrestricted same-size realization theorem is still missing.
