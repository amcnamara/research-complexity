# One finite dictionary scheme over the entire independent box

Use all the prices of [the model (1)–(3)](features.md), including all fractional assignments and all ties. Entropies use natural logarithms. For an abstract feature $\ell$ and a label $\Gamma$, record either the support of its dictionary row on the cuts or the weak order of its entries, including zero as an extra reference value. The latter records all comparisons with ties between entries of the same row. For the coarser test [of the parent](../continuous-walls/patches.md) one can first take the maximum over the omitted right label and use the same conventions. A fixed weak order with the reference fixes the support. A binary row has no additional information in its weak order. We measure the sum of the conditional entropies of these records, one per feature, separately from the entropy of the group label. Conditioning on the weights or any side information is allowed. Our upper estimates even bound sums of logs of the numbers of records.

**Author bounds.** The full family admits (3) with
```math
 \begin{aligned}
 k&=pq+2t(m-1),\\[0pt]
 \ln|\{\Gamma\}|&\le t\ln\binom{pq}{m-1},\\[0pt]
 \sum_{\ell=1}^k\ln|\{\text{weak orders at }\ell\}|
      &\le tpq\ln3+2t(m-1)\ln(pq).
 \end{aligned}                                                       \qquad (6)
```
Only binary dictionary coefficients are needed. This costs $O(D)$ additional physical inequalities starting with **any** positive representation, by (4). It does not require a width bound on the starting lift. On balanced sizes the label cost is sharp to first order for $k=o(D\log D)$ in the abstract problem. The feature count alone cannot be the cost of a positive wall lift.

## The upper facets

For one selector let $e_a,e_j$ be unit label vectors and $E$ be the set of edges. Assign each edge a positive height $`h_{aj}`$ so no signed sum on a simple cycle vanishes, for instance distinct powers of two. For any positive $X$ consider the zonotope
```math
        Z_X=\sum_{aj\in E}X_{aj}[(e_a,h_{aj}),(e_j,0)] .
```
Its projection forgetting height gives exactly the allowed endpoint totals. We use the regular zonotope subdivision from its upper facets. Here is the short geometric argument including the boundary case.

For $p,q\ge2$ the affine dimension is $m$. The projected edge differences span the zero-sum hyperplane by connectedness. Around a cycle their signed sum can give zero projection with nonzero height. For any given totals the upper endpoint of the vertical fiber therefore belongs to some facet with strictly positive last normal component. Otherwise a small vertical increase would still satisfy all facet inequalities, since inactive inequalities are strict. Work in the affine hull with fixed sum of totals.

Normalize that last component to one and denote the other coordinates by $u$. An edge is free exactly at equality in $`u_a+h_{aj}=u_j`$. These equalities cannot include a cycle. The exposed face is a translate of the sum of the free segments, with independent projections by the forest property. Being a facet, it has dimension $m-1$, so the free edges form a spanning tree. The tree determines $u$ up to an additive constant and hence the preferred end of **every** other edge, independently of $X$. On this facet the free payments are unique at any given projected totals. This proves the covering statement using only the existence of these faces.

## One choice at every price

Choose one such tree per selector at the price, breaking ties by a fixed ordering, and use that tuple as $\Gamma$. Use each $`X_{aj}`$ as a feature once. For each selector take another $2(m-1)$ features, the two actual payments for every free tree edge listed in a fixed order. For (1) use a weight feature exactly when its edge is outside the selected tree for that selector, crosses the cut and pays into it. On a tree edge use the appropriate payment feature exactly when the edge crosses and the corresponding end lies inside. This is (3) simultaneously for **every** cut. The construction uses only the observed price and fixed choices at ties.

A weight feature has three possible states per selector, free or paid to either of its ends. A payment slot has at most $pq$ possible edge identities, with its selector and side fixed. This proves (6), also for the maximum over right omissions. All choices can be made measurably, since membership in a particular tree facet is given by linear conditions on weights and totals after solving the tree equations. The scheme is an existence statement about a representation. Its dictionary entries vary with the label. It is not a fixed-column factorization of (2).

## Label lower bound at small feature count

Take $p=q$ and fix **any** positive matrix. Choose independently at each selector a uniform alternating order starting on the left, paying later endpoints. Its proper nonempty tight subsets are precisely the prefixes. Indeed inclusion of the later endpoint forces inclusion of the earlier one, and consecutive vertices of the order are adjacent. Thus the complete list of zero losses determines the entire tuple. For any common representation (3) these zeros are determined by the label and the subset of features positive at this price. Consequently for fixed weights
```math
       \mathcal H(\Gamma\mid X)+k\ln2\ge t\ln(p!q!).                    \qquad (7)
```
The inequality also holds for random positive weights independent of these orders. The same argument works on support arrays of all cuts in place of $\Gamma$. At balanced sizes the right side is $tm\ln m-O(tm)$ while the second line of (6) is at most $tm\ln m+O(tm)$. So a scheme with only $O(D)$ features can require almost the entire label entropy of this tree description. Equation (7) becomes weak if one uses the full $O(D\log D)$ budget for features. The numerical tests below address that larger regime.

The tree geometry is the usual coherent subdivision of a graphical zonotope. The accounting here concerns how the **same** $pq$ coordinates represent all selectors, how many entries can vary in each weak order, and the separation between (3) and (2).
