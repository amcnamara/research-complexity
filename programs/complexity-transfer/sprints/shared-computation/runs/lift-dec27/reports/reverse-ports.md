# When reversed product ports force an answer

**Supervisor candidate, hour five.** On the original cubic family, any feasible pair of reversed ports still leaves exponential search cost in the charge regime below. Three reversed ports can force one answer. The two-port lower bound also applies simultaneously to linearly many sufficiently separated groups. This concerns a promise about the ports alone. A transcript may constrain more inputs. The new claims here have no independent verdict.

## Inputs and scope

Use the raw [WIDTH graph](../tickets/lift-width/width.md) $`H_q`$ with $`N=8q^2`$ vertices and expansion $`h=1/40`$. Assume the spectral, layout and rational degree and Index inputs of [the product argument](../tickets/lift-products/linear.md) at `2d2007f1d19360a774cab8338d975a820f031717`. Fix $`0\lt\varepsilon\lt1`$. Take its set $A$ of size at least $`(1-\varepsilon)N`$, chosen before charges or restrictions. The public charges have odd total, arbitrary on $A$ and at most $`\delta N`$ ones outside. We may decrease the fixed positive $`\delta`$ and deletion fraction below. Take $q$ sufficiently large.

Alice and Bob have independent strings of bits on the edges. Edge $e$ has value $`a_e b_e`$. Require one defective vertex, or one incident word of wrong parity with its vertex. A binary rectangle DAG has full promised root, possibly overlapping and enlarged children covering the parent, and one common answer at every sink. Count physical nodes once including sinks. No error is allowed. All promises below have a product domain.

## A test for arbitrary restrictions on a small set of edges

Fix an edge set $D$ of size $`u\le\lambda N`$ for a sufficiently small fixed $`\lambda\gt0`$. Allow any nonempty rectangle of the parties' bits on $D$, leaving all other bits free. Remove $D$ and call the unique component of order greater than $`N/2`$ the large component. It exists since otherwise summing expansion over components would cost at least $`hN/2`$ deleted edges. The other components together have at most $`u/h`$ vertices by expansion of their union.

For a permitted pair on $D$, toggle both endpoint charges at every deleted edge of product one. Call the pair compatible if every small component has even adjusted total.

* **Some compatible pair.** Even vertex search needs $`\log_2 s\gt\lfloor q/L\rfloor^2/36864-2`$ with the fixed $L$ from the product argument.
* **No compatible pair.** There is a binary tree of size $`2^{O(u+1)}`$ even for the incident word. Reveal both strings on $D$, choose a small component of odd adjusted total, and reveal both strings on its remaining internal edges. These reveal at most $`2u+3u/h`$ bits in total. All incident values there are now known, and some vertex must fail by parity.

Thus for $`u=o(N)`$ the test separates linear from sublinear logarithmic size. For general $`u\le\lambda N`$ the second conclusion is only the stated upper bound.

### Why disconnection is harmless in the first case

Freeze one compatible pair. The only change to the argument in [linear.md](../tickets/lift-products/linear.md#bulk-correction-and-sparse-damage) is to handle the small components and locate the surviving network. Adjusted charges have at most $`\delta N+2u`$ ones outside $A$. Pair inside $A$ using the edges outside the embedded network, leaving at most one there. Discard the correction edges belonging to $D$. The resulting odd charge has weight at most $`\delta N+1+4u`$. Every small component still has even total, since every remaining correction edge is internal to a component.

As in that proof, split the part larger than half along cuts of expansion below $`h/8`$, retaining a largest part each time. Start with the components after deletion, so the exceptional vertices include the original small components. The surviving expanding part has more than half the vertices. Otherwise cuts costing at most $`u+hN/8`$ would split the whole graph into parts of size at most half. The number $v$ outside this part satisfies $`hv\le u+hv/8`$, so $`v\le2u/h`$.

Realize the remaining parity separately on a spanning tree of each small component, by eliminating leaves. In the large component do the same outside the expanding part, contracting that part to one root. Together these steps cost at most $v$ edges and introduce at most $v$ terminals in the expanding part. Its residual parity is odd. Pair all but one there using [the nearest-pair estimate](../tickets/lift-products/positive.md) on that part. With $`w=\delta N+1+4u+v`$ the additional cost is $`O_h(w\log(2N/w))`$ for small $`\delta,\lambda`$. Let $`F_1`$ include these paths and the tree corrections. For $`t=8\lfloor q/L\rfloor^2`$, first reduce $`\delta,\lambda`$ after fixing $L$, then take $q$ large enough that

```math
1+u+|F_1|+1\le ht/16,\qquad u/h\lt t/2 .
```

The first unit allows the initially missing logical edge of the reviewed layout. Remove every logical edge with any connection struck by $D$ or $`F_1`$. Each used physical edge costs at most one logical edge. Before the last sacrifice a connected logical component of order greater than $`t/2`$ survives, as in the pinned proof.

**Location check.** Every intact connection of that logical component is in the large physical component. For any one connection prescribe its address on that logical edge and choose the remaining logical addresses arbitrarily. Pad missing incidences by fixed letters. The paths between the selected centers on the chosen connections form a connected graph containing more than $`t/2`$ distinct centers. The chosen connection, including any branches off these paths, meets this graph and is intact. No small physical component has room for it. Repeat the argument for each connection. These choices serve only to prove location.

The unpaired physical terminal is in the expanding part. It can reach the first hit on the intact network inside the large component, without crossing a deleted edge. The [last removal and separate maps](../tickets/lift-products/linear.md#damaged-connections-and-the-last-removal) now apply verbatim. The final connected logical component has balanced cuts greater than $`t/384`$ even if the last edge is a bridge. On the deleted physical edges use exactly the originally frozen private bits. Every small component passes. Separate preimages preserve every cover and every common sink output, with zero added nodes. This gives the first bound using the same external inputs. Merely applying a theorem for connected remainders to a disconnected graph would omit the location check.

## Two reversals, and why three can suffice

At a vertex with charge $c$, a port specifies a wrong word $w$ and a subset $U$ of its zero positions. Write $O$ for its ones and $V$ for the other zeros. In the [product encoding](../tickets/lift-products/receivers.md), Alice's test requires ones on $O$ and zeros on $U$, Bob's requires ones on $O$ and zeros on $V$. A forward difference means both tests pass. A reversal means both fail.

**One star.** Two jointly feasible reversals at the same vertex permit correct parity. For $`c=0`$ use two zero strings since all wrong patterns have a one. For $`c=1`$ two all-zero patterns allow two all-one strings, since feasibility requires both zero groups nonempty. Two weight-two patterns allow the same singleton on both sides. In the mixed case put a common one at the unique zero of the weight-two pattern. For the all-zero port this hits one assigned group. Give the party responsible for the other group one extra one there. Each side still misses a required one of the weight-two pattern and the product has weight one. One reversal follows by repetition.

**Two distinct stars.** For a single reversal, every feasible private pair on any one incident edge extends to a passing vertex. A finite proof is to range over $`w,U`$ above and all $`8^2`$ private pairs, retain pairs failing both tests and project to one edge before and after imposing correct parity. The projections agree for each port. For a specified edge there are $48$ feasible port and bit-pair combinations at charge zero and $44$ at charge one. The [replay](hour-five.py) checks all three positions. Thus at adjacent vertices keep a feasible shared pair and complete each side of the edge independently. Nonadjacent stars are disjoint.

The complement of any two vertices is connected. Indeed [two-edge connectivity after deletions](../tickets/lift-products/receivers.md#width-under-zero-one-or-two-deletions) gives at least three edges out of each separated component of the complement. Two deleted vertices can supply at most six ends. Separation would require two components, nonadjacent deleted vertices and three ends per component. Each deleted vertex must meet both components, else the original graph disconnects. Adjoin to one component the deleted vertex contributing two of its three boundary edges. This creates a cut of size two, impossible. A single deleted vertex is even easier by the same count.

Take $D$ to consist of all incident edges at the named vertices. They become isolated. The preceding settings give a compatible pair. The exponential lower bound therefore holds for **every feasible promise of at most two reversed ports**.

**Sharpness.** There is some vertex with $`c=1`$. Number its edges by the bit weights $`1,2,4`$. Reverse the three ports $`(w,U)=(0,1),(0,6),(3,0)`$, reading words and subsets as masks. The first two force both players' first bits to one and at least one further one on each side. The last forces Alice's second bit to zero and permits Bob's second bit only if his third is one. Thus the possible private pairs are exactly $`(5,5),(5,7)`$. The product is always $5$, of even parity. One fixed clause and even one forward port work on this whole promise.

## Many separated groups

Partition the reversals into groups of at most two. Require graph distance at least a sufficiently large constant $R$ between any vertices in different groups. Put $`r=\lfloor(R-3)/2\rfloor`$ and choose $`r+1\gt\max(6/h,6/\lambda,4)`$. In a connected graph of sufficiently large order every ball of radius $`r`$ has at least $`r+1`$ vertices. One ball per group is disjoint from the others, so the named stars meet at most $`6N/(r+1)`$ edges and the named vertices number less than half the graph.

If removing the named vertices leaves a component $S$ of size at most half, its boundary must touch at least two groups by connectivity after two vertex removals. Choose a boundary neighbor **in** $S$ for each touching group. The chosen vertices are at distance at least $`R-2`$ from one another. Their balls of radius $`r`$ within $S$ are disjoint and each has at least $`r+1`$ vertices by paths to another chosen vertex. With $j$ touching groups, $`h|S|\le6j`$ contradicts $`|S|\ge j(r+1)`$. The complement is therefore connected. Local completions give a compatible pair simultaneously. For fixed $R$, a greedy packing in a cubic graph permits linearly many groups, with constants depending on $R$.

These statements concern the raw cubic product game. They give no automatic multi-port conclusion for arbitrary helper clauses, other gadgets, or a protocol transcript carrying additional information.

## Replay scope

Run `python3 -B programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/reports/hour-five.py` from the repository root. In addition to the star checks it tests every pair of vertex deletions at sides one, three and four. On the eight-vertex graph it compares compatibility with direct boundary sets on all 476 disconnected deletions of three through five edges retaining a strict majority. Across odd charges and distinct deleted-edge boundaries it finds 847,872 compatible and 872,448 obstructed cases. The finite tests concern parity and local promises. They do not check the asymptotic layout or the external lifting theorem.
