# How much sharing a successful circuit would need

Use the [partition bound](kernel.md) at $`K=\lfloor\delta N\rfloor`$ and uniform masks of size $`h=\lfloor\eta N\rfloor`$, with $`0\lt\delta,\eta\lt1`$ fixed. Count all physical vertices in $s$, including inputs and constants. Allow arbitrary binary monotone circuits, with reuse and depth unrestricted. Assume $R$ accepts every singleton from $E$. Write $`\epsilon=\pi[R=1]`$. An upper bound on acceptance with masks chosen after seeing the word is an upper bound on $`\epsilon`$.

Suppose $`\epsilon\le2^{-cN}`$ for fixed $`c\gt0`$. For polynomial $s$, except for $`\nu`$-mass $`2^{-\Omega(N)}`$, **every** accepting proof of a singleton has all these properties.

* Some path has $`\Omega(N/\log N)`$ changes of gate type.
* Its tree unfolding has $`2^{\Omega(N/\log N)}`$ leaves.
* Its undirected graph has treewidth $`\Omega(N/\log^2 N)`$.
* Cutting the proof into pieces using at most $`\rho N`$ distinct input positions each requires $`\Omega(N/\log N)`$ distinct piece outputs for sufficiently small fixed $`\rho\gt0`$. Each piece may assume **any number** of earlier outputs and use them arbitrarily often.

The same conclusions hold for every rejecting proof outside a set of rejected partial words of $`\pi`$-mass $`2^{-\Omega(N)}`$. The **whole circuit** has treewidth $`\Omega(N/\log N)`$ as well as depth $`\Omega(N)`$. Constants can depend on the fixed parameters and the polynomial size bound. These are necessary conditions. They leave open circuits with many intersecting uses of shared gates.

## The common test

In an accepting proof trace both inputs of every AND and one true input of every OR, ending at true inputs and ones. A gate can be shared. A rejecting proof has the dual choices. One may also copy occurrences of gates, measuring the indicated proof parameter on the resulting graph of occurrences. In a communication protocol use a gate's physical name for its value even if copied. For bounds using the number of proof vertices use the actual number after copying.

In each test Alice can select her proof from her word alone, even if the proofs for different words have unrelated shapes. Fix one by any deterministic rule. Bob has a rejected word and knows the circuit. They must find a true rail of Alice that is false for Bob. If the protocol on that set of rows costs at most $C$ bits, it partitions the product into at most $`2^C`$ rectangles. By (2) of the partition bound the mass of that row set is at most

```math
\left(\sqrt\epsilon+2^{C/2}\Delta\right)^2,
\qquad
\Delta^2\le\tfrac12\exp(-(d+1)h/N),\quad d=\lfloor K/2\rfloor.
\qquad (6)
```

For a class of easy rejecting proofs, exchange the roles in the protocols and reverse the truth values. The partition is on all $E$ times that class, so the bound on its mass is $`2^C\Delta^2`$. This reversal still certifies the original directional rail. Taking $C$ a sufficiently small constant times $N$ gives the asserted exponential exceptions, also for the union of the finitely many tests. Logs below are in bits.

## Four ways to find a rail

**Changes of type.** Maintain a gate true according to the proof and false for Bob. At OR, Alice follows her choices to the first non-OR, sending just its name. Each traversed child is false for Bob. At AND, Bob descends through false children to the first non-AND, sending its name. Alice's proof includes every such path, and she can select an occurrence of the named gate along one of them. The remaining allowance on changes holds for every such continuation. With at most $a$ changes per proof path the cost is $`O((a+1)\log(2s))`$.

**Leaves.** In the unfolded proof allow holes at gates known true for Bob. Maintain a subtree whose root is false for Bob. Some ordinary leaf must be false for Bob, by induction from the proof rules. Give ordinary leaves weight one and holes weight zero. For total weight $`m\ge2`$ choose a subtree of weight between $m/3$ and $2m/3$. Descend while a child has weight above $2m/3$, then take a heaviest child. Alice sends the chosen gate name and Bob replies with its value. If false, continue in that subtree. If true, replace it by a hole and keep the old root. With one ordinary leaf left Alice sends its name. From $M$ initial leaves the cost is $`O(\log(2M)\log(2s))`$. Alice maintains all occurrences privately.

**Pieces.** A piece proves its output by the same proof rules, with arbitrary stops at previously proved gates and at most $w$ distinct ordinary input positions. Pieces can be shared or chosen separately for different uses. Suppose there are at most $q$ distinct outputs including the final gate. Alice sends just the **set** of outputs. Sort by the public circuit order with children first. For each output there is a piece using only strictly earlier outputs as stops, since a proper descendant is earlier. If a piece simply repeats a stop at its own root, take the first proof of that gate. Bob sends the index of the first false output. Its stops are true for him. Alice sends the set of distinct ordinary rails in its proof, of which at least one must be false for Bob. Bob names such a member. On singleton inputs Alice has at most one rail per position. Hence the cost is at most

```math
\left\lceil\log_2\sum_{j=0}^{q}\binom sj\right\rceil
+\left\lceil\log_2(q+1)\right\rceil
+\left\lceil\log_2\sum_{j=0}^{w}2^j\binom Nj\right\rceil
+\left\lceil\log_2(2N+1)\right\rceil .
\qquad (7)
```

On a rejecting partial word at most one rail per position is false, so (7) also works in reverse. For $`w\le\rho N`$, $`\rho\lt1/2`$, the third term is at most $`N(H_2(\rho)+\rho)+1`$ by the binomial entropy bound. Choose $`\rho`$ small enough in (6). Thus even if $s=O(N)$ we need $`\Omega(N)`$ distinct outputs by (7). For polynomial $s$ we get the stated $`\Omega(N/\log N)`$.

**Separators of one proof.** Suppose the proof has $m$ vertices and treewidth $b$. At every step maintain a subproof with root false for Bob and holes true for Bob. Discard holes for counting vertices. The remaining undirected graph has a separator of at most $b+1$ vertices leaving components of at most half the current size. Indeed assign each vertex to one containing bag in a width $b$ tree decomposition. Remove a weighted centroid bag. Every surviving connected component has its bags on one side by connectedness of each vertex's bags and coverage of edges. The same bound holds after deletions by restricting the bags.

Alice sends the separator gate names and Bob returns their values. If all are true, turn them into holes and keep the root component. Otherwise take an earliest false separator vertex in circuit order. If an input, report it. Otherwise its proof children in the separator are true for Bob. By querying at most two children by name Alice finds a false one outside the separator. Continue there, keeping only descendants up to the old holes and the separator. Every separator vertex encountered below that child is earlier than the chosen false separator vertex and hence true for Bob. All retained ordinary vertices belong to one remaining component. Control bits and the final input name can be included for total cost

```math
O((b+1)\log(2s)\log(2m)).
```

For a physical proof $`m\le s`$. For any larger copied proof the bound still applies with its own $m$. In particular the treewidth assertion uses proofs of polynomial vertex count.

## Public separators and pebbling

With a decomposition of the **entire circuit** fixed publicly, the component, current output and separators can all be public. Maintain a directional discrepancy at the output, with no such discrepancy at any removed gate reached below it. Exchange the two bit vectors on the separator. If no discrepancy occurs there, keep the output component. Otherwise take an earliest discrepancy there and follow one edge of discrepancy using the usual OR or AND choice bit. A child so chosen is outside the separator and all separator vertices below it lack a discrepancy. Restrict to descendants in its component as before. This costs $`O((b+1)\log(2s))`$ for whole-circuit treewidth $b$, giving the stronger necessary bound above. Only constant average rejection is needed here since all rows are used.

There is also a time and space test. For a proof allow starting from an empty set, adding a vertex when all its proof children are present, and deleting vertices, including recomputation. End with the root present. If at most $b$ vertices are present over $p$ moves, search for a first failure by bisection. The left configuration is all true for Bob, the right contains a false gate. Alice sends the middle set of physical names, Bob reports whether it contains a false gate, and they retain a half satisfying the same invariant. At adjacent configurations a false gate newly added must be an input. Alice reports it. Padding by idle moves is harmless. This costs

```math
O\left(\log(2s)+\log(2p)
\left(1+\log_2\sum_{j=0}^{\min(b,s)}\binom sj\right)\right).
```

For a public black pebbling of the entire circuit use instead the test that some pebbled gate has a directional discrepancy. Both players know the schedule. Exchanging just the value vectors suffices, at cost $`O((b+1)\log(2p))`$. Non-input additions cannot introduce a first discrepancy by monotonicity. These tests count simultaneously retained values even with unrestricted reuse.

## Consequence for the earlier graph question

[The mask reduction](https://github.com/amcnamara/research-complexity/blob/e641e4d04916179b8d32497e0cf31eded25a1612/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-linear/masks.md) builds exactly such a binary circuit from the easy graph, with at most $`2N+2+(2k+1)s_0`$ vertices for arity $k$ and physical graph size $`s_0`$. A polynomial versus exponential gap forces exponentially small adaptive acceptance for a sufficiently small constant erasure fraction. All the necessary conditions here therefore apply to that circuit. A bounded-arity easy **tree** gives a formula with a constant number of leaves per sink up to a constant factor, so must itself be exponential for such a gap. This last assertion uses (5) and the fixed-mask return bound directly if the tree is superpolynomial. For any sufficiently small fixed erasure fraction, either the leaf count is exponential or a mask has acceptance at least one half, forcing exponential size by the return bound.

[The earlier piece bound](https://github.com/amcnamara/research-complexity/blob/e641e4d04916179b8d32497e0cf31eded25a1612/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-linear/pieces.md) charged each stop in counting possible events and paid separately for approaching each event. It gave $`\Omega(N^{3/4})`$ pieces for constantly many stops and width of order $`\sqrt N/\log N`$, and a polynomial lower bound on the unfolded leaf count. Here (7) names all outputs once and tests only one failed piece. The previous small-depth test required global simplification to few alternations for bounded independence to fool the circuit. The present tests can hold for a different proof on each input, including unbounded fan-out and circuits of arbitrarily many alternating levels. No hypothesis on a gate's Fourier support is used.
