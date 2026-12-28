# Every Boolean combination on a class allowing squares and third-layer saturation

LOCAL · [realization](../../../../../../OBLIGATIONS.md) · [tests](boundary.py) · candidate hand proof

**Theorem.** Allow arbitrary isolates. On the live part of a finite simple subcubic graph require minimum degree two, no triangle or five-cycle, and only cubic vertices on squares. This class contains every leafless graph of girth at least six. For **each** fixed Boolean combination of ordinary rank-four two-name singleton votes and the [fourth-layer saturation bit](https://github.com/amcnamara/research-complexity/blob/d95a128cded307ea514d76882476d589064c1058/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-five/controls.md#sentences), every accepted size in this class has an exactly balanced witness **in the class** with computably bounded components. Hence its exact-half spectrum is effectively ultimately periodic.

The construction uses two different strength conclusions.

* If the formula distinguishes any of four indicated ordinary-theory and bit combinations in one isolate stratum, **every even size from 22,000 on** is accepted. This also settles those formulas on unrestricted graphs. The construction prescribes just the total at the given size.
* Otherwise, on the stated class a single replacement preserves all degrees, every ordinary rank-four vote, and even the bit outside **two** ordinary theories. That suffices simultaneously for all the remaining formulas. It leaves open joint preservation of the bit at all sites.

Compare [WIDTH on the lateral bit](https://github.com/amcnamara/research-complexity/blob/3954e905c813ee06821dc72ee7fdbbcf0324df51/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-lateral/balance.md). The distinction between a spare and a saturated partial contact suggested looking for a second ordinary type. The fourth-layer argument here needs a new rerouting when one third-layer point covers the second layer, and a contraction for twins. No condition on the shape of the third layer is imposed in the theorem.

## Two ordinary theories

Use the four isolate strata zero, one, two and at least three. Pad to at least 23 live vertices when evaluating a small component. At the mark let $A,B,C$ denote the first three exact layers. Use the [ordinary theory test](exceptions.md#recognizing-the-common-theory). The two theories are

* $H$, the one on a long cycle,
* $J$, with exactly the same conditions except that among points of $C$ there are **both** those with a spare edge outside $B$ and those with all neighbours in $B$. Every point of $C$ still misses a member of $B$.

In particular the first two layers are independent, with mutual touch and miss conditions. The same proof by three refinement rounds gives a unique ordinary theory in the second case. At the third round only the support of exterior types changes, gaining a partial contact without a spare edge. The existence of such a saturated point at distance three distinguishes the theories.

Suppose the Boolean function in some stratum is nonconstant on

```math
 (H,0),\quad (H,1),\quad (J,0),\quad (J,1).
```

Use exactly $i$ isolates in that stratum, with $i=3$ in the last case. If the first two answers differ, [the construction at the common theory](balance.md#the-common-answer-and-a-bounded-strict-majority) already suffices, with all live pieces of girth at least six. Otherwise call the first answer positive. Pick either value $v$ of the bit on $J$ giving a negative answer.

Here are pieces with all marks of theory $J$. Start with an even cycle of order $m$ indexed from zero. Match each even site $x$ to $`x+5\bmod m`$. The cases $`m=16,18`$ have the fourth-layer bit everywhere and $`m=24,26`$ nowhere. The graphs have girth at least six. They are bipartite and the six directed differences between the three neighbouring odd indices of one even site are distinct modulo $`m/2`$. Indeed the offsets in odd-site indices are $`-1,0,2`$. Translations by two and reflection swapping the parts preserve the graph. At site zero the second layer has size six. The sizes of the third layer, the numbers saturated there and the numbers of fourth-layer witnesses are respectively

```math
 (5,2,1),\quad(6,1,2),\quad(7,1,0),\quad(7,1,0).
```

For residue correction the next two graphs have **one** site of theory $J$ and all others of theory $H$.

1. For bit zero take a six-cycle and attach a [negative cap](regular.md#finite-pieces) by a bridge at every site except site three. The order is 281.
2. For bit one add to the six-cycle a new path of length seven from zero to one with six new internal sites numbered six through eleven in that order. Leave sites three and nine at degree two. Cap every other site still of degree two. The order is 452.

In each case the only six-cycle is the original one. The remaining non-cap cycle lengths in the second graph are eight and twelve. The only third-layer saturation occurs at zero with endpoint three. Indeed two paths to different neighbours of a saturated endpoint give a six-cycle by the girth bound, and the only degree-two vertex on that cycle is three. A cubic endpoint would require more than one such cycle. Every root has more than three sites in its second layer, since the degree-two sites are nonadjacent with no common neighbour. The other ordinary tests follow from the girth bound and minimum degree. At zero there is a spare third-layer contact in addition to site three. Site nine supplies a fourth-layer witness in the second graph. In the first, every fourth-layer point from zero is inside a cap, where a route entering by the bridge cannot reach a saturated endpoint in three or fewer remaining steps. The [finite replay](boundary.py) checks all these theories under every isolate choice. A cap site elsewhere could succeed via the exterior. Its ordinary type $H$ suffices here.

Let $b$ be 16 for $v=1$ and 24 for $v=0$. For even $n$ target $`z=n/2-j`$ negative live answers, where $j$ is the number of negative isolates. Use $`\lfloor z/b\rfloor`$ copies of the order-$b$ piece and $`z\bmod b`$ copies of the corresponding one-site correction. There remain at least

```math
 n/2-3-23\cdot452\ge9\qquad(n\ge22000)
```

live places. Fill with cycles of lengths nine through seventeen. These all have positive answer. This proves the first conclusion without any assumptions on other ordinary types.

## Projecting the remaining observations

Now preserve the bit away from $`H,J`$ on the stated class. A live population below 23 can be kept. We use the [reviewed projection](https://github.com/amcnamara/research-complexity/blob/7f5d9ba96ac45f5bcff195d31a95ff7aee554ac7/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-split/review.md#which-coincidences-must-survive) on a simple subcubic quotient. Recall three consequences for its reversible edge words on a bounded-degree multigraph with bounded fibres.

1. All returns through five steps reduce to empty by retracing. Two paths between the same endpoints are called equivalent when their comparison, one followed by the reverse of the other, reduces to empty.
2. All three-step shortest paths to a third-layer saturated point are equivalent. Indeed connected contacts compare by short returns, and disconnected saturated pairs and triples are among the [protected contacts](https://github.com/amcnamara/research-complexity/blob/315f4a8bfc2818c5d9633d9d0b3993ed5a604a38/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-split/shorten.md#what-must-cancel). The same conclusion holds for a covering pair with an edge to spare as specified there.
3. Consequently a family of paths of length at most three from one point to a common endpoint, using **every last incidence** there, is equivalent. If the distance is at most two compare to a shortest path by item 1. Otherwise item 2 applies.

The operation in item 3 can be used for a new starting point. Merely shortening a single pair of paths from length eight to six, with no control of the third incidence, would not justify item 2.

### A bounded quotient handling identical neighbourhoods

A twin pair here consists of two cubic vertices with the same three neighbours. Contract the union of their two stars. For intersecting such unions use the following disjoint patches.

Partition the cubic vertices by equality of open neighbourhoods. A class of three gives a whole component isomorphic to $`K_{3,3}`$. For a class of two, its three neighbours are cubic by the square condition and each has just one further incidence. Two distinct nonsingleton classes cannot have a common neighbour, since that would require degree at least four. If two of their star unions intersect, one class is adjacent to the other. Every member of each is then adjacent to both members of the other, and each class has only one more neighbouring vertex. Thus no third nonsingleton class can meet the pair of unions. The resulting patch has at most six vertices. It has at most three edges leaving it, at most two in the intersecting case. Each vertex in it has at least two neighbours in it.

Contract these patches, simplifying loops and multiple edges. The quotient is simple and subcubic. Send each contracted step to the empty walk and each other step to the simple quotient edge. Follow this by the reviewed projection. All original returns through five are protected. Moreover every original family in item 3 stays equivalent. If its endpoint is contracted, some last incidence contracts, giving a route of length at most two. If the endpoint is a singleton and its image is still at distance three, all its quotient incidences are still used. Thus either item 1 or item 3 on the quotient applies.

We check ordinary rank four before using any new protections. The only remaining required comparisons from [the reviewed list](https://github.com/amcnamara/research-complexity/blob/315f4a8bfc2818c5d9633d9d0b3993ed5a604a38/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-split/shorten.md#what-must-cancel) involve two disconnected sources exhausting the partial active class in $B$ at a cubic third-layer contact. A compared closed walk of length six with repetitions splits into shorter ones. A simple six-cycle touching a patch loses a step since each patch vertex has at most one leaving edge. In the surviving case all cycle vertices are singletons and the root is not in a twin pair.

In fact at **any** live root outside a twin pair, both $A$ and $B$ are independent, by the bans on triangles and five-cycles. Each member of $B$ misses some of $A$. Otherwise a degree-two root would lie on a square, or a cubic root would have a twin. Each member of $B$ has a neighbour farther out. Otherwise it is a degree-two point on a square or a cubic twin. Thus all of $B$ is the partial active class. If $`|B|=2`$, then the root and both first neighbours have degree two. Indeed with a cubic root each second neighbour can touch at most two first neighbours. A shared child would make its two parents cubic by the square condition, requiring at least five incidences into $B$ in total. Without sharing at least three children are needed. With a degree-two root there is no sharing and exactly one child per first neighbour.

Consequently the surviving covering comparison has the same two first neighbours and the same two second neighbours in the quotient. Both second neighbours still continue to the compared endpoint. This endpoint has degree two or three after simplification and still covers both of them. Apply item 2 on the quotient. All ordinary rank-four requirements have now been verified simultaneously.

### Moving the start of a fourth-layer comparison

At a successful live root choose a fourth-layer witness $y$ and one shortest path ending through each neighbour of $y$. If the root belongs to a twin pair every first step contracts. Use the same endpoint argument as for item 3 on the quotient. An endpoint inside a patch loses at least one last step as well, and a singleton endpoint still uses all its incidences. Therefore the paths are equivalent.

Otherwise we have the two independent layers with all members of $B$ active and missing some of $A$. If a member $a$ of $A$ touches all of $B$, choose all paths through $a$ and apply item 3 from $a$. If some point $c$ of $C$ touches all of $B$, all three-step routes from the root to $c$ are equivalent. This uses item 2, since all of $B$ is partial active and a covering contact is either saturated or a pair with an edge to spare. For each chosen path write its last three sites as $`b,z,y`$ with $`b\in B`$ and $`z\in C`$. Insert a retracing at $b$ to get

```math
 r\ \longrightarrow\ a_b\ \longrightarrow\ b\ \longrightarrow\ c\ \longrightarrow\ b\ \longrightarrow\ z\ \longrightarrow\ y .
```

The prefixes ending at $c$ are equivalent. The suffixes from $c$ to $y$ have length three and collectively use every last incidence, so are equivalent by item 3 on the original graph as verified above. This also allows $z=c$. Cancelling the inserted retracings proves the required comparison.

In the remaining case every first neighbour touches and misses $B$ and every third-layer point misses $B$. A fourth-layer success requires some third-layer point with an edge outside $B$. The root therefore has theory $H$ or $J$. This exhausts all cases.

### Restoring one graph and deciding the spectrum

Use [the restoration through eight steps](balance.md#the-projection-with-one-extra-test) with no extra selected walks. All bounds are effective since the only added factor in the fibre bound is at most six. No false bit becomes true by [the penultimate-layer argument](torus.md#one-witness-including-overlaps), and the protected successes remain true. Every mark retains its ordinary theory and degree. The restored graph is in the class. In fact a new triangle or five-cycle would give an old odd closed walk through five by the port traces. A square at a degree-two site would give a cyclically nonbacktracking old four-step return there, necessarily a square in a simple graph. Isolates remain unchanged.

When all four displayed answers agree in every stratum, this graph preserves the formula at every mark. In the other case use the explicitly constructed bounded pieces above for large orders and retain the finite smaller witnesses. In both cases [component multiplicities and exact equality](balance.md#the-sign-criterion) now give effective ultimate periodicity within the stated class. It is closed under disjoint union and each live root is evaluated at the final isolate stratum and live threshold. Equivalently apply the [one-witness width observation](https://github.com/amcnamara/research-complexity/blob/1a840ae281f16669a93fc90a1e8ea507fc4decb6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-count/scope.md#precisely-how-much-replacement-is-needed) with the additional first-order class conditions. The procedure tests one fixed formula after finite, potentially very large preprocessing. It measures existence, with no labelled multiplicity conclusion.

Run `python3 -B boundary.py`. Besides the two ordinary theories in all isolate contexts it checks a six-cycle whose two second neighbours are joined by an extra four-edge path. The old covering point has the new endpoint and the original root as third-layer witnesses, both when cubic and when degree two. The script also tests a twin pair and an overlapping pair of twin classes with successful fourth-layer comparisons. They exercise the reroutings. The global projection and its resource bounds are hand arguments.

**Limit.** The theorem permits changing the original degrees in the first case. In the second it does not guarantee the fourth-layer bit at $`H,J`$. On arbitrary graphs the four-answer test still settles every nonconstant case, but neither the independence of both layers nor the argument excluding a degree-two vertex on a square is available in general. Leaves also change the ordinary theory. This leaves a gap for formulas constant on the four combinations with sensitive successes elsewhere.
