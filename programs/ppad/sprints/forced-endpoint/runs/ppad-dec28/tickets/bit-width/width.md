# Two narrow mutuality tests can need incompatible trees

**WIDTH · structure · candidate.** The graph on strings can be a matching and the two mutuality tests can each have a width-two tree representation. Even then, representing the actual endpoint set on one tree can require exponential width. This happens with **one input per output**, with no internal vertices, loops or directed cycles. The representation here records which labelled strings are endpoints. The decision asks only for a colour.

## Which incidence graph?

Use the [source and promise conventions](https://github.com/amcnamara/research-complexity/blob/42aa24a52fe90123a9fdf7eb7d71019900045588/programs/ppad/CONTROL.md) at fixed locality $K$. Freeze one printed description of length $N$ before choosing the representation, including its layout. Define

```math
 A(u,v)=[S(u)=v][P(v)=u],\quad
 O(w)=[P(S(w))=w],\quad I(w)=[S(P(w))=w].
```

Let $`D=I-O`$ and $`F=O+I-2OI`$. Thus $F$ marks all endpoints, and $`F_* = F-[w=0^m]`$ removes the source on valid inputs. The formula for $D$ uses incoming minus outgoing. The two sums of $A$ over $v$ and over $u$ respectively give $O$ and $I$ since every row and column contains at most one nonzero.

Measure treewidth of a finite undirected graph by maximum bag size minus one, minimized over trees of bags covering all vertices and edges with connected occurrences of each vertex. Use the following different graphs.

* In the **string graph** take the underlying simple graph of genuine edges. Its components are paths, cycles and isolated vertices, so its treewidth is at most two. This bound concerns $`2^m`$ vertices.
* For **edge incidence** $`H_A`$, take $`2m`$ bit variables in two separate words, and one factor for each coordinate equality $`S_i(u)=v_i`$ or $`P_i(v)=u_i`$.
* For **joint incidence** $J$, take $m$ variables in one word and one factor per coordinate equality in each of $`O,I`$. Denote the separate graphs by $`H_O,H_I`$. The two sets of factors have different names even at the same coordinate.

In each incidence graph join factors only to their essential variables. Test dependence after composition and simplification by all settings on at most $r$ bits, with $`r=K+1`$ for $A$ and $`r=K^2+1`$ for the others. Keep constant values. Construction costs $`\mathrm{poly}_K(N)`$ bit operations from the wiring and tables, including repeated names. The incidence graphs have at most $`4m`$ vertices. Here and below $N$ counts the entire input, including the indices of all wires.

## A priced representation

Use a scalar tree tensor network over a field with one physical bit at each labelled leaf, each bit exactly once, and degree at most three. Contract each bond by summing over its common index. Width $W$ is the largest index dimension. Charge the tree, all dense entries, and their bit lengths for the construction. Lower bounds allow arbitrary field elements for free. Everything is exact. Across any tree edge the matrix with row and column variables on opposite sides has rank at most $W$, by conditioning on that one index and adding at most $W$ outer products. Pins, and sums over individual variables, cannot increase this rank. The same statement applies on the tree induced by surviving leaves, since each of its cuts comes from an original edge.

For fixed $K$ the following bounds hold with $`2^{O_K(k+1)}\mathrm{poly}_K(N)`$ total description size and construction cost.

| Incidence treewidth $k$ | Representation obtained |
|---|---|
| $`H_A`$ | One tree for $A$. Projecting either word gives separate trees for $O$ and $I$. |
| $`H_O`$ or $`H_I`$ | One tree for the corresponding test. |
| $J$ | One common layout for $`O,I,D,F,F_*`$. |

Here is the accounting. For a supplied decomposition of width $q$ with $L$ bags include the cost of reading and checking its encoding. Replace each factor in each bag by all its neighbours. The new bags have size at most $`b=r(q+1)`$. An added occurrence subtree meets the old variable subtree at their incident edge's bag. Every factor scope now lies in a bag, including the empty scope by convention. Put each factor at one such bag, and attach one physical leaf to a containing bag for each bit. Replace branching bags by chains of identical bags as necessary, giving degree at most three with $`O(L+m)`$ nodes.

On each internal bond transmit the assignment on the bag intersection. For a physical leaf transmit its bit and require it to agree. A bag entry sums over its assignments consistent with these indices the product of factors assigned there. Every global bit assignment has one compatible family of bag assignments, by connectedness and the attached leaves. Thus contraction has the required value. Empty branches can be contracted and degree-two nodes retained. Width is at most $`2^b`$ for each product, with at most $`O((L+m)2^{3b})`$ entries before pruning. Each raw entry counts at most $`2^b`$ assignments. Filling entries by enumeration takes $`2^{O(b)}\mathrm{poly}_K(N+L)`$ bit operations for ordinary bag lists. In pruning or projecting a subtree, even the crude product of the bounds on all index choices and local entries costs only $`O((L+m)(b+1))`$ bits per partial sum. The integer construction maps into any field.

On the joint layout, omit unwanted factors to make $`O,I`$ or retain both sets for $`OI`$. A direct sum passes one common term label on all bonds, checks local consistency and puts its scalar at one node. Use at most four terms for the formulas above, including a product of pins for the source. Width is at most $`4\cdot 2^b`$. This also works in characteristic two.

The decomposition is charged. The only external input to the uniform cost is [Korhonen, Theorem 1.1, v3, 23 August 2023](https://arxiv.org/pdf/2104.07463v3#page=3) ([published](https://doi.org/10.1137/22M147551X), established). Given a graph with $s$ vertices and an integer $j$, in $`2^{O(j)}s`$ time it returns width at most $`2j+1`$ or certifies treewidth above $j$. Start at one and increase through the first success, by $`\max(1,k)`$ at latest. The output length and a polynomial bit simulation fit the claimed cost. One can also contract adjacent nested bags until each nonroot bag introduces a distinct vertex, leaving at most $`s+1`$ bags. No exact optimizer or free advice is needed. The structural bounds with supplied bags and all lower bounds are independent of this external result.

## A blue matching at locality one

Let $G$ be any connected simple graph with $`n\ge 2`$ vertices and orient its edges arbitrarily, writing $`e=(i,j)`$. Use $`m=3+n+|E(G)|`$ bits $`w=(c,t,d,(a_i)_i,(z_e)_e)`$. Colour is $c$, phase is $t$, and $d$ is a free bit. Both maps set $c$ to zero and keep $`d,a`$ unchanged. Set

```math
 S_t=1,\qquad P_t=0,\qquad S_{z_e}=a_j,\qquad P_{z_e}=a_i .
```

These are constants and single copies. Each $`a_i`$ occurs in at most $`2+\deg_G(i)`$ input slots across both maps. The standard explicit format costs $`N=\Theta(m\log(m+1))`$ bits since each edge and centre already gives named copies. The zero string is fixed by $P$, its successor differs at phase, and that successor points back.

The tails have $`c=t=0`$ and $`z_e=a_i`$ on every edge. The heads have $`c=0,t=1`$ and $`z_e=a_j`$ on every edge. The maps pair them by the same $`d,a`$. There are $`2^{n+1}`$ genuine edges and all other strings are isolated. Thus the string graph has treewidth one, every genuine edge contributes endpoints, and every answer is blue. Deleting any one copy test from its phase allows the corresponding $`z_e`$ to be wrong. Each copy is essential even with $`d=1`$, away from the distinguished source.

The joint incidence graph contains $G$ with every edge replaced by the path from $`a_i`$ through its test, $`z_e`$ and the other test to $`a_j`$. All remaining factors are isolated or unary. Thus, writing $k$ for the treewidth of $G$,

```math
 k\le \mathrm{tw}(J)\le \max(k,2).
```

Indeed, contracting a path edge cannot increase width since the two bag subtrees meet. Conversely, attach bags of size three at a bag containing both original ends, stepping along the new path while retaining one end. Each separate incidence graph is a forest. Each of $`O,I`$ separately even has width at most two as a tensor network, by grouping all copies of each centre in a subtree with a common binary index and multiplying the groups. The layouts can differ.

More generally, at $`K=1`$ the graph $`H_A`$ always has treewidth at most two. Orient the incidence edges from each output variable to its defining factor, then to its one input if present. Each vertex has outdegree at most one. Each component therefore has at most one undirected cycle. Bags for a cycle can retain one vertex while walking along consecutive pairs, and each attached tree edge gets a two-vertex bag.

## Every single endpoint layout pays

Consider **any** tensor whose nonzero entries are exactly the support of $F$ or $`F_*`$. This includes $D$ for the full support. Entries on that support may be changed to any nonzero values, including negative values where available. For every tree,

```math
 W\ \ge\ 2^{(k+1)/3}.
 \qquad (1)
```

Fix $`c=0,d=1`$. At phase zero the remaining bits form independent groups, each containing $`a_i`$ and all copies on edges oriented out of $i$. At phase one the groups use edges oriented into $i$. In each group all bits must agree. For either phase, if a tree edge splits $h$ groups, its matrix has a nonsingular diagonal submatrix of size $`2^h`$. Set unsplit groups to zero, and on each side choose independently one common bit per split group. Nonzero entries occur exactly when the two lists agree. Hence each cut splits at most $`\log_2 W`$ groups of each phase. This proof also applies to $O$ and $I$ represented separately **on the same layout**, taking $W$ to bound both.

For each $i$ take the minimal subtree joining $`a_i`$ to **all** its incident $`z_e`$ leaves. This is the union of the two group subtrees since they share $`a_i`$. At each tree node put the indices of the subtrees that contain it. These bags form a decomposition of $G$. The two ends of $e$ meet at $`z_e`$, and connectedness holds by construction. A tree edge lies in at most $`2\log_2 W`$ subtrees. Each subtree through an internal node uses at least two incident edges, so each internal bag has size at most $`3\log_2 W`$. A leaf bag has size at most two and $`W\ge2`$ because some group splits. This proves (1). It survives coordinate permutations and semantic rewrites preserving the support.

In particular, on this family the logarithm of optimal endpoint width is of order $`k+1`$. A sum of two small networks on **different** trees already represents $`F=O+I`$, because the phases are disjoint. Source deletion costs one more product. Even the support lower bound cannot force a colour computation to represent all endpoints.

## How large can the gap be?

For a concrete family the $p$ by $p$ grid has $`k+1\ge p`$. Each union of a row and a column is connected, so the bags hitting it form a subtree. These subtrees pairwise meet and hence have a common node. To see the last fact root the tree and choose a subtree whose nearest node to the root is deepest. That node lies on the path from every other subtree's nearest node to a point of intersection. A bag hitting all crosses cannot miss both a row and a column. Consecutive pairs of columns give the matching order of upper bound.

Even $`k+1=\Omega(m)`$ occurs at bounded degree. For existence, take a path on $n$ vertices and add the undirected edges of twenty independent uniform permutations, ignoring loops and duplicates. For any disjoint sets of size at least $`n/4`$ each, the probability that one permutation sends no member of the first into the second is at most $`(1-1/4)^{n/4}\le e^{-n/16}`$, by sampling without replacement. There are at most $`3^n`$ ordered disjoint pairs, and $`3^n e^{-20n/16}\lt 1`$. Fix a successful graph of degree at most 42. Every decomposition has a bag whose deletion leaves components of size at most $`n/2`$. Assign each vertex to a containing bag and walk toward any side of weight above half until none exists. Vertices outside the stopping bag can only connect within one side. If the bag had size below $`n/4`$, one could group the components into two sides of size at least $`n/4`$ each, taking a single component of size at least $`n/4`$ if possible, else accumulating smaller ones up to that threshold. This contradicts the choice of graph. Thus (1) can cost $`2^{\Omega(N/\log N)}`$ even with bounded input occurrence. This existence argument needs no randomness in the given instance or its representation.

## Why only blue here?

At locality one, $O$ and $I$ are indicators of affine sets over the binary field, possibly empty, since unary Boolean functions are affine. Their supports have equal size $M$ by mutual pairing. There is at least one tail. On a red promise the blue tails differ from the blue heads by exactly the one extra string $`s=0^m`$. As $s$ is a tail, the number of blue tails is $M$ or $`M/2`$. The number of blue heads is one of $`0,M/2,M`$. For $`M\gt2`$ the difference cannot be one. Hence $`M\le2`$, so any endpoint tensor has at most four supported words and is a sum of at most four products on any tree. Two edges are attainable with $`S(c,t,y)=(1,1,c)`$ and $`P(c,t,y)=(y,0,0)`$. This boundary concerns the promise and the actual support. It does not bound the syntactic joint incidence graph on red inputs.

## Check and attribution

[Copies.lean](Copies.lean) checks the two copy compositions, source, exact endpoint predicate and source-free slices for arbitrary index types. From the repository root run

```sh
(cd lean && ~/.elan/bin/lean -j2 ../programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-width/Copies.lean)
```

With pinned Lean 4.19.0, `#print axioms` gives `Quot.sound` for `tests`, none for `source` and `propext`, `Classical.choice`, `Quot.sound` for `endpoints` and `enabled`. The graph, rank, size and red-bound arguments are hand proofs. No independent review or priority claim.

The cut bound is standard tensor algebra. Compare [Van den Nest et al., Theorem 3 and the discussion after it](https://arxiv.org/pdf/quant-ph/0608060#page=7) on Schmidt ranks, and [Amarilli et al., Theorems 4.2 and 7.2](https://arxiv.org/pdf/1811.02944v2) on compilation with treewidth. The specific test here is the forced choice between two copy partitions in one genuine endpoint support. This result gives no lower bound for a separator reading the printed description, whose answer on mixed instances is free.
