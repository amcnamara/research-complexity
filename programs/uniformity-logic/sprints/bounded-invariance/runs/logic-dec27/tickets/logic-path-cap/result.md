# A square-root degree cap preserves full bounded order inspection

**Candidate for the symmetry obligation.** A uniform inspector for the graph problem exists if and only if one exists for full bounded order inspection. This holds with the growing maximum degree $`\lfloor\sqrt n\rfloor`$ and the original binary threshold $`L(n)=\lceil\log_2(n+1)\rceil`$.

The graph problem asks for one simple undirected labelled graph at some $`1\le n\le U`$ with that cap and at least $`L(n)`$ distinct first vertices of **each** sign. The evaluator is an ordinary two-variable first-order sentence over equality, adjacency and the first-point singleton. Labels are invisible. The full problem asks for an order disagreement on one finite relational structure at some positive size through $J$ for a given least fixed-point sentence with auxiliary order. Complement it to test bounded order invariance. The two existential versions reject zero. Both use unary horizons and require one deterministic algorithm polynomial in the horizon per fixed description, with construction and writing included and no supplied exponent.

## How the size is forced

[The graph proof](bands.md) builds a sentence from a blank nondeterministic machine. A unique hub must see every other nonisolated vertex. Let $w$ count these other vertices. Restrict the entire computation test to their induced graph. The hub and all isolated padding then disappear from the test, but the hub still enforces $`w^2\le n`$.

A fixed layout parameter $d$ determines the inner guide arms and tag positions. With $m$ successful selectors and $e$ failures put $`t=d+m`$. Two fixed sites per designated arm vote true. Each successful selector and its private marker also vote true. The binary prefix count forces $`w\ge 2^t-1+e`$. Thus every qualifying graph satisfies

```math
 (2^t-1+e)^2\le w^2\le n\lt 2^{2t}.
```

One extra active vertex or one failed selector is impossible. Tightness supplies the entire square computation grid, with $`m=2a`$ alternating position and time levels. Conversely the hub and isolates realize every size in the following exact spectrum, taking the union over integers $`a\ge1`$ for which the machine accepts by time $`2^a-1`$.

```math
 \left[(2^{d+2a}-1)^2,\ 2^{2(d+2a)}-1\right]\cap\mathbb N .
```

Of the [two uniform reductions](transfer.md), only the simulation of full inspection needs this spectrum. Given the graph inspector, compile the machine searching for disagreements and query at the lower square for a rounded evaluator clock $`P_\chi(J)`$. The unary cost is bounded using $`N\lt2^{2d+4}(P_\chi(J)+1)^4`$. After a positive answer, scan the original sizes up to $J$, stopping at the first failure. There is a fixed finite bound on the scanned sizes because a positive answer guarantees a failure somewhere for that description. Given the full inspector, use the order to compare ordered pairs of neighbors with the domain and to count each sign against the ranks $`2^i-1\lt n`$. Only the truth at the first point can vary with the order. This direction keeps the horizon unchanged.

## Why the two nearby results differ

**Fixed degree.** [The independent degree review](../logic-check-degree/review.md) at `99dcd500cdd93afb29bfef609abd23738844d0ed` confirms [the fixed-cap construction](../logic-synth-degree/result.md) pinned at `19d696ed377e8dfcbc99e6f085cee1feb6da1e44`. For each fixed integer $D$ it gives uniform exact and inclusive inspection for unary polynomial-time thresholds $`f(n)=o(n)`$. In particular the exact logarithmic and square-root **vote** thresholds eventually have the same constant answer.

For positive quantifier rank $q$ the review uses $`B=\sum_{i=0}^{q+1}D^i`$ and its large-size test at threshold $`k\ge1`$ requires $`n\ge2Bk+5`$. Substitute $`D=\lfloor\sqrt n\rfloor`$. Then

```math
 n\lt(D+1)^2\lt 2(1+D+D^2)\le 2B .
```

The test never fires. Even reducing the isolate count to three for a graph with a hub of degree $w$ can give size $`w+4\lt w^2`$, illegal at the new size. Enumerating the old finite list separately for each growing $D$ loses the fixed-description cost guarantee.

There is also a counterexample to the **conclusion about exact sizes**. A machine accepting at time zero realizes all displayed intervals. They have unbounded gaps, including missed sizes $`2^{2s}`$ for every $`s\ge1`$. For the very same sentence the threshold $`\lceil\sqrt n\rceil`$ on starts never succeeds. On any successful parse the number of true votes is $`2t\lt 2^t-1\le w\le\sqrt n`$, and otherwise there are none. Thus eventual equality fails, and the logarithmic answer keeps changing. This argument concerns exact sizes. Existence through a horizon remains monotone.

**Unrestricted degrees.** [The polylogarithmic construction](../logic-path-polylog/result.md) at `1001cc0365e164386b9ddb4fb2073653e04c7c7d` has population floor $`2^t-1+e`$ in base two and upper vote budget $`t^k`$ at exponent $k$. Its one-vote case supplies too few votes after quadratic padding. Its square budget already allows $`2t+1`$ votes for $`t\ge3`$, so that upper bound alone would allow an extra active point at size $`2^{2t}`$. Adding isolates to the original graph also breaks the bounded-radius coverage test, and an unrestricted hub would shorten distances. We use the [binary layout](../logic-path-radix/levels.md) at `cfad8bd783934af14f5aa207414ef4dde196b6a7` with every inner test restricted to the active graph. Rebinding the selector singleton only in its local and grid checks supplies exactly two votes per successful selector without any additional active vertices. [The prior binary review](../logic-check-minority/review.md) at `8b81a570d56be7e7362b5385264ca1180d8f3c9c` covers its original pin `6c14778e0aa70738424b09380870198b53a5283f`.

## Evidence and remaining work

* [Compiler and challenges](checks.md) include exhaustive starts on a 511-vertex active graph, two counterfeit hub tests, an extra word, a duplicate marker, one failed intermediate level, and two branches with the same moving machine. A rejecting loop would pass if the degree cap were omitted. The checks evaluate shared terms and compute expanded syntax lengths.
* [Size checks](bands.md#numerical-verification) cover 352,500 arithmetic cases with multiplicity. [Transfer checks](transfer.md#verification) include every ordered graph through five points and 182 corrected overshoots in 11,264 simulated horizon queries. Lean verifies the numerical implications and list comparisons under the stated premises. No complete graph or machine formalization is claimed.
* [Source comparison](sources.md) relates the equivalence to the p-optimal proof-system endpoint. The existence of either algorithm is open. The equivalence is a hand proof awaiting independent review. Priority is unresolved.

The next review should try to change the apparent selector when a marker is first, and should test whether a surplus point can be hidden from the hub while still participating in the induced computation. These are the two places where the same active vertex set across starts matters most.
