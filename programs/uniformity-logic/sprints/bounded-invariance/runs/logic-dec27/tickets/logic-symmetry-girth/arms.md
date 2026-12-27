# Reading marked graphs without short cycles

## Local rule

Fix a nonempty finite alphabet of size $q$ and a local rule. Its model is a nonempty finite set of cells with one label per cell and two permutations $`H,V_0`$. At every cell require a fixed Boolean combination of tests of labels and endpoint equalities at specified finite walks in the two permutations and their inverses. The comparison includes equality of the endpoints of the two length-two walks for commutation when needed.

**Translation lemma.** For every fixed integer $`g\ge3`$ we can compute a sentence in ordinary two-variable first-order logic over equality, adjacency and one unary start singleton. On every finite simple cubic graph of girth at least $g$ at most half the starts satisfy it. Exact half at a positive size $n$ is attainable if and only if the rule has a model on $c$ cells with $`n=cC`$, using the [fixed constant](caps.md#calibrating-the-votes) $C$. The graph labels supply no predicates.

## The intended graph

Use the [caps and parameters](caps.md) for $`g,q`$. In particular a long cap has height $h$ and at most $`V-1`$ vertices. A short cap has height below $h$ and at least $`P-1`$ vertices. Set $`B=h+1`$. Use a maximum long and a minimum short cap in the construction.

A cell has two hubs $`X,Y`$. Each has three arms, each arm a path of $k$ new vertices called sites. Join one cap to each site, by its single attachment edge. Number the sites from one at the hub to $k$ at the tip. An arm with code $s$ uses long caps precisely at the $a$ consecutive positions $`s,\ldots,s+a-1`$, with short caps elsewhere. Thus its first long position is $s$. For label $j$ with $`0\le j\lt q`$ the codes are as follows.

| Hub | Internal | Outgoing | Incoming |
|---|---|---|---|
| $X$ | $1$ towards $Y$ | $2$ for $H$ | $3$ for $H$ |
| $Y$ | $`6+j`$ towards $X$ | $4$ for $`V_0`$ | $5$ for $`V_0`$ |

Join the two internal tips in each cell by an edge. Join each outgoing tip to its incoming mate at the image cell. Every hub-to-hub connection has length $`2k+1`$. Its two arms have separate vertices, even for a permutation fixed point. All vertices have degree three and the graph is simple. Every attachment edge is a bridge. A cycle outside the caps must use at least one whole connection, so has length at least $`2k+1\ge g`$. The caps meet the girth promise by construction.

Only the long sites with their caps are eligible to vote, except that the first $r$ **site vertices** of arm $1$ are ineligible. Keep all the votes inside their long caps. The [count](caps.md) gives exactly $`C/2`$ eligible positions. We explain how to read this information even for a start deep inside a cap.

## Allowed unary tests

A named set is a unary formula. Require each named point to be a singleton by existence and $`\forall x\forall y\,((U(x)\land U(y))\to x=y)`$. Take Boolean operations, test equality or disjointness of sets, and take neighbors by $`N(U)(y)=\exists x\,(U(x)\land E(x,y))`$. To check the precise neighborhood of a named point compare its neighbor set with a union of names. An occurrence of a unary formula can bind the other variable internally. All choices among finite alternatives can be expanded with their branch conditions. Walk lengths, radii and disjunctions are fixed at compilation. No counts beyond singleton tests and no additional predicates are needed.

From a singleton center form distance layers $`D_i`$ by growing balls and taking differences. For $`x\in D_i`$ say it continues for $t$ steps if there is a path from it through $`D_{i+1},\ldots,D_{i+t}`$. This is a unary set, obtained by propagating the last layer backwards by neighbors and layer intersections. Forward neighbors are neighbors in the next layer. We can test existence of one of a specified kind and absence of any of a specified kind, always on unary sets.

For correctness on intended graphs, first ignore the caps. From a hub or site, any walk of length at most $k$ on the remaining edges without immediate reversal is a shortest path and is the unique shortest path to its endpoint. Otherwise there is a cycle of length at most $2k$. This argument permits a connection returning to its starting hub in $`2k+1`$ steps. After attaching the caps, distances along these paths are unchanged. An increasing path which enters a cap cannot leave it again and continues for at most $h$ more steps after the root. In contrast, a forward step along the paths of sites can continue up to total depth $k$. We use

```math
 s+a-1+h+2\le k
```

for every code, by the [arm length choice](caps.md#calibrating-the-votes).
## From a named point to a cell

**Site.** From a putative site $u$ require a unique neighbor $z$ failing to reach layer $`h+2`$ by increasing steps. Compute the radius $h$ ball about $z$ with $u$ deleted, by excluding $u$ at every step. Check that $z$ has no neighbor outside this set except $u$ and that the remaining points of the ball have no neighbors outside it. These are neighbor-set inclusions. The set is connected, and by simplicity, cubicity and girth it is a cap with root $z$. Its last layer is nonempty precisely in the long case. Given a preceding point, require it adjacent to $u$ and different from $z$, then take the unique remaining neighbor as the next point. In the intended construction the two path directions reach layer $`h+2`$ while the cap direction cannot. This works also at the first and last sites of an arm.

**Hub.** From a putative hub look at layers $1$ through $`q+5`$. In layer $i$ mark points which continue for $`h+2`$ more steps and have a forward neighbor which continues for $h$ more but fails to continue for $`h+1`$ more. In an intended graph these points are exactly the long sites in that layer. Cap vertices fail the first test, and of the two forward neighbors of a site only a long cap root can pass the second test. For each $i$ propagate the mark back to layer one along increasing paths. Assign each neighbor of the hub the first $i$ at which it is reached. Require singleton classes for the three codes in one row of the table, and complete coverage of the neighbors. This recovers the arm names and the role of the hub. For role $Y$ it recovers the label as well. To cross a connection, start down a specified arm and apply the site step $2k$ times. In particular, from $Y$ cross its internal arm to get the proposed $X$. From role $X$ take the point itself.

**Weak cell.** From $X$ check its row and cross arm $1$ to name $Y$. Check the other row at $Y$. From the two hubs trace all six arms for $k$ sites, including the site tests and the exact required pattern of heights. Require pairwise disjointness of the two hubs, all site singletons and all cap sets. At each tip record the ordered pair consisting of the tip and its next point. Require the two internal records to be reverses of each other. The three incidences at every hub and site are now fixed, including the further neighbor at each external tip. Define the cell set as the union of these hubs, sites and caps, and its eligible set as specified above.

**Checked cell.** Require a weak cell and perform four more tests, one for each external tip. From the further neighbor, with that tip as predecessor, take $k$ site steps to a proposed hub. Obtain its $`X'`$ by the hub procedure and require a weak cell there. Require the reached hub to be its horizontal hub for a horizontal crossing and its vertical hub otherwise. Require the matching tip record there to reverse the original one, with codes paired as $`2,3`$ and $`4,5`$. Require either $`X'=X`$ or disjoint cell sets for this pair. This final test concerns only each immediate pair. In either case the two arms form a trail between weak hubs with all $2k$ sites distinct, even if the hubs coincide. We have four deterministic steps on names, and the matching tip ensures the reverse step whenever the other cell is checked too. Indeed the site procedure must trace back the same arm, and at $Y$ the internal records in a weak cell force recovery of its original $X$.

**Good cell.** Require a checked cell, checked immediate neighbors, and checked cells along every prefix of every walk in the rule, including the endpoints. Test the rule at the original cell using the recovered labels and comparing the endpoint singletons $X$. All operations use bounded compositions of unary tests. The checks are finite, since checking one cell only requires weak cells across its tips. No test of these properties given $X$ depends on which start led to $X$.

## Getting there from the start

From the singleton $F$ try each distance $`0\le d\le B`$. Require exactly one point $u$ in layer $d$ that continues for $2B$ further steps. Run the site test there, requiring a long cap and that the start is either $u$ or in that cap.

On an eligible start in an intended graph, take $d$ to be the distance to its site. The site can continue along the paths of sites, since $`2B\le V\le k`$. If the start is inside a cap, any other point at that distance is in the same cap, with all distances within that cap at most $2h$. It cannot leave along an increasing path since the exit site is already at depth $d$. This proves uniqueness for the chosen distance, also clear for $`d=0`$.

Using **new layers centered at the site**, find the first layer from $1$ through $`q+5+a-1`$ containing a point with at least one forward neighbor and with **all** forward neighbors continuing for $`h+1`$ further steps. Require a unique such point there. In an intended graph the site's own hub is at distance $`w\le q+5+a-1`$ by the long pattern. The opposite hub along the connection is farther. No cap vertex can pass. Every other site at positive distance through $w$ has a forward cap root which fails. At the hub both forward directions have the required length, since $`w+h+2\le k`$. Hence this procedure finds the correct hub.

Recover $X$ from that hub. Require a good cell there and membership of the original start in **that cell's eligible set**. The sentence is the disjunction over the trials. On intended rule models this succeeds for every eligible start. In arbitrary graphs its soundness only needs the last two requirements. Even an accidental recovery can contribute only a vote belonging to a good cell.

## Disjointness

For the proof only, delete simultaneously the union of all nonempty vertex sets of size less than $V$ with exactly one edge leaving the set. Use the induced graph on the survivors. This deletion need never be expressed in the sentence.

1. Every named cap disappears. Its order is at most $`V-1`$ and its attachment is the only exit.
2. Every weak hub survives. If the hub were in such a small set, at most one of its three edge-disjoint arms could leave, forcing at least $`k\ge V`$ sites inside.
3. Each site of a checked cell lies on a trail between weak hubs consisting of two joined arms, including the internal connection. Every site along such a trail survives, even those on a neighboring weak half. Visiting a deleted side from outside and returning outside would use its sole exit edge twice.
4. A checked hub therefore has residual degree three. A site along one of these trails has residual degree two, since it loses its cap and keeps both path neighbors. Each cap in a checked cell is an entire component of the deleted subgraph, with its site as unique surviving neighbor. Thus sharing a cap vertex implies sharing its site.

A shared site at position $i$ identifies its own hub as its unique nearest residual degree-three vertex. The two directions are forced until reaching the hubs, and $`i\le k`$ whereas $`2k+1-i\gt k`$. This uses no assumption on the residual degree of a neighboring weak hub. A shared hub cannot have two roles, by the deterministic table tests. Even a shared $Y$ determines $X$ by its internal arm. All weak cell data are deterministic from $X$. Thus any two intersecting checked cells coincide.

## Extraction

Apply the [four-term inequality](caps.md#calibrating-the-votes) to **all** checked cells, allowing zero cells. At positive exact half there is at least one cell, they cover the graph, $`n=cC`$, and every eligible position votes. Each cell has eligible positions since its long caps are nonempty. A true start belongs to a good cell, so by disjointness every checked cell is good. Each external step now stays in the family and has its named inverse there. The two permutations and all labels satisfy the rule at every cell. Conversely, in the constructed graph of a rule model every cell passes, giving at least half by the explicit eligible count, and the inequality gives at most half. This proves the translation lemma.

[The reader](arms.py) exercises the unary operations on shuffled inputs. [Changes preserving degree and girth](adverse.py) include a change that preserves total size and every local height while defeating exact half.
