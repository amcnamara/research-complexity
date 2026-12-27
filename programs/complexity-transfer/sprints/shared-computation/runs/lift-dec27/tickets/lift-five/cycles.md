# A linear triple family hard at five with a larger degree bound

Here **linear** means any two distinct clauses share at most one variable. Keep the full binary product, arbitrary map per distinct negative, all positive words fixed, zero error and physical monotone gates of [the model](split.md). Change the occurrence hypothesis to a bounded maximum and count $L$ as eight times the actual number of clauses. The [four-share refinement](four-shares.md) lowers the maximum degree below to 2,048. [Lean](Cycles.lean) and [finite controls](guard.py) check the local arguments.

**Claim conditional on the external Walsh bound.** There are deletion-minimal unsatisfiable linear triples on $N$ variables with maximum degree $`2^{17}`$ for which

```math
g_k(V)=2^{\Theta(N)}\quad(0\le k\le5),
\qquad
g_k(V)=\Theta(N)\quad(6\le k\le7),
\qquad
g_k(V)=7\quad(k\ge8).
```

The lower bound already holds on the all-mixed restriction through five. This is a different family from the [earlier transfer](transfer.md). The proof identifies why this construction **cannot** meet the exact four occurrences in the question.

## Starting list and necessary premise

Use a minimal contradictory list $S$ of $p_0=4n/3$ triples with four occurrences per variable. We require a hard search problem together with an assignment of the $n$ bits on each pair of inputs. Each bit is computed by **one player alone**, the same player on all pairs. Every failed triple decodes by its label to a legal source answer. Assume binary covering rectangle DAG cost $`2^{\Omega(n)}`$ for the source. We use no robustness of $S$ itself.

Here is one source of these hypotheses. In the [prior hard construction](https://github.com/amcnamara/research-complexity/blob/b1da88410128c66813ff2f05b72ac65e2c6e6790/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-erasure/one.md#choosing-the-old-hard-family), choose one name per address. Selector bits and their conjunction gates are computed by Alice. Data bits and their conjunction gates are computed by Bob at the **prescribed** addresses of each event. Every auxiliary in the simultaneous filling is a constant or a signed copy of such a bit. Assign constants to either side. Thus each decoded bit, including every helper, belongs to just one player. Every surviving failure names a bad vertex, as checked in the [event projection](https://github.com/amcnamara/research-complexity/blob/348a2a18a9138e7a22776c01117b1f71422e6c81/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-projections/source.md#local-maps-for-the-lower-bound). [The size and private assignments](https://github.com/amcnamara/research-complexity/blob/b6f7cbf99a1826b720642da0b24639fa19c6b7b6/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-signs/pair.md) give the promised $S$ with $`n=\Theta(v)`$ for a fixed alphabet and Walsh vertex count $`v=4^j\ge384`$. Use [McGuire's `PCL.Walsh.dag_exponential`](https://github.com/shmcg/lifting/blob/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof/WalshCircuit.lean#L138-L146), with a single alphabet size before the dimension quantifier and more than $`2^{8v}`$ nodes. This is an external premise, inspected without rebuilding.

## Guards and two cycles

Represent each bit by the XOR of six Boolean shares. For each clause of $S$ take every assignment to its eighteen shares with the falsifying three parities. There are $`2^{15}`$ such patterns. Each pattern gives one group with eighteen distinct guard literals, each true when the corresponding share differs from the pattern. Each bit's six shares belong to its player.

Divide the eighteen guards into two nonempty lists, keeping each logical bit's six together. For a clause involving both players put Alice's guards on the left and Bob's on the right. If all three bits have the same owner, put one bit on the left and two on the right. Both lists have length at least six.

Give the group a private root $r$. Use a path from literal $r$ to $`\neg r`$ for the left list, and a path from $`\neg r`$ to $r$ for the right list. All internal states are fresh distinct bits. For an edge from literal $P$ to literal $Q$ with guard $G$, include the triple

```math
G\ \lor\ \neg P\ \lor\ Q.
```

The state graph consists of two simple cycles meeting at $r$. For any assignment one path runs from true to false, so has a descent. All guards false forces a violation. Conversely one true guard suffices. Choose the root to demand a descent on its side and place the only descent there. On the other path set all interiors to zero. Consequently arbitrary helper assignments cannot satisfy the whole formula.

Every triple is indispensable. Take a private assignment of its old clause, realizing this group's exact share pattern on that clause and extending all other bits to their prescribed parities. Every other group has a true guard. Give the target group a unique descent at the requested edge and satisfy the rest independently.

With $`M=2^{15}p_0`$ groups, the counts are

```math
N=6n+17M,\qquad p=18M,\qquad L=144M.
```

Each share occurs $`4\cdot2^{15}`$ times, each root four times and each internal state twice. Within a group different triples have different guards and at most one common state. Across groups only a guard variable can be common. This proves linearity.

## Joint avoidance of any five additional prohibitions

Work first with a **fixed** list of at most five additional tuples on final scopes in XOR coordinates. The construction of the two maps is allowed to depend on this list, before the source inputs are seen.

Each extra names one specific value of a guard **variable** and one pair of state bits. For each tested share independently choose a value minimizing the number of extras requesting that value. Call those still agreeing with the chosen values active extras, and let their number be $A$. We have $`A\le2`$. The number of tested shares is at most $`5-A`$ because the larger of two nonempty-total counts is at least one at each tested share.

Once a guard is fixed, its original edge forbids one state pair if the literal is false and none if true. We arrange that in each group at most one edge forbids more than one pair, including the extras. The only problematic case has two active extras on different edges of one group with both guard literals false. Those edges have distinct shares. Both shares have minimum request count one. With at most five requests, at least one of them has counts $(1,1)$. Switch this share to its other minimizing value. Its former extra is deactivated. The new active extra is either on the same edge with the guard literal now true or in another group, since that share occurs only once in this group. The other active extra is unchanged. This resolves the problem. Two active extras on the same edge forbid at most three pairs even counting the original.

At most $A$ groups have active extras. In each, choose one fresh untested share per path and fix it to make its guard true. Always avoid all earlier pins. Each six-share bit occurs on only one path of a given group, so through all these choices at most

```math
(5-A)+A=5
```

of its shares are pinned. The chosen edges now have no constraint and cutting them leaves a forest of state edges. Respect every original edge with unpinned guard as if its literal were false. There is at most one edge in the group with more than one forbidden pair. If present, choose one of its remaining pairs. Extend to the rest of its tree away from those endpoints and start other components arbitrarily. Each ordinary edge forbids at most one pair, so any given parent bit admits an extension. Fix these states as constants. Every active group is now satisfied for **all** completions of the unpinned shares, and no extra can fail anywhere. This argument handles repeated guards across groups, opposite requests, several extras on one edge, and adversarial placements near the root.

## Maps for every original terminal

Complete each logical bit's shares locally to have the required parity on the source input. A free share exists by the count above. For groups with active extras keep the constant states. For other groups with both players, Alice sets $r=1$ exactly when some left guard is true. In that case put a unique left descent at such a guard. Otherwise use zero interiors on the left. Independently Bob fills the right interiors for endpoints one and zero, placing the descent at a true right guard when possible and on the **first edge** otherwise.

If $r=0$, the right path has exactly those endpoints. If $r=1$, the first and last edge are relaxed, so there is no failure when Bob has a true guard. When he has none, all his interiors are zero and there is again no failure for $r=1$. Thus any actual failure implies all eighteen guards false. For a group owned by one player simply satisfy it whenever possible. If all its guards are false any state choices suffice for decoding.

Give Alice's computed values as row bits with offset zero, Bob's as offsets with row bit zero, and constants as fixed bits. The XOR of the two strings realizes the assignment. Pull back a rectangle DAG for the augmented list by these two local maps. The root is full and every binary cover and merge is preserved. An extra label is impossible on any nonempty pulled-back sink. Every original failure identifies a false old triple and therefore a valid source answer. Relabel once per sink. This proves $`D(F\cup E)\ge 2^{\Omega(n)}`$ uniformly for **every** extra list, with no coordination on the actual input.

The translation and terminal count in [the shift proof](shifts.md) use only the number of blocks and that each has one original zero on mixed columns. Here $`p=\Theta(N)`$ and $`N=\Theta(n)`$, so the polynomial factor still leaves exponential cost even for arbitrary adaptive erasures. The matching upper bound uses the OR over all positive rows of the AND of their selected ports. [The six-loss and private-word estimates](https://github.com/amcnamara/research-complexity/blob/b1da88410128c66813ff2f05b72ac65e2c6e6790/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-erasure/one.md#lower-baseline-and-six-erasure-control) need minimality and linear clause count here. Alternatively each variable has bounded degree, so all two-half supports cost linear size. At eight, erase a whole block and use its seven-gate OR. Fewer than eight used ports cannot hit all positive rows.

## Degree barrier

More generally, whenever a group with private states is satisfiable exactly when at least one of its distinct guard literals holds, groups of length at least $b$ cannot contradict if every guard variable occurs in at most $b$ groups. Any $m$ groups use at least $m$ variables by incidence counting. Hall's theorem assigns distinct representatives. Set each representative to satisfy its matched group and extend the disjoint states. Here $b=18$, so simply capping guard uses at four is impossible even with arbitrary new internal state rules preserving this extension property. The bound is an obstruction for this construction, with no conclusion about all four-occurrence triples.
