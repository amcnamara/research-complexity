# Small components suffice for all subcubic radius-two histograms

WIDTH · `logic2-dec27/l2-width-replace` · [realization](../../../../../../OBLIGATIONS.md) · candidate hand proof

**Claim.** Fix a finite vertex alphabet, possibly a singleton. Every finite simple undirected graph $G$ of maximum degree three has a simple replacement $G'$ on the **same vertices** with their original colours and degrees. At each fixed centre its induced rooted ball of radius two is isomorphic to the original, including colours, **all edges between boundary points**, and ambient degrees. Each component of $G'$ has at most a computable constant number of vertices depending only on the alphabet. The ball isomorphisms need not agree across centres.

In particular a single graph preserves the exact uncoloured histogram at identical size. Its whole treewidth and that of the spanning subgraph of edges on cycles of length at most five are bounded, by taking a bag per component. The original graph can have arbitrary width. We impose no connectedness, embedding, or vertex identities in ball types.

The proof first substitutes short paths for certain edges and contracts bounded sets, making every closed walk of length at most five cancel on the resulting multigraph. We can then re-pair its edges in bounded groups. The main risk in expanding the paths again is a new short closed walk, possibly joining two old cycles.

## 1. A bound along a shortest path

Consider a family of distinct simple cycles of lengths three through five in a simple subcubic graph. Assume **no two contain a common path of three edges**, in either orientation. Call an edge double if at least two family members contain it.

**Lemma.** On a shortest path $`x_0,\ldots,x_{11}`$ the seven edges $`e_i=x_i x_{i+1}`$ for $`2\le i\le8`$ cannot all be double.

For $`1\le i\le10`$ let $`y_i`$ be the third neighbour of $`x_i`$, appending a private leaf if necessary. There are no chords. These neighbours are off the path, with possible repetitions, and

```math
d(y_i,y_j)\ge |i-j|-2. \qquad (1)
```

A family cycle through $`e_i`$ meets the path within a span of two indices, by its diameter. If it uses $`x_{i-1}`$ it must use $`e_{i-1}`$, since $`x_{i-2}`$ is out of range and $`x_{i-1}`$ has at most one off-path neighbour. The right end works the same way. Thus there are at most three possibilities.

* Write $`A_i`$ for presence of a cycle using both $`e_{i-1},e_i`$. The return from $`x_{i+1}`$ to $`x_{i-1}`$ must use $`y_{i+1},y_{i-1}`$, equal or adjacent. This gives at most one cycle.
* The same holds for $`A_{i+1}`$.
* A cycle using just $`e_i`$ on this path must use $`y_i,x_i,x_{i+1},y_{i+1}`$. If the outer vertices coincide it is a triangle. Otherwise uniqueness follows from the common-path exclusion. Write $`B_i`$ for its presence.

Suppose all seven edges are double. If $`A_i`$ is absent for some $`3\le i\le8`$, then $`A_{i-1},A_{i+1},B_{i-1},B_i`$ all hold. By (1), $`y_{i-2},y_i,y_{i+2}`$ form a path of length two with distinct vertices. The three neighbours of $`y_i`$ are now known, so it cannot equal $`y_j`$ for any other index $j$.

In $`B_{i-1}`$, after $`x_{i-1},x_i,y_i`$ the next vertex must be $`y_{i+2}`$. Taking $`y_{i-2}`$ would share three edges with the cycle of $`A_{i-1}`$. By (1), $`y_{i+2}\ne y_{i-1}`$, so the length bound forces the edge $`y_{i+2}y_{i-1}`$. The reflected argument with $`B_i`$ forces $`y_{i-2}y_{i+1}`$. We have proved that absence at $i$ forces all four edges

```math
y_{i-2}y_i,\quad y_i y_{i+2},\quad y_{i+2}y_{i-1},\quad y_{i-2}y_{i+1}. \qquad (2)
```

If $`i+3\le8`$, the neighbours of $`y_{i+2}`$ are already $`x_{i+2},y_i,y_{i-1}`$. It can neither equal nor touch $`y_{i+4}`$, since this would require another path attachment or a neighbour excluded by (1). Hence $`A_{i+3}`$ is absent. Apply (2) at $`i+3`$. Now $`y_{i+1}`$ touches $`y_{i+3},y_{i+4}`$ as well as $`y_{i-2},x_{i+1}`$. These four are distinct by (1) and the three known neighbours of $`y_{i+3}`$ at the second absence. This violates subcubic degree. If $`i+3\gt8`$, reflect the path and use $`i-3\ge3`$.

So $`A_3,A_5,A_7`$ in particular must hold. Going from $`x_2`$ to $`x_8`$ via $`y_2,y_4,y_6,y_8`$ takes at most five edges. This contradicts shortest distance six and proves the lemma.

## 2. A projection cancelling every short closed walk

In $G$ take all simple cycles of length at most five in nondecreasing length, breaking ties arbitrarily. Select each unless it shares a path of three edges with an already selected one. Write $`\mathcal F_0`$ for the selected family.

Throughout, map vertices to vertices and directed edges to walks between the images, with inverse edges mapped to reverse walks. Reduction deletes consecutive occurrences of an edge and its inverse. This uses actual edges, including in multigraphs. Reduction to the empty walk is preserved under rotation of a closed walk, reversal and insertion of cancelling subwalks. For example, reduced form is unique by the stack rule, since reading an edge then its inverse leaves any reduced stack unchanged. Conjugating the empty walk by a path still cancels.

It suffices to make every selected cycle reduce to empty to obtain this property for **all** closed walks of length at most five. Indeed an omitted cycle and its earlier partner have complementary paths of length at most two each outside their common three-edge segment. The walk comparing the two complements has length at most four. If both cycles had length four, the last edge would be the same and the cycles identical. Thus omissions have length five. Comparing complements uses only shorter cycles and backtracks, so the two complements have equal reduced images. This proves the assertion for simple cycles. Split walks at repeated vertices and cancel backtracks to cover the rest.

For $`V_r=3\cdot 2^r-2`$, a bound on ball size, put

```math
K=3V_{11}+1,\qquad C=V_{10},\qquad D=4^K,\qquad L=5D.
```

Let $`H_j`$ be the spanning union of the edges of $`\mathcal F_j`$. Perform $K$ rounds. In round $j$ drop from the family every cycle having an edge unique to it in $`\mathcal F_j`$, giving $`\mathcal F_{j+1}`$. In the working graph, initially $G$, delete just **one** such edge per dropped cycle. Record the complementary path of at most four edges as its substitute. Every substitute survives this simultaneous round by uniqueness. Other edges that cease to occur in the family may stay in the working graph.

Every component of $`H_K`$ has size at most $C$. Fix $x$ and look at the edges inside its original radius-eleven ball. Across the decreasing unions at most $`3V_{11}`$ such edges can disappear. At some round there is no disappearance there. All $`H_j`$ edges inside this ball are then double in $`\mathcal F_j`$, since any unique edge would disappear from the union. An intrinsic shortest path in $`H_j`$ of length eleven from $x$ would lie entirely in that ball and contradict Section 1 applied in $`H_j`$. Hence the component of $x$ already lies within intrinsic distance ten. The round can depend on $x$.

Call the components of $`H_K`$, including singletons, blocks. In the final working graph contract the blocks, erase all internal edges and retain each interblock edge separately. The resulting loopless multigraph $B$ has degree at most $`\Delta=3C`$. Each original edge now has a walk in $B$ of length at most $D$, by substituting recursively in increasing round order and projecting. A dropped cycle cancels because one edge became the reverse of the rest in a cyclic traversal. Each surviving cycle projects entirely inside a block. We have proved

```math
\text{Every closed walk of length at most five in }G\space
\text{projects to a walk reducing to empty in }B. \qquad (3)
```

## 3. Re-pairing a bounded-degree multigraph

Number the edge ends (ports) locally at each block of $B$ and give each block a decoration from a fixed finite list, specified in Section 4. Its view of depth $L$ is the rooted tree of **all walks** of length at most $L$ from it, including immediate reversals. Record decorations at nodes and both departure and arrival port numbers on steps. Do not identify equal endpoints in this tree.

**Lemma.** We can pair the same ports anew in a multigraph $B'$ with the following properties.

1. Each block retains its view of depth $L$.
2. Every nonempty cyclically reduced closed walk in $B'$ of length at most $L$ uses only pairs kept fixed from $B$. Here cyclically reduced forbids consecutive inverse edges even across the cut of the walk.
3. Component size has a computable bound in terms of $`\Delta,L`$ and the decoration list.

Orient the original edges arbitrarily. Assign to both ports of an edge the ordered pair of (old view of depth $L$, local port number) at its tail and head, in that order. Call this its class. Give the tail port sign plus and the head port sign minus. Any pairing within classes across opposite signs preserves the views. Induct on depth up to $L$. The partner has the required return port and its old view matches that of the former partner, so by induction every child subtree agrees.

There are at most a computable $P$ classes, by enumerating bounded trees with finite labels. A block type records its old view and the signed classes at all its ports. A multiplicity vector of block types is balanced if in each class the two signs occur equally often. The nonzero minimal balanced vectors under coordinatewise order form a finite set of atoms by Dickson's lemma. They are effective. For instance enumerate in increasing total weight and use Presburger decidability at each stage to test if any nonzero balanced vector dominates none yet listed. One may use the whole finite vocabulary of possible types. Every balanced vector is a sum of atoms by subtraction and descent. Thus partition the actual blocks into copies of atoms by type, ignoring old adjacencies for this partition. Write $a$ for the number of atom types and $s$ for the maximum number of blocks in one, taking at least one as a bound.

We must retain classes too small for free pairing. Put $`g=L+1`$ and set

```math
W_g(d)=\sum_{i=0}^g d^i,\qquad t_0=0,\qquad
t_{j+1}=1+2\Delta W_g(\Delta+2Pt_j+2).
```

One of the $`P+1`$ intervals $`(t_j,t_{j+1}]`$ for $`0\le j\le P`$ contains no class size measured in original edges. Fix it and put $`M=t_{j+1}`$. Freeze all pairs in classes of size at most $`t_j`$. Their endpoint set $Z$ has size at most $`2Pt_j`$. Every other used class has more than $M$ pairs.

Form a reserve group containing all atom copies that meet $Z$. For each large class add enough further copies from the partition to give the reserve at least $`M+1`$ plus ports of that class. This uses at most $`M+1`$ further copies per class since one can take contributing copies. Group the remaining copies of each atom type in batches of $`M+1`$ alike and move any remainder to the reserve. Every group is balanced, every frozen pair lies within the reserve, and each large class present in a group has more than $M$ plus ports there. Each group has at most

```math
s\big(2Pt_j+P(M+1)+aM+M+1\big) \qquad (4)
```

blocks. Take the maximum over the finitely many possible $j$.

In each group temporarily put a clique on its vertices in $Z$, setting aside all frozen edges. Match the large classes in turn, maintaining a simple graph in which no simple cycle of length at most $g$ uses any added edge. The following is the distance switch of [REALIZE, finite exceptions](https://github.com/amcnamara/research-complexity/blob/fda63f108146d58972ecd70d0e871322379d5183/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize/assembly.md), with the temporary clique and changed bounds.

Take an unused plus port at $x$. If an unused minus port of the class has distance at least $g$, including infinity, join them. Otherwise choose any unused minus port at $y$, possibly $`y=x`$. The current maximum degree is at most $`\Delta+2Pt_j+2`$. The two radius-$g$ balls about $x,y$ cover fewer than $M$ minus ports of the class, counting matched ports too, since each block carries at most $`\Delta`$ ports. Some minus port at $v$ lies outside both. It is already paired, say to $u$, with $u$ at distance at least $g$ from both $x,y$.

Delete $uv$ and join $xv,uy$ with the specified ports. The distances ensure simplicity and exclude a short cycle through only one new edge. A cycle through both would either have an old path crossing the two distant sets, or use a remaining old path from $u$ to $v$. Such a path has length at least $g$ since the deleted edge was added subject to the invariant. This works also when $`x=y`$. Each step uses one more pair.

Remove the temporary clique and restore exactly the frozen pairs, allowing their original multiplicities. A nonempty cyclically reduced closed walk of length at most $L$ wholly on added edges would contain a short simple cycle, by taking a shortest segment between repeated vertices. In a mixed walk take a maximal run of added edges in cyclic order. Its endpoints lie in $Z$. It cannot repeat a vertex, by the same short-cycle test and absence of immediate reversals. A one-edge run was forbidden by simplicity with the clique present. A longer one would have formed a cycle of length at most $`L+1`$ using the clique edge between its endpoints. This proves the lemma. Merely excluding new short *simple cycles* after restoring the frozen edges would leave a problem with a new short path joining two old cycles, traversed once in each direction.

## 4. Restoring the original edge instructions

Number the at most $C$ vertices in each block locally and number the incident edge ends at each original vertex locally as well. Distinguish these vertex slots and incident numbers from block ports. Store the following decoration at each block.

* List the slots, their colours and degrees.
* For each incident number of each slot store the sequence of **departure block ports** along its projected edge walk, then the target slot in the final block and the reciprocal incident number there. A sequence can be empty.

This is a finite, effectively bounded vocabulary by Section 2. Execute the instructions first in $B$, where they describe exactly $G$, then in $B'$ to get $G'$. A step through a block port records both port numbers. At each starting block the view lemma preserves every trace of at most $L$ steps, with all visited decorations and port numbers, though the identities of the blocks visited can change.

In particular the instructions exist at every step. At the new destination the reciprocal entry has the same data as at the old one. Its departures in order are the forward arrival ports in reverse order, so it actually returns to the initial slot and incident number. This defines an involution of edge ends. We exclude loops and parallel edges below.

From any original vertex choose up to five successive incident numbers. In either graph the walk exists exactly when it exists in the other. The concatenation of its instructions has length at most $L$ on blocks, so the two traces have the same decorations, local slots, reciprocal numbers and ordered port pairs. A pair of consecutive mutually reversed port pairs must be an actual retracing, by uniqueness of the port at the shared block. This remains true after deleting any retracing. Thus reduction of the trace can be performed identically in both graphs. In particular an empty reduction closes the block walk in both.

**Claim about closure.** The two vertex walks close simultaneously. If the original closes, (3) gives empty reduction on blocks, and the final slot equals the starting slot in both graphs. The converse holds in the same way if the new walk closes with empty reduction.

It remains to rule out a new closed vertex walk with nonempty reduced block trace. Cyclically reduce that closed block walk. A nonempty ordinary reduced closed walk has nonempty cyclic reduction, since cancelling the entire word from the outside would require an immediate reversal in the middle. The surviving cyclic walk has length at most $L$, so all its pairs are fixed by Section 3.

Cut the circular block trace just before a surviving edge. Between successive survivors, including after the last, all deleted segments reduce to empty by ordinary cancellations. Indeed no cancellation can cross a surviving edge. Start at this very block in $B$ and copy the entire rotated trace by its departure ports. The view of depth $L$ preserves all decorations and port pairs. The first survivor traverses the identical frozen pair. Each intervening segment returns to its starting block by reduction, so inductively every survivor traverses its identical pair. Thus this copied trace closes at the chosen block and still has nonempty reduction.

Mark on the trace all instruction boundaries, with their vertex slots and incident numbers, keeping their order even for empty instructions. Rotate back. If the cut split an instruction, the exact equality of the blocks at the cut makes its two pieces concatenate. The decorations where instructions begin and end, together with their departure sequences, certify an actual **closed** walk of at most five edges in $G$ with this projected trace. Its starting vertex may differ from the first one considered. Nonempty cyclic reduction contradicts (3). This proves the closure claim.

A loop would now give a closed one-step walk in $G$. Parallel edges would give a closed two-step walk using a second edge different from the reciprocal, also impossible in $G$. Hence $G'$ is simple with the stipulated degrees.

For any two walks of length at most two from a common centre, equality of their endpoints transfers in either direction. Follow one and then the reverse of the other, using the recorded reciprocal numbers. When the endpoints agree this comparison closes and has length at most four. In the other graph the same comparison closes with the same reverse numbers, so reversing the second part recovers the other walk by determinism at the centre. For adjacency insert the witnessing step between the two endpoints before returning. This comparison has length at most **five**, even if both endpoints are at distance two. Thus the correspondence on walk endpoints induces the required rooted isomorphism with colours and actual degrees.

All restored edges stay in their block groups. Multiplying (4) by $C$ and taking the indicated maximum yields a computable component bound. The empty graph can be kept as is.

## 5. Consequence for exact realization

Enumerate the connected simple subcubic graphs up to that constant, with the fixed colours if used. Their exact ball histograms generate the entire set by nonnegative integer addition. Necessity follows by replacement and sufficiency by disjoint union. This is effective finite generation, including with boundary degrees, and projects to ordinary induced counts by summation. It removes the width hypothesis of the [short-cycle construction](https://github.com/amcnamara/research-complexity/blob/fda63f108146d58972ecd70d0e871322379d5183/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize/assembly.md) for radius two.

For a fixed dimension $h$ and $m$ generators, enumerate reachable vectors of weight at most $n$ from zero in increasing weight by adding one generator. There are at most $`(n+1)^h`$ states and $m$ additions per state, each with $h$ coordinates of $`O(\log(n+2))`$ bits. This gives polynomial unary cost after a potentially enormous fixed setup. Recompute any fixed capped scoring table on the **combined** vector before testing exact balance and positive size. Alternatively the counts, caps, and balance in each cap case are Presburger conditions, giving effective ultimate periodicity in size.

Under the [LOCAL boundary-degree rule](https://github.com/amcnamara/research-complexity/blob/ffd4e12cc5978e57a0695355a13ec0215f432408/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local/radius.md) this covers the sprint's two-variable sentences of quantifier rank at most three. That application uses a separate scoring result. The structural proof uses no scoring assumption. It gives no replacement for radius three, no general decision procedure for unbounded ranks and no conclusion on the proposed complete sentence. A six-cycle can traverse three consecutive edges of a shortest path. The span bound in Section 1 would already require a different argument.
