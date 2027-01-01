# The six-block question is equivalent to a sharp bound for arbitrary Boolean squares

Work with exact real nonnegative rank $r$ on one cut. For a nonempty distance table $P$ with entries at least one put

```math
 V(P)=\inf_{0\lt e\le1} r\big((P-eJ)^{\otimes2}\big).
```

This counts **total** grouped products. The infimum is attained because the possible counts are integers. All shifts below are strictly positive. Let $`W(n)`$ be the maximum of $`V(H)`$ over the Hamming cuts of nonconstant Boolean functions on $n$ unrestricted bits. Let $`V_d(m)`$ be the maximum for the [block predicates](prices.md) on words, and $`V_d^E(m)`$ the corresponding maximum for [count disagreement](disagreement.md). For either maximum $U$ on blocks, with $`N=dm`$, we have

```math
 W(d\lfloor\log_2(m+1)\rfloor)\le 3U+O_d(N^2),\qquad
 U\le3 W(d\lceil\log_2(m+1)\rceil)+O_d(N^2). \qquad (10)
```

In particular the following three statements are equivalent.

1. $`V_6(m)=O(m^2)`$, a linear per-copy ceiling for every six-block word cut.
2. $`V_6^E(m)=O(m^2)`$, the corresponding ceiling for six simultaneous count disagreements.
3. $`W(n)=O(2^{n/3})`$ for all Boolean cuts, the order forced by [single-copy counting](prices.md#the-obstruction-on-individual-cuts) and restriction.

Indeed for the forward implication choose $`m=2^{\lceil n/6\rceil}-1`$. Extra bits can be ignored in the predicate and then fixed to zero on both sides, showing $W$ is nondecreasing. The reverse implication uses the second bound of (10). This gives an exact reduction of the remaining boundary. It does not decide any of the three equivalent statements.

## Changing the distance without paying for every shifted cross term

Suppose $`P=A+tQ`$ on one rectangle with $`A\ge0`$, $`0\lt t\le1`$, $`Q\ge J`$ and $`J\le P\le CJ`$. Write $`X=Q-eJ`$ for an admissible shift, and $`b=t^2e^2/(2C)`$. Then $`0\lt b\le1`$ and

```math
\begin{aligned}
 (P-bJ)^{\otimes2}
 &= A\otimes P+t Q\otimes A\\[0pt]
 &\quad+t^2\left(X^{\otimes2}+e(X\otimes J+J\otimes X)\right)\\[0pt]
 &\quad+b\left((CJ-P)\otimes J+J\otimes(CJ-P)\right)
       +b^2J^{\otimes2}. \qquad (11)
\end{aligned}
```

The first two lines equal $`P^{\otimes2}-t^2e^2 J^{\otimes2}`$. The choice of $b$ cancels the constant on adding the third. A fixed positive entry in one copy restricts a grouped factorization of $`X^{\otimes2}`$ to one of $X$ after rescaling. If $X$ is zero, both ranks vanish. Taking $e$ minimizing for $Q$ thus gives

```math
 V(P)\le3V(Q)+r(A)(r(P)+r(Q))+2r(CJ-P)+1. \qquad (12)
```

Taking the two restrictions separately charges both lists in full. No factor in the original grouped square needs to split across the copies.

## From bits to counts and words

Encode each count by $`h=\lceil\log_2(m+1)\rceil`$ bits. Extend the Boolean table arbitrarily to the unused words, assigning labels consistently on the encoded grid. Pull back the two-copy decomposition for this bit cut by encoding the two row inputs and the two column inputs on their respective sides. Call its underlying unshifted distance $Q$, a sum of blockwise binary Hamming distances. It costs at most $`2dh`$ products.

With $E$ count disagreement, $T$ the sum of squared count differences and $L$ word distance, we have $`Q\le h E\le hT`$. Therefore

```math
 E-Q/h\ge0,\qquad L-Q/(mh)=(mL-T)/m+(T-Q/h)/m\ge0 .
```

The differences involving only the counts cost at most $`d(m+1)`$ apiece by row counts, since they are sums over blocks. The remaining $`mL-T`$ costs at most $`4N`$ by [the bit expansion](packing.md#balanced-grouping-of-block-counts). Use (12) with $`(P,C)=(E,d)`$ or $`(L,N)`$. In either case the unshifted table and its complement have rank $`O_d(N)`$ by separate block or bit labels. This proves the second inequality in (10).

## From counts and words to bits

Now take an arbitrary Boolean function on $`dk`$ bits where $`k=\lfloor\log_2(m+1)\rfloor`$. Represent each group of $k$ bits by its integer in $`[0,2^k-1]`$, and make the count predicate agree on these grid cells. Complete the rest arbitrarily. In each block repeat bit $j$ exactly $`2^j`$ times for $`0\le j\lt k`$, and fill unused positions with zeros.

For the restricted word distance $Q$ the result is weighted Hamming distance with weights in $`[1,m]`$. For the target unweighted bit distance $P$ use $`t=1/m`$. The nonnegative residual $`P-tQ`$ costs at most $`2dk`$ by oriented bit differences. Alternatively the restricted count disagreement $Q$ indicates a change in each group, so take $t=1$. Then $`P-Q`$ is nonnegative and costs at most $`d\,2^k`$ by the row value of each group. Use $C=dk$ in (12). The costs of both unshifted tables and the target complement are $`O_d(N)`$ in either case. This proves the first inequality.

## What the arbitrary-bit estimate presently gives

For $`K=2^{\lceil n/3\rceil}`$ the [bit specialization](packing.md#balanced-grouping-of-block-counts) gives $`r(H-4^{-K}J)\le10K`$. The [single-shift square identity](https://github.com/amcnamara/research-complexity/blob/24184a290dc9911adb3e249d473a5a0cf85c59d6/programs/geometric-complexity/sprints/tensor-prices/runs/tensor-prices-jan01/tickets/tp-shift/finite.md#a-large-gap-already-at-two-copies) at half that shift yields

```math
 \Omega(2^{n/3})\le W(n)\le40nK+1 .
```

Here the lower bound uses all $`2^n`$ words as representatives with $s=n$ in (5), then takes a slice. The same comparison can therefore recover the logarithm in the block upper bound without the intermediate count table. To remove it this way one must save the factor $n$ in the **total** price for unrestricted bit squares.
