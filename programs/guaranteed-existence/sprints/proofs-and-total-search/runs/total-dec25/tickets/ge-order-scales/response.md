# A triangle extracts one row budget

Use the [ordering model of Potechin and Zhang, Definitions 5–9 and 30](https://doi.org/10.4230/LIPIcs.ICALP.2024.117). We will test signed combinations of the placements from [the exact Fourier construction](../ge-order-peak/exact.md) at `86bdb0850df64e66d66cf8498e6ff1c2e57df56a`. Here is the internal calculation on one block. It uses disjoint **partial** outgoing stars as extra literals of the triangle. These stars do not need to cover the whole block.

## Measures included

Take integers $k,j$ with $k\ge 2$ and $`j\ge k+\lceil\log_2(2k+1)\rceil`$. Put $`m=2^j`$ and $`b_t=2^{j-t}`$. For a marking $A$ of $t\le k$ block labels, give a permutation $\pi$ of the $m$ labels weight $`w_t(\pi(A))/m!`$, using the sorted zero-based ranks of the marked labels. Read comparisons in that total order. Denote this law by $`\lambda_A`$.

Use the [successive-difference arrays](../ge-order-peak/gaps.md) at `ffb7bca10aa3c29627448797b188afc22fe01e07`. We list the precise requirements to allow other completions as well.

1. The empty weight is one. If any marked rank is zero the weight is zero.
2. For every increasing list $S$ of $t-1$ ranks and every full gap $I$ between them, including exterior gaps, require

```math
\sum_{x\in I}w_t(S\cup\{x\}) f(x)
=w_{t-1}(S)\sum_{x\in I} f(x)
\qquad (\deg f\lt b_t).
\qquad (1)
```

3. The absolute coefficient bound (2) below holds. A fixed exponential $`C^t`$ in place of $`2^t`$ works throughout with changed constants.

For an edge set $F$ write $`\chi_F`$ for the product of comparison signs, in fixed reference orientations. The block measure $\mu$ has expectation of $`\chi_F`$ equal to its expectation under $`\lambda_A`$ for any vertex cover $A$ of $F$ of size at most $k$, and **zero** for cover number greater than $k$. This last requirement is essential to the argument. These moments define a unique signed measure by sign orthogonality.

For clarity, two covers of size at most $k$ give the same expectation. Keep their intersection marked and delete the other markings one at a time. Fix the retained ranks, each other label's gap, and the order within each gap of the union of the two covers. These data fix $F$. The count at deleted rank $x$ is a constant times two binomial factors choosing the slots of the specified labels before and after $x$ in its gap. The degree is below $`2k+1\le b_k`$. Apply (1) and iterate for either cover. This also gives total mass one using the empty observation. Every covered source refinement has mass zero because a cover of at most $k$ must contain the center of the full star. Each directed triangle refinement covered by at most $k$ rows vanishes by transitivity.

### The quantitative premise

Write $`P_t(z)=\sum_g w_t(g)\prod_{i=0}^t z_i^{g_i}`$, indexing the ranks by the numbers of unmarked slots in their gaps. Set $`z_i=y_0+\cdots+y_i`$ and call the transformed polynomial $`Q_t`$. Require

```math
\left|d_t(\alpha)\right|\le2^t,\qquad
d_t(\alpha)=[y^\alpha]Q_t\,\frac{\prod_i\alpha_i!}{m!}.
\qquad (2)
```

We use the [supervisor's normalized calculation, equations (2)–(3)](../../reports/2026-12-26-053558-truncated-mass.md) at `b121d45f6e3cbf2fb67337acb04b9c3c9828c431`. Here $m$ is exactly a power of two. The calculation is unchanged. In the cited gap arrays a nonzero coefficient has a prescribed position $i\ge1$ with $`a=\alpha_i\lt b_t`$. The adjacent divided difference gives $`(a+1)d_t(\alpha)`$ equal to the difference of the two preceding normalized coefficients after merging $a+1$ into the neighbor on the left or right. The right term is absent for the last position. This follows by canceling the binomial factor against the factorials in (2). The initial coefficient is one and free coefficients are zero, proving (2).

For a fixed order of the marked labels, a product of unmarked gap profiles $`f_x`$ therefore has absolute signed sum at most

```math
2^t\prod_x\|\Delta f_x\|_1,\qquad
\Delta f=(f_0,f_1-f_0,\ldots,f_t-f_{t-1}).
```

Indeed the symmetric multilinear form on the differences has coefficient $`d_t(\alpha)`$ on each labeled assignment of gap indices with multiplicities $\alpha$. On equal arguments the sum over permutations gives $`(m-t)!Q_t/m!`$, verifying the normalization by polarization. A product of $e$ incident comparison signs for one unmarked label has difference norm at most $`1+2e\le 3^e`$. Summing over marked orders gives the useful crude bound

```math
|\mu(\chi_F)|\le 2^k k!\,3^{|F|}.
\qquad (3)
```

This calculation controls the exceptional terms below. The response and its dependence on the scale come from the following two exact identities.

## Extracting a fixed number of stars

Fix a directed triangle $T$ and a disjoint collection of partial outgoing stars with centers indexed by $I$. The vertex sets of all these stars are pairwise disjoint and avoid the triangle. Let $`S_i`$ be the indicator of the specified wins of center $i$ against $`h_i`$ leaves, allowing $`h_i=0`$. Define $`X_i=S_i-2^{-h_i}`$. Then

```math
\mu\left(1_T\prod_{i\in I} S_i\right)=
\frac18\sum_{\substack{A\subseteq I\\ |A|=k}}
\lambda_A\left(\prod_{i\in A} X_i\right)
\prod_{i\in I\setminus A}2^{-h_i}.
\qquad (4)
```

Here we identify a set of indices with its set of centers. To prove this, expand each star into its constant and $`X_i`$. Every character in $`X_i`$ has a nonempty set of edges of that star. Thus a product from $a$ such factors has cover number exactly $a$, by disjointness. Larger than $k$ gives zero, and at $k$ only the constant $1/8$ of the triangle can contribute. At $a\le k-2$ all the characters are covered by the centers and two triangle vertices, so their total is zero.

It remains to check $a=k-1$. The product of three triangle signs requires two additional rows and is removed. Under the law marking just the $a$ centers, that product also has expectation zero even times the star characters, by swapping two unmarked triangle vertices. Each one-edge or two-edge part on the triangle admits one more marked vertex. Forget that vertex using (1) while preserving the star edges and the relative order of the three triangle vertices. The slot polynomial has degree at most two since only these three labels need their internal order specified after fixing all marked center rows. Thus these expectations have exactly their values under the law marking just the centers. Their sum together with the constant and zero triple is the expectation of an impossible cycle. This proves (4), even with many leaves.

## Agreement with the uniform order

For any $k$ marked centers, their law agrees with uniform permutations on the relative order of those centers and any additional labels up to **$`k b_k`$ labels in total**.

To see this fix such an order on $h$ labels. With the marked order fixed, the count at their exact sorted ranks is a constant times the product of binomials choosing the positions of the specified unmarked labels in each gap. This is a polynomial of total degree at most $h-k$ in the marked ranks. The constant is $(m-h)!$. Compare its sum against the weights with its unweighted sum. With $t$ marked ranks remaining the degree budget is $`h-t\lt t b_t`$, since $`t b_t\ge k b_k`$ for $1\le t\le k$. In each monomial at least one rank has exponent below $`b_t`$. Sum over that rank first by (1), using its full gap between the others. Ordinary discrete summation raises total degree at most one, also for an empty gap. The sum now uses the preceding weights and the same step works. Termwise elimination reaches the unweighted base. This is the monomial elimination idea from [the row-cover comparison](../../reports/2026-12-26-050558-row-covers.md#agreement-on-shared-comparisons), here applied to the larger budget $h$.

Consequently, if $`k+\sum_{i\in A}h_i\le k b_k`$, the marked expectation in (4) is

```math
\prod_{i\in A} B_{h_i},\qquad
B_h=\frac1{h+1}-2^{-h}.
\qquad (5)
```

Relative orders on disjoint stars in a uniform permutation are independent, and each center wins with probability $1/(h+1)$. All $`B_h`$ are nonnegative, vanishing exactly at zero and one. Without the size condition, a fixed order of the marked centers gives nondecreasing zero-one profiles for every required leaf, of difference norm one. Expand the $k$ centered factors and apply (2) to obtain

```math
\left|\lambda_A\left(\prod_{i\in A} X_i\right)\right|\le 4^k k!.
\qquad (6)
```

This permits both signs in the exceptional large configurations.

## Source deletion

Let $\nu$ be $\mu$ with every source tournament removed. The disjoint source stars have zero mass, so $\nu$ has mass one. For a subcube $W$ fixing $e$ edges, we have

```math
|\nu(W)-\mu(W)|
\le m\,2^{1-m}\left(\sum_{i=0}^k\binom{m-1}{i}\right)2^k k!\,3^{e+k}.
\qquad (7)
```

Fix a possible source $v$. Remove from $W$ its comparisons incident to $v$, rejecting conflicts. Expand the remaining subcube in characters, whose absolute coefficients sum to one. Each resulting graph $F$ avoids $v$. If it needs at most $k-1$ covering vertices then the intersection of its character with the star has zero mass by marking the cover and $v$. If it needs more than $k$, every character after expanding the star is above cutoff. At charge exactly $k$, every cover of size $k$ of a surviving character must omit $v$, as otherwise $F$ would have a smaller cover. Hence at most $k$ incident edges of the star can be included. Each subset in that expansion costs $`2^{1-m}`$ in absolute value. Equation (3) and the sum over $v$ prove (7). We will use (7) only after bounding the exponential moment of the number of selected leaves.
