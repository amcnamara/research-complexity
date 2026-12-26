# Testing the old separator and pricing the new comparisons

## The surviving partners

The [previous two-level rule (16)–(18)](https://github.com/amcnamara/research-complexity/blob/130336b17eb41dca57a89066423c218affb3a764/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-recompute/edges.md) used one codegree filter at $`h-2`$. In the output it counted the remaining edges whose common neighborhood induced at least $`\binom{h-2}2`$ edges. Write $A$ for retaining edges by this second condition and $`z=H-2`$. The final threshold was

```math
L_*=\binom h2+sz+\binom z2-1+2d(s+z).
\qquad (10)
```

On those inputs the filter removed the prefix incidences at both partner rows. The common labels left for an actual partner edge lay in $`S\cup Z`$ with one missing edge, so its induced count failed. This is exactly the loss repaired by [the new blocks](blocks.md).

Here $`h-2\lt\tau`$, so all edges of $X$ and $Y$ survive the first pass. The common set of a fresh moving partner position contains $`S\cup Z`$ and $`8W`$ prefixes. The old hole costs one edge. Even one common prefix contributes $s$ further edges to $S$. On insertion the two advances give **sixteen more common labels**. The unrelated deletion changes neither matching row, no degree in either row and no induced edge in their common set. In particular the partner's passing contribution rises from zero to one. The core deletion costs one. All other contributions are preserved by [the pair comparisons](profiles.md), since this induced count gated by the bit is a graph-monotone pair map.

There is a second check independent of those comparisons. Take just $S$ and a single tripartite block. For any edge of this subgraph the induced count on the common labels is at least

```math
\binom{s}{2}+80ds\ \ge\ \binom{h-2}{2}.
\qquad (11)
```

An edge across two parts sees $S$ and the third part. An edge between $S$ and a part sees $`s-1`$ joined labels and two parts, giving at least $`\binom{s-1}2+160d(s-1)`$. An edge within $S$ sees $`s-2`$ such labels and three parts, giving at least $`\binom{s-2}2+240d(s-2)`$. These suffice since $`s\ge16318d`$. For (11) use $`\binom{h-2}2\le\binom s2+66ds+\binom{66d}2`$. Thus this subgraph alone is fixed by $A$. Its weight is at least $`\binom s2+240ds`$, strictly above (10), since $`L_*\le\binom{s+134d}2`$. The new no inputs pass both the previous promise rule and its four-round $A$ variant. Those rules also have [whole-cube failures](https://github.com/amcnamara/research-complexity/blob/130336b17eb41dca57a89066423c218affb3a764/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-recompute/edges.md#exact-counts-and-failures-away-from-the-promise) on balanced eight-partite graphs. The old proof of a promise separation remains valid on its own family.

## Exact binary gate cost

Count binary AND, binary OR and unary NOT gates with unit cost including input negations. Constants and fan-out are free. All constructions up to the rank selector use only positive gates. No uniform production or error allowance is assumed.

The codegree uses at most $v$ conjunctions per pair and at most $`2v^2`$ gates for all its thresholds, using the prefix recurrence on bits. Allow the impossible and always true cutoffs. With $`Q\le v+2`$ distinct cutoffs including the raw graph, all requested input graphs can be obtained together at price at most

```math
S_T=n(v+2v^2+Q).
\qquad (12)
```

Per cutoff AND the presence bit with the chosen threshold. Recompute on **each output graph** the [old observation tables and paid postprocessing](https://github.com/amcnamara/research-complexity/blob/130336b17eb41dca57a89066423c218affb3a764/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-recompute/price.md#filtering-and-observing). A bound for a polynomial class of $N$ tests using at most $p$ freely chosen counts plus the bit per summand at fixed $p$ is

```math
\begin{aligned}
S_1&=2v(v-1)^2+n(v+1)(6n+2n^2+4v+8v^2),\\[0pt]
M&=2(n+1)^p,\\[0pt]
S_P&=S_T+Q S_1+N\left(n(p+2)M^2+B_+(nM)\right).
\end{aligned}
\qquad (13)
```

Here $`S_1`$ buys all degree thresholds, all four row counts at each degree cutoff and the induced counts filtered by minimum degree. Use maps increasing in the chosen coordinates on attained tuples. At most $M$ tuples occur for large $v$. Disjoin coordinate lower bounds to implement each upper cut, then sum successive positive jumps by a weighted threshold. The fixed polynomial $`B_+`$ is the [binary expansion and finite-margin price](https://github.com/amcnamara/research-complexity/blob/130336b17eb41dca57a89066423c218affb3a764/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-recompute/price.md#score-tests) from [Beimel and Weinreb, Theorem 3.1](https://www.cs.bgu.ac.il/~beimel/Papers/monoIPL.pdf#page=7). For other paid maps charge their actual gates. For the optional expression version pay (12) at every distinct graph where needed and up to $n$ gates per union or intersection, sharing only common computations. No polynomial price for arbitrary graph-monotone maps is presumed.

The [certificate terms and exact routing comparison](https://github.com/amcnamara/research-complexity/blob/130336b17eb41dca57a89066423c218affb3a764/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-recompute/price.md#from-a-certificate-to-a-selector) are unchanged. Collecting the short terms and disjoining by level costs at most $`S_P+(b+1)K\sum_{j=0}^{b-1}\binom Nj`$. These predicates can miss other inputs above a level. Charge the exact cuts separately at joint positive price $`S_R`$.

Only for the conditional receiver assume an eventual ordinary size bound $`s_0\le n^A`$ at fixed exponent $A$ on native HALF-CLIQUE. With $`D_0`$ occurrences in $`Q_0`$ raw entries the ordinary layer simulations and selector use at most

```math
S_R+D_0+2Q_0+2(n+1)s_0+O(n^3+K)
\quad\text{gates and}\quad
\lceil\log_2 K\rceil\ \text{NOTs}.
\qquad (14)
```

On layer $w$ obtain each complement by testing at least $w$ ones among the other inputs. Compute both gate signs and force zero below, one above. OR the guarded named outputs at each level. The two directional conditions ensure correctness there at the actual rank, including ties by the layer simulation. Mask the exact cut at each bisection node by its activity, OR those bits at the same depth and negate once to route left branches. Only one node is active. Charge additional certificate circuitry if used. All polynomial costs must have a common exponent.

At fixed $`b\ge2`$ the rank equal to weight uses $`n+1`$ levels with a true weight cut and one always-enabled entry per level. All those cuts cost at most $`2n^2`$. Thus the [lower order (7)](bound.md) is tight for bounded certificates and polynomial pools. Reducing this level count cannot produce a growing saving in (14). The argument supplies no necessity for the selector's NOT count on unrestricted circuits.
