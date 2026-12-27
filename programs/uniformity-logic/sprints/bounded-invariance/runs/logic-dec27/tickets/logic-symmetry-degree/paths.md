# A uniform algorithm through degree two

Fix a maximum degree $`\Delta\in\{0,1,2\}`$. For any first-point sentence $`\theta`$ the first balanced size, or its nonexistence, is computable **from the sentence alone**. This holds even for unrestricted first-order syntax on the same graph and singleton vocabulary.

## Words with one position per vertex

Every finite simple graph of maximum degree at most two is a disjoint union of paths, including singletons, and cycles of length at least three. A component with an endpoint is exhausted by following its path, since there can be no fork. With every degree two, following the edges returns to the starting point and exhausts the component.

List the components in any order and the vertices of each in path or cyclic order. At each position record whether it starts a path, starts a cycle, or continues the current block. Add a sign to each position. Require a nonempty word, the first position a start, and every cycle block of length at least three. For degree at most one allow only path blocks of lengths one and two, and at degree zero just singletons. These conditions are regular. Every such encoding gives a graph labelled by word positions. Every permitted graph has such an encoding up to a relabelling that preserves the number of true starts.

Adjacency is first-order definable from the letters and the position order. Use consecutive positions within a block, or the first and last of one cycle block, in either order. Two positions in increasing order are in one block just when no new block starts strictly after the first and up to and including the second. The last position of a block precedes a start immediately or ends the word. Replace adjacency accordingly. For a fresh variable $z$ replace $`F(x)`$ by $`x=z`$ in $`\theta`$ and require at every $z$ that the result agrees with the positive sign there. This formula on words may use extra variables. A quantifier over vertices still ranges over the **whole** graph, so cross-component tests are retained.

Construct a finite automaton for this requirement. For each free variable give the word an additional track with exactly one marked position. Atomic tests of equality, order and letters are finite-state checks. Use Boolean closure, taking complement relative to valid tracks, and project a track for existential quantification. Projection guesses the erased marks while the track test checks uniqueness and existence. Induction gives the finite automaton effectively. Erase the block information by projection and retain just the signs. There are no empty transitions needed. Call the resulting state count $K$ and keep the initial state nonaccepting. The language consists exactly of the possible sign strings in these layouts.

## Computing the shortest balanced word

A sign string has equally many pluses and minuses exactly when it belongs to the grammar

```math
 S\ \longrightarrow\ \epsilon \ \mid\ {+}S{-}S\ \mid\ {-}S{+}S .
```

For a nonempty balanced word use the first return to zero of the signed sum. This gives the opposite sign matching the first and two shorter balanced words. Conversely each production preserves balance.

Decorate $S$ by an ordered pair $`(i,j)`$ of states for a path from $i$ to $j$. An empty derivation is allowed for $`i=j`$. For example, for an edge $`i\xrightarrow{+}p`$ and an edge $`q\xrightarrow{-}r`$ one may use the two subproblems $`(p,q)`$ and $`(r,j)`$. Also interchange signs. The shortest derivation length here means the number of emitted letters. Compute minima by starting with zero on equal states and infinity elsewhere, retaining previous entries and minimizing over two plus the sum of the two previous subproblem lengths on each round.

A shortest derivation for a state pair never repeats a pair along a branch. Replacing the ancestor subtree by the descendant would still have the same endpoints and would remove at least two letters. Thus $`K^2`$ rounds suffice, using only integers of $`O(K^2+1)`$ bits since a binary tree of that height has at most $`2^{K^2+1}-1`$ nodes. Minimize from the initial state to any final state. This gives a positive first size or infinity, since the automaton rejects the empty word.

All this costs a computable amount depending only on the description and $`\Delta`$. Comparing against the inclusive unary bound $J$ takes total time $`O(f_\Delta(\theta)+J)`$ on a multitape machine, for example by preparing the finite minimum in unary when it exists. If exact sizes are desired, retain Boolean membership at each length through $J$ and try all splits after removing the two outer signs. This takes polynomial time per description as well.

[Finite controls](paths.py) compare the shortest derivation recurrence with direct signed walks and graph enumeration. The proof uses the word representation of the whole graph. The [degree-three translation](ports.md) permits two independent permutations of the same cells, for which this representation is unavailable.
