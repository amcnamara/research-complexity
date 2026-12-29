# Binary degree, positions and extra pairs

Use the [count model](profiles.md#setting). Write $`C_i(x)=\binom{x}{i}\bmod 2`$ and let $q$ be a power of two. A product of such factors on integer affine counts costs at most the sum of the orders, by the [column formula](profiles.md#formula). In particular the factor $`C_q(x)`$ reads the bit of place value $q$ for nonnegative $x$. This follows by expanding $`(1+z)^q=1+z^q`$ in characteristic two. For integer shifts, the same bit is determined by $`x\bmod 2q`$ since multiplication by $`(1+z)^{2q}`$ preserves all coefficients through order $q$.

## Two parity tests

Fix a positive left face. Supply it if $`t=1`$, and keep it constant without announcing it if $`t=0`$. This face votes zero. Use the first slot for it in either case, leaving all four pools intact. At $`k=mq+1`$ with $`m=2,3`$ there remain $`mq`$ slots of each sign. Use the [independent pools](profiles.md#independent-positions-for-the-lower-bound), varying the positions of all residual faces. Retain the rows $`(A,B)=(xq,yq)`$ below. Every pair in the third column forces zero and every pair in the fourth forces one.

| $m$ | Condition | Zero pairs | One pairs | Required interval for $D$ | Degree at least |
| --- | --- | --- | --- | --- | --- |
| $2$ | $`q\ge2`$ | $`(0,0),(1,0),(0,1)`$ | $`(2,1),(1,2),(2,2)`$ | $`[-2q,2q]`$ | $`3q`$ |
| $3$ | $`q\ge1`$ | $`(1,0),(0,1),(2,0),(0,2),(1,1)`$ | $`(3,2),(2,3),(3,3)`$ | $`[-2q,3q]`$ | $`4q`$ |

Indeed $`D=(x+y-m)q`$, and the two tests on $`(x+y)q`$ are $`3(x+y)q\le2mq+1`$ and $`3(x+y)q\ge4mq+2`$. Thus these witnesses work for any $`n\ge k`$ as soon as the seam width $C$ reaches $`4q`$ and $`5q`$, respectively.

By [integral projection](profiles.md#extracting-counts-without-averaging), a leaf of degree below $`(m+1)q`$ yields a linear combination of $`C_i(A)C_j(B)`$ with $`i+j\lt(m+1)q`$. The fixed population eliminates the other two counts. This reduction uses the fact that every placement at the specified counts is available. Summing the values in the two columns of pairs gives zero on every such product. Indeed if either order is not divisible by $q$, the product vanishes there. For $`i=uq`$ and $`j=vq`$ it equals $`C_u(x)C_v(y)`$.

For $`m=2`$ the three low rows remove the coefficients of orders $`(0,0),(1,0),(0,1)`$ by triangularity. The high rows contribute evenly to each remaining product of total order at most two. In detail, on the union the constant occurs six times, each first bit twice, each second bit twice and their cross product of first bits zero times. For $`m=3`$ the five low rows together with the three high rows give even sums for every order through three. One can verify the latter by grouping the high pairs, whose sums modulo two are one only on $`(0,0),(2,0),(0,2),(1,1)`$ among these orders. The five low pairs have exactly those same four odd sums. Each target has three ones, giving a contradiction. [Parity.lean](Parity.lean) proves this for arbitrary powers, arbitrary coefficients and finite sums.

## Exact price with fixed population just above a power of two

At $`k=2q+1`$ with $`q\ge2`$, the first lower bound is sharp even on **all** positions and with no supplied face. It suffices to give an extension for the unsupplied problem. It also handles every supplied list by substitution.

For $`q=2`$, use $`C_4(A)+C_2(A)(C_2(B)+C_4(B))`$. Low totals are at most three. At totals at least six, either $`4\le A\le5`$, or $`2\le A\le3`$ and $`3\le B\le4`$. The expression gives the claimed bit in both cases.

For $`q\ge4`$ put $`h=q/2`$, $`x=\lfloor A/h\rfloor`$ and $`y=\lfloor B/h\rfloor`$. Both lie in $`\{0,\ldots,4\}`$. Use

```math
 C_3(x)+C_4(x)+(C_1(x)+C_2(x))(C_2(y)+C_4(y)).
```

Here $`C_i(x)=C_{ih}(A)`$ and similarly for $y$ by the same binomial expansion. Thus the cost is at most $`6h=3q`$. On the small square this is the predicate

```math
 x\ge3\quad\text{or}\quad(x\ge1\ \text{and}\ y\ge2).
```

It requires $`A+B\ge3h`$, impossible on the low side since $`8h+1\lt9h`$. If the predicate fails, then either $`x=0`$ and $`B\le4h`$, or $`x\le2`$ and $`y\le1`$. In either case $`A+B\lt5h`$, excluding the high side, where $`3(A+B)\ge16h+2`$.

## What a fixed vote cube misses

Keep $`k=2q+1`$ and the fixed left positive, $`q\ge2`$. Now restrict the locations to **one pair of alternatives per residual vote**. Choose either half for each of $`4q`$ labelled votes. Write $`w=A+B`$ and $`\ell=\lfloor(4q+1)/3\rfloor`$. Require $`w\le\ell`$ or $`w\ge4q+1-\ell`$. On this cube the exact binary degree drops from the unrestricted-position value $`3q`$ to $`2q`$.

For the upper bound take any $`2\ell`$ of the vote positions. Their weight $b$ is at most $`\ell`$ on low rows and at least $`\ell+1`$ on high rows because there are at most $`\ell-1`$ zeros there. Use $`1+C_{2q}(b-\ell-1)`$. Indeed $`q\le\ell\lt2q`$.

For the lower bound use these ordinary symmetric **integer** weights per word, with generalized binomials at negative integers,

```math
 \lambda(w)=(-1)^w\binom{w-\ell-1}{2q}.
```

All omitted levels have zero weight, since $`0\le w-\ell-1\le4q-2\ell-1\lt2q`$ there. Multiplying a monomial of degree below $`2q`$ by the binomial factor gives real degree below $`4q`$, killed by the alternating sum on the full cube. In the target pairing all high levels other than the last occur an even number of times since $`4q`$ is a power of two. The last contributes an odd integer since $`2q\le4q-\ell-1\lt4q`$. This test therefore annihilates lower degree over both fields and pairs oddly. No integer weights on this cube killing real degree through $`2q`$ can pair oddly, by the binary upper bound. This is a sharp limitation even if the weights need not be symmetric.

The [earlier alternating test](https://github.com/amcnamara/research-complexity/blob/52661aaf295961209befaa14e669cd47dd2d9033/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-seam-parity/pascal.md#from-one-face-to-a-symmetric-signed-test) with no missing levels cannot simply be evaluated on omitted inputs. Here the integer test uses only forced levels, and the six-row test improves its binary obstruction by a factor of $`3/2`$ by using more admissible locations at the **same** population. The latter is an obstruction over the two-element field. It need not annihilate real degree below $`3q`$ as an integer identity.

## Why the cap cannot be treated as the population

At $`k=3q`$ fixed, $`q\ge1`$, the exact binary degree on the full range of windings is $`2q`$ for $`t=0,1`$ in the worst case. Indeed low totals are at most $`2q-1`$ and high totals at least $`4q`$. With one supplied positive left face the low ball through weight $`2q-1`$ forces every coefficient of lower order to vanish on the vote cube by subset inversion. There is still a high assignment. Fixing the same face works without supply.

For sufficiency take

```math
 \sum_{i=0}^q C_i(A) C_{2q-i}(B).
```

Every term vanishes at low totals. At high totals, if $`2q\le B\le3q-1`$, the bit of value $q$ in $B$ is zero, so only the summand independent of $A$ survives, giving one. Otherwise $`B\lt2q`$ and $`A=2q+a`$ with $`1\le a\le q`$. The first factors equal $`C_i(a)`$. Vandermonde now gives $`C_{2q}(a+B)=1`$ since $`2q\le a+B\lt3q`$.

At cap $`n=3q`$ with $`q\ge2`$, the same reader must also handle $`k=2q+1`$ on the common transcript. The first test forces at least $`3q`$, a loss of at least $q$ compared with saturating the cap. At a fixed winding one can add an opposite-sign pair on either side while $`k\lt n`$ and $`2(k+1)-1\le3|2D-1|`$. It preserves $D$ and adds one vote of each type. This need not be allowed right at a margin boundary. The [row test](profiles.md#formula) includes exactly the permissible populations, including such extra cancellations.
