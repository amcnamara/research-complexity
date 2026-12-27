# The weighted test uses only ordinary positive gates

For $t$ Boolean inputs the required gate is

```math
F(y)=\left[\sum_{j=1}^t w_j y_j\gt b_N\right],
\qquad w_j\ge0 .
\qquad (13)
```

It can be implemented with $`C(t)=O(t^2\log^3(2t))`$ binary AND and OR gates and no NOT. This is the [finite weighted comparison used for four positions](https://github.com/amcnamara/research-complexity/blob/68d862fbb9f14c33482534bfa714cb8c1caa25df/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-random-pairs/support.md#arbitrarily-small-excess-on-few-atoms), applied separately to each tested pair. The comparison to implement is the same for all pairs and all blocks. Each use on new signals is charged.

## Integer description

A constant function is free. Otherwise the largest rejecting sum and smallest accepting sum over the finite $t$-cube are distinct, even if a rejecting sum equals $`b_N`$. Place a threshold between them and scale the coefficients and threshold to leave margin at least one on each side. Impose those weak unit-margin inequalities for all words on the $t$ coefficients and the threshold, with all $`t+1`$ unknowns nonnegative. This system is feasible.

Minimizing the sum of the unknowns gives a nonempty compact optimal face, since nonnegative sublevel sets are bounded. An extreme point of the face is extreme among all feasible solutions and has $`t+1`$ independent tight constraints. Indeed a direction annihilating all active constraints would allow short moves in both directions. Matrix and right-side entries are zero or signed ones. By Cramer's rule and the determinant expansion, multiplying by the absolute denominator determinant gives nonnegative integers $`a_1,\ldots,a_t,\theta`$ at most $`(t+1)!`$ and still separated by margin at least one. Now

```math
F(y)=\left[\sum_j a_j y_j\ge\theta\right].
```

This argument uses nonuniformity. It preserves the decision on the entire Boolean cube. The integer coefficients need not give probabilities with the same sums as the law. The [Cslib Frontier documentation for Muroga's theorem](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/WeightedThreshold/Muroga.html) gives a more general signed integer representation. Here the explicit nonnegativity constraints ensure positive coefficients or zero.

## Column computation

Use the carry method of [Beimel and Weinreb, §2](https://www.cs.bgu.ac.il/~beimel/Papers/monoCCC.pdf#page=3). Choose $`2^L`$ strictly larger than all the integers above, with $`L=O(t\log(2t))`$. The threshold is positive since the zero word rejects. Add the constant $`2^L-\theta`$ to the weighted sum. Acceptance is precisely a carry of at least one past column $`L-1`$.

In each column, take each $`y_j`$ whose fixed integer has a one there, the constant bit and the incoming carry in unary. The carry starts at zero and has at most $`t+1`$ wires by induction. A positive sort of at most $`2t+2`$ bits gives all thresholds of their count. Take the even ranks for the next unary carry. To see the recurrence, the old lower columns contribute an integral carry plus a fraction strictly less than one in current column units. Adding the current integer count and dividing by two gives the same floor whether or not the fraction is retained. Thus the construction is exact.

Using [bitonic sorting](https://github.com/amcnamara/research-complexity/blob/68d862fbb9f14c33482534bfa714cb8c1caa25df/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-random-pairs/support.md#inverse-polynomial-excess-with-no-support-restriction), padded to a power of two, the column costs $`O(t\log^2(2t))`$ binary gates. This gives the stated total. No precision parameter for the original probabilities enters the gate count.
