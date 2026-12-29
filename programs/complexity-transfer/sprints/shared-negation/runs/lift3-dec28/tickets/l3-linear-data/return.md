# A single chain carrying the residual signs

**PRODUCT · circuit · conditional conversion.** Use the [model and full data predicate](chain.md) at `7b5ee8da229f6e61fd9fabb764ea60d45e19fbe7`. The receiving graph is the fixed labelled ordered split family with the singleton charge. On all $P=16v$ ports let $`\ell=\log_2 P`$, $`L=\log_2\ell`$. Use the [reviewed pair](../l3-review-projections/review.md) at `e19221cea2f5b9a84a12e56f9555f32cd008740c` and the [remaining promise](../../reports/2026-12-29-000129-remaining.md) at `650a92ed60cd5d5a827a8dcf55d6049786919779`. Write $`Z=\{F_-=0,F_+=1\}`$. No promise indicator is supplied.

## A sufficient target and its necessary data restriction

Let $D(P,w)$ be the minimum number of binary minima and maxima for **one** chain output $C$ on $`0,\ldots,P+w`$, with arbitrary constants in that chain and endpoint inputs $`(P+w)X_i`$. Require

```math
 C(X)\ge |X|+w \quad (X\in U\cap Z),\qquad
 C(X)\le |X| \quad (X\in V\cap Z).
```

This is exactly simultaneous correctness on every window $`t-w\le |X|\le t-1`$ of the cut at $t$. One value may answer the many cuts implicitly. In particular, choose **one interior cut** and take the physical restriction (1) of [the chain comparison](chain.md#what-sharing-across-the-offsets-costs). Its entire image lies in $Z$. Hence for the linear data graph there, with $m$ variables,

```math
 R(m,w)\le D(P,w)+Q(2m+w)+2. \qquad (3)
```

The same bound holds with $D$ replaced by the price of any one monotone decision on an interior residual interval of $w$ weights, with entirely arbitrary errors elsewhere.

Conversely use the [checked sparse substitution](../l3-review-band/review.md) at `eaf79faedb8adf3edb909bf08cb5a9e0538ff0e5`. Take a supplying connected expanding socket graph of the same kind with $`M=\Theta(P\ell^2)`$ permissions, large enough that $`6P\le cM/\log_2^2 M`$ for the substitution constant $c$. Use the **full** data predicate on that graph. Give port $z$ at vertex $u$ of the receiving graph the binary column

```math
 a_{u,z}=c_u e_*+\sum_{e\ni u}e_{e,z_e}
```

for fixed charge $c_u$. A coherent row sums to the unit target $`e_*`$. An annihilator of the enabled columns taking one on the target gives exactly a common covering table, by reading its values on $`e_{e,0},e_{e,1}`$. Such a functional exists exactly on $V$ by basis extension. Thus this span predicate $g$ covers **every** required residual input and even both full closures. It uses at most $5P$ incidences.

Under the substitution each port occurs once, all other permissions can be pinned, and the supplying weight is $`B+|X|`$ with $B$ fixed. In its one min/max circuit for the shifted data value, apply the nondecreasing map

```math
 j\longmapsto \max(0,\min(P+w,j-B))
```

to all constants. This sends the endpoints to the receiving endpoints since $`B+P\le M`$. It commutes with every gate. The result computes $`|X|+w g(X)`$ **exactly**, so

```math
 D(P,w)\le R(M,w).
```

No extra circuit or list of exterior rank choices is needed. Shortening a supplied width $W$ to $w\le W$ also works by clamping the **top** to $P+w$, since only the two inequalities are required. A construction for the receiving matrix directly can use its own size in place of $R(M,w)$. A test covering only the paths or only small data cannot substitute for these inequalities.

## The joint physical price

Choose $`1\le b\le\min(w,\lfloor c_0\ell\rfloor)`$ with $c_0$ as in [the pair construction](../l3-projected-budget/budget.md#physical-circuit-cost) at `812d6c58bf954295bbc902deddfc45780f44b82a`. Put $`m_0=1+\lfloor P/b\rfloor`$, $`k=\lceil\log_2 m_0\rceil`$, $`K=2^k`$. Build all raw thresholds and the one-hot flags of $`r=\lfloor |X|/b\rfloor`$ by the padded tree. At each depth OR the comparisons masked by their active parents, complement once, then form both children at each node. For $a$ nodes this costs at most $`a+(a-1)+1+2a=4a`$ physical gates. The tree uses exactly $k$ NOTs.

Supply the constant $j$ of the chain by the prefix OR of flags with $`(r+1)b\le j`$. All prefixes together cost at most $m_0$ binary gates. Use the raw bits and replace each min and max once by AND and OR. The output $G$ tests the cut $`t=(r+1)b`$, valid since $`1\le t-|X|\le b\le w`$. This is one physical copy even for a terminal of unbounded fan-out.

Use the very same flags for the reviewed pair. The predicates and catalogue remain unchanged. Recompute each local shifted unary list with bonus $b$. The cleared-set count is at most its bound at $`\lfloor c_0\ell\rfloor`$, and the number of cuts per test remains $O(P)$. The proof of the reviewed price therefore gives a positive network of $`W_0=O(P^{7/2})`$ further gates, including the masked readouts and both outer formulas. No inversion is charged twice or given for free. Output $`F_-\lor(F_+\land G)`$. A positive passes $F_+$ and either passes $F_-$ or needs $G$. A negative fails $F_-$ and either fails $F_+$ or needs $G$. This proves the full result conditional on the remaining inequalities, with a sufficient **total** gate budget of

```math
 D(P,w)+P(P+1)+4(K-1)+m_0+W_0+2. \qquad (4)
```

When using the full extension $g$, $G$ alone suffices. Formula (4) includes the pair even then. This direct wiring uses a specific shared count. The [reviewed merger](../l3-review-residual/review.md) at `370ca1ba12b282a265fe9eb1c84a5bdfb12cf9b1` handles an arbitrary signed residual circuit. The [scalar fusion](../l3-moving-schedules/fusion.md) at `d0d9a4dd08e764bf50db06a1d90981dd4a2d43a0` uses a different score depending on the whole NOT word. The issue here is the price of producing the single chain **before** selection.

## Two independent tests

* **Upper.** For $`w=\lceil\sqrt{\ell}\rceil`$ the price (4) at most $P^8$ would give $`k=\ell-L/2+O(1)`$. For $`w=\Theta(\ell)`$ it would give $`\ell-L+O(1)`$ using a sufficiently small constant fraction. For any $`1\ll w\ll\sqrt{\ell}`$ it gives $`\ell-\log_2 w+O(1)`$. The price condition follows eventually from $`D\le(1-\delta)P^8`$ for fixed $`\delta\gt0`$ or a supplying power $`R(M,w)\le M^\alpha`$ with fixed $`\alpha\lt8`$. The latter gives $`P^{\max(\alpha,7/2)+o(1)}`$ total, sufficient at any strictly larger fixed degree. Even $`M^8`$ at the larger order alone would only give a higher-degree conclusion. On a supplying subsequence use receiving orders $`P=\Theta(M/\log_2^2 M)`$ small enough to fit. All such implications use the actual widths there. No bounded-width estimate implies an unbounded saving.
* **Lower.** A residual interval bound exceeding $P^8$ at every width much above $`\sqrt{\ell}`$ would obstruct this rank method at the halfway point. Even via (3) such a bound needs a new obstruction. The existing hard block on logarithmically many owners does not give it. Under the [three lower premises](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) at `c060812c806717c8acbca153a2de1d39121b3dfc` the full packing still gives only $`\ell-L-O(1)`$ by the fresh-word comparison. Even ruling out all growing widths for one rank method would need a further reduction from arbitrary physical circuits to reach $`\ell-O(1)`$ in general.

The open constructive step is one economical min/max decision for the full data at a growing width, or the weaker simultaneous residual inequalities directly. The conversion proves no such size bound. All arguments here are by hand.
