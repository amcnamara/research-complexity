# Exact columns at every vertex that wins anywhere

CUT · [transfer](../../../../../../OBLIGATIONS.md) · author candidate. Starting main `f56ddaa3bd52dbdf3dbc4280fb7de30d30714be8`. Use the [direct table](../../../../TRANSFER.md#1-the-actual-table) on all probability mixtures of masks, all words and all original vertices, including repeated readings.

**Decision.** This test recovers the exact growth question for polynomial cost. The size comparison uses the supervisor's [small-entry result](../../reports/2027-01-01-small-entries.md#what-this-decides) at `d0d638bf2f7dd839ee9fcb67e9a9e0ef664a0ecb`, which already gives this implication. We give an exact description of the optimized test at the **same** size, isolate the missing condition for exact payment, and examine the cost of deleting all the other vertices separately.

For $`r=\lfloor n/12\rfloor\ge 6`$, $k=3r$, put $`d=\binom k2`$, $`D=n(n+1)/2`$. For a physical polytope $Q$ let $E$ be the union of **vertex sets** of its maximizing faces over all legal prices. This includes a vertex winning only at one boundary tie. Let $`C_\epsilon(n)`$ minimize $`\mathrm{xc}(Q)+\mathrm{rank}_+(Y)`$ with $Y$ nonnegative, $`(1-\epsilon)S_Q\le Y\le S_Q`$, exact on every zero-word column and on every paired column whose vertex is in $E$. The latter columns must be exact at **all** prices.

Use the complete matrix $`J_Q`$ whose columns are the actual deficits $`T_Q`$ of every vertex and the actual $`S_Q=M+T_Q`$ restricted to words paired with $E$. For every $`\epsilon\gt0`$, with $`m=\lfloor 2r/3\rfloor`$,

```math
 B(12m)\le C_\epsilon(n)
 =\min_Q\{\mathrm{xc}(Q)+\mathrm{rank}_+(J_Q)\}
 \le B(n)\le V(C_n).                                                \qquad (1)
```

In particular the middle price is independent of positive tolerance. There is no free deletion of losing vertices in the physical lift. Equality of the middle price with $B(n)$ at identical size is not asserted.

## First adverse test

In [visible, (6)–(7)](../tp-cut-visible/visible.md#which-losing-values-are-still-unpaid) at `eb0da87baa87f1834d36e2746b42002511834e83`, take the word reading the pair frequency $`w_{12}`$. Near a pure price omitting that pair take generic ambient directions with negative coordinate 12. By finiteness some vertex repeats arbitrarily close to the pure price and wins there by closure. It has negative sign for the word. The visible formula uses the normalized minimum, zero at a pure mask containing 1 and 2 but missing 3. The actual word loss is one there. An original vertex over the chosen projected vertex exists and wins at the first price. The shortfall of one at the second price violates this test at **every** dilation of that formula. Only the certification of the sign used ambient directions outside the legal domain.

## What all never-winning columns cost

The zero word has zero loss at every row. Selecting those columns together with the exact columns over $E$ proves the lower inequality for the equality in (1).

For the reverse take any $Q$ and any one factorization of $`J_Q`$. Work directly at physical vertices. For each vertex $v$ fix a point $`z_v\in\mathrm{conv}(E)`$ dominating it simultaneously at all mixture readings. Use $`z_v=v`$ on $E$. Indeed in the finite vector space of pure readings the downward closure of the convex hull of the readings on $E$ is a closed polyhedron. A strict separating functional for the readings of $v$ would have nonnegative coordinates, as the polyhedron contains every negative orthant from its points. Normalizing this functional would give a law at which $v$ beats every winner. This proves the choice. For a never winner we can even dominate strictly by compactness of the simplex and the same argument with a small uniform increment. We need only weak domination.

Fix one convex decomposition into $E$ per point. On the body $LQ$ for $`L\ge\max(1,1/\epsilon)`$ use the original row factors. Evaluate at $`z_v`$ by the fixed convex combination of columns. In undilated deficit units take

```math
 \begin{aligned}
 Y_{0,v}&=L T_v,\\[0pt]
 Y_{x,v}&=(L-1)T_v+S_{Q,x,z_v}\qquad(x\ne0),\\[0pt]
 0\le S_{LQ,x,Lv}-Y_{x,v}&=T_v-T_{z_v}\le T_v\le\epsilon S_{LQ,x,Lv}
                   \qquad(x\ne0).
 \end{aligned}                                                      \qquad (2)
```

Every right-hand column for $Y$ is a nonnegative combination of columns of $`J_Q`$. We may also use the first rule for any identically zero word. Dilation preserves the lift cost, graph, tied faces and list $E$ up to scaling. Thus (2) is exact on the specified columns. The only role of the hull here is to give column coefficients. The actual physical body is still the whole $LQ$.

This also proves equality of the two optimized widths on **each dilation ray**. First minimize the integer width of $`J_{\lambda Q}`$ over positive $`\lambda`$, then apply (2) to a minimizing scale. One dictionary of row functions serves every tolerance as the body is dilated further. Requiring a single fixed body with a bounded width for tolerances tending to zero would imply exact payment there by compactness on the finite closed-cell rows and [interpolation](../../../../TRANSFER.md#1-the-actual-table).

The two directions use nonnegative column maps. They remain valid after tensoring with an auxiliary matrix, duplicating column labels or using any finite row restriction of the constructed tables. For placed tensors the maps act locally if the paired column is at one site. A split between word and vertex sites still needs the [routing charge](../tp-cut/square.md#how-far-positive-placements-can-go) at `106f2317c4d09192dcb186216eaa5a22cbbb921b`. The previous simultaneous-test upper argument cannot exhibit a polynomial witness meeting this prescription without also implying polynomial $B$. This gives no price lower bound for an individual placement.

## The exact table inside a face

Here is the direct version of the [single-face comparison](../../reports/2027-01-01-small-entries.md#a-larger-copy-inside-one-tie). Use both extra control bits inside the anchor instead of reserving outside labels. Fix a mask of size $r$ $A$ in advance and let $F$ be its full maximizing face in $Q$. We retain every vertex of this face. Each belongs to $E$. A lift of $F$ needs only one additional **equation** on a lift of $Q$.

For every directional law $`\mu`$ take $`(1-s)\delta_A+s\mu`$ with the same sufficiently small positive $s$ for all directions. No vertex outside $F$ can win. Each old strict gap at $A$ survives uniformly by finiteness and compactness. Thus on $F$ every deficit is exactly $s$ times the deficit on $F$ at direction $`\mu`$. For words vanishing at $A$, the word loss scales by the same $s$. The corresponding entries of $`J_Q`$ divided by $s$ give the entire directional joint table for those words, including all losing vertices of $F$ at that direction.

Choose $3m$ labels outside $A$, and $r-m$ fixed fillers in $A$. A smaller mask of size $m$ $C$ becomes $`D_C`$ by adjoining all fillers. Use any law on smaller masks and its pushforward for $`\mu`$. Two distinct fillers and one unused anchor label exist. For a smaller word with control bits $`s',t'`$ and selected labels $V'$ put $`j=s'+1-t'`$. Take a large mode $01$ word selecting $V'$ and, according to $j$,

* one unused anchor label if $j=0$,
* one filler if $j=1$,
* two fillers if $j=2$.

Its hit count at $A$ is one or two. At $`D_C`$ the loss is exactly

```math
 g(|C\cap V'|+j),\qquad g(h)=(h-1)(h-2)/2 ,
```

the [smaller word loss](../../../../../objective-mixtures/MODEL.md). Duplicate irrelevant bits by column copying. Each reading of an original point at $`D_C`$ is quadratic in the small mask indicators, linear in the point. On the size $m$ layer express singleton indicators by incident pair sums divided by $m-1$, and one by the pair sum divided by $`\binom m2`$. Negating these coefficients in the smaller pair slots gives a linear image of $F$ in the size $12m$ model. Choose a vertex preimage in $F$ of each image vertex, once for all laws. This proves the first inequality in (1) by row selection, column selection and positive scaling. It works even under an arbitrary original affine lift with unbounded fibers, and without paying for a list of optimizing vertices.

Exact $`Y=S_Q`$ is always admissible. Supporting multipliers for a lift of $`C_n+Q`$ on fixed preimages of all sums pay $`S_Q`$, proving the last inequality. A polynomial bound for this test at one positive tolerance per size implies a polynomial bound for $B$ at every sufficiently large size. Every sufficiently large $m$ occurs, and the price $B$ depends only on $r$ within a block of sizes, by the projection and copying argument below. The same sandwich transfers uniform $`\omega(D\log D)`$ and $`2^{\Omega(\sqrt n)}`$ lower bounds in either direction. No such lower bound is proved here. The comparison gives no upper bound on the unrestricted virtual price $`V(C_n)`$.

## Same-size geometric criterion

Project the body to visible pair coefficients $P$. The mask pair vector $w$ determines all readings by the singleton and mass identities above. Negating the pair slots is a linear section. Every vertex of $P$ has an original vertex preimage. If the projected vertex wins, all its preimages win. Thus the projected version of $`J_Q`$ is a column restriction, and the lift cost does not increase. Conversely, at each original vertex fix a convex decomposition of its image in projected vertices. The deficit is affine in the point at each fixed price. If the original vertex ever wins, every positive constituent wins there too. Hence its paired word columns in $`J_Q`$ interpolate from the projected list and its zero-word column always interpolates. These are nonnegative column maps in both directions, even for duplicate readings and nonvertex images. The same holds for the full exact table, proving the block assertion in (1).

For $P$ let $`E_P`$ denote its ever-winning vertices, $X$ the hull of the mask pair vectors, $`M_x(w)=w^\top a_x`$, and $`W=\{y:y^\top a_x\ge0\text{ for every word }x\}`$. For any $y$ let $`F_P(y)`$ be the maximizing face. The minimum comparison width on the dilation ray is exactly the least number of lift inequalities of a homogeneous polyhedral cone $C$ satisfying

```math
 \begin{aligned}
 (w,h_P(w))&\in C &&(w\in X),\\[0pt]
 (y,t)\in C&\ \Longrightarrow\ t\ge h_P(y),\\[0pt]
 (y,h_P(y))\in C,\quad F_P(y)\cap E_P\ne\varnothing
 &\ \Longrightarrow\ y\in W .
 \end{aligned}                                                       \qquad (3)
```

Indeed take factors of the exact mixed table at scale $L$. Require a nonnegative row vector pairing with the column vectors to give $`L(t-y^\top v)`$ at every zero-word column and $`y^\top a_x+L(t-y^\top v)`$ for $`v\in E_P`$ and all words. Only the row-vector length is charged. All requirements are homogeneous linear equations plus its nonnegativity. On inserting a true row they hold. The zero word forces the epigraph everywhere and an ever winner at equality forces every sign.

Conversely take finitely many generators of $C$, including both signs for a basis of lineality. At a generator and a vertex with zero deficit the last condition gives all needed word signs if that vertex is in $`E_P`$. At the remaining positive deficits take one finite $L$ large enough to make all required forms above nonnegative. Thus each form is nonnegative on $C$. By polyhedral duality it is a nonnegative combination of lift inequality slacks modulo the homogeneous equations. Fixing one lift point at each actual row pays all columns using the same row factors. This proves (3).

Compare [DUAL §1](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-dual-losers/contact.md#1-an-exact-contact-condition) at `f1b87864983e3a38c79374621cf80d03c950fbcd` and [ESCAPE §3](../tp-escape-residual/local.md) at `7c8060d12869136778151bae7eda932f29499a4b`. For the exact price on this ray the proof drops just the condition $`F_P(y)\cap E_P\ne\varnothing`$ from the last line of (3). The residual obstruction on this particular cone can only occur at directions whose **entire** maximizing face misses all legal winners. At fixed $P$ these faces lie away from the legal directions. For each vertex outside $`E_P`$ its normal cone is closed and misses compact $X$. There are finitely many such vertices. This distance can depend arbitrarily on the chosen body. The next same-size test is to enforce the missing signs at those contacts while controlling the lift, with redesign allowed.

## Attribution and verification

The [earlier domination argument](../../../../../objective-mixtures/runs/mixtures-jan01/reports/2027-01-01-dominance.md) at `2bf77fe4a904e640cc8289f88f6b1573d39b5951` warns that separate nonnegative payment of the difference can be expensive. Equation (2) leaves the difference as allowable error only for vertices that **never** win. Compare [CONTACT's shared partial table](../tp-contact/shared.md) at `ab0a1de29c4481ff6ccf0d34a7aa94518a295f43`, [TUPLE's column combinations](../tp-tuple/deficits.md#move-one-column-at-a-time) at `e1468ae76746bdbe557650258361657781c45ad2` and the [prescribed facet review](../../../../../objective-mixtures/runs/mixtures-jan01/tickets/om-check-facet/review.md) at `643af3a545a6fdfef912009497ad4b592909c9b2`. The main growth implication was already known in this run. The mixed table identity, contact condition and charge analysis are author deductions. No priority or independent verification claim.

[Ever.lean](Ever.lean) verifies the common column coefficients in (2), their nonnegativity, both inequalities and the exact cases over arbitrary row sets. Use the fixed dominating combinations as the second column family. The trust-zero report lists only `propext`, `Classical.choice` and `Quot.sound`. Existence of the dominating points, geometry and reductions are hand proofs.

```sh
d=programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-cut-ever
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Ever.lean")
```
