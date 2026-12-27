# Adverse cases and finite checks

## Connectivity can change the unboundedness bit

In a view define $`N(x)=\exists y\,(E(x,y)\land F(y))`$ and $`O(x)=\exists y\,(E(x,y)\land\neg F(y))`$. Consider the sentence
```math
 (\exists x\,N(x))\land\neg\exists x\,(N(x)\land O(x)).
```
It says the start has a neighbor and every one of its neighbors is a leaf attached only to it. Its whole component is then a nontrivial star. In a connected graph with both signs there can be only one true vertex. A single edge gives no false vertex. A star with at least two leaves gives one true vertex and arbitrarily many false ones as it grows.

Without connectivity a common table rule works at every count. Take one three-leaf star per position, select its center as true and one leaf as false, and add two unmarked three-leaf stars. In any two views all vertices outside their stars read as unflagged nonneighbors having a neighbor outside the singleton. This cell is already doubled. In the inspected stars the two unselected leaves of each selected star have the same letters. Thus the only names are selected starts, and all entries depend only on the pattern of positions and signs. Restricting positions just supplies more unmarked stars. Yet no connected realization at count two exists, even with a different table. Any edge joining two selected stars changes the answer at a center. Merely keeping the old row and cell tests would give a false positive.

[controls.py](controls.py) checks all 63 nonempty restrictions of six pairs, comparing counts, aliases, letters and named adjacency to the direct smaller examples. It also checks all 16 possible single-edge joins of two selected stars.

## A real word with incompatible incidences

Use these additional unary formulas, interchanging variable names in a definition when necessary.
```math
 D(x)=\exists y\,(E(x,y)\land N(y)),\qquad
 T(x)=\exists y\,(x\ne y\land\neg E(x,y)\land N(y)).
```
Let $`\psi`$ be the conjunction
```math
 [\exists x\,(N(x)\land\neg O(x))]
 \land [\exists x\,D(x)]\land[\exists x\,T(x)].
```
For the following example add the conjunct $`\exists x\,V(x)`$ with
```math
 I(y)=\neg F(y)\land\neg N(y)\land D(y)\land T(y),\qquad
 V(x)=\exists y\,(E(x,y)\land I(y)).
```
The graph has vertices $`a,b,p,q,r,s,x,y`$ and exactly the edges
```math
 ap,\ aq,\ bp,\ br,\ bs,\ xp,\ yq,\ xr,\ yr.
```
Start $b$ is true and $a$ false. In their two views every point except $x,y$ has a unique full word. These six points are therefore named. The words at $x,y$ coincide. In the view at $a$ both satisfy $I$ and fail $V$. Thus two copies cannot be adjacent and this sole ordinary word is inactive. In that view the neighborhood of $a$ consists precisely of $p,q$. The doubled ordinary word has $N$ false there and cannot enlarge the neighborhood. At the ordinary word both $D$ and $T$ hold. Hence **exactly one** of the two incidences to $p,q$ must be positive. Each incidence can occur separately as seen at $x$ and $y$.

The script tries all 64 rows on the names for one more ordinary copy while retaining the original vertices. Three extensions preserve all the old words and the new copy's word. Both old rows work, and none has both incidences. Adding just the missing edge from $x$ to $q$ destroys $T$ there in the view at $a$. This demonstrates failure of the inference from two separate incidences to one common row. The named graph in this example is already connected.

## Rebuilding and re-evaluating

For $`\psi`$ alone the script stores identical repeated occurrences together, giving seven existential slots per view. The proof can give duplicates separate slots. The script labels the original graphs by direct evaluation, then rebuilds from named data, available ordinary words and actual rows. The legality and payment routines evaluate matrices on pairs. They choose fresh ordinary witnesses in three pools per group, fill between groups, and include dedicated rows and padding. The script recomputes all letters and every entry of the actual table, checks equality with the proposed data and tests connectedness.

| Input | Named | Ordinary words | Active words | Rebuilt size |
|---|---:|---:|---:|---:|
| Two roots, three common neighbors and two leaves at the true root | 2 | 2 | 0 | 268 |
| Same input with the roots joined, seven padding points | 2 | 2 | 1 | 272 |
| Union on four roots, eleven padding points | 4 | 13 | 11 | 3,339 |

In the first case the roots need a simultaneous row for a link. In the second, there is an active class and a required ordinary nonedge. In the last case start with four roots forming a clique, two leaves at each true root and two vertices for each two-element subset of roots, adjacent just to that subset. In one graph add two such vertices for each triple. In another add two for the set of all four. The tables agree although the first support has four words absent in the second and the second has one absent in the first. The test assembles the union with a fresh set of ordinary edges. It also keeps each pair of starts separately and checks the restricted cells and persistence of ordinary words.

## Radius, thresholds and diameter

The script enumerates all 27,476 connected labelled simple graphs on one through six vertices and their 164,031 individual singleton choices. At each depth through two it refines the old color by the sets of colors among adjacent and distinct nonadjacent vertices. It checks equality of colors beyond twice the depth. The same test on a path of 128 vertices uses all starts and depths through twelve. A path with four vertices and start at an endpoint already defeats the proposal to use distance greater than the depth in general. At depth one the vertex two steps away lacks a distinct nonneighbor outside the singleton and the last vertex has one. The script checks the [size inequalities and block endpoints](decision.md#an-effective-constant-tail) for 9,600 choices, with $`1\le q\le40`$ and $`1\le k\le240`$.

[diameter.py](diameter.py) tests the [diameter argument](diameter.md) for $`\psi`$ of depth three on a path of length 330 with one more leaf at each true root. The input diameter stays 330. Each row below gives the four selected indices in paired order starting with true. The script tests the graph of links using the actual rows. When cross distances are large, it also checks the common active word. To bound the output diameter it doubles the eccentricity of a single output vertex.

| Indices | Vertices of the link graph | Link diameter | Rebuilt size | Output diameter at most |
|---|---:|---:|---:|---:|
| $`10,110,210,310`$ | 15 | 7 | 2,317 | 12 |
| $`10,300,13,303`$ | 19 | 8 | 291 | 12 |
| $`10,27,12,320`$ | 16 | 7 | 1,322 | 14 |
| $`10,13,12,15`$ | 13 | 6 | 283 | 12 |

The script also evaluates balls and diameters on all 55 layered examples with $`3\le m\le13`$ and $`1\le k\le5`$. These are finite controls. They do not implement the unbounded search, approximate its compilation cost or independently verify its termination.
