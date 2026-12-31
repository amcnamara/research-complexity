# Private entries can freeze two positions but one more suffices

**JOINT · control for the [paid change of factors](pin.md).** The supervisor's [two-ray test](../../reports/2026-12-31-140500-ray-payments.md#two-failure-tests) at `b5ed0993914a` uses an inverse with nearly opposite rows. Tiny private entries can force arbitrarily large scalar length on **every width-two factorization of the selected two-term product**. There is an exact three-position replacement retaining the entire product. I give the realization on a common all-price pair. Nothing here forces a reconstruction to use this subproduct in the presence of other positions.

## 1. Two allowed changes and their cost

Write the selected product on the complete table as $`B_1 Z_1+B_2 Z_2`$, using nonnegative columns on the price side and nonnegative rows on the output side. If $`B_2\ge c B_1`$ for $`c\gt0`$, use $`B_2-c B_1`$ in place of $`B_2`$ and $`Z_1+cZ_2`$ in place of $`Z_1`$. This has the same numerical width. It is the support subtraction of [Gillis, Section 2, p. 3354](https://www.jmlr.org/papers/volume13/gillis12a/gillis12a.pdf#page=6). For general columns put $`G=\min(B_1,B_2/c)`$ entrywise. Then

```math
 B_1Z_1+B_2Z_2=G(Z_1+cZ_2)+(B_1-G)Z_1+(B_2-cG)Z_2 .                  \qquad (20)
```

Each row and column, tested or otherwise, is preserved. On a true lift keep both old positions and add the redundant inequality $`Z_1+cZ_2\ge0`$, or a nonnegative slack tied by an equation. This costs one inequality including when the numerical change alone could use just two. Equation (20) supplies new optimal duals on the sampled rows. At all other prices the original duals can still be used. Disjoint pairs can be treated simultaneously at one additional inequality each on the lift being changed. This calculation alone says nothing about paying for a dense family of overlapping pairs.

## 2. An exact all-price realization

Take $`0\lt u\lt1`$. We may let $u$ approach one arbitrarily rapidly. Start with the segment copies of [the rate test](rate.md) at `434529233716`, widths $`a_0,b_0`$ as in (9), on any supplied pair of polynomial width. In the guard construction take $`i_0=3`$. Add to both bodies one more segment of length parameter $M$ and direction

```math
            E_{u_{1,1}}/2+E_{1,u_{1,0}}+E_{2,u_{1,0}} .
```

Its first-stage payload price is $`1/2-A_1-A_2`$ and the close price is $`2-2A_1-2A_2`$. Other stages vanish. With the chosen cumulative multipliers its endpoint is one exactly when the first mask meets $`\{1,2\}`$. In the old positive lift **repeat** the nonnegativity inequality for one minus this segment parameter. Both copies are charged. Apply (1)–(7) with the new widths $`a'_0=a_0+2`$ and $`b'_0=b_0+3`$. At this point the two true widths are $`a'_0+29b'_0`$ and $`b'_0`$, totaling $`a_0+30b_0+92`$. The stage-one addition does not affect the last elementary guard. Allow all the old labels and true lifts as before. The directions of the two special duplicate slots below can be excluded from the random choice in (13). If also testing (8), use just the original $`b_0`$ positions in (12) with their unchanged product component and masks. The elementary rank argument there still applies, since the extra segment is constant on the grid. The tree can reserve finitely many extra tags.

Select the two split slots $`Z_1,Z_2`$ attached to those repeated inequalities for $`\sigma=0`$. Use the all-zero leaf as the end. Both are eligible. In their separate blocks choose last mask $`e_3`$. Use one intermediate stage for each of two increments in payload column one, and zero increments elsewhere. Choose the two differences $`b_g-a_g`$ to be $`e_i`$ and $`-e_{3-i}`$ respectively for block $i$, with weights one and $u$. Choose $`\gamma_i`$ small enough for the products $`\gamma_i\delta_i\epsilon_i`$ to be the same number $`\kappa\gt0`$. This is possible after fixing the private prices. At the first mixed column (7), in units divided by $`\lambda`$, we get

```math
         D_1=\kappa(e_1-u e_2),\qquad D_2=\kappa(-u e_1+e_2).           \qquad (21)
```

All other mixed columns have zero projection on coordinates one and two. For the last payload the uncancelled elementary differences involve $`e_3`$ only. Indeed the four-history combination of the preceding mixed entries still vanishes at that payload by the common weights and tag rectangle. These slots are read at one physical end, across all prices. The [fixed-average argument](support.md#1-which-data-are-pinned) at `be827cf31474` applies to them.

On ordinary rows split the old multiplier of the duplicate constraint between its two copies in ratios $`1:u`$ or $`u:1`$. At the first-stage masks $`e_1,e_2`$ respectively use different ratios. This is a choice of dual because the old constraint slacks are literally equal. They are both recovered in full by (5). On the special rows the dual is (4). Hence the left column $`B_i`$ of the selected slot has just one private entry $`1/\gamma_i`$ at its own $`w_2`$ in addition to the ordinary coefficients. Each is zero at the other's private entry. No positive subtraction in either direction is possible.

The private entries can be arbitrarily small relative to the common ones. Reserve the first children $`e_1,e_2`$ away from **all** the tagged histories. Once the private prices and their constants are fixed, take a common sufficiently large second payload multiplier on these two first-stage masks and legal descendant prices. The total segment coefficients on these two rows are equal and can grow without bound. After common normalization by the larger share there, those rows give exactly $`(1,u),(u,1)`$, while the two private entries can be made as small as desired. This change uses no second value at a shared node. On all ordinary rows with positive coefficient the ratio lies between $u$ and $`1/u`$. In particular normalizing instead by each column maximum sends their sup distance to zero as $`u\to1`$ and the relative exclusive entries vanish. The two comparison starts have current target differences $`e_1,e_2`$ at the all-zero end. Their active sets include both selected slots.

## 3. Obstruction and escape

Restrict the **sum of the selected products** to all rows and all columns, leaving the rest of the original table aside unchanged. Its rank is two by the private entries and (21). In any nonnegative width-two factorization of this sum the new left matrix is $`B C`$ with $`B=[B_1\ B_2]`$ and $C$ invertible. The two exclusive rows imply $`C\ge0`$. The new right matrix is $`C^{-1}`$ times the old one. Thus at payload one each new direction, up to sign and a positive factor, has first two coordinates of the form

```math
                    (a+u b,-u a-b),\qquad a,b\ge0.
```

This follows from the two cofactors of each inverse row. Its coordinate sum has absolute value $`(1-u)|a-b|`$. The norm is at least $`(1+u)(a+b)/\sqrt2`$. All other payloads still project to zero on these two coordinates. Testing against their sum shows that representing either $`e_1`$ or $`e_2`$ by these slots requires total absolute length at least $`(1+u)/(\sqrt2(1-u))`$. Before erasures the restricted (11) is therefore at least

```math
                         \frac{m(1+u)^2}{4d(1-u)^2}.                  \qquad (22)
```

For this lower estimate even both positions can be made available regardless of the new supports. A restriction to available positions cannot improve it. The claim fixes the product being refactored. It is stronger than testing the two triangular subtractions.

Now apply (20) at $`c=1`$, giving total true cost $`a_0+30b_0+93`$, with unchanged positive lift. On the row with larger first coefficient, $G$ and $`B_1-G`$ are positive. Use

```math
             e_1=\frac{u}{\kappa(1-u^2)}(D_1+D_2)
                         +\frac{1}{\kappa(1+u)}D_1 .
```

The sum of squared lengths is $`(1+3u^2)/(1+u)^2\le1`$. The other row works with the roles exchanged for $`e_2`$. The resulting restricted cost is at most $`m/d`$ before erasures. No right entry was discarded or changed on either old position. Their **old split residuals** and the private-row variables also remain. In particular the segment's net mixed signal on the ordinary probe grid is still zero after including its residuals. This is a failure of a uniform conditioning claim for the two-term cone. It cannot be substituted for the cost of the best solution of the whole table. No cheap all-price input family is asserted.

[Pin.lean](Pin.lean) verifies (20) and [Cost.lean](Cost.lean) a slightly weaker cofactor bound with the same divergence. [Exact controls](cost.py) check 3,456 cofactor rows. [The private-row replay](support.py) uses six rational separations with two blocks of four histories, testing 144 mixed entries and 624 product replacements. The bank sizes there test the algebra. The embedding, face arguments, full cone restriction and width accounting remain hand proofs.
