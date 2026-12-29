# A full decision with few actual transcript changes on the tested chains

Use [the selected weights and list guarantee](selection.md) with $`|\mathcal J|=O(P/\ell)`$. For **all** sufficiently large orders, there is a signed separator of the two full closures at

```math
 k\le\lceil\ell\rceil-17,\qquad O_\delta(P^7)\ \text{physical gates}
```

whose **actual word of NOT inputs followed by the answer** changes at most $`O_\delta(P/\ell)`$ times on every fixed-sign test there, simultaneously. This is the [reviewed all-orders NOT bound](../l3-review-windows/review.md#application-with-the-graph-fixed) at `2c23d94f3a833c4a7a95e687c65ae2d1b9a9d047`. The new feature is its behavior on a growing family of chains. It escapes an argument about mandatory changes even if the argument restricts its observations to ordered transcripts of actual signed designs within this budget.

## Suppress the fine search

Use the [signed construction](selection.md#use-raw-weight-once-even-with-many-data-slices), including the raw weights for $R,R'$ and the selected data tests, with their $M$ bits summing to $Y$. It supplies $F_-,F_+,D,H$ by positive gates once given the exact flags of $Y$. On the stated chains $D=H$ gives the fixed sign. Put

```math
 A=F_-\lor(F_+\land D),\qquad B'=F_+\land(F_-\lor H).
```

Then on all promised inputs $A$ never accepts a negative and $B'$ never rejects a positive. They agree whenever either pair agrees there, in particular on every tested chain.

Consider any full decision specified by an increasing integer $`0\le u\lt N`$ with positive unary cuts, and a positive network on raw inputs and the exact index flags for $u$. Correctness is required only at the actual index. Let $`t=2^j`$ and $`q=\lfloor u/t\rfloor`$. Search the sum

```math
 S=Y+q,\qquad 0\le S\lt M+\lceil N/t\rceil.
```

This takes $`\lceil\log_2(M+\lceil N/t\rceil)\rceil`$ NOTs. Take the thresholds at multiples of $t$ of $u$ for the cuts of $q$. As in [the omitted-bit calculation](refine.md#one-monotone-score), one has both signs of every summand bit, hence the exact flags of $Y$ and $q$. For $`1\le i\lt t`$ use the fine threshold

```math
 A\ \lor\ \left(B'\land
  \bigvee_{a=0}^{\lceil N/t\rceil-1}
   ([q=a]\land[u\ge at+i])\right).
```

Use constant zero for thresholds beyond the range. Run a $j$-NOT binary search on these bits. On a disagreement of $A,B'$ on the promise, it gives exactly $`u-qt`$. When both agree it gives the constant $0$ or $`t-1`$ depending only on the answer. Reassemble the index from $q$ and the fine result by AND of flags. Ignore index combinations beyond the last actual index. Feed the flags to the old positive network with result $W$ and return $`A\lor(B'\land W)`$. Even an invalid fine index then cannot cause a wrong answer.

Implement both binary searches by inverting once per level the OR of the active comparisons. Their NOT inputs are exactly the binary digits of $S$ followed by the digits of the fine result. All other gates are positive. On the tested chains $S$ is nondecreasing and takes at most $`M+\lceil N/t\rceil`$ values, and the fine digits and answer never change. This proves the transcript estimate when $`N=O(P)`$ and $`t=\Theta(\ell)`$. Size above the two networks is at most $`O(P^3)`$ for these ranges, including all sign tables and selectors.

## Exact slack and scales

Take the width-seven decision with the same fixed 64-cycle grouping as in the review. With $J$ crossing incidences the reviewed cut is $`1200(J+1)\le v`$. Use $u$ equal to the quotient of the sum of the group hull dimensions by seven, with positive unary cuts and

```math
 N=\lceil(J+1)/7\rceil\le v/8400+1 .
```

The entire rank and post-selection work of that construction takes $`O(P^6)`$ gates. Retain it and replace only the search. Choose $`t=\Theta(\ell)`$ a power of two small enough that eventually

```math
 t(M+1)+1\le v(1/8192-1/8400).
```

This is possible because $`M=O(P/\ell)`$ with fixed constants and $`P=16v`$. For example round down to the previous power of two a sufficiently small fixed positive multiple of $\ell$. Consequently

```math
 t(M+\lceil N/t\rceil)\le t(M+1)+N\le v/8192
 \le 2^{\lceil\ell\rceil-17}.
```

The sum of the two search depths is the ceiling of the logarithm on the left since $t$ is a power of two. This proves the stated cost and height together. Using the stronger subsequence constant from the review at its exact end would not supply this slack. No extra constant on that subsequence is claimed.

For **all** data weights one can take $`M=O(P)`$ and the same $`t=\Theta(\ell)`$. This gives $`\ell+L+O(1)`$ NOTs. On a tested chain the data stay fixed, so the change of $Y$ is still only $`O(P/\ell)`$ from the two raw quotients. The same transcript bound holds with this higher NOT count. The uniform [monotone observation](windows.md) itself requires no such larger signed budget or prescribed $\delta$.

More generally, for a signed fallback with $k$ NOTs use $`N=2^k`$ and take $u$ to be its actual NOT-input word. The [cut conversion](transfer.md#two-records-without-replaying-the-merger) provides its unary cuts and the odd answer cuts for the final network by $`O(Ns)`$ gates for original size $s$. Select the appropriate odd cut by the reconstructed flags. If $`N=O(P/\sqrt\ell)`$ take $t$ of order $`\sqrt\ell`$ with $`M=O(P/\ell)`$. Both the coarse transcript range and $M$ are $`O(P/\ell)`$, at a total NOT bound of $`\ell-L/2+O(1)`$. This is conditional on a fallback at that scale, and a saturated size $`P^8`$ can cost degree nine by this conversion. The concrete width-seven construction needs no such replication. These prices do not give a lower bound on a redesigned separator or improve the unrestricted NOT count.
