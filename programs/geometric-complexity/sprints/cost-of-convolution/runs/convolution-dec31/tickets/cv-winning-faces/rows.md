# When does vanishing slack control a feasible displacement?

The [dimension obstruction](projection.md) applies to a visible displacement space. This audit separates **all physical rows** from **the support of a certificate**. In particular the latter can pay the entire loss in one row while the required space is the full ambient space. The failure occurs in a direct facet description.

## Reading rows on the chosen columns

Keep the exact pair $`R=C+Q`$ and a price $u$ with $`f=C^u`$, $`B=Q^u`$. Let the positive lift have an affine equation space, nonnegative affine slacks $`s_i`$ with linear parts $`M_i`$, and affine output $`p_0+Pz`$. At every tested pair choose any preimage $`z(x,q)`$ over $`x+q`$. Equal sums need not share preimages. Test all vertices of $B$ or all of $B$. Assume $X$ includes a tight and a losing target point, as do the lists here. Write $H$ for the span of all differences of chosen preimages, $M$ for the vector of row linear parts and

```math
              d=\dim P(H)=\dim\big(\mathrm{conv}(X)+B\big).
```

For a set $J$ of physical rows, measure rank by $`\dim M_J(H)`$. For a support certificate the nonnegative multipliers give on the equation space

```math
              \sum_i\lambda_i s_i(z)=h_R(u)-u(p_0+Pz).
                                                            \qquad (4)
```

Here we use only this identity. Such multipliers exist by finite-dimensional linear programming duality at a finite attained support. Let $`I=\{i:\lambda_i\gt0\}`$. On the columns, (4) is the target deficit $`h_C(u)-u(x)`$. At a tight target point all rows in $I$ vanish for every winning translate and every preimage. A row in $I$ pays on this list if it is positive somewhere on these columns.

**All rows with nonzero slack somewhere.** Their rank on $H$ is at least $d$. In fact if $`v\in H`$ and $`Mv=0`$ then translation along the entire line preserves feasibility from every feasible point. The output is bounded, so $`Pv=0`$. Thus $P$ on $H$ factors linearly through $M$ on $H$. Rows tight throughout the columns already vanish on $H$. For this argument unbounded fibers pose no difficulty.

Even the ordinary rank of the full matrix of slack **values** on the columns is at least $`d+1`$ for $`d\gt0`$. Its column span contains $`M(H)`$. If the two were equal, each column of values would be $`Mv`$ for a direction $`v\in H`$. As $`Mv\ge0`$, translation through nonnegative multiples of $v$ preserves feasibility. Boundedness forces $`Pv=0`$. The map from $`M(H)`$ to the visible differences would vanish on these spanning columns, contrary to $`d\gt0`$. Thus at least $`d+1`$ distinct actual inequalities are nonzero somewhere, even if the lift has lineality or recession rays.

In particular, for every target vertex tested, $`d=D`$ for the full moment hull by the empty, singleton and doubleton words. Even the free cube of $k$ bits in the second part of $X$ gives $`d\ge k(k+1)/2`$ by the same argument after coordinate restriction. This is a basic affine dimension charge. A bound of $r$ on **all** varying row directions on $H$ gives a space of dimension at most $r$ simply by taking $`P(H)`$ and moving every column to one tested winning column.

## The first failed step for certificate rows

Let $`r=\dim M_I(H)`$. If all but $s$ rows of $I$ are tight throughout these columns then $`r\le s`$. Choose a linear right inverse $J$ of $`M_I:H\to M_I(H)`$. Choose one tested maximizing preimage $`z_*`$. For any column $z$ put

```math
            v_z=J M_I(z-z_*),\qquad
            s_I(z-v_z)=0,\qquad
            \dim P J(M_I(H))\le r .                               \qquad (5)
```

These statements follow from the equations and the row readings. Equation (4) puts the adjusted output in the **supporting hyperplane**. The unproved condition is

```math
             M_i v_z\le s_i(z)\quad\text{for every }i\notin I
                              \text{ and every column }z .        \qquad (6)
```

Under (6) these are feasible moves into the actual face. Then (1)–(3) of [the projection argument](projection.md) force $`r=\Omega(D)`$ for every one of the prescribed facets on all vertices, and $`r=\Omega(n)`$ on the displayed $X$ or $`X_2`$. A common right inverse satisfying (6) is a sufficient extra condition. Any other argument confining feasible corrections to $r$ fixed visible directions would give the same bounds. Low rank on the mixed differences alone is an even weaker restriction than low rank on $H$.

## One paying facet, exponentially many winning vertices

Use dimension $`h+1`$ for $`h\ge1`$. Write points as $`(t,z)`$ with $h$ horizontal coordinates and use the price $`u(t,z)=-t`$. Take

```math
\begin{aligned}
 C&=\{(t,z):0\le t\le1,\ \lvert z_i\rvert\le 1+t\},\\[0pt]
 Q&=[0,1]\times[-1,1]^h,\\[0pt]
 R&=\{(T,Z):0\le T\le2,\ \lvert Z_i\rvert\le2+T,\ \lvert Z_i\rvert\le3\}.
\end{aligned}
```

At each height $T$ the horizontal boxes in the sum are nested and the box from $`t=\min(T,1)`$ is feasible and contains every other one. Thus $`R=C+Q`$ exactly. This is one common addition, valid at every signed objective with every tie. The direct descriptions cost $`2h+2`$ negative and $`4h+2`$ positive inequalities, **$`6h+4`$ total**. Free independent lines may be appended to either lift without changing the example.

The exposed target facet and the negative winning face both have height zero and radius one. The positive facet has radius two. At its center only $`T\ge0`$ is tight. Thus every certificate has just this row with multiplier one, by (4) at the center and at any positive height. It pays $t$ on all the designated columns. Its rank on $H$ is one and its mixed differences vanish.

For a **single** winner $`q=(0,\eta)`$, subtracting $`t(1,\eta)`$ from $`(t,z)+q`$ leaves horizontal coordinates $`z+(1-t)\eta`$ of magnitude at most two. Even a selected vertex works. For **all** winners, let $`(\alpha,\beta)`$ annihilate a putative $S$. By (1) the top box of $C$ cannot have larger support than the bottom at either sign. Hence

```math
            \alpha+2\|\beta\|_1\le\|\beta\|_1,\qquad
           -\alpha+2\|\beta\|_1\le\|\beta\|_1 .
```

This forces $`\alpha=0`$ and $`\beta=0`$. Therefore $`\dim S=h+1`$. Even nonlinear choices within a smaller fixed space cannot work. In (5) simply returning $T$ to zero at fixed horizontal coordinates fails at $`(1,3\varepsilon)`$ for any sign vector $`\varepsilon`$ because the side inequalities become false. The dimension argument excludes a better common choice of line as well.

### Cone versus dimension

For the same boxes, require the vectors **subtracted** from the columns to belong to the fixed cone

```math
          K=\{(s,w):\lvert w_i\rvert\le s\quad(1\le i\le h)\}.
```

The single-winner corrections above all belong to $K$. On the column formed by $`(1,2\varepsilon)`$ and $`(0,\varepsilon)`$, a feasible correction in $K$ must have $`s=1`$ and $`w_i=\varepsilon_i`$ to reach the radius-two box. Thus every ray through $`(1,\varepsilon)`$ is needed if corrections are generated by nonnegative combinations of a fixed list **inside** $K$. These are the extreme rays since the section at height one is a cube, and the height-zero section is just zero. The cone has $`2^h`$ such rays, dimension $`h+1`$ and just $`2h`$ describing inequalities. This is a priced failure of charging one row per required cone generator. The requirement that the generators lie in $K$ matters.

## Binary target control

In dimension $`2h+1`$ let the height be $`0\le t\le1`$. The other coordinates are $h$ pairs, each subject to

```math
              0\le z_1,z_2\le 1,\qquad z_1+z_2\le1+t .
```

The resulting $C$ is binary. In each pair the section at $t$ is the convex hull of $`(0,0),(1,0),(1,t),(t,1),(0,1)`$. It equals the bottom triangle times $`1-t`$ plus the top square times $t$ by the vertices and the inequalities. Taking the product across pairs at the same height proves the assertion for the full body. Let $`Q=\{0\}\times[0,1]^{2h}`$. For $R$ keep the two height bounds and use, in each pair,

```math
             0\le Z_1,Z_2\le 2,\qquad Z_1+Z_2\le3+t .
```

The reverse inclusion into the sum follows by giving $C$ the two coordinates $`(Z_i-1)_+`$ in each pair. If both entries exceed one, use the sum bound. Otherwise the nonzero residual is at most one. This verifies the full identity. The cost is $`4h`$ rows for $Q$ and $`5h+2`$ for $R$, with a free equation on $Q$.

Again take price $`-t`$. Every point in $Q$ wins, and $`t\ge0`$ alone certifies the exposed facet of $R$ in every certificate, by inspection at height zero with every horizontal coordinate one. For an annihilating price with vertical component $`\alpha`$ and horizontal pairs $`(b_j,c_j)`$, the excess of the top over the bottom support of $C$ is

```math
              \alpha+\sum_j \min\{(b_j)_+,(c_j)_+\}.
```

The requirement in (1) for both signs forces $`\alpha=0`$ and $`b_jc_j\le0`$ for each pair. The image of the annihilator in each coordinate pair is a linear subspace missing the strictly positive quadrant, of dimension at most one. Thus $`\dim S\ge h+1`$. Conversely the subspace of prices with $`\alpha=0`$ and $`c_j=-b_j`$ has dimension $h$ and bottom support equals full support there. Its annihilator suffices by (1). This gives the sharp dimension $`h+1`$ on this binary control.

## Which target conclusions survive?

There is a separate cost audit even on the original target.

* At an actual facet of $`C_n`$, the sum face contains a translate of that facet, so is itself a facet of the full-dimensional $R$. In the full irredundant visible facet description of $R$, only that row is tight at a relative interior point. Every certificate there uses just this row. This benchmark charges **all** facets. For a supplied $Q$ with $N$ vertices the counts are at most $`\binom{2^n N}{D}`$ for $R$ and $`\binom{N}{\dim Q}`$ for $Q$ of positive dimension, zero for a point. Each facet is determined within the affine hull by a spanning list, and every sum vertex comes from a vertex pair. This unrestricted-budget observation coexists with (3) and gives no small-budget guarantee.
* For any supplied lift and supplied support inequality at **one** prescribed price, counting that valid inequality also as a redundant physical row costs one additional positive row. The certificate using the row itself has rank one on $H$, zero on all mixed differences. Total cost changes from $`a+b`$ to $`a+b+1`$. The statement uses only the given right-hand side in (4). This defeats a universal charge to **each chosen certificate** at a prescribed facet at that extra cost, conditional on the starting pair. Other certificates remain available. Charging one additional inequality separately for each of a large family would have a different cost.

Neither observation bounds the union of all possible supporting rows on a small target lift. The box examples address even every certificate in their direct descriptions. The missing implication for the unrestricted price is a bound forcing simultaneous feasible corrections, or some other common restriction on row use, from the two inequality budgets alone. Boundedness controls the entire slack map. It does not provide (6) for the paying submap.
