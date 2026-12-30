# Dependence of disjoint row contrasts with one aggregate coordinate

**Confirmed for both widths.** I checked [the assigned statement](https://github.com/amcnamara/research-complexity/blob/916648f8b8f3453f86e3ccb472c5aa48aba4cde7/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/aggregate-ports/statement.md) and [argument](https://github.com/amcnamara/research-complexity/blob/916648f8b8f3453f86e3ccb472c5aa48aba4cde7/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/aggregate-ports/span.md#L1-L82) of `aggregate-ports` at `916648f8b8f3453f86e3ccb472c5aa48aba4cde7`. All seven files matched the default pin. The disjoint contrasts must be dependent modulo $W$. For $`h=s-2(q-1)`$, reading coordinates away from the removed rows gives the stronger estimate

```math
\dim Q \ge \dim W \ge \binom h2+h(m-1).
```

The reason the subtraction of $`q-1`$ is unnecessary is that all corrections can be made on removed rows. This is a consequence of the dependence test. The verdict covers the two assigned conclusions. See [verification and prior exposure](checks.md).

## Model and proof strategy

Let $m$ be a positive multiple of four, $`s=9m/2`$ and $`w\in\{1,2\}`$. In a generator of $P$ the bits are independent, the row pairs form a partial matching and each unmatched row takes one exit with repeatable labels. We see bits, pair and exit flags, the first $w$ own-port products per bit and only the sum $U$ of later products on labels in $T$. The $`3m`$ port rows are distinct and the displayed dimension is $`D=(1+w)m+\binom s2+sm+1`$. Fix $`P+Q=R`$ for nonempty real polytopes and a real affine lift of $R$ with $b$ inequalities and free equations. Assume

```math
n\ge3,\qquad q=\binom{n+1}2,\qquad
|T|=k\ge 2(n+1)(n-1)+2q,\qquad b\lt(3/2)^n .
```

For an entire maximizing face $`F_A(u)`$ let $`L_A(u)`$ be the linear span of its differences. Form $W$ by summing $`L_P(u)\cap L_Q(u)`$ over the integer scores of infinity norm at most ten and aggregate coefficient four. It matters that the two faces in each intersection have **the same score**.

Fix any $q$ disjoint external pairs with their prescribed fallbacks. Index them by edges $`e=ij`$ for $`0\le i\lt j\le n`$. For external rows $`a,b'`$ and exits $`\alpha,\beta`$, put

```math
v_e=\mathbf e_{E_{ab'}}-\mathbf e_{Y_{a\alpha}}-\mathbf e_{Y_{b'\beta}} .
```

Set $`X_0=1`$ and let $`X_1,\ldots,X_n`$ vary freely over bits. The hull of $`p_e=X_iX_j`$ is $`C_n`$, full dimensional in $`\mathbb R^q`$ by the empty, singleton and two-element supports. We require a whole family of exposed affine copies, with direction columns $`c_e+\epsilon_e v_e`$ for all binary switch vectors $`\epsilon`$. The $`c_e`$ must be fixed throughout.

## Switches inside the coefficient bound

Exclude from $T$ every label having any designated row among the external endpoints. At most $`2q`$ labels are lost. Use $`2n-2`$ fresh labels per index including zero. Bind a port by requiring its own-exit flag to equal its label bit.

Join consecutive copies of each index by links from port three to port two. Permit just the pair or the two own exits on each link. Bind both ends. At each endpoint copy group the first port with the unused end port. On the interior copies group successive first ports in twos. This gives $n$ groups of two ports per index. Assign one group to each incident edge. Each interior group reserves the single path link between its copies. These links are distinct.

Use a first port in each group for a cross link, with the same pair and exit permissions. Bind only the end at $j$. The unbound end at $i$ reads the individually visible product $`Z_e`$. The other port in each group is a bound gate. It may exit to its own label or pair with its external endpoint. Each external endpoint may pair with that gate, take its fallback or pair with its external mate. All other rows take one specified exit. Each of the three ports of each active label has a role. In particular all aggregate products on active labels are bound.

Pay two for each permitted pair and one for each permitted exit. Add the first root bit. For every bound port with bit $x$ and own flag $y$, subtract $`x+y`$ and add $`2xy`$ when that product is individually visible. Add $`2U`$ once. Subtract $`2(3-w)+1`$ per selected inactive label in $T$ and one per other selected inactive label. Call the result $`u_0`$. On a generator the deficit $`\delta=s+1-u_0`$ counts one per forbidden **row**, the root failure, each binding disagreement and the inactive losses. Each inactive loss is at least its bit, since every grouped product there is bounded by the bit. This remains true if every such port takes its own exit.

Write $`t_e`$ for the external pair flag. Use the linear score

```math
u=2u_0+\sum_{\epsilon_e=1}(t_e-Z_e)-\sum_{\epsilon_e=0}t_e .
```

The aggregate coefficient is four. An inactive bit costs at most ten. An active bit has at most three doubled binding penalties and a possible positive root bonus. Pair coefficients are at most five, exit coefficients at most two in magnitude and separately visible products have magnitude at most four. All entries are integral. Only $`O(m)`$ are nonzero per score. No efficient enumeration of all switches is assumed.

### Independent check on the total switch reward

Write $d$ at a row for its forbidden-choice indicator. Start at either gate with pair flag $a$, own flag $f$ and bit $g$. For the incident external flag $t$ we have $`a+t\le1`$ and $`a+f+d=1`$. Hence $`t\le g+d+|f-g|`$.

If the gate and cross-link port are on different copies, orient their reserved link from the gate copy toward the other copy. Let its two flags be $`l,r`$ and its bad-row flags $`d_L,d_R`$. Subtraction of the two row equations gives $`l-r=d_R-d_L`$. For the destination bit $x$ this implies

```math
g\le x+|g-l|+d_R+|r-x| .
```

A gate and reader or source on the same copy incur no link cost. At the reader this gives $`t\le x+A`$ for its bit $x$ and the accumulated loss $A$. At the source continue through its binding and the cross link, paying the source disagreement and the reader's bad-row flag. The same subtraction gives $`t\le y+B`$ for the reader flag $y$. If $t=1$ then $`1-xy\le(1-x)+(1-y)\le A+B`$. If $t=0$ the reward is nonpositive. Disabled switches also pay at most zero.

The losses used by different edges are disjoint. Each reserved link serves one incidence. Row penalties and binding penalties are separate entries. A forbidden pair between two groups loses the reward of **both** rows. Thus total switch reward is at most $`\delta`$, and the final score is at most $`2(s+1)-\delta`$.

## What varies on the whole face

Zero deficit forces constant bits along each path, the root fixed to one and all inactive bits zero. The two flags on each cross link equal $`X_j`$, so $`Z_e=p_e`$. The gate pairs have flags $`1-X_i,1-X_j`$. The two fallback flags must be $`X_i-t_e,X_j-t_e`$. Thus $`t_e`$ can be one exactly when $`p_e=1`$, and switch reward zero forces $`t_e=\epsilon_e p_e`$. Every input has exactly one such completion. This attains $`2(s+1)`$. The preceding bound excludes any positive deficit, with gap at least one.

The reader products recover $p$. Every row choice just described is affine in $p$, since $`X_i=p_{0i}`$ for $`i\gt0`$. All other displayed products are bound or zero and

```math
U=(3-w)(2n-2)\sum_{i=0}^n X_i .
```

In particular a fallback can never change a product, even at an own-label exit, because its row's designated label, if present, was excluded. Changing one switch changes exactly the three indicated **formulas** by $`p_e v_e`$. These identities on generators extend to their convex hull. The whole maximizing face is therefore an affine image $`c+A_\epsilon C_n`$ with the required columns, using fixed row assignments for every switch vector.

## Recovering the target from a single equation

Suppose the contrasts were independent modulo $W$. In that quotient start with all contrast columns and replace them one at a time. At edge $e$ the two possible columns are $`c_e`$ and $`c_e+v_e`$. They cannot both lie in the span of the other current columns because their difference is the current independent column. This selects one switch vector whose linear part $A$ is injective modulo $W$.

For its score $u$, full dimension of $`C_n`$ gives $`\mathrm{im}(A)=L_P(u)`$. Write $`B=L_Q(u)`$ and let $`\pi`$ quotient by $B$. If $`\pi A x=0`$, then $`Ax\in L_P(u)\cap B\subseteq W`$, so $x=0$. Choose a linear left inverse $J$ of $`\pi A`$ and a point $`y_0\in F_Q(u)`$. On the output $z$ of the given lift impose just the free equation $`u\cdot z=h_R(u)`$. All points of the exposed sum have lifts, and

```math
F_R(u)=c+A C_n+F_Q(u),\qquad
z\longmapsto J\pi(z-c-y_0)
```

maps that entire face onto $`C_n`$. The first equality follows by adding nonnegative support deficits. For surjectivity take the same $`y_0`$ for every target point. The equation and affine readout keep the $b$ inequalities. Unbounded fibers and arbitrary real coefficients are harmless.

This contradicts [Kaibel and Weltge, Lemma 2 and Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3). Their symmetric-matrix model duplicates the off-diagonal coordinates and places the singles on the diagonal, a linear isomorphism. Their definition allows any polyhedron with an affine map and counts facets, at most $b$ here.

For the strict threshold, the rectangle argument needs no extra inequality for an empty row. At binary support $Y$ the slack $`(1-|X\cap Y|)^2`$ is affine in the correlation coordinates for fixed $X$. For nonempty $X$ it vanishes somewhere. Fix one lift point per column. Each lift inequality gives the rows where it binds on the entire lifted zero face and the columns where it is slack. These rectangles cover positive entries because a face is determined by the defining inequalities tight on it. Include the empty row in each rectangle. Every column point has some slack inequality, since otherwise the ray from it through a point with a different output would stay feasible and have unbounded image. Each rectangle avoids singleton intersections and covers at most $`2^n`$ of the $`3^n`$ disjoint pairs by the cited proof. Thus $`b\ge(3/2)^n`$, ruling out independence.

## An independent dimension count

Take a maximal collection of row-disjoint contrasts independent modulo $W$. It has at most $`q-1`$ members. Remove their endpoints and retain any $`h=s-2(q-1)`$ untouched rows. There are at least two because $`m\ge2q`$. Every contrast on the retained rows is congruent modulo $W$ to a linear combination of the selected contrasts, by maximality.

Read only the retained pair coordinates and all but one reference exit per retained row. Every selected contrast reads as zero, so **each retained contrast has the same reading as a vector in** $W$. Using reference exits at both ends yields every pair unit. Subtracting the contrast with a changed exit from the reference contrast gives each nonreference exit unit, using any other retained row as its mate. The reading of $W$ is therefore surjective onto $`\binom h2+h(m-1)`$ coordinates. Finally every intersection defining $W$ lies in $`\mathrm{span}(Q-Q)`$. This proves the stronger count and both requested inequalities.

The `faces` obligation still needs a way to charge simultaneous overlap to lift size. Large affine dimension of $Q$ alone supplies no superpolynomial price.
