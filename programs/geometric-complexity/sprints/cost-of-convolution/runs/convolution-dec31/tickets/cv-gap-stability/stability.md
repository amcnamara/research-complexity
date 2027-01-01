# Linear stability of calibrated directional gaps

**Candidate theorem.** Under [the model and conditions (1)–(2)](walls.md#model), for all real prices,

```math
 |h_R(u)-h_Q(u)-h_{C_n}(u)|\le 2^{30}n\varepsilon\lVert u\rVert_2 . \qquad (7)
```

The factor of order $n$ is necessary even with all widths exact. There is no diameter bound on either image. No closeness of individual optimizers or exact summand premise is used. In particular, the proof applies to any redesign of both lifts.

Put $`F=h_R-h_Q-h_{C_n}`$ and $`H=2^{24}`$. On a single closed domain $`N=N_{ij}`$ the error of addition for $F$ is at most $`\varepsilon`$ times the sum of the two input norms. On every direction using at most three bit positions we have [the local bound (3)](walls.md), $`|F(v)|\le H\varepsilon\lVert v\rVert`$. All norms below are Euclidean unless marked.

## Comparing one coordinate inside a prescribed domain

Call a bit distinguishing if $i,j$ differ there. For each singleton or pair coordinate $a$, use one such bit $k$ and let $l$ be its literal equal to one at $i$. Let $J$ be the positions in $a$ other than $k$. Write $`d_i,d_j`$ for the Hamming distances to the respective words on $J$. The constant-free coefficient vector $B$ of

```math
 3l-l d_i+(1-l)d_j
```

is in $N$. When $l=1$ the score is between one and three, and when $l=0$ it is between zero and two. Top and bottom ties fix the respective assignments on $`J\cup\{k\}`$. Every strict loss at either end is at least one. Hence $`B+e_a`$ and $`B-e_a`$ are in $N$ as well, since the added binary score has range one and is constant on each tied set. Removing the constant in the display has no effect on these comparisons.

The pivot coefficient has magnitude at most three, the other singleton coefficients at most one and the mixed coefficients at most two. Thus $`\lVert B\rVert^2\le 9+2+8`$. Each of $`B,B\pm e_a`$ has norm at most six.

For an arbitrary vector $v$, **even outside** $N$, the following identity has both sums and all their summands in $N$.

```math
 v=V^+-V^-,\qquad
 V^+=\sum_a |v_a|(B_a+\mathrm{sgn}(v_a)e_a),\qquad
 V^-=\sum_a |v_a|B_a . \qquad (8)
```

Here $`B_a`$ denotes the whole comparison vector above for coordinate $a$. Each term uses at most three bit positions. The identity is only for comparing values in (1). We never assume additivity for a subtraction or for prices in different domains.

## Two estimates for the sums

For either sign, $`\lVert V^\pm\rVert\le6\lVert v\rVert_1`$. Let $`L=\lceil\log_2 D\rceil\le8n^{1/4}`$. Indeed $`D\le n^2`$ and $`\ln n\le (4/e)n^{1/4}`$ by differentiation. Balanced binary summation in the cone, padding by zeros, gives

```math
 |F(V^\pm)|\le 6(H+L)\varepsilon\lVert v\rVert_1 . \qquad (9)
```

At any one level the sum of the norms of the inputs is bounded by the sum over the leaves. The local estimate applies separately to each leaf.

Suppose now there are $`h\ge\sqrt n`$ distinguishing bits. We claim that the choices in (8) can satisfy

```math
 |F(V^\pm)|\le (6H+190)n\varepsilon\lVert v\rVert. \qquad (10)
```

**Disjoint groups.** Distribute the $D$ pivot choices among the $h$ bits with multiplicities at most $`\lceil D/h\rceil`$. Each bit occurs in at most $n$ original coordinates and in at most $`\lceil D/h\rceil`$ pivot choices. Join two terms if their sets of bit positions intersect. The maximum degree is at most $`3(n+\lceil D/h\rceil-1)`$. A greedy coloring needs at most $`q\le10 n^{3/2}`$ colors, since $`D/h\le n^{3/2}`$. Use only nonempty colors. Within a color the vectors have disjoint coordinate supports. In particular all partial sums from disjoint parts of the color are orthogonal.

**Error inside a color.** Let its size be $r$ and let $b$ be the square root of the sum of squares of its original entries $`v_a`$. Pad to a power of two $`M\lt2r`$. At level $j$ measured upwards from the leaves, there are $`M/2^j`$ input sums, with total squared norms at most $`36b^2`$ by orthogonality. Thus summing the defect charges over levels costs at most

```math
 6\varepsilon b\sqrt M\sum_{j\ge0}2^{-j/2}
 \le30\varepsilon b\sqrt r .
```

Summing over colors costs at most $`30\varepsilon\sqrt D\lVert v\rVert`$ by Cauchy–Schwarz. The leaf values contribute at most $`6H\varepsilon\sqrt D\lVert v\rVert`$.

**Between colors.** Their sums have total norm at most $`6\sqrt q\lVert v\rVert\le20 n^{3/4}\lVert v\rVert`$. Another balanced summation has at most $L$ levels, so its defect costs at most $`160n\varepsilon\lVert v\rVert`$. This proves (10). The orthogonal sums are the reason a logarithmic factor need not multiply the final bound.

## Few distinguishing bits

Take any unit direction $`u\in N_{ij}=N`$. If the two words differ in fewer than $`\lceil\sqrt n\rceil`$ bits, freeze enough of their common bits to their shared values to reach that many distinguishing positions after allowing the frozen positions to differ freely. Otherwise freeze none. The number frozen is at most $`\sqrt n`$ because the words differ somewhere.

Substituting these constants into the quadratic score of $u$ and dropping the constant term gives a direction $z$. It is in $N$ since both original labels still realize the two extrema on the restricted cube. It also belongs to a domain $N'$ whose two labels differ in at least $`\sqrt n`$ positions. Indeed the frozen positions no longer enter the score, so we may change them in one of the two labels. All these are legitimate boundary prices.

Write $r=z-u$. Only original entries meeting a frozen position can contribute to $r$. There are at most $`n^{3/2}`$ such entries. Each is removed and contributes at most its own magnitude to a surviving singleton. Thus

```math
 \lVert r\rVert_1\le2n^{3/4},\qquad \lVert z\rVert\le3n . \qquad (11)
```

**First compare inside the larger tie.** Use (8) in $N'$ for $u$ and $r$ separately. Denote the sums by $`U^\pm`$ and $`T^\pm`$. Then

```math
 z+U^-+T^-=U^++T^+ .
```

Every term of this equality is in $N'$, even though the isolated price $u$ need not be. Each $`U^\pm`$ has norm at most $6n$ and satisfies (10). Each $`T^\pm`$ has norm at most $`12 n^{3/4}`$, and by (9) and (11) its $F$ value has magnitude at most $`12(H+8)n\varepsilon`$. Applying (1) to the two sums costs at most twice the sum of all five norms times $`\varepsilon`$, hence at most $`78n\varepsilon`$.

**Return to the original domain.** Use (8) there for $r$ with sums $`W^\pm`$. Now

```math
 u+W^+=z+W^- .
```

All four terms are in $N$. The two $`W^\pm`$ obey the same bounds as $`T^\pm`$. The defect here costs at most $`28n\varepsilon`$. Consequently

```math
 |F(u)|\le \big(2(6H+190)+4\cdot12(H+8)+78+28\big)n\varepsilon
 =(60H+870)n\varepsilon\le2^{30}n\varepsilon .
```

All directions are covered, since a nonconstant score has distinct top and bottom labels and a constant score admits any two. Homogeneity proves (7).

## The order in dimension is necessary

Here is an adverse perturbation of **any supplied exact pair**, with no assumption on its price. Let $J$ contain all axes except $`e_1,e_{12}`$, let $`k=D-2`$, $`a=\sum_{j\in J}e_j`$ and $`K=\mathrm{conv}(\{0\}\cup\{e_j:j\in J\})`$. Add $`\varepsilon(K-a)`$ to the positive image and $`\varepsilon(-K)`$ to the negative one. Each added simplex costs $k+1$ rows by a product presentation, using free equations on its span.

The support error is $`\varepsilon(h_K(u)-h_K(-u)-a\cdot u)`$. It is odd, so all widths are unchanged. Both signs of every axis and both calibrations are exact. Since $K$ lies in the unit ball and contains zero, its gap and that of its reflection are each in $`[0,\lVert x\rVert+\lVert y\rVert]`$. Their difference satisfies (1) after scaling, because the target gap is zero on every tested cone. At $`u=a/\sqrt k`$ the absolute error is

```math
 \varepsilon(\sqrt k-1/\sqrt k) .
```

This is $`\Omega(n\varepsilon)`$ as $n$ grows. Thus (7) has the correct order for the anchored, located support error. The example uses a translation, and does not establish the same necessity after optimizing over translations.

## Two different failures of slope or face persistence

**A cap arbitrarily close to a three-label wall.** Use the [opposite cuts (15)](../cv-radon/coverage.md#a-missed-patch-even-with-contact-information) at `9676285ff9568f8a63d7e8e373fd780b59b74c6f`. In the box $`[-1,1]^D`$ impose

```math
 -D+1+a\le\sum_j z_j\le D-1+a,\qquad 0\le a\lt1 .
```

Compare the box at $a$ with the one at zero. For positive prices $v$ the extra support is $`a\min_j v_j`$, by placing the missing mass $1-a$ at a least coordinate. It is the odd reflection on the opposite orthant and zero for mixed signs, where a mixed cube corner still works.

Choose a unit direction $w$ strictly in a top and bottom domain but as close as desired to one of its three-label walls, avoiding the finitely many axis and calibration rays in both signs. Such choices exist by the [three-label exposure](../cv-radon/widths.md#why-an-actual-convex-body-with-these-widths-is-rigid) and a perturbation breaking the top tie. Stretch transverse to $`c=(1,\ldots,1)/\sqrt D`$ by $M$ and then rotate $c$ to $w$. Call this map $L_0$. Add the transformed box at $a$ to the positive body of any supplied exact pair and the transformed box at zero to the negative body. This charges $`4D+4`$ rows total in addition to the original two descriptions.

The error is now the displayed support change at $`v=L_0^\top u`$. For $`v\ge0`$ the angle of $`L_0^{-\top}v`$ with $w$ has tangent at most $`\sqrt{D-1}/M`$ by $`c\cdot v\ge\lVert v\rVert/\sqrt D`$ for nonzero $v$. Thus the changes can be confined to two opposite caps strictly inside the corresponding domains, even as $w$ approaches the wall. Their maximum absolute size on the unit sphere is $`a/\sqrt D`$, by the mean coordinate of $v$ and equality at $w$. All widths and calibrations are unchanged. By the triangle inequality the discrepancy in (1) is at most $`2a/\sqrt D`$ times the norm sum. For every positive tolerance choose $`0\lt a\le\min(1/2,\varepsilon\sqrt D/2)`$.

In the strict positive orthant where coordinate $j$ is the unique minimum, the gradient of the error has norm

```math
 a\lVert L_0 e_j\rVert
 =a\sqrt{1/D+(1-1/D)M^2}.
```

This is unbounded as $M$ grows. At $`x=L_0^{-\top}e_1`$, $`y=L_0^{-\top}\sum_{j=2}^D e_j`$ the error values at $x,y,x+y$ are $0,0,a$. Both prices are in the same target domain. The support difference fails subadditivity there. Small discrepancy supplies neither a slope bound nor a true summand.

**Every original prefix price can lose its face at once.** Take $`n\ge4`$ and the first two bits as selectors in the [checked prefix scores](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79`. The first singleton $`e_1`$ is a tied label for every order array, and each selector coefficient is the same positive $P$. For $`0\lt\tau\le\min(1,\varepsilon/2)`$ take as a counterexample body

```math
 X=\mathrm{conv}(C_n\cup\{e_1+\tau e_2\}).
```

Its support is within $`\tau\lVert u\rVert`$ of the target by the displacement of a single given point, so (1) holds. All axis intervals remain exact because the coordinates stay in the unit cube. The two-bit calibration prices ignore $`e_2`$, hence (2) persists. Yet the extra point scores $`P+\tau P`$ and is the sole maximizing point at **every** original order price. This concerns the visible geometry, with no small description assumed for $X$.

Even the pair $`R=X+[0,B e_1]`$, $`Q=[0,B e_1]`$ for arbitrary $`B\gt0`$ has the same single positive maximizer across the order prices, now translated by $`B e_1`$. The common segment costs two inequalities per side. More generally an arbitrarily large common addition changes none of the support differences or gap discrepancies. Any robust price argument must allow the contacts to move.

## Verification

[Sums.lean](Sums.lean) proves the orthogonal tree estimate by induction given the within-domain bound, closure and squared norm identities. It also checks the two-domain cancellation of errors under the displayed scalar bounds. Both declarations print only `propext`, `Classical.choice` and `Quot.sound`. Use the [pinned invocation](walls.md#verification-boundary) with `Sums.lean`. The grouping, bit freezing, combination of bounds and adverse examples are hand arguments. With `python3 -B sums.py`, [finite controls](sums.py) checked $972$ signed sparse comparisons, $42$ substitution identities, the color and depth constants through $n=1000$, and $64$ squared stretch comparisons. They give no verdict on the general proof or priority.
