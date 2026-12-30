# Extra subdivisions can reveal everything

The raw counts in [the slice test](levels.md) can be large for reasons unrelated to representing the comparisons. Here is an adverse perturbation of **any** valid wall polytope or sum on the independent box. The added cost is $O(D\log D)$, even at tiny positive contrast. The perturbation can also be applied just to the [uniform incidence realization](incidence.md), with the same counting order for the entire lift there. In that version the weight subdivisions still use the independent dummy coordinates, while the payment tests below use the uniform weights of the realization. The full independent family may have expensive initial lifts.

## Independent weight intervals

Use the consecutive-integer parabola polygon of [Bogomolov, Fiorini, Maksimenko and Pashkovich v2, Lemma 1](https://arxiv.org/pdf/1401.8138v2#page=3), based on [Kaibel and Pashkovich, Proposition 2 and Corollary 1](https://arxiv.org/pdf/1011.3597#page=5). Here is the power-of-two case. Start at $(0,0)$. From the hull of $(j,j^2)$ for $`0\le j\lt M`$, set $c=2M-1$, and take
```math
             (x,y)+s(1,c),\qquad 0\le s\le c-2x
```
for all $(x,y)$ in that hull. The second endpoint is an affine image sending the listed points to the points indexed by $c-j$. The whole image is convex, contains both endpoint hulls and is contained in their convex hull. Thus two more inequalities double the number of points.

For any weight coordinate, map its interval affinely onto $[-1/2,L-1/2]$ for $L=2^k$, writing the homogeneous linear form for this value as $u$. Add to the wall polytope a linear image of the $L$-point polygon with evaluations $2ju-j^2\lambda$. At unit scale the $L$ open intervals of length one in the new coordinate have different unique winners. Add one such summand per weight. These summands alone require at most $2kpq$ inequalities, with no coefficient-size restriction in the model. Every parent has interior prices in every product of open intervals, and no single patch can serve two different products. Indeed any decomposition of a maximizing sum point into summands must maximize each separately. Thus one can obtain $`J_F\ge L^{pq}`$ simultaneously for every parent at this cost. For polynomial $L$ this fits the counting order.

## Simultaneous selector choices at a fixed matrix

For **one** parent as in [the fractional tests](patches.md), fix half splits in the two end blocks of every subset choice. Take the small positive amounts at $\star$ even smaller if needed, so their sum is less than one eighth the minimum edge weight over the box. Let $d_i(a)$ denote the total at label $a$ after subtracting payments from earlier blocks. For each ordinary left label add a segment comparing
```math
               d_i(a)\quad\text{with}\quad\space
               X_{ay}+\tfrac12\sum_{j\in R} X_{aj}.
```
At a subset choice the first is smaller exactly when $a\in A_i$. Such a label gets half its edge to $y$ and nothing else internally. An excluded label gets at least the whole sum to $R$ and the edge to $y$. At $\star$ the first is larger for all labels. To distinguish $\star$ from the empty subset use one more segment comparing
```math
              d_i(x)\quad\text{with}\quad\space
               \sum_{j\in R\cup\{y\}} X_{xj}+X_{xz}/4 .
```
At every subset choice $x$ gets half of $`X_{xz}`$ in addition to the displayed sum over $j$. At $\star$ the payment from $z$ is strictly below $`X_{xz}/4`$ and the other payments are at most the displayed sum. Thus the smaller side indicates $\star$. This costs $2t_0(p_0+1)$ inequalities. At any one ordinary weight matrix, every patch serving a sampled price now identifies $A$ exactly. It forces at least $`(1+2^{p_0})^{t_0}`$ different patches over the sample and conditional patch entropy at least $t_0(1+p_0/2)\ln 2$.

## What the perturbation leaves unchanged

Minkowski addition preserves all required bends, by adding a fixed maximizing point to each original optimal segment. For an actual identity add the same summands on both sides. For a common table, append their ordinary slack factors, choosing for each enlarged translation one fixed decomposition into the old translation and a point of the added sum. Equality holds at every price with these same columns.

For the product lift retain the old optimal multipliers and append multipliers from the extra summands. Every old comparison certificate (27) still works on exactly its former group by appending zeros to the dictionary. Thus the **best grouped** version can ignore all this extra information. Both large bare counts can be bought together without making the original representation problem any easier. This explains why a lower bound on the number of patches forced in a cheap representation is useful only with an additional restriction on achievable subdivisions or on how much their dictionaries have to change.
