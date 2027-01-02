# A polynomial split of the observed pairs cannot supply short separate rational proofs

RATIONAL · [slack](../../../../../../OBLIGATIONS.md) · author candidate. [The menu bound](menus.md) allows unrestricted splitting but requires reuse of denominators. Here **every denominator can depend arbitrarily on the entire input and on the piece**. Instead we put a regularity condition on the values being proved nonnegative. The condition is required only on genuine grid points with one fixed mass and singleton profile.

## Result and cost model

Use [the grid](../../../../MODEL.md), with field width $`w=dJ`$. Suppose the cut loss is a sum of finitely many pieces $`f_i(Y,X)`$ nonnegative on all cut words $X$ at genuine points $Y$. For each fixed word and piece assume its values on the specified profile agree with a polynomial of degree at most $`D\le 2^{w/8}`$ in the **decoded pairs**. We may use just the encodings with zero subtracted fields. There is no demand between grid points. The index set is shared, arbitrarily large and may include zero pieces. This is a condition on the split, not on the representation of the solver.

At each positive value of a piece suppose it is covered by an identity on the word cube

```math
 f_i Q_i=P_i,\qquad Q_i=\sum_a u_{ia}^2,\qquad P_i=\sum_b v_{ib}^2,
 \qquad Q_i(X)\gt0 . \qquad (1)
```

The test covering one word need not cover other words. All bases may be chosen anew with arbitrary real coefficients. There is **no** degree demand in the input on any of these bases. In particular no simultaneous multiplier for the sum is requested.

For every sufficiently large $r$ there is a profile for which the following restrictions force expensive word tests.

1. If the word degree of each piece is at most $`l\ge1`$, put $`h=\lfloor\sqrt{r-2}/(4096l^2)\rfloor`$ and assume $`h\to\infty`$. Some required certificate has a base of degree $`\Omega(h^{1/7})`$. Even without a degree bound, some required certificate needs $`\exp(\Omega(h^{1/7}))`$ distinct ordinary multilinear monomials among its bases. This excludes polynomial and quasipolynomial expanded lists for polylogarithmic word degree. For quadratic pieces one can take $`h=r-4`$.
2. With **arbitrary word functions** for pieces, take $`h=r-2`$ if a test can always be chosen with $`\max_{X'} Q_i(X')\le 2^r Q_i(X)`$ at the word it covers. This comfortably includes the range of the pure denominator. No such bound is needed in part 1.

For a cover these lower bounds concern the worst minimum cost of a test at a positive value, separately for each cost. The proof uses only the words selecting two anchors and arbitrary subsets of the data labels. Each identity need hold only on that subcube. There is no soundness assumption on free inputs in the lower argument.

## One profile, many rays

Use $r$ data labels, $r$ corresponding copies, two anchors and $`r-2`$ fillers. A list denotes the sum of its clique indicators. Use lists of $`r+2`$ masks.

* The base $C$ has one row per data label consisting of that label, the first anchor and all fillers. Add a row with the first anchor and the first $`r-1`$ copies. Add one with the second anchor, the last copy and all fillers.
* For $A$ any subset of the data labels, the first row of $T_A$ takes the data labels of $A$ and the copies outside $A$. Add one row for each pair of corresponding labels taking its unused member, the first anchor and all fillers. Finish with both anchors and all fillers.

All lists have identical singleton counts. Each original and copy appears once, each filler and the first anchor appear $`r+1`$ times, and the second anchor appears once. Write $X$ for the data selected in addition to both anchors. The sum of row losses is zero for $C$ and $`g(|A\cap X|)`$ for $T_A$. The only row of $T_A$ that could contribute is its first one. Each pair coordinate of $T_A$ is of degree at most two in the bits of $A$.

Choose the parameters from [the product estimate](blocks.md) with $`m=1+256t^2`$, $`q=65536m^2t`$, taking the largest $t$ with $`2mq\le h`$. Thus $`t=\Theta(h^{1/7})`$. The choices can be made using an announced degree limit $l$. Use $`B_*=r!`$ to clear every possible $q$ at the same profile. Set $`H=2^{\lfloor w/2\rfloor}`$. Along any direction $T$ equal to one list $T_A$ or the average of $q$ such lists, the following are integer genuine arrays of mass $`M=B_*H(r+2)`$.

```math
 Y_s=B_*((H-s)C+sT),\qquad s=0,1,\ldots,H .
```

Since $`\log_2 B_*=O(r\log r)`$, all entries are at most $`M\lt 2^w`$ eventually. All have the same normalized singletons. Write $G_T$ for the corresponding average of the pure functions. The normalized loss on the indicated words is $`sB_*G_T/M`$.

## Recover a first derivative from grid values

Use $`D\ge1`$ integral, increasing the bound to one if needed. For fixed $X$ extend the pieces by their specified polynomials and form the vector

```math
 v_T(s)=\frac{M}{B_* s}(f_i(Y_s,X))_i .
```

The numerator vanishes at zero by nonnegativity and the base ties. This is a polynomial of degree at most $`D-1`$ after cancellation. At positive integer arguments through $H$ its entries are nonnegative with sum $`G_T(X)`$. Its value at zero is the scaled directional derivative, linear in $`T-C`$. No positivity of the derivative is assumed.

Let $`K=\lfloor H/D^2\rfloor`$. Interpolate at $`K j^2`$ for $`1\le j\le D`$. Each Lagrange coefficient at zero has magnitude $`2(D!)^2/((D-j)!(D+j)!)\le2`$. At one it is multiplied by $`\prod_{a\ne j}(1-1/(Ka^2))`$, which differs from one by at most $`2/K`$. Thus

```math
 \|v_T(1)-v_T(0)\|_1\le 4D G_T(X)/K
 \le 8D^3 G_T(X)/H . \qquad (2)
```

The dimension of the vector does not enter. All sampled values are on the registered grid.

For each fixed $X$ with at least two data labels, each coordinate of $`v_{T_A}(0)`$ is quadratic in the bits of $A$ by linearity of the derivative. It vanishes when $`|A\cap X|\in\{1,2\}`$ by interpolation from zero values on the ray. Therefore

```math
 v_{T_A}(0)=\alpha(X)g(|A\cap X|),\qquad
 \alpha(X)=v_{T_\varnothing}(0) . \qquad (3)
```

Indeed subtract the value at zero times $g$. All coefficients internal to $X$ now vanish by the singletons and pairs. Each first difference at an outside label is affine, zero on singletons and pairs inside $X$, hence zero at zero and on all inside sets. Each second difference for two outside labels is constant, zero by evaluation with one inside hit. This is the exact rigidity argument from [the marked comparison](menus.md#a-positive-piece-must-be-nearly-proportional) with the roles of masks and words exchanged.

Fix two data labels always selected from now on. Denote these two alone by $o$. For the remaining $`r-2`$ bits write $`a(X)=v_{T_\varnothing}(1)`$ and $`b(X)=v_T(1)`$, restoring word dependence in the notation. Then $a$ is nonnegative with sum one. Equations (2) and (3), and linearity on the average, give at every such word

```math
 \sum_i |b_i(X)-a_i(X)G_T(X)|
 \le 16D^3 r^2/H\le 2^{-10r} . \qquad (4)
```

The last inequality holds eventually since $`w/r\to\infty`$. We choose $T$ after examining $a$. There is no enumeration in a claimed separator here.

## Retain one piece on a subcube

Here is a quantitative observation for part 1. For a nonnegative partition of one by polynomials $a_i$ of degree at most $l$ on $n_0$ bits, there is a set of $`h=\lfloor\sqrt{n_0}/(4096l^2)\rfloor`$ bits on which, after setting all other bits to zero,

```math
 \sum_i\max_X |a_i(X)-a_i(0)|\le 1/16 . \qquad (5)
```

In this paragraph zero denotes the empty set of the $n_0$ free bits. Write $a_{iS}$ for multilinear coefficients. For signs $e_j$ substitute independent Boolean bits with means $u$ for $`e_j=1`$ and $v$ otherwise. The expected vector has norm one throughout the unit square. Evaluate this polynomial formally at $`u=z,v=-z`$. The coefficient of $z^j$ has norm

```math
 \sum_i\left|\sum_{|S|=j}a_{iS}\prod_{b\in S} e_b\right|
 \le (20l^2)^j . \qquad (6)
```

To verify the estimate interpolate each variable at $`s^2/l^2`$ for $`0\le s\le l`$. The sum of the absolute coefficients of order $p$ over the Lagrange polynomials is one for $`p=0`$ and at most $`(10l^2)^p`$ for $`p\ge1`$. For the zero node expand the product $`\prod_{s=1}^l(1-zl^2/s^2)`$ to bound the coefficient by $`(2l^2)^p`$. For node $`s\gt0`$ first factor out $`zl^2/s^2`$. The remaining product omits $s$ and has constant of magnitude at most two by the same factorial ratio used in (2). Sum using $`\sum_{s\ge1}s^{-2}\le2`$. Combining the two variables costs $`j+1\le2^j`$.

For a homogeneous sign polynomial $Z$ of degree $j$ one has $`\|Z\|_2\le3^j\|Z\|_1`$ under independent fair signs. For completeness $`\|Z\|_4^2\le3^j\|Z\|_2^2`$ holds even at degree at most $j$. Split off one sign as $`U+eV`$, apply Cauchy–Schwarz to $`\mathbb E U^2 V^2`$ in the fourth moment and bound the result by $`(\|U\|_4^2+3\|V\|_4^2)^2`$. Induct on the bits using the one lower degree of $V$. Interpolate the first and fourth norms by Hölder to get the desired claim.

Averaging (6), using orthogonality and then Cauchy–Schwarz on each level gives

```math
 \sum_i\sum_{|S|=j}|a_{iS}|\le n_0^{j/2}(60l^2)^j .
```

A uniform $h$-subset retains any given monomial of degree $j$ with probability at most $`(h/n_0)^j`$. Summing over positive levels gives expected retained absolute mass at most $`\sum_{j\ge1}(60/4096)^j\lt 1/16`$. This proves (5).

For quadratic pieces there is a shorter choice. Exclude two additional data labels and take $A$ to be just those two. In (3), for this fixed mask the derivative as a function of the word on *all* data labels also has degree at most two, by interpolation on the ray. It vanishes at one and two hits so is a constant vector times $`g(|A\cap X|)`$ by rigidity again. Hence $\alpha$ is constant on our words avoiding $A$, by (3). By (2) on the empty ray, summing the errors over all these words and bounding the variation from $o$ by two errors proves (5) with $`h=r-4`$ and base word $o$.

## Use two unrelated certificates

For part 1 take the $h$ free bits from (5), and for part 2 use all $`r-2`$ remaining bits. Place $q$ disjoint blocks of size $`2m`$ there and take $T$ the average of the lists for the $q$ masks consisting of one whole block apiece. In particular $`G_T(o)=1`$. Put $`c_i=a_i(o)`$. By (4) summed over words on the retained bits, all but at most $`2^{-5r}`$ of the $c_i$ mass satisfies

```math
 \max_X |b_i(X)-a_i(X)G_T(X)|\le 2^{-4r} c_i .
```

In part 1, (5) shows that at most $`1/8`$ of the mass fails $`\min_X a_i(X)\ge c_i/2`$. Choose one index of positive mass passing the applicable tests. Both $`a_i(o)`$ and $`b_i(o)`$ are positive. Use (1) at $o$ on these two inputs, rescaling numerators by $`M/B_*`$ to obtain

```math
 a_i Q_0=P_0,\qquad b_i Q_1=P_1 .
```

Set $`P=P_0 Q_1`$, $`V=P_1 Q_0`$. Both are sums of squares and $`P(o)\gt0`$. In part 1 the relative error gives $`|V-G_T P|\le2^{1-4r}P`$. In part 2 the allowed growth from $o$ gives $`|V-G_T P|\le2^{-2r}P(o)`$. On **any** further restriction preserving $o$ this yields

```math
 \|V-G_T P\|_\infty\le 2^{-2r}\|P\|_\infty . \qquad (7)
```

Suppose the four original lists have base degrees at most $`\lfloor t/2\rfloor`$. Then the product bases have degree at most $t$. Alternatively suppose each list uses at most $`2^{t/4}`$ distinct ordinary monomials. The product lists then use together at most $`2^{1+t/2}`$. As in [the sparse restriction](blocks.md#realization-and-sparse-bases), keep $m$ random bits per block and set all other free bits to zero. Each monomial of degree greater than $t$ survives with probability at most $`2^{-(t+1)}`$. In either case some restriction preserving $o$ gives bases of degree at most $t$. Setting the anchors and two selected data bits to one earlier could only reduce the ordinary monomial count.

Now $G_T$ is precisely the average on the $q$ smaller blocks. Use the [quantitative product functional](menus.md#a-quantitative-form-of-the-product-obstruction) at `9413301a6e653de9abb7ffb0d2cd34de5e999423`. Equation (7) implies

```math
 0\le\Lambda(V)
 \le\left(-2^{-2mq}/1024+2^{mq-2r}\right)\|P\|_\infty \lt 0 ,
```

since $`2mq\le r`$. This contradiction proves both bounds. Only two identities for the same piece on different inputs were multiplied. There is no shared denominator in the hypotheses.

## Scope and checks

This eliminates short rational proofs obtained by polynomial splitting of the observed data under the word-degree or denominator conditions. It also applies if the expressions of the split are not provided but such functions interpolate their values. A circuit can branch on the pairs, change the split abruptly near the common zero face, or use the bits directly. The necessary polynomial regularity on decoded points has not been derived for these operations. Counting the number of submitted fractions alone is insufficient, since any genuine pair array has a decomposition into at most $`\binom{3r}2`$ pure terms by eliminating linear dependencies.

[Scale.lean](Scale.lean) checks the vector interpolation inequality from the coefficient bounds, the linear identities forcing the inside and outside coefficients of a quadratic with the specified zeros, and the relative-error multiplication with unrelated denominators. The tensor estimates have the scope stated in [the first proof](blocks.md#verification-boundary). The grid construction, interpolating polynomial choices, restriction argument and full theorem are hand proofs. To replay use the Lean command in that proof with `Scale.lean` in place of `Localize.lean`. At Lean 4.19.0 all three new declarations report only `propext`, `Classical.choice` and `Quot.sound`. This is an author result. Priority and independent verification remain open.
Run `python3 -B rays.py` here with [checks.py](checks.py) present. It verifies the common profile and exact marked readings for 21,824 mask and word pairs at sizes three through seven, reconstructs every pair coordinate from mask evaluations of weight at most two, checks the field budget symbolically and tests the interpolation bounds through degree eleven. These are finite checks of ingredients, without a verdict on the asymptotic argument.
