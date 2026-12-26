# Why the full balanced pair can occur only once

Use [the native alternating game](cover.md#model-and-conclusion) with $`k=\lceil v/2\rceil`$ and $`N=\binom v2`$. A fixed polynomial price suffices for the tests below. Their functions are invariant under vertex permutations, even though the circuits can use labels. Throughout let each directed gap be at most $`\delta`$.

* Every yes law except the first puts mass at most $`2\delta`$ on graphs whose $`(k-1)`$-core has just $k$ vertices. In particular this holds for a planted $k$-clique and isolates.
* Every no law except the last puts mass at most $`2\delta`$ on complete $`(k-1)`$-partite graphs on the full vertex set, with **any** part sizes. All $k-1$ parts are nonempty. The bound concerns their total mass.
* On **single** orbits either event has probability zero at those positions for any gap strictly below one. Thus the [full balanced control](https://github.com/amcnamara/research-complexity/blob/f158767e549a98269cd9ced21f1a7b40a8a73080/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-invariant/law.md#why-observing-individual-columns-as-well-does-not-help) paired with the corresponding planted data graph can supply just one pair, even if one tries to surround that pair by unrelated orbits.

These claims include the overall mixtures at each position. They do not need conditional gaps or any projection. A disjoint union of many no blocks with common fillers need not be complete multipartite. This is what makes [a different packing](https://github.com/amcnamara/research-complexity/blob/9c86d220d4322ead1058b9b47dea084b0457990f/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-single/native.md#preserving-the-whole-path) compatible with the obstruction.

## The initial position

Simultaneously remove vertices with fewer than $k-1$ remaining neighbours for $v$ rounds. The remaining set $C$ is the $`(k-1)`$-core. Every membership bit is positive by the unrolled recurrence with AND and counting. Any $k$-clique survives. Let $J$ test for at least $`\binom k2`$ edges among survivors and $L$ for at least $k+1$ survivors.

Every yes graph passes $J$. A no graph passing $J$ must pass $L$, since on at most $k$ vertices the only way to have that many edges is a $k$-clique. Across a yes, no, yes triple the middle law thus passes $L$ with probability at least $`1-\delta`$ and the last with probability at least $`1-2\delta`$. This proves the first bound. The two different tests use the same middle law.

This applies also when $r=k-p$ universal vertices are joined to a planted $p$-clique and $v-k$ residual isolates with $`p\ge2`$. Each of those isolates has degree below $k-1$, so exactly the $k$ clique vertices survive.

## The terminal position

For a graph $X$ put

```math
b(X)=\sum_{x=1}^v\frac{1}{v-\deg_X(x)} .
```

The [Caro–Wei bound and equality case, Theorem 1.2](https://mathweb.ucsd.edu/~sspiro/Misc/MethodsInCombo.pdf#page=6) applied to the complement give $`b(X)\le\omega(X)`$, with equality exactly on complete multipartite graphs. Compare [the earlier use at maximum no weight](https://github.com/amcnamara/research-complexity/blob/ea88c0f99b4eb29086633f14f9ff1f1ad665d014/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-cuts/extreme.md#native-hc).

For completeness put the vertices in a uniform order. Keep each vertex that precedes all its neighbours in the complement. The selected vertices form a clique of expected size $b(X)$. A component of the complement that is not complete contains an induced three-vertex path. Put its three vertices first, in path order. The last of the three is absent from the selection but may be added, since the middle one is absent and each later neighbour comes after it. This makes the expectation strictly below the maximum. For a union of complete components exactly one vertex per component is selected.

Let $A$ test $`b(X)\ge k-1`$, and $D$ test strict inequality. Every no graph passing $A$ has equality and is complete $`(k-1)`$-partite. Conversely all such graphs pass. We need a second cheap positive test $B$ agreeing everywhere with $`A\land\mathrm{HC}`$.

For each edge $e$ form $`D_e(X)=D(X\cup\{e\})`$ by wiring the bit to one. On the equality layer this gives exactly the complement of the edge, since adding a missing edge strictly increases $b$. Define

```math
B(X)=D(X)\ \lor
\left(A(X)\land
\bigvee_{x,y,z\ {\rm distinct}}\left[D_{xy}(X)\land D_{yz}(X)\land X_{xz}\right]\right).
```

Below the layer $B$ is false. Above it $B$ is true and the graph is yes. At equality the disjunction tests for a three-vertex induced path in the complement. Its presence gives strictness and therefore a yes graph. Without such a path the graph is complete multipartite with clique number exactly $k-1$.

For a no, yes, no triple, the second law passes $A$ at least as often as the first minus $`\delta`$. On the second law $A=B$, and on the last $B=0$. Hence the first law passes $A$ with probability at most $`2\delta`$. With single orbits every one of these tests has a constant answer at each position. Even one drop of one is forbidden at gap below one, on either triple.

## Positive prices

All count thresholds on $n$ bits cost at most $2n^2$ binary AND and OR gates by prefix counts. Core membership costs $`O(v^4)`$ including the rounds, and the edge count costs $`O(N^2)`$.

For $A,D$ compute all degree thresholds and multiply the reciprocal sum by $v!$. Each summand is its constant at degree zero plus the sum of its nonnegative successive differences times the degree threshold bits. The resulting weights are integers with $`O(v\log v)`$ bits. Use [the positive weighted threshold construction](https://github.com/amcnamara/research-complexity/blob/74cd1a190218703ae93c9039ec499924fdc05fa0/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-arity/span.md#two-ways-to-pay-for-the-auxiliary-bits) on $`O(v^2)`$ bits. Explicitly add a constant to bring the comparison threshold to a power of two, compute unary carries by counting at each binary column and read the overflow. Each column uses $`O(v^4)`$ binary gates. Even recomputing for each forced edge costs $`O(v^7\log v)`$ in total. Thus price $N^4$ suffices for all sufficiently large $v$.

## Verification

[Ends.lean](Ends.lean) proves independence, strict enlargement with the indicated three vertices first, the forced-edge identity and the two-drop arithmetic. The expectation, core, graph characterizations and circuit costs are hand arguments. [ends.py](ends.py) tests all simple graphs of orders three through six at every clique threshold from two up through the order. Among 168,144 cases there are 7,145 yes cases with core size exactly $k$ and 271 no and 750 yes cases at equality in the comparison with $k-1$. All four declarations passed with at most `propext` and `Quot.sound`. From this directory run

```sh
python3 -B ends.py
~/.elan/bin/lean +leanprover/lean4:v4.19.0 --trust=0 -DwarningAsError=true Ends.lean
```
