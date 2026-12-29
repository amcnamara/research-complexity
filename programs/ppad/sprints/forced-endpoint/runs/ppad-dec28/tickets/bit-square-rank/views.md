# What if a certificate can see whole words?

This test permits **arbitrary selection of the reached diagonal labels**, arbitrary separate functions of each word, and functions of several mixed binary linear observations of word length. It also permits arbitrary block sizes and local changes of basis. The price concerns a cover of nonzero positions. A low rank over four elements does not by itself supply a cheap cover.

Use [the same square construction and path budgets](offsets.md#physical-construction-for-simultaneous-ranks) with $`k\ge r/4`$ active paths. One extra high-probability requirement on that bank is given below. Put $`q=3^s`$. Let $X$ be **any** nonempty subset of the reached diagonals, $`K=|X|`$. On $`X\times X`$ consider a filling for either [zero pattern](compression.md#resources-and-products). Let $D$ denote its rank divided by block size. Use the zero-one support of the blocks, with one if any entry in the block is nonzero.

One certificate accepts the intersection of the following tests.

* The row word and the column word each lie in arbitrary prescribed sets.
* For $`1\le j\le l`$ the word $`x\oplus A_jy`$ lies in a prescribed set. Each $`A_j`$ is a completely arbitrary binary matrix, with no condition of invertibility, locality, sparsity or efficient description.
* Any list of binary polynomial tests in $`(x,y)`$ of degrees at most $d$ have their specified values. We allow $`d=0`$ for an empty list.

If $C$ such certificates cover the nonzero blocks and never accept any zero block on $`X\times X`$, then, for $`u=\lfloor k/(4(l+1))\rfloor\ge 4H`$ with the fixed $H$ of the construction,

```math
D\ \ge\ \frac{K^2}{4\big(K+2Cq\,2^{2k}\exp(-u/(16\cdot4^{l+d}))\big)}.
\qquad (20)
```

One may exchange the two words in any whole certificate. Matrices, degree tests and all sets can change arbitrarily between certificates. Nondeterministic choices of certificates and overlaps are free beyond the count. The bound is independent of how many bits are needed to list a set or a matrix. It applies also to an accepting path of an adaptive deterministic protocol by fixing its tests and answers. Distinct visits to the same observation can be consolidated by intersecting sets.

For fixed $`l,d`$ and $`\log_2 C=o(r)`$, both normalized ranks are exponential on **every** subset of size $`2^{k-o(r)}`$. In particular an opposite filling of subexponential cost on one such set needs exponentially many certificates. With $`K=2^{k-O(s)}`$, $`\log_2 C=O(s)`$ and $`l+d\le(1/6-\epsilon)\log_2\log_2 r`$ for fixed $`0<\epsilon<1/6`$, the lower bound on $`\log_2 D`$ is $`\Omega(k/((l+1)4^{l+d}))`$. Here $H$ and the bank do not change with the number of views. The underlying exponential conclusion for fixed parameters does not give near-full support rank. The [single-difference bound](offsets.md) has a stronger exponent under its different assumptions.

## Correlation with several whole-word functions

In this paragraph the expectations use independent uniform $k$-bit words. Take any nonzero ternary combination $P$ of the prescribed quadratics on the product, including their pure terms. Write $M$ for its mixed coefficient matrix. Require that on every row subset of size $u$ and every column subset of size at least $`k/2`$, $`4H\le u\le k/4`$, the mixed matrix has rank at least $`u/2`$. Include the transposed condition. The same frame count as for [the three lists](offsets.md#three-sets-of-answers-at-a-fixed-difference) gives this event with probability tending to one. The long side is at least $`r/8`$, so the failure probability for any fixed choice is at most $`3^{-Hr/40}`$. There are at most $`2^n`$ edge sets, $`2^{2k}`$ subrectangles per linkage, $`3^s`$ frequencies and two orientations. There is no enumeration of the $`A_j`$.

Let $`f,g,h_j`$ be arbitrary complex functions bounded by one in modulus, let $T$ be a binary polynomial of degree at most $d$, and let $`\zeta`$ be a complex primitive cube root. We claim

```math
\left|\mathbb E_{x,y}
 f(x)g(y)(-1)^{T(x,y)}\zeta^{P(x,y)}
 \prod_{j=1}^l h_j(x\oplus A_j y)\right|
 \le \exp(-u/(16\cdot4^{l+d})).
\qquad (21)
```

Take any $u$ row indices $I$. For each $j$, choose at most $u$ columns spanning the columns of $`A_j[I,:]`$ over the binary field. Let $J$ consist of all column indices outside their union. Then $`|J|\ge k-lu\ge k/2`$. For a uniform binary $k$-word $v$ and each $j$,

```math
v_J\ \text{is uniform even conditioned on }(A_jv)_I .
\qquad (22)
```

Indeed the selected spanning columns outside $J$ randomize the image uniformly over its range for every value on $J$. Take a nonsingular ternary minor of $`M[I,J]`$ of order $`t\ge u/2`$.

Eliminate the mixed functions one at a time. For a term $`h_j(x\oplus A_jy)F(x,y)`$, condition on $`x\oplus A_j y`$ and apply Cauchy–Schwarz. The squared absolute expectation is at most

```math
\mathbb E_v\left|\mathbb E_{x,y}
 F(x\oplus A_jv,y\oplus v)\overline{F(x,y)}\right|.
```

The two arguments before the absolute value are independent uniform pairs in the same conditional fiber when also averaging over $v$. Each remaining mixed function still depends only on its own observation, with the new function allowed to depend on previous shifts. The separate functions remain separate. After all $l$ steps apply $d$ more differencings with independent uniform shifts of the two words, so the binary polynomial becomes constant. At each step Cauchy–Schwarz permits moving the square past the earlier shift averages. This bounds the original absolute expectation to the power $`2^{l+d}`$ by the average absolute mean of the final phases with the remaining bounded separate functions.

Each step retains just those ternary mixed entries where the two shift bits differ. Conditional on the row shift bits on the chosen minor, the column bits are independent uniform by (22) or by the final independent shifts. If the current rank on that minor is $a$, choose an invertible subminor of order $a$ before the next shift. By [the determinant argument](bias.md#the-rank-retained-by-differences), with rows and columns interchanged, the new rank $`a'`$ satisfies

```math
\mathbb E[z^{a'}\mid\text{previous shifts}]\le ((1+z)/2)^a
\qquad (0\le z\le1).
```

Iterate, starting with $`z=\sqrt{3}/2`$ for the final mixed minor. The [initial bias bound](bias.md#a-bias-bound-before-differencing) still works with bounded separate functions, by fixing all other bits and dropping them in Cauchy–Schwarz and the triangle inequality. The result before taking the root is at most $`(1-(1-\sqrt{3}/2)/2^{l+d})^t`$. This proves (21). In particular neither the ternary rank property nor this proof needs the mixed binary observations to be aligned with the path indices.

## From one certificate to rank

On the whole cube include membership of both words in $X$ in the two separate sets. Let $B$ be the indicator of one certificate so restricted, $`p=1/q`$ and $`A=[Q=0]`$. The phase expansion of the binary tests has coefficients with total absolute value at most one, regardless of the list length. Expand each equality as the average of one and a signed binary phase. Each product still has binary degree at most $d$ in the exponent. After centering $A$ the trivial ternary character drops out. Formula (21) yields

```math
\left|\mathbb E B(A-p)\right|\le \eta,\qquad
\eta=\exp(-u/(16\cdot4^{l+d})).
\qquad (23)
```

For the support test every accepted pair is reached, giving at most $`2^{2k}\eta/(1-p)`$ positions. For the opposite test only accepted diagonal entries may be reached. Here one must avoid charging the same diagonal repeatedly if there are many certificates. With the direct bound (23) a certificate has at most $`q(K+2^{2k}\eta)`$ positions. A stronger off-diagonal bound follows by randomly splitting $X$ into two classes. Intersect the row and column sets with opposite classes. No diagonal remains, while each off-diagonal pair survives with probability $`1/4`$ for the specified orientation. For a factor of two instead of four, multiply the two separate factors in (21) by the same random sign function on $X$ and take expectation in that function. Its product has mean one on the diagonal and zero elsewhere. Subtract this estimate from (23) to bound the centered contribution of the off-diagonal positions alone by $`2\eta`$. Thus each certificate has at most $`2q\,2^{2k}\eta`$ off-diagonal positions in either test.

The normalized mass in [the rank count](mass.md#a-count-independent-of-the-field) is bounded above by the number of nonzero positions. If $`D\le K/2`$, that count off the diagonal is at least $`K^2/(4D)`$. If $`D>K/2`$, (20) already holds. This proves (20), including for arbitrary block size and with no field restriction. The extra $K$ in the denominator simply gives a bound valid in both cases.

## Combining the two orientations inside one certificate

For each **fixed** upper bound $L$ on the number of mixed observations, we can allow arbitrary mixtures of $`x\oplus A_j y`$ and $`y\oplus B_j x`$ in a single certificate. Increase the fixed frame size $H$ in [the construction](offsets.md#physical-construction-for-simultaneous-ranks) by a factor $`10(L+1)`$ and take

```math
u=\lfloor k/(8(L+1))\rfloor .
```

This time impose the rank condition $`u/2`$ on all $`u\times u`$ submatrices of the ternary mixed matrix. The failure probability per choice is at most $`3^{-H(u/2-1)}`$ with the increased $H$. Since eventually $`u/2-1\ge r/(80(L+1))`$, the same union bound works. The cost is linear with a constant depending on $L$.

Take independent uniform sets $`I_0,J_0`$ of $`2u`$ coordinates per side. For each first orientation choose at most $`2u`$ spanning columns of $`A_j[I_0,:]`$, using only $`I_0`$ to make the choice. Remove their indices from $`J_0`$. For each reversed orientation choose spanning columns of $`B_j[J_0,:]`$ using the original $`J_0`$ and remove their indices from $`I_0`$. The expected total number removed, even with repetitions, is at most $`4Lu^2/k\le u/2`$. Some choice leaves $u$ indices available on both sides. Restricting to any $u$ of each keeps the spanning properties. At each step condition on whichever side gives the uniformity of the other in (22). The rank moment is symmetric. This proves (20) with this $u$ and the actual number $l$ of observations.

## Interpretation and comparison

For unrestricted opposite witnesses of subexponential cost on the full diagonal set this forces an exponential size of every such cover at fixed $l,d$. Equivalently no protocol accepting block support can use just $`o(r)`$ binary decisions if along each path they inspect separate words, these $l$ mixed observations and binary tests of degree at most $d$. It need only be correct on the chosen label square. In particular a scalar bit that is inexpensive in binary rank may still be very expensive in this protocol. A binary factorization permits parity cancellations. Its nonzero support need not equal the union of the supports of its terms. The controlled resource in this test is the number of certificates with no false positives.

The bounded product in (21) for one observation includes functions of $`x,y,x\oplus y`$ separately. Compare [Bhangale et al., Theorem 1](https://arxiv.org/pdf/2408.09352#page=5) and [Braverman and Minzer, Theorem 1.3](https://arxiv.org/pdf/2610.30455#page=4) for exponential decay under parallel repetition of XOR games. Here a single dense quadratic can mix all the coordinates at once, and even the maps supplying the mixed observations can vary arbitrarily with length. We require a bound for a single phase with a rank hypothesis, without assuming a repeated game. The conditioning, pivot argument, moment iteration and conversion to covers are hand proofs. The rank moment they use is verified in [Masks.lean](Masks.lean).
