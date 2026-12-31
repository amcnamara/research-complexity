# When the positive tree alone supplies enough signals

There is a second way to exploit cheap **positive** readings. It can discard the whole negative tree, including one whose cost would swamp the saving in [the two-tree test](inherit.md). The final readout in this rule is a signed linear combination of available intermediate signals. This is a permissible redesign in the [sprint](../../../../SPRINT.md). It need not have the original two-tree form over the old prefix.

## A criterion from successive mask splits

Start with the whole real price space of dimension $d$ as one cone. Use one legal topological order of the paid hinges, with all affine bypasses homogenized as in [the model](pair.md). For hinge $`y_i=[g_i]_+`$ subdivide every current full cone into the two weak signs of $`g_i`$, retaining only full-dimensional pieces. The gap is linear on each old cone. The induced subdivisions agree on common faces by continuity. Take all faces to get the successive fans $`\mathcal F_i`$, allowing lineality. Use **only** the splits from the actual gates. Inserting an artificial cut along the next gap in advance would invalidate the count below.

Let $`L_i`$ be the space of continuous functions linear on each cone of $`\mathcal F_i`$, and $`W_i`$ the span of raw linear functions and the first $i$ hinge functions. Both start with dimension $d$, and $`W_i\subseteq L_i`$. A split occurs on a full old cone if the gap takes both strict signs in its interior.

Form a graph at step $i$ on just the split old cones. Join two sharing a facet on whose relative interior the gap takes **both** strict signs. Write $`c_i`$ for its component count, zero if there is no split. Then

```math
 \dim L_i-\dim L_{i-1}\le c_i,\qquad
 0\le\dim L_l-\dim W_l\le \sum_{i=1}^l c_i-(\dim W_l-d).                \qquad (12)
```

To prove this, take any $`f\in L_i`$. On the two halves of a split cone $K$, let $`f_+,f_-`$ denote its linear forms. By continuity their difference vanishes on a relatively open part of the zero hyperplane of the old gap form $`g_K`$. Therefore

```math
                    f_+-f_-=\theta_K g_K
```

for a unique scalar. For a link through a shared facet, the two positive forms on the neighboring cones agree on its linear span since they agree on a relatively open subset there. The two negative forms also agree on that span. The two gap forms agree there and their common restriction is nonzero. Subtraction gives equal $`\theta`$ on the two cones. The linear map recording these coefficients is constant across each connected component and has kernel $`L_{i-1}`$. This proves (12). The paid hinge itself has coefficient one on every split cone.

**Deletion rule.** If every $`c_i\le1`$ then $`W_l=L_l`$. At a split subtract the common coefficient times the hinge and continue with a function linear on the previous fan. At a step with no split there is nothing to subtract. [Jumps.lean](Jumps.lean) verifies the linear elimination given the stated jump map, its kernel implication and the link equalities. It uses a linear extension of the map from $`L_i`$ to the final finite-dimensional function space, available by extending a basis. The same rule works for a particular target if every encountered residual has a common coefficient, even with disconnected graphs. Failure of that greedy subtraction alone does not prove nonmembership, since hinges with no split can also be used. Exact membership is a linear test on all the final cones.

## Application to a cut

Pay for a retained part and a binary tree taking the maximum of $u$ of its readings. It suffices that each full-dimensional region where a given reading wins **within an old mask** has a single target word winning throughout it. This is the positive refinement test of [the pair proof](pair.md#a-complete-test-when-the-negative-size-is-free), and holds for every actual pair $`h=A-B`$. The new masks record all comparisons in the positive tree. On each one the output equals some fixed positive leaf, so the target is linear there. Hence $`h\in L_l`$.

When the rule above passes, read the target from $`W_l`$ by a free signed combination. The comparisons providing the whole positive tree are paid, including any that cease to serve their original consumer. At a child with compressed prefix cost $r$ this gives

```math
                         M'\le r+u-1 .                                  \qquad (13)
```

One may further substitute exact dependencies in this new list. The rule applies even if no affordable negative tree was supplied. Conversely a genuine minimum of size $M$ and a genuine prefix of cost $p$ obey a restriction on **every** positive refinement and **every** ordering of its positive tree. If $`p+u-1\lt M`$, one must have $`h_m\notin W_l`$ and hence $`\dim L_l-\dim W_l\ge1`$. Some comparison must have at least two components. More quantitatively, for an actual pair of excess $`e=p+u+v-2-M`$, one has $`\dim W_l-d\ge p+u-1-e`$, since retaining this span at its rank cost would still allow the old negative tree at cost $`v-1`$. With $`e\lt v-1`$ this gives

```math
          \sum_{i:\,c_i\ge2}(c_i-1)
                  \ge 1+\#\{i:c_i=0\}-e .                               \qquad (14)
```

The analogous child test uses the actual child fan. A path connecting two pieces in a parent can leave the region incident to the exposing center. No connectivity hypothesis is silently passed to the child.

## Why ordinary convex decomposition can lose this cost

On a common fan, the functions admitting finite maxima of retained readings are exactly those convex on each prefix mask, by the support and penalty proof in [pair.md](pair.md). Their lineality space, consisting of functions for which both signs are admissible, is $L$ of that prefix. The functions available as **one** reading are only $W$. Quotienting by all of $L$ can erase a real comparison cost.

For example, in [the grid](grid.md), take $`z=d(w)`$. The one positive leaf $F$ is linear on the prefix masks. It is the sum of two globally convex functions $`h_m`$ and $`|d|`$, so both are linear on every mask. Neither is in $W$. Otherwise $`F-|d|`$ or the direct reading would give a one-leaf cover, contrary to the grid count. Thus the gap in (12) is real even for a supplied graph of asymptotically minimum relative cost. The argument also forces a disconnected split on the stated child prefix. It makes no claim that such splits necessarily persist in an exact minimum under every short restriction.
