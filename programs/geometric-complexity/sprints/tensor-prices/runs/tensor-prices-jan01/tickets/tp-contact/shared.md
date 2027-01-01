# One law prices contacts and the zero word together

CONTACT · [slack](../../../../../../OBLIGATIONS.md) · [sprint notation](../../../../TRANSFER.md#1-the-actual-table) · author result, 1 January 2027.

Fix any nonempty real polytope $Q$ before choosing the test. Use every mixture, the entire word list and every vertex including all ties. Write $`S_L(i,x,q)=M(i,x)+LT(i,q)`$, where $M$ is the nonnegative word loss and $T$ the vertex deficit. One word $0$ has zero loss everywhere. The finite row set $I$ consists of the vertices of all closed optimizer cells of this $Q$ in the probability simplex. For a partial nonnegative matrix, charge the total weights of finitely many nonnegative rank-at-most-one matrices, each dominated on the specified entries. A cover pays at least the specified entries in aggregate. An exact cover pays equality. Off the specified entries allow arbitrary finite values, with no common bound.

## The shared table

Use these two families of columns **together** in a single partial matrix $J$ on $I$.

| Column | Specified value | Specified where |
|---|---|---|
| $q$ | $`T(i,q)`$ | Every row |
| $`(x,q)`$ | $`M(i,x)`$ | $`T(i,q)=0`$ |

Call its two infima $`\gamma`$, $`\gamma_{=}`$ respectively. Let $c$ and $`\tau_+`$ be the corresponding costs on complete matrices. Let $`\eta`$ be the sprint's contact cost, from the second family alone. Let $e$ be the least number of terms for exact contact equality in [the flag result](flags.md). Then

```math
\begin{aligned}
\max\{\eta,c(T)\}\ \le\ \gamma
 &=\inf_{L\ge1}c(S_L)=\lim_{L\to\infty}c(S_L)
 \le\eta+\mathrm{rank}_+(T),\\[0pt]
\gamma\ \le\ \gamma_{=}
 &=\inf_{L\ge1}\tau_+(S_L)=\lim_{L\to\infty}\tau_+(S_L)
 \le e+\mathrm{rank}_+(T).
\end{aligned}
```

Here $`\mathrm{rank}_+(T)\le a=\mathrm{xc}(Q)`$ by the [lift calculation](../../../../TRANSFER.md#1-the-actual-table), allowing free equations and unbounded fibers. The outside bounds follow by restriction or juxtaposition, using zero column coefficients on the other block. The shared cost has no automatic additive charge for deficits. For a simple restricted test take two pure masks $A,B$ and the segment with scores $0$ and minus the frequency of a pair private to $B$. Keep the zero word and one mode $00$ word reading just a private pair. Then $`\eta=c(T)=1`$. Reading the pair of $B$ gives $`\gamma=1`$ with one common row factor supported on $B$. Reading a pair private to $A$ gives $`\gamma=2`$. A positive deficit on $B$ and positive contact on $A$ cannot use the same atom because the corresponding deficit on $A$ is zero.

**Lower bound and monotonicity.** Restrict each atom of a cover of $`S_L`$ to the paired columns, then copy its zero-word columns divided by $L$ as the first family. This gives a cover of $J$ with the same weight, preserving equality if required. Also, replacing $L$ by $`(1+h)L`$ for $`h\ge0`$ just adds $h$ times each zero-word column to all columns with that vertex. This nonnegative column operation works on every atom and on the target itself. Both costs are nonincreasing.

**Reverse bound.** Take any finite shared cover with weights $`w_s\ge0`$ and terms $`u_s(i)t_s(q)`$ and $`u_s(i)v_s(x,q)`$ on the two blocks. Write $W$ for the total on the second block. For $`0\lt\delta\lt1/2`$ and every sufficiently large finite $L$, each second term and $`|M-W|`$ are at most $`\delta LT`$ on every **noncontact**, by finiteness and strict positivity there. Use the same weights and the combined terms

```math
 u_s(i)\big(v_s(x,q)+(1-\delta)Lt_s(q)\big).
```

They are dominated by $`S_L`$ on every entry. On contacts the deficit term vanishes and the specified bounds apply. The total $Y$ covers contacts and elsewhere is at least $`M-\delta LT+(1-\delta)LT\ge(1-2\delta)S_L`$. Increase all weights by a factor $`1/(1-2\delta)`$ for a full cover.

In the equality case $`Y=W+(1-\delta)LT`$ agrees on contacts and $`0\le S_L-Y\le2\delta S_L`$ everywhere. As in [the row correction](flags.md#adding-back-losers), split the residual by rows, divide each piece by $`2\delta`$ and give it that weight. The extra bill is at most $`2\delta|I|`$. Take $`\delta`$ arbitrarily small, then take the infimum over the starting covers. No compactness at unbounded unspecified entries is assumed. When the starting cost is attained, both excess and equality estimates give an additive $`O_Q(1/L)`$ using a fixed cover and a sufficiently large fixed numerator in $`\delta=\mathrm{const}/L`$. The excess case always has such a cover by the next section.

**Continuum.** Choose one convex decomposition of each mixture in the vertices of any containing closed optimizer cell. The deficits of *all* vertices are affine on that cell. If a vertex ties at the mixture, its deficit vanishes on every participating row. Thus interpolation of the single row vector of factors, with the same weights for both blocks, preserves every required contact, even on lower-dimensional cells. It also preserves all complete-matrix constraints. The list $I$ works at every positive dilation. No sampling assumption is needed.

## Finite dual with excess

The following argument applies equally to the contact block, $J$ or any finite partial nonnegative matrix $P$ with at least one specified positive entry. Let $E$ be those entries. First choose any row and column subsets whose rectangle avoids all specified zeros. On their induced bipartite graph of edges in $E$, discard isolated vertices. In each connected component choose a spanning tree and set one node factor equal to one. Propagate $`u_i v_j=P_{ij}`$ along each tree. Discard choices violating any specified upper bound. Set factors outside the retained vertices to zero. This gives a finite family $`\mathcal F`$ of full products, each finite also across components. For the infimal cover cost $`\kappa(P)`$ with excess,

```math
 \frac{1}{\kappa(P)}
   =\min_{\pi\ \mathrm{law\ on}\ E}
      \max_{A\in\mathcal F}\sum_{ij\in E}\pi_{ij}\frac{A_{ij}}{P_{ij}} .
```

Both the cover and the law attain their optima. With rational data both have rational witnesses. For $J$ the same law works against **every** dilation, using zero-word entries for the first block. Their ratios are unchanged after dividing by $L$. The second block uses actual contacts. No stronger uniform lower bound is possible for this body's numerical cover cost, by the limiting upper bound.

**Why the finite family suffices.** Take any admissible atom and its positive rectangle. Dropping isolated vertices does not change any specified entry. Within a connected component look at the spanning subgraph of tight edges, including isolated nodes. If connected, the tree already determines all products there. A change of normalization in that component changes only unspecified products across components.

Otherwise choose one component of the tight subgraph and multiply its row factors by $s$ and its column factors by $`1/s`$. Only edges crossing its boundary change. All are slack. Feasible scales form an interval around one, with a finite positive endpoint in at least one direction. If only one such endpoint exists, moving there increases every crossing product. With two positive finite endpoints interpolate **the scales** to one. The convex combination of the two products agrees on entries constant or linear in $s$ and dominates the reciprocal entries by convexity. At each selected endpoint a new edge joins different tight components and no tight edge is lost. Induct on the number of components still to join. This dominates the original atom on specified entries by a convex combination of the finite products. Arbitrarily large unspecified entries do not enter this induction.

Now normalize a finite cover by its cost. The maximum minimum normalized payment of a probability mixture of the products is the reciprocal cost. Single entries give feasible covers. Finite minimax gives the display, and ordinary linear programming over the rationals gives rational optima for rational data. The domination step uses excess and does not justify this finite formula for the equality gauge.

In log coordinates the constraints are potential differences on bipartite graphs. Compare the tight-tree description in [Borgwardt, Finhold and Hemmecke, pp. 5–6](https://arxiv.org/pdf/1405.3184v2#page=5), [SIAM Journal on Discrete Mathematics (2014)](https://doi.org/10.1137/140976868). The additional step here is simultaneous domination of actual products on a partial table. The [one-cut minimax argument](../../../../TRANSFER.md#2-a-price-that-allows-different-cuts) on compact complete tables alone does not bound unspecified entries.

## What this charges after arbitrary redesign

The [triangular law](flags.md#one-law-against-arbitrary-redesign) gives $`\eta\ge d=\binom{3r}{2}`$ for every body. The known winner-list count also survives passage to fractional weights. In particular, uniformly over $Q$,

```math
 a+\eta(Q)\ \ge\ 2r^2\log_2 r-12r^2\log_2\log_2 r-O(r^2).
```

Use [the array count and containment argument](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-lists/review.md#counting-the-retained-arrays) at `f93e0499e457245ce8f06b39f814b6ff76da0dd2` up to the display in its section on local width. That part uses only the readings, strict gaps and ties. For $`m=\lceil(\log_2 r)^2\rceil`$ it supplies $N$ lists with logarithm as on the right up to the stated error. If incomparable, the number of distinct supports of rows in a deficit factorization of width $a$ bounds $N$ by $`2^a`$. Otherwise at one common winning vertex there are actual rows and words giving $`\epsilon_J g(|J\cap Y|)`$ for all subsets $J,Y$ of $m$ positions with $`\epsilon_J\gt0`$ and $`g(h)=(h-1)(h-2)/2`$.

In that case interpolate the factors to these rows first. Under the uniform law on the $`3^m`$ disjoint pairs, a dominated product has expected ratio at most $`(2/3)^m`$. Its support avoids all single intersections and meets at most $`2^m`$ disjoint pairs by [Kaibel and Weltge, proof of Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3). Hence $`\eta\ge(3/2)^m`$ in this case. The finite dual gives a law on $I$ too. The previous second charge for nonnegative rank cannot simply be added here. The result retains counting order and does not improve the earlier bound on $B$.


## Four pure masks can require unbounded scale

This example uses a restriction of the actual display. Take $r=3$ and four masks formed by two common labels and one private label each. Use just those four pure rows. Take four physical vertices $`q_j`$ reading the pair frequency of one common label with private label $j$, using minus one in that slot. The readings on these rows form the identity, so $`T(i,q_j)=\mathbf1_{i\ne j}`$. Use the zero word and four mode $00$ words $`x_h`$ reading those same pairs as losses. Thus $`M(i,x_h)=\mathbf1_{i=h}`$. Let $`p=L/(L+1)`$. With **all** paired columns of this restriction,

```math
 \eta=1,\qquad
 \gamma=\gamma_{=}=3,\qquad
 c(S_L)=\tau_+(S_L)=\min\{4,6/(1+p^2)\}\gt3
 \quad(1\le L\lt\infty).
```

In fact the first three values also hold with all words on these four rows. Each vertex has just one contact row so a constant row factor suffices for contacts. Every atom on $T$ covers at most four of the twelve positive entries since it avoids the diagonal. For exact shared cost three take all six unordered pairs $R$ of rows, each with row factor $`\mathbf1_R`$ and weight $`1/2`$. Take column factors $`\mathbf1_{j\notin R}`$ for deficit $`q_j`$ and $`(2/3)M(j,x)\mathbf1_{j\in R}`$ for the paired column. Each off-diagonal deficit is paid twice at weight one half. Each contact is paid three times at effective weight one third. For all words the convergence gap of both costs above three is $`\Theta(1/L)`$ by the next lower bound and the shared equality construction.

**One law.** Use the uniform law on the twelve entries $`(i,x_i,q_j)`$ for $`i\ne j`$, each of value $`L+1`$. A dominated atom whose positive rows form $R$ can contribute only if $`i\in R`$ and $`j\notin R`$ because the $j$ entry of that column is zero. Except at size two, the sum of the twelve ratios is at most three. At size two scale the positive row factors to $1,t$ with $`0\lt t\le1`$. Fix either outside index $j$. For the two distinguished entries with that $j$ write $x,y$ for the ratios in descending order of **row factors**. In each column the other active row has target $L$. Thus

```math
 x\le1,\qquad tx\le p,\qquad y\le pt,\qquad x+y\le1+p^2 .
```

For $`t\le p`$ this is immediate. Otherwise $`p(t-p)\le t-p\le t(1-x)\le1-x`$. Summing over the two choices of $j$ gives at most $`2(1+p^2)`$. Dividing twelve by the maximum of these two bounds proves the stated lower bound, permitting excess.

**Matching exact payments.** Four row atoms always suffice. When $`2(1+p^2)\gt3`$, use the twelve ordered pairs of distinct rows $`(a,b)`$ with factor $u$ equal to $1$ on $a$, $p$ on $b$ and zero elsewhere, each with weight $`w=1/(2(1+p^2))`$. Put $`R=\{a,b\}`$ and $`z=2w(1+p)\ge1`$. The column factors are as follows.

| Word at vertex $`q_j`$ | $`j\in R`$ | $`j\notin R`$ |
|---|---|---|
| $0$ | $0$ | $`L/z`$ |
| $`x_j`$ | $`1/(6wu_j)`$ | $`(L-(p+1/p)/6)/z`$ |
| $`x_h`$, $`h\ne j`$ | $0$ | $`L+1`$ if $`h=a`$, $L$ if $`h=b`$, $`2Lp^2/(1+p)`$ otherwise |

These are nonnegative. In the middle row $`6wp\ge1`$ since $`1/\sqrt2\lt p\lt1`$. In the last row $`p(L+1)=L`$ and $`2p^2\le1+p`$. These facts and $`z\ge1`$ give individual domination. For a fixed $`i\ne j`$ the total weighted row coefficient over pairs excluding $j$ is $z$, giving the zero-word identity. For $`x_j`$ the six pairs containing $j$ pay one at $j$ and contribute $`(p+1/p)/6`$ at $i$. The other pairs supply the balance. For $`x_h`$ with $`h\ne j`$ the total at $h$ is $`2w((L+1)+pL)=L+1`$. At a third row $i$ the two orientations with partner $h$ each pay $L$ before weighting, giving total

```math
 w\left(2L+(1+p)\frac{2Lp^2}{1+p}\right)=L.
```

The entry at $j$ is zero. This proves the formula. The claim about nonattainment concerns the four-row restriction. Adding the other laws introduces new ties, so this argument alone gives no nonattainment claim for the continuum.

## Evidence and next decision

[Shared.lean](Shared.lean) checks individual domination, the excess estimate, increasing scale, reciprocal interpolation, the two-row bound and the third-row payment. All six axiom reports at trust zero use only `propext`, `Classical.choice` and `Quot.sound`. [shared.py](shared.py) checks 228,160 atom entries at 265 rational dilations, including both sides of the transition and $`10^{60}`$. It checks the shared equality and correction on 32,768 entries for all word patterns at these four masks, with 2,688 high and 11,520 low paired totals before correction. The spanning-tree reduction, minimax, geometric count and asymptotic arguments are by hand.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-contact
python3 -B "$d/shared.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Shared.lean")
node graph/github_math.cjs "$d/shared.md"
```

I checked the source statements on dual transportation vertices and single-hit rectangles, the [earlier review](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-lists/review.md) and the [exact lifted contact criterion](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dual-losers/contact.md). The last criterion retains equations for all columns with one lifted witness. Here the shared matrix omits constraints away from contacts in its second block. Exact weighted equality still allows many tiny corrections. I compared history, program and semantic matches with the primary papers and the [same academic snapshots](flags.md#checks-and-attribution). Both arXiv and journal identifiers for the transportation paper gave 16 S2AG citing records and no references or Crossref hits. For Kaibel and Weltge both identifiers gave 13 S2AG citing records and no references there, nine Crossref citations and one reference, plus an OpenAlex citation update of 30 December 2026. The local graph was stale. Coverage and priority are unresolved.

For the original question the gap is now the **lift cost together with the contact cost**. The [flag construction](flags.md) attains the sharp contact value, with polynomial lift cost under its external premise. [Insertion](insertion.md) rules out the entire comparison refinement used there at counting cost. A narrower next test is whether a lift of $`O(D\log D)`$ inequalities can put every winning cell in one simplex of **some** properly colored triangulation, allowing the triangulation and centers to depend on the body. Containment alone is sufficient. A negative answer would still leave other contact covers available. No unrestricted improvement beyond counting, exact width bound from the weighted limit or complexity-class conclusion follows here.
