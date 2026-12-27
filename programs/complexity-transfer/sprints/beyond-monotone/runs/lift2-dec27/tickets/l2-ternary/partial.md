# Partial star assignments give an equivalent source without a degree bound

**Gadget · structural candidate.** On a subcubic graph the ternary game is equivalent, up to linear circuit cost, to the following conflict problem for two independent partial assignments to the original Tseitin equations. The conversion preserves **every** NOT cap on the corresponding closed port problems. The conflict problem itself transfers through arbitrary graph minors. This gives a different sufficient test for the dense one-NOT consequence, and a necessary and sufficient test for the proposed subcubic search source. It does not settle the exponential lower bound.

## The conflict problem

Let $G$ be a connected loopless graph with $n$ vertices, $m$ edges and an odd charge vector $c$. Parallel edges are allowed here. Each player independently marks any subset of vertices as omitted. At each other vertex give a complete binary star with sum equal to its charge modulo two. Require consistency of the two labels of an edge within the player's own input whenever both are given. Equivalently, specify each edge touching a covered vertex just once. An edge between two omitted vertices is unspecified.

Give **any one** of the following answers.

1. A vertex omitted by both players.
2. An edge specified by both players with different bits.

These answers are total. With neither kind of conflict we could take the union of the two partial assignments, satisfying every equation. Use the same full-product, physical rectangle-DAG count as [for ternary search](transport.md). Write $R$ for this minimum. This game uses the product of all individually legal partial assignments and makes no joint promise. The two sides have the **same** domain.

Use $`n+2m`$ input bits for the corresponding closed port problem. A raw positive has $`h_v=1`$ at each omitted vertex and a rail $`r_{e,b}=1`$ for each specified edge of bit $b$, with the rest zero. A raw negative has all ones except for zero at each omitted vertex and zero on the **opposite** rail from each specified edge bit. Take upward and downward closures respectively. Let $`J_k(G,c)`$ count gates as for $`T_k`$ in [the first note](transport.md). A directed port witnesses a conflict. Conversely a conflict answer on a rectangle gives a port, since on a nonempty product with opposite bits on a given edge the two bits are individually fixed. The binary conversions of (1) therefore give

```math
J_0\le R\le 2J_0+1.
\qquad (9)
```

The vertex bits have a useful interpretation on an arbitrary word. For a positive witness require the equations at **every** vertex with $`h_v=0`$ and one common label on each edge touching these vertices, using only present rails. For a negative witness require the equations at **every** vertex with $`h_v=1`$, using only labels whose opposite rails are absent. This is exact in both directions. Shrink the covered set of any witness to the required vertices, or take these vertices as the covered set. Charge changes of even weight are rail permutations by toggling along paths.

## Closed maps at fixed NOT budget

Here $G$ is simple. For $`P=\sum_v 3^{\deg(v)}`$ and maximum degree $D$,

```math
\begin{aligned}
J_k(G,c)&\le T_k(G,c)+m+DP &&\text{for every } D,\\[0pt]
T_k(G,c)&\le J_k(G,c)+4096n &&\text{for }D\le3 .
\end{aligned}
\qquad (10)
```

These are maps on arbitrary bit words, including those with surplus positive ports and missing negative ports. All auxiliary circuits are monotone. No copy of a downstream circuit is made. Free constants, wires, depth and reuse are as in (1).

### From partial assignments to ternary ports

On edge $e=uv$ allow letter $b$ if its rail is present, and allow wildcard if $`h_u\land h_v`$. Enable a ternary port when every letter is allowed and either $`h_v=1`$ or the tuple is entirely binary with the correct sum at $v$. This costs one AND per edge and at most $D$ gates per port. A witnessing positive assignment gives a row by using wildcard on unspecified edges and the bit otherwise.

From a witnessing negative assignment take Bob's ternary word the same way. At any vertex he covers, all incident Bob bits are fixed and correct. An allowed singleton must agree with him, and wildcard passes. Where he omits the vertex we have $`h_v=0`$. A present tuple must already be a complete correct star, with binary letters agreeing with every incident bit he did specify. Thus it also passes there. This proves the first inequality.

### From ternary ports to partial assignments

For a single tuple, use this rule on either side.

* With at least two wildcards omit the vertex.
* With one wildcard fill in the unique bit giving correct parity and cover the vertex.
* With none, take the specified star if correct. Otherwise report an invalid tuple.

Call a completed star **forced**. The following two facts use the actual cell relation.

1. At a vertex with passing cells and correct parity, a forced star of either party is necessarily the vector of actual common bits. An invalid tuple cannot participate.
2. At degree at most three, two omitted stars at the same vertex have a common wildcard position, hence cannot pass. This is the only degree constraint in the logical test.

On the ternary input word compute the following monotone tests.

* $C$ requires at least one tuple per vertex and, on every edge, a pair of present tuples at its endpoints displaying the **same** letter there. This need only be true separately for each edge.
* $F$ detects any present invalid tuple, or an edge with two present endpoint tuples displaying wildcard on that edge and forcing opposite bits there.
* Output the omission bit at a vertex if some present tuple omits it. Output a rail for bit $b$ if some endpoint has a present forced star assigning $b$ and the other endpoint has a present tuple with the **same displayed letter** on that edge. Here a forced bit refers to the completion and a displayed letter refers to the tuple before completion.
* Replace each provisional output $u$ by $`F\lor(C\land u)`$.

For a positive word take a witnessing row. It passes $C$. Any locally invalid completion on this row sets $F$, including if opposite forced bits occur, since their shared row letter would have to be wildcard. The all-one output is positive. Otherwise the partial assignment obtained by completing the row is legal and every coordinate of its positive word appears.

For a negative word choose one Bob witness on the entire word. No present tuple is invalid. Two incident wildcard occurrences forcing different bits are impossible since both require the same binary Bob letter. Thus $F$ fails. When $C$ fails, the zero output is negative. Otherwise Bob's own completions are valid. Each vertex has a present tuple, so a binary wrong Bob star cannot occur. At a shared Bob wildcard, the pair of matching letters guaranteed by $C$ must be binary and forces the two completions to agree whenever both cover. At a binary Bob letter agreement is automatic. Consequently Bob defines a legal partial assignment.

An output omission bit can occur only at a vertex covered by Bob, by fact 2. For any rail witness the two endpoint tuples used have the same displayed letter. It passes against one Bob letter and thus gives a single common value. This is the forced bit on the originating side by fact 1. If Bob specifies the edge through **either** endpoint, it is also his bit. Hence the whole output is contained in his negative word. Merely checking a forced star at one endpoint without the matching letter could give the wrong bit at an edge where Bob has a wildcard.

For a coarse gate count form conjunctions only for pairs displaying the same letter, at most $`3\cdot 9^2=243`$ per edge. Each matching pair contributes to the edge test, at most one conflict test and at most two rail lists. Counting these four list memberships separately and one conjunction per pair costs at most $`1215m`$. The single-vertex lists, combining all tests and the final two gates per coordinate add at most $`100n+6m`$, within (10) since $`m\le3n/2`$.

The rule fails already at degree four. Take a complete graph of order five with one charge. Bob is wildcard on a Hamilton cycle and zero elsewhere. Each star supports both values on each cycle edge, since exactly two letters there must be binary and their XOR gives the charge. The other two can be wildcard in the same tuple. Thus $C$ holds on this negative word, $F$ fails and **every omission bit is produced**. No negative partial assignment can cover every vertex. This shows the boundary of this rule only.

## A family with no vertex answers

Replace each vertex of any $G$ by a cycle of length $`\max(3,\deg(v))`$, one distinct attachment for every incidence, and join the appropriate attachments. Denote this simple connected subcubic graph by $L$. Its order is between $`\max(3n,2m)`$ and $`3n+2m`$. Put the old charge on one vertex per cycle, zero elsewhere, or move to one charge by the public flips.

Given one partial assignment, mark all vertices of an omitted cycle as omitted. On a covered cycle place the specified external bits at the attachments. Set a distinguished internal edge to zero and propagate the parity equations along the remaining path. Existence follows by summing the equations on the cycle. Use the **same deterministic choice** on both sides. Now give each edge the ternary letter of the resulting assignment, using wildcard for unspecified edges.

On any pair in this full restricted product, no vertex can be an answer. On a doubly omitted cycle the two internal incident cells fail. Everywhere else at least one player supplies a complete correct physical star, so if the incident cells pass their bits satisfy it. Every edge failure decodes as follows.

* On an old link, opposite bits give that old edge. Two wildcards give a common omission at either endpoint.
* On a cycle, two wildcards mean that old vertex was omitted twice. Opposite bits require two covered copies with distinct underlying star assignments, by determinism. Read their labels to find a disagreement.

One can inspect the incident status and labels in $`2+2D`$ bits for bounded $D$. For arbitrary degree use **parity** for a polynomial overhead. The internal bit is a fixed constant plus the XOR on a fixed prefix of external labels, by path propagation. Once the two sides are known to cover and differ there, their prefix parities disagree. Bisect the prefix and inspect its left half parity on both sides, keeping a differing half. Empty prefixes cannot differ. This costs at most $`2\lceil\log_2\max(1,D)\rceil`$ more bits. With at most four preliminary bits for the statuses and cases, the binary trees use at most $`128(D+1)^2`$ nodes per physical sink. Root and child covers just pull back. Thus even on this product with **only edge failures as possible answers**, a small ternary solver implies a small solver of the partial problem. This is a restriction on each private side separately. No solver for an arbitrary joint promise is assumed.

## Minors at linear gate cost

Suppose a connected simple $H$ has a model of $G$ by disjoint branch trees, one distinct link per old edge. Allow any odd charge on $H$. Move it to chosen roots representing the old charges by path switches. Write $N$ for the host order. Then

```math
J_k(G,c)\le J_k(H)+6(2m+N).
\qquad (11)
```

Copy each omission bit to its branch, and make unused vertices covered. Copy both rails of each old edge to its link. On edges outside the model specify just zero. Going up each branch tree, a parent edge value is the sum of the charge at that vertex, all its external link values and all child values. Compute the possible rails by the two-output XOR operation on sets of bits. A sum of two such sets takes four ANDs and two ORs. If a summand is missing, both outputs are absent. Start with the fixed charge and include each link end and each tree child once. The root need not output a parent. This gives the cost in (11).

For positive witnesses, leave an omitted branch entirely omitted. In a covered branch the prescribed link values are available, so the required propagated tree labels are present. The root equation follows from the old one. Unused zero edges cause no difficulty, including at omitted branches. For negative witnesses extend Bob by the same propagation on covered branches, leaving omitted branches omitted. At a covered branch every computed internal rail, if present, equals his bit since the old link rails were subsets of the prescribed singletons. No internal rail in a doubly omitted portion of his graph is constrained. All links and unused edges obey the negative promise too. This proves (11) for **all** input words in both closures. A large old degree never incurs enumeration of its star patterns.

Parallel repetition alone cannot amplify this problem. Collapse each parallel class to one edge to make $G'$ and let $m'$ be its edge count. Then

```math
J_k(G',c)\le J_k(G,c)\le J_k(G',c)+6(m-m').
\qquad (12)
```

For the first inequality pad one link per class by constant zero labels on the other links. For the second use the same rail sum operation over each class. Either all edges of the class are specified by a private witness or none are. Parities at both ends agree with the sum. Missing rails on the negative side only remove outputs. The [high-degree bundle theorem](https://github.com/amcnamara/research-complexity/blob/75ba91ea830b3f5c949cc4d1e80ead170776a9dd/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-products/bundle.md) therefore concerns a different game. Even a large parallel class here costs only linear extra gates.

## Consequences and the missing claim

By (1), (9), (10) and the cycle construction, the requested exponential subcubic search source exists **if and only if** some connected graph family of combined size $`n+m`$ and bounded successive size ratios has $`R\ge 2^{\Omega(n+m)}`$. No degree bound is needed on the latter. The same equivalence holds replacing both search claims by $`T_k`$ on subcubic graphs and $`J_k`$ on general graphs for fixed $k$. Use (11) on the cycle construction with a spanning path inside each cycle. Costs are at most linear in the combined size. To keep increasing orders after a bounded-factor conversion one can take the first index crossing each sufficiently spaced geometric threshold. In either version one may use singleton charges.

In particular one such family with $`J_1\ge 2^{\Omega(n+m)}`$ would imply the full [dense one-NOT claim](https://github.com/amcnamara/research-complexity/blob/551ecf0dd8e90359ac5b4b8c725d84baaed4ff23/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-product/dense.md) by the expander minor theorem, (11), the first inequality of (10) on the four-regular host and the earlier 65-gate-per-vertex product map. The growth assumption fits a guest with $`n+m=\Theta(v/\log_2 v)`$. Use $L$ if necessary when applying the simple-graph minor theorem. The conclusion would be at $`16v`$ product ports, every odd charge. The assertion with $R$ alone gives only the zero-NOT consequence by this argument. The two-copy obstruction remains, since any cheap monotone conjunction or disjunction into bounded-degree partial assignments could be composed with the first map of (10).
