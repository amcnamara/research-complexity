# Ordering principle · how much cancellation is necessary?

Hand control for the first review. No priority claim. [Potechin and Zhang, Definition 30 and Theorem 32](https://doi.org/10.4230/LIPIcs.ICALP.2024.117) fix the conventions. Use a tournament on $n\ge1$ labels with $i\to j$ meaning $i$ is smaller. A violation is a star beating all other labels, or either directed cycle on a triple. There are $M=n+2\binom n3$ distinct violation events. Every tournament has at least one. Without a directed triangle the order is transitive and has a minimum.

Allow every weakening $W$ obtained by intersecting a violation with any additional literal constraints. The real primal minimizes $\sum_W \lvert c_W\rvert$ with $\sum_W c_W 1_W=1$ pointwise. The dual maximizes $\sum_x y_x$ over signed weights on tournaments with $\lvert\sum_{x\in W}y_x\rvert\le1$ for every such $W$. This includes the bare violations and every singleton. Real dual lower bounds survive restriction to integer primal coefficients. Real upper bounds need not.

## A sharp baseline

The optimum **among nonnegative dual weights** is exactly $M$. Sum the constraints for the bare violations for the upper bound. For a star choose a transitive order with that minimum. For each oriented triangle put the cycle first, beating a transitive order on the remainder. There is no minimum, no cycle across the cut, and no further cycle within either side. Each of these $M$ points belongs to exactly its own violation. Give it unit weight. Every weakening lies inside a bare violation and therefore contains at most one chosen point. This proves feasibility even with all weakenings.

For a signed witness put $v(x)$ equal to the number of violations and $y_x^-=\max(0,-y_x)$. Direct summation gives

```math
\sum_x y_x \le M+\sum_x (v(x)-1)y_x^-.
```

Thus negative weight on private points cannot improve the bound. Even a superpolynomial signed objective needs superpolynomial negative mass on multiply violating tournaments since $v(x)\le M$. A second check is available when $n\ge3$. For every tournament the number of cyclic triples is $\binom n3-\sum_i\binom{d_i^+}2$, by counting transitive triples at their unique source. This lets a reviewer evaluate the correction using the degree sequence, including the separate minimum indicator.

Averaging a feasible real dual over relabelings preserves all constraints and the objective. For an orbit **total**, the coefficient in a constraint is the fraction of the orbit lying in $W$. Testing only the two orbits of bare violations after averaging misses the refined constraints. Averaging an integer primal may introduce denominators.

| Labels | Nonnegative dual optimum | Reported real optimum |
|---|---|---|
| 3 | 5 | 5 |
| 4 | 12 | 12 |
| 5 | 25 | 27 |
| 6 | 46 | 52 |

The last column is from the [authors’ full version, `4](https://arxiv.org/pdf/2205.03577#page=15). Their six-label value already rules out extrapolating $2^n-n$ for the real optimum. At five and six labels the signed budget must pay at least two and six units respectively in the weighted correction. It remains open here whether cancellation on a restricted set of orbit types can be sufficient asymptotically.

Run `python3 metrics/2026-12-25-total-search/ordering.py`. The enumeration independently checks coverage, private events and triangle counts through six labels. It does not solve the signed LP. A candidate dual must be supplied with a verifier for all refined constraints or a proof reducing them to the ones tested.
