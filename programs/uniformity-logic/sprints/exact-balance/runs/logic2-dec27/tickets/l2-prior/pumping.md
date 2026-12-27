# Uniform periodicity at a given deletion budget

PRIOR · [Balance](balance.md) · [Completion certificate](realization.md) · [Search and limits](sources.md)

## A size reduction in both directions

Fix a finite alphabet, a radius $`r\ge 1`$ and a Presburger condition on the exact vector of rooted induced labelled ball counts. A positive size belongs to $A$ when **one** finite simple undirected graph of maximum degree three with these labels passes. Set $`g=2r+1`$ and let $`S_g(G)`$ be the spanning graph of the edges lying on cycles of length at most $g$. Compute the short cycles **before** deleting vertices.

Fix $`w\ge0`$. Write $`A_k`$ for the sizes with a passing graph $G$ and a set $Y$ of at most $k$ vertices such that $`S_g(G)-Y`$ has treewidth at most $w$. Write $`f(n)`$ for the minimum such deletion count over all witnesses, using infinity for rejection.

**Candidate theorem.** There are computable positive integers $C,P$ depending only on the test and $w$. For every $`k\ge0`$ and positive $n,m$,

```math
 \min(n,m)\gt C(1+k),\qquad n\equiv m\pmod P
 \quad\Longrightarrow\quad
 (n\in A_k\ \Longleftrightarrow\ m\in A_k).
```

The statement holds also for balls [omitting edges within the last layer](realization.md#when-the-outermost-edges-are-discarded), with $`g=2r`$ under that convention. The same period works simultaneously at **every** budget, with a linear threshold. The target can be smaller than the starting point. The construction retains the given deleted vertices and restores width at most $w$ off them.

**Overlap and difference.** [REALIZE, density](https://github.com/amcnamara/research-complexity/blob/bd634d7a7afd2f93c77b00a7af435f895d08945e/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize/density.md) already proves the forward progression in $A$ and the linear deletion obstruction for spectra containing no infinite progression. I saw it after deriving the same argument. Count that once. A common multiple alone gives forward steps in $A$. To get the theorem here, retain the attachment bags so that replacement stays in $`A_k`$, then bound the entire transient in every fixed count vector. In particular a step back to a size of order $`k+1`$ is justified.

The [sprint control](https://github.com/amcnamara/research-complexity/blob/cfb276cfacc3a7dd84b8a1682f27081df890e7f5/programs/uniformity-logic/sprints/exact-balance/CONTROL.md) bounds the width of a whole graph. [REALIZE, assembly](https://github.com/amcnamara/research-complexity/blob/fda63f108146d58972ecd70d0e871322379d5183/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize/assembly.md) needs this bound only on the short-cycle edges. [WIDTH](https://github.com/amcnamara/research-complexity/blob/34b4e349b1fab01a12cef41b51733c407165734f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width/rows.md) bounds the actual width on a particular compiler using its grid. The present deduction needs no grid or compiler hypothesis.

## Consequences

**A bounded representative.** With $`T=C(1+k)`$ keep an input size at most $T$. Otherwise replace it by

```math
 T+1+((n-T-1)\bmod P).
```

This is at most $`T+P`$. Computing it costs polynomial time in the binary lengths of $`n,k`$ with fixed test and $w$, plus reading and converting any unary input. There is no supplied graph. Enumerate labelled subcubic graphs on the representative size by listing up to three neighbours for each vertex, reject inconsistent lists, and try all label assignments and deletion sets within budget. The fixed local and arithmetic tests cost polynomial time on each graph. One may check width by trying every elimination order, filling in each eliminated vertex's remaining neighbourhood and requiring at most $w$ remaining neighbours at every step. A successful order yields a decomposition by adding each vertex back at a bag covering its later clique. Such a bag exists by the common intersection property of pairwise intersecting subtrees. Conversely repeatedly eliminate a vertex private to a leaf bag of a reduced decomposition, or any vertex in its sole bag. Fill edges stay covered by the bag. Thus the extra bit cost beyond reducing the input is at most $`2^{O((k+1)\log(k+2))}`$. This is an existence bound with potentially enormous fixed constants.

**Minimum deletions.** In each residue modulo $P$, consider all budgets $k$ for which some $`n\in A_k`$ in the residue exceeds $`C(1+k)`$.

* If there is a least such budget $b$, then $`f(m)=b`$ throughout that residue above $`C(1+b)`$. The theorem supplies budget $b$ everywhere there, and any smaller budget would already qualify.
* If none exists, every accepted size there satisfies $`f(n)\ge n/C-1`$. In particular, this is the only case if $A$ contains no infinite arithmetic progression. Every subset of $`\{2c(t+1)^2:t\ge0\}`$ for a fixed positive integer $c$ has this property, since consecutive gaps diverge. The lower bound holds also for reducing the full graph to this width.

Thus even a subsequence with $`f(n)/n\to0`$ in a residue forces a constant minimum throughout its tail. Sublinear deletions at every sufficiently large accepted size imply ultimate periodicity and a uniform constant deletion bound on all accepted sizes, absorbing finitely many exceptions. This argument alone does not determine which residues ever admit a qualifying budget.

## Proof

Use the [completion certificate](realization.md) on $`H=S_g(G)`$. Include the requirement that each base edge lies on a short cycle in $H$. In each of finitely many branches there is a fixed first-order sentence $`\Phi`$ on the decorated base and a fixed Presburger condition $`\Psi`$ on counts of its complete vertex labels. Include the degree bound, the label partition, all matching conditions and the given test. Use the equivalence on **arbitrary** bases. The true witness gives a passing branch. For the target size we must realize a passing base with the same deletion budget.

### Cut into regions with few boundary vertices

Let $Y$ be the given deletion set of size at most $k$. Choose a rooted binary tree decomposition of $`H-Y`$ of width at most $w$. Copy bags to make branches binary and use one empty bag for the empty graph. Mark the root and one bag for each vertex outside $Y$ adjacent to $Y$. There are at most $`3k+1`$ initial marks. Close under lowest common ancestors. Each extra mark branches in the minimal rooted subtree containing the initial marks, so the number $a$ of marks is at most $`2(3k+1)`$. Put in $X$ all of $Y$ and all vertices of marked bags. Thus

```math
 |X|\le k+(w+1)a.
```

Removing the marked tree nodes leaves at most $`3a+1`$ regions, by the bound on tree degrees. Each region touches at most two marked bags. There is at most one towards the root. Two distinct downward marks adjacent to the region would have their lowest common ancestor inside it.

Each vertex outside $X$ occurs in a single region, by connectedness of its bags. Call these the private vertices of that region. No edge joins private vertices of different regions. There is no edge from a private vertex to $Y$ by the initial marking. Any neighbour in $X$ of a private vertex must appear in an adjoining marked bag, by following its occurrences to a marked bag. Use the union of the adjoining bags, ordered without repeats, as boundary. A piece consists of its private vertices and this boundary with all induced edges. It has at most $`2(w+1)`$ boundary vertices and width at most $w$ since it lies in $`H-Y`$.

The marking is a bounded-degree version of the decomposition in [Kim et al., §3, Algorithm 1 and Lemmas 7–8](https://arxiv.org/pdf/1207.0835v2#page=14). We use the bounded interfaces directly. No finite-index premise for a parameterized decision problem is needed.

### What can replace a region?

Freeze $`H[X]`$, including every label, and every boundary position in $X$. Fix $`q\ge 1`$ at least the quantifier rank of $`\Phi`$. The type $`\tau`$ of a piece consists of the boundary length and its full rank-$`q`$ first-order type with the ordered boundary named by constants, including their atomic diagram. **Also record the subset of positions of each adjoining marked bag**, distinguishing the parent from the optional child and keeping even an empty bag. These subsets can intersect. Keep every region, including those with no private vertices.

Replacing each piece by one with the same type and fresh private vertices preserves $`\Phi`$. Indeed, in the $`q`$-round comparison game match $X$ identically. For private moves play the corresponding game in that piece, with all boundary constants already matched. Private responses stay private by inequality to each constant. Edges to $X$ are decided inside that piece or absent by construction. Boundary edges and labels agree, and there are no edges between private parts. These facts give a partial isomorphism after every move. Shared boundary vertices therefore cause no problem, even if a formula checks a cycle visiting several pieces.

For each $`\tau`$ compute the semilinear set $`S_\tau`$ of possible **private** label vectors in pieces of width at most $w$ with that type **admitting a decomposition of that width with a bag containing each specified subset**. Each subset may use its own bag. The original pieces meet this condition by restricting the entire decomposition of $`H-Y`$ to their vertices, retaining the relevant marked bags. This is the many-sorted spectrum argument of [Fischer and Makowsky, Theorem 4](https://www.researchgate.net/publication/251524256_From_Parikh%27s_Theorem_to_Many-Sorted_Spectra). Their formulation bounds the width of all models. For the restriction to pieces generated at bounded width, here are the details.

1. Use finite terms for labelled tree decompositions with at most $`w+1`$ active names, empty leaves and root, introduction, edge insertion, forgetting and binary join along the common named bag. This generates exactly the bounded-width pieces by the usual bag expansion, inserting each edge in a bag covering it. Mark boundary vertices by finitely many extra unary flags. Require unique distinct holders at the root and translate the type with constants to a sentence by quantifying the flagged vertices.
2. Store the bag labels and a first-order type of sufficiently high fixed rank with active names. Types are finite and computable on finite representatives by recording atomic diagrams and recursively the sets of possible one-element extension types. They suffice for transitions by the same games fixing bag names. A new named vertex is fresh, insertion changes only a named pair and forgetting drops a name. Iterating transitions from the leaves to closure computes all reachable states with representatives. In addition, for each of the at most two specified subsets, keep a bit recording whether some bag so far contained all its flags. Require these bits at the root. The bag expansion can retain every original bag. These bits refer to the chosen decomposition itself.
3. Use states as grammar variables and transitions as productions from parent to children. Emit one letter for a private vertex at forget and none elsewhere. A vertex has one highest occurrence and one forget, even when introduced below several branches. Accept exactly the required root states. Effective Parikh semilinearity now gives $`S_\tau`$. If only a finite labelling is used, labels can combine all flags, then be projected to their required coordinates.

### Keep all the counts needed to put the graph back together

Let $z$ count the complete labels in $X$, once per vertex. Let $`m_\tau`$ be the number of pieces of each type. Put $`D=(z,(m_\tau)_\tau)`$. Keep this entire vector. Its coordinate sum satisfies

```math
 \lVert D\rVert_1\le k+(w+1)a+3a+1\le (6w+26)(1+k).
```

For each type the pairs $`(m_\tau,v_\tau)`$ of number of pieces and aggregate private counts are effectively semilinear. Take all finite sums from $`\{1\}\times S_\tau`$. For a linear component with base $b$ and periods $`p_i`$, choose zero copies, or use base $`(1,b)`$ and periods $`(1,b),(0,p_i)`$. With at least one copy, put all period increments on the first one. Sum these sets over the finitely many components.

Form a **fixed** semilinear relation $`R(D,n)`$ by existentially choosing such aggregate vectors for every type, imposing $`\Psi`$ on $`z+\sum_\tau v_\tau`$ and requiring the total to be $`n\gt 0`$. This uses only effective Presburger operations. It includes the starting point. The relation need not certify whether a proposed arrangement of interfaces exists. For the actual frozen arrangement, **every point with the same $D$** works. Allocate the realized pieces of each type bijectively to the old positions with that type. Boundary diagrams agree at each position individually. The game preserves the first-order part and private counts give the arithmetic part. This gives a passing base. Keeping just the sum of coordinates of $D$ at this step would lose the allocation guarantee.

### Why the same deletion budget still works

Keep the marked tree nodes with their bags, and the tree edges directly between them. In place of each unmarked region insert its chosen replacement decomposition. For each adjoining marked bag join its tree node by one tree edge to a node of this decomposition containing the specified subset. This is a tree because contracting each inserted subtree recovers the original tree with its regions contracted. Empty marked bags are allowed.

Private occurrences are connected inside one replacement. For a vertex in a marked bag, the original marked bags containing it were joined by paths all of whose bags contained it. On each replaced segment it belongs to both specified subsets, so the new path also contains it. Any further occurrence inside a replacement is connected to at least one such marked bag by the attachment condition. Every retained edge on $`X\setminus Y`$ was covered either in a marked bag or in a region. In the latter case both endpoints occur in its boundary by connectedness back to their marked bags, so the replacement covers their edge as part of its atomic diagram. This is why one cannot drop empty interiors without further checks. Every edge involving a private vertex away from $Y$ is already covered within its piece. All bags still have size at most $`w+1`$. Hence after deleting the same $Y$ the new base has width at most $w$. The completion certificate realizes exactly this base as the graph of short-cycle edges at the new size.

### Why one can also decrease the size

Write the relations over all branches as finite unions of linear sets of nonnegative vectors. Call a period vertical if it has zero vector in the $D$ coordinates and strictly positive size coordinate. Choose $P$ as a common positive multiple of all vertical sizes, taking one if there are none. For each vertical generator $`(0,d)`$, divide its coefficient by $`P/d`$. Absorb the remainder into the base by a finite case split and use $`(0,P)`$ for the quotient. This is an exact normalization in both directions. Discard zero generators. In the resulting finite union choose $`K\ge1`$ bounding all size coordinates of the new bases and periods.

At a fixed $D$, a representation in one component with all vertical increments removed still gives a point $`(D,t)`$ in that component. Each remaining increment uses at least one unit of the coordinate sum, so

```math
 t\le K(1+\lVert D\rVert_1)\le K(6w+27)(1+k).
```

Take $`C=K(6w+27)`$. If $`n\gt C(1+k)`$ then we removed a positive number of copies of $`(0,P)`$. Thus every $`m\gt C(1+k)`$ congruent to $n$ modulo $P$ is also reachable, by adding $`(m-t)/P`$ copies to the residual point. The demand $D$ stays fixed. Reconstructing as above proves the implication in either direction. All constants are effective for fixed test and $w$.

## Application to the moving singleton

A fixed first-order sentence on the marked graph admits such a test at some effective radius, even with more than two names. By [Bollig and Kuske, v2, Theorem 3.1](https://arxiv.org/pdf/1105.5487v2#page=5), use a Boolean combination of threshold counts of marked balls. Pass to a common closed radius $s$ and maximum threshold $t$ by projection. Start with the empty mark. Marking one vertex changes the balls only at centres within $s$, at most $`V_s=3\cdot2^s-2`$ of them. The unmarked ball of radius $`r=\max(1,2s)`$ at the proposed mark determines the old and new types at all those centres, since all paths needed to read them stay inside it. Compute the global old counts by projection from the exact histogram. Capping first at $`t+V_s`$ is harmless, since no count drops by more than $`V_s`$.

Branch over these finitely many capped counts. Each prospective mark type now has a fixed success bit. Weight each bit by the exact number of vertices of that type in this same histogram. Twice their sum equalling the total is Presburger in each branch. No additional labels need be given to the original sentence.

Under the [LOCAL upper bound](https://github.com/amcnamara/research-complexity/blob/ffd4e12cc5978e57a0695355a13ec0215f432408/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local/radius.md), for two names and quantifier rank at most $`q\ge2`$ one may take $`r=q-1`$, labelling by true degree as in the completion certificate. This gives $`g=2q-1`$ for induced balls. LOCAL's proof explicitly discards the edges within the last layer. By the second convention we may therefore take **$`g=2q-2`$**. The sharpness assertion in that ticket is unnecessary here.

**A decidable fragment.** At radius one, $`S_3(G)`$ consists of isolates and disjoint triangles, diamonds and four-cliques. Two intersecting triangles must share an edge by the degree bound. Their shared endpoints are then saturated. A further triangle meeting their union must join the two tips, giving the clique. Hence all these bases have width at most three. The bounded-width grammar above with no boundary and with the full certificate gives effective semilinearity of the joint histogram itself, after projection. Every fixed Presburger test of these counts therefore has an effectively ultimately periodic spectrum. This includes degree labels. A finite threshold table and a fixed residue test take linear time in the unary input and linear time in its binary length, after test-dependent precomputation.

For the uncoloured two-name syntax this yields a direct rank-two consequence. For $`n\ge6`$, once a first variable is assigned, the other can equal it, be a neighbour, or be a distinct non-neighbour. The possible singleton statuses in each category determine every quantifier-free two-name test. For the marked first vertex this only needs its degree. For an unmarked first vertex one needs its degree and adjacency to the mark. An unmarked distinct non-neighbour always exists since at most five vertices are excluded. The list of possible first-vertex cases is determined by the marked centre's degree-labelled one-ball and global degree counts, subtracting its closed neighbourhood to handle the far case. This also covers branches ignoring or rebinding a variable. Thus every closed rank-two test uses only this information, and the count of successes is a Presburger test by finite branching on the available cases. Enumerate the smaller orders directly. This argument uses no sharp-radius premise. [COUNT, supports](https://github.com/amcnamara/research-complexity/blob/617598961f5690270d7a0e3e3c1431e76c1619cf/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count/supports.md) already proposes a polynomial unary count through rank three, a stronger counting result. Its [final profile result](https://github.com/amcnamara/research-complexity/blob/89212843e0a9841a2b66a3abf2ad777ecc45bd9f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count/profiles.md) also obtains effective periodicity through rank three. At rank two the exact neighbourhood degree list theorem suffices by itself, as [explained here](sources.md#degree-lists-already-suffice-for-rank-two).

For clarity, the rank-three periodicity follows here as well. At $`g=4`$ use the [layer bound in COUNT, §5](https://github.com/amcnamara/research-complexity/blob/617598961f5690270d7a0e3e3c1431e76c1619cf/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count/supports.md#5-why-length-four-is-affordable). Within a component of short cycles, begin with one cycle. Add overlapping cycles in connected order. Each new triangle or square meets the old union along at least one edge by the degree bound. If any new vertices appear there are at most two, each with at most one spare degree. They use at least two old spare incidences. Thus any such connected union has at most four spare incidences. The union of all these cycles meeting a given breadth-first ball is connected and extends at most two layers further. Each vertex three layers beyond the ball is within distance two of one of at most four exit endpoints. Layers therefore have size at most forty, including the smaller initial layers. Consecutive pairs of layers form bags of width at most 79. Handle isolates separately. The grammar for these bases yields a semilinear joint histogram, and hence a semilinear set of size and success-count pairs. This is a deduction shared with COUNT, with no separate priority claim.

## Scope and verification

A machine allowed to stop at every time gives the full shifted-square control under the compiler premise. Its accepted sizes are recognized by fixed division and a perfect-square test, in polynomial bit time, despite the linear deletion bound. Hence the obstruction rules out a class of witness searches. It gives no necessary cost for arbitrary size deciders and by itself fails the sprint renewal test. The open step is to decide feasibility with unrestricted arrangements of the short-cycle edges.

[Fiber.lean](Fiber.lean) checks the final arithmetic step for a single linear component with an additive function detecting the zero vector. `FixedDemand.largeFiber` gives forward steps with a supplied common multiple. `FixedDemand.compress` and `FixedDemand.replaceSize` prove the two-sided result given normalization and the size bound. In Lean 4.19.0, both main lemmas report `propext`, `Classical.choice` and `Quot.sound`. The game, grammar, graph assembly, application and construction of the semilinear relation are hand arguments. See also the [switch check and finite tests](realization.md#verification). No independent review of this bound is claimed.

```sh
D=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior
(cd lean && "$HOME/.elan/bin/lean" -t0 -j1 -DwarningAsError=true --stdin < "../$D/Fiber.lean")
```
