# Fixing ties first can still leave almost full rank

**A separate adverse test for the order of the two operations.** The [first example](slots.md) has high initial rank, but some valid slot changes reduce it to one on the array. Here is a graph on the same unrestricted target where this cannot happen. This version pays exponential overhead and requires starting from the genuine derivative with the strict choices already made.

Use the [same colors and label budget](colors.md), with $`s=m^2`$. For every sufficiently large $m$ there exists one graph of size $M$ with the following property for **all** the short complete projections of the brief.

1. Take the exact derivative at the exposing price with the given child price map.
2. Fix any collection of its tied comparisons to their slots throughout the graph, preserving the entire child scalar. Disconnected gates may be fixed as well.
3. Even a completely different graph required to supply **all the remaining comparison signals** as linear readings on all child prices costs at least $`M-O(M/m^2)`$ maxima. In particular this holds for forward compression modulo linear functions after the fixes.

Replacing the scalar computation alone is far cheaper. The order of operations and the requirement in step 3 matter. No lower bound against arbitrary redesign of the scalar follows.

## Construction

Use the notation $`a_j,B,X,Y_j,J_{ji},S_j,H`$ of [equation (3)](slots.md#a-simultaneous-identity). Change two parts of the graph.

* Use ordinary binary trees over vertex scores for all class supports, costing $`2^m-(s+1)`$ comparisons in total. This keeps each class score bounded by its true value under arbitrary further slot choices in the derivative.
* Write $`V_j=\max_{\ell\ne j}a_\ell`$, using an ordinary tree for each. Share the exact same $`V_j`$ when forming $`Y_j=[a_j-V_j]_+`$ and $`A=s^{-1}\sum_j(V_j+Y_j)`$. Each summand reconstructs the red maximum before changes. As before $`X=A-B`$.

Keep the final minimum of averages omitting one row at a time, with **uniform** weights in each average, and the uniform mean in each row. Set $`C=2^m+s^2+2s`$, $`t=C`$ columns. Take $`d_{ji}=\epsilon d_i`$ where $`d_1,\ldots,d_t`$ are distinct nonzero numbers of sum zero, for instance the first $`t-1`$ positive integers and the negative of their sum. We will choose one sufficiently small $`\epsilon\gt0`$. By (3) the result is exact for all parent prices at any such scale. Again $`st\le M\le st+C`$. All array comparisons tie at each test center.

## Uniformity over all changes of ties

Suppose failures occur for arbitrarily small positive scales, and take a sequence tending to zero. Fix $m$. Pass to a subsequence with common $k$, face $F$, strict replacements and choices of further slot fixes. These are finite data. All class trees in the true derivative use only winning words at their root, so after the additional fixes the resulting class scores are maxima over nonempty subsets of their original winners. In particular no new slope from outside $F$ enters these scores. Other comparisons above the class roots tie at the center.

Keep only the tuples of images of words in $F$. As in [the compactness argument](slots.md#independence-before-any-slot-change), these range over a compact set. Take a limit which still gives the full child. Correctness of the changed scalar passes to this limit at every price by continuity. All signals used above the class roots converge uniformly on compact price sets, by finite composition of linear maps and maxima with converging coefficients.

In the limit write $`A_*,B_*`$ for the true projected red and blue supports and $`h=\max(A_*,B_*)`$. Use unstarred letters for the altered signals. Regardless of which slots were fixed,

```math
 V_j+Y_j\in\{V_j,a_j,\max(V_j,a_j)\},\qquad
 V_j+Y_j\le A_*,\qquad B\le B_* .
```

At zero scale each array reading is one of $`0,X,[X]_+`$. Even an altered final minimum selects one of the scores omitting a row. All such scores are at most $`[X]_+`$. Consequently

```math
 h=H\le B+[X]_+=\max(A,B)\le h.
```

On the open set $`A_*\gt B_*`$ this forces $`A=h`$ and $`X\gt0`$. Every one of the $s$ reconstructions equals $h$, since each has positive weight and is at most $h$. Where $`B_*\gt A_*`$, we have $`B=h`$ and $`X\lt0`$. Both open sets exist by exclusivity. If two different rows each have a forced zero, on the red side every possible omission leaves some row strictly below $`[X]_+`$. This contradicts equality. On the blue side the same argument rules out two different rows each having a forced gap. Thus at most $`2t`$ array entries can have been fixed. This is a conclusion about the entire subsequence with the same fixes.

## Recovering the independent functions after the changes

Fix a red class $j$. Use the [exclusive edge](colors.md#applied-to-every-complete-child) for the **limiting** image tuple. At a price exposing its red and blue endpoints, every true red class other than $j$ scores strictly below $h$. In particular $`V_j\lt h`$. By approaching from the red side, all $`V_\ell+Y_\ell=h`$ at the tie. Hence $`Y_j\gt0`$. For $`\ell\ne j`$ the gap slot alone would give $`a_\ell\lt h`$ in the reconstruction. So it must be a fixed zero or a genuine hinge with $`V_\ell=h\gt a_\ell`$. In either case $`Y_\ell=0`$ on a neighborhood, and that conclusion persists along the convergent sequence by the strict gap or the fixed zero.

Choose a short compact segment in this neighborhood with endpoints in the red-only and blue-only regions. On the segment $`Y_j`$ stays positive, all other $`Y_\ell`$ stay zero, and $`X/Y_j`$ has strictly opposite signs at the endpoints. For sufficiently late terms the same conditions hold, with the ratio covering a fixed interval around zero. This works for all finitely many rows simultaneously.

Every surviving array entry in row $j$ therefore has a private slope jump after division by $`Y_j`$ and use of $`z=X/Y_j`$ on its segment. Its jump at $`-\epsilon d_i`$ is distinct from every other surviving jump in that row and from the common zero kink of the other rows. This proves independence exactly as in [the original test](slots.md#independence-before-any-slot-change), now **after** all the slot changes. Their function span modulo linear readings has dimension at least

```math
 st-2t-D_{m-k}\ge M-4t\ge M(1-4/s).
```

Each comparison increases the available dimension by at most one. Thus a sequence violating this lower bound is impossible. This proves the uniform small-scale assertion for fixed $m$, with no quantitative lower bound on margins or coefficient precision.

## Where the test ends

Retain the original, unmodified projected red and blue computations and replace the array and final minimum with one maximum of $A,B$. This supplies the scalar at cost at most $`C+1`$. It is the two-reading case of [the common child](child.md). It does not supply all remaining signals under step 3. The supplied parent has $`M\ge s2^m`$ gates whereas a single tree over its words uses $`2^m-1`$, so this example is far from minimum.

The hand proof uses positivity of the convex averages, the actual winner subsets and compactness. In the [polynomial-overhead variant](slots.md), a signed class graph with arbitrary slot fixes need not be bounded above by its true support, even when a formal slope preserves the fixed pattern. The inequality $`V_j+Y_j\le A_*`$ can fail. The formal specialization in that proof addresses the number of fixed slots alone. Extending the post-fixing rank result to a polynomial overhead would require a replacement for the missing domination. No independent or Lean check of this compactness argument is claimed.
