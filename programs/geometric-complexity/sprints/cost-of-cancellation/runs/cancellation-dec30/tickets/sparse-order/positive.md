# Counting facets of a single projection after addition

Assume the [mixed mask and exact exposure](order.md). For **every** identity of nonempty real polytopes $P+Q=R$ and any polyhedron mapping affinely onto $R$ with $b$ inequalities and free equations, set $K=tm$ and $\varphi=(1+\sqrt5)/2$. Then

```math
 (m!)^t\ \le\ \min\left\{\binom b{\lfloor b/2\rfloor},
 \ \frac{2\varphi^{b+1}}{K+1}\binom bK\right\}.
```

The first bound reproduces the [antichain estimate](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/sparse-count/count.md). The second uses the upper bound theorem for **faces** and saves a factor $K+1$ in the exact version of the [region estimate](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/sparse-count/regions.md). Both historical sources are at `3fd99ebb189017c28d3c74b81a08be85f2eaead3`. The second argument needs neither perturbed price regions nor a section lemma. It makes no claim about noisy or sampled values. A common addition and a fresh choice of both terms are allowed. No inequality count on $Q$ is assumed.

## One projection with many facets

Write the order prices as $w_a=w_0+\sum_{ij}c_{ij}(a)E_{ij}$, where $E_{ij}$ selects the reader product between selector $i$ and payload $j$, and $c_{ij}(a)=1-2a_i(j)$. All orders have the same $w_0$, including the multiplier $m^2+2$ on the primary exposure. Use the fixed linear map

```math
 Lz=((E_{ij}z)_{ij},w_0 z)\in\mathbb R^{K+1}.
```

For each order the $L$-images of the winners have cross coordinates zero and the successive nonempty prefix indicators in each of the $t$ separate rows. Their differences span $\mathbb R^K$ by subtracting consecutive prefixes. They all lie on the supporting hyperplane of normal $(c(a),1)$. There is a strict loser, for instance the consistent empty configuration. Hence $LP$ is full dimensional and these witnesses span a facet. The $t$ empty prefixes coincide in this projection. Counting them as separate dimensions would give the wrong rank.

At each such normal add any maximizing point of $LQ$. The translated witnesses still span a facet of $LR=LP+LQ$, since a sum maximizes exactly when its summands do. The last entry one fixes the scale of the outward normal, so different lists give distinct facets of this *same* image. This argument is the ordinary exposed-face rule of [Hertrich and Loho, Lemma 4.4, v4](https://arxiv.org/pdf/2411.03006v4#page=14). It allows changing the optimizer of $Q$ and all ties. The independent orders are from the [supervisor construction](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2`. Compare the one-chain triangular heights in [Castillo and Ferroni, Theorem 3.1, August v1](https://arxiv.org/pdf/2608.27247v1#page=6).

## Charge the original lift

Compose the affine projection of the positive lift with $L$. Over each facet take any preimage of a relative-interior point of that facet. Its image lies on no other facet. If the tight set of one such preimage were contained in another's, a short step from the first away from the second would preserve every equality and tight inequality. The other inequalities remain feasible by strict slack and finiteness. The first facet price strictly increases, a contradiction. The tight sets are incomparable. A random permutation of $b$ rows has any specified set of size $j$ as an initial set with probability $1/\binom bj$, and contains at most one of these sets as a prefix. This gives the first bound, including for unbounded fibers.

For the sharper estimate remove lineality in the lift's affine hull by taking a complementary slice. Boundedness of $LR$ forces lineality to project to zero. The slack map on the slice is injective. Choose one preimage of every vertex of $LR$ there and add one inequality bounding the sum of nonnegative slacks above by a constant larger than every chosen sum. This retains the entire image by convexity. The slice is now bounded by injectivity. Write $d$ for its affine dimension and $F$ for its number of facets, so $K+1\le d\le b$ and $F\le b+1$.

Each projected facet is the image of an exposed face upstairs. That face contains a face of dimension $K$ projecting with dimension $K$. Indeed if the face has higher dimension, take a nonzero direction in its direction space projecting to zero. The fiber line at any of its points meets its relative boundary by boundedness. Its facets therefore cover the image under projection. Some facet has full image dimension since a finite union of lower-dimensional sets in proper affine subspaces cannot cover a relative open set. Descend until dimension $K$. Distinct projected facets cannot use the same face of dimension $K$, since their intersection has dimension less than $K$.

By [McMullen's upper bound theorem](https://doi.org/10.1112/S0025579300002850), dualized, the count of faces of dimension $K$ is at most that of the dual of a cyclic polytope of dimension $d$ on $F$ vertices. Only this comparator needs to be simple. Each of its vertices lies in $\binom dK$ faces of dimension $K$, and each such face has at least $K+1$ vertices. Its vertex count is

```math
 \binom{F-\lfloor(d+1)/2\rfloor}{F-d}
 +\binom{F-\lfloor(d+2)/2\rfloor}{F-d}
 \ \le\ 2\varphi^F .
```

See [Burton, `2, Theorem 2.3](https://arxiv.org/pdf/1004.2605#page=9). Using complementary lower indices, each binomial $\binom uv$ has $u+v\le F$ and is at most $\varphi^{u+v}$ by Pascal's rule. Counting incidences proves the second bound. [Goucha, Gouveia and Silva, `2 and Corollary 2.7, v2](https://arxiv.org/pdf/1610.09868v2#page=6) already give the golden-ratio asymptotics for vertex counting. Here the order information lives on projected facets.

For balanced $t,m$, write $X=t\log_2(m!)$. If $b\ge X/\log_2\varphi$ the claimed leading order already follows. Otherwise $b/K=O(\log n)$, so $\log_2\binom bK\le K\log_2(eb/K)=O(K\log\log n)$, with $e$ here Euler's number. Since $X=(1/4+o(1))n^2\log_2 n$, the balanced lower bound is

```math
 b\ge\left(\frac{1}{4\log_2\varphi}-o(1)\right)n^2\log_2 n
  =\left(\frac{1}{72\log_2\varphi}-o(1)\right)D\log_2 D,\qquad D=9N+1 .
```

The old ordinary lift and the old path evaluation have separate proofs. No simulation of arbitrary positive lifts by shallow signed networks appears here. The bound is on inequalities for an exact identity. Equality of scalar answers at only the listed prices need not preserve any of the facet dimensions. The estimate also says nothing comparable about the negative lift alone, since $Q$ can be a point. This is a hand argument using the established upper bound theorem. Independent review and priority remain open.
