# What must be paid at the zeros of the boundary masks?

**NORMALIZE · [Faces](../../../../../../OBLIGATIONS.md) · author argument.** Suppose the full mask table $H$ is read by $`s=o(ptm)`$ nonnegative multipliers using signed column coefficients. On almost every mask row, the mean cancellation on the target zeros alone is at least $`1/4-o(1)`$. This holds even if a different negative translation is used for every word and every column is changed modulo the kernel. Each lost unit must be supplied by the same negative column at an actual translated point. The charge is on slack values. Its conversion into a loss of physical inequalities on a common restriction remains open.

The proof clips individual contributions. A term can be arbitrarily large on positive target entries, including entries outside a tested subtable. No global bound on those values or on the size of the negative polytope is needed.

## 1. The table and the claim

Use [the full tree, §§1 and 3–4](../../reports/2026-12-31-100034-prefix-rank.md) at `39d8537d8d6a9158e7d3f7506e22ab493a554678`. On its root write the target words as $`c=(j,x,y)`$, with selector $`e_j`$, $`x\in\{0,1\}^t`$, $`y\in\{0,1\}^m`$, and spare bits zero. A row $`r=(e,\sigma)`$ has $`e=(h,k)\in[t]\times[m]`$ and $`\sigma\in\{0,1\}^p`$. Use the closed boundary loss

```math
 H_{rc}=(x_h-\sigma_j)(y_k-\sigma_j)
        ={\bf1}_{x_h=y_k=1-\sigma_j}.
 \qquad (1)
```

This is the restriction of the displayed affine function $`x_h y_k+\sum_l\sigma_l s_l(1-x_h-y_k)`$, where $`s_l`$ is a selector bit. It is nonnegative with minimum zero and vanishes on all words matching the indicated control mask. Use uniform independent rows and columns, put $`N=ptm`$ and write $`Z=1-H`$ entrywise. Every row has mean $`1/4`$. A common winning translation reduces this to the [PAYMENT mask test, §2](../../../../../mixed-faces/runs/mixed-faces-dec30/tickets/mf-payment/cells.md#2-exact-rectangle-count-after-projection) at `daeb33e9c9659cc222ef1cebf4632d3bac7391f1`. See the supervisor's observation in [RED, §6](../sf-mask-test/tree.md#6-a-price-relation-that-the-example-must-miss) at `0aa5075280812efd4fd3b15cb97a4f675c9c885f`, which gives $`2N`$ for this parity. That control does not require an estimate on nonzero errors.

**Claim.** Fix $`\epsilon\gt0`$. There is an absolute $`C_\epsilon`$ depending only on $`\epsilon`$. For every nonnegative $U$ with $s$ columns, every real $D$ with $UD=H$, and **any** rectangle $L$ of rows and columns,

```math
 \mathbb E[{\bf1}_L H]
 \le (1+\epsilon)\mathbb E[{\bf1}_L Z (U D^-)_{rc}]
       + C_\epsilon s/N ,
 \qquad D^-_{ic}=\max(0,-D_{ic}).                               \qquad (2)
```

Expectations include the mass of $L$. The same proof permits any sum $P$ of $s$ nonnegative products with $`P\ge H`$ on $L$, replacing $`UD^-`$ on the right by $P$. In particular if $`s=o(N)`$, then uniformly in the whole data and in $L$,

```math
 \mathbb E[{\bf1}_L Z (U D^-)_{rc}]
 \ge \mathbb E[{\bf1}_L H]-o(1).                                 \qquad (3)
```

Indeed rearrange (2), using $`\mathbb E[{\bf1}_L H]\le1/4`$, and take the limits in the order of size first, then $`\epsilon`$. Taking all words and the rows with payment below $`1/4-\delta`$ gives fraction $`O_\delta(s/N)`$ for every fixed $`0\lt\delta\lt1/4`$ by (2) with sufficiently small fixed $`\epsilon`$. The exceptional rows can depend on $D$.

## 2. Why small biased rectangles have a summable bound

**Prior bound.** [Mixed-faces RED, §2](../../../../../mixed-faces/runs/mixed-faces-dec30/tickets/mf-red/masks.md#2-a-rank-one-inequality-for-the-half-unit-threshold) at `7a727ed4a36aaa6705ef7c572cacb35fd9669ea1` already proves the signed product estimate underlying (4) and the fixed-row half-unit test in §4, with a stronger weighted version. I located it through [MINIMA, §2](../sf-branching/persistence.md#2-charge-on-an-arbitrary-trace) at `49f00ab2410ec4ae835df61cadaee682dc661c1f` after the first checkpoint of this note. The additional steps here are the summable small-mass refinement, clipping products with no height bound and the application to arbitrary signed columns that can change with the word.

For the proof give each row mass $`2^{-p}`$ and each column mass $`2^{-t-m}`$. The total product mass is $N$. A rectangle has row and column masses $A,B$. Allow fractions of atoms in both factors. At pair $e$ let the selected row density within the mask cube be $`a_e`$, and at label $j$ let the selected column density be $`b_j`$. Thus $`A=\sum_e a_e`$ and $`B=\sum_j b_j`$. Let $`f_e,g_j`$ denote the selection weights in $[0,1]$. Write $`S_j=(-1)^{\sigma_j}`$, $`X_h=(-1)^{x_h}`$, $`Y_k=(-1)^{y_k}`$ and take uniform cube expectations

```math
 M_{ej}=\mathbb E[f_e S_j],\qquad
 T_{je}=\mathbb E[g_j X_hY_k].
```

For fixed $`e,j`$ with positive densities the conditional chance of success is at most

```math
 \frac{(1+|M_{ej}|/a_e)(1+|T_{je}|/b_j)}4
 \le\frac{1+|M_{ej}T_{je}|/(a_e b_j)}2 .
```

The bits on the column side must agree, and the most likely mask bit has probability at most the first factor divided by two. The second inequality uses $`(1-u)(1-v)\ge0`$ for the two absolute biases. Zero densities contribute zero. Therefore for the rectangle mass integral,

```math
 \int (2H-1) \le \sum_{e,j}|M_{ej}T_{je}|
 \le \left(\sum_{e,j}M_{ej}^2\right)^{1/2}
      \left(\sum_{e,j}T_{je}^2\right)^{1/2}.                    \qquad (4)
```

Orthogonality gives squared sums at most $A,B$. A refinement valid even for a single thin slice is

```math
 \sum_{e,j} M_{ej}^2\le 3 A\min(1,\sqrt A),\qquad
 \sum_{e,j} T_{je}^2\le 3 B\min(1,\sqrt B).                     \qquad (5)
```

Indeed the fourth moment of a unit Euclidean combination of independent signs is at most three by expanding and pairing. For a unit combination $`\sum v_{hk} X_hY_k`$ it is at most nine. Condition on the $X$ signs, apply the linear estimate to $Y$, then use Cauchy on each pair of squared coefficients. The fourth moment of the coefficient at $k$ is at most $`3(\sum_h v_{hk}^2)^2`$. Summing gives the bound. By Hölder a selection of density $a$ has correlation at most $`9^{1/4}a^{3/4}`$ with any such unit combination. Squaring and summing over slices gives at most $`3\sum_e a_e^{3/2}\le3 A^{3/2}`$, and likewise for $B$. Combine with orthogonality.

Fix $`0\lt\eta\lt1/2`$. On a rectangle with fraction of zeros below $`1/2-\eta`$, (4) and (5) imply

```math
 AB\le K\min(1,\sqrt A)\min(1,\sqrt B),\quad
 AB\le\min(K\sqrt A,K^2/A),\qquad K=9/(4\eta^2).                \qquad (6)
```

For the second bound use both $`AB\le K\sqrt A`$ and $`AB\le K\sqrt B`$. We only divide by positive masses. The two different powers of $A$ make the error summable across all the scales of a product.

## 3. Clipping before summing

Let $`F=\{(r,c):u_r v_c\ge\tau\}`$ for nonnegative vectors and $`\tau\gt0`$. Order rows by decreasing $u$, splitting their masses into intervals on $`(0,tm]`$. The sets of included columns decrease by inclusion. Fix $`\rho\gt1`$ and use the bands $`(x,\rho x]`$ with $`x=tm\,\rho^{-l}`$, $`l=1,2,\ldots`$. At each band let $B$ denote the mass of the columns present just to the right of $x$. The mass of $F$ in this band is at most $`(\rho-1)x B`$. The entire **preceding** rectangle on $`(x/\rho,x]`$ with these same columns lies in $F$ up to endpoints. Its row mass is $`A=(1-1/\rho)x`$. The covering cost is at most $`\rho AB`$.

If at least a $`1/2-\eta`$ fraction of the preceding rectangle consists of zeros, pay the covering cost by $`\rho/(1/2-\eta)`$ times those zeros. Such preceding rectangles are pairwise disjoint up to null sets. Otherwise pay $`\rho\min(K\sqrt A,K^2/A)`$ from (6). Summed over all bands, this is bounded by a constant independent of $p,t,m$ since $A$ decreases geometrically, using the first bound below one and the second above. Thus, with $`\mu`$ the mass of §2,

```math
 \mu(F)\le \frac{\rho}{1/2-\eta}\int_F Z\,d\mu + C_{\rho,\eta}.
```

Choose $`\rho,\eta`$ with $`\rho/(1/2-\eta)\le2+\epsilon`$. Subtract the zero mass, integrate in $`0\lt\tau\le1`$ and divide by $N$. For **each** nonnegative product $`W=u v^\top`$ this yields

```math
 \mathbb E[H\min(1,W)]
 \le (1+\epsilon)\mathbb E[Z\min(1,W)] + C_\epsilon/N .            \qquad (7)
```

Multiply each product by $`{\bf1}_L`$ before this step, which preserves product form. On hits in $L$ the sum of individually clipped terms covering a unit is at least one. On zeros their sum is at most the original sum. Apply this to $`P=UD^+\ge H`$, with $`D^+_{ic}=\max(0,D_{ic})`$. At every zero of $H$, $`(UD^+)_{rc}=(UD^-)_{rc}`$ exactly, proving (2).

## 4. Changing the negative optimizer and the support coefficients

Let $`C_n`$ be the hull of all binary singles and distinct pair products, $Q$ any nonempty real polytope in that space and $`R=C_n+Q`$. Both real lifts are fixed before all prices, with free equations, arbitrary affine outputs, unbounded fibers and sharing. Take the common exposed selector root as in §1, using a generic price there if needed. The face of the sum is the sum of the faces. Use one common nonnegative row factor $U$ for the two blocks of support deficits, as in [MATRIX, §1](../sf-matrix/proof.md) at `2e0e3bb79a2d9d2a30f2587aa1bfab475074c40a` and [CHECK](../sf-check/review.md) at `b1bf8cbb3f80c021e0587c32aba64319b0f11f85`. The root rows pull back by adding a sufficiently large multiple of the root price simultaneously on all bodies. One may also concatenate separate factors at the sum of their physical costs.

For **every** word $c$ choose any negative point $`q_c`$ in the root face. Use right columns $`v_c,w_c`$ for $`q_c`$ and $`q_c+c`$, interpreting words by their display. They must be fixed for every price in (1), and may be chosen separately at different words. If $`S(q)`$ is the vector of actual negative deficits for these minimizing prices, then

```math
 Uv_c=S(q_c),\qquad Uw_c=S(q_c)+H_{*,c},\qquad D_{*,c}=w_c-v_c .
```

On a target zero the contribution of $`w_{ic}\gt v_{ic}`$ must be offset by terms with $`w_{lc}\lt v_{lc}`$. Such terms lie outside the support of **every** row winning at $`q_c`$, since the negative reading vanishes there. Equation (2) charges the full amount with multiplicities and includes all the off-winner columns. It also gives

```math
 0\le (UD^-)_{rc}\le S_r(q_c),\qquad
 \mathbb E[Z S_r(q_c)]\ge 1/4-o(1)\qquad (s=o(N)).              \qquad (8)
```

The expected payment may be large on a small set of entries. No inference from an unbounded mean to a fraction of individual entries is being made.

**One translation, arbitrary common subtraction.** At any fixed $q$, one may even take just the positive factor of width $b$ and subtract from each right coordinate its minimum over all words. More generally subtract any vector below all those columns. The result reads $`H_{rc}+g_r`$ with $`g_r\ge0`$. For fixed $`0\le\delta\lt1/2`$ keep the rows $`g_r\le\delta`$ and zero the rest. Let their retained fraction be $a$. Here all terms have a height bound, so one can use (4) directly. Normalizing each factor of a nonzero product $W$ to maximum one and using orthogonality gives the first inequality below. Summing over terms by Cauchy gives the second, since each maximum is at most $`1+\delta`$ and the total mean at most $`a(1/4+\delta)`$.

```math
 \mathbb E[(2H-1)W]\le\sqrt{\lVert W\rVert_\infty\mathbb E W/N},
 \qquad
 a(1/4-\delta/2)\le\sqrt{b(1+\delta)a(1/4+\delta)/N}.
```

This gives $`a=O_\delta(b/N)`$. For example this applies to every supplied common summand whose lifted contribution is independent of the word. Its size cannot supply the required residual after subtraction. This is stronger than asking for an actual common optimizer. The estimate uses all independent control and payload bits. A root coded to keep just the one-hot marks need not have this distribution.

**A complementary signed test per word.** For $`M=tm2^p`$ set $`z_r=Z_{rc}/M`$ for the given $c$. Minimize $`z^\top U d^-`$ over all signed representatives $`Ud=H_{*,c}`$. Splitting $d$ into two nonnegative parts and minimizing the cost of the subtracted part gives the same infimum because common nonnegative parts can be dropped. The minimum is feasible and finite. Ordinary finite linear duality yields its exact value

```math
 \max_f -f^\top H_{*,c},\qquad
   0\le U^\top f\le U^\top z .                                  \qquad (9)
```

The optimal value is at least $`1/4-o(1)`$ for all but a vanishing fraction of words on the balanced subcubic sequence. Indeed assemble the individual minima into one $D$ and apply (3) to any subset of columns. The mean of $H$ within a column is half the fraction of equal control and payload pairs. Its difference from $`1/4`$ is $`(\sum_h X_h)(\sum_k Y_k)/(4tm)`$, with second moment $`1/(16tm)`$. Thus deleting the columns with atypical hit fraction costs vanishing mass. Apply (3) to the columns falling a fixed amount below their hit fraction, then take this amount to zero.

Both signed readings $f$ and $`z-f`$ are physically nonnegative. For **all** $q$ on the root at once, positivity on the columns over $`q+c`$ and $q$ gives

```math
 -f^\top H_{*,c}\ \le\ f^\top S(q)\ \le\ z^\top S(q).
```

The measure $z$ is supported entirely on target winners for $c$. No assertion that $f$ is nonnegative as a measure, has this same support or is tight at the positive body follows. The optimizer can change completely with the word. A split need not coincide with the tight signed witnesses of [NORMALIZE, (4)–(5)](../sf-normalize/normalization.md).

## 5. One record sequence and the remaining charge

Use [the joint minimum report](../../reports/2026-12-31-070739-joint.md) at `d00efc6852e8091bbf832cc349ca9b4cc3a0a8e6`. If the desired cubic bound fails, take record lows of $`j(n)/n^3`$ tending to zero, where $j$ minimizes full joint width over both bodies. At $`s=j(n)`$ the physical total is at most $2s$. With $`p=t=m=\lfloor n/3\rfloor`$ we have $`s=o(N)`$, precisely the use of the budget above. The statements hold anew on any other choice at such a width. The same reasoning applies at the full root of every suffix with linearly many remaining free controls, even if the history was chosen after both lifts, by applying the argument inside the corresponding exposed parent. Its support multipliers may change. The resulting charges cannot be added across parents without a disjointness argument.

For [ordinary padding](../../../../../recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-extract/padding.md), the separate total is at most $`a+2b`$ starting with costs $a,b$. In the joint model the inherited right columns on the two sides can add the very same positive column over a fixed root point, so the difference at each word is unchanged on these choices. In detail use the new negative point $`q_c+r_0`$ and the positive point $`q_c+c+r_0`$, where $`r_0`$ lies on the old positive root. Fresh choices of both lifts, both lists or price multipliers satisfy (2) at their actual width. No supports from different choices are combined.

To contradict this record via a common restriction retaining $`C_{n-d}`$, the net deletion must reach $`\Omega(d n^2)`$ somewhere. At width $`s+e`$, for a set $I$ of coordinates vanishing on the retained positive columns, the joint report gives

```math
 |I|-\mathrm{rank}_+((V_Q)_{I,*})-e\le s-j(n-d)\le3ds/n
```

with $`V_Q`$ the retained negative list. The payment in (2) is forced even when many masks and words call on a single negative row. The numerical estimate supplies neither a bound on that multiplicity nor a low nonnegative rank for the surviving columns on one restriction. It does not exclude the adverse case of full nonnegative rank at low affine dimension. Thus the [reviewed unrestricted bound](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) is unchanged.

## 6. Sources and coverage

[PAYMENT](../../../../../mixed-faces/runs/mixed-faces-dec30/tickets/mf-payment/cells.md) and [RED](../sf-mask-test/tree.md) supply the common-translation comparison. The [rectangle covering bound of Fiorini, Kaibel, Pashkovich and Theis, §2](https://arxiv.org/pdf/1111.0444v2#page=10) treats supports. The binary cell inequalities also appear in [Gupte and coauthors, (2)](https://arxiv.org/pdf/1702.04813v3#page=2). For a numerical corruption estimate compare [Braun, Fiorini, Pokutta and Steurer, Lemma 4, (5)](https://arxiv.org/pdf/1204.0957v3#page=10), on disjoint and single-intersection entries with an error proportional to a supremum. Here the law is the uniform selector product. The clipped estimate (7) has an additive error independent of all product heights. The moment estimates are elementary and proved above.

I searched the program and local semantic indexes and the offline academic graph for rectangle covering, corruption, nonnegative rank and threshold products. I checked references and citations under those three arXiv identifiers and their [first](https://doi.org/10.1016/j.disc.2012.09.015), [second](https://doi.org/10.1016/j.disopt.2020.100569) and [third](https://doi.org/10.1287/moor.2014.0694) published identifiers. The snapshot reports arXiv 316 through 29 December 2026, S2AG CS v2 of 10 November 2026 and Crossref to arXiv of July 2026. The local index warns of staleness, reverse coverage is partial, and the graph supplied no S2AG references for these seeds. Journal versions were not reconciled line by line. Priority remains open.

[Exchange.lean](Exchange.lean) checks the conditional cell bound, scale arithmetic, termwise clipping, signed payment identity, negative-column bound, summation and paired readings. All seven declarations print only `propext`, `Classical.choice` and `Quot.sound` with Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. [Exact checks](check_exchange.py) cover 1,154 conditional laws, 837 fourth moments, 7,650 small rectangles and 680 clipping cases. The general moment argument, subdivision, duality application, geometric reductions and limiting claims are hand proofs. No independent verdict.

```sh
d=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-exchange
python3 -B "$d/check_exchange.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Exchange.lean")
node graph/github_math.cjs "$d/exchange.md"
```
