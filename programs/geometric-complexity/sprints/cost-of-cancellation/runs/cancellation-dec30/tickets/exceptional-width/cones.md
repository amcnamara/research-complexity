# Entire normal cones can leave the exceptional table silent

## What fails even in a system for all real prices

Use [the simultaneous identity (6)](count.md). Let $`t=\lfloor n/2\rfloor`$, $m=n-t$, $`n\ge4`$ and $D=n(n+1)/2$. Include every choice of the selector set $S$ of size $t$ and every independent payload order at each selector. Write $w$ for the corresponding ordered-prefix price, $`P=m^2+1`$, and $E(S)$ for the unordered pairs inside $S$. Define the closed cone

```math
 K_w=\left\{\lambda w-\sum_{f\in E(S)}\eta_f e_f: \lambda\ge0,\ \eta_f\ge0\right\}.                         \qquad (8)
```

Here $`e_f`$ is the coordinate unit vector in the singles and pairs display. Let $`\mathcal U`$ be the union of these cones and both signs of all coordinate rays.

There is an invariant sum $`X=C_n+H`$ and **one** positive system valid on every real price such that

* each base $w$ is a facet normal of $X$,
* each $`K_w`$ is the **whole normal cone** of a face of $X$, of dimension $`1+\binom t2`$ in price space,
* these are $`\binom nt(m!)^t`$ distinct cones, including every label translate,
* $`|J|=O(D\log D)`$ and every unrestricted product has coefficient zero on **all** of $`\mathcal U`$.

One can instead have exceptional rank $D+1$ but exceptional nonnegative width at most $2D$ on $`\mathcal U`$, with the same cone and facet properties. Consequently no choice of rows, columns, submatrices or zero-pattern test **within this family** can yield $`\Omega(D\log D)`$ exceptional width in general. The total width on the tested rows has the sharp order $`\Theta(D\log D)`$ by (7).

The exceptional product count on the **complement** of $`\mathcal U`$ is unrestricted here. The construction disproves a transfer from these tests to that count. It does not give a subcubic lift on all real prices.

## 1. Base rows and the penalties

Write $W$ for the finite family of base prices. All have $`h_{C_n}(w)=P`$, the same squared norm $N$ and the same sum $R=tP+m$ of single prices. Single prices are $P$ on selectors and one on payload. Pair prices are $-2P$ on $E(S)$, two within the payload, and the negative odd numbers from $-1$ through $-(2m-1)$ on each selector's ordered cross pairs.

Choose $L=2$ and put

```math
 H_0=\mathrm{conv}\{2Lv:v\in W\},\qquad X_0=C_n+H_0 .
```

Use the fixed generator columns $x+2Lv$ with $x$ a binary point of $`C_n`$. For $`w\in W`$ the exact slack is

```math
 P+2LN-w\cdot(x+2Lv) = P-v\cdot x+\sum_i \big(L(w_i-v_i)^2-x_i(w_i-v_i)\big).              \qquad (9)
```

This follows by expanding the squares with equal norms, see `normSlack` in [Cones.lean](Cones.lean). Each coordinate term is nonnegative, strictly positive for different integers, and at $v=w$ the first term vanishes for all the chosen prefixes. Thus the unique optimizing point of $`H_0`$ is $2Lw$.

Equation (9) costs $`O(D\log D)`$ equivariant slots by the [common-denominator folds](folds.md#paying-two-products-per-fold). Specifically divide both integer entries by $2P$, use denominator $2P$ and coefficient $2PL$ in the scalar lemma, and multiply the result by $2P$. Include one constant row. For both signs of each coordinate add one good slot per signed coordinate, using its ordinary slack on $`X_0`$ as the column value. The price coefficients of these slots are unit indicators. These choices are equivariant since $`X_0`$ is invariant.

For $`f\in E(S)`$ the lower bound $-2P$ is attained by $`w_f`$, and every optimal binary point has $`x_f=0`$. The exact slack of $`-e_f`$ on the same columns is $`x_f+2L(v_f+2P)`$. Hence every maximizer at $w$ maximizes these penalty directions as well. Throughout (8) the support and slack are the corresponding **nonnegative combinations**. Use the same combinations of good rows, including when $`\lambda=0`$. Extend to other points by fixed convex representations. If a price is represented in more than one way, choose coefficients on an orbit representative, average over its stabilizer and transport. This preserves equality at each column because the listed decompositions transform into other listed decompositions for the same row. It also follows directly here that the normalized single prices recover $S$ when $`\lambda\gt0`$ and then the cross prices recover the orders.

An additional family can be included at the same order of cost. Whenever payload $j$ precedes $k$ in every selector order, $`e_{\{j,k\}}-e_k`$ has value zero on all the maximizing words and nonpositive value on all words. The maximizing $`H_0`$ point also maximizes this direction, since two is the highest pair price and one the lowest single price. One additional slot per ordered pair therefore allows nonnegative combinations with these directions too. For example two ordered blocks of comparable sizes with free internal orders still give $`\exp(\Theta(D\log D))`$ profiles. This extra family is optional and is not used to identify the normal cones.

## 2. Making the cones exact

Let $s$ have entry $1/R$ on singles and zero on pairs. Put $l=-2P-1$ and $`b=l+2^g-1`$ where $g$ is minimal with $`b\ge P+1`$. Add $`Z=\sum_f Z_f`$ on the same coordinates, with

```math
 Z_f=\mathrm{conv}\left\{i e_f-\frac{i(i+1)}2s:l\le i\le b,\ i\in\mathbb Z\right\}, \qquad X=X_0+Z .                                                     \qquad (10)
```

Each polygon is an affine image of the consecutive parabola polygon. The [fold formula](../broken-symmetry/addition.md#a-common-lift-and-all-row-coefficients) at `99aafda93981300a3951a9304f5c920f38526d2a` supplies $2g$ slots with nonnegative equivariant coefficients on **every** price. In detail substitute $i=l+j$. The variable part of a price $u$ is $`j(u_f-(2l+1)(s\cdot u)/2)-j^2(s\cdot u)/2`$. The affine shift cancels from the slack. The same two-scalar coefficient rule therefore works at each coordinate, including ties. These slots cost $`O(D\log D)`$ in total.

For a price $u$ put $`q=s\cdot u`$. The score difference between indices $i$ and $i-1$ in polygon $f$ is $`u_f-iq`$. At $u=w$ this gives a tie precisely at $`w_f-1,w_f`$ in every polygon. Any other price exposing a face containing this sum face must retain each of those ties. Indeed fixing all other components and varying just this one preserves optimality. Consequently $`u_f=w_f q`$ for every $f$, and $`q\ge0`$ by comparison with the next index, which exists by the choice of $b$. The normal cone is exactly the positive ray including zero, so this is a facet. The sum is full dimensional because $`C_n`$ is, as seen from the zero word, singletons and two-bit words.

Now take $`w^\circ=w-\sum_{f\in E(S)}e_f`$. In $`X_0`$ the maximizing face is unchanged. In each polygon outside $E(S)$ the old tie persists, whereas in each polygon over $E(S)$ only $l$ maximizes. A price retaining this face therefore has

```math
 q\ge0,\qquad u_f=w_f q\quad(f\notin E(S)),\qquad u_f\le-2Pq\quad(f\in E(S)).
```

The last comparison uses indices $l,l+1$. The scalar calculations are `jump`, `pin`, `scale` and `bottom` in [Cones.lean](Cones.lean). Conversely these inequalities suffice on every polygon by the consecutive differences, even at $q=0$. They express exactly (8), and every price there preserves the $`X_0`$ face by step 1. This proves the normal cone claim. Its generators are independent by the single entries of $w$. Each cone has a unique generating ray with nonzero singles and hence recovers its profile. In particular their variation is over actual faces of one sum.

## 3. One system everywhere

Use one fixed decomposition per output column for the $`X_0`$ and polygon terms, including fixed lifts of their parts. On $`X_0`$ use the good slots from step 1 on $`\mathcal U`$ and set their coefficients to zero elsewhere. For the remaining prices take any exact finite lift of $`X_0`$ with fixed preimages, declaring its inequalities unrestricted. Set those multipliers to **zero** on $`\mathcal U`$ and use its ordinary support multipliers elsewhere. Finiteness alone suffices, for example by a facet description. Use the polygon systems everywhere. All slots are charged once, including the unrestricted ones used only off the tested family. The membership test for $`\mathcal U`$ is invariant, so the good coefficients on the whole price domain are equivariant. No continuity of multipliers is required by (6).

This is a genuine finite lift if desired. Take variables for the output and all nonnegative column factors. Impose the affine equations (6) for all prices, retaining a basis of their augmented coefficient vectors, a finite set. The fixed columns and convexity give every output point. Conversely all support inequalities follow from the equations and nonnegativity. The representation uses only those paid inequalities and free equations. Thus no compatibility condition from using **one** lift was dropped.

For the full-rank variant add the coordinate box $`[-1,1]^D`$ and use its $2D$ ordinary products as unrestricted on every price. The [rank proof](grid.md#a-fixed-full-rank-exceptional-table-with-linear-width) uses only the two signs of each unit price, already in $`\mathcal U`$. Every required corner occurs in a vertex decomposition of the new output, by taking a generic exposing direction in its open orthant. Within each cone (8) every coordinate preserves the sign at $w$ or becomes zero. The same box corner remains optimal, so the preceding exact normal cone and facet proofs are unchanged. There are at most $`3^D`$ supports of these products over the entire chosen family and the same numerical factorization works throughout. No ranks of overlapping tables have been added.

[Integer checks](cones.py) test the scores, ranks of the tie equations, selector penalties, anchored slacks and the box rank. The finite tests are separate from the general cone and lift arguments.
