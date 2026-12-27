# Forcing a single corner at exact half

CLOCK · [obligations](../../../../../../OBLIGATIONS.md) · candidate

The [earlier degree-three construction](../logic-symmetry-degree/result.md#what-the-bound-preserves), pinned at `65c92b2356fd6c203e4bb7815879cd642ee42c06` throughout, balances every valid square separately. Two copies then give another size. Here **one isolated vertex suffices** to select exactly one square, with its original unshifted size. A second version leaves the cell geometry completely unchanged and uses two isolates.

## A general rule with a designated letter class

A local rule checks letters and equalities at finitely many fixed walks from the current cell in two permutations and their inverses. The alphabet of $`q\ge1`$ letters includes a designated subset. Call a cell with a designated letter a corner. Suppose **every nonempty finite system satisfying the rule everywhere has at least one corner**. We need no way to find one in a graph lacking a valid decoding.

Put $`k=q+10`$, $`c=3+8(k+1)`$. For either fixed $`i\in\{1,2\}`$, one can effectively write a sentence of ordinary two-variable first-order logic with equality, simple undirected adjacency $E$ and a singleton $F$. For one labelled graph $G$ let $b$ count the vertices $f$ at which the sentence holds with $`F=\{f\}`$. The following are equivalent for each $`n\ge1`$.

1. Some graph on $n$ vertices of maximum degree at most three has $2b=n$.
2. Some nonempty system of $m$ cells satisfying the rule everywhere has **exactly one corner** and $`n=2cm+2(i-1)`$.

In fact every balanced graph has exactly $i$ isolates. The other vertices are precisely the cells of a valid such system. The isolates are part of the inspected graph. There is no restriction on connectedness, no order predicate and no internal counting operator.

## What the sentence asks

Write $`I(x)=\neg\exists y\,E(x,y)`$ and $`P(x)=\neg I(x)`$. Require at least one isolate and require

```math
 \exists x\exists y\,\big(P(x)\land P(y)\land x\ne y\land\neg E(x,y)\big).
```

This ensures at least three nonisolated vertices, since a neighbor of the first is a third. The intended graphs have many such pairs. In particular the two-isolate version must exclude a graph consisting just of one edge and two isolates. Without this guard its two isolates would suffice for balance.

* At an isolated first point, require that $`I\land\neg F`$ be empty for $i=1$ or a singleton for $i=2$. Thus all isolates vote if their actual count is $i$, and none vote otherwise. The singleton test on a unary formula $U$ is $`(\exists x\,U(x))\land\forall x\forall y\,((U(x)\land U(y))\to x=y)`$. In particular two isolates need only be counted **from an isolated first point**.
* At a nonisolated first point, require the local tail test below. This branch need not recognize the exact number of isolates.

In each abbreviation rebind the other variable inside a unary subformula. The branch on the mark is just the closed sentence $`\exists x\,(F(x)\land I(x))`$ or its negation. The construction never takes a census of other successful starts inside the sentence.

## Changing the cell test

Use the [ports and neighborhood tests](../logic-symmetry-degree/ports.md). A cell has $c$ positions off its tail, comprising three hubs and eight arms of $k$ vertices plus a leaf each. A tail starts at its own root and has a free final vertex. For a cell let $a$ be its corner indicator.

| Parameter | Tail vertices | Eligible tail positions | Vertices of the cell |
|---|---:|---:|---:|
| $i=1$ | $c-a$ | $c-a$ | $2c-a$ |
| $i=2$ | $c$ | $c-a$ | $2c$ |

For one isolate shorten just the corner tail by one, deleting its last vertex. For two isolates keep that vertex but deny it a vote. The latter change subtracts **two** from $2b-n$ per corner, since $b$ decreases by one while $n$ stays fixed. Both changes leave at least two eligible positions per cell. Noncorner tails are untouched.

For clarity, implement the changes in **every** cell parse, including destination parses. The letter is read at the root before checking the tail. Use the prescribed length in the pairwise distinctness, exact neighborhood and final leaf checks. At a prospective start try depths one through $c$ with the same direction and root tests as before. Require the actual mark on the parsed tail at one of the first $c-a$ positions. Require checked neighbors in all four directions and the same checked cells along the walks of the rule, including all prefixes, then the rule at this starting cell. These are finite expansions. No recursive call to the whole sentence occurs.

Here are the details ensuring that the changed geometry preserves the inputs to the counting argument.

* At a genuine root the arm codes are $2$ and $9+j$ for letter index $`0\le j\lt q`$. The tail shows no terminal in the tested depths through $k-1$ since $`c-1\gt k`$. On a start at depth $d$ on the tail, the direction toward the root still exhibits side leaves on increasing distance paths at depths $d+3$ and $d+10+j$, both at most $c+k$. The free direction, if present, exhibits only one depth. Isolates have no effect on these layers. The hubs, tips, arm tests and reciprocal joins are unchanged. Thus every eligible position passes in an intended graph.
* On **arbitrary** graphs count distinct cells passing the cell-with-checked-neighbors test, whether or not their own letter rule succeeds. Call these checked cells. They are disjoint or identical. Indeed each checked position has a unique nearest hub, where externally a hub has degree three and no adjacent leaf. From a tail only its root is accessible before any other hub. On an arm the two hub distances along the chain are $d$ and $2k+1-d$ with $`1\le d\le k`$. A side leaf adds one to each. The checked reverse arm and the exact neighborhoods exclude earlier exits. Sharing a position therefore identifies a hub. Its terminal depth classes fix its role and the unique inward connection if needed. From the root its letter fixes even the modified tail length. This is the [disjointness argument](../logic-symmetry-degree/ports.md#disjointness-before-assuming-balance) with all tails still longer than the hub tests. In particular every checked position is nonisolated.
* A successful nonisolated start is in exactly one checked cell and is eligible there. If each checked cell has even one successful start, then the checked cells themselves carry the two required permutations and the rule holds throughout. Indeed the successful start requires **checked** cells at each one-step destination. Include all four one-step walks in the test even if the rule omits some. Opposite tips are required to match in both directions, and the root of a checked cell is unique. Thus inverse steps undo the forward steps, and every further walk used in the rule follows these very permutations. This implication needs no prior coverage of the graph.

The finite construction uses only the two names. For example, a neighbor set of a named singleton $U$ is defined by $`\exists y\,(U(y)\land E(y,x))`$. Build layers by taking unions, differences and neighbors. Find first neighbors reaching a given terminal depth by intersecting with successive previous layers on the way back. Every walk step to be named uses a checked singleton. The pairwise comparisons, exclusions and tail disjunction are Boolean combinations of such formulas. The number of abbreviations and their expanded lengths can depend on the finite rule.

## Why the allowance cannot pay for a failure

Only graphs passing the guards can balance at positive size. Write $j$ for the actual isolate count. The nonisolated votes are confined to disjoint eligible tails, each with at most half the size of its cell. If $`j\ne i`$ all $`j\ge1`$ isolated vertices vote false, making $`2b\lt n`$. Hence $j=i$, and all $i$ isolates vote true.

Let $m$ count checked cells, $A$ their corners, $r$ all uncovered nonisolated vertices and $d$ the number of eligible positions missing a vote. This is a decomposition of the **same graph**, allowing arbitrary mixtures of defects. The table gives

```math
 n=i+2cm-(2-i)A+r,\qquad
 b=i+cm-A-d,\qquad
 2b=n\iff iA+r+2d=i. \qquad (1)
```

If $m=0$ then $`r\ge3`$, impossible. Since $`d\le1`$, every checked cell has a vote. Thus the rule holds on a nonempty permutation system. By hypothesis $`A\ge1`$. Equation (1) now forces $A=1$ and $r=d=0$. This order of inference matters for two isolates, where the equation alone would allow one missed vote or two uncovered vertices in a cornerless system.

Conversely take any valid system with one corner. Build its graph, add $i$ isolated vertices and label all vertices arbitrarily. Every intended eligible position and every isolate votes. There are no extra votes since all cells are checked, disjoint and cover the nonisolated part. Formula (1) gives balance and the claimed size. All vertices have degree at most three.

[Balance.lean](Balance.lean) checks the isolate inference and the finite coverage argument using actual sets of positions. It assumes the disjointness, eligible-set bounds and rule implication just stated. It does not verify graph parsing or the rule for computations.
