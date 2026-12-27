# Extracting ordered tests from an adaptive menu

**Finite lemma for the gadget obligation.** Let a joint player have a tuple of independent inputs, one per block. A separate player has the block index $i$ and a private input for that block. For each joint input there are at most $`b\ge1`$ witnesses. For each block some witness serves **all** its separate inputs. The successful index may depend on the tuple and the requested block. Fix all the maps. Only joint inputs are counted below.

## Fixed and adaptive partitions

If a fixed set of $s$ blocks can always be served by a single entry, even with the entry chosen as a function of the tuple, fix the omitted inputs and select one successful entry on each tuple. This is precisely the [one-witness rule](https://github.com/amcnamara/research-complexity/blob/33e9dac33a3c8a444db4a7df096662c8421acf18/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-shared-binary/witness.md). In particular a predetermined partition into at most $b$ groups gives a full product on a largest group. For an adaptive partition a witness valid for a fixed group on a large fraction of inputs need not be valid on a large product.

Here is a two-entry example at the level of serving sets. On $d$ independent bits use a fixed nontrivial bipartition when the total parity is even. On odd parity move one index from a side of size at least two to the other side. The original group containing the moved index is served together exactly on even parity. Every full subcube there has dimension zero, although the density is $1/2$. This demonstrates a problem with extracting products from the service rule alone. No graph is assumed in the example.

Start with any $d$ retained indices, fixing all others. Restrict the joint inputs at the retained indices by any separate parameterizations with finite nonempty parameter sets $`Y_j`$. These can have repetitions. Put $`s=\lceil d/b\rceil`$. Each tuple has a set of $s$ indices served by a single entry. Select one such set. Some set $I$ occurs on at least a fraction $`1/\binom ds`$ of all parameter tuples. Project those tuples onto $I$. The resulting set $`C\subseteq\prod_{i\in I}Y_i`$ has density at least $`1/\binom ds`$ since the number of possible extensions is at most the product of the omitted sizes. For each element of $C$ fix one extension and successful witness. These are private choices of the joint player. No separate input is used. It is unnecessary to fix the slot number, or to pay for all $`b^d`$ assignments.

Number $I$ from $1$ to $s$ in any fixed order. There is a base $`a\in C`$ such that, writing

```math
A_i=\{y_i:y\in C,\ y_j=a_j\text{ for }j\gt i\},\qquad
\delta_i=\log_2(|Y_i|/|A_i|),
```

we have

```math
\prod_i |A_i|\ge |C|,\qquad
\sum_i \delta_i\le\log_2\binom ds\le s\log_2(\mathrm e b). \qquad (1)
```

Choose $`a_s`$ to maximize the remaining fiber size and then do the same at $`s-1,\ldots,1`$. At step $i$ the current set has size at most $`|A_i|`$ times the size of the fiber retained. The last fiber has size one. This proves the product inequality. For the last bound use $`\binom ds\le(\mathrm e d/s)^s`$. [Fibers.lean](Fibers.lean) checks the maximum-fiber and product inequalities and the exact options at every coordinate for a common finite alphabet, as used here. The induction keeps an arbitrary set of coordinates fixed outside the varying indices.

For each $i$ and each $`y\in A_i`$ fix a tuple in $C$ realizing this option. For $`y=a_i`$ use the base itself. Later blocks are idle. **Earlier blocks may change arbitrarily.** Each such tuple has a single chosen witness valid for all blocks in $I$, so in particular there is no hidden dependence on a private opposite input. The sets $`A_i`$ need not form a box in $C$.

## Why the earlier changes are free

Use the [private-space splitting lemma](https://github.com/amcnamara/research-complexity/blob/33e9dac33a3c8a444db4a7df096662c8421acf18/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-shared-binary/split.md) in exactly the order above. Recall its inputs. Work over the binary field with $`P=\bigoplus_i P_i`$, an error space $R$, vectors $`p_h\in P`$ at host edges, a scalar edge vector $q(i,y)$ for each test and a target $`f_{iw}(y)\in P_i`$ for each test and vertex. Write $`L_w(q)=\sum_{h\ni w}p_h q_h`$. The following weaker hypothesis suffices for the **same** conclusion.

```math
L_w(q(i,y))-f_{iw}(y)\in R+\bigoplus_{j\lt i}P_j .
\qquad (2)
```

In the proof, at the start of block $i$ the erased space $`T_i`$ contains the whole right side of (2). The two uses of the original error hypothesis are as follows.

1. In [the addition step](https://github.com/amcnamara/research-complexity/blob/33e9dac33a3c8a444db4a7df096662c8421acf18/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-shared-binary/split.md#maintaining-a-marked-space), once $`P_i`$ is deleted all tests of this block conserve because their star sums lie in $`T_i+P_i`$. Subsequent repairs preserve conservation.
2. In [recovery](https://github.com/amcnamara/research-complexity/blob/33e9dac33a3c8a444db4a7df096662c8421acf18/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-shared-binary/split.md#recovering-all-original-tests), $`\pi`$ vanishes on $`T_i`$, so $`\pi f_{iw}(y)=\pi L_w(q(i,y))`$ for all tests before this deletion. The old conservation law and the agreement on surviving generators are unchanged.

The dimension accounting uses the initial space $R$ only. To see why it does not incur the sum of all the larger right sides, deletion at block $i$ increases dimension by $`\dim P_i-\dim(P_i\cap T_i)`$. Adding these increases to $`\dim R`$ and the costs of the repairs gives exactly $`\dim P`$. Thus $`\sum_i\dim(P_i\cap T_i)`$ equals $`\dim R`$ plus the total repair cost. As in the [marked-space proof](https://github.com/amcnamara/research-complexity/blob/33e9dac33a3c8a444db4a7df096662c8421acf18/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-shared-binary/split.md#accounting-per-operation), the latter is at most $B(H)$ and at most $2B(H)$ scalar directions have to be disclosed. Here $B(H)$ is the largest number of edges marked independently in both factors of a rank-one tensor assignment conserving at every vertex. The earlier [linear restoration](https://github.com/amcnamara/research-complexity/blob/33e9dac33a3c8a444db4a7df096662c8421acf18/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-shared-binary/Recover.lean) takes equality after applying $`\pi`$ as its error hypothesis, just as needed for (2).

## The resulting communication bound

Suppose the witnesses are rows or columns of a binary host $H$ of maximum degree $`\Delta`$ with one odd-total charge. Each addressed entry is $u+pq$ where the selector and the slope are private to opposite parties and the offset is on the column side. Either player may hold the selector. In block $j$ let $x$ be the separate player's input with a fixed base $`x^0`$, and use a host image depending on $j,x$ alone. Further restrictions of these private inputs may be made once the base $a$ is chosen.

Let $`d_{jiw}(x,y)`$ be the host defect at $w$ on the block $j$ comparison against the chosen witness for option $y$ at $i$. Each defect vector has odd total. Assume the following.

* At $j=i$ defects can occur at only $`K_i`$ public terminal vertices. A true answer for the active problem can be found from such a defect in $`c_i`$ bits.
* At $`j\gt i`$ every defect lies in a fixed nonempty set $`F_j`$, including for the base witness. Its position within that set may vary with both inputs.
* There is no condition at $`j\lt i`$ beyond having the separate and joint maps just specified.

Form mixed differences in $`x,x^0`$ and $`y,a_i`$ of each defect bit. Let $`p_h`$ be the direct sum over $j$ of the changes in the separate selector or slope on edge $h$, as functions of $x$ vanishing at $`x^0`$. The change in the opposite factor is $`q_h(i,y)`$, independent of $j$. The mixed difference in summand $j$ is the $j$ component of $`L_w(q(i,y))`$, since the offsets and charges cancel. Take the active component as $`f_{iw}(y)`$. In each later summand these functions vanish off $`F_j`$ and sum to zero over all vertices by endpoint cancellation. They are spanned by the separate changes incident to $`F_j`$ except for one omitted vertex. The direct sum of those spans over all $j$ gives a single $R$ of dimension at most $`\Delta\sum_j(|F_j|-1)`$. The other errors are in earlier summands. This proves (2).

By the [two-message reconstruction](https://github.com/amcnamara/research-complexity/blob/33e9dac33a3c8a444db4a7df096662c8421acf18/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-shared-binary/witness.md#constructing-a-transcript) there are pairwise edge-disjoint $`U_i\subseteq E(H)`$ and nonnegative charges $`h_i`$ with

```math
\begin{aligned}
\sum_i h_i &\le 3 B(H)+\Delta\sum_i (|F_i|-1),\\[0pt]
D_i &\le h_i+j(U_i)+(2\Delta+3+\lceil\log_2(\Delta+1)\rceil)
             \lceil\log_2 K_i\rceil+c_i .
\end{aligned} \qquad (3)
```

Here $`D_i`$ is deterministic communication depth on the active option set against all retained separate inputs and $`j(U_i)`$ is the largest number of edges off a spanning tree in any component of $`U_i`$, including isolated vertices with zero cost. In brief, after the $`h_i`$ bits the original defect vector is a sum of two private vertex terms and edge products on $`U_i`$. The private terms include the other three corners used to form the mixed difference. Exchange two parities per split to find an odd component. Send one factor per non-tree edge of that component and absorb the products into the vertex terms. Split the remaining tree at a centroid of its terminals. One party sends its incident factors and its parity for every resulting part. The other replies with the index of an odd part. At most $`\lceil\log_2 K_i\rceil`$ splits suffice. This gives an actual **tree** protocol. No circuit is assumed to know a successful slot for an arbitrary query.

The argument uses a common witness only on the chosen tuples with their later coordinates fixed. It would break if the successful slot could depend on the separate private input $x$.
