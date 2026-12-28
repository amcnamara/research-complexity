# A single exponential list preserving fixed-inventory feasibility

COUNT · candidate · [short positive paths](paths.md) · [full list and equations](quotient.md)

**A second reduction is possible after taking orbits.** In $`2^{O_R(k)}\mathrm{poly}(n)`$ bit time one can generate a deletion-closed list containing every orbit positive in *any* feasible family for *any* of the allowed fixed inventories at this size. Extra locally admissible answers in the list are harmless. Applying [(1)](quotient.md#fixed-inventory-and-orbit-equations) on this list preserves feasibility **for each inventory separately**. In particular this saving does not invoke the parent implication from consistency to an accepting computation. The full local list itself has the factorial obstruction in [the matching example](quotient.md#a-matching-that-survives-the-quotient).

We use $`s\gt k`$, $`k\ge10^6 B^3`$, $`B=3\cdot2^R-2`$. For fixed parameters the exceptions along the schedules are effectively bounded. Use the full list on those. For example $`j^{d-1}>2C`$ suffices for the first inequality, and then $`k=C(j+1)`$. Exponents below absorb constants depending on the fixed implementation.

## A connected observation with slack

Temporarily ignore the preorder. Use
```math
 m=\left\lfloor\frac{k}{10^5 B}\right\rfloor .
```
Take a positive restriction to $`t\le2m`$ centres with connected union $U$. There are at most $`Bt`$ vertices in $U$. An isolated centre forms a singleton component with fixed answer. Otherwise adjoin all visible vertices as centres and then their checked owners by [local accounting](paths.md#mass-in-one-tied-row), using at most $`t+2Bt`$ names. Work in one positive extension of this restriction. Every displayed vertex now has a definite cell owner and a definite position within that cell. There is a fixed finite alphabet of positions, including hub, arm, side leaf and tail roles, refined by the cell letter.

Every displayed edge is internal or a matched join to a horizontal or vertical neighbour. Indeed the exact cell test specifies all neighbours except the exterior tips, for which the checked matches apply. Give an oriented edge displacement zero in the first case and the corresponding signed unit vector in the second. Choose a spanning tree of $U$ and add displacements along its paths from one start. The resulting offset together with the position identifies a vertex **exactly**.

* Each tree path gives a supported path of owners after suppressing internal steps. Comparing two paths or adding one nontree edge uses at most $`2Bt+1\le k/1000`$ moves. By [the short path claim](paths.md#reading-offsets-on-a-short-path), returning to the same owner forces zero net displacement. Thus the offset difference on every displayed edge agrees with its displacement, and two vertices of one cell have equal offsets.
* Conversely equal offsets give the same owner by reversing one path and following the other. The position within that cell distinguishes the vertices. The argument concerns only the chosen small joint reading. It makes no claim about a common choice of owners for all $k$ balls at full level.

It follows that $`O_R(t)`$ bits describe the connected unranked answer. Traverse a spanning tree out and back, writing its ordered tree shape by parentheses, the displacement of each tree edge, and, for each vertex, its position, name class and centre flags. For each of its at most three displayed neighbours also give a displacement and a position. All these fields have constant size. The decoder recovers the offsets by tree addition and uses the pair of offset and position as a dictionary key to recover **all** the listed edges. No long indices into the tree are needed. Read the balls back from the union. This code works also with a fixed extra colour on the centres. Invalid strings can be discarded by checks on the finite records, graph and extension. The offsets are witnesses for a short encoding and need not be available in the original answer.

## Recording the joint order cheaply

Suppose the centres are partitioned into connected blocks of at most $m$ centres. Use the previous codes within each block. Number the queried root classes of the whole outcome from zero in increasing order. Record the number $r$ of classes once. In a traversal of a block's tree, consider first visits to queried roots. Record the first rank if present. For successive such visits separated by $l$ traversal steps, record a signed cyclic difference modulo $r$ of magnitude at most $l$. This is possible by [the two-arc argument](paths.md#distances-in-the-queried-preorder), since the tree path is displayed, and $`2Bm\le k/1000`$. Record magnitudes in unary with a delimiter. The sum of all traversal lengths is at most $`2Bk`$. No differences are needed for blocks with zero or one queried root.

For many small components even one initial rank per component must be charged carefully. Sort those components by their first recorded rank, using a separate value for absence. An ordered list of $a$ such weakly increasing entries from $`r+1`$ values can be given by counts in unary with separators in $`O(a+r+1)`$ bits. The codes of the components themselves go in that sorted order, with arbitrary order among ties. There is no permutation to send back to an initial labelling. Blocks belonging to large components below are only constant in number, so their initial ranks may simply be given in binary. These records recover the entire preorder, including ties between disconnected components. For $`r=0`$ omit all rank data.

## Full size by two-block restrictions

At level $k$ there may be no slack to request the owners of the displayed vertices. We assemble codes from smaller restrictions. Make the graph on centres joining two when their balls intersect in a name. Its components correspond exactly to connected unions. Its maximum degree is at most $`\Delta=B^2`$, since every observer of a given vertex is within distance $R$ of it in a simultaneous graph extension.

Keep each component with at most $m$ centres as a single small block. Partition each larger component into connected blocks of size at most $m$. Put $`b=\lfloor m/(\Delta+1)\rfloor`$. In a rooted spanning tree, remove the subtree of a deepest vertex with at least $b$ remaining descendants including itself. Each child subtree has fewer than $b$ vertices, so the removed size lies between $b$ and $`1+\Delta(b-1)\le m`$. Continue while possible, taking any final remainder as one block. There are at most $`k/b+k/m=O_R(1)`$ blocks from all large components together. Here $b$ grows linearly with $k$ for fixed $R$.

All block restrictions have the preceding connected codes. A small component has no overlap with any other block. For each pair of blocks from large components do the following.

1. If their visible name sets are disjoint, record this fact. Otherwise the restriction to their union is connected, with at most $`2m`$ centres. Give a connected code for it, distinguishing the two sets of centres by colour. Ignore the order in the pair code.
2. Restrict this pair code to each of its two blocks by retaining the corresponding **balls**, recomputing the smaller union from those balls alone. Each restriction is isomorphic to the separately given block, ignoring ranks. Specify one such alignment on each side. For a connected graph on $u$ vertices of degree at most three, all maps to a fixed isomorphic copy can be tried in $`u6^u\mathrm{poly}(u)`$ time. Choose the image of a start, then bijections of neighbour lists along a traversal, propagating forced images. Check colours, edges and injectivity. The index of a successful map costs $`O(u)`$ bits.
3. These maps specify exactly which names in the two blocks coincide, by equality in the joint code. All pairs together give all cross-block identifications. Take their equivalence closure and reject any contradiction, including a new equality in a disjoint pair, in an individual block or missing from a recorded pair. Recover the full named balls up to bijection, with the already encoded joint ranks.

Only a constant number of pair codes and alignments are used. For a positive original outcome the restrictions certainly exist. Choose the alignments given by the original visible names. This works even when the auxiliary vertex positions used by different small codes are **incompatible**. The alignment is between unranked observed graphs with centre and name colours, ignoring all auxiliary slot and coordinate choices. No gluing of the witnesses for the separate extensions is needed.

## Generation and exact cost

Enumerate the strings in the preceding format. Integers for block sizes and delimiters can be charged in unary in total linear length. There are at most $k$ small components, a bounded number of other blocks and pairs, and $`O_R(k)`$ bits in all. This is an effective enumeration. One can loop over the block counts and compositions, rooted ordered trees on at most $`Bt`$ vertices for a block of size $t$, their fixed finite fields, initial ranks and signed differences with the stated budgets, pair codes and the bounded alignment lists. Use one marker to separate small components from the indexed blocks from larger components. Reject inconsistent decodings and retest local admissibility, including the full induced extensions, class capacities and comparisons. Extra surviving strings represent actual locally admissible tuples. Deduplicate by [single exponential canonicalization](quotient.md#generating-and-pricing-the-matrix). Close under every subset of the queries, restricting the comparisons and renumbering distinct ranks. This adds at most $`2^k`$ per code. Inventory filters may be applied after this step.

By the preceding proof every orbit excluded in this construction has zero mass in **every** feasible solution at its inventory. Conversely, any feasible assignment of the smaller system extends by zero to the full one by deletion closure. Thus using (2) with this list, including all inventories and the finite exceptions, gives a bit bound
```math
 2^{O(k)}\mathrm{poly}(n)
 =2^{O(j+1)}\mathrm{poly}(n)
 =2^{O(n^{1/(2d)})}
 \qquad (4)
```
along the specified schedules. The proof uses neither the timer reconstruction nor the computation induction. It only needs local coverage, the tied mass, the short paths and the actual finite alphabet. To infer a **decision** bound from this particular feasibility test still uses the [parent theorem](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/result.md), with its level constant.

## A remaining exponential cost

Every feasible family already gives exponentially many positive orbits. Put $`a=\lfloor k/5\rfloor`$. Select $a$ queried roots with pairwise distinct classes, extending positively one at a time. Indeed, given $i$ such roots, those tying any of them have conditional mass at most $`is`$, whereas the total root mass is $`s^2`$. A new class is possible for $`i\lt s`$. Keep the resulting ranks in order. For each of the $a$ classes independently prescribe an $X$ bit. The tied mass of roots with $X$ is one and that without is $`s-1`$ under every further conditioning by [(3)](paths.md#mass-in-one-tied-row). Thus choose a representative with the prescribed bit, allowing reuse of the original root. This costs at most $`2a\le k/2`$ names. Project to the chosen representatives. Their strict order reads out the chosen binary word in every renaming. Hence at least $`2^a`$ positive orbits occur, without prescribing any particular witness.

In contrast, in [the local matching construction](quotient.md#a-matching-that-survives-the-quotient) every pair of mates has displayed distance at most $`2R`$. Once $`2R\le k/1000`$, mates farther than $`2R`$ apart in cyclic rank are impossible in positive support. This pinpoints one way that a locally admissible tuple can be ruled out by its smaller restrictions and their extensions. No assertion about arbitrary compressed feasibility methods follows from the number of positive indices.
