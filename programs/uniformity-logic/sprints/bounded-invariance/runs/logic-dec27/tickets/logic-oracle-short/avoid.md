# An alternative proof by avoiding earlier vertices

[Splice.lean](Splice.lean) checks the following proof of the [finite path lemma](splice.md#statement). It uses one large family at each midpoint and a deterministic choice among alternative paths. It does not require the cyclic averaging in the first proof.

## Interface of the Lean theorem

The parameters are the same. At $`h\ge8`$ take $`T=2^h`$, $`B=2^{4h}`$, $`W=2^{h^2}`$, $`k=h^2`$ and $`D=2^{16h}`$.

A vertex is represented by a natural number encoding both its part and its label. A test is free, a required edge or a required nonedge. Use one canonical orientation per cross edge. A language $R$ of test lists represents possible syntactic paths before evaluating literals. There are two input conditions for `Short.splice` besides the mass and acceptance hypotheses.

* `shape W h R` expands a path by its midpoint. At depth zero every path has one test. At positive depth the language is a union over $W$ choices, each a concatenation of two languages one level shallower. Every interval of $`2^d`$ transitions between designated boundaries in the layered program has this form at depth $d$. Number the middle nodes, use the actual left and right path languages, and pad a missing node by empty languages. Arbitrary parallel edges at leaves are allowed. This representation does not require efficient unrolling.
* `sparse h F` says that if a sublist of the family shares $a$ distinct vertices, its length times $`2^{16ha}`$ is at most $`D^k`$. Supply the list of distinct accepted tuples, each represented by its selected vertices. An impossible joint assignment has zero completions. Otherwise the $a$ vertices fix $a$ distinct parts and leave $`D^{k-a}`$ possible completions. This verifies the hypothesis.

The initial mass hypothesis says $`|F|B\ge D^k`$. The acceptance hypothesis requires one working path for each tuple. The conclusion `admitsSmallColoring` gives a graph relation, colors and a path in $R$ satisfying every signed test. Positive edges have distinct endpoint colors less than $k-1$. Isolated vertices can receive color zero. On the canonical edge names this gives the desired undirected graph.

## Cost of retaining one family

For fixed vertices $I$ and a cost $b$, maintain

```math
D^k\le |F|\,2^{b+4h|I|}.
```

Initially $b=4h$ and $I$ is empty. At each split into two intervals of length $u$, select a middle node working for at least a $1/W$ fraction of the current tuples. Each tuple need only work through one choice. Charge $h^2$ bits to $b$.

If some vertex outside $I$ occurs in more than a $1/B$ fraction, retain its tuples and add it to $I$. Iterate. Each fixing pays for its lost mass in the displayed inequality. The final group $G$ and enlarged fixed set $J$ have all other vertex frequencies bounded by $1/B$. The proof `restore` uses the subcube count to bound this process. Indeed $`b\le 4h+h(h^2+1)`$ throughout, so $`16h|I|\le b+4h|I|`$ implies $`|I|+2\le k-1`$ even after all fixings.

For either half, prescribe a list $E$ of at most $`(2u+1)2u`$ vertices. Delete tuples containing any vertex of $E$ outside $J$. Each entry deletes at most $`|G|/B`$ tuples. The inequalities
```math
2(2u+1)2u \le B,\qquad 2u\le T
```
hold in this range by $`B=T^4`$. At least half remain, costing only one more bit in $b$. The subproblem may be solved anew for each prescription. The cost is per root-to-leaf descent. It is independent of the number of alternative prescriptions considered in the proof.

## Choosing compatible halves

The induction returns a path with consistent literals, no forbidden edge between two fixed vertices, and a proper coloring extending the prescribed colors of the fixed vertices. Each positive endpoint belongs to some tuple of the input family. Consequently the preceding deletion permits finding either child path with **positive endpoints** avoiding $E$ outside $J$. It imposes no requirement on its negative tests.

1. Choose $`2u+1`$ possible left paths, one at a time. For each new path include in $E$ all endpoints of **all** preceding left tests. Each path has at most $2u$ such endpoints. In particular the positive endpoint sets outside $J$ are disjoint.
2. Choose a single right path whose positive endpoints outside $J$ avoid all the left test endpoints. Its own tests together touch at most $2u$ vertices. At least one left path therefore has no positive endpoint outside $J$ touched by any right test.
3. Concatenate that pair at the chosen midpoint. A clash would have both endpoints fixed, where no negative test is allowed. Outside $J$ the positive supports are disjoint. Give new fixed vertices fresh colors in the same order on each side, then combine the colorings.

In `pair` the counting step is written contrapositively. If no compatible pair exists, every additional left path forces a further position of the right endpoint list to be occupied whenever the right path avoids the accumulated set positively. After $`2u+1`$ such choices its length would exceed $2u$. The use of lists permits duplicate probes.

The leaf proof assigns fresh colors to at most two more vertices. The induction `extract` accounts for every level and permits each subsequent subproblem to use the same construction. At the root take the graph of positive literals only. The consistency proof supplies all required no answers.

## Verification boundary

The formal proof checks this implication for test languages and vertex lists. The two translations to those inputs above, the construction of the layered program from machine stretches, the oracle completion, its diagonal and the computational costs are hand arguments. The theorem does not impose a syntactic read count or rule out programs that have time to inspect most of the explicit graph.
