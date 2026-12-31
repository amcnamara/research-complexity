# Exact singleton recovery can require dense stable combinations

**FOURIER · author result on the [sign test](../../../../TRANSFER.md).** One can make a sparse decoder span arbitrarily bad for a particular method of proving the lower bound. Even if one chooses new linear combinations after seeing the span, the least possible support cost weighted by squared norm for a lower frame bound of one on all surviving dimensions can be exactly half the dimension. A basis of the same span can have unweighted cost smaller by a logarithmic factor. The separation survives mixing polynomially many sign translations per vector.

This is an obstruction to a proof step. The sign inequality and both grid lower targets remain open here. The transformation deliberately changes the decoder while preserving the recovered functions. Choosing the decoder again can undo it.

## The proposed estimate and its loss

Use the real Hilbert space of vector functions on uniform signs, with $`\|f\|^2=\mathbb E\|f(x)\|_2^2`$, $`p_f=\Pr[f(x)\ne0]`$, and singleton projection $`P_1`$. Delete dependent columns from the supplied $`v_i`$, leaving the same span $V$ at no larger mean activation $`s=\sum_i p_{v_i}`$. For the remaining column map $A$, put $`R=(I-P_1)A`$. The exact survivors are

```math
 H=A\ker R=V\cap\mathrm{im}(P_1),\qquad
 \Delta=\dim H=\dim\ker R.
```

In particular the constant coefficient is constrained. For any finite family of vector functions $`f_a`$ use the price

```math
 C=\sum_a p_{f_a}\|f_a\|^2 .
```

Suppose on a subspace of $H$ of codimension at most $r$ the family has lower frame bound $b$, meaning $`\sum_a|\langle f_a,h\rangle|^2\ge b\|h\|^2`$ there. Summing on an orthonormal basis gives

```math
 b(\Delta-r)\le\sum_a\|P_1 f_a\|^2
 \le 2\sum_a p_{f_a}\big(1+\ln(2/p_{f_a})\big)\|f_a\|^2 . \qquad (1)
```

Omit zero functions. For a unit scalar linear form $h$, multiplying $`\cosh t\le e^{t^2/2}`$ over its coefficients gives $`\Pr[h^2\ge t]\le2e^{-t/2}`$. Integrate the minimum of this bound and $p$ to bound the second moment restricted to any event of probability $p$. By scaling and adding this holds also for a unit vector linear form. Use Cauchy on the support with $`h=P_1 f/\|P_1 f\|`$ when the numerator is nonzero. This is the sign version of the [earlier covariance argument, (1)–(2)](../../../../../simultaneous-linear-queries/runs/queries-dec31/tickets/slq-metric/covariance.md).

For the normalized supplied columns, $`C=s`$ and the last side is at most $`2s(1+\ln(2L/s))`$ by concavity. When $`\Delta\gt0`$, $`s\ge1/2`$ by flipping a sign with nonzero coefficient in a survivor. More generally if total squared norm is polynomial in $L$ and $`C=O(s)`$, the same logarithmic order follows by weighted concavity. The missing step is obtaining $`b=\Omega(1)`$ on a constant fraction of $H$ at this activation price. Small positive eigenvalues cannot be discarded on the grounds that $A$ is injective.

### Checks on exact dependence

For $`m\ge4`$ use the columns $`x_1x_2x_3`$ and $`x_1x_2x_3+\epsilon x_1+\delta`$. If $`0\lt|\epsilon|\lt1`$ and $`\delta=0`$, both have full support, $`\Delta=1`$, and their normalized total singleton mass is just $`\epsilon^2/(1+\epsilon^2)`$. At $`\epsilon=\delta=0`$ a duplicate disappears and no singleton survives. With both parameters nonzero, however small, the constant and cubic rows together prevent any nonzero survivor. A dense change of basis extracting the difference repairs the small-mass test in the first case. This motivates optimizing over all combinations.

For the [opposite control](../../../../TRANSFER.md#what-would-close-the-problem), take the point indicators of the rows of the all-ones matrix minus twice the identity. Its eigenvalues are $`m-2`$ and $`-2`$, so the singleton matrix has rank $m$. Activity is $`m/2^m\lt1/2`$ and $`\Delta=0`$. Indicators on the whole cube recover all scalar linear functions and the ratio $`\|P_1 f\|^2/(p_f\|f\|^2)`$ for each indicator is $m$. Thus a uniform constant in (2) below would be false on general spaces.

## A sharp obstruction

Start with **any** list on $m\ge1$ signs with $j\ge1$ outputs, length $L$, mean activation $s$, maximum activation $t$ and full singleton recovery $`\Delta=mj`$. Fix a positive integer $k$. Take

```math
 q\ge10+6\lceil\log_2 k\rceil,\qquad n=m+q,\qquad d=nj .
```

There is a list on $n$ signs with $j$ outputs, full $`\Delta=d`$, length at most $`L+qj`$, mean activity at most $`8s+qj`$ and maximum at most $`8t+qj`$. It can be taken independent. It has this simultaneous property.

* For each scalar component of a new function $f$, take any real linear combination of any components of the list at up to $k$ translated arguments $`g\cdot x`$, with coordinatewise sign multiplication and fixed $g$ per translation. All choices and coefficients may differ between components. In particular dense basis changes on the measurement coordinates and output coordinates are allowed. Then

```math
                 \|P_1 f\|^2\le 2p_f\|f\|^2 . \qquad (2)
```

* Consequently $`C\ge b(d-r)/2`$ for **every** family in this allowance with the indicated frame bound. For $`b=1,r=0`$ the minimum is exactly $`d/2`$. For each output take both $`(x_i\pm x_l)/\sqrt{2(n-1)}`$ on every unordered pair of distinct input coordinates. On the singleton space the two outer products add to the coordinate pair projector divided by $`n-1`$. Summing gives the identity. Each function is active on half the words. These functions are in the unshifted span.

We give a hand proof. No probability of error, finite precision or budget on decoder coefficients is imposed.

### Functions of the extra signs

Write $`Y=\{-1,1\}^q`$. For each element $a$ of any prescribed finite index set, choose a real function $`r_a`$ on $Y$ orthogonal to the constant and all coordinates. We can arrange the following. On **every** $`E\subseteq Y`$ of size at least $`|Y|/16`$, the restrictions of any at most $k$ functions

```math
                     y\longmapsto r_a(b\cdot y)
```

with distinct pairs $`(a,b)`$, $`b\in Y`$, are linearly independent modulo the restrictions of affine functions. Thus if their combination agrees with an affine function on $E$, all its coefficients vanish.

To see this, fix the pairs and $E$, and take rows of $E$ witnessing the rank of the affine restrictions, at most $`q+1`$ rows. Choose as many additional rows of $E$ as there are pairs, one at a time. At each step require all accessed entries $`(a,b\cdot y)`$ to be disjoint from entries used on previous rows. Each previous row forbids at most $`k^2`$ choices, and within a row all entries are distinct. The choice of $q$ gives $`2^q/16\gt(q+1+k)k^2`$ (check at the least allowed $q$ and double for each increment). Set all accessed values on the initial rows to zero and prescribe an identity matrix on the new rows. For each $a$, fewer than half the values have been assigned. On the remaining set the affine functions have full rank, since a nonzero affine form vanishes on at most half the cube by a coordinate flip or is a nonzero constant. Thus the orthogonality constraints can be met by the remaining entries.

This witnesses a nonzero minor polynomial after parametrizing the orthogonality subspaces. A product of one such polynomial per test is nonzero. Fix a simultaneous choice off its zero set. Rational values would suffice.

### A four-value test for affine functions

First replace each column by its odd part $`(v_i(x)-v_i(-x))/2`$. This preserves all the linear responses and costs at most twice the old mean or maximum. Regard an odd function on $m$ signs as its table $z$ on the representatives $`x_1=1`$. Identify that chart with subsets $S$ of the other $`m-1`$ positions by flipping the entries of a fixed base word. Linear functions on the full cube correspond exactly to affine functions on the chart.

For $`|S|\ge2`$ choose one $`i(S)\in S`$ independently of the base word, for instance the least position. Put

```math
 (Dz)(S)=z(S)-z(S\setminus\{i(S)\})-z(\{i(S)\})+z(\varnothing)
```

and put zero on the remaining sets. The kernel consists exactly of the affine tables. Induct on set size to recover the base value plus the sum of the increments on the singletons.

On representatives of the enlarged cube, now with extra signs $`y\in Y`$, replace each odd table by

```math
               F_M z(S,y)=z(S)+M r_S(y)(Dz)(S). \qquad (3)
```

Extend oddly by simultaneous negation of **all** signs. Use the same functions and parameter $`M\gt0`$ for the entire list. The transformation fixes every linear response on the old signs. Add the $`qj`$ new coordinate functions, one per extra sign and output. The second term in (3) has zero singleton projection since on each chart row it is orthogonal to affine functions of $y$.

Only four locations of the odd list are needed per request, counting the displayed $`z(S)`$ once. For a uniform random base, each of those locations for each fixed $S$ is a uniform representative. Hence some base gives the claimed mean bound. Every base gives the maximum bound. The extra coordinates are charged separately. Deleting dependent columns preserves the span and both upper bounds.

### Taking the limit without assuming bounded coefficients

It suffices to prove (2) for scalars. Add over outputs and use the probability of the union of their supports for the vector. Enlarge the permitted scalar space by allowing **all** chart tables $z$ inside (3). Since the functions are odd, a translate whose first sign is negative can be replaced by the negative of the opposite translate. After merging, a scalar function has the form

```math
 F(S,y)=\underbrace{\beta^\top y+\sum_g z_g(S_g)}_{U(S,y)}
         +\underbrace{M\sum_g r_{S_g}(b_g\cdot y)(Dz_g)(S_g)}_{B(S,y)} .
```

Here $`S_g`$ is a fixed symmetric difference applied to $S$, and $`b_g`$ is the translation on $Y$. At each $S$ the at most $k$ pairs $`(S_g,b_g)`$ are distinct. The terms $U,B$ are orthogonal. The second is orthogonal to all singletons.

If (2) fails for arbitrarily large $M$, take a sequence tending to infinity with unit counterexamples. Pass to a subsequence with fixed translates and fixed support $T$ in the chart times $Y$, of density $`p\lt1/2`$ since the projection is contractive. Take convergent subsequences of $U,B$ separately, since both have norm at most one in a fixed finite space. On each chart row the tag functions are independent on $Y$. Thus each coefficient $`M(Dz_g)(S_g)`$ is bounded, even if the original tables $`z_g`$ diverge. Each $`Dz_g`$ tends to zero. Modulo the affine kernel, $D$ has a bounded inverse on its image in these fixed dimensions. The distance of $U$ to the linear functions therefore tends to zero, since translations preserve the affine chart space.

The limit has the form $`F_*=h+B_*`$, with $h$ linear and each row of $`B_*`$ in its tag span. We have $`\|F_*\|=1`$, $`P_1F_*=h`$, $`\|h\|^2\ge2p\gt0`$, and $`F_*`$ vanishes outside $T$. We do not assume it still has support exactly $T$.

On any chart row where $`T^c`$ has conditional density at least $`1/16`$, the tag property forces $`B_*`$ to vanish identically on the row and $h$ to vanish on its portion of $`T^c`$. Thus $h$ vanishes on more than $`1/2-1/16\gt3/8`$ of the words. A nonzero scalar linear form with that many zeros has precisely two nonzero coefficients of equal absolute value. Indeed with three or more, fix all but three nonzero positions and absorb signs so the three coefficients are positive. The zero choices form an antichain of size at most three among eight subsets. This follows also by counting the six maximal chains, each subset belonging to at least two chains. The cases of one and two coefficients follow by inspection. In particular $`h^2`$ is either zero or $`2\|h\|^2`$ pointwise.

It follows that

```math
 \|h\|^4=\langle F_*,h\,1_T\rangle^2
 \le\|h\,1_T\|^2\le2p\|h\|^2 .
```

All inequalities must be equalities. Hence $`F_*=c h\,1_T`$ with $`c=1/(2p)\gt1`$. Take any chart row on which $h$ is not identically zero. On either its part of $T$ or its part of $`T^c`$, whichever is larger, $`B_*`$ agrees with an affine function. By the tag property $`B_*`$ is zero on the whole row. This contradicts $`h=c h\,1_T`$ there. This proves (2) for all sufficiently large finite $M$, uniformly over the allowed choices. No quantitative bound on the required $M$ is needed.

## Consequences at the assigned sizes

**Sign blocks.** For large $u$ take $`k=u^a`$ rounded up for any fixed $`a\gt0`$, the least allowed $q$, $`m=u-q`$ and $`j=u`$. On the old signs use the [pattern indicators](../../../../TRANSFER.md#the-test-space) of width at most $`h=\lfloor\log_2 u\rfloor`$. The new length is at most $`u\lceil m/h\rceil 2^h+qu\le u^3`$ eventually. The supplied independent list has mean at most its maximum, at most $`8u\lceil m/h\rceil+qu=O(u^2/\log u)`$. The optimal price in (2) for unit floor on the full target is $`u^2/2`$. In particular a constant lower bound on a fixed positive fraction of the singleton dimensions is impossible for **any** choice with $`C=O(s)`$, even allowing arbitrarily many terms and arbitrary dense recombinations. This includes normalized bases of comparable mean activity.

**Checked full grid.** One can realize the obstruction on sign differences of a legal grid policy. Start at side $m$ with the [checked scheme](../../../../../simultaneous-linear-queries/runs/queries-dec31/tickets/slq-check-address/review.md) or any exact scheme of worst cost $`t_0`$ and length $`L_0\le m^3`$. Keep those readings for the leading square and store each entry outside it once. The length is at most $`m^3+u^2-m^2\le u^3`$. For the first $m$ rows and $u$ outputs form the odd sign decoder by subtracting answers on complementary bit words, appending direct readings for the $q$ extra outputs. It uses at most $`2t_0+mq`$ indices. Apply (3) to this decoder, keeping its dictionary. Each sign answer is a linear function of the request for every matrix, so the added term cancels identically. Use direct readings for the last $q$ rows. The resulting odd sign decoder has cost at most $`4(2t_0+mq)+qu`$.

For any bit word $c$ use half this decoder on $`2c-\mathbf1`$ plus half one fixed answer on the all-ones word, available at cost at most $`t_0+u^2-m^2`$. This is a single common list after union. Subtraction on complementary bit words gives exactly the transformed columns as functions, since the offset cancels. For all other requests use at most two base-$`m^4`$ digits on the old square ($`u^4\le m^8`$ eventually), plus the stored entries outside it. Thus the worst cost is $`O(t_0+uq)`$. The checked upper rate survives. So would either hypothetical strict saving $`o(m^{3/2})`$ or $`o(m^2/\log m)`$. For comparison at the checked rate one may even take $`q=\lfloor u/\log_2 u\rfloor`$ and $`k=2^{\lfloor(q-10)/6\rfloor}`$.

**Scope of the loss.** An invertible change of basis of the stored scalars, accompanied by the inverse change of decoder, leaves the response span fixed. Its actual activation count must be recomputed. Equation (2) still holds. But the same store in this example permits the old decoder without the added term. In fact averaging over *all* tag translations removes that term and the new linear rows, and the latter can be handled directly. We have no lower bound on optimized activation via (2) alone. The [logarithmically weighted price](../../../../../simultaneous-linear-queries/runs/queries-dec31/tickets/slq-metric/covariance.md) in the earlier test can still be of order $d$ on the example by using the tight frame of pairs. The refuted step is passage from a cheap basis to a stable family at comparable **unweighted** activation energy. It leaves open a rank argument without such a family or an argument first choosing an alternative decoder.

## Attribution

The [sprint reduction](../../../../TRANSFER.md) and [sign blocks](../../../../SPRINT.md) are used at `bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699`. The same pin covers the covariance test and the [earlier instability results](../../../../../simultaneous-linear-queries/runs/queries-dec31/tickets/slq-metric/result.md). Their bounded-width regroupings concern contributions of stored directions to each answer. Here the objects being recombined are whole functions of the request, with no restriction on width in the label index. The [grid review](../../../../../simultaneous-linear-queries/runs/queries-dec31/tickets/slq-check-address/review.md) is at `abd149c26812e2b05651285c69e6307c2260ebcd`. Its rate is used only for the example.

[Casazza, Heinecke, Krahmer and Kutyniok, v3, Theorems 4.4–4.5](https://arxiv.org/pdf/1009.3663v3#page=8) ([publication](https://doi.org/10.1109/TIT.2011.2160521)) optimize the number of nonzeros for unit vectors under frame operator constraints, measured in a fixed coordinate basis. Here the functions lie in a prescribed larger space, only a subspace needs the lower frame bound, norms can vary and activity counts vector rows. The nonvanishing polynomial argument for simultaneous independence is standard, compare [Malikiosis, v2, Proposition 2.3 and Theorem 1.2](https://arxiv.org/pdf/1602.09012v2#page=4) ([publication](https://doi.org/10.2140/pjm.2018.294.159)). Full spark for a whole time-frequency orbit on a noncyclic group is impossible. We need only short translation lists restricted to large subsets modulo affine functions. Neither paper is a premise of the proof. Priority is open.
