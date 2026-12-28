# Two votes and the rank-four record on the same labelled graph

COUNT · [plain proof and notation](plain.md) · [two-vote check](mixed.py)

The plain construction yields two refinements at different levels of dependence.

* **Direct claim.** Count labelled simple subcubic graphs by the numbers of vertices with each of the four truth patterns for $`\phi_6,\phi_{8c}`$. The input is just unary size, and the cost is polynomial bit time. This uses the small region from the [earlier six-step proof](https://github.com/amcnamara/research-complexity/blob/6dd47c3bc254381194bdb59dbec3e65746489e21/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-six/plain.md#a-region-with-at-most-two-edges-leaving), recalled below.
* **With the earlier rank-four counting argument**, refine the four classes by the ordinary rank-four record at **that same vertex**, with the same form of time bound. This needs the [signed link transfer](https://github.com/amcnamara/research-complexity/blob/439a7e3b4ee74f65fecf8a816d062b11bc5a0b4f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-contacts/count.md) and its premises. We give the additional projection check for three exits.

## Selecting two kinds of success

Use $`I_r\subseteq\{6,8c\}`$ for the successful tests at $r$. Independently select $`J_r\subseteq I_r`$ at every root. For each selected test include its own region in the family for that selection. A root with both selected contributes two intersecting regions and one variable. For the direct count use a constant index $i$ at every vertex. For the record refinement let $`i(r)`$ be the record. Compute

```math
 R_n(\mathbf t)=\sum_G\sum_{(J_r\subseteq I_r)_r}\prod_r t_{i(r),J_r}.
 \qquad (6)
```

Substitute

```math
 t_{i,J}=\sum_{L\subseteq J}(-1)^{|J|-|L|}z_{i,L}.
 \qquad (7)
```

The sum over $`L\subseteq J\subseteq I_r`$ of the sign for fixed $L$ is one for $`L=I_r`$ and zero otherwise. Hence the contribution at each root is exactly $`z_{i(r),I_r}`$. The output retains the intersection of the two success sets as well as both marginals.

For $`\phi_6`$, write $B,C$ for the exact second and third layers, $`p(x)=|N(x)\cap B|`$ for $`x\in C`$ and $`H=\{x\in C:p(x)\lt\deg x\}`$. The selected test requires a nonempty $H$ covered by one vertex in $B$. Thus $`|H|\le 2`$. Take

```math
 K_2\cup(C\setminus H)\cup\{x\in H:p(x)=2\}.
```

Every omitted spare vertex costs one outgoing edge from $B$. Every included spare vertex has at most one edge to spare. Thus the cut is at most two, and the internal diameter at most six. For $`\phi_{8c}`$ use (2) of the plain proof. No covering vertex is chosen as auxiliary data for either test.

Apply the overlap lemma to this **mixed** family. A cut of size at most two needs no condition on its terminals. The lemma still gives the layer bound and ensures that every part with three exits, except possibly a bare singleton, has three distinct inner ends. In particular a new six-step region inside an existing three-exit region is allowed. Overlaps can also merge regions of different kinds. The edge marks in the inner table refer to membership in a common selected region of either kind.

For each numbered end add the actual degree at its inner vertex and the requested degree of its remote vertex to the type. The first is checked at the inner vertex. Check the second against the first on the other side of the bundle bijection. Give equal remote vertices equal requests within a port. It is sufficient to omit requests at bare vertices, which have no selected tests. For each selected six-step test require $`K_2`$ internal. Then the whole third-layer list and its parent sets, including all identifications across outgoing edges, are available from the inner graph, the ports and the remote equalities. The degrees give the spare bits. Require success and containment of the specified six-step region. The fourth-layer test remains as in the plain proof. These conditions determine the selected regions in every accepted expansion. No condition is placed on unselected tests.

Equation (5) now applies with selection bits and the factors of (6) instead of the one selection count. Include the empty-selection variable at uncovered singletons. Requests have one correct value in a completed graph. Matching compatible bundles and counting exit orders therefore still gives weight one per labelled graph with these selected subsets. There are finitely many types and variables as before. Equation (7) increases absolute mass by at most $`4^n`$. This proves the first claim. There is no order cutoff in the argument.

## Adding the rank-four record

The record is the [rooted induced two-ball with ambient degrees and a set of third-layer rows](https://github.com/amcnamara/research-complexity/blob/439a7e3b4ee74f65fecf8a816d062b11bc5a0b4f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-contacts/records.md#initial-information). We need the calculation of the records on the expanded graph. A table of their populations on the quotient would lose the attachment identities.

### Boundary data

Let $Q$ be the simple quotient. In each piece record all inner vertices at internal distance at most five from any terminal. Use one slot per such vertex, even if several terminals can reach it. Store their induced graph, true degrees, selection bits and numbered attachments. The number $h$ of slots is at most $`3V(5)`$. Check the prescribed data and membership by the layer window and a mask of slot numbers. Count all orders of the $h$ vertices in the inner table, with the extra divisor $h!$ in (5). An individual labelled object has exactly $h!$ such orders even with repeated descriptions.

Vertices at internal distance at least three from every terminal have all walks of length at most three inside the piece. Calculate their records in the inner table using ambient degrees. This includes all vertices of a piece with no exits. Calculate all other records, including those of bare vertices, in the outer sum. For these roots, walks through three stay in the retained slots and bare vertices. In a starting piece use $`2+3=5`$. Any other entry into a piece starts at a terminal. This remains true when steps pass directly between pieces.

One retained step projects to zero or one quotient step. The local data of an edge of $Q$ include the whole bundle bijection. Thus exits with repeated ends are distinguishable and the arrival slot is known. For short comparisons use specified departure and arrival ports, giving partial injections by path reversal. A walk returning to its start in the retained graph is equivalent to its projection returning and its end slot agreeing with its starting slot. All tests of at most five steps transfer this way. One may use port orders induced by the slot and exit names on retained incidences. Store just one slot at a bare vertex. Throughout the projection argument the first contraction has the **full connected pieces** as fibres, including any omitted vertices.

### What remains to test

Use the [record reduction](https://github.com/amcnamara/research-complexity/blob/6dd47c3bc254381194bdb59dbec3e65746489e21/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-six/joint.md#reducing-the-record-tests). For precision, write $A$ for layer one. Of the second-layer vertices having a neighbour outside $A$, let $P$ be those missing some nonleaf of $A$. The other class touches every such nonleaf. The row at a third-layer vertex records whether it touches and misses a member of each class and has an edge outside $B$. Join equal outgoing incidences from $B$ into blocks when their sources are within three steps of each other inside $`K_2`$. This uses a comparison of length at most five. Equal ends shared between several blocks can only use sources in $P$, since a source in the other class shares a parent with each source. Splitting such a contact into its blocks preserves the row set if it misses a member of $P$ and has a spare edge. The remaining tests have contact size $k$ and degree $d$ given by

```math
 k=d=2,\qquad k=|P|=2,\ d=3,\qquad k=d=3. \qquad (8)
```

These compare entire blocks with distinct sources via paths of length three to their proposed common end. A positive answer identifies a whole contact, by degree or by exhaustion of $P$ and the common-parent rule.

Apply the [rank-four passes](https://github.com/amcnamara/research-complexity/blob/439a7e3b4ee74f65fecf8a816d062b11bc5a0b4f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-contacts/records.md#shortening-with-controlled-numbers-of-choices) to $Q$, obtaining $J$. Try the short comparisons there. A common path of length at most two to the ends of all arms suffices, since one arm costs at most three. For pairs also compare matching intermediate points and then the two suffixes by short tests. Always compare the terminal slots at every projection stage. These positive answers are sound. Suppose a true comparison remains undecided. Then every arm stays a shortest path of length three at every stage.

### Pairs with the new pieces

For either pair case the union of the two arms must still be a simple hexagon throughout. A repeated intermediate point must be at equal depth and would persist, allowing the suffix test. A piece of quotient degree at most two on a surviving hexagon is excluded by the first patch and low-degree passes as in the [two-exit argument](https://github.com/amcnamara/research-complexity/blob/6dd47c3bc254381194bdb59dbec3e65746489e21/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-six/joint.md#pairs-after-the-additional-contraction). A patch touching the cycle takes an edge, and any surviving degree-two cycle vertex forces loss of a cycle edge in the low pass. The **new case** is a piece of quotient degree three. An intact cycle entering and leaving such a piece at one original vertex requires two cut edges at that vertex. Its three terminals are distinct. Traversing any internal edge instead shortens the cycle. Thus all six vertices are bare and cubic already in $Q$. In particular the degree-two endpoint case is impossible.

For the covering pair we must also check the parts **off** the hexagon. Write it as $`r,a,b,x,b',a'`$ in order. Let $v$ be the third neighbour of $r$. If a leaf it stays bare and its absorption at $r$ leaves low degree on the next pass. Otherwise all three first neighbours are active, so the class covering them and having another neighbour is empty by degree. Only $b$ and $`b'`$ in $B$ can have edges out of $A$.

The extra neighbour $w$ of $a$ cannot be $`b'`$, since these two sources have no common parent. If $`w\in A`$ there is still a triangle through $`r,a`$. Otherwise $`w\in B`$ has every neighbour in $A$.

* A leaf stays bare.
* If cubic, $w$ touches $`a,a',v`$. It cannot be in a three-exit piece because its two edges to the cycle would have the same terminal. In a smaller-cut piece they would exhaust the exits, so $v$ would have to belong as well, giving a further exit to $r$. Hence $w$ stays bare. There is still a copy of $`K_{2,3}`$ with sides $`r,w`$ and the images of $`a,a',v`$.
* If of degree two, $w$ joins $a$ to $`a'`$ or $v$. A nonsingleton part containing it would have to contain the second neighbour, necessarily $v$, giving a triangle through $`r,a`$. Otherwise $w$ is a degree-two vertex of $Q$ between $a$ and another neighbour of $r$.

In the last alternative a patch avoiding the cycle cannot take this bare $w$, or its second neighbour if off-cycle, by the two internal edges needed at each patch vertex. The first low pass then makes a triangle through $`r,a`$ or reduces a cycle degree by parallel-edge simplification when both low vertices attach to the cycle. A persisting triangle is hit by the triangle pass. Its absorption into the cycle instead lowers a cycle degree. The additional low passes handle these reductions as in the cited argument. This exhausts the covering pair.

### Triples and normalization

For the last case of (8) the [triple argument](https://github.com/amcnamara/research-complexity/blob/6dd47c3bc254381194bdb59dbec3e65746489e21/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-six/joint.md#triples-after-the-additional-contraction) uses only connected fibres for the first contraction. The far endpoint has all three incident edges on the arms. Membership in any nonsingleton piece would lose a step. Throughout subsequent contractions all its neighbours are on the arms. Immediately after square shortening the three penultimate vertices must be distinct or the last low pass shortens an arm. If a low endpoint has no attached or matched edge, it has only low neighbours and maximality forces a contraction at one of them along an arm. Before square shortening, a shared first step would thus give a square through the far endpoint, which would lose a step. So the first steps were distinct up to that stage, exhausting all incidences of $r$. The same reasoning now applies to $r$ as to the far endpoint. The last low pass cannot merge two vertices of the same intermediate level, since its fibre would have four outgoing edges before simplification, exceeding the bound of three in that pass. The only remaining true test is a genuine link of three internally disjoint three-step paths in $J$, with matching terminal slots.

For clarity about multiplicity, fix an assembled decorated connected $Q$, a single auxiliary anchor **on a quotient vertex**, and the earlier choices through $J$. Let $`\Omega`$ be its true directed link descriptions. Use $`f(L)`$ for the outer product of record letters in (6) evaluated with the link bits in $`L\subseteq\Omega`$ and a fixed total convention on partial answers. Include one formal type variable for each part in the product. Selection and the boundary verification are already fixed and independent of the link bits. Under the [selector](https://github.com/amcnamara/research-complexity/blob/439a7e3b4ee74f65fecf8a816d062b11bc5a0b4f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-contacts/selector.md) and [inverse transfer](https://github.com/amcnamara/research-complexity/blob/439a7e3b4ee74f65fecf8a816d062b11bc5a0b4f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-contacts/transfer.md) the sum over presentations $`\pi`$ of each active list $T$ is one. Hence

```math
 \sum_{T\subseteq\Omega}\sum_\pi w(T,\pi)
   \sum_{L\subseteq T}(-1)^{|T|-|L|}f(L)=f(\Omega).
```

The supersets of any proper $L$ cancel in pairs. All new factors are available as finite decoration, short tests and the stated link queries. They are common to every root in the sense that there is a single list $L$ on the graph. The auxiliary numbering and orientation averages of the earlier argument are separate from the physical exit numbers and bundle bijections here.

Use this weighted decorated count **in place of** the simple matching sum on $Q$ in (5), including assignment of its types. Do not multiply again by the matching count or type multinomial. Use the [zero-anchor and one-anchor extraction](https://github.com/amcnamara/research-complexity/blob/439a7e3b4ee74f65fecf8a816d062b11bc5a0b4f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-contacts/count.md#removing-the-unanchored-presentations) before substituting the inner series. For target $n$ use the same available types, with some admissible inner realization through $n$, at all quotient orders. The choices factor by quotient component and a component of order $s$ has $s$ anchors, so the earlier triangular argument still removes all arbitrary unanchored weights. Substitute the series for each type with its deep-root letters and extra slot divisor, perform the size extraction and then (7). The type variables have fixed dimension. Slot factorials are bounded by a fixed constant per part. Thus the earlier polynomial bit bound and (5) still apply.

The record table is valid at every order. To convert it into simultaneous actual rank-four votes use the [ordinary criterion](https://github.com/amcnamara/research-complexity/blob/315f4a8bfc2818c5d9633d9d0b3993ed5a604a38/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-split/replacement.md#which-returns-to-keep) with at least 23 nonisolated vertices. For fewer such vertices replace just those strata by direct enumeration on the bounded live set with its label binomial and the remaining isolates. Evaluate every vote there directly. The two new bits give no full third-layer or eight-step histogram.
