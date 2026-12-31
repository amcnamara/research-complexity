# Distinct heights and total slope variation

The [coordinate bound](audit.md#heights-on-one-line) needs only the convexity and integer slopes of the wires. Here is a separate consistency check using the exact subtraction control. It does not assume access to any graph for the residual polytope.

## Equality with multiplicity

Write $`w(A)`$ for the width of a polytope $A$ in the first coordinate. Keep the [sprint's exact identity](../../../../SPRINT.md) as a premise,

```math
 P=\sum_{g\in M} W_g,\qquad Q=P\cap(P+C-e),\qquad P+C=Q+K ,
```

where $M$ consists of all physical maximum gates, counted once. For fixed real $y$ let $`J_A(t)`$ be the right slope minus the left slope of the support of $A$ at height $t$. Each jump is nonnegative. Supports add under Minkowski addition, and the support of $C$ is constant in height. Thus at **every** height

```math
 \sum_{g\in M} J_{W_g}(t)=J_Q(t)+J_K(t).
```

The support of $K$ along the line is the maximum of a constant and the height, so it has one unit jump. Summing over all changes, or just taking widths, gives

```math
 \#\{\text{distinct change heights across the graph}\}
 \le \sum_{g\in M}w(W_g)=1+w(Q).
```

The inequality uses integral slopes on the graph side only. This is an identity for total variation, with an upper bound for the number of distinct heights. It holds with arbitrary shared ancestors, coincident witnesses, and arbitrarily small strict margins. The last maximum can carry a change with many shared suppliers. The identity gives no cost for separating them. A prescribed accuracy without exact equality cannot justify subtraction of jumps.

## Two tests of the converse

* A single additional maximum of $`2^j a`$ and zero, using $j$ doublings with repeated inputs, increases the sum of widths by $`2^j`$ and adds at most one distinct change height. The new residual satisfying the identity is the old $Q$ plus that maximum's polytope, by additivity and uniqueness of supports. This shows how a large width can coexist with few changes.
* The [published padding](../../../../TRANSFER.md#failure-test-for-b) has $`2^j-1`$ distinct interior changes in a difference of two components when its designated price coordinate is positive. Where both components are locally affine their difference is locally affine. Hence the augmented graph has at least that many distinct changes, even allowing coincidences with old changes. The positive-coordinate open set contains rational lines regular for the augmented graph. Indeed only finitely many proper hyperplanes are excluded, since a vertex difference vanishes identically under substitution of the wall equation exactly when it is parallel to the wall normal. The same density argument applies to all distinct base-score pairs.

Both additions preserve any coverage already present. Neither example assumes a small covering family exists. Both leave open the cost of the cheapest graph meeting all walls.

## Formal coverage of the original upper bound

[Heights.lean](Heights.lean) works with any strictly ordered list of distinct heights where some wire changes slope. At fixed $y$ the one-sided slopes of a physical maximum are the `before` and `after` values in `Wire`. They lie between its extremal first coordinates and differ strictly at each change. For $`a\lt b`$ let $u$ be the right slope at $a$ and $v$ the left slope at $b$. Both corresponding affine functions support the convex wire. Adding the two supporting inequalities gives $`(b-a)(v-u)\ge 0`$, proving the `ordered` premise. The finite affine envelopes have only finitely many genuine changes. These facts about real envelopes and integrality are justified by hand.

The formal proof bounds each wire's count by its width, allows overlapping change sets, and uses the fact that sums of locally affine children stay locally affine. The graph rule permits any two earlier indices, including the same index twice. Use one list entry per physical maximum, even for unused wires. The resulting bound is $`|M|H\le sH`$, with no regularity hypothesis. The subtraction check and both tests above are outside the formalization.

```sh
(cd lean && "$HOME/.elan/bin/lean" ../programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-transfer/Heights.lean)
```

On Lean 4.19.0, `#print axioms` reports `propext` for `first_change` and only `propext` and `Quot.sound` for `wire_count`, `union_count`, `uniform_count` and `graph_count`.
