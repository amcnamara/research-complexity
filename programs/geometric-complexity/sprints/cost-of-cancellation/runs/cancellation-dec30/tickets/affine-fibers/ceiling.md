# A common matching order attains the product count scale

The degree dependence in (3) of [the bound](bound.md#the-product-dimension-bound) cannot be removed just by requiring a common graph and order, even when the maximizing matching for each tested mask is unique. The conclusion here is about the counting method. It supplies no affine copy of a correlation polytope.

## One bipartite graph

Use the $2p$ terminals of $K_{p,p}$ with no interior. Index both sides from zero through $p-1$, with one variable per edge and a single weight $p^2-ij$ on edge $(i,j)$. For a fixed $c$ keep the endpoints of **any** subset of the anti-diagonal $i+j=c$. Its edges give the unique maximum on that mask. Indeed every edge has positive weight, so any maximum covers both retained sides. For $i\lt i'$ and $j\lt j'$ exchanging the increasing pair for the decreasing pair gains $(i'-i)(j'-j)$. The only optimum pairs the sorted retained sides in opposite order. Include the empty mask with Pfaffian one.

Thus every subset of each anti-diagonal occurs as a leading exponent vector, in edge coordinates. With $h$ repetitions for each of the $2p-1$ anti-diagonals, the sums contain the full integer box

```math
\{0,\ldots,h\}^{p^2},\qquad k=h(2p-1).
```

To see this, at repetition $j$ take exactly the edges of the current anti-diagonal whose desired counts are at least $j$. Each anti-diagonal receives the same number of slots, and empty choices pad the sums. The products therefore span dimension at least $(h+1)^{p^2}$ by distinct leading monomials. Their log dimension is $\Theta(p^2\log(1+k/p))$ for $h\ge1$ by the polynomial degree bound with $p^2$ variables and degree at most $kp$.

In particular $h=\lceil\log_2 p\rceil$ rules out a general $O(p^2)$ log dimension for $k=\Theta(p\log p)$. Even at $h=\lceil\sqrt{\log_2 p}\rceil$ the logarithmic gain is of order $\log\log p$. The common order and the requirement that row-pair indicators be genuine matching edges are both present. The competing masks here can have different optimum values.

## If equality of primary values is required

There is a separate consequence of the [earlier diagonal construction](https://github.com/amcnamara/research-complexity/blob/774f1f618a4dec756da3bc0e5401cca787bb3506/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/aggregate-faces/diagonals.md#the-few-quantities-needed-about-a-matching), conditional on that author argument. For a power of two $p$ take $m=1100p$ and all $m$ thirds. Pull the aggregate price back to individual coordinates. Use its **fixing face**, before the final height and rank scores. Its claimed generators are the empty matching and all subsets on individual anti-diagonals, with their unique completions.

The fixed bits determine both occupied endpoint sets and the common index sum through the vacancy and selector signals. Hence every winning bit slice gives just one array, including at the empty choice. The leading exponent argument for (2) now applies directly with the fixing normal as $W$ and array projection as readout. The same integer box of sums survives, using $r=1100p$ and a common maximum value. Only this strengthened example uses the earlier construction. Neither the bipartite test nor the [superlinear lower bound](bound.md) requires it.

The array readout misses the main hypothesis. Its projected hull is the convex hull of $2p-1$ coordinate cubes. For example it has a formulation with weights $\lambda_c\ge0$ summing to one and $0\le M_{ij}\le\lambda_{i+j}$, by rescaling each nonzero block into its cube. This uses $O(p^2)$ inequalities. Large product dimension alone does not imply a hard target. To go further one could require the same readout to recover all pair products for every combination of anchors and payloads, and test whether this forces fewer independent sums than the diagonal example allows.

[checks.py](checks.py) compares all partial matchings against the claimed unique optimum on 188 masks counted with their anti-diagonal indices at side six. At side two, three repetitions per anti-diagonal produce all 256 count vectors in the box.
