# A premature positive at the first positive bound

The [published query](https://github.com/amcnamara/research-complexity/blob/d60951a057e3fb6cedc40417f9788011407d3253/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-logloss/result.md#from-an-order-question-to-one-graph-query-and-a-filter) does need a correction in general. This can happen purely on intact graphs. Take the source sentence that the first element belongs to a unary relation $P$. At size one the order is unique. At size two take $P$ to hold just at one point. Exchanging the two points changes the answer on this very structure.

Use the parent's machine, with its nondecreasing time bound $B$ on completed guesses. In the allowed choice of the site exponent $c$, also require

```math
 c/R\ge 6(B(2)+1)^2 .
```

This is a fixed effective choice, since the machine precedes $c$. For the least positive multiple $t$ of $R$ with $`h=2^t-(c+t)/R\ge1`$ we already have

```math
 m=2^{Rh+t}\ge 2^t\ge c/R\ge 6(B(2)+1)^2 .
```

Thus both horizons 1 and 2 query the same description and bound $`2^{R2^t}-2`$. The complete accepting history for size two fits. The [parent's realization](https://github.com/amcnamara/research-complexity/blob/d60951a057e3fb6cedc40417f9788011407d3253/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-logloss/graph.md#exact-rounding-on-the-intended-sizes) gives a positive graph answer already at the query for 1. This is the earliest possible premature positive among positive horizons.

Two small repairs have limits.

* Adding a strictly increasing timer leaves this example possible. Use its new time bound when choosing $c$. Enlarging the rounded graph horizon only preserves the premature positive.
* Even within one rounded height the computation field can lose time information. If $v$ and $`v+1`$ transitions fit the same least power of two for the number of rows including the initial row, the same complete square and all earlier squares use the same number of sites. For example 2 and 3 transitions both use 21 sites. Replacing padding by one more legal instruction does not change any of the allowances.

The example concerns the stated bound map and those size charges. It leaves open changing the local rules or the horizon. In particular, it supplies no lower bound on preprocessing and does not contest the parent's conditional search on a positive answer.
