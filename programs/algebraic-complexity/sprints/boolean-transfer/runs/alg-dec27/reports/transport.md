# Keeping nearly the full worst-case shift through a binary linear map

[Hour four](2026-12-27-072447-hour-04.md) · [Integer replay](decoder.py)

**Supervisor calculation, candidate.** For any $`m`$ by $`N`$ binary matrix $`A`$ with $`m,N\ge1`$, use $`H`$ for ordinary Hamming distance and compute $`Ax`$ modulo two. On **all ordered input pairs**, including the diagonal, for each integer $`k\ge1`$,

```math
\mathrm{rank}_+\left(H(x,y)-\frac{k}{(k+1)m}H(Ax,Ay)\right)_{x,y}
    \le O_k((N+m)\log(2m)). \qquad (1)
```

Here rank counts nonnegative real outer products. The extra factors can be taken rational with $`O_k(\log(2m))`$ bits per entry. If one column contains only ones, flipping its input bit rules out every multiplier above $`1/m`$ by entrywise negativity. Thus at logarithmic overhead we can approach the largest universal multiplier to any **fixed** relative tolerance. There is no endpoint claim. This does not remove the logarithm asked about in `bt-linear`.

The logarithmic factorization of squared distances on consecutive integers is due to [Hrubeš, Theorem 1 and §4](https://users.math.cas.cz/~hrubes/PDFs/mrank.pdf#page=3). I use SHIFT's 07:25 UTC observation that folding about integer midpoints leaves the parity disagreement at the last step. The supervisor contribution here is to average a fixed number of signed count maps, complete their Gram matrix by a rounded square root and absorb the rounding error exactly. This changes the guaranteed shift for dense maps. The final matrix uses only nonnegative products.

## One block of at most as many inputs as outputs

First let $`1\le n\le m`$ be the number of input columns in one block, still denoting its map by $`A`$. Set $`a=1/k`$, $`T=m(1+a)`$. We can choose $`t=\lceil256 k^2\ln(2+32k)\rceil`$ matrices $`B_s`$ by replacing each one of $`A`$ by a sign, leaving zero entries fixed, such that

```math
G=t^{-1}\sum_{s=1}^t B_s^\top B_s\preceq m(1+a/2)I_n . \qquad (2)
```

Indeed choose independent fair signs. For a fixed unit vector $`v`$ each row applied to $`v`$ gives a sum $`X`$ with $`\mathbb E e^{uX}\le e^{u^2/2}`$ by multiplying the hyperbolic cosines and comparing their power series. For $`0\lt\lambda\lt1/2`$, introduce an independent standard real Gaussian $`Z`$. Integrating first in $`Z`$ and then in the opposite order gives

```math
\mathbb E e^{\lambda X^2}=\mathbb E e^{\sqrt{2\lambda}ZX}
  \le\mathbb E e^{\lambda Z^2}=(1-2\lambda)^{-1/2}.
```

For $`b=a/4`$, multiply over the $`tm`$ independent rows and apply Markov's inequality with $`\lambda=b/(2+2b)`$. The probability of $`v^\top Gv\gt m(1+b)`$ is at most $`\exp(-tm(b-\ln(1+b))/2)\le \exp(-tm a^2/128)`$, using $`b-\ln(1+b)\ge b^2/4`$ on this interval. Take a maximal $`a/16`$-separated subset of the unit sphere. Disjoint balls of radius $`a/32`$ inside the radius $`1+a/32`$ ball bound its size by $`(1+32/a)^n`$. The union bound is strictly below one. For a successful draw approximate a maximizing vector of $`G^{1/2}`$ by a point of this net. The operator norm is at most the maximum on the net divided by $`1-a/16`$. Since $`(1+a/4)/(1-a/16)^2\le1+a/2`$ for $`0\lt a\le1`$, (2) follows. This is an existence proof.

## A rational completion with an exact nonnegative remainder

Take $`C^\top C=m(1+3a/4)I_n-G`$ with $`C`$ square, possible by (2). Round each entry of $`QC`$ to a nearest integer to obtain $`P`$, with $`Q=16km`$. Each column of $`C`$ has norm at most $`2\sqrt m`$ and the column rounding error in $`P/Q`$ is at most $`\sqrt m/(2Q)`$. Hence each entry of the error in the Gram matrix is at most

```math
 2m/Q+m/(4Q^2)\lt a/4 .
```

The symmetric remainder $`D=T I_n-G-P^\top P/Q^2`$ differs from $`(am/4)I_n`$ by less than $`am/4`$ in absolute row sum. In particular $`D_{ii}\ge\sum_{j\ne i}|D_{ij}|`$. For a word $`x`$ let $`s_i(x)=(2x_i-1)(D(x-\mathbf1/2))_i`$. These quantities are nonnegative. For $`z=x-y`$ over the reals,

```math
 z^\top Dz=\sum_i[x_i\ne y_i]\big(s_i(x)+s_i(y)\big).
```

This identity follows by expanding $`z_i(Dz)_i`$ at a differing bit. Each summand costs at most four products by orienting the differing bit and separating the two slacks. The rounding therefore introduces **zero final error**, including at equal words.

## Counting the other products

For an integer row $`r`$, translate its counts $`r x`$ to the interval $`[0,w]`$ with $`w=\sum_i |r_i|`$. For two translated counts $`u,v`$, take $`c=\lceil w/2\rceil`$ and replace both by their absolute differences from $`c`$. The drop in squared distance is

```math
 4(u-c)_+(c-v)_+ + 4(c-u)_+(v-c)_+ .
```

The new width is at most $`\lceil w/2\rceil`$. If $`w\ge1`$, after at most $`\lceil\log_2 w\rceil`$ folds the remaining squared distance is the parity disagreement of the original counts, since each fold preserves congruence of differences modulo two. Zero rows need nothing. For a signed row of $`B_s`$, discard this **last disagreement only**, retaining exactly the difference between the original square and that output bit disagreement. Average these lists over $`s`$. Every signing has the same binary outputs. For a row of $`P`$, include the last disagreement as two products and scale by $`1/Q^2`$. Each such row has absolute sum at most $`Q\sqrt m\,2\sqrt m +m/2\le33km^2`$ by the operator norm of $`C`$.

Adding the three lists gives $`T H(x,y)-H(Ax,Ay)`$ because $`\|z\|^2=H(x,y)`$. The term count for one block is at most

```math
 4n+2tm\lceil\log_2 m\rceil
 +2n\big(1+\lceil\log_2(33km^2)\rceil\big).
```

For general $`N`$ partition the inputs into $`p=\lceil N/m\rceil`$ nonempty blocks of size at most $`m`$. Apply this construction separately with the same $`T`$. Combine the $`p`$ output words by successive XOR. At one output position, two incoming disagreements $`d,e`$ contribute $`d+e-(d\mathbin{\mathrm{xor}}e)=2de`$. Fixing the two row bits uses four products. Thus $`4m(p-1)`$ terms pay for the sum of the block distances minus the final distance. Divide by $`T`$ to obtain (1). All denominators and numerators used in individual terms after rounding have size polynomial in $`m`$ for fixed $`k`$. No factor entry requires listing the other input words.

## Receiving test and limits

For any nonconstant predicate $`f`$ on $`m`$ bits and affine preprocessing $`x\mapsto Ax+b`$ with nonconstant composite, restrict (1) to its accepting and rejecting inputs. Pull back an exact width $`r`$ product for $`f`$ at shift $`\eta`$ along the same map, allowing repetitions. The translation preserves distances. Adding this product scaled by $`1/T`$ gives shift $`\eta/T`$ and width at most $`r`$ plus (1). Reusing the outputs later requires accounting for the next map. There is no assertion about the cost of computing the factors, a lower bound for a predicate or priority.

[Replay](decoder.py) independently checks the centered digit price from [SYNTH](../tickets/bt-threshold/decoder.md) on letters with constant and varying outputs. For (1) it tries short sign lists and a numerical triangular square root, then accepts only an **integer** certificate of diagonal dominance and checks every scaled entry exactly. This need not use the worst-case list length or certify (2) for the trial lists. The tests cover small repeated columns, zero rows, signed counts and the final XOR charge. The existence and general cost arguments above are by hand.
