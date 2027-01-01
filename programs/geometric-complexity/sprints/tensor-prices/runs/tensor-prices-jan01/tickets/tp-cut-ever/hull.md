# The cost of keeping exactly the vertices that ever win

CUT · [transfer](../../../../../../OBLIGATIONS.md) · author candidate. Use the [price projection and exact mixed table](ever.md#same-size-geometric-criterion) at `126bb52e37d2748e6324bfd6c7f5eda8439398a2`. For a polytope $Q$ write $H(Q)$ for the convex hull of every vertex winning at **any** legal mixture, including boundary ties. This is also the convex hull of the union of all the maximizing faces. For every price, the projection to pair coefficients maps the physical maximizing face onto the projected one. In particular $`\pi H(Q)=H(\pi Q)`$, even with multiple preimages or vertices projecting into higher-dimensional faces.

## A deletion with no polynomial charge in the supplied cost

On an unbounded sequence of sizes $n$ with $D=n(n+1)/2$ the following hold.

* There is a zonotope $Z$ of lift cost $O(D)$ for which the hull of all **unique** winners costs $O(D)$ but
  $`\mathrm{xc}(H(Z))\ge 2^{\Omega(D/\log D)}`$.
  Every added winner needed for this lower bound is tied on the price face where the pair 12 has probability zero.
* For **any** given physical $Q$ there is an addition $`Q'`$ with
  $`\mathrm{xc}(Q')\le\mathrm{xc}(Q)+O(D)`$ and
  $`\mathrm{xc}(H(\pi Q'))\ge 2^{\Omega(D/\log D)}`$.
  The same lower bound holds for $`H(Q')`$. Every exact joint factorization, every comparison in the ticket and every exact mixed table on $Q$ transfers with at most $O(D)$ more row functions. The addition can depend on $Q$ and uses arbitrary real coefficients.

In particular take the point body. Its full exact table has width at most $`\binom{3r}r\le 2^{O(n)}`$, by taking the mask probabilities as row factors. The first example thus beats **every fixed polynomial** in the supplied total exact cost and the size. The second permits starting even at a minimizer. This rules out charging the direct physical replacement by $H$ universally. It gives no lower bound for redesigning the witness from scratch, for the minimum $B$ or for the virtual price $V$.

## Legal prices with independent variations

Write $`r=\lfloor n/12\rfloor\ge3`$, $k=3r$, $`d=\binom k2`$, $s=d-2$. Identify vectors of coefficients with linear forms on price space. We use only actual laws on size $r$ masks, through their pair frequencies $w$ in the polytope $X$. Write

```math
 m(w)=\frac{\sum_{i\lt j} w_{ij}}{\binom r2},\qquad
 e=e_{12},\qquad p(w)=w^\top e,\qquad F=X\cap\{p=0\}.
```

All prices have $m=1$ and $`p\ge0`$. The pure prices in $F$ span $`e^\perp`$ by the [pair span argument](../tp-cut-visible/cone.md#a-price-exposing-at-most-one-edge) at `eb0da87baa87f1834d36e2746b42002511834e83`. A mask containing the pair then gives full span. The two affine hulls are exactly the spaces given by $m=1$ and, for $F$, also $p=0$.

Take $u$ the uniform mixture of all masks and $c$ in the relative interior of $F$. Then $u$ is in the relative interior of $X$ and $`p(u)\gt0`$. Let $h=m-p/p(u)$. Thus $h=1$ on $F$ and $h(u)=0$. On the space $`\{m=p=0\}`$ take a basis of linear coordinates $`t_1,\ldots,t_s`$, extended to vanish at $c,u$. These two vectors complete that space by direct sum. The forms $`e,h,t_1,\ldots,t_s`$ are a basis. Multiply the $`t_i`$ by one sufficiently large positive scalar. On the affine plane of $F$ the entire coordinate box $`[-4,4]^s`$ now lies in **any prescribed** relatively open neighborhood of $c$ in $F$. This follows by shrinking its inverse image about $c$ under the original affine isomorphism. In particular every price used below in this box is legal.

## Why just the boundary can be expensive

Take a simple graph $G$ on $`\ell\le s`$ vertices with edge set $A$. Use interval sums in pair coefficients, with the section negating the physical pair slots. Set

```math
 b_{ij}=-h-t_i-t_j,\qquad
 Z_0=\sum_{i=1}^{\ell}[0,t_i]+\sum_{ij\in A}[0,b_{ij}],\qquad
 Z=Z_0+[0,e].
```

The lift has $`2(1+\ell+|A|)`$ inequalities. Every vertex of $`e+Z_0`$ wins uniquely at some legal price. Indeed $u$ annihilates $`Z_0`$. If $y$ exposes one vertex of $`Z_0`$ strictly, use $`u+\eta(y-m(y)u)`$ with $`\eta\gt0`$ small. This price stays inside $X$ with $`p\gt0`$ and exposes exactly the corresponding upper vertex. At $p=0$ the entire $e$ interval ties. Consequently the unique-winner hull is exactly $`e+Z_0`$. The same upper bound on lift cost holds for the hull using all ties in the relative interior of $X$.

Now define a linear functional $L$ on coefficients by

```math
 L(e)=L(h)=-1,\qquad L(t_i)=0,\qquad L(b_{ij})=1.
```

The last equality follows from the first ones. A vertex of a Minkowski sum splits into vertices of its summands, since a nontrivial decomposition of any component would decompose the sum. At a winning price each component maximizes the same reading on its summand. This remains true at every tie.

We have $`L\le|A|`$ on $H(Z)$. Equality for a winning vertex forces every edge endpoint $`b_{ij}`$ and the lower endpoint of $[0,e]$. Hence $`w\in F`$, $h(w)=1$. Selecting $`t_i`$ requires $`t_i(w)\ge0`$. Selecting $`b_{ij}`$ requires $`-1-t_i(w)-t_j(w)\ge0`$. Thus the selected nodes form an independent set, even allowing every possible tie.

For every independent set $I$, prescribe $`t_i(w)=1`$ on $I$, $`t_i(w)=-3`$ on other nodes, zero on unused coordinates. Every edge scores at least one, and all node decisions are strict. The lower endpoint is legal by the tie at $p=0$. Therefore the point
$`\sum_{ij\in A}b_{ij}+\sum_{i\in I}t_i`$ is in a winning face. Subtracting the fixed edge sum and reading the first $`\ell`$ tangential coefficients maps the $L$-maximum face of $H(Z)$ **onto** the independent set polytope of $G$. Convex combinations at this maximum use only maximizing vertices of the generating list.

The sole external lower bound is [Göös, Jain and Watson, v1, 24 April 2016, p. 3, Theorem 1 and the following sentence](https://arxiv.org/pdf/1604.07062v1#page=3) ([journal](https://doi.org/10.1137/16M109884X)). There are bounded-degree graphs of unbounded order $`\ell`$ whose independent set polytopes have extension complexity $`2^{\Omega(\ell/\log\ell)}`$. Use the least $`r\ge3`$ giving $`d-2\ge\ell`$ and take $n=12r$. Along this sequence $`\ell=\Theta(d)=\Theta(D)`$. Faces add only equations to lifts, and affine images are free. Even if the lower bound counts only bounded extensions, one more inequality suffices here. Quotient out lineality of a given lift, which the bounded output kills, and cap the sum of its nonnegative slacks high enough to retain a fixed preimage of each output vertex. Any remaining recession vector must fix every slack and hence be zero. This proves the first assertion.

## An arbitrary preexisting body

Put $`P=\pi Q`$. Choose $c$ above avoiding all equality hyperplanes between vertices of $P$ whose difference is outside $`\mathbb R e`$. This is possible by the span of $F$. On a relatively open neighborhood in $F$ the old maximizing face is fixed. Indeed all old strict gaps persist and ties at $c$ are between vertices differing by multiples of $e$. This fixed face is a point or a segment parallel to $e$. Let $`q_*`$ be its **unique** maximizer of $L$, using $L(e)=-1$. Choose the coordinate scale so that the box lies in this neighborhood.

Adjoin two more segments per tangential coordinate. Write

```math
 \begin{aligned}
 g_i^\pm &=4h\pm t_i-5e,\qquad L(g_i^\pm)=1,\\[0pt]
 Z' &=Z+\sum_{i=1}^s([0,g_i^+]+[0,g_i^-]),\\[0pt]
 Q' &= Q+\lambda\iota Z',\qquad
 \lambda\gt\max_P L-\min_P L ,
 \end{aligned}
```

where $`\iota`$ is the negative-pair section. The lift increment is at most $`2(1+\ell+|A|+2s)`$. Let $`C=|A|+2s`$ and $`z_*`$ be the sum of all nonzero edge and guard endpoints. We claim

```math
 \max_{H(P+\lambda Z')}L=L(q_*)+\lambda C .                       \qquad (4)
```

Every independent set $I$ gives a point at this value by taking the earlier price and
$`q_*+\lambda(z_*+\sum_{i\in I}t_i)`$. The guard scores at that price are $`4\pm t_i(w)\ge1`$. The old component is optimal by the box condition. Hence this is a point of a legal maximizing face, which suffices for membership in the hull.

Conversely consider a winning vertex $`q+\lambda z`$ in projected space. Selecting the upper endpoint of $[0,e]$ or missing even one guard or edge gives

```math
 L(q+\lambda z)\le\max_P L+\lambda(C-1)\lt L(q_*)+\lambda C .
```

In the remaining case the price must lie in $F$, and the two guard inequalities per coordinate give $`-4\le t_i(w)\le4`$. Thus $q$ is in the fixed face. We have $`L(q)\le L(q_*)`$ with equality forcing $`q=q_*`$. All selected nodes must be independent by the weak edge inequalities. This proves (4). On this face subtract $`q_*`$, divide by $`\lambda`$, subtract $`z_*`$ and read the node coefficients. This gives exactly the same independent set polytope. Here the fixed face of the old body is essential. Without the guards an old segment in direction $`5h+t_1`$ could switch when $`t_1(w)`$ falls below $-5$ on $F$. The new face proof uses no convergence assumption on the old lift.

## Keeping the original payments

For every actual vertex of $`Q'`$ fix its decomposition $`v+\lambda\iota z`$ into vertices once. The deficit splits pointwise on all laws. If the old comparison is $Y$ use

```math
 Y'_{x,v+\lambda\iota z}(w)=Y_{x,v}(w)+\lambda T_{Z',z}(w).           \qquad (5)
```

When row factors depend on a law beyond its frequencies, evaluate the old term on that same law. For each segment $[0,b]$ both possible deficits are the two shared row functions $`\max(0,w^\top b)`$ and $`\max(0,-w^\top b)`$. Column bits fixed at $z$ select the appropriate functions. The added width is bounded by the lift increment, also for $Z$ without guards. Absolute errors do not change and the target only increases. Every zero word stays exact. A new ever winner has an old ever winner as component, so its word columns stay exact **even far away from the witness price**. The same formula works for the exact mixed table on its prescribed columns, or for the full joint table. It also preserves a common physical addition in both summands of a virtual decomposition at the corresponding lift increment per summand.

The exponential charge applies to keeping the **exact hull**. For example, $Z$ is an inexpensive outer polytope containing $H(Z)$. The pointwise combinations of columns in [the dilation proof](ever.md#what-all-never-winning-columns-cost) require no lift for the hull. Nor does taking one exposed face. Whether one can fill the missing signs in [the contact condition](ever.md#same-size-geometric-criterion) at polynomial cost **at identical size** remains a separate question.

## Sources and verification

* The [endpoint filter](../../../../../universal-winner-sets/runs/winners-dec31/tickets/uw-cones-boundary/endpoints.md#2-filtering-the-locations) at `e36b4f3f8f6004663a2d5d79e0fe4f686262420d` and its [related review](../../../../../universal-winner-sets/runs/winners-dec31/tickets/uw-check-02/review.md#an-exact-face-of-either-payment-hull) at `d122717cd60a60876ae9115766b10a6a2f84394d` are precedents for the node and edge construction on prescribed crossing locations or payments. Here the filter must be realized by **all** legal mask mixtures with all ties. Giving all upper vertices strict legal prices, isolating the lower endpoints by a single nonnegative price coordinate, and localizing the old face with the additional segments establish that change. The earlier review does not cover this claim.
* The [polar deletion](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-outer-incidence/polar.md#2-deletion-already-costs-exponentially-much-at-the-pure-contacts) at `a572d5511f518d59bc2f3a9f68068683dbebd530` concerned pure-price contacts. [Angulo, Ahmed, Dey and Kaibel, Forbidden Vertices, v2, Theorem 18](https://arxiv.org/pdf/1309.2545v2#page=9) ([journal](https://doi.org/10.1287/moor.2014.0673)) already show exponential cost for deleting the vertices of a specified facet. Here no deleted list or facet is supplied. Winning somewhere on the given closed price domain decides retention.
* I searched the shared program and semantic indexes for winning vertices, exposed projections and vertex deletion, and the academic index for forbidden and deleted vertices. The local programs shard warned of staleness during the search. I checked references and citing lists for both papers under the arXiv and journal identifiers, using the arXiv snapshot through 29 December 2026, the July 2026 Crossref mapping and the 10 November 2026 S2AG computer science snapshot. Coverage is partial, with empty reference returns and the citation window starting in 2020. I checked the preprint statements. Journal numbering and priority remain unresolved.

[Hull.lean](Hull.lean) proves the unit score loss test with arbitrary old spread, weak sign exclusion and box bounds, strict scores for every independent set, and the exposed affine image argument for arbitrary generating sets with the reverse witnesses anywhere in their hull. The four trust-zero reports list only `propext`, `Classical.choice` and `Quot.sound`. Construction of the forms and neighborhoods, polytope and lift facts, payment transfer and the application of the external theorem are hand arguments.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-cut-ever
(cd lean && LEAN_PATH="$`(printf '%s:' "`$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Hull.lean")
```
