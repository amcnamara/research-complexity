# Five omissions per receiver, with one unrestricted exception

**Computer-assisted candidate.** For independent uniform masks conditional on the prescribed counts and binary rows, $T\ge R$ at every length and for every number of receivers if

```math
\#\{i:m_i\lt N-5\}\le1 .
```

In particular **all counts work when $N-K\le5$**. A count below $K$ makes both probabilities zero. The [earlier theorem](../sb-erasure-mean/responses.md) at `baedee31fb2cdcf83f2ee19cdc805eea8895dece` handles $N-K\le3$, or two remaining sizes after removing a minimum and ignoring $N,N-1$. Here we can have four remaining sizes even after those removals, and the exceptional count can be far smaller.

## One fresh row

Use the [minimum-count center](../sb-erasure-mean/center.md) from the same revision. Its fixed-mask argument shows that sharing all center positions while completing everything else privately gives a success probability at least $R$. Fix the center mask and its successful rows. The other receivers still choose independent uniform subsets of their prescribed sizes. For each such count $m$, consider the fraction of spanning $m$-subsets of the entire matrix. The product of the fractions averaged over the remaining rows gives the actual success conditional on this center. The product of their separate means gives the center experiment under this conditioning.

Expose the remaining rows one by one. Write $X$ for the already fixed spanning matrix, $y$ for the next row and $r\ge1$ for the number of fresh rows **including** $y$. For $d=N-m$ let $F_d(y)$ count the successful choices of $d$ omitted positions, averaging over the subsequent $r-1$ fresh rows. It differs from the conditional mean fraction only by the constant $\binom Nd$. The required step for any list of the remaining omission counts is

```math
\mathbb E_y\prod_i F_{d_i}(y)\ge\prod_i\mathbb E_y F_{d_i}(y). \qquad (1)
```

Indeed (1) makes the expected product of the conditional means nondecreasing through the exposures. Integrate the successful center and its mask at the end. All factors are strictly positive even at $y=0$ since the fixed rows already contain a basis.

### Removing coloop bits

A coloop is a row of $X$ whose deletion lowers its rank. Put all coloops into a row basis of $X$. Other fixed rows have zero entries in their coordinates. Each $F_d$ is nondecreasing in each coloop bit of $y$. If sampled, the coloop itself makes that bit irrelevant. If omitted, the other sampled fixed rows have zero there, so changing that bit from zero to one cannot lower rank before the subsequent uniform completion. Hence conditional on the other bits, the product average over these independent bits dominates the product of the averages. Apply scalar covariance one bit at a time. We may use those averaged factors in (1).

At $r=1$ there is a further simplification. Terms omitting two or more coloops fail. Terms omitting exactly one are constant after averaging its bit. Indeed success needs $y$ present with that bit one and the remaining fixed rows selected to span the complementary hyperplane. Terms omitting no coloops are exactly the scores for the prefix obtained by removing the coloops and their coordinates. This smaller prefix has no coloops, since a basis can omit each original noncoloop while retaining all coloops. Its redundancy $N-K$ is unchanged. Products of the sums of those scores and the nonnegative constants expand into nonnegative combinations of products over sublists. It therefore suffices at $r=1$ to prove (1) for a prefix **without any coloops**. Dimension zero is immediate.

## The coefficient test

Use the binary character $`\chi_v(y)=(-1)^{v\cdot y}`$. The map $v\mapsto Xv$ is injective. Identify a word with its support. For a nonzero frequency $v$ surviving the coloop average put $W=Xv$, $`w=|W|`$. It meets no coloop positions, so $w\ge2$. A unit word belongs to the image of $X$ exactly at a coloop. For each set $S$ of omitted fixed positions put

```math
h(S)=\dim\{u:\mathrm{supp}(Xu)\subseteq S\}.
```

This is the dimension still needed after taking the fixed positions outside $S$. Put $`j=|S|`$, $k=d-j$, $h=h(S)$. With $s(b,h)$ the probability of spanning dimension $h$ with $b$ fresh rows as in [the column formula](thin.md#normalization), define

```math
B_d(S)=\binom rk s(r-k,h),\qquad
A_d(S)=\binom{r-1}k 2^k s(r-1-k,h-1)\quad(S\supseteq W).
```

Use zero for infeasible choices of $k$. Then $D_d=\sum_S B_d(S)$ is the mean score. Its normalized version after coloop averaging is

```math
f_d=1-\sum_{v\ne0} a_d(v)\chi_v,\qquad
a_d(v)=2^{-r}\frac{\sum_{S\supseteq W} A_d(S)}{D_d} . \qquad (2)
```

Here and below the sum over frequencies keeps only the surviving ones. To verify (2), when $y$ is sampled the rank gain from its lying outside the fixed span improves success by $s(b,h-1)-s(b,h)$ with $b=r-1-k$. The fixed span indicator has coefficient $`2^{-h}`$ on each annihilating normal. The product formula gives $`2^{-h}(s(b,h-1)-s(b,h))=2^{-b-1}s(b,h-1)`$. Exactly $S\supseteq W$ allow this normal. The other choices give coefficient zero.

It suffices that $`a_d(v)\ge a_{d-1}(v)`$ whenever $d\le5$ is feasible. Indeed the sum of the nonnegative magnitudes is strictly below one by positivity at zero. Thus the reciprocal of any normalized factor has nonnegative Fourier coefficients by the geometric series. With $`f_*`$ a factor of largest omission count, the order gives $`\mathbb E f_*/f_d\le1`$ for each remaining factor by orthogonality. Under density $`f_*`$ the product of the other factors has mean at least one by $\log x\ge1-1/x$ and Jensen. This is the [reciprocal argument](../sb-erasure-mean/responses.md#a-sufficient-condition-for-the-other-profiles). It includes arbitrary multiplicities.

The only comparisons needed have $2\le w\lt d\le5$. Write $`P_d=\sum_{S\supseteq W} A_d(S)`$. We require $`P_d D_{d-1}\ge P_{d-1}D_d`$.

## Many fresh positions

For any $d$ the comparison holds when

```math
r\ge d-1,\qquad w2^{r-d+1}\ge d . \qquad (3)
```

First $`dD_d\le(N-d+1)D_{d-1}`$ by restoring one of the $d$ positions to a successful choice of received rows. For $`P_{d-1}`$ count individual omission sets including their fresh positions, so the binomial coefficient in $A$ is absorbed by summing over choices. Each contains $W$ and excludes $y$. Write $`\rho=1-2^{d-1-r}`$.

For a positive summand, omitting another fixed row either preserves $h$ or increments it. In the latter case the new weight divided by the old is $`1-2^{h+k-r}\ge\rho`$ since $h\le j$ and $j+k=d-1$. Omitting another fresh row other than $y$ gives ratio

```math
2\frac{1-2^{h+k-r}}{1-2^{-(r-1-k)}}\ge2\rho
```

by cancellation, also valid at $h=1$. There are $N-d$ available extra positions excluding $y$, at least one fresh because $k\le d-1-w$ and $r\ge d$ by (3). Each resulting set has at most $d-w$ predecessors. Therefore

```math
(d-w)P_d\ge (N-d+1)\rho P_{d-1},\qquad
d\rho\ge d-w .
```

These two counts prove the desired comparison for (3).

## Small unions suffice for the rest

For the remaining $r$ expand the difference of products and group by $U=S\cup V$, the union of the fixed positions omitted in the two factors. It suffices to check

```math
\sum_{\substack{S\supseteq W,\ S\cup V=U}}
(A_d(S) B_{d-1}(V)-A_{d-1}(S)B_d(V))\ge0 . \qquad (4)
```

Each needed union has $`w\le n=|U|\le2d-1\le9`$. All data needed on this union are contained in the binary subspace $C$ of image words supported inside $U$, restricted to $U$. For $S\subseteq U$, $h(S)$ is just the dimension of the subspace of $C$ supported in $S$. We test **every** $C$ containing the word $W$ and having no unit word on $W$, excluding all unit words at $r=1$ by the constant separation above. There is no bound on the dimension of the original matrix.

[omit.cpp](omit.cpp) checks (4) by integer arithmetic. Its enumeration uses the following reductions.

1. Put $W$ first in a generating basis of $C$ and make all remaining $s$ basis words zero at a distinguished position of $W$. Choose $s$ further pivot positions and make the lower rows the identity there. Try every split of those positions between the other $w-1$ and the outside $n-w$. The remaining lower columns can initially be arbitrary $s$-bit vectors.
2. Choose the pivots to minimize the total weight of the lower nonpivot columns. If a column $v$ contains pivot bit $e$, swapping it with that pivot replaces another such column $u$ by $u+v+e$. The old pivot takes value $v$ and contributes no change. Reject only a strict decrease, even if it changes the split. The top word stays fixed.
3. Sort the remaining columns separately inside and outside $W$, minimizing the concatenation lexicographically over pivot permutations within each pivot block. Two neighboring pivot bits in the same block with identical earlier entries must use the lower bit first in a column distinguishing them. Otherwise exchanging them and re-sorting decreases the concatenation. This proves the rule in `extend`. At least one presentation survives for every required subspace up to the allowed permutations.

For each presentation subset summation counts the words supported inside every subset. Their counts are checked to be powers of two. The code sums over $S\supseteq W$ and $V=(U\setminus S)\cup J$ for $J\subseteq S$. Both tables are scaled by $`2^{r(r+1)/2}`$, enough for the column products. Here $r\le5$, entries are at most $`2^{15+5+5}`$, and fewer than $4^9$ summands per side fit easily in the signed 128-bit accumulator. The table products are widened before multiplication.

| $d$ | $w$ | Last $r$ checked | Presentations | Excluded only at $r=1$ |
|---|---|---|---|---|
| 3 | 2 | 2 | 49 | 17 |
| 4 | 2 | 3 | 359 | 132 |
| 4 | 3 | 3 | 462 | 128 |
| 5 | 2 | 5 | 3575 | 1054 |
| 5 | 3 | 4 | 6862 | 1696 |
| 5 | 4 | 4 | 11261 | 2382 |

All tested sums are nonnegative. Unpruned replay through $d=4$ gives 75, 2379 and 2823 presentations before the exclusions at $r=1$.

### Independent enumeration and limits

[omit.py](omit.py) instead represents $C$ as the kernel of a matrix with $n$ columns. Then $h(S)$ is the nullity of the selected columns. Generate first the columns in $W$ with zero sum and no zero column, then the other columns. At each step choose any vector in the preceding span or a new unit direction. This covers all lists up to row basis change. We may require nondecreasing integer values separately in each block. Choose the smallest remaining vector already in the span whenever possible, otherwise use a fresh unit. Any newly available vectors have that highest bit, so this order is possible. At $r=1$ no column may be zero. This program sums the second factor over supersets of the required complement outside $W$ and uses exact rational span probabilities. It tests the same universal signs with quite different duplication.

Two negative **individual groups** illustrate the limits. The words below generate $C$, with bit zero the first position and $W$ given by the first word. Both have $r=1$. In (4) scale each table by two.

* At $d=5$, $n=9$, use `3, 70, 138, 274, 32`. The sum is $-8$. The unit word at bit five is exactly the case removed by separating the constants.
* At $d=6$, $n=11$, use `3, 134, 266, 530, 1056, 1088`. The sum is $-24$ and there are no unit words.

The second example defeats this unmodified union test beyond five. It does not give a negative comparison after summing all unions, much less a failure of (1) or of the desired average.

From this directory, with assertions enabled and a compiler supporting signed 128-bit integers, run

```sh
set -e
out="$(mktemp -d)/omit"
clang++ -std=c++20 -O3 -Wall -Wextra -Werror omit.cpp -o "$out"
"$out" 3 5
"$out" 3 4 unpruned
python3 -B omit.py
```
