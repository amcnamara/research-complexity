# What the source list buys and where uniqueness is used

[Promise obligation](../../../../../../OBLIGATIONS.md) · [Lean count](Scope.lean) · [Finite examples](interfaces.py)

These tests concern two possible uses of prior work in the [three-to-one question at the assigned revision](https://github.com/amcnamara/research-complexity/blob/2b89cf0f1af9475c1a7ffc09e79913031baa5163/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-to-one/exchange.md). They isolate assumptions. They give no verdict on the exchange proof.

## Marking the initial subset

Goldberg and Hollender, [v3, §8.1, Definition 9 and Theorem 14, pp. 29–31](https://arxiv.org/pdf/1902.07657v3#page=29), take circuits and a **list** of $`\ell`$ known sources. For each listed $`s_i`$ the syntax is $`P(s_i)=s_i\ne S(s_i)`$. A forward failure $`P(S(v))\ne v`$ is eligible anywhere, a backward failure $`S(P(v))\ne v`$ only outside the list. Thus a false listed source already gives an answer, detectable in $`O(\ell)`$ evaluations. The proof relabels the distinct names to the first $`\ell`$ vertices and normalizes proposals with a one-way solution guarantee. That guarantee allows changes in the number of solutions. Consider the already reciprocal instances with missing proposals set to self.

Their constructed graph has as sources **all** subsets of $`\ell`$ distinct sources, and as sinks all subsets of $`\ell`$ distinct sinks. The proof gives vertex length at most $`\ell k+\ell^2`$ for $k$-bit old vertices, with construction polynomial in the two circuit sizes plus $`\ell k`$. The supplied subset marks one source, which can be put at zero. Use canonical encodings and loop unused strings.

In a graph with three endpoints besides the strict zero source, summing indegrees and outdegrees gives two sources and two sinks in total. Write them as $`\{0,u\}`$ and $`\{t,w\}`$. With **both** source names provided, the construction at $`\ell=2`$ has exactly one source and one sink. This is a specialization of their graph properties. Decoding either sink in the final pair recovers an eligible old vertex and hence its common bit. No first-bit convention on the subset's own encoding follows. If the bit is already known from $u$, even the graph construction is unnecessary to report that bit.

Knowing only the **number** of sources leaves $`\{0,u\}`$ unmarked. The graph rules for arbitrary subsets may still be evaluated. The missing step is to specify which subset to put at zero. At $`\ell=1`$ the graph retains both sources. Repeating zero violates distinctness. Two disjoint copies with the two known zeros give four sources, hence six source pairs. Given both sinks one could reverse the graph. One known source and one known sink cancel the imbalance used in the remark after Theorem 14. The [further reduction in §8.3, Definition 12 and Theorem 16](https://arxiv.org/pdf/1902.07657v3#page=34) also starts with known sources, updates a list and asks for multiple solutions.

### A cost even when one sink is public

Choose $`m\ge3`$ and $`k\ge4`$ with $`2^k\ge4m+2`$. Put $t$ and disjoint pairs $`(u_i,v_i)`$ for $`1\le i\le m`$ in the red half. On switch vector $x$ use the edges

```math
0\to t,\qquad u_i\to v_i\quad\text{if }x_i=1 .
```

Set missing proposals to self everywhere. Each unit vector $`e_i`$ gives exactly three red answers and a different second source $`u_i`$. The all-zero vector gives a one-answer graph, obtainable by opening the transposition of zero and $t$ with all other points fixed. On this family the bit and a correct decoded sink are constant.

Printing the explicit pair $`\{0,u_i\}`$ without advice still requires at least $`m-1`$ distinct whole-vertex probes in the deterministic worst case on unit vectors. Each query involves at most one switch. On the all-negative transcript every untested switch still gives the same transcript when made the sole positive. The final guess covers at most one of these. The prefix through the first $`m-1`$ different switches tested is realized on a promised input by placing the positive on the remaining switch. A promise-bounded tree may be capped outside the promise without changing any promised computation. Thus even when only promised runs are charged the bound applies.

This lower bound applies only to explicit identification. A different construction can avoid the list. For example, the [paired-cut hypothesis at the same revision](https://github.com/amcnamara/research-complexity/blob/2b89cf0f1af9475c1a7ffc09e79913031baa5163/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-to-one/cut.md) asks instead for a computable region containing zero but omitting an endpoint, with both directions of a matching of the actual crossing arrows. Here the region $`\{0,t\}`$ has no crossings.

## An honest history can leave the promise

The [first-read argument at the assigned revision](https://github.com/amcnamara/research-complexity/blob/4d1c3607bf86bf5f8f434a0b12447af2f5a9acb2/branches/first-read-colors-for-adaptive-verifier-witnesses.md) groups accepting paths by a color absent from previously read addresses on the path. It replays each group on a common table obtained by overwriting the truth with reference bits on addresses first read in that color. Its multiplicity bound must apply there. Here even references, truth and all earlier observations consistent with the promise do not ensure this.

Use the same switch cube as binary input. A switch can be read from a fixed bit of the corresponding successor row distinguishing $`u_i`$ from $`v_i`$. Define a target with a strict zero source and distinct red vertices $`a,b,z,r_a,r_b`$, plus $`r\ge0`$ fresh red pairs. Choose enough label bits. The arrows are as follows, with self defaults.

* If $`x_1=1`$ use $`0\to r_a\to a`$.
* Otherwise if $`x_2=1`$ use $`0\to r_b\to b`$.
* Otherwise use $`0\to z`$.
* When both bits are one also put $`r_b\to b`$ and a directed edge on each fresh pair.

On **every unit vector** exactly one target vertex answers, always red. It can decode to $t$. On the zero vector the target also has an answer. At $a$ the successor is self. Its predecessor is $`r_a`$ precisely when $`x_1=1`$ and self otherwise. The outgoing value at $`r_a`$ also depends only on $`x_1`$. Thus checking both compositions at $a$ can read just $`x_1`$. The same holds at $b$ with $`x_2`$, since the check never asks for the predecessor of $`r_b`$. Syntax is guaranteed throughout.

Take truth $`e_3`$, then reference $`e_1`$ for name $a$, then $`e_2`$ for name $b$. Both comparisons disagree on fresh bits. The second reference agrees with the observed true first bit. Both paths can take first-read color zero, as each has no old address. The common table has its first **three** switches on. Its input graph has seven other endpoints, and the target has $`3+2r`$ answering vertices, including both paid names. No promised table realizes the two positive switches together.

This is a counterexample to substituting a promise-only multiplicity bound into that counting step, even with genuine endpoint tests and coverage on the one-answer example. It uses a restricted family with fixed output bit. It neither models all three-answer inputs nor rules out a different proof. The table being repaired is the switch vector. Equivalently the two paths may read the entire two rows of their respective pairs so that repairing those rows preserves reciprocity.

## Scope of the checks

[Scope.lean](Scope.lean) proves replay at any untested index and the count of distinct tested candidates plus one for an arbitrary finite deterministic switch tree. The row interpretation and the promised prefix argument above are by hand. Lean 4.19.0 reports `propext` for `replay` and `propext`, `Classical.choice` and `Quot.sound` for `list_cost`.

[interfaces.py](interfaces.py) enumerates every setting for $`m=3,5`$ with $`r=0,4`$, checking the strict source, answer counts, switch dependencies and two paid names on the repaired input. The resulting multiplicities are $3$ and $11$. It also tests the literal weak-source disjunction on a two-vertex input. These are examples and an auxiliary lemma, with no independent replication of the linked ticket.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unique-attribution
python3 -B "$d/interfaces.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Scope.lean")
```
