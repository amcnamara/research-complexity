# Subdivision works for search. Two monotone copies face a parity obstruction

**Gadget · HOST · hand derivation.** The search transport is exact up to a constant in either direction between search and zero NOTs. I find a second obstruction, independent of degree reduction, to transporting this by the two-copy method of [the one-bit product result](https://github.com/amcnamara/research-complexity/blob/551ecf0dd8e90359ac5b4b8c725d84baaed4ff23/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-product/product.md). In fact two hard problems cannot be combined cheaply by **any** monotone circuit implementing the partial conjunction or disjunction in the ternary closures. This applies even with auxiliary edges, arbitrary subdivisions and a new choice of host. It leaves open other ways to prove a lower bound at one NOT.

## Full-product search and closed ports

Let $G$ be a simple graph of order $n$, maximum degree $d$, with odd total charge $c$. Each edge independently gets letters $`a,b\in\{0,1,*\}`$ from Alice and Bob, respectively. These are the two singleton sets and the full set of bits. A cell passes if its intersection is a singleton, which supplies the bit. Any failed edge is a valid answer. A vertex is a valid answer exactly if the entire star passes and its bits have parity different from the charge there.

Write $`D(G,c)`$ for minimum size counting **all physical vertices** in a rooted binary rectangle DAG on the full Cartesian product, children covering the parent, one valid fixed answer per sink. Children may overlap and enlarge. Reuse is unrestricted. The task is deterministic with zero error. Use [the ternary closures](https://github.com/amcnamara/research-complexity/blob/551ecf0dd8e90359ac5b4b8c725d84baaed4ff23/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-product/dense.md#closed-ternary-ports) with one port per incident Alice tuple. Accept words containing a coherent Alice row. Reject words contained in a Bob column, where Bob enables just passing tuples of correct parity at each vertex. Write $`T_k`$ for the minimum number of physical binary AND, OR and unary NOT gates including producers and at most $k$ NOTs, with constants, wires, depth and reuse free.

For $`L_d=2^{2d+1}`$ we have

```math
D(G,c)\le L_d(2T_0(G,c)+1),\qquad
T_0(G,c)\le L_d D(G,c).
\qquad (1)
```

A monotone gate has the rectangle of rows accepted by the gate times columns rejected by it. Children cover at both types of gates. The reachable cone with $s$ gates has at most $`s+1`$ input and constant nodes by counting wires. At a nonempty input rectangle Alice's tuple is known. Read the incident Bob letters in at most $`2d`$ bits, replacing this physical sink once by a binary tree. Return any incident failure if present and otherwise the vertex. This last inspection matters because a failure at the vertex is **not** itself a vertex answer. Discard empty nodes and repeat a child if needed.

Conversely, at a sink inspect Alice's letters at the answered vertex or at a fixed endpoint of the failed edge. The resulting port separates all rows from all columns of the refined rectangle. Build one monotone subcircuit per physical node from children upwards. A parent row set is contained in the union of the children's row sets, and similarly for columns when the parent is nonempty. Either both child column sets contain the parent column set, giving OR, or one misses a parent column, in which case the other contains **every** parent row. If both child row sets contain all parent rows use AND. In the remaining case the same child must contain both the parent rows and columns, by considering the uncovered row against each column. Use its wire. Empty rectangles have a constant separator. Monotonicity extends raw correctness to both closures. This is the binary rectangle conversion, with both inspections charged once per sink.

## Arbitrary lengths and extra edges

Suppose a connected graph $H$ contains a subdivision of $G$, possibly with extra edges. Use odd charges on both. First put the guest charges on the representatives, zero elsewhere. The actual charges can be reached by toggling along paths joining paired discrepancies. Swap the names of the two bits on both sides of each toggled edge. This preserves passage and complements the common bit on passing pairs. For the port game it permutes inputs. Hence work at the initial charge.

For search send each original letter down its whole path. Put singleton zero on every unused edge on both sides. Pull back each rectangle once, including on pairs with failures. A failed edge decodes to its source edge. A vertex answer must be a representative with passing star, since passing relay bits are equal. Discard unreachable or empty nodes. Thus $`D(G,c)\le D(H)`$.

For the closed ports disable tuples with unused letters other than singleton zero. At representatives copy the guest ports. At a relay require identical letters on the two path edges **and** that this letter occurs in a present port at a fixed endpoint of the original edge. Off the subdivision enable just the zero tuple. The extra presence tests prevent a spurious pair $`(*,*)`$ or opposite bits at a relay. Compute each endpoint marginal once by disjoint ORs, reusing it down the entire path. Coherent positive rows extend by repetition. Given any guest word below a single column, repeat that Bob letter along each path and use zero elsewhere. Every enabled relay now passes and has parity zero, even if many other ports are absent. Hence

```math
T_k(G,c)\le T_k(H)+ |E(G)|3^d .
\qquad (2)
```

A connected subcubic source family at unbounded orders of bounded successive ratio and $`D\ge 2^{\Omega(n)}`$ would therefore give the monotone lower bound on every simple four-regular expander with fixed positive expansion. Indeed use [Chuzhoy and Nimavat, v2, Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=3), an external preprint, to fit combined guest order and edge count at most $`\gamma v/\log_2 v`$ for a host of order $v$. Choose $`n=\Theta(v/\log_2 v)`$ since the guest cost is at most $`5n/2`$. A subcubic minor gives a subdivision by taking the median of the at most three attachment points in each branch tree, allowing repeated attachments and zero arms. Use (1) and (2). By [the first inequality of the dense comparison](https://github.com/amcnamara/research-complexity/blob/551ecf0dd8e90359ac5b4b8c725d84baaed4ff23/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-product/dense.md), this would also give $`2^{\Omega(v/\log_2 v)}`$ for **zero** NOTs at every odd product charge, $`16v`$ binary ports. The ternary host has $`81v`$ ports. At one NOT, (2) works if the **source circuit** lower bound already holds at one NOT.

## A local parity test on arbitrary words

Let a section select one present port at each vertex, independently, with no coherence condition. Use $E$ for existence of a section. On a section $t$ form

```math
p(t)=\bigoplus_{e=uv} \lambda(t_{u,e},t_{v,e}),
\qquad
\lambda(a,a')=[\{a,a'\}=\{0,1\}].
\qquad (3)
```

Here the right side uses distinct singleton letters. For any Bob letter passing against both, the XOR of the two common bits is exactly $`\lambda`$. For binary Bob letters both bits are forced equal. For wildcard Bob both Alice letters must be binary. Thus **every section of a negative word is odd**, by summing Bob's vertex equations. Every positive has at least one even section, its witnessing row.

Let $F$ test a one-vertex change flipping (3). At a vertex choose two present tuples and at each neighbor one present tuple. Compute whether replacing the first central tuple by the second flips the sum on these edges. OR the conjunctions for flipping patterns over all centers. This is a monotone circuit. It rejects all negatives, including those with empty vertices far away, by the same local identity and the two correct central equations. Any word with sections of both parities passes $F$, by changing one tuple at a time. We have proved the following uniform test.

* $E$ accepts all positives. $F$ rejects all negatives.
* Whenever a negative $b$ lies below a positive $a$, **either** $`E(b)=0`$ **or** $`F(a)=1`$.

At maximum degree $D$ and order $v$, $E$ uses at most $`v3^D`$ gates. For $F$, first compute marginal presence for each letter on each incidence. Only the neighbor's letter on the common edge matters. Enumerate at most $`3^{3D}`$ patterns per center. Both tests together cost at most

```math
B_D v,\qquad B_D=(D+1)3^D+(D+2)3^{3D}.
\qquad (4)
```

The choice of letters in marginal tests can be made independently since the graph is simple. Missing vertices and surplus tuples are allowed throughout.

## Quantitative obstruction to the disjoint-copy argument

Let $`(U_i,V_i)`$, $`i=1,2`$, be any two nonempty upward and downward promises on finite bit cubes with monotone separation costs $`m_i`$. Suppose a monotone circuit with $a$ binary gates and any number of outputs maps the pair of words to the ternary host, accepting all pairs of positives and rejecting whenever either block is negative, with the other arbitrary. Then

```math
\min(m_1,m_2)\le a+B_D v .
\qquad (5)
```

If $F$ accepts every image of $`(x,\mathbf1)`$ with $`x\in U_1`$, composition separates the first problem. Otherwise fix such an $x$ with $F$ false. Every image of $`(x,y)`$ with $`y\in V_2`$ is negative below that positive, so fails $E$. Composition with $E$ separates the second problem. This also proves (5) for the dual disjunction, accepting whenever one block is positive and rejecting if both are negative. Test $E$ on $`(y,\mathbf0)`$ for $`y\in V_1`$. Either this separates or save one accepting negative there. Every $`(y,x)`$ with $`x\in U_2`$ now passes $F$.

The proof uses only these slices. Even if the second map is chosen separately for each saved point, the same bound applies when each map costs at most $a$, the slices have the required polarities, and **only the specified comparisons** hold. For instance in the AND case, the entire second negative image need only lie below the first saved positive. With side-specific maps instead of circuits one can pull the tests back as rectangle DAGs if every directed difference on their images has an inexpensive decoder. A decoder with at most $b$ rectangle nodes per port costs at most $`b(2B_D v+1)`$ nodes in the successful slice, by the first conversion in (1) before inspection. Thus merely changing to arbitrary separate input encodings with fixed output answers cannot restore this argument either.

At degree four and guest order $`n=\Theta(v/\log_2 v)`$, two copies of a hypothesized hard search family would force $`a\ge 2^{\Omega(n)}`$ by (1) and (5). Equivalently any fixed-decoder version of the stated slices fails for all large orders. The obstruction even applies to attempts to reach the [all-one replacement product family](https://github.com/amcnamara/research-complexity/blob/551ecf0dd8e90359ac5b4b8c725d84baaed4ff23/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-product/dense.md#from-a-product-word-on-the-replacement-to-a-ternary-word) in this manner. Compose the proposed monotone map with the linear-size map from those product words to ternary ports, which preserves both closures.

In the simplest proposed construction the inactive block at top already displays all three letters on an edge. No Bob letter passes at all three. Fixing exterior letters or shifting charges cannot repair this. Even a single active relay testing only equality can fail on a negative whose Bob letter is wildcard. The presence test in (2) repairs that issue for one block. The linear tests (3)–(5) explain why the two-block difficulty extends much further. None of these tests separates the whole one-block promise, and no upper bound for a general one-NOT separator follows.
