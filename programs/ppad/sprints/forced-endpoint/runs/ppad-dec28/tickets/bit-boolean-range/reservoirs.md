# How many opposite labels must a row see?

On the [mixed slice](axes.md), suppose the real polynomial has degree $d$ and the answers are Boolean. Let $r$ be a nonnegative integer and put $`D=(2r+1)d`$. Suppose

```math
n\ge4D+2.
```

Then even among rows with $`D\le |Y|\le n-1-D`$ there is a **fixed red sink set** $X$ for which the answer needs more than $r$ blue source labels. There is also a **fixed blue source set** $Y$ for which the answer needs more than $r$ red sink labels. The witnesses can differ. A row needs more than $r$ labels if no projection onto at most $r$ of them determines the answer on that row. The projection can be chosen after seeing the entire fixed set, and the Boolean rule can be arbitrary.

In particular a degree $`o(n)`$ completion would require the number of relevant labels to grow without bound in both directions. The result counts labels needed in a projection, with no adaptive query claim.

## Proof with either list as the fixed set

Write $A$ for the fixed list and $B$ for the variable list, and let $M$ be the size of the latter pool. We require $`|B|=t`$, where $`t=|A|-1`$ or $`t=|A|+1`$ according to the direction. Let $`N=n-1`$. For the indicated central rows, $`D\le t\le M-D`$. Suppose every such fixed list admits a determining set $`J_A`$ of at most $r$ labels in the other pool.

Use $`2r+1`$ disjoint sets $R$ of $d$ positions each in the variable pool. For each $R$, leave $A$ and all of $B$ outside $R$ untouched and formally average the polynomial $F$ over subsets of $R$ of size $`s=t-|B\setminus R|`$. For a monomial using $h$ positions of $R$, replace that part by

```math
\frac{\prod_{i=0}^{h-1}(s-i)}{\prod_{i=0}^{h-1}(d-i)}.
```

Call the resulting polynomial $`G_R`$. Its degree is at most $d$ since $s$ is affine in the indicators. It is defined even for infeasible $s$. In particular, we can evaluate these polynomials on the whole two-list cube.

Fix any central $A$ and write $J$ for its determining set. The answer on the slice extends to a Boolean function $`h_A`$ of the $J$ coordinates alone. Every pattern there occurs, since $`|J|\le r\le D`$ and both margins are at least $D$. The extension has degree at most $d$. Indeed, for each pattern, average $F$ over all completions on the complement of $J$. The same formula with population $`M-|J|`$ and sample size $`t-|B\cap J|`$ gives a degree at most $d$ polynomial for $`h_A`$.

Now $`F(A,B)-h_A(B)`$ is divisible on the cube by $`|B|-t`$ with quotient of degree at most $`d-1`$ by fact 2 in [the layer argument](axes.md). The formal average of this product is identically zero. For each fixed outside assignment, the average as a polynomial in sample size $z$ is $`(z-s)`$ times the average of the quotient. This holds on the $`d+1`$ feasible sample sizes from zero to $d$, and both sides have degree at most $d$ after ordinary cube reductions. Substitute $`z=s`$.

Consequently if $`R\cap J=\varnothing`$ then $`G_R(A,B)=h_A(B)`$ on the **entire** variable cube. At least $`r+1`$ sets are good, although which ones are good may change arbitrarily with $A$.

## Combining the averages without rounding

Compose the $`2r+1`$ polynomials with the multilinear real polynomial for Boolean majority. This gives a polynomial $G$ of degree at most $D$. When $`r+1`$ arguments are fixed to the same bit, the majority polynomial becomes that constant for arbitrary **real** values of the other arguments. It has that value on their Boolean cube and is multilinear. Thus $G$ is Boolean on every central row for all $B$ and agrees with $F$ there at the required size.

A polynomial of degree at most $e$ vanishing on $`e+1`$ consecutive whole layers vanishes on the entire cube. For a point below the band average over its supersets of variable size, and for a point above the band average over its subsets. In either case the resulting polynomial in the size has degree at most $e$ by inclusion probabilities. It has $`e+1`$ roots and evaluates to the original value at the size of the point.

For every fixed $B$ apply this fact to $`G(1-G)`$ in $A$, with $`e=2D`$. The band has $`N-2D+1\ge2D+1`$ sizes. Hence $G$ is Boolean everywhere. For agreement, choose an anchor sink and a bijection from the $N$ sources to the remaining sinks. Let $X$ consist of the anchor and the images of $Y$. In these $N$ variables $`G-F`$ has degree at most $D$ and vanishes on the same band. Hence it vanishes identically. Every pair of lists on the mixed slice fits some choice of anchor and bijection. This proves agreement everywhere on the slice.

We have obtained a Boolean cube extension forbidden by [the two face bound](axes.md) with degree budget $D$. This contradiction works in each direction.

## Remaining issue

The proof allows exceptional labels changing with the opposite set. It pays for one disjoint reservoir per majority input. If a row can depend on many labels, too few averages may be correct. The starting assumption of a small determining set is an extra hypothesis, even for functions of small real degree.
