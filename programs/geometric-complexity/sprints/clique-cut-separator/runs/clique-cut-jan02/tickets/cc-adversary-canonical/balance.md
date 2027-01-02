# Two probability laws for the total payment

ADVERSARY · [transfer](../../../../../../OBLIGATIONS.md) · author candidate. Here is a probability formulation of the [unrestricted criterion](criterion.md) at `698b34f3469531f467ef6c76fd45b7273eb7938b`. It allows the designer to share every numerical contribution, including the terms paying for bit disagreement. A proposed lower bound may use one pair of probability laws on genuine **words**, with an inverse polynomial gap at polynomial width. The laws must compare the **same** observations before and after sampling a mismatch. They may depend on the candidate observations.

## Test

Use $n$ raw bits on the two promised lists $X,Y$ and let $\sigma$ be the minimum shifted Hamming width over all positive decreases. Give each genuine word $x$ one vector $`f(x)\in[0,1]^s`$, chosen arbitrarily. Include the constant coordinate $`f_0=1`$ for free. Set $`m=3(n+1)(s+1)`$.

Seek one forbidden word $y$ and two probability laws $P,Q$ with disjoint supports on together at most $m$ genuine words. Write $`d_x=H(x,y)`$ and use $`[g]=\mathbb E_P g-\mathbb E_Q g`$. For every coordinate $i$, including zero, and each digit $j$ require
```math
 \begin{aligned}
       \left[ f_i(x)\frac{\mathbf1_{\{x_j\ne y_j\}}}{d_x}\right]&=0,\\[0pt]
       0\le [f_i(x)/d_x]&\le \Delta,\qquad
          \Delta=[1/d_x]\ge\frac{2}{n(1+\sqrt m)},\\[0pt]
       \sum_x\left(\frac{P(x)-Q(x)}{d_x}\right)^2 &\le\Delta^2 .
 \end{aligned}                                                       \qquad (36)
```
The first line compares the observation carried by a uniformly sampled mismatch at a given position. Summing gives identical expected observations under the two laws. In the second line the change of weight is by the reciprocal of the actual distance.

* If $`\sigma\le s`$, there are observations for which (36) fails. In fact they prevent even the second line's lower inequalities with arbitrarily small $`\Delta\gt0`$, regardless of support or the first and last lines.
* If **any** assignment of $s$ observations prevents (36), then
```math
                 \sigma\le 4ns+2n+13m+3.                              \qquad (37)
```
Thus a superpolynomial obstruction on the full grid is equivalent, at the corresponding size quantifiers, to producing these two laws for arbitrary polynomial-size observations. The same equivalence holds at quasipolynomial scale. The upper implication may choose a smaller common positive decrease. For a prescribed decrease use [the near-corner version](criterion.md#exact-criterion).

## Both directions

In the first direction take the normalized left factors of an exact $H-a$ list. On finite lists rescale each by its maximum, moving the maximum to the right, and drop zero factors. For each $y$ the numerical total is $`\sum_i b_i(y)f_i(x)=d_x-a`$ with $`b_i(y)\ge0`$. Dividing by $`d_x`$ and taking the difference of means gives
```math
         0\le\sum_i b_i(y)[f_i(x)/d_x]=-a\Delta\lt0 .
```
This contradiction uses even an arbitrarily small positive $a$. No individual product is assigned to a mismatch or required to be small on a tie.

For the second direction augment the observations by using the $4ns$ nonnegative coordinates
```math
          l_j f_i,\qquad l_j(1-f_i),\qquad
                   l_j\in\{x_j,1-x_j\},\quad 1\le i\le s .
```
The raw bits and constant are already included in the criterion. The dimension $t$ there is at most $`(n+1)(s+1)`$, by expansion into the constant, the bits, the observations and their products with individual bits. By contrapositive of [(34)](criterion.md#exact-criterion) at $k=1$, if (37) fails there are signed coefficients $\lambda$ on at most $m$ actual rows with sum one, Euclidean norm at most one, projected word $y$ forbidden and all the augmented readings nonnegative.

For each $j$ the two readings with the mismatching literal sum to zero, so **each is zero**. The constant coordinate has the same vanishing by the raw bit equality. Summing instead over the two literal choices gives $`0\le\sum_x\lambda_x f_i(x)\le1`$ for every $i$. Put
```math
        Z=\sum_x (\lambda_x)_+ d_x
         =\sum_x (-\lambda_x)_+ d_x,\qquad
        P(x)=\frac{(\lambda_x)_+ d_x}{Z},\quad
        Q(x)=\frac{(-\lambda_x)_+ d_x}{Z}.
```
The equality follows by summing the vanishing mismatches for the constant coordinate. As $`d_x\ge1`$ and the coefficients sum to one, $`Z\gt0`$. Both laws have the stated supports. Dividing their signed difference by $`d_x`$ yields exactly $`\lambda_x/Z`$. This gives all of (36) with $`\Delta=1/Z`$, since
```math
                Z\le n\frac{1+\|\lambda\|_1}{2}
                    \le n\frac{1+\sqrt m}{2}.
```
Conversely any such laws recover a signed combination by dividing their difference by $`d_x\Delta`$. Its mismatch products vanish by (36), and the matching products are nonnegative by the two-sided dominance. Thus the normalization does not relax the simultaneous signed test. This argument even gives the laws inside one set chosen before $y$ by the selection rule of (33).

## Scope and verification

The test applies separately to the canonical nonnegative grid and to all signed words, preserving the genuine and forbidden lists including zero, cancellations and exact signs, with the gap free. [The literal transfer](carrier.md) also permits testing it on distinct section polynomials. The constants use the raw bit count in whichever representation is tested. On multiplying all distances by a common factor, the reciprocal gap divides by that factor. No count of alternative names or suffixes supplies (36).

[Balance.lean](Balance.lean) checks vanishing of the two terms, removal of the distance weight, the aggregate contradiction and the reciprocal gap bound. [balance.py](balance.py) omits each seven-bit word in turn. On the others it uses the signs of 54 characters spanning the tested products for six adjacent pair observations. It checks 6,272 exact mismatch sums with both normalizations and tests the total at three decreases, including $`2^{-128}`$. These are disjoint binary controls, with no claim they realize the full grid adversary. Use the [pinned commands](parity.md#provenance-and-checks) with `Balance.lean` and `balance.py`.

This is an application of the [bounded test and its cited sources](criterion.md#scope-and-provenance). I also searched the program index for reciprocal and mismatch comparisons. The same coverage limitations apply. The combined quantifiers and resource comparison are by hand. Finding these laws for every low-width observation system, or giving one polynomial-size system that precludes them, remains open.
