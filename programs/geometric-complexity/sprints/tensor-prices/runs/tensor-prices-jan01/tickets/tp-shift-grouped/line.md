# An equivalent question with ordinary rank three

For every nonconstant coloring of the integers $`0,\ldots,2^n-1`$, put $`Q(i,j)=(i-j)^2`$ between the two colors. The proposed bound $`W(n)=O(2^{n/3})`$ for [unrestricted Boolean squares](../tp-shift-threshold/boundary.md) is equivalent to **either** of the following uniform bounds over those colorings,

```math
 \begin{aligned}
 V(Q)&=\min_{0\lt e\le1} r_+\big((Q-eJ)^{\otimes2}\big)=O(2^{n/3}),\\[0pt]
 U(Q)&=\min_{0\lt\delta\le1} r_+\big(Q^{\otimes2}-\delta J^{\otimes2}\big)=O(2^{n/3}). \qquad (40)
 \end{aligned}
```

Here $`r_+`$ charges every exact nonnegative product on the grouped rectangle. All minima exist by integrality of the costs. The first one-copy matrix has ordinary rank at most three. Both matrices charged in (40) have ordinary rank at most nine by expanding in $`1,i,i^2`$ and the corresponding column basis, taking products across the copies. In particular the second test asks for the price of the numbers $`(i-j)^2(k-l)^2-\delta`$ between pairs of the two colors. It has one subtraction from the whole product. A shift **inside** both copies still has to be justified to use this test for $W$.

## Comparing the two placements of the shift

For any table $`J\le P\le CJ`$, define $`U(P),V(P)`$ as in (40). We have

```math
 U(P)\le3V(P),\qquad V(P)\le U(P)+2r_+(CJ-P)+1. \qquad (41)
```

In fact set $`X=P-eJ`$. Then

```math
 P^{\otimes2}-e^2J^{\otimes2}
 = X^{\otimes2}+e(X\otimes J+J\otimes X).
```

Restrict a grouped factorization of the first term to a fixed positive entry in one copy and rescale to obtain a list for $X$. If $X$ is identically zero the two cross terms vanish. Charge the two extra lists separately. Conversely take $`e=\delta/(2C)`$ and use

```math
 (P-eJ)^{\otimes2}
 = P^{\otimes2}-\delta J^{\otimes2}
   +e\big((CJ-P)\otimes J+J\otimes(CJ-P)\big)+e^2J^{\otimes2}.
```

The first two terms on the right are priced together by $U$ at its minimizing shift. This is the shift calculation from [the earlier distance comparison](../tp-shift-threshold/boundary.md#changing-the-distance-without-paying-for-every-shifted-cross-term), separated into its two steps.

For Hamming distance $H$ take $C=n$ and use $`2n`$ oriented agreements. For $Q$ take $`C=M^2`$, $`M=2^n`$. The identity

```math
 M^2-(i-j)^2=i(M-i)+j(M-j)+(M-i)(M-j)+ij
```

uses four nonnegative products. In particular both comparisons back to a common shift have only an additive cost linear in $n$.

## A simultaneous indexing of Hamming and line distances

Use [the integer square fold](https://users.math.cas.cz/~hrubes/PDFs/mrank.pdf#page=6) with [prescribed signs](../tp-shift-threshold/packing.md#store-a-column-of-signs-in-an-odd-integer). For every word $x$ define

```math
 z_n(x)=1,\qquad z_{j-1}(x)=2^{n+1-j}+(2x_j-1)z_j(x),\qquad
 i(x)=\frac{z_0(x)-1}{2}.
```

By induction $`z_j`$ on the suffix ranges bijectively over the positive odd integers less than $`2^{n+1-j}`$. The two signs in the recurrence give the two disjoint halves of the next range. Thus $i$ is a bijection onto the $M$ consecutive integers. Transport the cut by this one bijection on both sides. At each step the squared difference falls by $`4z_j(x)z_j(y)`$ if the signs differ and by zero otherwise. At the end it is zero. Consequently

```math
 Q(i(x),i(y))=\sum_{j=1}^n [x_j\ne y_j]z_j(x)z_j(y). \qquad (42)
```

This gives on the whole cube

```math
 r_+(Q),r_+(H)\le2n,\qquad
 r_+(Q-H),r_+(H-Q/M^2)\le4n. \qquad (43)
```

Indeed for each oriented mismatch and $`a=z_j(x),b=z_j(y)`$ use $`ab-1=(a-1)b+(b-1)`$ and $`M^2-ab=(M-a)b+M(M-b)`$. Every displayed product separates by side and has nonnegative factors. The inequalities also cover coincident indices. The two cheap differences in (43) are stronger than the separate unshifted width bounds.

## The price of transporting any grouped list

Write $`P=A+tD`$ with $`A\ge0`$, $`0\lt t\le1`$ and $`P,D\ge J`$ on the cut. For any allowed $`\delta`$,

```math
 P^{\otimes2}-t^2\delta J^{\otimes2}
 = A\otimes P+tD\otimes A+t^2(D^{\otimes2}-\delta J^{\otimes2}).
```

Use first $`(P,D,t)=(Q,H,1)`$, then $`(H,Q,M^{-2})`$. The two separately expanded terms together cost at most $`16n^2`$ by (43). The last list stays grouped, with only a change of its input indices and a scalar. Therefore on **each** transported cut

```math
 \big|U(Q)-U(H)\big|\le16n^2,\qquad
 V(H)\le3V(Q)+16n^2+4n+1,\qquad
 V(Q)\le3V(H)+16n^2+9. \qquad (44)
```

These bounds prove (40) since $`n^2=o(2^{n/3})`$. For one copy, adding the corresponding difference in (43) and multiplying the shift by $t$ changes the optimized width by at most $`4n`$ in either direction. This gives another way to see the one-copy obstruction for these rank-three cuts. All these comparisons preserve a single positive shift in the **output** square, which can be smaller than a shift in the input certificate.

The normal form permits no assumption that the grouped functions are themselves polynomial in the integer coordinates or split across copies. Low ordinary rank of the target alone cannot distinguish the two orders of nonnegative price still possible in (40).
