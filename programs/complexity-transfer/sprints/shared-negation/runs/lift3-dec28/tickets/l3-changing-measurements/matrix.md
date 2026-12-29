# A fixed mark can query any parity of one moving image

**PRIOR · compare · candidate construction.** In the [opposite extensions](https://github.com/amcnamara/research-complexity/blob/7a15697a0edb11ab287dd0b7770cfdbade5a993f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/adverse.md) the two masks have a common long prefix. On just those two inputs, even at linear projected rank, one distinguishing permission already gives the answer. Replace that test by one in which the **same** suffix distinguishes many different prefixes. A circuit still has to produce only one bit for a fixed matrix and mark.

Take [exactly (1)](https://github.com/amcnamara/research-complexity/blob/1cb67bd996a6fb94d9732ee5b7909afb2b3fc0a2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-044629-masks.md#the-sufficient-statement) with $`P=16v`$, $`M=16P`$, $`h=g`$, $`16\le g\le\ell=\log_2 P`$, $`m=M+2g`$ and $`n=2M`$. Work over the binary field. Choose an observation budget $`1\le b\le\lceil\ell\rceil`$. Set

```math
       d=\left\lfloor P/(128b)\right\rfloor,\qquad N=32bd,\qquad R=16d.
```

Here $d$ is the length of the parity query and also the number of tested times. It is unrelated to the auxiliary dimension of the [image algorithm](https://github.com/amcnamara/research-complexity/blob/7a15697a0edb11ab287dd0b7770cfdbade5a993f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/images.md). The construction gives an example on the ordinary mask and a second example on the complementary mask before circuit dualization.

## Two arrays of fixed linear maps

Fix binary matrices $`U,G,D,E`$ of shapes $`d\times N,N\times 2d,d\times R,R\times d`$, respectively. For independent uniform $`x\in\mathbb F_2^N`$ and $`z\in\mathbb F_2^R`$, write

```math
 Z=D\,\mathrm{diag}(z) E,\qquad
 F_x(a)=U\,\mathrm{diag}(x)G a \qquad (a\in\mathbb F_2^{2d}).
```

Choose the matrices to have two properties.

1. For each nonzero $c$ of length $d$, the word $Zc$ is uniform in dimension $d$ over $z$.
2. For any list of up to $`2b`$ linearly independent $a$'s the corresponding $`F_x(a)`$ are independent uniform words of length $d$ over $x$.

For the first, sample $D,E$ independently with fair entries. Fix nonzero $c$ and a nonzero output functional $p$. For $`p^\top Zc`$ to vanish identically in $z$, the product of two independent fair bits must vanish at every one of $R$ positions. The total failure probability is below $`2^{2d}(3/4)^R`$ by a union bound. Nonvanishing of every such form gives surjectivity.

For the second, failure for some independent list would give a nonzero $`d\times 2d`$ matrix $W$ of rank at most $`2b`$ with

```math
                      U_{:k}^{\top} W G_{k:}^{\top}=0
                      \quad\text{for every }k .
```

Indeed take a nonzero linear functional on the output tuple killing all draws. If its coefficient vectors are $p_j$ and the input list is $a_j$, take $`W=\sum_j p_j a_j^\top`$. Independence of the list ensures $`W\ne0`$. There are at most $`2^{6bd}`$ candidate matrices by factoring through dimension $`2b`$. For one such matrix and random independent $U,G$, at each $k$ the vector $`W G_{k:}^{\top}`$ is nonzero with probability at least one half, and then pairing it with the independent column of $U$ gives one with probability one half. Failure probability over all candidates is at most $`2^{6bd}(3/4)^N`$. Both bounds tend to zero. Fix the four matrices once, before the circuit, its observations, and either switch word.

## Prefix and suffix columns

Use independent row coordinates in the following blocks. The letters denote injections of a vector into that block, and a subscript denotes the injection of the corresponding unit.

| Block | Dimension | Role |
|---|---|---|
| $X$ | $N$ | first switches |
| $B$ | $R$ | second switches |
| $A$ | $d$ | names |
| $S$ | $d$ | times |
| $J$ | $d$ | selector |
| $Y$ | $d$ | observed image |
| $H$ | one | final check |

Here $B$ is a row block only in this display and the next computation. Use the following ordinary columns in this order.

* For each $k$ put $`X_k+\epsilon Y(U_{:k})`$ for both bits $`\epsilon`$. Enable just the choice $x_k$.
* For each $r$ put $`B_r+\epsilon S(D_{:r})`$. Enable just the choice $z_r$.
* Enable all $d$ columns $`A_j+X(G_{:j})+B(E_{:j})`$.
* Of the time columns $`S_j+X(G_{:d+j})`$ enable exactly the first $i$. Place the cut just after that $i$th position, with $`1\le i\le d`$. In the continuation all later columns of this type are disabled. From a later list of plain $S_j$ enable just those with $`j\gt i`$.
* For each $j$ put $`J_j+\epsilon A_j`$ and enable just the choice $c_j$. Finally put $`Y_j+\epsilon H`$ and enable just the choice $u_j$ at every $j$.

The fixed mark is $`\sum_j J_j`$. Only one bit, its membership in the enabled span, is requested. The suffix chooses $c$ and $u$ as ordinary mask entries, with no advice to a circuit. Every two-way choice is implemented by two physical positions. No complement gate is being assumed free on an arbitrary mask.

At the cut project onto $`X,B,A,S_{[i]}`$, with $`[i]`$ denoting the first $i$ coordinates. The enabled prefix columns are a basis under this projection. In fact the request with only $`A(c)`$ nonzero forces the name coefficients $c$, the second switch coefficients $Ec$, the time coefficients $`(Zc)_{[i]}`$ and then the first switch coefficients $`G a_i(c)`$, where

```math
          a_i(c)=(c,\Pi_i Zc),\qquad
          (\Pi_i w)_j=\begin{cases}w_j& j\le i,\\0&j\gt i.\end{cases}
```

The same elimination with arbitrary right sides proves bijectivity. The **unique prefix image** for the request has $Y$ part

```math
                          Y_i(c)=F_x(a_i(c)).                        \qquad (1)
```

Its remaining parts are fixed by $i,z,c$. The $S$ tail equals the tail of $Zc$. Consecutive images change by a single direction with coefficient $`(Zc)_i`$ in the $Y$ part. A change of direction can thus be cheap for one step while changing the long-term information in a record.

At the mark all selected $J$ columns must be used. They impose this very request. The later plain $S$ columns clear the tail. The chosen $Y$ columns then have forced coefficients $`Y_i(c)`$. The last row vanishes precisely when

```math
                          u^\top Y_i(c)=0.                           \qquad (2)
```

All $`A_0=N+R+4d`$ enabled columns are independent, by following the same equations with zero target. For any $i,z$ and nonzero $c$, the response vector in (1) is uniform over $x$. Thus each fixed nonzero query $u$ gives both signs on the same suffix. Even the set of suffixes with $`c=e_j`$ is sufficient for the lower test.

## Put the experiment inside the exact promise

Write $`\Delta=0,\ldots,g-1`$. We give two lifts of the same calculation.

| Quantity | Direct construction | Disabled-mask construction |
|---|---|---|
| Height $r$ of the matrix carrying (2) | $`M+2g`$ | $`M-2g+1`$ |
| Permanent enabled zero-bottom columns $a$ | $g$ | $`4g`$ |
| Enabled leading units $K$ | $`M-g-A_0`$ | $`M-5g+1-A_0`$ |
| Weight on this side | $`M+\Delta`$ | $`M-g+1+\Delta`$ |
| Nullity on this side | $`g+\Delta`$ | $`4g+\Delta`$ |

In each case $`r-K=A_0+3g`$ and $`A_0\le P`$. Put the listed $K$ units in a fresh top block first. Fit the preceding bottom construction into the remaining rows, leaving all unused rows zero on its columns. Give the permanent zero-bottom columns and $`g-1`$ optional zero-bottom columns positions after the query, enabling the first $`\Delta`$ optional ones. All nonunit columns so far, including the mark, receive independent uniform top parts. The leading units absorb these parts, so they leave (1) and (2) unchanged, with top part zero on the prefix request. Append independent uniform full-height columns, always disabled on the test inputs, until there are $`2M`$ ordinary columns. The listed counts and ranks now follow directly.

Let $F$ be the number of appended columns. The number of structured ordinary columns besides the units is $`2A_0-d+a+g-1`$ by counting the pairs and the unpaired names. In particular $`F\ge M-2P-5g`$ eventually. Simultaneously enforce the following properties on the augmented matrix $Q$ of height $r$.

* A fixed nonempty support through $`M/32`$ sums to zero with probability at most $`2^{-K}`$, since at least one nonunit is needed. There are fewer than $`2^{M/3}`$ such supports for large $M$ by the binomial bound.
* For nonzero row functionals a prescribed short support on the units and appended positions fixes the first $K$ coefficients and $F$ independent fair bits. A union bound gives at most $`2^{M/3+r-K-F}`$ failure. This includes support zero and ensures full row rank.
* In a column subset containing some units, quotient out those units. The remaining top rectangle is uniform with independent entries. Also use this argument when no units are present. By [the rank-loss estimate](https://github.com/amcnamara/research-complexity/blob/7a15697a0edb11ab287dd0b7770cfdbade5a993f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/images.md#simultaneous-events), with $`s=\lceil3\sqrt M\rceil`$, simultaneous rank at least $`\min(K,|I|)-s`$ on all subsets $I$ fails with probability at most $`4\cdot 2^{2M+1-s^2}`$. This gives at least $`\min(r,|I|)-P-3g-s`$.

All failure bounds tend to zero. Fix the lift. In the direct example $`[B\mid t]=Q`$. In the disabled example use as $`[B\mid t]`$ a basis matrix of $`\ker Q`$, retaining the last position as mark. Its row rank is $`m=M+2g`$. The two support requirements interchange. On any subset $I$ including or excluding the mark its rank is

```math
                  |I|-r+\mathrm{rank}(Q_{\bar I}).
```

This is the dimension of the projection of $`\ker Q`$ onto $I$, by subtracting the kernel of that projection. The rank requirement therefore transfers too.

In the disabled example the original ordinary mask $T$ is complementary to the test mask on $Q$. Its weight is $`M+g-1-\Delta`$. Let $e$ be the mark-membership bit on the test side. By [marked duality](https://github.com/amcnamara/research-complexity/blob/7a15697a0edb11ab287dd0b7770cfdbade5a993f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dual-images/images.md) the required original bit is $`1-e`$. Using the rank formula, or restricting the row words of the original matrix to the disabled set, gives

```math
         |T|-\mathrm{rank}(B_T)
          = |T|-m+(4g+\Delta)+e=3g-1+e.
```

This lies in the specified range on both signs. Gatewise duality uses precisely the same size, with constants exchanged as well. Thus the parity test occurs on every weight of the stated middle interval in either orientation, on separate admissible matrices fixed before the observation scheme. It is a test of sequential presentations on this scan. It does not require an arbitrary circuit to use that scan.

## Checks

[Forced.lean](Forced.lean) checks the substitution after the equal terms have been cancelled, distinction from every previous graph vector when the last time bit is one, and the dual counts. [switches.py](switches.py) uses the two-time example in which the switch bits directly parameterize every entry of $Z$ and $F_x$. It summed the selected columns for 24,576 prefix requests, giving 61,440 hits and 36,864 misses after the queries. All 210 ordered pairs of distinct nonzero directions had uniform joint outputs. It separately checked 46,392 tuples of lifting parameters. The simultaneous rank and support estimates and the construction of the scalable arrays are written proofs.
