# A limit for locating the witness by regions and crossing patterns

**Method bound on the same family.** There are constants $`\gamma,\zeta\gt0`$ for which the following holds at every sufficiently large order. Use [the affine preprocessing](affine.md), [region tests with arbitrary trees of messages](messages.md) and [crossing templates](masks.md).

* Even all possible single-output-edge parity checks are insufficient. Allow in addition fixed masks with no uncancelled edge and fixed templates, fewer than $`2^{\gamma P}`$ in total. Each template may use a different partition, even with parts of order up to $`\zeta P`$.
* The test still misses a negative with **every** odd component of **every** witness spanning the host. It has exponentially many distinct slope witnesses. The message failure persists even with every region and every interface of size at most $`\zeta P`$, any number of rounds and arbitrary overlap.

The statement concerns that test, including the correct answers of all its regional subroutines. The family below has a separate cheap separator. In particular the count of patterns cannot be charged as a number of arbitrary physical gates.

## Variable cycles and independent local choices

Use the [pinned construction](https://github.com/amcnamara/research-complexity/blob/ded5c640b9b81e1f0e050a75ca735938c3a088cb/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-remote/layout.md#fixed-choices-and-sizes). From the skeleton at scale half its order rounded down, take one expanding induced piece and let $J$ be its full socket, tuple and tree expansion as in the source construction, **before** reserving any path. By [the group calculation](nets.md#coverage-of-the-given-pieces), $J$ has maximum degree three, order $`N=\Theta(P)`$ and edge expansion at least a fixed $`\alpha\gt0`$. It is outside the core.

In each remaining skeleton cycle choose one simple cycle of bounded order among its local physical vertices. For clarity, at a socket take four tuples indexed by a square on its two cycle coordinates, fixing any link coordinate. Consecutive corners differ in just one coordinate, and agree on the other. Connect them inside the tree of the common coordinate and value. The four cell trees used are distinct with disjoint interiors. Their paths touch only the appropriate corners among tuple vertices. This gives a simple cycle. All these cycles are disjoint from one another and from $J$. Write $`\mathcal D`$ for the collection. There are $`\Theta(P)`$ cycles despite the large fixed alphabet.

Choose **any even edge set** $F$ of $J$, meaning even incidence at every vertex. Define the primary graph $`M_F`$ on all host vertices by deleting $F$ and all edges of cycles in $`\mathcal D`$. It has degree two or four at every vertex. It retains the whole cubic core and every request into it. In particular $`M_F`$ is connected with constant edge expansion $`\delta_0\gt0`$ independent of $F$. Indeed, in a cut take the side with at most half the core, of order $a$ with $i$ core vertices. Its boundary has size at least $`\max(\delta i,a-2i)`$ from core expansion $`\delta`$ and distinct requests. This is at least $`\delta a/(2+\delta)`$, which also suffices relative to the smaller side.

At each vertex permit exactly the tuples satisfying the following equations.

1. The addresses on primary edges sum to the fixed charge there.
2. At a vertex on a cycle in $`\mathcal D`$ the two cycle addresses also sum to zero.

The other addresses are free. Write $`y_F`$ for the resulting word. All its stars are nonempty affine lists. Outside the chosen cycles there are eight tuples per star. On those cycles there are four. The equations within each star have disjoint nonempty supports. A linear form is constant there exactly when its support selects whole equation supports and no free coordinates, by the row-space calculation. Thus matching endpoint coefficients force the same primary selection throughout $`M_F`$, and independently a constant selection on each cycle in $`\mathcal D`$. Odd total requires the primary selection. Conversely all these choices work. There are exactly $`2^{|\mathcal D|}`$ slope witnesses. They all have a connected spanning odd component. The primary cover by itself needs four deletions at each cycle vertex, and independent cycle toggles defeat the unmodified [uniqueness guard](https://github.com/amcnamara/research-complexity/blob/79d997fc471f24135a695d148b0d44f9291dbf96/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/bob.md#the-producer-of-the-single-negation).

## Exponentially many patterns across every small-block partition

Fix **any** one partition of the host into parts of size at most $N/4$. Inside $J$ contract the connected components within each part. Keep all between-part edges, including multiplicities, to form a connected multigraph $K$. Give each contracted vertex its original weight. Each weight is at most $N/4$ and their sum is $N$. Put

```math
d=|E(K)|-|V(K)|+1.
```

The projection of the even edge sets of $J$ to the crossing edges is exactly the cycle space of $K$, of dimension $d$. Necessity follows by adding incidences in each contracted component. For sufficiency the boundary demand is even within each component, so a spanning tree there completes the edge selection. The dimension follows by taking one fundamental cycle per nontree edge in $K$. Equivalently every choice of the $d$ nontree bits has one completion on a tree.

Some fixed $`\lambda\gt0`$ gives $`d\ge\lambda N`$ for partitions with maximum part size at most $`\mu N`$, where $`\mu\le1/4`$ is sufficiently small. In a spanning tree of $K$ choose a weighted centroid, moving to a branch of weight greater than half whenever one exists. The traversed edge can never be used in reverse. At the centroid every branch weighs at most $N/2$ and their total is at least $3N/4$. Take branches up to the first total at least $N/4$, ending at most $3N/4$. In $J$ the corresponding cut has at least $`\alpha N/4`$ edges. Tree edges in it all touch the centroid, so there are at most $`3\mu N`$ of these. At most $d$ further edges are available. Choose $`\mu\le\alpha/24`$ to get $`d\ge\alpha N/8`$.

When $F$ is uniform on its binary vector space, the projected vector is uniform on these $`2^d`$ possibilities by equal fiber sizes. All witnesses of $`y_F`$ have slopes on $J$ exactly the complement of $F$. Hence the fraction covered by any one specified crossing pattern is at most $`2^{-\alpha N/8}`$, even after allowing all internal slopes. This holds individually for each proposed partition. A mask with no output edge rejects only when it describes an odd witness, and is subject to the same estimate using singleton parts. No small part is infeasible in isolation, since any local contradiction would give an odd witness supported there.

Choose fixed $`\zeta\gt0`$ with $`\zeta P\le\mu N`$ and $`0\lt\gamma P\le\alpha N/16`$ for all sufficiently large orders. By the union bound, some $F$ avoids every listed pattern and zero-output mask, in fact all but at most a $`2^{-\gamma P}`$ fraction do. This counting is an existence proof on the fixed host. There are no random gates.

## Why the common preprocessing and messages cannot rescue the test

Every coordinate takes both values in its local list. Matching does nothing. A mask with one uncancelled edge selects an odd number of incidences overall. If all local forms were constant, each would have even support, which is impossible. At least one vertex supplies both bits so the total possible set is full. For the selected $F$ all listed zero-output masks admit zero as well. Therefore $`A(y_F)=y_F`$ at every round.

Now decrease $`\zeta`$ if needed so that $`14\zeta P\lt\delta_0 v`$. On any domain $I$ of at most $`7\zeta P`$ host edges, deleting the queried primary edges from $`M_F`$ leaves a unique component $L(I)$ of order greater than $v/2$. Otherwise summing the original boundaries of all components gives $`\delta_0 v\le 2|I|`$. The components $L(I)$ are nested in reverse order of domain inclusion.

Use the [moving exception strategy](https://github.com/amcnamara/research-complexity/blob/ded5c640b9b81e1f0e050a75ca735938c3a088cb/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-remote/carrier.md#partial-assignments-with-a-movable-exception). For each domain take the restrictions of global addresses that are zero on all nonprimary edges and satisfy the primary equations except at one vertex $`z\in L(I)`$. Such addresses exist for each choice by toggling a primary path from the charged vertex to $z$. They satisfy every fully queried star since an exceptional vertex in the large component has some unqueried primary edge. For an enlarged domain $I'$ in the same range move the exception to any $`z'\in L(I')`$ along a path in $L(I)$, toggling only unqueried edges. Thus every such partial address has an extension. Restrictions remain in the strategy by nesting.

Keep these states in the message iteration. For any given parent, region $S$ and two child sets, the union of their three interfaces and $`E^+(S)`$ has size at most $`7\zeta P`$ by degree four. Extend the parent address to that union. This gives legal child states and a local solution for the prescribed boundary. Induction proves survival at every round, including the empty state. The same extension defeats every isolated regional check, even on the allowed larger regions. This proves the method bound at the level of the **actual** joint decision, without summing separate gate lower bounds.

## A separate check on the significance of the failure

The displayed family can be recognized against all positives with one NOT and polynomial size. In checking for an odd witness, disallow every nonzero slope on the fixed cycles of $`\mathcal D`$. Every $`y_F`$ still has its primary witness. At every vertex it is now the only nonidle local equation that holds, since an additional cycle equation uses forbidden positions. On a positive no such restricted odd witness can exist.

Use the [one-NOT construction](https://github.com/amcnamara/research-complexity/blob/79d997fc471f24135a695d148b0d44f9291dbf96/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/bob.md#the-producer-of-the-single-negation) with those labels deleted initially. The nonempty-star guard holds on positives and on this family. If uniqueness fails, accept. If it holds, the supported nonidle labels match on their selected edges and decompose into components. The two positive rails of each determined bit permit checking all component parities by the cited cubic implementation. Reject if one is odd. This costs $`O(P^3)`$ gates with one NOT. For this conclusion the cycles of $`\mathcal D`$ are fixed and $F$ is completely unknown.

Thus a large number of distinct crossing patterns is compatible with a cheap adaptive computation. What is missing on the full promise is an upper handling arbitrary unresolved choices within the same small rank budget, or a lower against every such implementation. Neither the pattern count nor the number of witnesses proves an extra NOT requirement.
