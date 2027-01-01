# A fixed inverse-linear shift already has linear asymptotic cost

**SHIFT · author candidate, transfer only.** Let $L$ be the ordinary Hamming distances from all accepting to all rejecting words of any nonconstant predicate on $`N\ge1`$ bits. Put $`X_\epsilon=L-\epsilon J`$, with $J$ all ones, and write $`r(M)=\mathrm{rank}_+(M)`$ for the minimum number of exact nonnegative real outer products. Set

```math
 \rho(M)=\lim_{p\to\infty} r(M^{\otimes p})^{1/p},\qquad
 I(L)=\inf_{0\lt\epsilon\le1}\rho(X_\epsilon).
```

The copies are grouped into one row tuple and one column tuple. No approximation, common randomness or ignoring terms of small weight is allowed. The limit equals the infimum over powers by submultiplicativity (and is zero for the zero matrix).

For **every** $`0\lt\epsilon\le 1/N`$,

```math
 \rho(X_\epsilon)\le 2(2N+1).
```

Moreover $`\rho(L)-1\le I(L)\le\rho(L)+1\le 2N+1`$. Thus even an optimal lower bound on the proposed invariant cannot beat linear growth. The fixed-shift conclusion only needs the first bound. Arbitrarily small shifts and unrestricted one-copy decompositions are different issues.

## One expensive factor per product

Here is a general finite identity. Take finite real matrices $`A\ge B\ge0`$ entrywise, $`X=A-\epsilon B`$, and a **block length** $`b\ge1`$ with $`0\le b\epsilon\le1`$. Expand $`X^{\otimes b}`$ by subsets of positions carrying $B$. For an even set $S$ let $`P_S`$ have $B$ at $S$ and $A$ elsewhere. Give each odd set to the even set obtained by deleting its greatest element. The children of $S$ append one index in $`D_S=\{i\in[b]:i\gt\max(S\cup\{0\})\}`$. Let $`P_{S,i}`$ replace the $A$ at $i$ in $`P_S`$ by $A-B$. The exact sum of this parent and its signed children is

```math
 \epsilon^{|S|}\left((1-|D_S|\epsilon)P_S
 +\epsilon\sum_{i\in D_S}P_{S,i}\right).
```

Expanding each replacement gives back the parent once and the coefficient $`-\epsilon^{|S|+1}`$ for every child. Every displayed factor and scalar is nonnegative. An empty child list works unchanged. This groups all terms without a remainder.

Suppose $`r(A)\le r`$, $`r(B)\le s`$ and $`r(A-B)\le m`$ with $`r,s,m\ge1`$. A parent of size $k$ costs at most $`r^{b-k}s^k`$. Each replacement costs at most $`mr^{b-k-1}s^k`$. These are actual product counts, since tensoring outer products gives an outer product after grouping. Summing even over all subsets for an upper bound gives

```math
 r(X^{\otimes b})\le (r+s)^b+bm(r+s)^{b-1}.\qquad (1)
```

For the second term, choose the replaced position first and allow any subset of the other positions. This charges the full cost $m$ even for an arbitrarily small coefficient.

## Fix the shift before taking powers

Apply (1) to $`A=L,B=J`$. No accepting word equals a rejecting one, so $`A\ge B`$. Each oriented bit disagreement gives one product of indicators, hence $`r=2N`$ suffices. Take $`s=1`$ and $`m=\min(\#\mathrm{rows},\#\mathrm{columns})\le 2^{N-1}`$ by splitting $L-J$ into rows or columns. Choose $b=N$ once and any $`0\lt\epsilon\le1/N`$. Then

```math
 r(X_\epsilon^{\otimes N})\le (2N+1)^N
 \left(1+\frac{Nm}{2N+1}\right)\le (2N+1)^N 2^N.
```

At **this same shift**, for $`p=qN+u`$, $`0\le u\lt N`$, take $q$ copies of the block decomposition and split each leftover factor at cost at most $m$. The upper bound is $`(2(2N+1))^{qN}m^u`$. Taking roots of order $p$ and then the limit gives the claimed linear ceiling. This includes the one-bit endpoint where the shifted table can vanish.

## Comparison with the unshifted price

For any $`R\gt\rho(A)`$ there is a finite constant $`K_R\ge1`$ such that $`r(A^{\otimes j})\le K_R R^j`$ simultaneously for $`j\ge0`$, using rank one for the empty product. Factor all the $A$ positions of a product **together**, permuting row and column coordinates back afterward. Thus (1) holds with $r$ replaced by $R$ and the whole right side multiplied by $`K_R`$. For each block size $b$, every fixed shift in $`(0,1/b]`$ therefore satisfies

```math
 \rho(X)\le(R+s)\left[K_R\left(1+\frac{bm}{R+s}\right)\right]^{1/b}.
```

For any desired tolerance, first choose $R$ close to $`\rho(A)`$, then a sufficiently large **finite** $b$. The bound holds on that whole shift interval after the power limit. In the other direction expand $`A=X+\epsilon B`$ with only positive signs, using the same grouped estimate for powers of $X$. This gives $`\rho(A)\le\rho(X)+s`$ for each admissible shift, including any with $`X=0`$. Specializing to $B=J$ gives the two-sided comparison.

## What this excludes

The [sprint's exact weighted gauge](../../../../TRANSFER.md#4-a-numerical-obstruction-at-a-fixed-law) could already discount a costly component by its coefficient. That discount is unavailable here. For instance $`J+\delta I_d`$ still costs $d$ per copy for every $`\delta\gt0`$ by ordinary rank. In (1) the saving comes from placing **at most one** costly component in a whole block. The hypothesis that the subtracted direction itself is cheap matters.

[Hrubeš, Theorem 2.3](https://users.math.cas.cz/~hrubes/PDFs/Epsilon.pdf#page=6) relates circuit size to the minimum shifted **one-copy** rank. Since $`\rho(X)\le r(X)`$, the asymptotic price is a weaker lower-bound test. This ceiling puts no upper bound of the same order on one-copy rank or circuit size. It gives no implication for the geometry minimum. The [sprint](../../../../SPRINT.md#two-independent-receiving-tests) and [source comparison](../../../../SOURCES.md#program-transfers) are pinned at `4529bbda0f9b89ce95cd552baaf13095d3828b3b`. The proof uses only finite algebra and the elementary power limit. Independent review and priority are open.
