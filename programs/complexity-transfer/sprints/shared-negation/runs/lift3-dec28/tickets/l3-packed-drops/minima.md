# One set of charged points for every positive top

**Candidate obstruction · circuit.** Consider [full drops](packing.md#full-positive-drops), including their integer upper endpoints, on the fixed host. **For the minimum rule, pooling across all possible products still cannot force any growing factor over $`P/\ell`$** on the construction below. A conditional version preserves a hypothetical growing saving. No restriction on the layout, signs of physical probes, row relationships, or order of trials is needed. The minimum rule is essential. This result concerns disjointness, leaving both the numerical union and the shorter certified intervals to be checked separately.

## One partition of one word order

Suppose the high digits of the actual word give an integer $q$ with $D$ possible consecutive values, and the remaining $f$ digits are arbitrary. An interval from a smaller to a larger $q$ must consume the integer $`2^f q_{\rm high}`$. There are only $D-1$ such boundaries. This bound is simultaneous across every path, with arbitrary dependencies and choices after seeing the circuit. If the prefix decrease is always at least $`a\ge1`$, the packing is at most $`\lfloor(D-1)/a\rfloor`$ by charging all crossed boundaries. Within a fixed branch a leading constant or leading zeros simply translate the account.

For a positive top $z$, some positive in every hard comparison below $z$ misses at least $d+1$ of its raw ones, with $`d=\lfloor6\ell\rfloor`$. Use [CERT's positive cover](../l3-cert/shift.md#what-a-hard-step-costs-in-weight) at `038ef2040fb81a9752f2a1f5005bf0b9f6d09a6c`. Briefly, in the binary span representation of the physical host every positive admits a solution supported there and no negative does. A positive missing at most $d$ ones imposes at most $d$ consistent additional zero equations on the affine solution space at $z$. Its chance of containing a uniform support is at least $`2^{-d}`$. A list of $`P2^d`$ samples suffices simultaneously by $`2^P e^{-P}\lt1`$. The OR of their support tests costs at most $`P^2 2^d-1\lt P^8`$. This contradicts hardness after substitution if no positive loses more. This proof uses a different hypothetical cover for each top. **The charged boundaries are common.**

## Transforming an arbitrary source

Start with any full decision of size $`s\le P^8`$ and $`k\le\lceil\ell\rceil`$ NOTs, in a fixed order. If $`2^k\le 2P/\ell`$, the counting obstruction already holds. Otherwise take

```math
 t=\lceil\log_2(P/\ell)\rceil,\quad N=2^t,\quad r=t+1,\quad R=2N,\quad
 w=\lfloor P/(N+1)\rfloor+1 .
```

By the [partial shift](../l3-cert/shift.md#the-ordered-segments-and-the-price) with singleton segments, the new first $r$ input digits are exactly

```math
 q(x)=p_t(x)+\lfloor |x|/w\rfloor\lt R ,
```

where $`p_t`$ is the old high prefix as an integer. The new decision preserves the old decision on the full cube. The remaining $k-t$ suffix digits need no hypothesis. With $`u_t`$ distinct binary gates on paths between the first $t$ old negations the total physical price, including $k+1$ NOTs, is at most

```math
 s+1+r u_t+2P^2+(r+1)(6Rr+4(N-1)+4t).                         \qquad (10)
```

The earlier proof uses $r$ positive passes comparing against moving thresholds and one replay, sharing the binary gates independent of those NOTs and all untouched suffix gates. This is within $`P^8`$ whenever (10) fits, in particular for $`s\le P^8/(2(k+2))`$ eventually. It fits any fixed larger exponent for every stated source eventually. The [reviewed full circuit](../l3-review-windows/review.md) has ample slack at eight. A hypothetical $`2^k=o(P)`$ remains so in the construction, including on a subsequence.

A far positive as above decreases $q$ by at least $`a=\lfloor(d+1)/w\rfloor`$ because the old prefix is nonincreasing below $z$. A minimizing positive for the **new** full word does at least as well in that prefix. Thus every disjoint packing of full drops has size at most $`(R-1)/a=O(P/\ell)`$. In fact $`w\le\ell+1`$ and $`a\ge5`$ eventually. Allowing a selected winner up to $a-1$ **prefix units** above the minimum still forces a crossed boundary. More generally for a prescribed tolerance $b$ use $N$ of order $`(b+1)P/\ell`$ with a sufficiently large constant if $`N\le2^k`$. This gives $`a\ge2(b+1)`$ and $`O(P/\ell)`$ by charging $a-b$ boundaries. The latter statement requires the indicated old capacity when $b$ grows. If $N$ would exceed $`2^k`$, the elementary count is only $`O((b+1)P/\ell)`$.

For a family of disjoint intervals with different rules, at most $R-1$ full drops can cross a boundary. Each of the others stays in one prefix, hence loses fewer than $w$ raw ones **from its own top**. At any given top all such positive witnesses have the one cheap positive cover. Thus a growing gain needs many excursions using these cheap witnesses or a circuit outside this obstruction. In particular the hardness of a larger positive family does not make the selected witnesses hard.

## Why the certified rule escapes

In a certified interval $(a,b]$ the label $b$ is the negative maximum. Nothing in the covering argument places it in the high prefix of the positive top. Even the certified minimum experiment needs a separate argument. Conversely one very long full drop does not show that many disjoint drops exist. For example, over the unrestricted all-host tasks with positive top and minimum rule, the **entire numerical union** is just the interval from the minimum positive to the all-ones label, since the full hard comparison is itself an allowed block. Its cardinality can be large while the disjoint count above is small.

One can also obtain the unconditional minimum obstruction directly by [the earlier spacing argument](../l3-prefix/prefix.md) at `77502b1a38b160fc759a7eb50fb447cf271af927`. All full drops there have length $`\Omega(\ell)`$ inside a single $O(P)$ range. The partial shift gives a coarse prefix certificate even when arbitrary untransformed producers remain. These are corollaries of the cited constructions. Below we also test a single circuit with a large pooled **highest-winner** packing and the small global minimum packing simultaneously.
