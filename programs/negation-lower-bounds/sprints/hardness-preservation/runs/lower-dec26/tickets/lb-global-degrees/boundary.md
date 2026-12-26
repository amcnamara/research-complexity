# Capacity and the meaning of error

Use the circuits, tests and scores of [the finite degree construction](fibre.md) or [the asymptotic neighbourhood-list construction](lists.md). This note separates two issues. Can one eliminate unused ranks? Does an absolute error bound for one reader apply to a distribution over readers?

## Occupying every rank, including a test at zero extra NOTs

Let $`r_0\lt\cdots\lt r_{m-1}`$ be the old ranks actually occupied on $H=1$. There is at least one since the complete graph qualifies. Let $`n=2^p`$, $`u=n-m`$, and choose the new low limit

```math
\ell=\begin{cases}
u & r_0=0,\\[0pt]
u-1 & r_0\gt0.
\end{cases}
```

Assume $`p\ge1`$, $`\ell\ge n/2`$ and sufficient switch capacity. In [the finite version](fibre.md) require $`\ell\le\lfloor v/64\rfloor^2`$. For [the list version](lists.md) choose $`h=\lceil\sqrt{n}\rceil`$ in advance with $`n=o(N)`$. This fixes the filter and $H$ **before** computing $m$. The construction there uses only $`h=o(v)`$ and $`h^2\ge\ell`$.

Clip $J$ at $`\ell`$ and use low ranks $0$ through $`\ell`$. Assign upper rank $u+i$ to old rank $`r_i`$ on $H=1$. These ranges together occupy every rank. For $`d\le2\ell`$ use $`H\lor[2J+A\ge d]`$ as a score cut. At $`d=2\ell+1`$ use that same rule if $`r_0\gt0`$, since all upper scores strictly exceed it. If $`r_0=0`$ use

```math
[2R+F\ge1]\land(H\lor([J\ge\ell]\land A)).
```

On the low side a yes always passes the first factor. On the high side this is exactly the test at the first odd address. At every remaining address $`d=2(u+i)+e`$, $`e\in\{0,1\}`$, use

```math
H\land[2R+F\ge2r_i+e].
```

This works by order on the attained high ranks. All tests are positive. For an [old comparison at a fixed address](https://github.com/amcnamara/research-complexity/blob/71b866ef57964fd83517c1373d40da46d361d282/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global/address.md), replace the old NOT outputs by the complemented address bits. Start at the frozen answer for an odd test or one for an even test. Fold back through the NOTs, taking the majority of the frozen NOT input, complemented address bit and running bit. An agreement passes the running bit. The first disagreement in forward order overwrites every later effect by the comparison decision. Each majority costs four binary gates.

Decode the new table by the complete tree with one actual NOT per level, using even midpoint tests for the decisions and an odd cut at each leaf. This variant has cost $`O(N^2+n+m(B+q+1))`$ binary gates. It trades the single copy of $B$ in the direct splice for full rank occupancy. It is nonuniform in the occupied rank list. Both central ranks $`n/2-1,n/2`$ occur with both answers in each constructed class. Hence [the two constant faults per bit](https://github.com/amcnamara/research-complexity/blob/7a8bca6f263f14e0f60292f762b636d20254eb9e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-orbits/result.md#each-not-has-two-fault-witnesses) persist. Equivalently a zero fault on a zero decision kills the active path, and a one fault on a one decision activates a lower subtree whose rightmost leaf accepts. Equations (2) and (6) apply with $`\ell`$ for $L$.

For $p=q+1$, $`m\le K=2^q`$. Equality implies $`r_0=0`$, so $`\ell\ge K`$ in all cases. For the fully occupied finite variant $`2K\le\lfloor v/64\rfloor^2`$ is sufficient. The direct splice needs only $`K\le\lfloor v/64\rfloor^2`$. For $p=q$ with $`q\ge1`$, the same proof works when $`m\lt K/2`$ or when $`m=K/2`$ and $`r_0=0`$, subject to the corresponding switch capacity. This is a sufficient condition. A source may occupy every old rank on $H=1$. There is no general zero-slack conclusion here.

## Exact pointwise error in a different model

Here only, allow an externally sampled distribution over deterministic nonuniform readers. Every member has at most $r$ NOTs. The law is fixed independently of the graph. This charges gates per reader and does not implement the sampler in the circuit. The following formula holds on the exhibited promise of alternating rows, and also on **all** inputs of the direct constructions if the flag $H$ is free in both signs. For the finite construction this flag is already known from degrees. Write $`d=\min\{L,2^r-1\}`$ with $L$ from the direct construction. The best worst-input error probability is

```math
\varepsilon_r=\frac{L-d}{2L}.
\qquad (8)
```

**Lower bound.** Every reader misses at least $L-d$ of the $2L$ positions in the disjoint downward pairs counted in [the drop proof](fibre.md#reading-the-scores). Average over readers and take the worst position. This is the chain argument in [Morizumi, Theorem 2, pp. 82–83](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1799-13.pdf#page=2), applied to the comparison inputs of a partial problem. Morizumi uses independent fair input bits. The lower bound needs only a fixed distribution.

**Upper bound.** The comparison address $`2T+F`$ runs from $0$ to $2L+1$ on the exhibited rows. When $H$ is free, use the same address on $H=0$ and subtract $2L$ on $H=1$ by selecting the shifted comparison for each constant. This is positive selection using both signs of $H$. The latter address is $2R+F$ and fits because $`K\le L`$. In either case the desired bit is the parity of this address.

Keep a cyclic block of $d$ downward pairs, choosing its start uniformly from the $L$ possibilities. Answer both positions correctly on retained pairs. On **all** omitted pairs use a single common fair bit at both positions. Keep the two outer positions zero and one. There are exactly $d$ drops. Across consecutive pairs a retained pair ends at zero, a retained successor starts at one, and two omitted pairs agree. Each fixed position of a downward pair is missed with probability $`(L-d)/(2L)`$. Use the interval decoder of [the deterministic bound](fibre.md#reading-the-scores) for each of these $2L$ words. It has at most $r$ NOTs and $`O(2^r)`$ binary gates on the supplied cuts. This proves (8). Independent bits for different omitted pairs could create extra drops. No source circuit is randomized.

**Consequences.** In the finite construction with $p=q+1$, $q$ reader NOTs give pointwise error $`1/(2K)`$ on the whole cube. For $`q\ge3`$ the exact minimum budget at pointwise error $1/3$ is $q-1$, since $`K/2-1\ge K/3`$ and $`K/4-1\lt K/3`$.

For **any** score from a $p$-NOT circuit with $`p\ge2`$, apply the same upper bound with $`2^p-1`$ downward pairs on the full identity score range. It needs no flag at all. Using $p-1$ NOTs gives error $`2^{p-1}/(2(2^p-1))\le1/3`$. Thus the full deterministic obstruction cannot hold at pointwise two-thirds success in this distribution model. With $p=q+2$ in either direct construction, $`L=3K`$ and $`2^{p-2}-1=K-1\lt L/3`$. The exhibited rows then force at least $p-1$ NOTs, meeting the universal upper bound, also without supplying $H$.

[Finite checks](boundary.py) run as `python3 -B boundary.py`. They cover 18,460,592 comparisons over occupied high-rank subsets with $`0\le q\le3`$ and 27,946 sampled-law support words for $`1\le L\le64`$. All assertions here beyond the quantitative trace bound in [Lean](Fibre.lean) are hand deductions.
