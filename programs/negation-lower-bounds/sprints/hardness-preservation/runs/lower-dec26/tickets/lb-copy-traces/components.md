# A necessary local cover inside one component

This consequence uses **both** the common setting and the positive simulation for an exact identity. It distinguishes an exponential number of independent combinations from an exponential requirement within one part of the physical graph.

Assume [equation (8)](result.md#what-follows-for-a-correct-identity). Before choosing the background append a separate gate $`g\lor g`$ for each of the $`3h`$ physical slot positions supplied by signal $g$. These are accounting copies, one per position even if the same signal feeds many slots. The enlarged circuit still costs $`O_\delta(h)`$. Apply (7) to it. At the resulting common background, on **each** remaining free section we have

```math
u\le 2^{o(b)},\qquad
v=\#\{\text{slot positions nonconstant on }Y\}\le 2^{o(b)}.
\qquad (11)
```

The first count uses the original circuit. Each new gate has equal children. The second bound counts positions through the distinct physical copies that can fall, irrespective of the number of distinct traces.

## Claim

Fix one such section. For a physical edge $e$ let $`S_e\subseteq Y`$ denote its slot trace. Take any spanning subgraph $B$ of the physical graph such that at each $`y\in Y`$ the edges of $B$ high at $y$ admit a perfect matching. The choice can depend on the entire section. Examples include the union of any one such matching chosen per word, or the common graph at the top input with the remaining blocks all high. In the latter example the same graph works for every remaining section by positivity.

For a connected component $J$ of $B$ let $`\tau_J`$ be the minimum number of perfect matchings $M$ of $J$ whose sets

```math
A_M=\bigcap_{e\in M}S_e
```

cover $Y$. The component is balanced and a cover exists by restricting the perfect matchings of $B$. For every allowed $B$,

```math
\max_J \tau_J\ge 2^{cb-o(b)}.
\qquad (12)
```

The component may depend on the section and on $B$. The result is uniform in those choices. It holds even if a matching selected for the cover combines edges from different original witnesses.

## Proof

A component with $`\tau_J\gt1`$ uses a nonconstant slot. Otherwise any perfect matching available on one word is available on every word. Distinct components have disjoint edge sets, so at most $v$ components have $`\tau_J\gt1`$.

Use the [simulation with membership constraints](https://github.com/amcnamara/research-complexity/blob/54a8d86f5713a668c5713cebc46d3730874772d3/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-inactive/traces.md#a-positive-simulation-from-traces) with $`w=3b+u+2`$. Its settled bit vector $z$ costs $`O(w^4)`$ positive gates. At each slot the meet $`H_{S_e}(z)`$ over the indices whose sets contain $`S_e`$ agrees with the slot on $Y$ and is bounded above by the slot on every input. In particular do **not** replace $`H_Y(z)`$ by a free one. A slot high throughout $Y$ may go low on a negative input.

For each component with $`\tau_J\gt1`$, take a minimum cover. OR over its matchings the meets of their slot simulations. Each matching term is a **single** meet over at most $w$ distinct indices after removing repetitions. AND these component answers. For all components with $`\tau_J=1`$ take one covering matching each and combine their requirements into one further meet. Every required edge there has trace $Y$.

This accepts $Y$. On any input accepted by the simulation, one full matching per component is available in the actual slots. Those matchings together give a perfect matching of the physical graph, because the components span both shores with disjoint vertices. The exact identity therefore implies the free word accepts. Positivity and acceptance on all minimal words give equality on the whole cube. The single-block lower bound now gives

```math
2^{cb}\le O\!\left(w^4+w\left(1+\sum_{J:\tau_J\gt1}\tau_J\right)\right)
\le O\!\left(w^4+w(1+v\max_J\tau_J)\right).
```

Equation (11) proves (12). This argument uses no bound on the number of constant components.

## Consequences and check

In the component from (12), at least $`2^{cb-o(b)}`$ inclusion-minimal local slot vectors occur on $Y$. Indeed, pick any available local matching for each minimal vector. These matchings cover $Y$ by monotonicity in the flags. In particular there are at least $`cb-o(b)`$ nonconstant positions within that component.

The [independent-pair map](controls.md#exponential-slot-diversity-even-with-useful-positions) has $`2^q`$ minimal vectors overall. In the graph retaining only its enabled loops, pairs, internal paths and padding, every component has a cover of size at most two. Use the two local choices and fix one internal extension per choice. Thus (12) requires more than global slot diversity. Whether an exact map can support these large local covers together with rejection on all negative inputs remains open.
