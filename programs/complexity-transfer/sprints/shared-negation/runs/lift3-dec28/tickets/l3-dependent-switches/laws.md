# What the two fixed laws can charge

Use the [shared-negation brief](../../../../SPRINT.md) at `c060812c806717c8acbca153a2de1d39121b3dfc` and the [switch installation](../l3-observation-height/installation.md) at `128979c9f3766ebd265e26e2909f9d77a3f79d3b`. Keep the ordered split graph, link trees, request order, matching, constants and first-core singleton charge. Let $`P=16v`$. A positive contains a coherent binary address row. A negative is covered by common two-entry edge tables giving the required parity at every enabled tuple. Require zero error on both full closures. Gap answers are free. Use one nonuniform monotone DAG with arbitrary outputs, followed by an exact decoder seeing only those outputs. Count physical binary AND, binary OR and, for signed implementations, unary NOT, including input complements, once per gate. Inputs, wires, fan-out, constants and depth are free. The size cap is $`P^8`$.

## Dependence and the two endpoints

Write $G$ for the binary parameter space modulo the free contribution space $U$, $g$ for the class of the parameter, $`d_1,\ldots,d_m`$ for the switch directions in $G$, and

```math
 D z=\sum_i d_i z_i,\qquad K=\ker D,\qquad Q_g=\{z:Dz=g\}.
```

The coordinates of $z$ are the incidences at the permission leaves, relative to the closed values. A set $S$ of open switches permits either bit there, and zero elsewhere. The answer is one precisely if $`Q_g`$ contains a vector supported on $S$. The parent wiring makes all these words promised. A consistent system extends to a row. An inconsistent affine subsystem gives a sum with zero edge coefficients and odd right side. The local slopes agree across edges, and the differences of the local right sides and the fixed charges sum to zero. Choose offsets with those differences by eliminating on a spanning tree. Adding the offsets to the common slopes gives the required tables. This argument survives arbitrary common address translations at both ends of each edge.

For $`g=D\mathbf 1_S`$, closing switch $`i\in S`$ changes the answer exactly when every word of $K$ supported on $S$ vanishes at $i$. Indeed the alternate solutions supported there are $`\mathbf 1_S+k`$ for those words $k$. In particular, the following are equivalent.

1. At **every** nonempty $S$ of size at most $t$, some parameter makes all switches in $S$ necessary.
2. The displayed moving law does so at each of those sets.
3. Each nonzero word of $K$ has weight greater than $t$.

For the first implication to the distance condition, a feasible assignment using every necessary switch must be all ones on $S$. A nonzero word supported there could be added. Necessity for just a specified collection of prefix sets gives the same statement on those sets only. At the full set, the number of switches which can fail necessity under the moving law is exactly the size of the support of $K$. Thus the [earlier full-set obstruction](../l3-observation-height/components.md#the-obstruction-at-the-full-switch-set) still applies at the top, but no assumption there follows from early necessity.

The fixed positive law has $`g=0`$. The fixed negative law of [the parent comparison](../l3-observation-height/changes.md#one-chain-for-all-the-steps) takes a class $`g_*\notin\mathop{\mathrm{im}}D`$. In particular its full projection is empty. A different law can be negative on an initial range yet feasible at full. It would be a stronger test. For example take the class of an independent sum of $`t+1`$ unit positions in a system with no dependencies of weight $`2t+1`$ or less. No sum on at most $t$ positions gives that class. The distinction also matters when the homogeneous space has just one large factor. A nonempty affine projection there describes the possible directions for feasible parameters. An empty projection has no affine dimension.

## No height from the original extreme laws at a common baseline

Fix one closed baseline for the physical permission vertices before the observer is built, for example the zero tuple at every such leaf. Allow all placements and choices of directions in the parent wiring simultaneously. There is one sufficient observation with **zero changes at every step of both fixed laws**, for every permutation, incidence pattern of dependencies, number of factors and choice of parameters in those laws. The joint cost including an explicit signed decoder is $`O(P^4)`$. It requires neither a list of directions nor the identity of a tested set as an input.

Use the [local detector](../l3-observation-height/escape.md#finding-the-switches-without-seeing-the-installation) at the same parent revision. Denote its monotone data here by $B$ to distinguish them from the direction map. Recall the construction. For a tuple vertex $v$ let $u$ be its neighbor in the preceding cell tree. Report all nontuple rows and the bit $p_v$ testing for an enabled pair at distance at least two at $v$. Omit $v$ when $`p_v=0`$ and $u$ has exactly two enabled addresses differing on the incidence to $v$ and at least one other. Call the omitted set $T$. With $`c_v=p_v+\sum_a x_{u,a}`$, additionally report all positive unary thresholds of $`2c_v+[v\notin T]x_{v,a}`$ for every tuple port. These are monotone since any change of the omission rule on comparable inputs increases $c_v$. Each local table has bounded size. Thus $B$ has linear cost and length. Given both signs of $B$ one knows $T$ and all other lists.

In the physical template used here a variable tree copies on its minimal subtree, an unused incidence is fixed, a parity interior uses all three tree edges, and a singleton free endpoint varies in one coordinate. Each permission has an active copying neighbor. Other designated tuple leaves equate at least two incidences. An unused leaf cannot have variation towards it from a copying neighbor. These conditions give exactly $T$ equal to the permission leaves, even after translations. The data $B$ stay fixed as switches open.

For arbitrary raw input let $Z$ be the affine system on the graph with the lists off $T$ replaced by their binary affine hulls and $T$ unconstrained. Preserve empty lists as contradictions. A positive has a witness in $Z$. Any point of $Z$ using the supplied raw lists on $T$ rules out a negative, since covering equations are affine and their sum would contradict the odd charge. We can use any positive test guaranteed by such a point.

At fixed $B$, let $q$ say that $Z$ is nonempty. Let $p$ say that $Z$ has a point equal to the specified baseline on $T$ **and** that all these baseline ports are enabled. The last test is a positive conjunction of raw bits. Give $B$ and, on that data slice, report

```math
 p,\qquad q,\qquad p\lor(q\land x_j)\quad (1\le j\le P).
```

At $`p=1`$ answer one. At $`q=0`$ answer zero. Otherwise the decoder has every raw bit and uses any correct full-closure decision. On the positive law $p$ is one throughout. On the negative law $q$ is zero throughout, since even removing the permission constraints leaves inconsistency. All other incidences at the removed vertices are fixed at their opposite ends. This proves the claim including the initial linear range. On the moving law the critical edge can still change the record with probability one. Its comparison cannot be transferred to the fixed laws from physical size alone.

## Implementation and scope

For $`j=0,\ldots,|B|_{\rm len}`$, where the upper index is the length of $B$, clip each proposed bit $F$ to data **weight** $j$ by

```math
 [|B|\ge j+1]\lor([|B|\ge j]\land F).
```

At equality the other sign of $B_i$ is $`[\sum_{a\ne i}B_a\ge j]`$. All these threshold tables together cost $`O(P^3)`$ by the prefix recurrence. Use the two signs for selectors and a binary row reduction in $`O(P^3)`$ gates per slice, including consistency with prescribed values. Each vertex contributes a bounded number of equations, obtained by its fixed truth table. At each of $`O(P)`$ pivots one can select and add a row throughout a quadratic matrix with both polarities. The raw baseline conjunction uses only positive ports, skipping vertices by data selectors. This gives the claimed cost without any free auxiliary values.

The decoder selects the data weight by binary search. At each depth OR all active flags gated by their upper-half threshold and complement that aggregate once to route the next flags. Read the selected outputs. A second such search on the selected raw vector supplies both signs by omitted-bit tests. A binary affine-hull consistency test now suffices, since a positive row survives and no negative can satisfy all hulls. The final guards use the supplied flags and their signs, or one extra NOT. The total is $`2\log_2 P+O(1)`$ NOTs and $`O(P^4)`$ gates including the monotone observation. A signed decoder cost is not a lower bound on any redesigned decision.

One can OR the accepting tests for a menu of $M$ baselines, even computed from both signs of $B$ at total extra cost $s$ per slice. This costs $`O(P^4(1+M)+Ps)`$ altogether. It suffices for any positive chain containing one of the corresponding witnesses from its first word. Taking $`M=O(P^3)`$ and $`s=O(P^6)`$ fits the cap eventually. On the negative law no baseline promise is needed at all.

**First failure under arbitrary translations.** A translated closed assignment on the omitted vertices is not in general determined by $B$. Different fully closed solutions of the very same nonempty projection can start different chains. Any two such solutions of the affine installation extend to rows whose difference translates one to the other and preserves all nonpermission affine lists. Thus a menu may need the whole projection to cover these starts. A cheap test for the canonical extremes by itself says nothing about all translated positives, all negative prefixes ending before feasibility, or height on the rest of the graph.
