# Ordinary size supplies weak proof policies for HALF-CLIQUE

**TABLE · reuse · candidate for review.** The weak condition follows from ordinary polynomial size alone, even on the full cube. A polynomial list of paid alternatives can realize it with fixed wires. There are such lists for which every complete and sound OR of edge permutations and negative masks fails the common-policy test by a constant. If one star forest contains the eligible positions across the list, even one winning alternative per low true graph suffices after redesign. **Whether ordinary size gives the common policy under unrestricted redesign at the specified gap remains open.**

## The exact test

Use labelled native HALF-CLIQUE with $`N=\binom V2`$ positions, clique order $`\lceil V/2\rceil`$ and eventual ordinary size at most $`N^A`$. For each sufficiently large order choose one central weight $`N/3\le w\le2N/3`$. A signed circuit has to accept every true graph at $w$ and reject every false graph at the single weight

```math
w+g,\qquad g=\lceil\sqrt{\log_2 N}\rceil.
```

The circuit is positive in the input and complement rails. Count binary AND and OR and all unary NOT gates, including input negations. Constants, wires and fan-out are free. A proof pays for distinct negative labels. A policy selects a genuine proof per low true graph. For a distribution on those graphs, average the request probabilities of the cheapest $m$ labels.

* In the weak test $`W_m`$ choose the policy after learning the distribution.
* In the common test $`D_m`$ fix one policy before all distributions. Equivalently fix a single probability law on labels with every atom at most $`1/m`$. Each low true graph must admit a proof with small mass under that law.

[Equations (1)–(4)](alternatives.md) give the minimax identities, including mixed policies, and price the copies, exceptions and thinning. At power scales the weak test is equivalent to a polynomial list of individually upper-sound answers, each positive on its own set of $`N^\alpha`$ or more positions for some fixed $`\alpha\gt0`$, with inverse-power failure fraction on each low true graph. One may change the fixed exponents. The OR is exact on the promise.

## What ordinary size buys

For any fixed $`\beta,\gamma\gt0`$ with $`\beta+\gamma\lt1/2`$, one exact polynomial-size signed DAG has

```math
m=\lceil N^\beta\rceil,\qquad W_m\le N^{-\gamma}.
```

[Equations (9)–(11)](count.md) compile approximate counts into a fixed circuit using ordinary HC at larger polynomial orders. The history repeatedly addresses an unread position incident to many remaining candidate cliques. At most $`32NV/t`$ answers are negative before every actual clique has fewer than $t$ unread internal edges. [Equations (12)–(15)](weak.md) keep that history correct on the restricted rails. A constant number of guessed residual edges per branch, positive checks of those edges and a paid fallback suffice. All random choices fix wiring before evaluation.

**Matching observation.** [Equations (28)–(30)](matching.md) give a list of $`\lceil8(N+1)N^\gamma\rceil`$ entries with the same mean cost bound simultaneously on every true word. Each eligible set is itself a matching of size $m$. Suppressing all negative inputs on each entry’s own matching loses at most a fraction $`mN^{-\gamma}`$ per true word and preserves every rejection. In particular choose $`\beta=1/8`$ and $`\gamma=1/4`$. Any single star forest, even chosen after seeing that list, meets at most a fraction $`4m/V`$ of entries. A smaller sublist could still have one winner per graph.

**Limit of fixed relabellings.** Apply [the construction (5)–(8)](veto.md) to the weak witness, for example with $`\beta=\gamma=1/6`$ and $`l=\lfloor N^{1/12}\rfloor`$. The resulting answer is exact on both layers with $`W_l=O(N^{-1/6})`$. Its polynomial list with all negatives suppressed on the respective sets loses only $`O(N^{-1/12})`$ of the entries per low true graph. Nevertheless for **every** complete upper-sound OR of even arbitrarily many edge-permuted, negatively masked copies, $`D_m\ge1/5`$ for every $`1\le m\le N`$. The upper positive branch forces sound edge permutations to respect vertex stars. Isolating the endpoints of heavy labels then forces their use in every available proof on a single low graph for that law. A redesign may remove the forcing gates.

## When the common policy follows

[Equations (16)–(22)](forest.md) suffice with one fixed star forest per order. Every entry must reject all upper false graphs. Every low true graph needs just one winning entry whose proof requests at most an inverse-power fraction of its polynomially large eligible set in that forest. Balanced threshold groups give a common law on low graphs. The likelihood comparison holds simultaneously for all indices, including the one selected from the entire graph. Independent reserve positions protect soundness at the single higher weight.

At old length $`r=\binom v2`$ let $`d=1+\lceil\sqrt{\log_2 r}\rceil`$. With respective support and mass exponents $`\beta,\gamma`$, use order $`V=\lceil r^{4/\min(\beta,\gamma)}\rceil`$. For list length $L$ and maximum entry price $s$, each old weight costs at most $`8L(r+1)(s+1)`$ positive gates. Every band of $d$ weights admits an exact positive answer, including at the endpoints. Equation (22) charges all selection gates for the whole function with at most $`\lceil\log_2\lceil r/d\rceil\rceil`$ NOTs. One degree works for all starts and all large lengths.

[Equations (23)–(25) and the equivalence](reach.md) give two sufficient regimes for arbitrary sets. Together with [the earlier transfer (23)](https://github.com/amcnamara/research-complexity/blob/d3730bf6a415df00c3e6689e42ae7d09d620f6c4/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-diffuse/redesign.md), the common-policy power condition, the one-forest condition and positive answers at every start of this span are equivalent as family existence statements. The positive answers themselves have zero requests. This matches [LIMIT assertion 2 at the square-root logarithmic rate](https://github.com/amcnamara/research-complexity/blob/4dfaefff9be4c5ce7f0de09c82f708c0a41e8d7d/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-limit-raw/result.md#precise-equivalence), allowing polynomial enlargement and degree changes. No ordinary-only growing saving follows here.

**Control at a different gap.** Under the separate sparse matching theorem, [equations (26)–(27)](larger.md) give one low graph law for each fixed forest, before any answer or set. At a gap twice a sufficiently large multiple of $`\log_2 N`$, even distribution-dependent policies incur constant fractional cost on sets within it of size at least $`\lceil(\log_2 N)^5\rceil`$. The tail bound applies to each fixed answer and set, so it also excludes polynomial lists by a union bound. This uses the larger rejection promise. The [previous common-law lower bound](https://github.com/amcnamara/research-complexity/blob/d3730bf6a415df00c3e6689e42ae7d09d620f6c4/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-diffuse/obstruction.md) likewise limits redesigns retaining full-cube correctness.

**Next decision.** Independently check the partial-rail history in (12)–(14) and the graph-dependent winning index in (18)–(20). The missing implication is a common law or one-forest list at the small gap. Evidence that would change the decision includes retaining enough positions on one forest while covering every low yes, a common reference law with adequate likelihood for the winning index, or a construction using only the smaller rejection promise.

[Attribution, verification scope and replay](evidence.md)
