# Project the branch that a third input can see

**Candidate for unrestricted binary gates.** Suppose a circuit on $`2n`$ data pins and any number of controls supplies all single projections and every test (7) in [the joint print](triples.md). A separate fixed control word is allowed for each test, with every data pin still free. Count physical binary gates, with all truth tables, constants, signed wires and unrestricted reuse. Then

```math
G\ \ge\ 6n-13 . \qquad (8)
```

No placement or message limit is needed. The proof uses the component marking from [the switched-sign argument](https://github.com/amcnamara/research-complexity/blob/7fe83ce03f6b447a8bce4c8ccb583846b592e4ac/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-gate-attribution/price.md#paths-and-omitted-gates) followed by a different test and count. The third input here may itself depend through its first gate on the other two. We choose the projected bit **after** identifying the branch able to supply that gate.

## Reduce to one entry per surviving bit

Apply [the elimination steps](local.md) with **all** pins and gates on one side, no transmissions, potential equal to the number of gates, and the data set equal to the full union. This forgets any original placement without changing $G$. The steps use the projection of each survivor, the entire cube for every setting and retention of tests omitting a removed input. All three are available by (7) and the projection settings. At each deletion the minimized gate count drops by at least three. The starting circuit need only answer these tests, and any smaller circuit obtained by redesign is allowed.

Write $s$ for the number of remaining inputs from the data set and $g$ for the last minimum. Thus

```math
G\ge 3(2n-s)+g.
```

If $`s\le1`$ this suffices. Otherwise, every surviving data bit has just one direct use in its own AND-type entry. Orient the bits and outputs of these entries so that entry $i$ is $`E_i=x_i H_i`$, where $`x_i`$ denotes a signed data bit and $`H_i`$ the other signed input of the gate. All needed signs in (7) are available. The killing value is now zero. The operand $`H_i`$ is independent of $`x_i`$ by acyclicity and the single use. The entry signs can be absorbed in the incident wires. No two entries are the same physical gate. Setting such a shared entry constant would destroy a projection.

## Where a path may leave the output graph

Fix a topological order. Cut all wires **into** the entries. Retain as $F$ the union of all paths from entries to the output in this cut graph. Every entry is present, as seen by requesting its projection and killing every other entry. The output is a nonentry for the same reason. Let $h$ count the nonentries of $F$, let $`D_*`$ be the total excess of outdegree over one for its nonoutput vertices, and let $b$ count nonentries reachable from entries in the cut graph but outside $F$. Inputs of vertices of $F$ coming from outside $F$ in the cut graph are independent of the supplied entries, since any such reachable producer would be in $F$. In particular $F$ is a graph of the output as a function of the entry values and controls.

The $b$ excluded gates may supply entry operands. Form connected components on those gates ignoring edge directions. For a component of $u$ gates, at least $`u-1`$ wires are internal, leaving at most $`u+1`$ input ports. Among the distinct producers in $F$ feeding this component mark all except the last in the fixed order, at most $u$ marks. Mark a physical gate at most once overall. Allow even an entry to be marked. There are at most $b$ marks.

For an entry $i$, consider paths in the cut graph from any entry to the producer of $`H_i`$. We say that entry **reaches the operand** when such a path exists, allowing length zero. If the operand producer belongs to $F$, the last producer in $F$ on every path to it is that same vertex. If the operand producer is excluded, each such path last leaves $F$ through a supplier to its one excluded component. A path cannot return from an excluded gate to $F$ in the cut graph. If the operand is unreachable there is no such path. Thus for each $`H_i`$ there is **at most one unmarked last producer** in $F$ over all these paths. This property only counts direct access in the cut graph. Dependencies through other enabled entries will be treated separately.

Call the output, all splits in $F$ (at least two successors there), and all marks **stops**. Follow each entry to its first stop, possibly itself. Its path until then is unique. Shared prefixes after the first meeting are followed together. The union of all these paths is a forest directed towards the distinct first stops. In particular a stop is never used as an interior vertex of a prefix, even if there are paths in $F$ from one stop to another. There are $z$ trees. The physical counts are

```math
g\ge s+h+b,\qquad
s+h-1+D_*\le 2h,\qquad
z\le D_*+1+b. \qquad (9)
```

The middle inequality counts edges in $F$ using the two input slots of each nonentry. Neither slots supplying entries nor extra gates that depend only on controls are needed in it.

## A third entry must reach an operand of the pair

Take a merge $C$ of two branches in one of the trees. Choose an entry from each of its two children. Thus the two entries meet first at $C$, which can itself be the stop. Their paths strictly before $C$ are disjoint, unmarked, and without splits in $F$. Call them the two branches. Take any third entry $k$ with no path to $C$ in $F$.

**Claim.** In the cut graph, $`E_k`$ reaches the operand of at least one of the two chosen entries.

Suppose neither reachability holds. The two branches cannot both supply the operand $`H_k`$ before $C$. A last producer on a branch strictly before $C$ would have to be unmarked. There is at most one such producer for $`H_k`$. Designate the branch containing it as branch $i$, or choose either branch if there is none. Call the other branch $j$. These choices precede setting the controls.

Kill every other entry apart from $i,j,k$ and use the test

```math
x_i\land(\neg x_k\lor x_j). \qquad (10)
```

All eight assignments are required in this **one** control setting. Use the following consequences of tracing dependencies, with all killed entries treated as constants.

1. Changing $`x_k`$ with $`x_i,x_j`$ fixed leaves both $`E_i,E_j`$ unchanged. Otherwise, tracing to the first of the two changed entries would give a cut-graph path from $`E_k`$ to its operand. No other entry can change first. This allows either of $`E_i,E_j`$ to influence the other.
2. Treating the three entries as supplied values, the output is a function of just $C$ and $`E_k`$. Every route in $F$ from either of the first two entries to the output passes through $C$. Also $C$ is independent of the supplied $`E_k`$ by the hypothesis on $k$. The same statement holds for both branches up to $C$. In particular the actual value at $C$ is unchanged when $`x_k`$ changes, by step 1.
3. At $`x_k=0`$, the value of $`E_k`$ vanishes. The unary decoding of $C$ must recover $`x_i`$. It is a bijection, so $C$ itself depends only on $`x_i`$. Also $`E_i=x_i`$ for both values of $`x_j`$. For each fixed $`x_j`$ the answer distinguishes the two values of $`x_i`$ and its sole direct use is this AND entry. Blocking at that entry would make the two executions identical downstream. Both conclusions persist at $`x_k=1`$ by steps 1 and 2.
4. Evaluate $`H_k`$ at $`x_k=0`$. A last producer in $F$ on branch $i$ is a unary function of the supplied $`E_i`$. The other branch cannot feed it before $C$, and $`E_k`$ is constant. A last producer elsewhere receiving information from the pair either lies on a branch strictly before $C$ or receives that information through $C$, because there is no earlier split in $F$. The pre-merge part of branch $j$ was excluded by the choice of $i$. Hence **all** the signals that can supply $`H_k`$ are functions of $`x_i`$ alone, including signals through excluded gates. The controls are fixed and all other entries are killed. The operand $`H_k`$ cannot depend on its own raw bit $`x_k`$, so this conclusion also persists at $`x_k=1`$.

At $`x_k=1`$, both $C$ and $`E_k`$ therefore depend only on $`x_i`$. They cannot supply $`x_i\land x_j`$. This contradiction proves the claim. In particular it is insufficient to fix in advance which input to project. A single private branch reaching the third operand can carry exactly the bit lost at the merge if one projects the other branch.

## Two available operands bound the size of all the trees

Suppress unary vertices in each tree of prefixes. This leaves a full binary tree or one leaf. Order the trees by the original topological order of their first stops, latest first. Consider any merge $C$ in one tree. Let $l$ be the number of trees with later stops and $d$ the number of strict ancestor merges of $C$ on the way to its own stop. Use the pair just considered and choose the following $`l+d`$ third entries.

* Take one leaf in each tree with a later stop.
* At each strict ancestor merge, take one leaf in the child subtree off the path from $C$.

None can reach $C$ in $F$. For a later tree, the only possible route would follow its prefix to its stop, already later than $C$, or pass through $C$ on that prefix, which would put the leaf in the same tree. For an ancestor's other subtree the prefix meets the path strictly after $C$ and cannot branch earlier.

Each chosen third entry must reach one of the two operands by the claim. Its path to that operand must leave $F$ or finish in $F$ **strictly before** $C$ in topological order, since the receiving entry is itself earlier than $C$. Up to that point each path is on its own prefix and contains no stop. Indeed a later stop is too late, and every ancestor merge is too late. These parts of the chosen prefixes are pairwise disjoint by the distinct trees and distinct sibling subtrees. The last producers in $F$ are therefore distinct and unmarked. Each of the two operands permits at most one such producer, so

```math
l+d\le2 . \qquad (11)
```

A tree with at least three later stops has no merge. With two, one or zero later stops its height in merges is at most one, two or three respectively. It therefore has at most two, four or eight leaves. Allowing one leaf per tree, the total extra is at most $`1+3+7=11`$. Thus $`s\le z+11`$. Substitution in (9) gives

```math
\begin{aligned}
G&\ge 3(2n-s)+s+h+b\\[0pt]
 &\ge 6n-s-1+D_*+b\\[0pt]
 &\ge 6n-13 .
\end{aligned}
```

The [joint print](triples.md) has $`2n=N-o(N)`$ for every large width. This proves the candidate $`(3-o(1))N`$ cost for either promise, including circuits whose placements send linearly many distinct producers.

## Verification boundary

[Projection.lean](Projection.lean) checks the Boolean contradiction from the stipulated dependencies, the two-port exclusion, the binary-tree induction from (11), the component arithmetic and the final inequalities. The theorem `noPair` permits the third operand to see both the merge and the projected entry. The hypotheses about physical paths, applicability of the marking rule, choice of the projected branch, realizability of (7) and deletion before this count are hand arguments. The theorem makes no assertion about polynomial or superpolynomial growth beyond the stated linear bound.
