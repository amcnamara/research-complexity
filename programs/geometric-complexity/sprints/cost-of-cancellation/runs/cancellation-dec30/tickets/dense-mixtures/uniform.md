# The uniform bipartite control needs no addition

Use the complete bipartite price family (1) in [the variation note](variation.md), initially with all weights one. Each selector may use its own arbitrary fractional assignments. For $m=p+q$, a common table with zero summand has width $O(tm\log(2m)+1)$. The support is exact, including every original zero. For balanced $t,p,q$ this matches the counting lower bound on the all-column test. The same formula works under arbitrary rescaling of the uniform weights, with a large enough selector penalty.

Here and in [the continuous extension](histogram.md), use the following version of [Goemans, Theorem 3 and the following paragraph](https://math.mit.edu/%7Egoemans/PAPERS/permutahedron.pdf#page=4), [journal](https://doi.org/10.1007/s10107-014-0757-1). For a weakly increasing vector $u$, write $\Pi(u)$ for the convex hull of all permutations of $u$. The relation $v\in\Pi(u)$ with **both** vectors variable and $u$ increasing costs $O(m\log(2m))$ inequalities. Indeed use a sorting network of that many comparators with input $v$ and output $u$. Each comparator preserves the sum and bounds its smaller output above by each input. Reading backward, each input pair is a convex combination of the output pair and its reversal. Thus the input lies in the desired hull. Conversely the true sorting computation works on every permutation of fixed $u$, so convexity suffices. Ties cause no exception. The weak order may be reversed on both ends.

## Reduce to three permutation constraints

The hull of possible endpoint totals for a graph of unit weights is the sum of its segments joining the two endpoint units. For the complete graph on $m$ labels it is $\Pi(0,1,\ldots,m-1)$, since maximizing any linear form assigns each edge to its later end in sorted order. The support agrees at ties as well.

Let $b_L,b_R$ be the two vectors of totals for one selector. Put $c_s=(0,1,\ldots,s-1)$. The following relation is exact. Use weakly increasing witnesses $u,v$ of lengths $p,q$ and impose

```math
 b_L\in\Pi(u),\qquad b_R\in\Pi(v),\qquad
 (u+c_p,v+c_q)\in\Pi(c_m).                                      \qquad (10)
```

For true assignments one may sort each side, relabeling the graph within each part, and add the two internal complete graphs with endpoints chosen in that order. Conversely the last inclusion implies equality of the total to $pq$ after subtracting the internal contributions. Taking first $s$ and $h$ entries respectively gives

```math
 \sum_{a\le s}u_a+\sum_{j\le h}v_j
 \ge \binom{s+h}2-\binom s2-\binom h2=sh .
```

The two other inclusions imply the same inequality for the original totals on any subset with these part sizes. These are sufficient. In any direction order all labels by increasing price. The total is fixed and each initial segment has sum at least the number of internal edges. The greedy assignment to later endpoints attains all those minima simultaneously. Writing the score as largest price times the total minus the successive price gaps times the corresponding prefix totals proves the bound for every direction. Separation proves membership.

Homogenize (10) with the common edge weight and use the [price criterion](../paired-slack/cone.md) with zero summand. The price equations read the totals from the cross coordinates, and the selector penalty can be any common value strictly above the total. Requiring at least the total suffices for validity. The bound equals the penalty. This proves the width claim with equations free. For the lower bound, any two different comparison arrays have different winning sets. A prefix up through the earlier of two endpoints whose order differs separates the two at that selector. Projection of the row zero sets onto words recovers the winners when all translations are present. As in (4), there are at least $`(p+1)^{tq}`$ different arrays.

Independent perturbations can invalidate the use of sorted totals alone. With $p=q=2$ let the top left weight be $1+\delta$, $0\lt\delta\lt1$, and the others one. Take left totals $(0,1+\delta)$ and right totals $(1,2)$. Their sum is correct and the small totals together only pay one for an internal reward of $1+\delta$. Moving the extra weight to the bottom right makes **the same totals** feasible. Indeed send both edges of the first row to the right, the lower left to the left, and split the lower right with $\delta$ to the left and one to the right. In both instances all individual totals are within their incident capacities. Thus even for vanishing perturbations the location of a weight matters.

The fixed-weight endpoint description agrees with [Brugger, v2, equations (7)–(9)](https://arxiv.org/pdf/1911.01541v2#page=7) after setting the within-part weights to zero. His Theorem 3 gives a constant upper bound of four on the hyperplane separation bound for one such canonical matrix. This is a limit on a lower-bound method, not an upper bound on nonnegative rank. Formula (10) is a deduction using the extra within-part symmetry.
