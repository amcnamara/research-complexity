# The cost of arbitrary one-bit answers

Keep the [one-bit sufficient lists and exact decision setting](proof.md). The conclusions below price the ancestry of the lists. A single unrestricted query can answer the decision itself if the lists are not required.

| Budget | Consequence for the interface |
|---|---|
| Arbitrary binary, $`Q=o(Ln)`$ | [Equation (2)](proof.md) still forces $`S\ge(3-o(1))N`$ ordinary gates. |
| Paid De Morgan, $`S\le(2-\delta)N`$ for fixed $`0\lt\delta\le1`$ | $`Q=\Omega_\delta(N/n^2)`$ is necessary, even with arbitrary arity and nesting. |
| Two charged constants suffice | $`O(N/n^2)`$ answers suffice, even at arity $`O(B)`$. |

The second row uses an input of an AND or OR to force the gate output. An arbitrary binary gate such as XOR need not have such an input value. The proof does not close the gap between $`Ln=\Theta(N/(n^3\log n))`$ and $`N/n^2`$ answers for the nearly $`3N`$ conclusion.

## A matching and a common restriction

Disconnect the $Q$ queries, preserving all their outputs as formal input pins. Keep all $d$ designated signals. View negations as signs on pins and outputs. Simplify binary gates with two pins from the same underlying source to signed wires or constants, maintaining all designated values for every setting of the formal pins. Each remaining binary gate has two distinct predecessors and either input can individually force its output. Let $`s'`$ be their number, at most $S$. Only the $A$ raw rows in retained blocks from (3) may be used as controls or as varying inputs. For large $n$, $`A\ge (1-\delta/8)N`$ and $`d\le\delta N/8`$.

We will get at least $`\delta N/8`$ distinct candidate rows. Each has at most $`K=\lceil8/\delta\rceil`$ requirements fixing **other** retained raw bits. Under those requirements its variation alone has no effect on any designated output, for all other inputs and all formal pins.

Match the $A$ raw sources to binary gates on which they are direct inputs, with no repetitions on either side. Use a maximum matching of size $M$, minimizing the sum of the matched gates' indices in a topological order.

**If many sources are unmatched**, say $`A-M\ge\delta N/4`$, form a multigraph with these $A$ raw vertices (matched and unmatched alike). A gate reading two such sources is an edge, a gate reading just one contributes a stub at that vertex. A connected component with a stub can match every vertex by matching the stub at its root and each other vertex to its parent edge in a spanning tree. One with a cycle can also match every vertex by matching around the cycle and outwards along a forest. This covers parallel pairs. A tree without stubs, including an isolated vertex, leaves just one vertex unmatched. Thus there are $`A-M`$ such trees. Discard at most $d$ trees containing directly designated raw vertices. In each remaining tree choose one leaf or the isolated vertex. Its only possible binary gate can be forced by fixing its neighbor's raw bit. These choices already suffice.

**Otherwise**, remove at each matched gate the incoming wire other than the matched one, solely for the following graph analysis. In the remaining undirected graph there are at least $`A-(s'-M)`$ components containing retained sources. Indeed, add vertices in topological order. A gate with at most one remaining input cannot merge two such components, and each unmatched binary gate can merge at most two into one. Drop components containing outputs. At least

```math
A+M-s'-d\ge 3\delta N/8
```

remain. Count a removed wire at the component containing its tail. There are at most $`M\le N`$ such wires, so at most $`\delta N/8`$ components have more than $K$. Choose one retained raw row $i$ per remaining component of count at most $K$.

For every removed wire **whose tail is reachable from** $i$ along remaining directed wires, require the matched raw input of its destination gate to take its forcing value. These raw inputs are distinct. None equals $i$. To see the latter, suppose the removed wire enters the gate matched to $i$. Its tail is not $i$ since repeated pins were simplified. A directed path from $i$ to the tail starts with a gate earlier than the one matched to $i$. That earlier gate must be unmatched, since any remaining raw pin at a matched gate is its own matched input. Switching $i$ to the earlier gate preserves matching size and reduces the index sum, a contradiction.

If changing $i$ alone changed a designated output, a path of differing values would go from $i$ to it. This path must use a removed wire since the component contains no output. Its first removed wire enters a gate forced by the requirements, impossible. This proves the candidate assertion in both cases. The removed wires stay present in the actual computation.

### Satisfying many requirements with a cheap background

Choose a random binary affine hash of the $n$ address bits to $b$ bits where $`2^b\ge(K+1)^2`$ and $b$ depends only on $`\delta`$. Independently label each hash value uniformly with one of $`0,1,*`$. For any single candidate and its at most $K$ distinct controls, the probability of no hash collisions is at least $`1/2`$ by pairwise independence. Conditional on this, the probability of a star on the candidate and the prescribed zero or one on each control is at least $`3^{-(K+1)}`$. Thus one labeling succeeds on at least $`\eta N`$ candidates for

```math
\eta=\delta/(16\cdot3^{K+1}).
```

Fix the background given by the labels, interpreting a star as zero. Override the omitted blocks according to the cylinder in the main proof. These overrides affect no candidate or control. None of the successful candidates is a control of any successful candidate. Consequently one may vary **all** successful rows simultaneously while, for each fixed answer vector, the listed outputs stay constant. Change successful rows one at a time with the controls fixed to see this. No realization of inconsistent formal pins is needed.

At each retained prefix the local background has an inner circuit of size $`O_\delta(n)`$, by hardwiring that prefix into the affine hash and the constant-size lookup. The [separation argument (5)](proof.md#why-every-setting-reached-on-the-cylinder-separates) also covers any pattern within $t$ flips of this local background. Implement the flips by the same sparse indicators and one XOR with the local background. Repeat this **one local word** on the line. The starting table still costs at most $`5t+O_\delta(n+g^2)\le n^2`$. The comparison and all subsequent substitutions are unchanged. Neither the hash nor the original background needs to be invariant under permutations.

At least $`\eta L/2`$ blocks have at least $`\eta B/2`$ successful rows each, by counting rows. In each such block flip an arbitrary $t$-subset of the successful rows, independently across blocks. Given the true $Q$ answers the entire list is fixed on this family. Given also $L$ selector values, separation identifies the whole input. Hence

```math
Q+L\ge\frac{\eta L}{2}\log_2\binom{\lceil\eta B/2\rceil}{t}
\ge\frac{\eta Lt}{2}\log_2\frac{\eta B}{2t}.
\qquad (12)
```

Here $`\binom{v}{t}\ge(v/t)^t`$ follows by taking the product of successive ratios. This proves $`Q\ge(\eta/32-o_\delta(1))Ln^2\log_2 n=\Omega_\delta(N/n^2)`$.

For $`S=o(N)`$ even arbitrary binary gates give $`Q\ge(1/16-o(1))Ln^2\log_2 n`$. At most $`2S+d=o(N)`$ raw rows reach any ordinary pin or designated output directly after query disconnection. All but $`o(L)`$ retained blocks have at least $`B/2`$ untouched positions. Apply the last count there with zero local background.

## Matching upper bound

Use the [projection codes](../mag-merge/decision.md#smaller-oracle-interface) at `17cd902514466798689f3623a3d6b2ea475cf952` and the [tree comparison](../mag-oracle-balanced/oracle.md#realizing-the-supported-interface) at `38e8058fb8a3192ad135abe8cbf75f8b2d384189`. Index the words in the projection of $Y$ on each block, reserving one failure index. With $`w=\lceil\log_2(|Y|+1)\rceil`$ bits, ask one arbitrary Boolean query per bit on the block. To make dependence on an increasing selector explicit, choose one raw bit in a different block, include it and XOR each index digit with it inside the query. Thus at a fixed exterior one can recover the code. The listed width $`L(w+1)`$ is $`o(N)`$. A common query language can identify the dimensions, block, selector and digit with $`O(n+\log w)`$ header pins carrying just two shared constants. This uses one query layer, $`O(N/n^2)`$ answers of arity $`O(B)`$ and $`O(Nn^2\log n)`$ pins.

If a decision output is required too, group up to $`2^{\lfloor\log_2(n^2)\rfloor}`$ children at each node. A query digit undoes any masks, propagates failure, or indexes the concatenation in the corresponding projection. At the root report membership. All accepted tables have valid codes throughout, and success at the root certifies an actual member of $Y$. There are $`O(L)`$ nodes in the tree and the child codes together use $`O(B)`$ pins at each query. This preserves the bounds on arity, answers and total pins with $`O(n/\log n)`$ queries on a path. The incoming-wire estimate behind the graph cut cannot charge these high-arity gates at binary price. The two ordinary constants pay only for headers.
