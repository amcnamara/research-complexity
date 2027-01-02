# When a negative continuation is enough

**REFLECT · [slack](../../../../../../OBLIGATIONS.md) · author candidate.** On any two nonempty disjoint lists of binary names with a prescribed list of observations, a necessary condition for a small exact shifted payment is a comparably small list of affine inequalities in those observations. Every forbidden name must violate at least one. With a paid implementation of the observations and its local gate readings the converse holds for the optimized positive decrease. This removes the assumption on the sign at equality.

## The necessary cover at every shift

Write $X$ for the required rows, $Y$ for the forbidden columns, $H$ for Hamming distance on $N$ bits. Fix any real vector $T$ on the union containing the raw bits. Use the extended vector $`b=(1,T)`$. Suppose $`H-a`$, for **any** admissible $`a\gt0`$, has an exact payment in $s$ products with left factors $`f_i`$ on $X$ in the span of the coordinates of $b$. Coefficients may be real and unbounded. No continuation of these factors is specified.

There are at most $`\max(2,s)`$ linear forms on $b$, nonnegative on $X$, such that for each $`y\in Y`$ one form is strictly negative. They can be chosen to give the actual left readings on $X$ with zero padding if needed.

To prove this, choose arbitrary representative forms for the factors. For $`b(y)`$ in the linear span of $`b(X)`$ take any signed representation on actual rows. The weights sum to one and the raw bits combine to $y$. The [one-list test](squares.md#what-must-fail-simultaneously) forces a negative factor value, fixed for all representatives at this $y$. Equivalently the column combination of these values equals $`-a`$.

For all remaining columns choose **one** linear form $l$ vanishing on $`b(X)`$ and nonzero at each remaining $`b(y)`$. Each forbidden equality cuts out a proper hyperplane of the annihilator, and finitely many cannot cover a real vector space. Add $`K l`$ to the first form and subtract it from the second, padding with zeros to have two forms. Choose $K$ large enough that $`K|l(b(y))|`$ exceeds both original values at every remaining column. This covers every such column without changing any row reading or earlier test. If there are no such columns take $`l=0`$.

This necessity also follows from excluding **all** exact signed reaches with nonnegative readings on all rows without a norm bound. Such unrestricted exclusion is stronger than excluding only the bounded witnesses on the designated set in [the assigned criterion](https://github.com/amcnamara/research-complexity/blob/3b39d10be21ed8f3940d6f9fa442eee835282831/programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-adversary-canonical/criterion.md). The criterion's converse may introduce new readings. It need not preserve a particular observation span.

## Turning a cover into one payment

Let $T$ now have $t$ binary taps, available at both ends of one network of $g$ binary Boolean gates on the raw bits. The raw bits may be taps themselves. Suppose there are $s$ affine forms

```math
 q_j(z)=b_j+\sum_{i=1}^t A_{ji} T_i(z),\qquad q_j|_X\ge0,\qquad
                  \min_j q_j(y)\le-1\quad(y\in Y).              \qquad (6)
```

Finiteness allows margin one by rescaling. Take $`B\ge\max(1,\max_{ji}|A_{ji}|)`$. For each column choose a violated index $j$ once, with value at most $`-1`$. Using $`u=T_i(x)`$, $`v=T_i(y)`$, $`A=A_{ji}`$ gives

```math
          u((1-v)(B-A))+(1-u)(v(B+A))
                  =B(u-v)^2-A(u-v).                           \qquad (7)
```

Both products are nonnegative with the same row indicators across all choices of $j$. Sum (7), add $`q_j(x)`$ via $s$ column indicators and add the constant-row product $`-q_j(y)-1`$. This pays $`B H_T-1`$ with $`2t+s+1`$ products, where $`H_T`$ is distance on the taps.

As in [the reverse gate identity](../cc-reflect-features/payment.md#pay-the-network-once), seed one unit per tap, propagate the output demand to both input ports at every gate in reverse order, and take $`P=\max(1,t)2^g`$. Each tap has at most $`2^g`$ paths back to sources, so $P$ covers every raw demand. For the mismatch $`d_i`$ of each wire and accumulated demand $`c_i`$, the raw remainders $`(1-c_i/P)d_i`$ and gate terms $`c_i(d_p+d_q-d_i)/P`$ with input ports $`p,q`$ sum to $`H-H_T/P`$. Each raw remainder uses two orientations. Four indicators of the row port pair suffice per gate. This is valid also for repeated wires and constants. Adding the previous payment divided by $`BP`$ proves

```math
 H-\frac{1}{BP}\quad\text{costs at most}\quad 2N+4g+2t+s+1
                      \quad\text{nonnegative products}.         \qquad (8)
```

All left readings belong to the span of the constant, raw bits, taps and indicators of the gate input pairs. **If those indicators already belong to the prescribed span**, the whole payment stays in it. Otherwise their inclusion is a real enlargement. This last qualification matters even if an arbitrary answer bit would give a one-test cover. Adding a constant product gives every smaller positive decrease. A specific larger decrease needs its own payment. No lower bound at one shift transfers here to the optimized price.

There is also a direct lift with $`2N+4g+s`$ inequalities. Use the input cube, at most four graph inequalities per gate and (6) with left sides constrained nonnegative. Use the convex hull of the four gate triples in dimension three, with equations for its affine hull. This description has at most four facets and fixes every gate at binary inputs.

## Precision and limits

For existence with binary taps, $`O(t\log(2t))`$ bits per cover coefficient suffice when $`t\ge1`$. Assign the violated columns to forms and impose only their margin-one constraints and validity on $X$. Split each coefficient including the constant into positive and negative parts. A feasible system so obtained has a vertex, for instance by minimizing the sum of parts and taking an extreme point of the bounded minimizers. Take independent tight constraints. Their entries and right sides lie in $`\{0,\pm1\}`$. Cramer's rule and the factorial bound for determinants, clearing one denominator per form, give the stated bits. This reselects a cover. Keeping the original real left values can require different precision. Finding these coefficients or the network uniformly is extra work.

Given a generated integer cover and network, demands, $P$, the products and column choices can be generated with work polynomial in their description and coefficient bits. The shift uses $`O(g+\log(2t)+\log(2B))`$ bits for integer $B$. Terms (7) explain why there is no need to compute a Boolean sign of the final affine combination at the row end. This saves the prescribed observation condition in applications where computing the final signs would go outside it.

[Cover checks in Lean](Covers.lean) prove the opposite perturbation step, the oriented identity with signs, the summation with the chosen margin and the integer guard implication for testing hidden layouts. At trust zero the four declarations use only `propext`, `Classical.choice` and `Quot.sound`. The vector space, size, circuit, lift and precision arguments are by hand.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-reflect-extension
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Covers.lean")
```
