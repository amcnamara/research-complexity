# What a redesigned support would have to do on the tied wing

Keep [the coordinate embedding, cube and positive margins](height.md). Here $Q$ is **arbitrary**. Assume the retained family of one common phase contains a minimizer at every smaller price. At any given price (10) in [the transfer](transfer.md) supplies a **single** larger translation optimal at all its minimizing completions. Their convex hull stays minimizing. The following statements are about those actual completions, independently of which one is selected for a row.

## All orders must occur

On every product of whole grid cells in the cube, write $b_i=(a_i+t_i)\eta$ with $0\le t_i\le1$ for the $d$ free totals. For **each prescribed permutation** of the coordinates there must be one price with $d+1$ good minimizers whose patterns are the successive prefixes of the permutation, including the empty and full ones. A coordinate is marked when its upper index $a_i$ occurs. The witnesses can depend on the permutation.

Indeed apply the [closed cover argument for an interior target](height.md#separately-chosen-phases) to the projections of good minimizing witnesses. Pick a target with all entries strictly between zero and one, decreasing strictly in the prescribed order. At the resulting price average the available patterns to get that target. Every pattern has entries $`\mathbf{1}\{t_i\eta\gt\theta\}`$ with **one scalar** phase per witness. Thus the fractions must decrease strictly in the same order as the target. The patterns are prefixes. The positive successive differences of target values, padded by one and zero, are exactly the masses on every prefix. Each of the $d+1$ witnesses therefore exists. In particular the target forces a distinct price for each of the $d!$ orders. At such a price neighboring fractions differ by at least $2\mu/\eta$ and each extreme is at least $\mu/\eta$ from its nearer endpoint by (2). This also requires $2d\mu\le\eta$.

On the separate common diagonal some price needs both opposite patterns by connectedness. No continuous selection into the good minimizers can cover even this diagonal, since the two closed classes of good completions have disjoint patterns and opposite ends require opposite patterns. A continuous optimizer **without** the retained condition is consistent with all of this.

## Changing the price of an invalid trace

Compare the new support $h_Q$ with $`J=M h_H+h_{Q_0}`$ of the original validated computation and any further support. Write $E=h_Q-J$. At the price with the opposite diagonal patterns choose both minimizing witnesses $v_-,v_+$ and put $v_m=(v_-+v_+)/2$. The support $h_Q$ is constant on their segment. The proof of (6) gives

```math
      E(v_m)-\frac{E(v_-)+E(v_+)}2\ \ge\ M D_b/2,                     \qquad (18)
```

where $D_b\ge d$ is the number of differing physical checks on the initial totals. This is a necessary change in curvature along an unobserved direction. Adding a linear function to $E$ has no effect. Uniform approximation of $J$ to error strictly below $M D_b/4$ on the legal set is insufficient. Even if equality with $J$ is required **only at retained prices**, shrinking the original addition while retaining its tested supports cannot work. One must raise the support somewhere else.

There is a further restriction in the last case of equality on the retained set, even allowing arbitrary increases elsewhere. For any two good minimizing prices at the same $w$ with different checked bits, **no interior point of their segment can be retained**. Otherwise convexity of $J$ and agreement at the two endpoints and that interior point force $J$ affine on the whole segment, contradicting strict midpoint drop. This uses the elementary fact that a nonnegative concave chord deficit vanishing at an interior point vanishes everywhere on the chord.

For the near-full family of [the chord result (12)](../overlapping-columns/chords.md), these pairs must be less than $\rho$ apart, since the larger fractional family is convex and a longer segment has positive retained length. At each of the ordered prices above all $d+1$ chosen prices are vertices of their convex hull. Indeed if one were a convex combination of others, agreement and constant support would make the Jensen deficit of $J$ zero. Two distinct patterns among the others have positive deficit by (6). Thus even arbitrary off-family changes preserving the tested supports fail if the minimizing larger prices range on a line in each fiber and $d\ge2$. In higher dimension the vertex count alone gives no comparable exclusion.

## Several versions sharing the added support

Suppose there are $q$ alternative full-vector schemes. Each has its own fixed step, common phase and positive margin, each step much smaller than the side of the tied cube. Suppose for each version $j$ separately $`h_Q=M_j h_{H_j}+h_{R_j}`$ on the legal fibers with $M_j\gt0$ and convex residual, using that version's validated computations. This holds for a sum of the scaled heights. To cover the whole cube by completions within excess $\tau$ for at least one scheme at each price requires

```math
            \sum_{j=1}^q \big(1+\lfloor 2\tau/M_j\rfloor\big)\ \ge\ d+1 .     \qquad (19)
```

Indeed take the closed projected classes indexed by version and vector of rounded initial free totals. Each class avoids at least one of each pair of opposite faces since the readings approximate every total within twice the step, less than half the side. By the [Lebesgue covering theorem, Theorem 1.6](https://arxiv.org/pdf/2306.12593v1#page=4) some point belongs to at least $d+1$ classes. At one point within a version all available vectors are a chain, since the phase ranges over one step. Each coordinate changes at most once. If there are $l$ vectors the extremes differ in at least $l-1$ places. The midpoint proof (6) for that version gives $\tau\ge M_j(l-1)/2$, proving (19).

In particular at exact coverage the previous count of $d+1$ schemes survives optimization over hidden prices and arbitrary ties. This counts versions. It does not sum the widths of alternative tables sharing inequalities, or price shared circuitry by the number of conceptual switches it implements.
