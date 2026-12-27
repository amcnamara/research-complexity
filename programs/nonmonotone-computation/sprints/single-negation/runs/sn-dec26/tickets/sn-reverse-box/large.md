# One product can be both large and hard

Use [the exact model and notation of (1)](proof.md#claim). The [supervisor's count estimate](https://github.com/amcnamara/research-complexity/blob/f890db8cd9714f7c79017df1e5431133f9b512ce/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/reports/reversals.md#statement) at `f890db8` forces an eligible product with many points on both sides. The separator estimate (1) forces a product expensive on its own points. Simply taking the two results separately might give different products. Here the two conclusions hold **on the same product**.

For $`1\le k\le 2^m`$ integral let $`R_{b,k}`$ maximize the minimum separator size over eligible products with **at least** $k$ points on each side. Again use zero when there are none. Set $`r=\lceil\log_2 k\rceil`$. Then

```math
M\le 35mk+C'\left((1+r)(1+b)(d^2T+d^3W)+d^3R_{b,k}\right).
\qquad (8)
```

In particular, along any sequence with $`M/T`$ growing faster than every polynomial, take $`k=\lfloor M/(140m)\rfloor`$. For any polynomially bounded $b$ and sufficiently large $m$, one eligible product has at least $k$ vertices on **each** side and requires at least $`M/(2C'd^3)`$ gates on its own input promise. Trimming both sides to exactly $k$ could destroy hardness.

The additive $`35mk`$ matters. Substituting $`R_b\le\max(mk,R_{b,k})`$ in (1) would also charge the $`mk`$ term for each of polynomially many outputs. The construction below makes just one set of corrections.

## Four fixed sets on one side

Use $`\delta_x=|a(x)-\theta|`$ from the midpoint in [the level construction](proof.md#two-products-at-each-scale). Normalize distances by writing $`D=\Delta/(1+2b)`$ in this note. Eligibility is precisely $`D(y,z)\gt\delta_y+\delta_z`$, since $`g=\delta_y+\delta_z`$. Call such a pair far. Call it very far if

```math
D(y,z)\gt(4r+3)(\delta_y+\delta_z).
\qquad (9)
```

**One-side lemma.** Within either side $X$ or any subset thereof, set aside at most $`7k`$ points. There are at most four fixed $k$-subsets of $X$ such that, if an opposite point $z$ is very far from even one remaining $`y\in X`$, then $z$ is far from **every member of one of those subsets**. The subsets can include the points set aside.

For $`|X|\le7k`$ set it all aside. Otherwise take the $`6k`$ points of least $`\delta`$ as anchors, with maximum anchor value $`a_*`$. Let $`\tau`$ maximize the minimum cross distance of two disjoint $k$-sets of anchors. Keep two attaining sets $`A_0,A_1`$.

There is an anchor $p$ with a set $`A_2`$ of $k$ anchors within $`r\tau`$ of $p$. Here is a one-side version of the [low-gap anchor deletion proof](https://github.com/amcnamara/research-complexity/blob/f890db8cd9714f7c79017df1e5431133f9b512ce/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/reports/reversals.md#short-paths-through-inputs-close-to-the-threshold). Join anchors within $`\tau`$, including loops. While some nonempty set $S$ of at most $k$ surviving vertices has fewer than $`2|S|`$ surviving neighbors, remove $S$. If the removed union first reaches size $k$, it has size less than $`2k`$. Its original neighborhood has size less than $`4k`$, since at each step earlier deleted vertices already belong to the previously counted neighborhoods by the loops. Thus $k$ removed and $k$ outside that neighborhood violate the maximal choice of $`\tau`$. From any survivor the reachable set therefore doubles until reaching at least $k$ vertices, which takes at most $r$ steps. This includes $`k=1`$ and zero separation.

For $`A_3`$ take $k$ points in $X$ with the largest values of $`D(x,p)-\delta_x`$. Set aside all anchors and $`A_3`$. Fix remaining $y$ and opposite $z$ satisfying (9).

* If $`\tau\gt2(a_*+\delta_z)`$, then $z$ cannot have a nonfar point in both $`A_0`$ and $`A_1`$, by the triangle inequality.
* Otherwise, if $z$ is far from all of $`A_2`$, use $`A_2`$. If some $`u\in A_2`$ is nonfar, then

```math
D(p,z)\le r\tau+a_*+\delta_z\le(2r+1)(\delta_y+\delta_z).
```

By (9), for every $`w\in A_3`$,

```math
D(w,p)-\delta_w
\ge D(y,p)-\delta_y
\ge D(y,z)-D(p,z)-\delta_y
\gt D(p,z)+\delta_z .
```

So $w$ is far from $z$ even if its own $`\delta_w`$ is very large. This proves the lemma.

## Enlarging both sides without losing a corner

Apply the lemma to the winners. Write $`Y'`$ for the remaining winners. Classify each loser by the first of the four sets from which it is far throughout, putting it in group $`Z_i`$ for set $`A_i`$. Unclassified losers have no very far pair with $`Y'`$.

Apply the lemma on the loser side **within each group** $`Z_i`$. This sets aside at most another $`28k`$ losers. Denote the remaining losers, including unclassified ones, by $`Z'`$. For each $i$ the lemma gives at most four $k$-sets $`B_{ij}\subseteq Z_i`$. Group winners by the first such set from which they are far throughout, separately for each $i$.

Consider a nonempty very far product $`U\times V\subseteq Y'\times Z'`$. Its losers split into at most four nonempty parts $`V_i=V\cap Z_i`$. For each such part **all** of $U$ splits into at most four nonempty parts $`U_{ij}`$ by the second grouping, since each winner is very far from some remaining member of $`Z_i`$. Now

```math
(U_{ij}\cup A_i)\times(V_i\cup B_{ij})
\qquad (10)
```

is far throughout. The old pairs satisfy (9), the winners in $`U_{ij}`$ are far from $`B_{ij}`$ by construction, and **all** of $`V_i\cup B_{ij}`$ is in $`Z_i`$ and therefore far from $`A_i`$. Choosing the two enlarged sides independently would leave the last corner unchecked.

Buy one separator of price at most $`R_{b,k}`$ per nonempty part pair in (10). For each $i$ OR over $j$ to accept $U$ and reject $`V_i`$. AND over $i$ to reject all of $V$. This costs at most $`16R_{b,k}+15`$ gates and uses no group membership circuits.

## Extending to the total bit

Apply the promise form of (1) on $`Y'\times Z'`$ with $`1+2b'=(4r+3)(1+2b)`$. Its eligible products are exactly the very far ones. The original weights and base charge suffice. A new midpoint, if used in (1), does not change (9) because the sum of the two offsets is always $g$. If a side is empty start with a constant. Otherwise use the preceding bound on every required separator. The additive gate overhead in this substitution is absorbed by $`d^3W`$.

OR into the result one minterm per set-aside winner. Then AND into it one clause per set-aside loser, using the coordinates zero at that loser. Each repair including its attachment costs at most $m$ gates. No winner is below a loser. Thus every repaired value survives, and positivity on the two extremal sets certifies the total bit. This proves (8).

Only the anchor deletion idea in this argument uses the supervisor's count method. [The main price estimate](proof.md) is independent of it.
