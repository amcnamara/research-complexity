# Positive tests for both tails in the original order

**Candidate · circuit.** Fix the [host, charges and physical costs](plateaus.md#fixed-decision-and-quantifiers). Take the actual $`O(P^6)`$ [reviewed width-seven decision](../l3-review-windows/review.md) at `1f42985a23d9f3b842688c7f2759ab1c7040c197`, with all selector flags and all other computations left in place. Its order is

```math
                p=\lfloor R/7\rfloor,\qquad
                R=\sum_g\dim S_g .
```

Here $`S_g`$ is the affine hull over the binary field of all boundary strings on crossing edges that have an internal extension at group $g$. Use the given 64-cycle grouping, or any fixed bounded grouping for the cut lemma. A missing list contributes dimension zero. The circuit tests nonemptiness separately. Its actual word follows from the one-hot binary search with unused leaves above the last rank. Choose the increasing implementation scoring empty lists this way throughout. This requires no new NOT. The [review](../l3-review-windows/review.md) gives $`k\le\lceil\ell\rceil-17`$ on the specified grouping.

## Clipping local affine tests with varying exterior rank

Let $`J\ge1`$, $`G=1+\log_2 J=o(\ell)`$, and $`t=O(\ell J^\gamma)`$ for fixed $`\gamma`$. Consider a collection of predicates. Each reads at most $t$ of the **whole group hulls**. On nonempty hulls it is monotone under inclusion in each position, and has ordinary signed circuit size polynomial in $t+1$ in the constant-size descriptions of the hulls. It must work on independent affine subspaces there. These conditions allow shared and overlapping scopes, without a promised partition of the input or a description of its current support. Let $F$ be any positive DAG over the answers and positive raw tests.

For a sufficiently small fixed $`c\gt0`$, all consecutive label intervals $[l,h]$ of length up to

```math
               w=\lfloor c\ell/G\rfloor
```

admit positive answers that agree with $F$ inside, are zero below and one above, on all words with nonempty lists. Set $F=0$ on any empty list, and enforce the same clipping on these words too. In particular if $F$ is correct on $`A\subseteq U,C\subseteq V`$, these are actual tests accepting $`A_{p\ge l}`$ and rejecting $`C_{p\le h}`$. No assumption on the truth of $F$ off those two sets is needed. If $q$ counts local predicates and $a$ counts binary gates of the final DAG and positive raw tests, the **joint** price is

```math
                     O\big((1+q+a)P^2\big) .                       \qquad (4)
```

This includes all starts and all shorter lengths. In particular $`q+a=O(P^4)`$ gives $`O(P^6)`$ positive gates. No output-slice equality flag, signed circuit or input complement is provided for free.

### Proof of the price

On nonempty hulls use as local description the bits $`[S_g\not\subseteq H]`$ over all affine hyperplanes $H$ at that group. Their opposites specify the defining equations by basis extension. These bits, membership and all dimension thresholds have bounded positive implementations by enumerating points and affinely independent subsets at each bounded group.

Write $r$ for rank in the local scope and $f$ for a local predicate. Compute all cuts of $r+u f$ for $`1\le u\le 7w`$. For a cut at $j$ only $`j-u\le r\le j-1`$ needs the signed computation. More generally build a positive simulation exact on nonempty lists at $`A\le r\le A+u-1`$, where $A$ is any required integer start. Use the lower threshold as a mask and force one at rank at least $A+u$. Require nonemptiness locally even on that upper branch. At width zero use nonemptiness and the lower threshold alone. Maintain both gate polarities through the signed circuit by duality, pushing signs to description literals. Replace the opposite of $`[S_g\not\subseteq H]`$ by the simulation at width $u-1$ and the same $A$, intersecting $`S_g`$ with $H$.

On true words, each needed true opposite leaves the hull unchanged, so its substitute returns one by induction or upper overflow. On false words, each false opposite restricts to the empty set or lowers dimension, preserves falsity on nonempty restrictions and stays below the new overflow. Its substitute returns zero, including when rank falls below $A$. The positive DAG of literals gives the two required bounds. At the root $A=j-u$ this computes the exact cut on every nonempty input by the guards. A nonpositive threshold or an out-of-range upper threshold causes no difficulty.

Share by the set of intersected hyperplanes, remaining width and start. Multiple intersections with the same hyperplane are harmless. The point flags after intersection are positive and local. For a constant $C$ with $`Ct\le C'\ell J^\gamma`$ the number of sets is at most $`\sum_{i\le 7w}\binom{Ct}{i}`$, increasing the universe to $`\lceil C'\ell J^\gamma\rceil`$ if needed. Its logarithm is at most

```math
 \frac{7c\ell}{G}\left(\log_2\frac{2eC'}{7c}+\log_2 G+\gamma\log_2 J\right)
 \le \ell/2
```

for small enough fixed $c$ and all sufficiently large orders. This uses the binomial sum bound below half the enlarged universe. Polynomial factors in $t+7w+1$ including all starts, widths and gate copies cost $`P^{o(1)}`$. This is the [affine intersection recursion](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/review.md#the-two-budgets) combined with [sharing by cleared sets](../l3-row-mass/growth.md#uniform-prices).

Compute all thresholds of the exterior rank $r'=R-r$ by a triangular table on **only the other groups**, in $`O(P^2)`$ gates per predicate. For every width take the OR over possible local threshold indices $j$ of

```math
                   [r+u f\ge j]\land[r'\ge z-j] .
```

Include $j=0$ and all possible positive values. This yields every cut $`[R+u f\ge z]`$ for $z=O(P+7w)$ in $`O(P(t+w+1)w)=P^{1+o(1)}`$ additional gates per predicate. For $u=7(h-l+1)$ and $z=7(h+1)$ it is exactly $f$ on the desired bin. Use the same index in all predicates. Evaluate the final positive DAG and AND with nonemptiness and $`[R\ge 7l]`$, then OR with $`[R\ge 7(h+1)]`$. There are $O(Pw)$ bins for the reviewed word, including unused labels. This proves (4). All masks are raw positive functions. Existence of a positive simulation for the inner bin alone would also suffice after these two rank guards.

### Slack is inside the comparison

There is no assumption that $r'$ agrees on a positive and negative or is determined by the local predicate. Even a fixed $r$ can coexist with a linearly varying $r'$ on the grids below. For example adding a single nonzero boundary unit against zero stars raises rank by one. A further star in the span may raise raw weight alone. On a path of more vertices than the group bound, the optional leaf of [the padding construction](plateaus.md#the-simultaneous-placement-inside-the-residual) raises **every** bounded-group rank by one, even if these partitions cut it at different edges.

One can also compute the predicates on positive projections of the hulls, for instance intersections with fixed constraints followed by linear images. The priced rank still counts the **original** spaces. An increase confined to the kernel of a projection can make the difference between the two ranks vary at each group, including in the local scope itself. The original description and cuts still work. With a new selector that instead counts the projected dimensions one must recheck the predicate hypothesis in those dimensions. A test of a discarded bit may not have such a description. For example projection of two coordinates to the first identifies the zero subspace and the span of the second unit, while membership of that unit distinguishes them.
