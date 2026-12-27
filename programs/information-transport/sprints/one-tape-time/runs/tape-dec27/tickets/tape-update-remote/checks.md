# Author checks of the exterior argument

These tests concern the [description lemma](interface.md) at `1b467f0765af64bcd4ac8007a552d1f1bf36cc4d`, the [radius constructions](radius.md) at `ddfb93f45d8826607f272956496c664f74801d53` and the [travel controls](controls.md) at `e1793005d82fb864844cd0f9232a35814b083bdd`. Run from this directory with the pinned compiler and with Python assertions enabled.

```sh
lean +leanprover/lean4:v4.19.0 -DwarningAsError=true Remote.lean
python3 -B replay.py
```

## Range and compensation

[Remote.lean](Remote.lean) bounds the score **for every fixed draw**, without an independence or typicality assumption on that draw. Represent a response by a weighted edge, an integer charge and the next node. Use two lists at each node, for nonreports and reports. The weight is the numerator of the edge probability **after** the charge discount, in common units $D$. Each list separately sums to at most $D$. A branch with an affordable charge $c$ undoes that discount by multiplying by $`2^c`$ and removes $c$ from the remaining budget. The report list also spends one report.

`Remote.score_bound` proves by induction that the numerator at depth $n$, with report budget $b$ and charge budget $k$, is at most

```math
D^n 2^k\sum_{i=0}^b \binom ni .
```

Here the formal $n$ is the piece bound $N$ in the description. The coefficients are defined by Pascal's recurrence. `Remote.rescale` proves that the extra factors of two from the piece count, charge and unused budget in the substochastic chain multiply to the fixed denominator $`2^{N+K}`$. With warnings treated as errors, the two `#print axioms` commands returned `[propext, Quot.sound]` and `[propext]` respectively.

For the application, aggregate the intervening live or silent transitions into a subprobability on the next piece starts or earlier answers. Put any earlier acceptance in the nonreport list, with charge zero and deterministic padding until depth $N$. Include the final continuation through live and silent work after the last piece in its destination probabilities. These operations preserve the two separate row bounds. Finite states and depth suffice. Node labels can include all previous choices. The formal lemma covers rational weights directly. For a fixed finite tree with real weights, round the discounted weights down to multiples of $`1/D`$ and let $D$ increase. The bounded-depth score is a finite sum of products, with fixed charges and destinations, so the same bound holds by continuity. This passage and the reduction to the two lists are hand arguments.

## Exact comparisons

[replay.py](replay.py) uses rational arithmetic. The first experiment is a small system of response rows. It tests the aggregation and sampling calculations independently of whether these particular rows arise from a physical table.

* A departure succeeds with probability $`2^{-r}`$ for $`r=1,13,71`$. A silent return toggles a central bit before a retry. The two exact weights solve the geometric recursion. Both central values use the same gap rows. Once a site changes it is restored and changed again, with one site charged. Each piece begins with zero held and the next bit controls the distribution over two possible locations. Nonreports have a fixed mass, and are never recomputed as a remainder.
* Exhaust all 16 strings of four second bits, five charge budgets and all 256 assignments to eight site keys. The three split keys are shared across all visits with the corresponding start label. Five pause keys distinguish up to three successive pauses. The code compares unscaled scores with the scaled chain on both central values and averages over each complete proposal law. All 20,480 comparisons pass, including the score bound, row sums, rescaling, and agreement of the means with the original charge-limited rows.
* A repeated pause from position zero must twice select zero. The proposal assigns that site probability $`1/5`$. Reusing the same draw in both positions gives a factor of five excess in the path weight in expectation. The ordinal in the key removes this bias. A split destroys its gap and so needs no ordinal.
* For digit widths one through four and tree heights one through four, recurse on exact empty-sweep probabilities. Check all 260 relevant divider positions, covering every type at each depth. Check the combined proposal, vote and timeout bounds for 256 pairs of width and height through height 64.
* Exhaust all arrays, queries and four-color tables for $`d=1,2`$. The collision rates on all 4,112 queries are one on equal pairs and $`1/4`$ otherwise. Check all 1,022 blocks of lengths one through nine for the exact comparison probability, the variance bound and recovery at perturbations of both signs of size $`4^{-P}/3`$.

The layout experiments check the probability arithmetic. They do not implement the entire local table. The earlier [binary scan replay](../tape-update-choice/checks.md) at `b3ddd1c31a7be227bfebe0c578d514bb427b23c8` covers a different physical layout. Crossing, the proposal tail, counting reachable sets, uniform approximation, the sign argument, the full probability theorem and physical implementations remain hand proofs. There is no independent verdict on this ticket.
