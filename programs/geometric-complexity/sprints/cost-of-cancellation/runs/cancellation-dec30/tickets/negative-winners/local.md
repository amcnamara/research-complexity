# Near one price the whole negative count can be unnecessary

Use the [same identity and wall notation](polarity.md) after arbitrary redesign. Take a nonzero price $w$ exposing the join of an edge $e$ and a copy of $`C_{n-2}`$ from the [two-word construction](../merged-fan/edge.md#an-exposed-join-at-any-two-words) at `42e6ad27fc609c811288e93dcfa5b6c69aaf32fa`. More generally the argument only needs at least $`2^{(D/2)\log D-O(D)}`$ distinct target faces between $e$ and $`F_{C_n}(w)`$. This holds for the join by [the larger count](../../reports/2026-12-30-060827-wall-cost.md#the-edge-count-with-a-larger-base) at `729aa48d4576ab3ba5e43497f0b6244b46152ebc`. All logs are binary.

Let $Z$ be the negative lift with $a$ inequalities in its affine hull, removing lineality by a complement. Let $T$ be its linear output, suppressing translation, and set

```math
 Y=\{z\in Z:Tz\in F_Q(w)\},\qquad
 t=\dim(\ker T\cap\mathrm{span}(Y-Y)).
```

Thus $t$ counts hidden directions **within this one face**, including directions of unbounded fibers. It is the dimension of a fiber through any relative-interior point of $Y$. The full lift may have much higher dimension.

**Claim.** Suppose the positive lift is simple and bounded, or allow up to $`2^u`$ active bases covering each relevant edge cone in the original positive lift, with $`u=O(D)`$. For a fixed $`\rho\ge0`$,

```math
 t\le\rho D+O(D/\log D)
 \quad\Longrightarrow\quad
 b=\Omega_\rho\left(D^2(1+a/D)^{-1-\rho}\right).                 \qquad (10)
```

In particular at $`t=O(D/\log D)`$ we get $`b(a+D)=\Omega(D^3)`$. This gives $`\max(a,b)=\Omega(D^{3/2})`$ and permits $`a\le D^{3/2}(\log D)^{O(1)}`$ for the stretch conclusion. At $`a=O(D\log D)`$, even $`t=O(D)`$ forces $`b\ge D^2/(\log D)^{O(1)}`$. These implications require the condition only at **one** such price. They do not assume injectivity of the output on lift vertices.

## Which winners are needed?

Let $`J_e(w)`$ count the projected vertices strictly winning on $`U_e`$ arbitrarily close to $w$. In the notation of [the counterexample](shadows.md),

```math
 J_e(w)=J_e(F_Q(w))\le J_e(Q).                                    \qquad (11)
```

Indeed projection onto $`W_e`$ commutes with taking the winning face at $`w\in W_e`$. A projected strict winner arbitrarily near $w$ belongs to that face by closedness and wins strictly on it at a nearby test. Conversely if $v$ in the open wall gives a unique projected winner on the face, then $`w+\epsilon v`$ is in the open wall and selects it strictly on the full projection for all sufficiently small positive $`\epsilon`$. There are only finitely many outside vertices, all strictly losing at $w$.

In [the incidence bound](polarity.md#consequence-on-one-correlation-wall) replace $`J_e`$ by $`J_e(w)`$ and require the basis condition only for these witnesses. Here is why the original cones still suffice. Choose one exposing price for each of the target faces between $e$ and $`F_{C_n}(w)`$. Add a sufficiently small positive multiple of that price to $w$. The result exposes the chosen face and all its negative winners belong to $`F_Q(w)`$. Approach this result from the open wall, avoiding ties between distinct projected negative vertices. Every sufficiently close winner still belongs to the projected face at $w$. One projected vertex occurs along a subsequence and (11) applies. The limit belongs to the closed positive edge cone for that vertex.

Thus the selected cones cover at least one price relative-interior to each of the target wall faces being counted. This suffices for the injection into covering faces. A supporting equality of the target wall at a relative-interior point of a covering face holds throughout that face. Two different target relative interiors cannot use one covering face. This applies to the smaller basis cones as well. The cone bound of [the original calculation](../merged-fan/incidence.md#counting-the-pieces-of-a-cover) now gives

```math
 \log J_e(w)+u+\tfrac D2\log(b/D)\ge\tfrac D2\log D-O(D).             \qquad (12)
```

The positive lift and the wall are unchanged. This is a restricted set of the original witnesses, complementing the [earlier projected derivative argument](../merged-fan/reversals.md#the-geometric-counting-input). It avoids any need to identify the basis cost after a second projection.

## Charging the exposed preimage

Since $w$ is nonzero, $`\dim Y=\dim F_Q(w)+t\le D-1+t`$. Cap the face if necessary as in [the primal and polar comparison](polarity.md#constructing-the-second-lift), choosing a strict cap for the selected points. It retains the image and the dimension by relative interior approximation. Remove the rows tight throughout $Y$ and any redundancies. With $s$ remaining facets and dimension $h$, we have $`s\le a+1`$, $`h\le D-1+t`$. For a point take the vertex bound one. Otherwise

```math
 J_e(w)\le V(s,h),\qquad
 \log V(s,h)\le \tfrac h2\log(1+s/h)+O(h).
```

For instance, in the complemented binomials use $`\binom pq\le (1+x)^p x^{-q}`$ at $`x=h/(s+h)`$. Also $`h\log(1+s/h)`$ is increasing in positive $h$ by differentiation. If $`a\gt D^2`$, (10) already follows from $`b\ge D`$. Otherwise under its hypothesis

```math
 \log J_e(w)\le \tfrac{(1+\rho)D}2\log(1+a/D)+O_\rho(D).
```

This proves (10) by (12). If instead $`a=O(D\log D)`$, $`b\le D^{2-\delta}`$ for fixed $`\delta\gt0`$ and $`u=O(D)`$, then **every** such preimage has $`t=\Omega_\delta(D\log D)`$ with dependence also on the budget constant. Indeed $`h=o(D\log D)`$ would imply $`h\log(1+s/h)=o(D\log D)`$ along that subsequence, violating (12).

### Near the improved critical budget

If $`a\le(2\gamma)^{-1}D\log D+O(D\log\log D)`$, $`b\le D(\log D)^{O(1)}`$ and $`u=O(D\log\log D)`$, then necessarily

```math
 s=a+O(D\log\log D),\qquad
 h=\tfrac a2+O(D\log\log D),\qquad
 t=\tfrac a2+O(D\log\log D).                                      \qquad (13)
```

To see the concentration in dimension, use the two separate estimates before multiplying in [equation (2)](polarity.md#finite-statement). Write $k$ for the dimension of the projected face in $`W_e`$, at most $D$ and necessarily positive by (12) for large $D$. For $`\lambda=\tfrac12\log(4/3)`$ the two estimates give

```math
 \log J_e(w)\le s\log(3/2)+\lambda\min(h,s-h)+O(D\log\log D)
 =\gamma s-\lambda|h-s/2|+O(D\log\log D).
```

Here the second extension has dimension $`s-h+k-1`$, and its binomial factor contributes at most $`O(D\log\log D)`$ in the log. Compare with (12) and use $`s\le a+1`$. Both $`a+1-s`$ and $`|h-s/2|`$ have order at most $`D\log\log D`$. Since $`h-t\le D`$, this proves (13). Even after removing all rows fixed on the face, essentially the entire negative budget must remain available there. The conclusion holds simultaneously at all the indicated prices of one pair wherever the positive hypothesis holds. The same row may remain available many times.

## A sharpness check for the dimension test

Fix a single such $e,w$, and a price $`v\in U_e`$. The two prices are independent since $w$ exposes more than $e$ and cannot be a negative multiple of $v$ either. Inside $`W_e`$ take the $`D-3`$ dimensional space perpendicular to both. Place there a dual cyclic polytope $P$ with $s$ facets and dimension $`D-3`$. Every vertex is uniquely selected near $w$ on the open wall. Indeed add a sufficiently small multiple of any desired strict exposing form in that space to $v$, then use (11). The prices $w,v$ both vanish on $P$.

Now add the full-dimensional control $H$ of [equation (9)](shadows.md#restoring-full-dimension) with $m=s$ and $`s\ge D`$. Choose its output within the open set so that $w$ strictly selects one lift vertex. This avoids finitely many proper linear conditions on the map. The product extension for $`Q=P+H`$ has $`a=3s`$, is simple, and over $w$ its face is exactly $P$ times that vertex. Hence $t=0$ and

```math
 \min_{e'} J_{e'}(Q)\ge 2^s,\qquad J_e(w)=V(s,D-3).
```

For $`s=\lceil D^{1+\alpha}\rceil`$ and fixed $`\alpha\gt0`$ the latter log is $`(\alpha/2)D\log D+O_\alpha(D)`$, by the binomial formula and $`\binom pq\ge(p/q)^q`$ for $`p\ge q\ge1`$. Thus the local leading exponent at $t=0$ is sharp as a **winner count at a prescribed price**, including the $`\alpha=1/2`$ threshold. This does not show sharpness of the positive cost or protect other choices of exposing price. The residual positive lift is never extracted by deleting $H$. The estimate uses its actual face at the common price.
