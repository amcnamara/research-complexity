# When gaps force one connected component after deleting isolates

Supervisor calculation · logic2-dec27 · 27 December 2026 · [Realization](../../../../../OBLIGATIONS.md) · candidate awaiting separate review

Fix an ordinary two-name first-order sentence over equality, undirected adjacency and one unary singleton. Use all finite simple graphs of maximum degree at most three. A vertex scores $+1$ if marking just that vertex makes the sentence true and $-1$ otherwise. Let $S$ be the positive sizes admitting a graph with total score zero. No auxiliary colours, connectivity promise or input graph are used.

**Claim.** Suppose for every fixed integer $`d\gt0`$ there are only finitely many $n$ with both $n$ and $`n+d`$ in $S$. Then **every** sufficiently large balanced graph has one or two isolated vertices and all its other vertices form a single connected component. This includes every subset of the scaled squares in the [sprint](../../../SPRINT.md), interpreted as a restriction on the entire spectrum of the sentence. Selecting a sparse subsequence of a denser spectrum would invalidate the argument.

The [previous boundary argument](../../../../bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/boundary.md) excludes zero and at least three isolates. The [clock construction](../../../../bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md) already has connected nonisolated part by design. Here the new question is whether **any** sentence with such gaps can use a disconnected nonisolated part infinitely often. The proof also gives a decomposition for sentences without the gap assumption.

## Computing scores in a fixed environment

Use the [reviewed one-root comparison](../../../../bounded-invariance/runs/logic-dec27/tickets/logic-check-degree/review.md#what-a-single-marked-point-sees) for the [pinned source](https://github.com/amcnamara/research-complexity/blob/19d696ed377e8dfcbc99e6f085cee1feb6da1e44/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-degree/locality.md). For quantifier rank $q$ set

```math
 K=5+\sum_{j=0}^{q+1}3^j,\qquad L=2K .
```

In graphs with at least $K$ nonisolated vertices, preserving the induced ball of radius $`q+1`$ about a mark and the isolate count capped at three preserves its score. This two-name fact matters. General [Hanf locality, Dawar and Kopczyński, Theorem 5.1](https://arxiv.org/pdf/1609.01789v4#page=12) retains a vector of truncated neighbourhood counts that adjoining an arbitrary component could change.

All isolates score alike, hence at least half the vertices of a balanced graph are nonisolated. At size $`n\ge L`$ the comparison applies. In isolate classes zero and at least three, disjoint repetition of a balanced graph preserves every score, giving all its positive multiples. These violate the gap assumption. Even without that assumption, in either class the accepted tail is closed under addition, hence ultimately periodic by taking the least represented size in each represented residue modulo any one tail size.

Fix now exactly $`i\in\{1,2\}`$ isolates. For every connected nontrivial subcubic graph $C$ let $`w_i(C)`$ be the sum of its own vertex scores in the presence of those isolates and enough extra disjoint edges to reach $K$ nonisolated vertices. Do not count the extra edges in the sum. The marked isolate score $`s_i\in\{-1,1\}`$ is also defined in this environment. The comparison makes these numbers independent of padding. Thus for any list of such components, repetitions allowed, and total size including isolates at least $L$, the exact balance criterion is

```math
 i s_i+\sum_C w_i(C)=0 .
```

Indeed there are at least $`L-2\ge K`$ nonisolated vertices even before testing balance. Each root sees its own ball unchanged on this **one** disjoint union. Every list produces an admissible graph. The scores can be evaluated in polynomial time on supplied components for fixed syntax. Finding a component from its size and score is a separate problem.

## Exact decomposition

If any nonempty list of components has sum zero, appending that list gives a fixed positive increment at every accepted tail size in this class. This gives ultimate periodicity, using the least accepted value in each represented residue as above. Under the gap hypothesis the class has no accepted tail size in this case.

Otherwise every component has nonzero score of the same sign. Indeed two integer scores of opposite sign cancel by using the absolute value of each as the multiplicity of the other. For any tail solution the common sign must oppose $`s_i`$. Write $`A_{i,j}`$ for the set of component sizes with $`w_i(C)=-j s_i`$. With this sign condition the possible tail sizes are exactly the following sets intersected with $`[L,\infty)`$. Sums of sets allow repetition.

| Isolates | Sizes |
|---|---|
| One | $`1+A_{1,1}`$ |
| Two | $`(2+A_{2,2})\cup(2+A_{2,1}+A_{2,1})`$ |

The only partitions of two into positive summands are two alone and two ones. If $`A_{2,1}`$ were infinite, fix two of its elements $`a\lt b`$. Each sufficiently large $`x\in A_{2,1}`$ would give both $`x+a+2`$ and $`x+b+2`$ in $S$, contradicting the hypothesis at $`d=b-a`$. Hence the two-component case accounts for only finitely many sizes. This proves the claim, including the quantifier over all witnesses.

**Decision consequence.** For a fixed sentence without a gap promise the periodic cases can be hardwired, as can all small sizes. The other cases reduce to at most linearly many questions about connected components with score magnitude one or two at sizes at most $n$. Under the gap promise only the two single-component queries survive beyond a finite prefix. This is a nonuniform statement per fixed sentence. The proof supplies neither a uniform way to select the cases and thresholds nor a bound on deciding the connected questions. It removes independent component packing as the source of difficulty on the sparse tail. It does not settle overlap inside one component, establish priority or change the class guarantee.

## A finite exception and checks

Make an isolated mark successful exactly when there is precisely one other isolate. For a nonisolated mark require at least two neighbours and require every neighbour to have only the mark as neighbour. This uses two names. The neighbour set is unary via adjacency to the singleton. Two different members can be tested by rebinding names inside that unary formula. The private leaf test requires every neighbour of the tested vertex to satisfy the singleton predicate. See the related [private leaf control](../../../../bounded-invariance/runs/logic-dec27/tickets/logic-synth-degree/balance.md#an-unconditional-test-with-no-decoding-premise).

Each successful nonisolated mark is a star center consuming at least three vertices with its leaves. With $M$ nonisolated vertices and $b$ such centers, $`3b\le M`$. Balance requires two isolates and $`M-2b=2`$, so $`M\le6`$. At six, two disjoint three-vertex paths are necessary and sufficient. Thus at size eight no connected nonisolated part suffices, even for this finite spectrum. The tail qualifier matters.

[Python](components.py) checked all 8,843 labelled nonisolated parts on one through six vertices meeting the degree cap, with 95 balanced cases after adding two fixed isolates and sizes four, six and eight. [Lean](Components.lean) checks the obstruction to a positive period, boundedness of summands under the tail inclusion and the positive list calculation. Lean 4.19.0 with Std reports only propositional extensionality, classical choice and quotient soundness across these declarations. Graph semantics, the score identity and the application to the spectrum are hand arguments. No independent verdict on this deduction is implied.

```sh
D=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports
python3 -B "$D/components.py"
(cd lean && "$HOME/.elan/bin/lean" -j1 -DwarningAsError=true --stdin < "../$D/Components.lean")
```
