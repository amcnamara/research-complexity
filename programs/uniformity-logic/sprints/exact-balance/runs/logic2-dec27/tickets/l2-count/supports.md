# Counting all marks by summing short cycles

COUNT · [Question and coefficient](coefficient.md) · Candidate hand proof

**Theorem.** For every fixed two-variable first-order sentence $`\theta(E,F)`$ of quantifier rank at most three, its **whole** polynomial $`P_n(z)`$ over labelled simple subcubic graphs is computable from $`1^n`$ in deterministic polynomial bit time. The construction also allows fixed ordinary counting quantifiers. The bound concerns quantifier nesting, with one level for each counting quantifier. It imposes no width, connectivity, girth or regularity condition on the graph.

For arbitrary fixed rank $q$ the same construction reduces exact counting to a sum over decorated graphs in which **every edge lies on a simple cycle of length at most** $`D=2\max(1,q-1)`$. These graphs are auxiliary supports. All other edges of the model are accounted for by matching distinguishable objects of finitely many types. The remaining cost is to count the decorated supports by their populations. We give a polynomial bound when $`D\le4`$. All formulas are fixed before $n$ varies.

## 1. What the root needs to know

Set $`t=D/2`$. Give each vertex its mark bit at depth zero. Its type at depth $`i+1`$ consists of that bit and the multiset of its neighbours' depth-$`i`$ types. Truncation recovers every lower type. Degree at most three gives a finite alphabet at each fixed depth. Keep the whole-graph histogram at depth $t$.

This histogram determines the sentence. With one vertex fixed, the available choices for the other name split into the vertex itself, its neighbours and the remaining vertices. At depth $i$ the first two parts are known by type at depth $`i-1`$. Subtract from the whole histogram at that depth to get the third. Inductively a formula with free names at rank $i$ is decided by their depth-$`i`$ types, equality, adjacency and the histogram at that depth. A quantifier leaves at most one free name. Its matrix requires one less depth and the preceding split supplies the multiplicities. Boolean combinations use the same information. The outermost quantifier of a closed formula needs only the histogram one level below. Closed Boolean combinations pose the same bound.

Start with the histogram with no mark. To move a singleton to $r$, only vertices at distance at most $t$ from $r$ change their types. Their **old and new** types and the number of distinct vertices in this update will be reconstructed from a single record at $r$. This avoids guessing an independent neighbourhood for each mark.

In fact a capped base histogram suffices for deciding the bit at any one root. Let $`K\ge1`$ dominate all fixed counting thresholds. With the mark in place it suffices to retain each total up to $`K+5`$. Lower histograms are sums followed by capping. For a fixed type at most four choices are removed for the singleton self and the neighbours. A saturated total still supplies more than $K$ remaining choices. Unions of accepted types can be added up to that threshold. Thus use the unmarked cap

```math
B=K+5+\sum_{j=0}^{t}3^j .
```

Compute corrections before the final cap at $`K+5`$. Even a saturated entry reduced by the entire update remains large enough. This is a cap on information used by **one** test. The population of roots returning each bit will be counted exactly.

## 2. Representing closed walks

Number the incidences at each vertex of degree $d$ by $`1,\ldots,d`$ in arbitrary order. A step records the outgoing port and the incoming port at the other end. A word in such pairs acts as a partial injection. Its inverse reverses the word and swaps the two entries at each step. A valid word starting at $v$ has a unique lift to a walk. All edges of the full graph $G$ are used for this convention.

For a chosen edge subset $`L\subseteq E(G)`$, attach a flag to every valid word of length at most $D$ from each vertex. Use the following recursion.

* Flag the empty word and immediate two-step returns.
* Flag a traversal of a simple cycle of length at least three wholly in $L$.
* Flag $`p c s`$ if $c$ is a nonempty proper contiguous segment, $c$ is flagged at the endpoint of $p$ and $`p s`$ is flagged at the original vertex, for at least one such split.

All recursive calls use shorter words. Every flagged word returns, by splicing. When $`L=E(G)`$, every return is flagged. A nonempty closed walk with no proper nonempty closed segment is a backtrack or a simple cycle. Otherwise delete a proper closed segment and apply induction twice. For general $L$ the only dependence on $L$ is through the simple cycles of length at most $D$ that it contains.

The record at $v$ is the depth-$`D`$ tree of valid words from $v$, with edge port pairs. At each node of depth $j$ include the flags at that occurrence for words of length at most $`D-j`$. These records have a fixed finite alphabet. For complete flags, two valid words $u,w$ of length at most $t$ from $r$ reach the same vertex precisely when $`u w^{-1}`$ is valid and flagged at $r$. Indeed the inverse acts injectively on its domain and sends the endpoint of $w$ to $r$. Both entries of each port pair matter.

Use one representative per distinct endpoint, including $r$ itself. Below each such word read the next $t$ levels. Forget port numbers when taking the multiset of children. Give each occurrence the mark bit determined by the flag of the **entire** path from $r$ to it, or set all bits to zero for the old type. This computes exactly the two needed types. The total depth used is at most $`2t`$.

For incomplete flags fix a total extension of the calculation. For instance scan the words of length at most $t$ in length then port order, retaining a word unless an earlier retained endpoint matches by the flag test. Use the same updates, returning false at this root on an invalid count. The cap and this convention give a fixed Boolean table of the root record and capped unmarked histogram. Only correctness with complete flags is required. Let $`f_G(L)`$ be $z$ raised to the number of true bits so obtained for the given port numbering. In particular $`f_G(E(G))=z^{b_G}`$ for **every** numbering.

## 3. The signed support

Coefficientwise Boolean-lattice inversion gives

```math
f_G(E(G))=
\sum_{A\subseteq E(G)}\ \sum_{L\subseteq A}
(-1)^{|A|-|L|} f_G(L).
```

For fixed $L$ the supersets cancel unless $`L=E(G)`$. Moreover, if an edge of $A$ belongs to no simple cycle of length at most $D$ inside $A$, toggling it in $L$ preserves all the flags and reverses the sign. Discard that entire $A$. This second cancellation is the reason the auxiliary graph $`([n],A)`$ is a union of short cycles and isolated vertices. The full graph need not be such a union.

[Lean verification](Sieve.lean) proves this identity and deletion criterion for integer-valued functions on sublists of an ordered list of edges. In `RootSieve.sparse` the premise requires an inert position for every discarded support, for every subchoice on either side. The flag argument discharges that premise by hand.

## 4. Summing completions of a decorated support

Each graph has $`\prod_v d_v!`$ port numberings. Include the integer vertex weight $`6/d_v!`$, then divide the final sum at size $n$ by $`6^n`$. This averages even when individual signed terms depend on the numbering.

Choose $A$, mark the subset $L$ of its edges, give each vertex a degree from zero through three and a record, and inject its incident support edges into its ports. Use each port exactly once in the completed graph. The following checks are local to $A$ or test a pair of ports.

1. The word tree has one child per port at each nonterminal node. Require the subtree of depth $`D-1`$ below a port to equal the truncation to depth $`D-1`$ of the record at its mate, with the incoming port number correct. Test the reciprocal direction too. These checks work for both support and free edges. They are a fixed symmetric compatibility relation on endpoint records and port indices.
2. Check the flag recursion at the root of every record for every word. A segment test uses the subtree at its prefix. The simple-cycle clause can be checked by walking actual $L$ edges in the support and verifying distinctness and closure there. It needs only bounded radius in $A$. The two-step test uses the port pairs. Enforce the declared degree at the root.
3. Once a simple completion is fixed these rules force exactly one family of records. Unroll the edge tests to see that each path tree and every lower subtree has the indicated shape and endpoint flags. Induct on word length for uniqueness of the flags at each vertex. Conversely the actual records pass all tests. In particular the free edges can be counted using only pair compatibility after the local checks.

Here is one signed way to enforce simplicity in that last count. It also gives the generating series for the recurrence argument. Every nonisolated vertex of $A$ has at most one remaining port.

* To forbid a second edge on a support pair, choose a matching $`M\subseteq A`$ of such violations, fix the compatible free ports at both ends as paired and give each chosen edge weight $-1$. Remove those ports. These are auxiliary flags on existing support edges. Every set of actual repeats must be a matching, so this is ordinary inclusion-exclusion.
* At a vertex with free ports choose no mark, one compatible loop on two specified ports with weight $-1$, or a bundle of two or three specified ports. For a loop remove its ports. Each bundle is a single object, with its ports in numerical order. Every remaining separate port is a single object. At most one loop or bundle may be marked at a vertex. These choices are mutually exclusive because each requires two ports.
* Perfectly match the objects without further constraints except the following symmetric weight matrix $W$. Unequal sizes have weight zero. For equal sizes multiply the number of compatible bijections between their port lists by $1,-1,2$ for sizes one, two, three respectively. Each bijection checks every port pair. A bundle cannot be paired inside its vertex since that vertex has at most one bundle. Single objects may be paired without regard to vertex identity.

To check the signs, fix a complete compatible pairing before any simplicity tests. If a support edge is duplicated, the optional $M$ mark cancels it. A loop has two choices with opposite signs. For a pair joined by two parallel free edges the factor is $`1-1`$. For three it is $`1-3+2`$, since each two-edge subset can be the marked bundle, or the whole triple can be marked once. No distinct such defects compete for a vertex under the degree bound. Thus each invalid pairing has weight zero after summation, and each valid pairing weight one. All record weights and root bits are unchanged by these optional marks. This proof also applies when some compatibility entries vanish.

An object type specifies its endpoint record and its list of ports. For a population vector $m$ of such types the weighted number $`J(m)`$ of matchings of the **distinguishable** objects satisfies $`J(0)=1`$ and, choosing any $i$ with $`m_i\gt0`$,

```math
J(m)=\sum_{j:\,m_j\gt[i=j]}(m_j-[i=j]) W_{ij}J(m-e_i-e_j).
```

Fix one particular object of type $i$ and choose its mate. The basis vector is $`e_i`$. This recurrence has polynomially many states for fixed $D$ and counts even the edges joining different components of $A$.

## 5. Why length four is affordable

**Layer bound.** In any connected subcubic union of triangles and squares, every breadth-first layer from any root has size at most 40. To see this, any nonempty connected union of a subcollection of those cycles has at most four unused degree slots, counting $`3-\deg`$ within the union. Start with one cycle and add intersecting cycles. A new cycle meeting the union must share an edge, since two disjoint pairs of incidences at a shared vertex would have degree four. It adds at most two vertices. If any are new, entry and exit consume at least two old slots and each new vertex contributes at most one. With no new vertices the slot count cannot increase.

For radius $s$ take all support cycles of lengths three and four meeting the radius-$`s`$ ball. Their union is connected, since the edges of shortest paths to the ball are covered. It contains the ball and stays within radius $`s+2`$. It has at most four outgoing edges. A shortest path to layer $`s+3`$ leaves that union with at most two steps left after its first exit. Each of the four exit endpoints sees at most ten vertices within two steps. The first three layers have sizes at most one, three and six. A single isolated vertex needs no argument.

**Counting rooted components.** Use a breadth-first queue starting with a distinguished vertex. Process each front vertex in order of its support ports. At an unused such port either join an available port on an already queued vertex, or introduce the next new vertex with a chosen record and join one of its support ports. Record both port indices and the edge flags. Exclude loops, repeated edges and unfilled support ports at removal. A vertex introduced this way is appended immediately. For a fixed rooted port-labelled component these decisions are deterministic, including sibling order. Auxiliary marks are made once, at their vertex or edge. Require every support edge to be covered by a short cycle. A singleton component is allowed.

One may bound the queue by 80 since it meets at most two consecutive layers. Each support edge then spans a bounded number of discovery positions, for example at most 80. All checks at a fixed radius can use a fixed window of these positions. More explicitly, after processing position $i$ keep the last $`2R+2`$ layers and the open queue, where $R$ exceeds every check radius. Check a vertex once the last layer of its required ball has been processed, before its earliest layer is dropped. At termination flush the remaining checks. Relative layer and port indices, records and flags suffice. Hence a finite-state scan with constant branching enumerates these codes with one processing step per vertex. This argument uses a bound on **every** permitted scan from every root, independently of the free matching.

**Labels and cost.** Tabulate the signed weights of accepted codes by component size, vertex record populations and object populations. Each entry counts codes without labels. For a specified set of $h$ labels choose its least as root and multiply by $`(h-1)!`$ for the discovery order of the rest. No automorphism divisor is needed because the code and order are recovered from the rooted port-labelled object. For $m$ labels yet to assemble choose the component containing the least, with $`\binom{m-1}{h-1}`$ choices of its other labels, and recurse on the rest. Add populations during this convolution. Only after this assembly multiply by $`J`$ and calculate $b$ by summing record multiplicities times their bit from the common capped histogram. Add to bin $b$ and finally divide by $`6^n`$. Reject zero and odd sizes for the middle test.

The scan alphabet, state count and number of population coordinates are computable constants depending on the sentence. With $c$ population coordinates, each bounded by $`3n`$, even a direct convolution uses at most $`O_\theta((n+1)^{2c+4})`$ integer operations with a dense table for all sizes. The matching recurrence is no larger. Absolute weights of codes of length $h$ sum to at most a constant to the power $h$. Labellings, component choices and at most $`3n`$ distinguishable objects to be paired cost at most $`n^{O_\theta(n)}`$ in multiplicity for $`n\ge2`$, also before cancellation. Thus $`O_\theta(n\log(n+2))`$ bits suffice per integer. All costs are polynomial in the unary size. The construction gives no practical estimate for the fixed constants.

## 6. Boundary

For general $D$ all preceding operations except the bounded-state component sum still have the stated reductions. The first missing polynomial bound in this representation is the signed enumeration by populations of connected supports covered by simple cycles through length $D$. Charging every completed graph for its own width would miss the separation between support and free edges.

Even the rank-four sentence that asks for a length-five closed walk from the mark can see beyond triangles and squares. Conjoin reachability of the mark by a two-step and by a three-step walk from one existentially chosen vertex, shadowing names inside the walks. Compare two five-cycles plus one ten-cycle with two ten-cycles. All vertices have degree two and neither graph has a triangle or square. Orient every cycle, assigning port one forward and port two backward. Through length four all records agree, since only backtracking returns are possible. The first graph has ten successful roots out of twenty, the second none. This tests the short-cycle summary without ruling out a different method.

## Replay of the components

From this directory run `python3 -B assembly.py`, `python3 -B walks.py` and `python3 -B pairings.py`. From the repository root use the pinned compiler.

```sh
p=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true -j1 "../$p/Sieve.lean")
```

* [Assembly](assembly.py) sums the joint histogram of counts of vertices on triangles, on squares, and on both. It enumerates small unnumbered-port breadth-first histories, dividing by the factorial of each new sibling count, then uses the edge signs, support exclusions and a separate upper-capacity recurrence for the completions. The order correction averages all possible sibling orderings for each fixed labelled graph, weighting them by the product of their conditional probabilities. All bins matched direct enumeration of all labelled simple subcubic graphs of sizes one through six. At six the 12,068 graphs gave 12 joint bins and 4,760 triangle-balanced graphs.
* [Walks](walks.py) compared reconstructed histograms with literal individualized refinement at all 4,125 roots of 843 such graphs through five vertices at depth four for the walks. It also checked twelve seeded depth-six examples and a bridge traversed twice around a triangle. Disabling the bridge for the cycle test changed nothing. Disabling a triangle edge lost a composite return.
* [Pairings](pairings.py) compared the signed loop and bundle expansion with direct simple pairings on 384 cases of degrees and compatibility matrices at four vertices. These include unrestricted triple pairings.
* With Lean 4.19.0 and `Std`, the printed axioms for `recover`, `cancel` and `sparse` are `propext` and `Quot.sound`. The nonempty-list exclusion in `exclude` uses no axioms. The formal coverage is the integer sieve algebra. The interpretation, finite-state sum, cost and assembly into the theorem are hand proofs. The scripts check components and small instances. They do not implement the general formula compiler.

[Related work](https://github.com/amcnamara/research-complexity/blob/f38bdbf0abce50027f38075eff4eb6259878de41/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-minority/sources.md) identifies the fixed-predicate limit of direct counting. [Kůla et al., v2, Theorem 3.2](https://arxiv.org/pdf/2511.09174v2#page=11) ([AAAI 2026](https://doi.org/10.1609/aaai.v40i23.38994)) permit **given** bounded-treewidth binary evidence. Here even the short-cycle edges are unknown. The signed sum ranges over possible supports and admits unrestricted edges in the completion. Priority remains open.
