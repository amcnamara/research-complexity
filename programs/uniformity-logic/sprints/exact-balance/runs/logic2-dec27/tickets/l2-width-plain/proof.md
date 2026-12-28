# What a hexagonal cover can encode after erasing colours

WIDTH · [realization](../../../../../../OBLIGATIONS.md) · candidate hand proof

For a finite simple undirected subcubic graph $G$ count its exact uncoloured rooted radius-three balls. Give every vertex its true degree. Delete just the edges joining two vertices at distance three from the root. Write $h(G)$ for this vector, including the zero vector for the empty graph. Every replacement below realizes **all coordinates on a single graph at exactly the input order**. By a bijection matching types it can even use the old vertex set and preserve the type at each centre. There is no required agreement of the ball isomorphisms on intersections.

Select any family of distinct simple cycles of lengths three through six, called faces, with at most one selected use of each angle (unordered pair of incident edges). A defect is a vertex of degree below three or a vertex with an unused angle. Write $k$ for the total number of defects. These are auxiliary choices. **All** returns in the graph affect the observations, even those using no selected face.

1. On cubic graphs admitting a **six-cycle double cover** the histogram monoid is **effectively finitely generated**. These are exactly the graphs admitting a selection with $k=0$ using just hexagons. At a vertex the three angle multiplicities have pairwise sums two, forcing each to be one. No girth, topology, transitivity or uniqueness of the cover is assumed.
2. More generally for each fixed $K$ the monoid for graphs admitting a selection with **at most $K$ defects per component** is finitely generated. This includes short faces as well. The proof of this part alone gives no algorithm uniform in $K$ to compute the generators.
3. For **any** fixed Presburger condition $Q$ on the observations let $S$ be the accepted positive orders over **all** simple subcubic graphs. There is a computable $C=C(Q)$ such that for every accepted witness of order $n$ and every selection, either

```math
 n\le C(k+1)
 \qquad\text{or}\qquad
 \exists d\in\{1,\ldots,C\}\quad \forall j\in\mathbb N,\quad n+jd\in S.
```

In the second case we can even add copies of **one fixed graph** of order $d$ to the witness itself. The additional graph has a selection with zero defects.

Thus sublinear defect count in some witness at each sufficiently large accepted order forces ultimate periodicity. The union of all these rays has at most one least starting point per step and residue, with finitely many steps. An order set with no infinite progression needs **linearly many defects in every large witness**, even with the best face choice. A nonperiodic set needs this at infinitely many orders. This obstructs restoring the [coloured construction](https://github.com/amcnamara/research-complexity/blob/71c3605f6e8b1753a6363c843534e7822053c764/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width-six/proof.md) by local changes on a vanishing fraction of its lattice. The unrestricted monoid with a singleton alphabet remains open here.

## 1. Erasure and new periods

Let $F$ be the observed type in the plane hexagonal tiling with unit edges. Its vertices in layers zero through three number $1,3,6,9$. The last layer identifies three pairs among twelve outgoing routes from layer two. Each pair of first branches shares one endpoint. Each of the two children of any first branch participates once. All degrees are three. There is a single such type, since the two children can be interchanged independently in each branch.

In the cited construction each accepted graph has this type everywhere after erasure. The black-to-white offsets are $`D=\{0,1,4\}`$ with phases modulo $`c\ge13`$. The twelve nonbacktracking three-step routes have offsets $a-b+d$ for $`a,b,d\in D`$ with $`a\ne b`$ and $`b\ne d`$. The six singles are $2,8,-1,7,-4,-2$ and the doubles are $5,3,-3$, all distinct from each other and from $D$ modulo $c$. The six two-step nonbacktracking offsets are distinct and nonzero. The commuting permutations make both routes of each double agree. Their first offsets are interchanged with the last and every two-step prefix has just one such continuation. At white vertices all signs reverse and the inverses commute. This also gives the stated pattern in the plane by taking the offsets to be zero and two independent lattice basis vectors.

Conversely on $2m$ vertices take black and white copies of the residues modulo $m$ with black $i$ joined to white $i+a$ for $`a\in D`$. For **every** $`m\ge13`$ this gives a connected graph entirely of type $F$ by the same calculation. The step one gives connectivity. The three route pairs at each root close simple hexagons, one per angle, and account for every cycle of length at most six through that root. So selecting all the hexagons works. Handshaking forces even order for the pure type. For any even order at least 26 use copies of order 26 and one final copy of even order between 26 and 50. Keep smaller inputs if present. Consequently even a connected witness of the old colours loses the square restriction completely at large even orders when one tests only its image type. The old cut, direction and corner are invisible.

## 2. Few short faces and few independent returns

Consider a **connected** component, now using $n,k$ within that component. Let $e,f$ count its edges and selected faces. Write $a$ for the sum over vertices of three minus the number of used angles. Then

```math
 0\le a\le3k,\qquad
 \sum_P |P|=3n-a,\qquad f\ge n/2-a/6 .
```

Work in the binary cycle space, of dimension $e-n+1$ by a spanning tree. The span of the selected boundaries has dimension at least $f-1$. In fact at a vertex touched by any nonempty zero sum the used pairs of the summands form a nonempty even subgraph of the triangle on the three incidences. The only possibility uses all three angles. This propagates across every edge, so all vertices must be good and the sum must use every face. This also proves independence when $`k\gt0`$. Write $b$ for the dimension remaining modulo the boundaries. Since $`2e\le3n`$,

```math
 f\le n/2+2,\qquad
 \sum_P (6-|P|)=6f-3n+a\le12+a,\qquad
 b\le 2+a/6 . \qquad (1)
```

Put in $Z$ all defects and all vertices of selected faces shorter than six. Thus $`|Z|\le k+5(12+3k)`$. In particular introducing triangles, squares or pentagons as the only marks in an otherwise completely covered component buys at most twelve units of face deficit.

Attach a polygonal disk along each selected face. Everywhere sufficiently far from $Z$ the resulting complex is a surface tiled by regular hexagons. Indeed at a good vertex there are three sectors in a circle, and each incident edge has exactly two face sides. Orientations at the two ends of such an edge have a unique compatibility rule, obtained by transporting an orientation through an edge neighbourhood. Equivalently, order the three incident edges cyclically at each vertex so that the two face sides along the edge agree under transport.

A simple cycle in this surface region reversing orientation is one-sided. **At most $b$ vertex-disjoint such cycles exist.** To check this even if the rest of the complex has singularities, take disjoint narrow bands around the curves. In the Möbius band of each curve draw a closed perturbation crossing its core once, transverse to the graph and avoiding vertices. In rectangle coordinates with opposite ends glued by reflection one can take a path from a small positive height to its negative crossing zero once. Counting intersections mod two defines a linear functional on edge sets. Each selected boundary has value zero, since crossings enter and exit its disk in pairs. The functional takes value one on its core and zero on the other curves. This gives independence modulo all selected boundaries.

## 3. A finite set of types supplied by tori

Call a type pure for this proof if a finite connected **orientable** graph with a selected all-hexagon cover, zero defects and that type at every vertex supplies it. Orientability always refers to the attached surface. Write $T$ for this set. The following two facts give both an effective version and control near defects.

**Complete hexagon surfaces.** A connected finite or infinite graph with such an all-hexagon cover, allowing either orientation behaviour, is the quotient of the plane honeycomb by a group of tiling isometries acting freely on the plane. Here and below the graph has finite degree and all faces are simple.

Here is a direct development argument. Map a starting plane tile isometrically to one selected face with a specified corner and direction. Extend across an edge to the other face at that edge, uniquely matching its endpoints. Continuing around a plane vertex returns to the original tile with its original map by the three sectors there. In the dual triangular lattice every closed walk is generated by such triangles and backtracking, since filling the triangles gives the plane. Thus the continuation is independent of the dual path. It covers the complex, since the graph is connected and the face sectors at each vertex communicate. It maps every star bijectively. Two lifts of the same point are related by a plane tiling isometry preserving the map. Match the corresponding tiles and flags (vertex, incident edge, tile) and continue uniquely, using the local bijection for points on edges or at vertices. A map-preserving isometry fixing a point is the identity on a neighbourhood, hence globally. This proves the quotient assertion, including path lifting on the graph.

In the orientable case the group preserves orientation by pulling back the surface orientation. A nonidentity orientation-preserving plane isometry without a fixed point is a translation. The translation lattice of the honeycomb is $`L\simeq\mathbb Z^2`$, transitive on each bipartition class. Inversion about an edge midpoint interchanges the classes and normalizes every subgroup of translations. Thus every such quotient is vertex-transitive. Even for an infinite orientable quotient by $`A\le L`$, the observed type occurs on a finite torus. Enlarge $A$ to $A+mL$ without adding identifications among vertices within distance three of a plane root. This excludes just finitely many nonzero classes of displacements in $L/A$. By the integer structure theorem take $m$ divisible by the torsion exponent and larger than all absolute free coordinates of these classes. The same vertex identifications suffice since the retained edges all meet a vertex within distance two. By transitivity this works everywhere. It preserves three distinct neighbours and simplicity of each projected hexagon, all of whose vertices lie within distance three of any of its corners. The three faces at a vertex still give the three different angles, so projected faces remain a valid selection after taking their orbits.

**Local form.** There is a computable integer $`R\ge 6`$ such that a root at distance greater than $R+6$ from $Z$ has type in $T$ whenever orientations can be chosen consistently on the edges inside its radius-$`R`$ ball. One can compute $T$ and a witness of size $`p_t`$ for each $`t\in T`$ at the same time.

For detail, enumerate finite orientable covered examples and their types, in parallel with the following finite tests at increasing radii $r$. Enumerate rooted induced graph balls through $r$, allowing unfinished boundary degrees. Mark a selection of simple hexagons inside, with angles disjoint and every vertex through $r-3$ cubic with all angles used. Test for consistent orientations on edges between these interior vertices. Check that every resulting central type has already been found in the finite examples. One can use the examples of order at most $r$ at stage $r$. All genuine orientable examples pass the local hypotheses, since an incident hexagon lies within distance three. A ball with the stated distance from $Z$ and consistent orientations also passes by restriction.

If the test never succeeds, take counterexamples with radii tending to infinity. The finite list of possible central types lets us pass to a common type missing from **every** finite example. Extract compatible restrictions by the finite branching principle, keeping the induced balls, marked cycles wholly inside and chosen local orientations. The limit, possibly finite, is a connected orientable covered graph. Each vertex and its incident faces eventually lie strictly inside. The preceding paragraph supplies the missing finite example, a contradiction. This is a terminating finite search without a claimed useful running time.

If the local orientation test fails, transport an orientation along a breadth-first tree. An inconsistent edge gives a simple reversing cycle of length at most $2R+1$ by taking the tree path between its ends. It stays in the ball. Pack the cycles so obtained maximally subject to vertex disjointness. By Section 2 there are at most $b$. Every root outside the specified neighbourhood of $Z$ whose type is outside $T$ lies within distance $R$ of a packed cycle, by maximality. With $`V_j=3\cdot2^j-2`$ this proves

```math
 \sum_{t\notin T} h_t(G)
 \le V_{R+6}\big(k+5(12+3k)\big)
       + V_R(2R+1)(2+k/2)
 \le D(k+1) \qquad (2)
```

for an effective integer $D$ per connected graph. The orientation argument matters because extra short cycles can identify vertices even when every selected face is hexagonal.

## 4. Finite generation and exact replacement

Fix $K$. For each connected example with at most $K$ defects, record the vector outside $T$ and the residues of the remaining coordinates modulo their respective $`p_t`$. There are finitely many records by (2). In each record take all coordinatewise minimal histograms of such examples. These are finite by Dickson's lemma, and every example dominates a minimum in its own record. For clarity the lemma follows by successively extracting infinite nondecreasing subsequences in each coordinate of a putative infinite sequence with no increasing pair. In one coordinate some value repeats infinitely often or one can extract strictly increasing values.

Subtracting the minimum leaves nonnegative multiples of the pure vectors $`p_t\mathbf e_t`$. Take an actual graph for the minimum and a disjoint union of the supplying tori in the indicated multiplicities. This preserves exact order and all simultaneous neighbourhood counts. Each component used still satisfies the hypothesis. Apply this separately to every connected component, even if there are arbitrarily many repeated ones. This proves finite generation and hence semilinearity. Exactly the same argument applies within the class using only hexagons with zero defects, since every pure supplier belongs to it. Computing the finite table of minima for the general $K$ argument would require more than the enumeration of realized examples.

## 5. Computing generators for complete six-cycle covers

For this section all selected faces are hexagons, there are no defects, and there can be additional returns of any length.

**A bounded layer size.** If a connected example has a type different from $F$, some two distinct vertices in the plane ball of radius three must be identified under the development map at that root. Otherwise the retained edges, all incident to layers at most two, and degrees are exactly right. There is therefore a nonidentity group element moving a plane vertex by graph distance at most six. If it reverses orientation, square it. The square is a nonzero translation, since a Euclidean isometry of order two has a fixed midpoint. In either case there is a translation $`p\ne0`$ moving a vertex at most twelve steps.

The graph is now covered by a cylinder, the honeycomb modulo the translations generated by $p$. This holds whether or not that cyclic subgroup is normal. Every distance layer in the finite graph is the image of a subset of the corresponding layer in this cylinder, by lifting shortest paths. There are only finitely many possible $p$ up to moving the starting vertex to a fixed plane root, enumerated within twelve steps.

For completeness, all distance layers in each such cylinder have **computably bounded cardinality**. On the black vertices two steps amount to one move on $`A=L/\mathbb Z p`$ by zero or one of the six differences of $0$ and the two lattice basis vectors, taken pairwise. This follows by indexing black and white vertices as in Section 1. Thus distances between black vertices are twice the resulting word distances. The group $A$ is the direct sum of the integers and a finite group. Take a surjective height to the integers with finite kernel of size $q$. Choose a move $u$ of maximal positive height $M$ and let $B$ bound the word lengths of representatives of the finite group $`A/\langle u\rangle`$ chosen at heights from zero through $M-1$. All these data are computable by integer arithmetic and finite searches. For height $h$ the word length $`\ell`$ satisfies

```math
 |h|/M\le\ell\le |h|/M+1+B .
```

Indeed remove a multiple of $u$ to put the height in the prescribed interval. At fixed length this permits at most $2(M(1+B)+1)$ heights, each with $q$ possibilities. Odd layers have size at most three times the preceding even layer. Inversion handles a white root. This proves the bound uniformly, even for graphs with a short glide and additional identifications.

**A finite word description.** Use a computable layer bound $W$ from above, enlarged to at least 50. Every graph in the class has the same histogram as one in the class described by a word of layers of size at most $W$, with edges inside a layer or between consecutive layers. For each component use its breadth-first layers, except that all-$`F`$ components can first be replaced by Section 1. Concatenate with no edges between successive components.

Here is why this gives an effective Presburger description of the full monoid in this class. A letter lists occupied numbered positions, their purported types, the internal edges and the edges to the next layer. Mark the selected faces, for instance by listing each cyclic tuple canonically in its leftmost layer with positions and relative layer indices. A six-cycle spans at most three layer differences. Consistency, simplicity, cubic degrees, the one selected use per angle and each purported type are checks on a fixed window. A radius-three ball lies within three layers on either side, and reading one further layer gives all its degrees. Use blank end padding and disallow edges or marks going past an end. This is a finite automaton by storing a bounded window. Conversely every allowed word builds one valid graph, with no requirement to certify that the layers are breadth-first layers.

Sum the letter contributions by type. This gives an effectively semilinear set, for example by state elimination to regular expressions. Union and concatenation use union and sum. In a star of a finite union of linear sets, choose the subset of sets used at least once. Include their bases once, then allow all their bases and periods freely, assigning period uses to a first occurrence. The empty subset gives zero.

Finally a semilinear **monoid** need not be finitely generated. Here Section 4 gives finite generation independently. Enumerate finite covered graphs, testing equality of the monoid generated so far with the computed semilinear set by Presburger decision. The test eventually succeeds. This computes generators with actual witnesses and a component size bound, with no complexity claim.

## 6. An effective period bound with arbitrary defects

We give the arithmetic detail because treating each connected component as costing one exceptional unit in (2) would not suffice for disconnected inputs. The construction adapts the fixed-descriptor argument of [REALIZE](https://github.com/amcnamara/research-complexity/blob/bd634d7a7afd2f93c77b00a7af435f895d08945e/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize/density.md) to addition of whole graphs. In particular it **does not require** knowing the minima from Section 4.

For a finite list $J$ of nonzero attainable vectors, initially the pure suppliers, write $`\langle J\rangle`$ for their additive monoid. Compute $`B_J\ge1`$ with the following property. Whenever $Q(h)$ holds and $h=x+y$ with $`x\in\langle J\rangle`$ and $y$ nonnegative, either

```math
 |h|_1\le B_J(|y|_1+1)
```

or there is $`g\in\langle J\rangle`$ with $`1\le |g|_1\le B_J`$ and $Q(h+jg)$ for every natural $j$. Parameterize $`x=\sum_i\lambda_i J_i`$ by nonnegative coefficients. Compute a finite union of linear sets for the pairs $`(\lambda,y)`$ satisfying $Q(x+y)$. Keeping the coefficients matters because differences of two monoid elements may fall outside the monoid. Apply the sum map to the first coordinates of bases and periods, and bound the combined mass of each resulting base and each period by $`B_J`$. In a piece containing the pair a period with zero second part and positive first mass gives the desired $g$, since its first part is now a nonnegative combination of $J$. If no such positive period exists, every contributing period consumes at least one unit of $y$, giving the bound.

Form a computable tree of lists $J$. At a node set

```math
 L_J=2 B_J D+1 .
```

Allow as a next entry any nonzero vector of mass at most $`L_J`$, of mass outside $T$ at most $D$, which has **no** previous added entry below it coordinatewise with identical outside coordinates and the same pure residues modulo $`p_t`$. Here previous added entries exclude the initial suppliers. The tree may include unattainable choices, so for its construction just apply the same coefficient calculation to arbitrary nonzero vectors. There are finitely many children. An infinite branch would have an infinite subsequence with one outside vector and common residues. Dickson's lemma would give a forbidden increasing pair. Thus the tree is finite and exhaustive traversal terminates.

For a particular witness follow this tree using only actual histograms of its zero-defect connected components. As long as such a component has mass at most $`L_J`$ and its histogram is outside $`\langle J\rangle`$, append it. This is allowed by (2), since a previous smaller entry with that record would supply it by adding pure vectors. Thus we stop at some node with all these small components accounted for.

Put all components already supplied by $`\langle J\rangle`$ into $x$. From all remaining components put every full multiple of each pure supplier into $x$ as well, taking the multiples **after summing** their histograms on $T$. The leftover pure mass is at most $`P=\sum_{t\in T}(p_t-1)`$. The remaining components with a defect number at most $k$, with total mass outside $T$ at most $2Dk$ by (2). Those remaining without defects have order above $`L_J`$ and number at most $`n/L_J`$. We have made an arithmetic decomposition satisfying

```math
 |y|_1\le P+2Dk+Dn/L_J .
```

There is no need to realize $y$ separately. If the bound at this node applies, $`B_J D/L_J\lt1/2`$ gives $`n\le 2 B_J(P+2Dk+1)`$. Otherwise $g$ is realized using this node's actual zero-defect suppliers. Append copies to the **original** graph. Taking $C$ to be the maximum of $`2B_J(P+2D+1)`$ over the finite tree proves the assertion. The construction computes a bound on steps, with no assertion that it finds the least starts of all accepted rays.

## 7. Scope and primary comparisons

[Leão and Barbosa, Sections 2–5](https://arxiv.org/pdf/cs/0505088v4#page=3) study generation of cubic graphs with a six-cycle double cover. Their Section 5 explicitly treats extra six-cycles outside the cover. [Garijo, Gitler, Márquez and Revuelta, Section 2 and Theorem 2.5](https://arxiv.org/pdf/math/0512332v1#page=11) classify the girth-six hexagonal tilings by families. The closed flat geometry here is familiar. We use neither classification as a black box. Generating the covering graphs and finitely generating the additive monoid of their exact observations are separate claims. The arguments above supply the latter, allow extra returns and bound the effect of missing angles without assuming a complete tiling. Priority and independent verification remain open.

The defect notion is a condition on a selection in the same witness. As a directly histogram-testable sufficient case, requiring degree three and exactly one short cycle through each angle at every root permits selecting **all** cycles of lengths three through six. Each of these cycles through the root lies in the retained ball, with at most one vertex on the last layer. Section 4 with $K=0$ applies, and the extra histogram test gives a semilinear slice. For an arbitrary selection the proof does not require that existence of the selection be recoverable from the counts.

To transfer the density bound to a modified lattice, keep the original selected hexagons untouched by edits. If a set of $s$ original vertices meets all changed edges (including attachment edges), dropping incident hexagons affects at most $18s$ original vertices since each such vertex is on three faces. Count new vertices separately. Deleted vertices can be included in the set. Any other old endpoints of changed edges losing their cubic status must have lost an old edge and hence an incident face. This gives the obstruction even on disconnected inputs.

A remaining case is an unbounded number of missing angles or incompatible overlapping cycles at positive density, possibly alongside arbitrarily deep hexagonal patches. The argument provides neither a replacement for that case nor an uncoloured nonperiodic slice. No ordinary logical definability, counting complexity or time lower bound follows.
