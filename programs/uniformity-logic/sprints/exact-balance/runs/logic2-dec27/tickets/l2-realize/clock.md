# Preserving the clock size with a single exceptional ball

REALIZE · [realization](../../../../../../OBLIGATIONS.md) · [construction check](fork.py) · [radius check](plaquette.py)

**Prescribed-size result.** For the reviewed one-isolate square construction, one can replace exact half by a single fixed neighborhood profile on a possibly different simple subcubic graph of **exactly the same size**. Require every induced rooted ball of fixed radius to belong to a fixed list, and one specified type on that list to occur **at most once**. No labels, marked point, connectivity promise or other counts are supplied. At positive size the exceptional type is forced to occur. Reject zero separately.

This is a single 0-profile in the sense of [Adler, Köhler and Peng, Section 7.2 and Lemma 7.12](https://arxiv.org/pdf/2304.03810v1#page=47). Their proof already uses a bound of one on the type of a root, branching over several possible types in a relational construction. Below the recoding makes **one** rooted isomorphism type work for all payloads at the exact clock size. The list can be fixed before the size is supplied.

Under the [universal implication](https://github.com/amcnamara/research-complexity/blob/094b6e5328474ac2c8a4dad5bc922814bd8c9f4c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-review/review.md), this gives one such fixed profile whose binary existence spectrum is $`\mathrm{NE}`$-complete with the same reductions. Polynomial unary decision for it is equivalent to $`\mathrm E=\mathrm{NE}`$. The premise includes the **specific square geometry** below. An abstract equality of classes or an unspecified compiler would not give the recoding argument.

**Why the one bound matters.** For any fixed radius, group graphs by the support of their histogram. The positive sizes in each group are closed under addition by disjoint union. If nonempty, choose a positive member $a$. Each represented residue modulo $a$ then contains its least representative and every later number in that residue. Thus **any** fixed Boolean test on support alone, even allowing other graphs, has ultimately periodic spectrum. An infinite subset of the scaled squares has no infinite arithmetic progression. The complete example is infinite since the universal test has arbitrarily long yes codes. Hence in this model zero nontrivial multiplicity bounds are insufficient, and one bound at one suffices. The support-only comparison excludes an extra arithmetic test on the size or an external connectedness requirement.

## Input from the historical compiler

Use the [ports](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.md), [one-isolate change](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md) and [square rule](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md) with the [previous verdict](https://github.com/amcnamara/research-complexity/blob/fc49d11bdf3fbabbffe70ac59fdcfda44104bbb5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-squares/review.md). Let $q$ denote the alphabet size here, distinct from a quantifier rank. Write

```math
 k=q+10,\qquad L=2k+1,\qquad c=8k+11=4L+7.
```

We use the following precise consequences.

* Exact balance on an individual graph is equivalent to its being the indicated port graph of a nonempty legal cell system with exactly one corner, one shortened corner tail and one isolate, up to vertex names. Its size on $m$ cells is $2cm$.
* The cells have commuting horizontal and vertical permutations $h,v$. Besides commutation, the finite rule checks the letter of a cell, its immediate horizontal neighbors and vertical neighbors. In particular, one may check arrival at the next row from the current column and its two neighbors. None of these letter tests requires reading a diagonal payload.
* Each orbit satisfying the finite rule has a corner. With just one corner the cells form one modular square with translations $h,v$. This implication uses the no-cut multiplier and sign tests of the compiler. It does not follow just from local commutation.

## The local geometry on the original witness

A hub has degree three and no leaf neighbor. A hub connection consists of two arms of length $k$ joined at their tips. Each arm has a single side leaf at its code position, measured from its hub. Call the three hub roles $P,H,V$ for the cell root, horizontal hub and vertical hub. For letter $`0\le j\lt q`$ the root has a tail and arms with codes $2$ and $`9+j`$. They meet arm $3$ at $H$ and arm $6$ at $V$. The other two arms of $H$ have codes $4,5$ and those of $V$ have codes $7,8$. Connect $4$ to $5$ horizontally and $7$ to $8$ vertically. A tail has length $c$ except for a corner, where it has length $`c-1`$.

These conditions can be imposed by checking an ordinary bounded ball at each vertex. Here are details for excluding malformed inputs.

1. Require each nonisolated vertex to be within $c$ of a hub. The hub predicate itself needs radius two. At each hub require exactly one of the indicated patterns of incident paths. Check full degrees, distinct interiors on each path, the prescribed leaves with their degrees, the far hub and complementary code on each connection, and the exact end of each tail. A return connection from a hub to itself uses two of its incidences. Paths to the same destination still use separate arms.
2. The checks give a simultaneous partition. A degree-two path interior has forced continuation. A side-leaf junction has just two nonleaf directions. At a leaf the path stops. Thus a connection traced backwards is the very same path and two connections cannot coincide partially. All nonhub incidences on these paths are exhausted, with no possible exit. The signatures of the hubs are disjoint. The prescribed internal joins pair each root to its own horizontal and vertical hubs and exhaust both kinds. Coverage excludes extra components without hubs.
3. Each root reads its neighbors' letters at distance at most $`4L+2`$, by a three-connection walk to a neighbor root and a scan along its letter connection. It can compare the endpoints of the two walks $hv$ and $vh$, each of length $6L$ on the graph. One need not read the degree of the last endpoint at distance exactly $6L$. On the last arm every branching junction is at least two steps before the endpoint. Even the degree of the side leaf needed to distinguish the continuation is visible. All paths have already been certified at their hubs. Equality of the reached vertices is visible inside the one induced ball, including on a boundary or when a path repeats vertices.
4. Check the local rule everywhere at cell roots and require one corner root and one isolate. Both counts can be tested from counts capped at two by summing over the corresponding types and capping again. All local tests fit radius $6L$ since $`c+2\le6L`$.

This proves sufficiency of a cap of two for **the per-graph balance bit** of the original compiler. It does not compute the exact number of successful marks on arbitrary malformed graphs.

## A recoding with one exceptional type

For the product alphabet take $`q\ge10`$, as is already true with the digit and multiplier fields. Define

```math
 b=\lfloor 3k/4\rfloor,\qquad \ell=2b+1,\qquad
 t=2c-(8b+11)=16k-8b+11,\qquad \rho=t+2.
```

Use length $b$ arms and a tail containing exactly $t$ vertices in every cell. Then $`t-6\ell=16k-20b+5\ge k+5`$. There are $`b-10`$ possible codes from $9$ through $`b-2`$. Their square is at least $q$, since $`b-10\ge (3k-43)/4`$ and $`k\ge20`$. Encode $j$ by the quotient and remainder on division by $`b-10`$, adding nine to each. Put these two codes at the root and vertical ends of the **same** internal connection, replacing the original $`9+j,6`$. The signatures remain distinct, as the root has a tail and code $2$, the horizontal hub has $3,4,5$ and the vertical hub has $7,8$ and a high code. Reject unused pairs.

Make the noncorner tail an unbranched path. At a corner run a path of $`t-2`$ vertices from the root and put two leaves at its last vertex. Call that vertex the fork. There are **no isolates**. The new number of vertices in a cell is exactly $2c$, regardless of the letter.

Use steps 1–3 above with the new codes and lengths, requiring every vertex within $t$ of a hub. At each root check the decoded letter against the fork flag. The fork is the only allowed path junction with two leaf neighbors, and tracing its unique nonleaf direction recovers its tail. The partition proof still applies. The local checks fit radius $`\rho`$ since they require at most $`t+2`$ for coverage and tails, and $`6\ell`$ for connection tests, letter comparisons and commutation. The simultaneous checks can be compiled into one list of allowed unmarked induced balls by enumeration, using the checks at the center of each type. A test using a complete degree at a vertex always has its one extra step in range.

Every fork has **exactly the same** radius-$`\rho`$ type $`\tau_*`$. From the fork one sees the two leaves, the path back to the root and four steps beyond that root. The leaf at position two on its fixed arm is visible. Both variable codes start at nine or later, and no other hub is reached. Conversely only a fork has two leaf neighbors and degree three. This identifies the distinguished type explicitly even before any legal history is known.

Impose just the extra bound $`h_{\tau_*}\le1`$. In the terminology of 0-profiles all other bounds are zero for forbidden types and infinity for allowed types. Every nonempty legal cell system has a corner in each orbit, so the bound forces exactly one. Every realization therefore decodes to a legal system for the original construction. Rebuild the original arms and tails, shorten the corner tail and supply the isolate. Conversely every original balanced graph decodes and can be rebuilt with the new arms and tails. Both maps preserve the size on the nose and produce simple subcubic graphs. They do not require preserving labels or counting witnesses.

This removes the need to search over exact counts of successful and unsuccessful roots for this instance. It leaves **one graph** satisfying all allowed overlaps and a single upper bound. If that last bound is dropped, arbitrarily many disjoint copies become possible.

## Sharp radius on the original graph

Assume unbounded accepted square sides, as for the proposed complete clock or the all-times control. For every sufficiently large accepted side, radius $`6L-1`$ fails even with the **entire exact** rooted histogram and the size. The comparison here uses the original ports, without the recoding.

For side $`w\ge12`$ the girth is $12L$. Suppress the paths between hubs, charging $L$ each, and ignore leaves and tails. A straight row or column cycle costs $wL$. A mixed cycle projects to a cyclic nonbacktracking grid walk. Between different directions it must traverse two internal connections via the root. There is no cycle inside the cell tree and no immediate return along a used path. If there are fewer than twelve external steps, the walk cannot wind and must use both signs of both directions. It has at least four external steps and at least four turns, giving cost at least $`(4+2\cdot4)L`$. A grid face attains it.

Set $`R=6L-1`$ and $`g=2R+1`$. The horizontal tip joins are free in the sense of the [assembly proof](assembly.md). Orient them from code $4$ to code $5$. Color each by its ordered pair of side types through radius $`R-1`$. For the fixed alphabet there are finitely many colors. For all large sides two joins of equal color have their endpoint sets at distance greater than $g$, by the bounded ball size and the $`w^2`$ joins.

Exchange their destinations. No new cycle of length at most $g$ arises. A cycle using one new edge would require a short old path between the distant sets. With both new edges, either such a path occurs or an old path bypasses a deleted edge, requiring length at least $g$. Keep all other edges. The attachment calculation in [assembly](assembly.md), with only those two joins opened, proves that **every vertex** keeps its type at radius $R$. It only needs freedom and matched labels once the pairing is given.

The horizontal permutation becomes $`h\circ\sigma`$ for a transposition of two source cells. The vertical permutation is unchanged. Commutation would force $`\sigma`$ to commute with $v$, so its two-element support would be invariant under a permutation with every cycle of length $`w\gt2`$. This is impossible. The hub signatures and forced paths still give the unique parsing, so no alternative decoding rescues balance. Thus $6L$ is sharp for the per-graph bit.

Support alone also fails on the original graph even with the size and exact isolate count. At any fixed radius choose infinitely many accepted sizes with the same support. Fix one of them, $a$. Pick arbitrarily large $`n_1\lt n_2`$ among the others congruent modulo $`a-1`$. To the smaller witness add $`(n_2-n_1)/(a-1)`$ copies of the nonisolated component of the first witness. Support and the single isolate agree with the larger witness, but there are several nonisolated components. This cannot balance.

## Cost and checks

Enumerating all possible balls through radius $r$ uses graphs of at most $`3\cdot2^r-2`$ vertices, with brute force over edge sets and isomorphisms a finite setup for fixed data. A supplied graph can be verified and converted by bounded searches and linear work in its order on an adjacency-list machine with logarithmic-size words. None of these costs constructs an unknown graph from the size. The size map is the identity, including binary output length. Exact LOCAL counts at larger radii project by summing over truncations before capping.

[The fork check](fork.py) uses four alphabet sizes, all letter indices as possible payloads and sides one through three with shuffled labels. It checks 74 graphs totaling 193,436 vertices and four disjoint doubles. It reads the two code digits and permutations in bounded balls, checks the tail and compares full rooted tree shapes at the forks. Even indices stand for corner letters in this geometry test.

[The swap check](plaquette.py) uses the pinned historical encoder and singleton reader on a side-thirteen fixture with two letters and only the commutation test on top of port validity. It checks equal oriented sides, separation and a radius change at the source root. At radius 150 the original ball at that root contains a cycle and at 149 it is a tree. On 36,166 vertices the reader changed from 18,083 to 17,655 successes after four cell comparisons failed. The proof transports the smaller-radius histogram using the side equalities. Neither fixture instantiates the full universal machine. These are hand claims with computational checks, pending independent review.

Compare [the older cover calculation](https://github.com/amcnamara/research-complexity/blob/ed40d53036841cb0bdccfc8920794ba92db29149/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-connected/covers.md) and [Diestel, Jacobs, Knappe and Kurkofka, Section 4.3](https://arxiv.org/pdf/2207.04855v8#page=16). The older construction has different hubs and open boundaries. Its threshold is for covers. Here the swap is at one unchanged size on the split toroidal grid considered in [WIDTH](https://github.com/amcnamara/research-complexity/blob/34b4e349b1fab01a12cef41b51733c407165734f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width/rows.md).
