# When a signed continuation is necessary

Keep the [single pinned domain](restriction.md#the-test) with its two required signs, boundary face $F$ and fixed exterior. Take a monotone observation $H$ of physical size $s$. Here the continuation sees **only** this vector and constants. Fixed extra raw inputs can be included in $H$ or pinned in advance. The adaptive reads allowed in the chain theorem are outside this result.

Discard duplicate wires and write $`w\le s+P+2`$ for the number of bits. Let $A$ be the set of observations on required positives with giant extension set $F$, and $B$ those on required negatives with empty extension set. These sets are disjoint by sufficiency. In this domain the pins ensure that nonempty giant extension is exactly $F$ and gives a global row. A gap word with empty extension need not be negative. There is no requirement on its code unless the same code is used by a promised word.

Order codes coordinatewise. Let $W$ be the **smaller** of the maximum antichain sizes of $A$ and $B$. An antichain consists of pairwise incomparable vectors. Let $d$ be the maximum number of adjacent changes from one to zero along any increasing chain in $`A\cup B`$, with $A$ labelled one. Then

```math
 (d+1)\log_2(P+s+W+2)=\Omega(P),\qquad
 k_{\rm dec}=\lceil\log_2(d+1)\rceil .\qquad (5)
```

The inequality uses the packing and two rational lower premises. The equality, for the least NOT count in **any** decoder with this observation, is elementary. There is such a decoder of size at most $`(2wW+16)(d+1)`$ including its NOTs. Charge $s$ additionally for the observation itself.

For example even an unrestricted-size **monotone decoder** forces $`W=2^{\Omega(P)}`$ if $s$ is polynomial. Both signs then have exponentially many incomparable codes at one fixed exterior and boundary answer per sign. With polynomial $W$ on just one sign and polynomial $s$, any decoder needs at least $`\log P-\log\log P-O(1)`$ NOTs regardless of its size. For intermediate parameters any decoder with $k$ NOTs satisfies $`2^k\log(P+s+W+2)=\Omega(P)`$. At $`s\le P^8`$ this gives no improved unrestricted exponent. Only the lower claim treats the decoder's AND and OR gates as unlimited.

## Force an alternating chain of actual observations

Use the descending construction of [the restriction](restriction.md#one-fresh-test-on-either-side) with $`B(s')`$ in the scale condition, where $`s'=s+(w+1)W`$. There are no temporary marks. At one step let $y$ be the current positive observation. All fresh observations are below or equal to $y$. Denote the sets of feasible and infeasible fresh observations by $`A',B'`$. They are subsets of $A,B$ respectively.

If no $`p\in A'`$ lies below any $`n\in B'`$, one monotone test separates. When $A$ has the smaller width, OR the upsets of the **minimal** elements of $`A'`$, each upset tested by AND of the indicated ones. When $B$ has the smaller width, exclude the downsets of the **maximal** elements of $`B'`$. AND the clauses, each an OR on coordinates where its maximal element has a zero. Each test uses at most $W$ terms or clauses. Including $H$ once, at most $`s'`$ gates suffice, contradicting the individual hard test.

So there are actual observations $`p\lt n\lt y`$. Both inequalities are strict by disjointness of the answers. Retain a feasible physical word giving $p$ and repeat. Reading backwards gives

```math
 p_m\lt n_m\lt p_{m-1}\lt\cdots\lt p_1\lt n_1\lt p_0 ,
 \qquad m=\lceil M/2\rceil .
```

These are comparable **messages**. A positive raw word cannot be below a negative raw word in this promise. No such physical comparison is needed. Each inserted negative gives one fall, so $`d\ge m`$. The scale argument of (2) now gives (5) since $`\log(P+s'+2)=O(\log(P+s+W+2))`$. If the chosen scale exceeds $n$ owners, the logarithm already has order at least $P$.

## Pay for a decoder using just one sign

The following works for any two nonempty disjoint subsets of a binary cube. Along a chain the actual NOT inputs followed by the answer form a lexicographically nondecreasing word, by comparison at the first differing bit. Each fall strictly raises the NOT word. Thus $`2^k\ge d+1`$, the usual inversion lower argument.

Suppose $A$ has the smaller antichains. Rank each $`p\in A`$ by $`r(p)`$, the largest number of falls on a chain ending at $p$. This is weakly increasing on positives. For $`p\le n`$ with $`n\in B`$ one has $`r(p)\lt d`$. For $`p\le n\le q`$ with $`q\in A`$ one has $`r(p)\lt r(q)`$. Append the indicated codes to an extremizing chain.

For arbitrary code $x$ use

```math
 t(x)=\min\bigl(\{d\}\cup\{r(p):p\in A,\ x\le p\}\bigr).
```

This is monotone. On $A$ it equals the rank. On $B$ it strictly exceeds the rank of **every** positive below the input, including when there is no positive above. Hence at level $`t(x)`$ simply test for a positive of that rank below $x$. This decides all required signs.

At each level $i$ use the minimal positives of rank $i$ for the upset test. Use the maximal positives of the same rank for a second test excluding their downsets. Each costs at most $`wW`$ gates. An empty level has constants false and true respectively. Prefix ANDs of the second tests for levels strictly below $i$ give $`[t\ge i]`$ for $`1\le i\le d`$, using at most $d$ gates. Pad to $`2^k`$ leaves with $`k=\lceil\log_2(d+1)\rceil`$. At each depth OR the active flags AND their split thresholds, complement the result once, and route all flags by this bit and its complement. Test only the selected level by OR of the leaf flags AND their upset tests. With $`I=2^k-1`$ internal nodes this takes at most $`4I+k+2(I+1)`$ further gates. The total obeys (5)'s stated cost. If $B$ has smaller width, apply the construction to the order-reversed and sign-swapped instance on complemented codes. Reverse and complement preserve the number of falls. Dualize the resulting circuit by exchanging AND with OR and zero with one, retaining NOT. This realizes the original answers directly on the original wires at identical cost.

This specializes the [classical inversion criterion in Fischer's lectures, Theorem 4.1](https://engineering.yale.edu/application/files/8117/3688/9867/tr1104.pdf#page=16) to a partial set of messages. The size calculation uses only one sign's antichains. Compare [ordered signs](../../reports/2026-12-28-ordered-signs.md) and [the reversal test](../l3-prior/order.md) at `7f823d8ec1a455babe073759fffe415faf81fb44`. A sorted record there can be unrelated to input order. Here the indicated chain is forced in the actual coordinates available to the decoder.

## What the test leaves open

The [two counts](columns.md#a-cheap-count-replacing-the-membership-bit) have width one on each sign. In contrast, sending all ports permits a monotone decoder of unbounded size by OR of the row tests. Its code order has zero falls. The [affine-hull decision](columns.md#one-redesign-valid-for-every-exterior) also admits such an unbounded monotone decoder, by the same row tests on its output. The paid small decision uses signed gates. Thus it is essential to distinguish optimal decoder inversions at **unlimited** size from the joint physical cap.

Conversely any signed decision of size $s$ with $k$ NOTs supplies a chain of monotone observations with at most $`2^{k+1}`$ values. On every input, let $a$ be the integer of the NOT-input word and $f$ the decision. Give all positive unary thresholds of $`2a+f`$. For each threshold guess the corresponding word in the backward sweep of [the restriction](restriction.md#why-a-change-is-forced) and use the cut answer as tail for odd thresholds and one for even ones. Each costs at most $s$ monotone gates. The code has at most $`2^k-1`$ falls on the promise and can be decoded by the preceding construction using at most $k$ NOTs. The size including both parts is $`O(2^k s+4^k)`$. In particular the reviewed $`O(P^6)`$ decision supplies such a chain within $`O(P^7)`$ gates at its same NOT budget, including after exterior pinning. This transformation of an arbitrary circuit can use the whole input before pinning. It does not give a single giant-only message independent of a varying exterior.

At unspecified fixed polynomial degree the existence of a growing saving is therefore equivalent to a polynomial monotone observation for the **whole promise** with polynomial width on one sign and $`d=o(P)`$, using the decoder above. One direction uses $`2^k=o(P)`$, the other $`\lceil\log(d+1)\rceil`$. The conversion need not preserve the eighth power for an arbitrary starting circuit. Establishing the order bound only for one pinned domain gives a necessary test for such a redesign.
