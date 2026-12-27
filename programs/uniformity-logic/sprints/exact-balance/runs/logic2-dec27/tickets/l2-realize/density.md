# Sparse spectra force many vertices in the short cycles

REALIZE · [assembly theorem](assembly.md) · [formal arithmetic](Pump.lean)

Fix a ball radius $`R\ge1`$, a Presburger condition $Q$ on the exact rooted histogram and a treewidth bound $`k\ge0`$. Let $S$ be **all** positive graph sizes at which $Q$ holds on some simple subcubic graph. This includes exact singleton balance using any correct fixed-radius table with capped global counts. For a witnessing graph $G$ of size $n$ write $s$ for the least number of vertices whose deletion from $`H_R(G)`$ leaves treewidth at most $k$. First keep the edges of cycles of length at most $`2R+1`$, then delete vertices.

**Claim.** There is an effective constant $C$ depending only on $`R,Q,k`$ such that for every such witness,

```math
 n\le C(s+1)
 \quad\text{or}\quad
 \exists d\in\{1,\ldots,C\}\quad
 \forall j\in\mathbb N,\quad n+jd\in S.
```

Thus for any spectrum containing no infinite arithmetic progression, *every* sufficiently large witness needs linearly many deletions even in this subgraph. In particular the vertices in components of $`H_R(G)`$ of treewidth greater than $k$ number at least $`n/C-1`$, as they are one possible deletion set. They all lie on short cycles. Even a maximal packing of vertex-disjoint short cycles then has linear cardinality. Every short cycle meets a packed one, so the vertices covered by all short cycles lie in bounded-radius neighborhoods of the packed vertices.

More generally, if at every sufficiently large accepted size there is **some** witness with $`s=o(n)`$, the spectrum is ultimately periodic. Take the union of all rays from the second alternative. For each of finitely many steps and residues, only the least start matters. All sufficiently large members of $S$ belong to this union. This reasoning does not supply those least starts effectively.

## A small set of attachment vertices

Take the certificate from [assembly](assembly.md). Its underlying graph is $`H=H_R(G)`$ with finite vertex colors, including the flags for the constantly many extra edges. All structural checks are one fixed first-order sentence on this colored graph. All other checks, including $Q$, form a fixed Presburger condition on color totals. There is no need to remember the original free pairings.

Choose a deletion set $X$ of size $s$. Root a binary tree decomposition of $`H-X`$ of width at most $k$ (an empty bag suffices for the empty graph). Mark the root and one bag per neighbor of $X$ outside $X$, then close the marked nodes under lowest common ancestors. There are at most $`6s+1`$ marked nodes, since each additional branching point joins two previously separate marked subtrees. Let $Z$ consist of $X$ and the vertices of marked bags. Then

```math
 |Z|\le s+(k+1)(6s+1).
```

After removing the marked nodes, each component of the decomposition tree has a marked parent and at most one marked child outside it. Two distinct downward exits would have an unmarked lowest common ancestor. There are at most $`2(6s+1)`$ such components by binary branching. Each vertex outside $Z$ occurs within one component, by connectedness of its bags. Group these vertices by component into nonempty sets $Y$. There are no edges between distinct sets. Each neighbor in $Z$ of such a set occurs in one of the two adjacent marked bags, since it occurs with the set and also in a marked bag. There is no direct neighbor in $X$ by construction. Thus each set has at most $`2(k+1)`$ neighbors outside.

## Substitution keeping the entire interface

Order the outside neighbors of each $Y$. Use as its type the first-order type up to the rank of the structural check of the colored graph on $Y$ and those neighbors, with the ordered neighbors named. Include the boundary length, colors and induced boundary edges. For each of finitely many types take all possible **interior** color vectors on graphs of that type of width at most $`k+2(k+1)`$ with nonempty interior. These sets are effectively semilinear by the same decomposition grammar, marking the boundary by distinct flags and emitting only for interiors. Each original piece is covered by restriction of the decomposition and addition of the boundary to all bags.

Replace a piece by any one realizing its type, gluing only the named boundary to the same vertices. The structural sentence survives. In the finite-round comparison, play identically in the rest of the graph and use the boundary-preserving strategy inside the piece. There are no edges across the two interiors. Repeat one replacement at a time, including when boundaries intersect. The check includes the flags defining the extra edges, so a long extra edge need not be cut into two independently realized graph edges.

Use a descriptor $u$ consisting of the counts of each color in $Z$ and the number of pieces of each type. Its sum of coordinates satisfies $`|u|_1\le c_k(s+1)`$ for a fixed computable $`c_k`$. Form a relation $`P(u,N)`$ by summing the counts in $Z$ with one allowable interior vector per piece, imposing the arithmetic checks on the total and requiring total size $`N\gt0`$. This is effectively semilinear even when the multiplicities vary. For each linear component of an allowable set, choose the number of pieces using its base. Use its period generators with arbitrary nonnegative coefficients if that number is positive, and with zero coefficients otherwise. All periods can be assigned to the first piece using that base.

We have $`P(u,n)`$. For this **particular** descriptor every $N$ with $`P(u,N)`$ is in $S$. Reuse the actual graph on $Z$ and the actual list of attachment tuples, allocate the interiors by type, apply substitution and complete the ports again. We make no assertion about the realizability of arbitrary descriptors from their counts alone. Projecting away the descriptor before this step would lose the conclusion.

## A bounded period from the current size

Take a finite union of linear sets representing $P$. Bound every last coordinate of a base and every last coordinate of a generator by $B$. In a component with no generator increasing size while keeping the descriptor fixed, each generator contributing to size consumes at least one unit of descriptor mass. Thus $`N\le B(|u|_1+1)`$. Otherwise one can add the positive size-only generator indefinitely, starting from the very same point. Taking $`C=\max(1,B(c_k+1))`$ proves the claim.

[Pump.lean](Pump.lean) proves this last finite-union statement for arbitrary finite descriptor coordinates, using the sum of all last coordinates as a common bound. Its conclusion keeps every descriptor coordinate fixed and bounds the step. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. The decomposition, logical substitution, identification of the semilinear relation and graph reconstruction are hand arguments.

## Scope and comparisons

This applies to the whole scaled-square spectrum under the [reviewed compiler](https://github.com/amcnamara/research-complexity/blob/fc49d11bdf3fbabbffe70ac59fdcfda44104bbb5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-squares/review.md) because successive permitted sizes have diverging gaps. It also applies to any other fixed histogram predicate with no infinite progression, irrespective of how its witnesses are encoded. The [component argument](https://github.com/amcnamara/research-complexity/blob/ad2935efc919974f4f0eab585e3cc80b42568949/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/components.md) uses a stronger gap condition to control the number of connected components in a two-name setting. Here the constraint concerns deletion inside the short cycles and allows arbitrary fixed Presburger tests of the counts. Neither analysis bounds the cost of arbitrary size decisions. For instance every scaled square could be recognized by integer arithmetic while every witness still obeys this inequality.

The partition is the bounded-degree case of a protrusion decomposition. Compare [Kim, Langer, Paul, Reidl, Rossmanith, Sau and Sikdar, Definition 7 and Section 3](https://arxiv.org/pdf/1207.0835v2#page=9) and the [2026 treatment by Sharma and Włodarczyk, Definition 7](https://arxiv.org/pdf/2601.08424v2#page=4). We give the direct partition to fix the boundary count. The extra step is to carry the full set of attainable color totals through substitutions and infer an additive period on the original spectrum. This is a candidate deduction with priority and independent review open.
