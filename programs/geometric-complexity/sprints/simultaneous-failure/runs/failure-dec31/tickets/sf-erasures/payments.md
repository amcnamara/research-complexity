# Rigidity on the actual paying rows at incompatible masks

**REPLACE · hand proof · structural lower bound.** Work on the original $`p=t=m=N=\lfloor n/3\rfloor`$ tree. For one actual price per history, on almost every other history **quadratically many physical payments on each lift must differ from any fitted low-rank reference**, even when that reference is chosen after all the preimages and payments. The same columns work for all prices and all their subfamilies. There is no sum of physical costs over the different prices.

The [common projection](../../reports/2026-12-31-083034-mask-faces.md) at `c926c8e234f3e85a22f31efb1a9298b22f01dcf1` supplies the free continuous directions. The new steps use one fixed price to constrain **all** of its supporting multipliers and a simultaneous dimension bound to handle references fitted to the observed payments. In contrast to [the digit test](digits.md) at `c08a4cf3b6f54b7a77c40a897bdbccf108722638`, the positions here must actually pay at the tested prices.

## 1. One set of columns and prices

Use the [sprint model](../../../../SPRINT.md). Fix any two real lifts of $Q$ and $`R=C_n+Q`$, with $a,b$ respective inequalities, arbitrary sharing, equations free, arbitrary affine outputs and possibly unbounded fibers. Impose the one-selector root with zero spare bits by the common exposure from the [prefix report, section 3](../../reports/2026-12-31-100034-prefix-rank.md) at `39d8537d8d6a9158e7d3f7506e22ab493a554678`. Use full preimages, with the root equations free. Write $`C^0,Q^0,R^0`$ for the resulting faces. Use $u$ for the selector, $x$ for the controls and $y$ for the payload. Put
```math
 k=\lfloor16\log_2(b+1)\rfloor+1,\qquad r=N+1-k(k+1)/2.
```
Assume $`r\gt0`$. On a hypothetical subcubic sequence $`r=N-O(\log^2 n)`$. The proof applies afresh after any redesign and also after ordinary padding of cost at most $`a+2b`$, using the new positive cost in the formula for $r$.

A history $`\tau`$ is a binary $N$ by $N$ matrix, with rows indexed by controls. Use the [calibrated losses](../../reports/2026-12-31-101534-crossing.md) at `a6e611f9e54ef014a7421d09a2ccfb329e09bb63`. On selector $j$ these are
```math
 B_{hl}=(x_h-\tau_{hj})(y_l-\tau_{hj}),\qquad
 B'_{hl}=(x_h-\tau_{hj})(1-y_l-\tau_{hj}).
```
Their extensions to displayed coordinates are obtained by expanding, replacing the mask value and its square by $`\sum_j\tau_{hj}u_j`$ and all products by displayed products. They are nonnegative on the target root. Their sum is the control mismatch, and
```math
   B_{hl}=x_hy_l-\sum_j\tau_{hj}u_jy_l+
                         \sum_j\tau_{hj}(u_j-u_jx_h).
```
In particular $`B_{hl}-B'_{hl}=(x_h-\tau_{hj})(2y_l-1)`$ on the word at selector $j$. Centering the payload is essential here since it removes the extra label-dependent intercept. The target terminal face $`F_\tau`$ of all matching words minimizes every strictly positive sum of all these penalties, and is exactly its minimum face.

For each history choose one such **generic positive sum** $`w_\tau`$ and one negative minimizer $`q_\tau\in Q^0`$. The choices below ensure all conclusions simultaneously. One may prescribe for each history a single endpoint $B$ or $`B'`$ above and require that $`q_\tau`$ also minimize that exact endpoint. Use a sufficiently dominant positive coefficient there, since there are finitely many vertices. One may also use finitely many copies per history, for instance to select a separate endpoint for every mark. The conclusions on the paying positions are for the chosen sums. No lower threshold on their individual payment sizes at the endpoint follows.

Use the actual negative columns $`q_\sigma`$ and positive columns $`q_\sigma+c`$ for **every** target root word $c$. Every column occurrence has one fixed preimage across prices. Use any nonnegative optimal multiplier list for each price on each of the two restricted lifts. Thus for a column with slack vector $s$ on one list and multipliers $`\lambda_\tau`$ the physical payments are $`\lambda_{\tau i}s_i`$. Their sum is the true loss. Such lists exist by attained support duality, including with affine outputs and unbounded fibers. On the positive side this is the negative loss plus the target loss, using the very same negative point. Neither price nor coefficients may depend on which column is being read.

## 2. Statement for all subfamilies

On either lift take any nonempty set $T$ of the chosen prices. Pick $`\tau_0\in T`$. For any family of matrices write $`\mathrm{stack}`$ for vertical concatenation. Define
```math
 \begin{aligned}
 d_\sigma&=r\,\mathrm{rank}\,\mathrm{stack}_{\tau\in T}(\sigma-\tau),\\[0pt]
 D_T&=r\big(N+\mathrm{rank}\,\mathrm{stack}_{\tau\in T}(\tau-\tau_0)\big)
       \le 2Nr .
 \end{aligned}
```
Sum the payments at these prices **within each physical row**, counting its position just once. Form a matrix $M$ with these positions as rows and one column per history $`\sigma`$. On the positive side choose any one of its words per history. Equivalently one may retain them all and then choose the column with fewest errors in each history. For any real matrix $G$ of rank at most $l$ with $`0\le l\le D_T`$, let $`e_\sigma`$ count entries differing from $G$ in that column. Then
```math
       \boxed{\displaystyle
         \sum_\sigma (d_\sigma-l-e_\sigma)_+\le l(D_T-l).}             \qquad (1)
```
Here the positive part of a real value is its maximum with zero. The same statement holds on arbitrary subsets of columns and for any positive rescaling of each paying row, including simply reading unweighted slacks on the union of multiplier supports. The fitted space, erased positions and price subset can all be chosen after the fact. No relation between the presentations of the two lifts is assumed.

For **one** tested price $`\tau`$, taking $`G=0`$ already forces at least $`r\,\mathrm{rank}(\sigma-\tau)`$ strictly positive terms on every such column, independently on each side. Every one of these positions vanishes at every minimizing preimage for $`w_\tau`$ on that side. Thus these are differences on the actual supporting positions, for arbitrary choices of that destination. The start uses the selected translations $`q_\sigma`$.

More generally, fix $`0\lt\delta\lt1`$ and let $`l\le(1-\delta)Nr`$. With one copy of every history, for **each** price and every fit, all but a vanishing fraction of the $`2^{N^2}`$ histories require at least $`\delta Nr/4`$ exceptions per column. Indeed fix $`\tau`$. At most
```math
                  \binom{N}{s}\,2^{Ns+s(N-s)}
```
of the differences have rank at most $s$. Choose $s$ columns spanning them, padding with other columns if needed. The chosen columns have at most two values per coordinate. Each further column belongs to a space of dimension at most $s$ and has at most $`2^s`$ possibilities by projecting onto pivot coordinates. At $`s=\lfloor(1-\delta/2)N\rfloor`$ the count is $`2^{N^2-\Omega_\delta(N^2)}`$. Outside this set a failure of the asserted exception bound costs at least $`\delta Nr/4`$ in (1), leaving only $`O_\delta(Nr)`$ more failures. The exceptional sets can depend on the price and fit.

## 3. Every optimal support carries the same readings

Let $`L_\tau`$ be the real linear span of the displayed price vectors of the penalties for $`\tau`$. The strictly positive sums contain a relatively open set in that space, also under any of the endpoint dominance conditions above. Make two finite generic choices at once.

* Avoid the ties of vertices of $`Q^0`$ whose differences are detected by some member of $`L_\tau`$. Then every such member is constant on the negative minimum face $`K_\tau`$. It is constant also on $`F_\tau`$, hence on the positive minimum face.
* On each restricted lift and for each subset $J$ of physical indices, consider the subspace of $`L_\tau`$ whose output readings on lift differences are linear combinations of slack differences in $J$. Use the span of all lifted differences. Avoid this subspace whenever proper. It follows that **every** optimal multiplier support $J$ for $`w_\tau`$ carries **all** readings in $`L_\tau`$, since it carries $`w_\tau`$ by the multiplier identity.

Neither step needs bounds on coefficients. This argument selects one price first. The auxiliary linear combinations decoding other readings can have either sign. The positions measured in (1) are the supports of the actual nonnegative multipliers of that same price.

Use a single projection from the $N$ payload coordinates to $r$ coordinates, to be specified below. Put $`Y,V`$ equal to the $N$ by $r$ arrays obtained by applying it row by row to
```math
          u(y-\tfrac12{\bf1})^\top,\qquad x(y-\tfrac12{\bf1})^\top ,
```
with products read linearly from the display. The penalty differences place every coordinate of $`V-\tau Y`$ in $`L_\tau`$. This reading is constant on $`K_\tau`$ and on $`F_\tau`$, with no assumption that those constants agree.

On the directions of $`K_\sigma`$, the array $Y$ ranges over all of $`\mathbb R^{N\times r}`$, and $`V=\sigma Y`$. To check the first assertion refine $`F_\sigma`$ to one selector label, thereby fixing the controls at that label, with **all** payloads remaining. On $`K_\sigma`$ and its sum use the same generic refining price. Avoid ties outside the direction space of the refined target, as in [the projection proof, section 1](../../reports/2026-12-31-083034-mask-faces.md). This works even though the preceding mixed price ensured only the centered identities. The argument at that pin gives rank at least $r$ on payload singles in the refined negative directions. A deficit would give $`k(k+1)/2`$ independent constant forms there, whose pivot bits can display $`C_k`$ by a further face, contradicting the pinned correlation bound at positive cost $b$. One projection works on all the finitely many refinements by avoiding vanishing determinants. On the refined target differences, hence on these refined negative directions, the center shift makes no change since selector and control singles are fixed. Thus each row of $Y$ varies freely while its other rows stay zero. This proves the assertion. Compare [DUAL's label refinement](../sf-partners/partners.md) at `685f7000f5c69513b38eae2ef209f0b33ed728cd`.

For $T$ consider the combined linear reading
```math
                \mathcal L_T=\mathrm{stack}_{\tau\in T}(V-\tau Y).
```
Its ambient image in the space of stacked arrays lies in a fixed subspace of dimension $`D_T`$. Indeed subtract the first array from all others and vary $V,Y$ freely. On $`K_\sigma`$ the affine dimension of this reading is exactly $`d_\sigma`$ by the preceding paragraph. Translating by any fixed target word preserves that dimension.

## 4. Fitting after the columns are chosen

Fix the lifts, prices, projection, $T$, one of the two sides and a possible union $J$ of multiplier supports. By section 3 fix a single affine map from the slacks on $J$ to $`\mathcal L_T`$, choosing its range inside the indicated $`D_T`$-dimensional space. Use the same map on the whole root. There are only finitely many choices needed since there are finitely many sets of physical positions. In particular there is no need to enumerate the real multipliers or preimages.

Paying rows in $M$ are multiplied by fixed positive constants on $J$, since the multipliers are nonnegative and summed over $T$. Discard the outside rows and undo that diagonal scaling in any proposed fit. This cannot increase rank or exceptions. Its image under the **linear part** of the fixed map lies in a space of dimension at most $l$. Enlarge this to a subspace of dimension $l$. The affine offset of the map is fixed. For each column add the span of the images of its exceptional coordinate vectors, of dimension at most $`e_\sigma`$.

To see the simultaneous choice of translations, take the field generated over the rationals by the entries of all these finitely many maps, bases, projections, prices and the vertices of the root and minimum faces. Include affine origins and linear coordinate charts of all the indicated image spaces and their fixed word translates. This field is countable. Choose the tuple of negative points $`q_\sigma`$ in the relative interiors of $`K_\sigma`$, with all their coordinates in fixed affine charts jointly algebraically independent over that field. Such choices exist since the product contains a relatively open set and each nonzero polynomial has a null zero set. Coordinates of zero-dimensional factors contribute no parameters. The chart coordinates are the free variables, with the chart maps themselves included in the field.

For any subset $H$ of columns, the readings have at least $`\sum_{\sigma\in H}d_\sigma`$ algebraically independent coordinates, using full-rank affine coordinate projections for the separate column images. This applies simultaneously to every possible selection of the fixed word shifts. On the other hand a subspace of dimension $l$ in ambient dimension $`D_T`$ has charts with $`l(D_T-l)`$ parameters by normalizing $l$ pivot rows of a basis to the identity. Each fitted column then needs at most $l$ coefficients and each exceptional position one further scalar. Thus
```math
          \sum_{\sigma\in H}d_\sigma
             \le l(D_T-l)+\sum_{\sigma\in H}(l+e_\sigma).
```
This holds even for data-dependent planes and coefficients, since the displayed coordinates are obtained by field operations in those parameters. Take $H$ to consist of the positive summands on the left of (1). The proof has kept the very same negative points on both sides and over all the price choices. It does not add the two transcendence degrees.

## 5. What this does and does not force

The proof selects negative optimizers from whole faces. It makes no genericity assumption on the given pair, on its lifts, on the preimages, on the optimal multipliers or on the fitted table. One cannot replace the selected $`q_\sigma`$ by arbitrary vertices. If the exposed faces are chosen first by a generic control flag as in the prefix report, one can also retain them by taking a global exposing price for each flag and perturbing slightly by the penalties for that flag. Their constancy on both terminal faces keeps the same winners, and the relative generic choice in that affine family forces the same support conclusion by subtraction. This variant need not prioritize a specified endpoint.

The [single-product obstruction](erasures.md) at `702acb6e8d440820c25cbbf248e3b0bd88aec5ad` allows a product to pass all scalar domination tests independently. Here the support must participate in the true lift equations. In particular the same physical support and the same coefficients within a price must remain valid at nonwinners. Even a fit learned from all columns cannot eliminate the indicated departures. Yet **one bank of arbitrary translation-dependent terms** can have full projected dimension. The present argument does not exclude it, nor does it charge two uses of a common position as separate inequalities. The quadratic number of paying positions at many prices therefore gives no new unrestricted asymptotic cost. The [physical decision](../../../../../../OBLIGATIONS.md) stays open.
