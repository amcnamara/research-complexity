# A convex outer polytope with an all-price identity

The positive bound in [the neighborhood proof](neighborhoods.md) survives an extra condition. In the **same original display** there is a polytope $T\supseteq P$ and a pair of polytopes $R,Q$ such that

```math
T+Q=R,\qquad \mathrm{xc}(R)=O(D\log D),\qquad
F_T(w)=F_P(w)\quad (w\in\mathcal W).
```

Consequently $`h_R-h_Q`$ is a convex support function everywhere and matches the true support and all ties on the full open sets. The global identity is for $T$. For example, the low box below includes array points that violate matching constraints.

## Extending the price response

Use the notation of [the array](array.md). Include in $T$ the low box $J$ for all wrong columns. For each prepared $S$ of size $k$, let $`u_S`$ be its actual integer tag. Over $`M=\mathbf1_S`$ put the actual point and two more points. Their height and tag pairs are

```math
(H(k),u_S),\qquad
\left(H(k)-\frac{u_S-4k}{2m},4k\right),\qquad
\left(H(k)-\frac{m-u_S}{2m},m\right).
```

Include empty once, with $`k=u_S=0`$, and take the convex hull of everything. The inequalities $`4k\le u_S\le m`$ ensure both new heights are between $H(k)-1/2$ and $H(k)$. At $\gamma\le0$ the point with the same array and tag in $J$ at height $-C$ weakly dominates each point of these triples. So $`h_T=h_J`$ there.

For $\gamma\gt0$ let

```math
\delta=\frac{\gamma}{2m},\qquad
\eta=\max(-\delta,\min(\delta,\mu)),\qquad
\beta=4\min(0,\mu-\eta),\qquad
b=m\max(0,\mu-\eta).
```

Taking the best of the three points over $S$ gives exactly

```math
\gamma H(k)-\sum_{e\in S} z_e + \beta k + b + \eta u_S.             \qquad (1)
```

Indeed the low-tag point gains $`(4k-u_S)(\mu+\delta)`$ over the actual point and the high-tag point gains $`(m-u_S)(\mu-\delta)`$. Between the cutoffs neither gains, below them the low-tag point wins and above them the high-tag point wins. Equal tags merely duplicate the actual point.

On $`2m|\mu|\lt\gamma`$ every extra point distinct from its actual point loses strictly to it. On the empty side of $\mathcal W$, all points over a nonempty $S$ score at most $`s_{c,k}+4k\mu\lt0`$, and the only maximizing point over empty is the true one. The wrong-column box loses strictly in both sets by the original bound. Hence $T$ contains $P$ and exposes precisely its faces there.

## Why a single small refinement works globally

For arbitrary $z$ the maximum of (1) over **all** prepared subsets is obtained by considering the prefixes in any one sorted order on each diagonal. To see this, hold $\beta,b$ fixed and replace $\eta$ by a real $t$ with $`2m|t|\lt\gamma`$. This amounts to shifting every array price by $-\beta$ and adding the same constant $b$ to all scores, including empty. The single-entry deletion and addition inequalities of [the neighborhood argument](neighborhoods.md) apply without any box restriction among the prepared points. They force every winning set to be a sorted prefix. Both finite maxima, over all subsets and over the fixed prefixes, are continuous in $t$. This proves equality also at $t=\pm\delta$, even if other sets tie there. We only use equality of support values at this step.

Sort on each diagonal and compute the following scores by linear operations and maxima.

* For each of the $d$ nonempty prefixes take $`s_{c,k}+\beta k+b`$.
* For empty take $b$.
* Include $`h_J(w)=\sum_e\max(-z_e,0)+\max(-C\gamma,-B\gamma)+m\max(0,\mu)`$.

Use [the comparison lemma](refinement.md) on this list with spacing $\eta$ and shift bound $m$. Include the sign comparison for $\gamma$. For negative $\gamma$ the same formulas for the wires may be kept, since then only $`h_J`$ is needed. On each whole vertex normal cone of the resulting $K$, a weak order on each diagonal is fixed. Thus the tags of its prefixes are fixed. Each is an integer between zero and $m$, and the extra score $`h_J`$ has shift zero. The lemma orders these shifted scores weakly throughout the cone. A fixed score realizes the maximum on the cone by the relative-interior argument. On the nonnegative $\gamma$ side it gives $`h_T`$ by (1) and continuity, including at $\gamma=0$ where $\eta=0$ and $J$ dominates. On the nonpositive side $`h_J`$ suffices.

It follows that $`h_T`$ is linear on every such cone. Any vertex of $T$ winning at a relative interior price of that cone then wins throughout, since the nonnegative linear deficit vanishes there. Apply [the scaled comparison](refinement.md) with the target $T$ and **all prices**. This gives $R=aK=T+Q$ by support equality everywhere. The lists use $d+2$ scores with $m=\Theta(p)$, so the graph has $O(d\log p)$ physical maxima and the positive lift has at most twice that many inequalities. This argument chooses no negative point separately by price. The convex hull of the translated vertices described in that comparison is fixed before any prices arrive.

The positive fan and its lift before scaling are independent of the actual tag table. One can even take a common scale for any finite set of such tables by taking the largest sufficient bound. The negative polytopes may be different. No bound of this order on their descriptions is implied.
