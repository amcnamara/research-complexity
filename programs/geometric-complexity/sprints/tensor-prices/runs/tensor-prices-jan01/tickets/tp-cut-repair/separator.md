# Separating contacts with the height coordinate

CUT · [transfer](../../../../../../OBLIGATIONS.md) · author candidate. Keep the [fixed input and exact payment rule](guards.md#fixed-cone-requirement) at `529207bdf758af98c31ecf78b1581a59fb29e9a7`. Here is a sharp change of the permitted observation. Even exponentially many distinct sole word violations can be handled **together** by one small lifted cone. Any collection of convex price tests individually avoiding genuine prices can need exponentially many tests on exactly that same example.

## General charge

Write $U=U(P)$ for the mandatory strict winners, $a,b$ for the costs of $P,C$, $u$ for the least lift size of a repair. Fix once and for all a finite generating list of $C$, including both signs of lineality generators. Among these take the sublist $J$ with $`t=h_P(y)`$ and $`y\notin W`$. Avoidance at $J$ suffices. Indeed if a combined contact has a negative word, some generator used positively has that same negative word. At a maximizing point all its component gaps must vanish. In particular the bad generator is in $J$ and its entire face contains the combined face. Nonzero lineality of $C$ is actually impossible here. At either sign of such a line all vertices would be tight, so both directions would belong to $W$. The pair words force the direction to vanish, then both heights must vanish.

Let $s$ be the minimum number of homogeneous lift inequalities of a polyhedral cone $T$ in the same **price and height** coordinates satisfying

```math
 J\subseteq T,\qquad (y,t)\in T\setminus\{0\}
      \ \Longrightarrow\ t\gt y^\top v\quad\text{for every }v\in U .        \qquad (1)
```

The positive hull of $J$ works, possibly expensively. We need no inclusion $`T\subseteq C`$. We obtain

```math
                         u\le a+s,\qquad s\le u+2d+1 .                  \qquad (2)
```

* Given $T$, fix $`v_0\in U`$. There is one $`\delta\gt0`$ with
  $`t-y^\top v\ge\delta(t-y^\top v_0)`$ on $T$ for all $`v\in U`$, by taking a minimum of positive ratios on the finite nonzero generators. For $`T=\{0\}`$ take one. Intersect $P$ with the requirement of this inequality for the variable point $v$ on all $T$. By homogeneous lift duality one vector of nonnegative multipliers of length $s$, with free equations, suffices. Every mandatory vertex is retained. At every member of $J$ the right side is strictly positive, giving full avoidance.
* Given a repair $R$, use the cone $`t\ge h_R(y)+\eta\|y\|_1`$. For the fixed finite list $J$ the support gaps are strictly positive, so a single sufficiently small positive $`\eta`$ works. It has the required strictness, including the case $`y=0,t\gt0`$. The support epigraph costs $u+1$ by duality, and absolute values cost $2d$.

The proof works as well with one bad contact per maximal bad face. It does not require strict separation of the closure of **all** bad directions. The closure can introduce new ties. The same dual construction works for a sublist of one summand in a cone sum, intersecting with any existing repair for the other summand. In particular adding a cone which already satisfies the strictness requirement for all its nonzero points costs at most its lift size. This last assertion uses a common maximizing point at contact, as in [the conflicting endpoint example](guards.md#simultaneous-conflicting-endpoints).

There is also an equivalent finite matrix cost. On rows $J$ and columns $U$ put $`A_{jv}=t_j-y_j^\top v`$. It is positive. With $`s_+(A)=\min_{\eta\gt0}\mathrm{rank}_+(A-\eta\mathbf1\mathbf1^\top)`$ over nonnegative remainders, zero for an empty list, we have

```math
                 s_+(A)-1\le u\le a+s_+(A).                           \qquad (3)
```

This is [the earlier shift argument](../tp-cut-ever/half.md#the-remaining-charge-on-an-arbitrary-witness) at `0c6b20b2948260dc454261616e110d5b131a9c1d` with **only mandatory** columns. For the upper bound impose the shifted inequalities on $P$ by equating their slacks to the left factor times a nonnegative vector. The right factor lifts $U$. For the lower bound use the smallest gap at $J$ on $R$ and its supporting certificates with one constant product. Neither (2) nor (3) supplies a polynomial bound on its auxiliary price in general.

## Prices requiring separate tests

Use $`r\ge6`$ and the fixed price domain $X$ of pair frequencies on size $r$ masks among $k=3r$ labels. Denote mass by $m$ and singletons by $`p_i`$. For each size $r$ set $V$, let $`w_{V,j}`$ be the mean of all pure prices having exactly $j$ hits on $V$. Put

```math
 y_V=\tfrac12(w_{V,1}+w_{V,2})+
         \eta(-w_{V,0}+2w_{V,1}-w_{V,2}),\qquad \eta\gt0 .              \qquad (4)
```

These are **auxiliary** directions for (1), never used as legal laws. They have mass one. For a fixed common sufficiently small $`\eta`$ they have the following properties.

1. The only negative direct loss profile at $`y_V`$ is the mode $01$ profile selecting $V$, with value $`-\eta`$. Ignore duplicate words. Its expression is $`F_V=m-\sum_{i\in V}p_i+\sum_{ij\subset V}y_{ij}`$ with unordered distinct pairs.
2. For any two different labels $`V,V'`$ of these directions their midpoint belongs to the **relative interior** of $X$.

Indeed at $`\eta=0`$ the mean lies in the relative interior of the facet $`F_V=0`$. Here are details of the [tight-mask span calculation](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dual-losers/payment.md#5-why-a-separate-payment-costs-exponentially-much) at `a6465cc9e4db66a32aa18ebc4c62b15cc588ec23`. For pair coefficients vanishing on all one- and two-hit masks, exchanging the inside label in one-hit masks shows its cross coefficients to an outside label $j$ are independent of the inside choice, say $`d_j`$. Indeed the differences sum to zero on every outside set of size $r-1$, hence vanish by exchanges. The outside pair coefficients must be $`-(d_i+d_j)/(r-2)`$. These work and are unique by the pair span on the outside labels. On two-hit masks the inside pair coefficient must cancel $`(r-1)/(r-2)`$ times the sum of $`d_j`$ on the outside set of size $r-2$. Thus all $`d_j`$ coincide and every coefficient is fixed by that one value. This gives the facet since the profile is nonzero and the pure readings have unit mass.

Every pair reading is positive at this mean. For another mode $01$ word to vanish on all tight masks, its selected set can have at most two outside labels, by using a one-hit mask with three of them. One-hit masks avoiding those labels force all of $V$ to be selected. Then two-hit masks exclude every extra outside label. The remaining modes either give identically zero profiles or are positive by the positive singleton and pair readings. This proves distinctness and part 1 by finiteness and the pure values $1,0,0$ at $j=0,1,2$. Two distinct relative facet interiors cannot lie on a common proper face, so at zero perturbation every stated midpoint is relatively interior. The perturbation stays in the unit-mass plane, proving part 2 by finiteness.

For an explicit choice take $`N=\binom{3r}r`$ and $`\eta=1/(64N d!)`$. At zero perturbation the union of the two tight mask lists spans the full pair space, as the two distinct hyperplanes span it together. Choose $d$ independent columns from that union. Each has weight at least $1/(4N)$ in the midpoint. The change has coordinate norm at most $`4\eta`$. Each inverse matrix entry has magnitude at most $(d-1)!$ by the nonzero integer determinant and cofactor expansion. Correcting just the basis weights therefore changes each by at most $`4d!\eta`$. They stay positive and the unit-mass equation keeps total weight one. This gives an actual law still spanning the space. Every previously positive word value at a single mean is at least $1/(2N)$ and changes by at most $`4r^2\eta`$, so part 1 holds too.

Consequently any cover of these auxiliary prices by convex subsets of price space, each disjoint from $X$, needs at least $`\binom{3r}r`$ pieces. This applies even to arbitrary violated linear tests valid on $X$, including all nonnegative combinations of word signs. The next construction makes all the directions actual bad graph contacts, no matter what prior repairable witness one starts with.


## One lifted cone handles every price in (4)

It suffices to build one polytope $G$ and a cone $`T\subseteq\mathrm{epi}\,h_G`$ of cost $O(d)$ whose nonzero contacts are exactly the rays through $`(y_V,h_G(y_V))`$, and have no maximizing point in common with any genuine price.

The singleton readings in (4) are unchanged by the perturbation. They equal $A=3/(2r)$ inside $V$ and $B=(r-3/2)/(2r)$ outside, with $`A\lt B`$. Each pair reading depends only on the two membership bits. Write $`c_{11},c_{10},c_{00}`$ for the fixed three values. For example averaging hit pairs gives

```math
 c_{11}=\frac{1-2\eta}{r(r-1)},\qquad
 c_{10}=\frac{3r-5+4\eta}{4r^2},\qquad
 c_{00}=\frac{(r-2)^2-2\eta}{2r(2r-1)} .
```

Choose a common $`\rho\gt0`$ so small that at mass one the closed coordinate box of radius $`\rho`$ about each $`y_V`$ still has $`F_V\lt0`$. Choose disjoint closed boxes with all other nonzero word profiles positive. Also require the midpoint of **any** two normalized points in different boxes to be interior relative to the unit-mass plane in $X$. These extra conditions hold for small enough $`\rho`$ by finiteness and relative openness. This is possible by distinctness and the strict negative readings.

Build $G$ as a sum of segments with support given by positive parts of linear forms. For every pair and each of the three levels use both forms
$`y_{ij}-(c\pm\rho)m`$.
Also use for each singleton the form
$`(A+B)m/2-p_i`$.
There are at most $6d+k$ segments. If a point wins at $`y_V`$, its two segment choices at the matching pair level force every **other** normalized price at which it wins to lie in the closed box above. For the lower threshold the positive endpoint is forced, and for the upper threshold the zero endpoint is forced. These implications hold even when the other price ties, using the same fixed decomposition of the common point. Thus the whole face at $`y_V`$ misses every genuine maximizing face. These faces for distinct $V$ are mutually disjoint as well. For any nonzero price exposing a face meeting the one at $`y_V`$, the two thresholds give $`(c-\rho)m\le y_{ij}\le(c+\rho)m`$ at each matching level. Thus $`m\gt0`$, since $m=0$ would force every coordinate zero. This puts the normalized price in the **same** box. Even if a method can choose a different witnessing price for every larger bad face containing one of these faces, convex price regions disjoint from $X$ still require separate pieces. For unnormalized prices take the convex combination whose two mass contributions are equal and compare to the genuine **cone**.

Use the following homogeneous lift for $T$. Require $`m\ge0`$, where $m$ is still the linear mass of the actual array $y$. Use
$`z_i=(B m-p_i)/(B-A)`$, $`0\le z_i\le m`$, $`\sum_i z_i=r m`$, and the pair conditions

```math
 \begin{aligned}
  0\le Z_{ij}&\le z_i,\qquad Z_{ij}\le z_j,\qquad Z_{ij}\ge z_i+z_j-m,\\[0pt]
  y_{ij}&=c_{00}m+(c_{10}-c_{00})(z_i+z_j)
                +(c_{11}-2c_{10}+c_{00})Z_{ij}.
 \end{aligned}
```

Here mass is normalized only for the proof, so all displayed constraints are linear. For the pair threshold terms take one epigraph variable per hinge dominating zero and its linear form. Require $t$ at least their sum plus

```math
                       \sum_i (B m-p_i)/2 .
```

On $`A m\le p_i\le Bm`$ each such summand dominates the corresponding singleton hinge. The excess is $`\min(p_i-A m,Bm-p_i)/2`$. At $m=0$ the array is zero. At a nonzero graph contact therefore $`m\gt0`$ and every $`z_i`$ is zero or $m$. The pair conditions force the products of the normalized bits, so the price after normalization is precisely some $`y_V`$. Conversely (4) satisfies those equations and all heights can be tight. Thus $T$ has exactly the stated contacts. The price projection by itself includes genuine midpoints. Their heights lie strictly above the graph because the two faces have no common point.

Every nonzero point of $T$ is strict against **all** of $E(G)$. Apply the upper construction of (2) to this cone alone. One obtains $`G_1\subseteq G`$ preserving every genuine support and missing every displayed contact, of cost $O(d)$. In fact all ever winners may be kept here.

### Combining with any prior cone

Let $`(Q,C_0)`$ be any given input with a repair $`Q_1`$. Use $P=Q+G$. Give the test the sum of the following two cones, where the additions of heights inside each formula use the same price:

```math
 \begin{aligned}
 C_a&=\{(y,t_0+t_g):(y,t_0)\in C_0,\ t_g\ge h_G(y)\},\\[0pt]
 C_b&=\{(y,t_q+t_1):t_q\ge h_Q(y),\ (y,t_1)\in T\},\\[0pt]
 C&=C_a+C_b .
 \end{aligned}
```

Both summands lie above $`h_P`$, and the first contains the genuine graph. Every price (4) now has its graph point in the **given** cone $C$. At contact on $C$, any maximizing point is common to both active summands. A nonzero contribution from $`C_b`$ at contact forces a $G$ component incapable of ever winning legally. A zero contribution reduces to $`C_a`$, where the earlier cone condition applies. Thus (3) of the assignment holds including at all ties. Exactly the same argument gives the repair $`Q_1+G_1`$. A contact surviving that restriction would have no nonzero second contribution, and a bad one in the first would contradict the prior repair.

The physical cost is at most $`\mathrm{xc}(Q)+O(d)`$, the cone cost at most $`\mathrm{xc}(C_0)+\mathrm{xc}(Q)+O(d)`$, and the repair cost at most $`\mathrm{xc}(Q_1)+O(d)`$. The [one-scale argument](guards.md#fixed-cone-requirement) pays the complete new table on this same cone. One may start from any exact witness and its full contact cone, taking $`Q_1=Q`$. These are additive bounds relative to the prior costs. There is no premise or conclusion that the optimized direct price is polynomial.

This controls a potential exponential overcount. Grouping by violated word, by supporting price hyperplane, or even by arbitrary convex price regions avoiding $X$ is expensive on this family. A subcone in price **and height** suffices at linear incremental cost. The construction is not a lower bound against arbitrary repairs.


## Comparisons and replay

The shifted interpretation is related to [Hrubeš, Proposition 3.13, p. 18](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=18) ([journal](https://doi.org/10.1007/s00037-020-00196-6)), bounding strict rank within one of the minimum rank after a positive rank-one subtraction. [Hrubeš and Talebanfard, v1, Theorem 1](https://arxiv.org/pdf/2105.11996v1#page=3) ([journal](https://doi.org/10.1007/s00454-022-00419-3)) consider arbitrary Boolean lists. Their hard choices do not in themselves give any bad contact list here. The [earlier face class](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-outer-incidence/carriers.md#1-the-face-class) at `7bfdca975607c298191925fc69efbf70a267f216` and [PRICE's support criterion](../tp-price-shrink/supports.md#relation-to-monotone-separation) at `2ff1bdec9ff5e0174e8fdce593b8e7b7ea14078b` concern monotone separations. Here the cone in (1) is in physical price and height space. The separation between observations uses the paired construction (4) and the explicit lift above, independently of those external theorems.

I checked the primary statements, searched the [shared indexes](guards.md#verification) and the academic index for extension complexity of separation and strict nonnegative rank. I checked references and citing lists for both DOIs and arXiv 2105.11996. The first paper was indexed by DOI. The S2AG computer science snapshot is dated 10 November 2026 with citing coverage since 2020, the arXiv snapshot through 29 December 2026 and Crossref mapping July 2026. Coverage and edition matching are incomplete. Priority is open.

[Contact.lean](Contact.lean) checks the reduction to a bad generator touching the same point, the singleton chord equality test and the forced homogeneous bit products. The trust-zero reports use only `propext`, `Classical.choice` and `Quot.sound`. [Rational checks](stress.py) cover 7,803 guard sign comparisons, 386 strict-majority conflicts, 726 word classes across four sizes, the chord and pair identities and the explicit perturbation bounds. At $r=6$ the three hit classes count 924, 4,752 and 7,425 masks. The facet, separation and lift arguments are hand proofs. No independent review.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-cut-repair
python3 -B "$d/stress.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Contact.lean")
```
