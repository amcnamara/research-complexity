# Geometry · Removing unbounded directions by padding the fractional prices

**Supervisor candidate, 30 December 2026.** Suppose finer and finer finite nets of fractional prices admit common numerical width $r$. At this fixed size, suppose the additions stay within bounded distance of affine spaces of dimension $d$, with no bound along those spaces. One obtains the **whole continuous family** at smaller sizes. The price map is fixed before any observed price, and one column works for all of them, including ties and losing translations.

For fixed $d$ the loss in side length is a constant. For growing $d$ there is a quantitative penalty. For instance, a near-cubic width lower bound on the continuous family would require polynomially many unbounded directions in the [subcubic finite witnesses](../tickets/check-finite-box/review.md). This is a conditional statement. The new bound does not settle the continuous width or the same-size planar question.

## Statement

Use $t$ selectors and $`p,q`$ payload labels on two shores. Index a payload edge by $`e=(a,j)`$. Let $`0\lt\delta\le 1/128`$, $`1-\delta\le X_e\le 1+\delta`$ independently, and $`P\gt pq(1+\delta)`$. At each selector $i$ split each edge weight in any nonnegative amounts between its endpoints. The **observed** totals at endpoints are $`b_{iv}`$. For selector bits $y$, payload bits $x$, and $`k=\sum_i y_i`$, the loss is

```math
 L_w(y,x)=P(1-k)^2-\sum_e X_e x_a x_j+\sum_{i,v}b_{iv}y_i x_v.           \qquad (1)
```

This is $P$ minus the score on binary singles and pairs. The price $w$ ranges over this compact convex family $W$. Its linear coordinates recover $P$, the $`X_e`$ and $`b_{iv}`$. Constants on this slice are linear in the price using the first selector single divided by $P$. One selector and empty payload give a fixed winning word.

Width $r$ on a set of prices means one nonempty real polytope $Q$ and nonnegative factors of length $r$ whose dot product at a price and a visible column $`c(y,x)+z`$ equals

```math
 L_w(y,x)+h_Q(w)-w\cdot z,\qquad z\in Q.                                 \qquad (2)
```

Here $c$ is the vector of singles and unordered pairs and $`h_Q`$ is support. The same column is used even at different decompositions of its sum. This prices the common table or an exact tested outer lift. Free equations and unbounded auxiliary fibers are allowed. We do not bound a lift of $Q$ or claim equality on other objectives.

Assume a sequence of finite nets of mesh tending to zero in $W$ admits width at most $r$. Additions can change with the net. In the span of the tested prices their projections lie within a fixed finite distance of affine spaces of dimension at most $d$, which can likewise change. Write $`d_0=\max(1,d)`$. Choose positive integer sizes $`t'\le t,p'\le p,q'\le q`$ with

```math
 \frac{t'}{t}\le\frac1{3d_0},\qquad
 \frac{p'q'}{pq}\le\frac1{3d_0}.                                          \qquad (3)
```

Then the whole smaller family with the same contrast and penalty has width at most $r$. For any new valid penalty $`P'\gt p'q'(1+\delta)`$ it has width at most

```math
 r+2+p'q'+t'(p'+q').                                                     \qquad (4)
```

In particular the second condition in (3) depends only on the **area** fraction.

## A fixed reading on the unbounded space suffices

Here is the part of [RED's sector extraction](../tickets/planar-limits/sectors.md) at `8428d611b26fd618c71e40b4fb462b3a318ca71e` that works in every finite dimension. Translate the additions and project to the price span $U$. Pass to a subsequence with the linear spaces converging to $`E\subset U`$ of dimension at most $d$. For **any** fixed restriction of prices to $E$, the entire slice of $W$ with that restriction admits one witness of width $r$, if nonempty.

For clarity, first reduce each addition to at most $`2^r`$ points. Retain one optimizing point for a price of each support of the nonnegative row vector. The column for the common winning word plus this point vanishes in the supported entries and therefore the point wins for every price with this support. Take the hull, keep the factors at the retained columns and interpolate. Choose one presentation per visible sum. Projection works by the same rule. Repeat labels to keep the list length fixed.

On a common subsequence all pair differences either converge or tend to infinity in norm with a limiting unit direction. The latter directions lie in $E$ by the transverse bound, even if their norms diverge at different rates. Bounded differences partition the labels into classes. Between distinct classes the limiting direction is independent of the representative. Away from the finitely many hyperplanes perpendicular to those directions, each price eventually has just one top class. These prices are dense in $W$ because every direction is nonzero in $U$ and $W$ is convex and spans $U$.

Choose a point on the requested slice, approximate it in $W$ by such generic prices and retain one recurring top class. Its weak comparisons with all other classes hold throughout the slice, since they depend only on the restriction to $E$. Each point on the slice can therefore be approached along segments to a strict price for this class. With one class there are no comparisons.

Center the selected class at one of its points on each net. Its points converge to a finite list. For each coordinate normalize the fixed column entries over all words translated by these labels so that their maximum is one, setting unused coordinates to zero. Pass to a common limit of the columns. At any strict price, nearby net rows eventually have their optimizers in the class. For these rows all entries of (2) on the retained labels are uniformly bounded, since the class has bounded diameter and prices stay in a compact set. Nonnegativity bounds each rescaled row coordinate by the same bound, using a column attaining one. A convergent subsequence for the row now gives (2) with the hull of the limiting points. Pass from strict prices to the slice by the same boundedness. Columns were fixed before these row limits. Interpolation, and choosing once among presentations of any sum, completes the proof. This reasoning also works if only the divergent directions of the retained pair differences are known to lie in $E$.

## Keeping the readings constant by using spare labels

Write the left amount minus right amount as $`D_{ie}`$. Coordinates for the calculation are

```math
 z_e=(X_e-1)/\delta,\qquad z_{ie}=D_{ie}/(1-\delta).
```

The full unit box in these coordinates is feasible since $`|D_{ie}|\le 1-\delta\le X_e`$ suffices. Conversely every legal allocation has $`|z_e|\le1`$ and $`|z_{ie}|\le(1+\delta)/(1-\delta)`$. The price depends affinely on these coordinates. We will only use them to check feasibility. The map of **visible** prices below is single-valued.

Take the linear part of the map from $z$ to the restriction of $w$ to $E$. Its image has dimension $`s\le d`$. In this image choose a basis of maximum absolute determinant among images of points of the unit box. This is possible by compactness. Use that basis for the output, calling the resulting map $A$. Take a matrix $B$ with one chosen box preimage per basis vector as columns. Thus

```math
 AB=I_s,\qquad |B_{ij}|\le1,\qquad \sum_j |A_{ij}|\le1\quad\text{for every row }i.       \qquad (5)
```

Indeed replacing just one basis vector by any image of the unit box shows that its coordinate there has absolute value at most one. Maximizing over signs gives the last assertion. This is the determinant argument in [Awerbuch and Kleinberg, STOC 2004, Proposition 2.2](https://www.cs.cornell.edu/~rdk/papers/OLSP.pdf#page=4). When $`s=0`$ no compensation is needed.

Choose $`t'`$ active selectors and a $`p'`$ by $`q'`$ payload rectangle. Reserve two types of coordinates.

* The weight coordinates of the rectangle.
* **All** the amount-difference coordinates of the active selectors, including those outside the rectangle.

Write $J$ for their diagonal coordinate projection. There is a choice such that the sum $m$ of the absolute entries of $`AJ`$ is at most $`1/3`$. In fact independent uniform subsets of the fixed sizes capture any weight with probability $`p'q'/(pq)`$ and any difference with probability $`t'/t`$. Use (3) and sum (5). This choice can be fixed for every input, and the smaller instance can be relabeled onto it.

Place the smaller weights and amounts on the active rectangle. For each outside edge choose a hidden endpoint, left if possible. On every active selector pay the entire outside weight to this endpoint. In the word embedding, all hidden bits and unused selectors are zero. These outside edges then contribute zero loss. This explains why small projection of the weight box alone would not suffice.

Start at a reference with all weights one, all payments even except for these forced outside payments. Let $b$ be the change from this reference in the active rectangle, zero elsewhere. It is supported on $J$ and satisfies

```math
 \|A b\|_1\le m (1+\delta)/(1-\delta).                                    \qquad (6)
```

For a correction parameter $`u\in\mathbb R^s`$ add $`(I-J)B u`$ on the free coordinates. To preserve full payment to each hidden endpoint we must also add $`C B u`$ on the forced outside differences. Here $C$ copies the corresponding outside weight coordinate to each such difference with coefficient $`+\delta/(1-\delta)`$ for a hidden left endpoint and $`-\delta/(1-\delta)`$ otherwise. It is zero elsewhere. In particular $`JC=C`$.


Set the change in reading equal to zero by solving

```math
 (I_s-A(J-C)B)u=-A b.                                                     \qquad (7)
```

Indeed $`\|Bu\|_\infty\le\|u\|_1`$ and $`\|A(J-C)Bu\|_1\le m\|u\|_1/(1-\delta)\le(2/5)\|u\|_1`$. The square matrix in (7) has trivial kernel. By (6) the right side has norm at most $`2/5`$, so $`\|u\|_1\le2/3`$. Every free coordinate stays in the unit box. Forced differences continue to be legal even at equality, and the active rectangle is unchanged.

Although the smaller input can have several allocations, $`A b`$ depends only on its observed price. For any endpoint coefficients $`l,r`$ and payments $`a,b'`$ along one edge,

```math
 (l-r)(a-b')=2(la+rb')-(l+r)(a+b').
```

Sum over the rectangle. Each reading of the payments uses only endpoint totals and the weights, by linearity on visible prices. Thus the correction is affine on the observed input. The active totals have no contribution from outside edges at visible endpoints, while totals at hidden endpoints use the fixed choices and the corrected weights. Inactive payments also depend affinely on the input. Homogenizing with the selector price gives one linear map $R$ from smaller prices into the fixed slice. This holds even for a different fixed input penalty.

## Transferring the common addition

First keep the same penalty. Apply the slice argument and take the smaller addition to be $`R^\top Q`$. For each translation choose one preimage in $Q$, once for all prices. Use the column of the embedded word and that preimage. Support and translation differences pull back exactly, and (1) is identical for these words. For any collision of visible sums choose one presentation once. Thus all prices use the same columns.

For a changed penalty, embed the actual word when $`k=1`$ and the fixed winning word otherwise, retaining the translation. Add the following nonnegative terms only for words with $`k\ne1`$.

```math
 (P'-\sum_e X_e)+P'((k-1)^2-1)
       +\sum_e X_e(1-x_a x_j)+\sum_{i,v} b_{iv} y_i x_v .                 \qquad (8)
```

Here the data are those of the smaller instance. Each term or summand separates into a price and a word factor, giving (4).

## A quantitative consequence for growing dimension

Take $`t=p=q=n`$ and $`3d_0\le n`$. Put $`l=\lfloor n/\sqrt{3d_0}\rfloor`$, $`h=\lfloor n/(3d_0)\rfloor`$. Partition $l$ selectors into groups of at most $h$ and use the entire smaller payload square in **each** group. Use (3) at the original penalty for each group. When testing the smaller price at new penalty, change only its selector penalty to the original value before restriction to a group. This is linear on the tested family.

As in [SLACK's selector recombination](../tickets/overlapping-columns/overlap.md) at `7cdccc0a25df9dfc2cc158bef3ed1e6fe103e2ec`, sum the pulled back additions. For each translation fix a decomposition into group translations. When exactly one selector is on, use the actual word in its group. In every other table use the fixed winning word. When the count differs from one, use the winning word everywhere and add (8) just once. This includes translation losses in every group, with one choice of column per visible sum. The continuous balanced width therefore satisfies

```math
 b_{\rm cont}(l)\le\lceil l/h\rceil r+3l^2+2
               =O(\sqrt{d_0}\,r+l^2).                                    \qquad (9)
```

For example suppose $`b_{\rm cont}(l)\ge c l^3/\log^a(2l)`$ uniformly at large sizes for fixed $`a\ge0`$. Take net witnesses at width $`O(n^\nu\log^2(2n))`$, $`\nu=(3+\log_2 7)/2`$, as in [the finite-box review](../tickets/check-finite-box/review.md) at `e5ed1e52779830593c1ee3ad8331f7b0903cd0c5`. Absorb the quadratic term and substitute $`l=\Theta(n/\sqrt{d_0})`$. This forces

```math
 d_0=\Omega\left(n^{(3-\nu)/2}/\log^{1+a/2}(2n)\right).
```

For $`3d_0\gt n`$ this is immediate. This does not bound the escaping dimension of any actual sequence from above. Neither the hypothesized lower bound nor a full-size transfer follows.

## Adverse case and verification

At equal sizes a mere relabeling cannot make even one varying edge weight constant while preserving all word losses. Fix one selector and take the mixed difference in the two payload bits. It recovers the negative of that edge weight. The spare coordinates matter to this proof. Also, a payload split lacks the unique active selector used in (9). An arbitrary set of tests on separate payload rectangles need not lift at the same visible totals.

[Exact checks](fractional_padding.py) give 24,768 word comparisons over six cases including pure weight readings, payment readings, mixed readings and distinct allocations of identical totals. [Lean](FractionalPadding.lean) checks local algebra only. The compactness, choice of coordinates and width transfers are hand proofs. The determinant argument is prior. Priority of the combination and independent verification remain open.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30
python3 -B "$d/reports/fractional_padding.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/reports/FractionalPadding.lean")
```
