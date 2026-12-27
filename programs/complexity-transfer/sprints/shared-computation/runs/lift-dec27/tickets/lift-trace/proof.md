# Identical projection counts, different optimal graph sizes

**TRACE · candidate · exact, worst case.** For a fixed contradiction on three variables and every integer $`t\ge1`$, take $m=3t$ addresses per variable. Two Alice domains have the same size, the same projection counts on **every** set of variables, and even identical multisets on **every proper** projection. Bob has all three tables. The optimal DAG sizes differ by $t$ physical nodes.

| Cost, including sinks | Odd domain | Even domain |
|---|---:|---:|
| Minimum of the opening expression over resolution refutations | $`72t-1`$ | $`72t-1`$ |
| Minimum number of sinks | $`32t`$ | $`32t`$ |
| Minimum size of any binary rectangle DAG | $`64t-1`$ | $`65t-1`$ |

The same refutation attains both opening minima. The last row permits arbitrary redesign and sharing, even between different copies. Its lower bound uses a restriction that removes at least one previously uncharged vertex per copy.

## Model and a general terminal bound

Use the [opening model](https://github.com/amcnamara/research-complexity/blob/e6cdacf44cc920e48bc3516375ea41f61ba6613d/programs/complexity-transfer/BASELINE.md). Alice has $a\in A\subseteq [m]^n$ with $A$ nonempty. Use zero-based addresses. Bob has arbitrary bits $`b_i[j]`$ for each variable $i$ and address $j$. Return any input clause falsified on $`z_i=b_i[a_i]`$. All inputs are available from the start. The root contains every pair, each internal rectangle is covered by two child rectangles, and each sink has a fixed legal answer on its entire rectangle. Children can overlap and extend outside the parent. Count vertices once, with no randomness or error. The input lengths in the displayed comparison are $`3\lceil\log_2(3t)\rceil`$ and $`9t`$ bits in the direct encoding. No distribution is assumed.

Write $`p(U)=|\pi_U A|`$ and $`S=\sum_C p(V_C)`$, summing over input clauses with scopes $`V_C`$. Suppose each clause $C$ has a private word, an assignment falsifying only $C$. This holds for a minimally unsatisfiable formula. A **key** is a pair of a clause and an attained address pattern on its scope.

For every key take a representative row and a Bob table giving the private word on that row. Flip each selected bit at **all other addresses** of its variable. Follow covers from the root to a sink containing this pair. Its label must be $C$. Every Alice row in that sink must agree on the pattern, since crossing it with this Bob table must still falsify $C$. Thus the $S$ selected sinks are distinct. Call these the designated sinks. In particular, on inputs with a unique answer, if only designated sinks are available then the pair has just one possible sink, the one for its key. This argument allows other sinks to mix patterns freely.

Discard vertices unreachable in the graph. Let $T$ count sinks and let $E$ be the sum of indegree minus one over nonroot vertices. Count two outgoing edges per internal vertex, repeating an edge if needed. For $N$ vertices,
```math
2(N-T)=N-1+E,\qquad N=2S-1+2(T-S)+E. \qquad (1)
```
In particular every graph costs at least $`2S-1`$. The same witnesses force $S$ rectangles in a flat answer cover. One rectangle per key suffices for that cover by fixing the addresses and the corresponding falsifying bits. Routing this cover is an additional requirement.

## Control with different joint projections

A useful equality case is the formula whose clauses are exactly the falsifying paths of a full binary query tree, with no variable queried twice on a path. A leaf clause uses all and only the queries on its path, with the path bits as its falsifying values. The paths partition the decoded cube. At each query split Alice's remaining rows by the queried address using a binary tree, then split Bob on the selected bit. Each attained leaf pattern occurs once, as the path fixes the queried variables and their bits. Both bit choices are possible by freshness and full tables. This is a full binary tree with $S$ leaves, hence optimal for every $A$.

For the [shared-premise control](https://github.com/amcnamara/research-complexity/blob/e6cdacf44cc920e48bc3516375ea41f61ba6613d/programs/complexity-transfer/control.py), query $y$ first, then $x$ if zero and $z$ if one. Here and below write $`p_{xy}=p(\{x,y\})`$ and likewise for other scopes. The unrestricted optimum is $`4(p_{xy}+p_{yz})-1`$. The supplied proof first derives $y$, uses it twice and ends on $z$. Its opening expression is $`4p_{xy}+6p_{yz}-p_y-1`$. The excess is $`2p_{yz}-p_y`$.

For example, use $`(i,i,j)`$ versus $`(i,j,i)`$ with $i,j$ independently ranging over all $m$ addresses. Both correlated sets have size $`m^2`$ and identical single-coordinate multisets. The first has $`(p_{xy},p_{yz})=(m,m^2)`$, the second $`(m^2,m^2)`$. The latter gives the same two costs as the full product. The optima are $`4m+4m^2-1`$ and $`8m^2-1`$. On the diagonal they fall to $`8m-1`$. We next hold all projection counts fixed.

## The five clauses and the same supplied proof

Use the classical three-bit partition from [Filmus et al., Theorem 20, p. 12](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v30i3p29/pdf/#page=12). In variable order $x,y,z$, name clauses by their falsifying patterns, with a star for an absent variable.

| Pattern | Clause |
|---|---|
| `000` | $`x\lor y\lor z`$ |
| `*01` | $`y\lor\neg z`$ |
| `1*0` | $`\neg x\lor z`$ |
| `01*` | $`x\lor\neg y`$ |
| `111` | $`\neg x\lor\neg y\lor\neg z`$ |

The three two-literal patterns are pairwise incompatible. Each covers two words, and the two constant words complete the partition. Every word has one legal answer.

In one block take the four odd or the four even binary triples, respectively, and adjoin `200`, `020`, `112` to each. For $`j=0,\ldots,t-1`$, add $`3j`$ to **each** coordinate of every triple. Take the union over blocks. Alice chooses a single row. Bob supplies all tables simultaneously. For each proper projection, summing over any unobserved binary coordinate makes the two parity multisets equal. The three added rows are identical in both domains. Each singleton sees three values per block. Each pair sees four binary patterns and two additional patterns. The counts are therefore
```math
p(\varnothing)=1,\qquad p_i=3t,\qquad p_{ij}=6t\ (i\ne j),\qquad p_{xyz}=7t,\qquad S=32t.
```

Resolve `000` with `*01` on $z$ to get $`x\lor y`$, then with `01*` on $y$ to get $x$. Resolve `*01` with `111` on $y$ to get $`\neg x\lor\neg z`$, then with `1*0` on $z$ to get $`\neg x`$. Finish on $x$. This uses `*01` twice. Charge its entries once.

In the opening expression a derived node with scope $U$ and fresh pivot $i$ costs $`2p(U\cup\{i\})-p(U)`$. The two binary resolvents cost $`8t`$ each, the two units $`9t`$ each, and the empty clause $`6t-1`$. With the axioms this is $`72t-1`$. The expression is minimal under exactly the opening rules of binary resolution, no weakening or tautologies and neither pivot sign in the conclusion. All axioms are needed by privacy and soundness. Each ternary axiom must first feed a binary resolvent, since two nonpivot literals remain and there are only three variables. The two ternary axioms cannot feed the same resolution because opposite nonpivot signs would remain. The final resolution requires two opposite units, both derived. This forces all the listed charges, with any additional nodes costing positively. This minimizes the **expression**. A protocol that bypasses prescribed entries has different accounting.

## Redesign by lines of addresses

A line is a set of rows agreeing outside one coordinate. Once Alice identifies such a group, Bob alone can test the unique clause omitting that coordinate. If it is violated, use one common sink. Otherwise Alice specifies the row and Bob classifies the answer. For a singleton Bob simply classifies. Implement all finite choices by binary splits. Each line contributes exactly one leaf per local key, since every other clause includes the varying coordinate. Full tables allow every answer on each row.

Use these groups within each block before adding its offset.

| Domain | Lines | Singletons |
|---|---|---|
| Odd | `100 200`, `010 020`, `111 112` | `001` |
| Even | `000 200`, `110 112` | `020`, `011`, `101` |

No key is shared across blocks. Equal keys on distinct rows require agreement outside one coordinate. In the odd grouping every such pair is within one group. Thus a tree suffices with $S$ leaves. In the even grouping only `000` and `020` share a key across groups per block, for `1*0`. The tree has $`S+t`$ leaves. Identify each of these $t$ pairs of duplicate leaves using the full valid rectangle for its key. Enlarging the child keeps both incoming covers valid. The result costs $`2(S+t)-1-t=65t-1`$, with $S$ physical sinks.

## Why each independent corner costs one more node

Here is the lower bound against any redesign. In each even block use only the three rows `000`, `200` and `020`, a corner in two coordinate directions. Bob can simultaneously choose one of three local columns per block. In the following table write $`X_r,Y_r,Z_r`$ for Bob's three tables at local address $r$ and set unused bits to zero.

| Local column | $`X_0`$ | $`X_2`$ | $`Y_0`$ | $`Y_2`$ | $`Z_0`$ |
|---|---:|---:|---:|---:|---:|
| Left | 0 | 0 | 0 | 1 | 1 |
| Middle | 0 | 0 | 1 | 1 | 0 |
| Right | 1 | 0 | 1 | 1 | 0 |

Name the resulting keys by letters. $A$ here denotes the key for `*01`, $C$ the key for `1*0`, and $B,D,E$ three **different** keys for `01*` on the respective rows.

| Row | Left | Middle | Right |
|---|---|---|---|
| `000` | $A$ | $B$ | $C$ |
| `200` | $A$ | $D$ | $D$ |
| `020` | $E$ | $E$ | $C$ |

Each row takes at least two different **clause labels**. Matching keys link all rows via $A,C$ and all columns via $D,E$.

**Local obstruction.** This matrix cannot be routed in a binary tree with one sink per key, even allowing overlapping covers. To see this, any two rectangles covering a product permit a split by one side alone, possibly trivial. Intersect with the product. If the row projections are both full, route by columns. Otherwise some row is missed by one child, so the other contains all columns. If this other child does not cover everything, the first must also contain all columns, permitting a row split. Skip trivial choices. At the first nontrivial split a repeated key is cut whichever side splits, forcing two leaves for that key. Equivalently, the same obstruction holds below any vertex where these pairs have unique designated sinks and no strictly later merge can lie on their paths.

**Counting across blocks.** Mark every sink outside the $S$ designated ones and every vertex of indegree at least two, called a merge. There are at most $`T-S+E`$ marked vertices. Their rectangles may involve any number of blocks. We show that $t$ distinct marks are necessary.

Maintain a nonempty set of remaining blocks until they have all been removed. Keep their three rows each, let their local Bob symbols vary independently, and fix one symbol in each removed block. Call a vertex active when its rectangle meets this product of remaining Alice rows and allowed global columns. Activity only decreases. Use the original graph, degrees and rectangles throughout.

1. If an extra sink is active, pick a block with a row it contains on this domain. Its Bob side misses some local symbol in that block. Otherwise rectangularity and the change of clause label along this row contradict validity.
2. If no extra sink is active, every retained pair has a unique possible sink, designated by its key. Choose the **last active merge** in a topological order from root to sinks, or the root if there is none. Call the chosen vertex $v$. Pick a touched block and one of its rows in $v$. Suppose the active Bob projection of $v$ contains all three local symbols there. Choose one allowed global column in $v$ for each symbol.
3. Every feasible path from $v$ following a retained pair encounters only active vertices. Each vertex strictly after $v$ on this path has indegree one. Thus every root path to the resulting sink passes through $v$, by tracing the unique incoming edges back to $v$. This holds also for a path of length zero. For a second row sharing the same key at the chosen column, a feasible root path must end at that same sink. Hence $v$ contains this second row as well. Rectangularity allows it to use all three chosen columns. Iterating along $A,C$ puts the whole matrix in $v$.
4. This is impossible by the local obstruction. The paths from $v$ cannot reconverge after a split because any such meeting would be a later active merge. Thus $v$ misses a local symbol in the touched block. In particular it cannot be the fallback root, which sees the whole product. There must be a marked vertex with a missing symbol.

In either case, fix the missed symbol and remove that block's rows. The chosen mark becomes inactive even on the other blocks. Independence preserves every symbol combination there. Repeating charges a different mark at each step, so $`T-S+E\ge t`$. Now (1) gives $`N\ge2S-1+t`$, matching the construction. This is a restriction of a single graph. Adding the sizes of separately restricted graphs would have counted shared vertices repeatedly.

## Consequence and scope

For this same five-clause formula on any nonempty support, the bound $`2S-1`$ is tight exactly when no three rows form a corner. Indeed any two varying axes reduce to the displayed obstruction by cyclic permutation and renaming addresses, giving at least one extra node. Conversely join rows differing in exactly one coordinate. Without a corner each connected component lies on a single line, since changing direction along a path creates a corner. No key crosses components. The line construction attains equality. More generally the lower argument charges any collection of corners whose three table choices can be made simultaneously and independently.

Thus even complete knowledge of the projection counts, or of the individual fibers' sizes for each proper projection, misses how the fibers meet. The proof is specific to the terminal structure and the independent column choices. It does not assume a lower bound for all small gadgets or imply one for circuits. Overlapping corners can cost less than their number. The four rows of a binary square at a fixed third address have four corners, but splitting into two parallel lines and merging the two duplicate pairs of sinks gives excess at most two. A useful next test is whether a packing of independently realizable corners predicts the cost when table bits are shared.

## Evidence and attribution

The hand argument above is self-contained. [Forced.lean](Forced.lean) proves the general private-word bound on sinks and vertices from separated representatives in a ranked cover DAG. [replay.py](replay.py) checks the example, including actual child covers, using full tables for one block. Run `python3 -B replay.py` in this directory. The finite replay checks the original control on all 255 nonempty binary supports and finds 71 opening nodes versus 63 and 64 redesigned nodes on the two three-address examples. These checks alone do not prove optimality or the unrestricted many-block result.

The rectangle model and resolution comparison follow [Garg, Göös, Kamath and Sokolov, Theory of Computing 2020, §§2–3](https://theoryofcomputing.org/articles/v016a013/v016a013.pdf#page=3). Their Theorem 3.1 uses the full product and a growing gadget. Here there are three variables and a restricted domain. The small partition is established prior work, also [Filmus et al., v4, Theorem 2.19](https://arxiv.org/pdf/2212.14685v4#page=9), citing Kullmann and Zhao. The witness method is a fooling set. The first-split test is the classical distinction between partitioning into rectangles and realizing that partition by a protocol, as in [Rao and Yehudayoff, early draft, Figure 1.5](https://yehudayoff.net.technion.ac.il/files/2016/03/book.pdf#page=19). The additional steps to assess here are the matched address sets and the charge by the last active merge for shared graphs. Priority and independent review of these steps are open.
