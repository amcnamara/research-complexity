# Choosing winning vertices still leaves just one common row

**Supervisor negative test · convolution-dec31 · 1 January 2027.** The [retained-witness obstruction](../tickets/cv-trim/result.md) at `bd5bdce9` uses points that can be interior to a winning face. On the two-part face used for the rank bounds, **one common rule for choosing winning vertices** gives the same ceiling. For any supplied exact pair, an admissible common addition costs $`O(D\log D)`$ extra inequalities in total. For every subfamily and every choice of supporting certificates, all but one of the positive rows active throughout the subfamily vanish on that subfamily's own columns. This holds on the entire two-part face, including the prefix columns.

The issue is the order of choices. A large rank on a table of all negative vertices can come from columns belonging to tests where a row is inactive. Demanding vertices in the smaller table does not fix that loss. The example uses **one selected vertex** per test. It gives no ceiling for an analyst choosing the most adverse vertices after seeing the preimages, for all winning vertices together, or for columns outside the tested face.

## Precise test

Use one supplied identity $`R=C+Q`$ of nonempty real polytopes in dimension $`D`$, with $`b,a`$ inequalities in affine lifts, respectively. Both lifts count. Equations are free and fibers may be unbounded. All signed objectives and ties must remain exact under complete redesign. Fix a finite set $`X`$ of target points including $`y`$. At each test $`f`$ let the price $`u_f`$ maximize at $`y`$ and have $`u_f(v)=-1`$ for a common direction $`v`$, after positive scaling. Put $`s_f(x)=u_f(y-x)`$.

The application uses [the family of actual or relative facet tests](../tickets/cv-target-rows/rows.md#a-single-face-with-two-families-of-tests) and [marked edges](../tickets/cv-target-rows/sharing.md) at `75ff62e0`. Fix one initial edge and one layout. Keep **every** choice of marker, order and set in it. One arbitrary admissible price per label suffices. Take $`X`$ to be all vertices of the two-part face $`F`$ on the base. The other endpoint choices within the marked family are included simultaneously. The proof below only needs the stated normalized prices on that face.

For one enlarged pair $`R'=C+Q'`$ there exist a common secondary objective and a single positive preimage table on pairs of target and negative vertices. The secondary objective selects a unique vertex $`q'_f`$ within each negative winning face. Retain any nonempty subfamily $`E`$. At each $`f\in E`$ take any nonnegative certificate representing the positive support deficit at $`u_f`$ by original positive inequality slacks modulo equations. A row is active if its multiplier is positive. On the columns over $`x+q'_f`$, $`x\in X`$, $`f\in E`$, every row active at **all** those tests has zero slack throughout, except for one fixed row with slack $`s_f(x)`$. This row is active in every certificate.

Thus the jointly active rows have rank at most one even on the span of **all differences** of these preimages. This includes both the mixed differences and the affine dependencies used in [the earlier rank test](../tickets/cv-target-rows/rows.md#exact-model) when restricted to these columns. Two labels with different normalized slacks give rank exactly one on mixed differences, by comparing with $`y`$. For the smaller second-part list $`X_2`$, use the empty set as reference. Distinct subset labels agree there and disagree at a singleton. The [one-row necessity](../tickets/cv-trim/labels.md) is a separate author argument.

## A sufficient condition on a finite set of prices

Suppose there are directions $`d_i`$ and readings $`\lambda_i`$ with $`\lambda_i(x)\in[0,1]`$ on $`X`$. Write $`c_{fi}=-u_f(d_i)`$. Assume these numbers are integers in fixed ranges $`[a_i,b_i]`$, and that

```math
 s_f(x)=g(x)+\sum_i \lambda_i(x)c_{fi}
```

with the same $`g`$ for all tests. In particular the following vector is independent of the label, and is annihilated by **every** tested price.

```math
 k_x=x-y-s_f(x)v-\sum_i\lambda_i(x)(d_i-c_{fi}v)
     =x-y-g(x)v-\sum_i\lambda_i(x)d_i .                         \qquad (1)
```

Suppose there is a linear functional $`\ell`$ with $`\ell(v)=0`$, $`\ell(d_i)\lt 0`$ and $`\ell(k_x)\lt 0`$ whenever $`k_x\ne0`$. Write $`r=\dim\mathrm{span}\{k_x\}`$ and $`p_i=\lceil\log_2(b_i-a_i+2)\rceil`$. The common addition below uses at most

```math
                B=2+r+1+2\sum_i p_i                              \qquad (2)
```

inequalities **per lift**, for total at most $`a+b+2B`$. All ranges and directions belong to this test, with no restriction on objectives at which the identity must hold.

**One polygon per varying coefficient.** Take the convex hull of

```math
 P_{ij}=j d_i-\left(j b_i-\binom j2\right)v,\qquad
                0\le j\le 2^{p_i}-1,\quad j\in\mathbb Z .
```

At price $`u_f`$ its score is $`j h-\binom j2`$ for $`h=b_i-c_{fi}`$. Twice the loss is $`(j-h)(j-h-1)`$, so precisely positions $`h,h+1`$ win. Their displacement is $`d_i-c_{fi}v`$. The secondary objective $`\ell`$ strictly chooses the first endpoint.

This is the consecutive parabola of [Bogomolov, Fiorini, Maksimenko and Pashkovich, v2, Lemma 1](https://arxiv.org/pdf/1401.8138v2#page=3). Compare the [common height direction in the earlier tree control](../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/broken-symmetry/addition.md#the-completion-and-the-added-term) and [COST's polygon audit](../tickets/cv-cost/counts.md). For the dyadic count in (2), the hull of $`(t,t^2)`$ for integers $`0\le t\lt 2^{p-1}`$ doubles its number of consecutive points with two inequalities. Put $`U=2^p-1`$. For an old point $`(t,z)`$ use $`t\le j\le U-t`$ and the image $`(j,z+U(j-t))`$. The two endpoint maps are affine, taking old vertices to the old and reflected points since $`t^2+U(U-2t)=(U-t)^2`$. Every intermediate image is on their segment. Convexity gives the converse inclusion. Starting from a point costs $`2p`$ inequalities. The displayed polygon is an affine image. This bit of the cost accounting is prior work.

**Remainder and interval.** In the span of the $`k_x`$, take a simplex with vertex zero containing all $`k_x`$ and with $`\ell`$ strictly negative away from zero. For $`r\gt 0`$ enclose the finitely many normalized nonzero vectors $`k_x/(-\ell(k_x))`$ in a simplex in the section $`\ell=-1`$, then dilate its vertices by a common factor at least $`\max_x(-\ell(k_x))`$ and positive. Adjoin zero. For $`r=0`$ use just zero. This piece costs at most $`r+1`$ rows. Every tested price is zero on it. The last piece is the interval $`[0,L]v`$ with $`L\gt \max_{f,x} s_f(x)`$.

Let $`Z`$ be the sum of these pieces and all the polygons. Use the product lifts for $`R'=R+Z`$ and $`Q'=Q+Z`$. The identity at all prices and (2) follow immediately. At the tested price let $`z_f`$ be the sum of the first winning polygon endpoints and zeros for the last two pieces. It is the unique secondary winner in the exposed face of $`Z`$. A sufficiently small generic perturbation of $`\ell`$ preserves these finitely many strict secondary choices on the vertices and selects a unique vertex $`q_f`$ on each old exposed face of $`Q`$. Use this same secondary objective on the new negative body. Its selected point $`q'_f=q_f+z_f`$ is a vertex, since it uniquely maximizes on an exposed face. This tie choice for a table leaves the full supporting faces unchanged.

**The simultaneous table.** On the positive side keep the old output at $`y+q_f`$. For column $`x`$ move each polygon from its chosen endpoint by $`\lambda_i(x)`$ times its winning edge, use $`k_x`$ in the simplex and take interval parameter $`s_f(x)`$. By (1) the result is

```math
 y+q_f+z_f+\sum_i\lambda_i(x)(d_i-c_{fi}v)+k_x+s_f(x)v
            = x+q'_f .
```

The same negative vertex at two tests cannot require conflicting choices. A vertex of a Minkowski sum has a unique tuple of summand points. Expose it uniquely and vary one summand at a time. Each polygon endpoint index is recoverable since $`\ell(d_i)\lt 0`$ and $`\ell(v)=0`$. Hence repeated vertices fix $`q_f`$, every $`c_{fi}`$ and the entire slack profile. Choose preimages consistently, then extend arbitrarily to remaining pairs. The table convention allows different pairs with equal sums.

At interval parameter zero all components are optimal, including every moved polygon and the old positive output. Hence every active inequality has zero slack there by nonnegativity. Only the interval parameter changes in the actual column. Its upper bound has positive slack at zero, so has multiplier zero. Varying the parameter alone shows that its lower bound has multiplier one in every normalized certificate. This proves the assertion for every subfamily simultaneously.

## Checking the condition on the two-part face

Use the coordinates in [the facet proof](../tickets/cv-target-rows/facets.md#the-price-and-its-ties) and [the two-part restriction](../tickets/cv-target-rows/rows.md#a-single-face-with-two-families-of-tests). In this paragraph $`d`$ is the mode bit, $`x_i`$ are payload bits, $`y_a`$ are ordinary selector bits, and $`v_j`$ are the additional bits. The base point $`y`$ has $`d=1`$ and all other free bits zero. Let $`v`$ be the difference obtained by switching on just $`x_2`$ there. Normalize the two slacks to $`H_\pi/2`$ and $`J_A/2`$. The first point is tight and the switch costs one at every label. These normalizations are possible because the two restrictions have the same positive factor.

On the ordinary modes $`H_\pi/2`$ equals the sum of $`(\pi_a(i)-1)y_a x_i`$ minus the number of pairs of active payload bits. The auxiliary mode has fixed coefficients. On the second part expand $`J_A/2`$ as

```math
 x_2-x_1x_2+\sum_{j\in A}(x_1v_j-x_2v_j)
           +\sum_{j\lt l,\ j,l\in A}v_jv_l .                        \qquad (3)
```

Use the following slots. The readings are affine in the displayed moment coordinates.

| Reading $`\lambda_i`$ | Coefficient $`c_{fi}`$ | Direction $`d_i`$ |
|---|---|---|
| $`y_a x_j`$ | $`\pi_a(j)-1`$ | Singleton payload $`j`$ minus empty payload in mode $`a`$ |
| $`x_1v_j`$ | $`1_{j\in A}`$ | Mixed difference of the two bits in the second part |
| $`x_2v_j`$ | $`-1_{j\in A}`$ | Mixed difference of the two bits in the second part |
| $`v_jv_l`$, $`j\lt l`$ | $`1_{j,l\in A}`$ | Mixed difference of the two bits in the second part |

A mixed difference means the doubleton minus both singletons plus the empty point. Each direction lies in the span of differences of $`X`$. Evaluating the slack differences gives exactly the stated $`-u_f(d_i)`$, independently of how the price extends off the face. All omitted terms go into the fixed $`g`$. In the original ambient coordinates transport these directions by the linear part of the edge normalization.

For $`\ell`$ take the linear part of the affine reading

```math
        -\sum_i\lambda_i - \left(1-d+d x_1+\sum_j v_j\right).
```

It vanishes on $`v`$ and equals $`-1`$ on each direction in the table. Thus $`\ell(k_x)`$ is minus the parenthesized quantity at $`x`$. This is strictly negative except at $`y`$ and $`y+v`$, where $`k_x=0`$. With $`t`$ ordinary modes, $`m`$ payload bits and $`k`$ additional bits, (2) gives

```math
 B\le D+3+2tm\lceil\log_2(m+1)\rceil+4\left(2k+\binom k2\right).
```

If only $`X_2`$ is to be tested, keep the second part and omit all ordinary mode slots. The surcharge is then **linear in $`D`$**. The same calculation works on the second part including $`y`$.

## What the obstruction decides

Even requiring a coherently selected vertex at every test cannot force two jointly active independent rows on the retained witnesses for all polynomial budgets, unless polynomial budgets themselves are eventually excluded. Indeed any supplied sequence of polynomial cost stays polynomial under (2), even at counting order if it started there. No such sequence is assumed to exist. The obstruction uses the specified face and the freedom of an adverse witness choice after redesign. It leaves the [full-table result](../tickets/cv-check-target/review.md) at `495474b1` intact. The large rank of an individual certificate can be visible at vertices selected by other tests, where those inequalities need not be active. This gives neither a general size bound nor a cheap starting pair.

## Control and verification

Take a separate $`(h+2)`$-dimensional control with basis $`v,w,e_1,\ldots,e_h`$. The target is the hull of zero, $`v,w`$ and the opposite pairs $`e_i,v+w-e_i`$. Its positive simplex lift costs $`2h+3`$ rows and a negative point costs zero. Each price with values $`-1,0,-c_i`$ respectively on the basis, $`c_i\in\{0,1\}`$, exposes a facet. The ties include zero, $`w`$ and one point of each pair, giving rank $`h+1`$ modulo the origin. Use both directions in each pair as slots, with coefficients $`c_i,1-c_i`$ and separate column indicators. Here the sufficient condition only needs the coefficients of the displacement to be functions on the finite column list. No affine extension of the column indicators is used. The nonzero remainder is $`w`$. The functional with values $`0,-2,-1`$ respectively selects all earlier endpoints. The common addition takes $`8h+4`$ rows on each side. The resulting price is $`18h+11`$ total for $`2^h`$ actual facets with distinct selected vertices.

[Exact checks](witness_vertices.py) cover 741 integer slope cases and 254 facets with 3,838 columns on these controls for $`1\le h\le7`$. [Lean](WitnessVertices.lean) checks the integer loss and its zero set, the reflection identity, the fixed remainder, the column equation and vanishing of other paying slacks given exhaustion of the deficit. Lean 4.19 with trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. The geometry, application to the supplied price lists and asymptotic inference are hand proofs. There is no independent review of this extension or priority verdict. Earlier controls and evidence were compared at main `2aace5660`.

```sh
d=programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/reports
python3 -B "$d/witness_vertices.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/WitnessVertices.lean")
```
