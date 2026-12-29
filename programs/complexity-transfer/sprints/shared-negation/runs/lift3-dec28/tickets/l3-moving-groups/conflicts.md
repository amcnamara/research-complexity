# Conflict bounds with no opposite cell

Use the [physical experiment and laws](law.md), the [two-score formulation](../../reports/2026-12-29-030129-alignment.md) at `c0fad9df6063989ac94b757b4d8c18414b8bd0ec` and the [earlier sign polynomial](../l3-score-cuts/polynomial.md) at `34a9657de892d76570b6af5fd5b4a13482c7d69d`. Write $`a=\sum_{i=1}^T A_i`$, $`b=\sum_{i=1}^T B_i`$, with $`1\le T=O(P)`$ positive pairs $`B_i\le A_i`$ on the raw cube. There is no restriction on the count tables. The decoder has just their unary bits and constants. Require

```math
        x\in X,\quad y\in Y,\quad a(x)\le a(y)
         \quad\Longrightarrow\quad b(x)\lt b(y).
```

For these pairs take the maximum packing $R$ of disjoint intervals $`(b(x),b(y)]`$. Set $`J=R+1`$, $`q=\log_2(2(T+1)/J)`$. The packing gives $`2^k\ge J`$ by the [chain argument](../l3-score-cuts/scores.md#conflict-count-and-physical-conversion), regardless of the decoder's wiring. Conversely the priced construction there uses at most $`\lceil\log_2(m+R)\rceil`$ NOTs and $`O(P^{7/2}+(T+R+1)^2)`$ gates beyond the joint positive producer bank to get **one full decision** with the reviewed pair, $`m=\Theta(P/\ell)`$. Enough slack at the gate cap is required.

## A condition on arbitrary small subcollections

Set $`d_*=\lceil C_*Jq^2\rceil`$ with the absolute degree constant of the sign polynomial. For **each** set of at most $`d_*`$ producers out of the $2T$, make the following choices afresh.

* For each output choose an implementation and cut, with actual records in both directions, including every bypass and reuse, as in [the record calculation](records.md#physical-observation). Choose at most $h$ marked pools, each of size at least $`\lambda n`$ for the fixed law. Each side of each chosen cut must contain an entire pool. This is exactly what lets each receiver miss a pool. Different sides can use different pools, with no constraint on which other pools they meet. Pad by repetitions if needed, $`2\le h\le c\ell`$.
* The joint tuple of records for these cuts has a list of at most $`2^W`$ values covering positives of probability at least $`1-\xi`$ on the new law. Alternatively use the local predictions of (1) in [the record calculation](records.md), one receiver per pool, with total length at most $W$ on this much positive mass. A worst-case individual log range $w$ suffices with $`W=d_*w`$ and $`\xi=0`$ in the list version.

Then for fixed constants and $`D_h=P\,2^{-C_1 h}`$,

```math
  2^{-C_2Jq^3}\ \le\ \xi+2^{-\Omega(D_h)}+2^{2\lceil W\rceil+O(h)-D_h}.        \qquad (4)
```

Indeed, for the AND of the chosen answers take one local condition per receiver. Its complement is a disjoint union according to the first receiver with any failed answer. For lists use the direct joint enumeration in [the argument for (3)](records.md#what-is-inevitably-communicated). For predictions apply (1) with the same predictions across all cases. Discard unlisted negatives and charge the positive exceptions once. This proves the absolute discrepancy bound on the right for each AND. The sign polynomial in $`a/T,b/T`$ has coefficient sum at most one, degree at most $`d_*`$ and margin on both signs at least the left side. Its monomials expand as averages of these ANDs, repeated factors collapsing. The discrepancy of their weighted sum must cover twice the margin. This proves (4).

No restriction on the negative leakage or its movement is used. There is no need to identify which producers have excess, or to bound count-table crossings. One set of pools need not serve different products in the expansion.

## Scaling

With $`\xi\le2^{-\Omega(D_h)}`$ the conclusion is

```math
                     Jq^3+W=\Omega(P\,2^{-C_1 h}).                    \qquad (5)
```

For a concrete example, give each producer its own cut differing on at most $u$ marks from one of $r$ arbitrary reference cuts, each having both sides of size at least $`2\lambda n`$. Even the reference cuts can be picked separately per subcollection. Delete the union of its deviations and use the two remaining sides per reference as pools. Either $`d_*u\ge\lambda n`$ or (5) applies with $h=2r$. This includes the three cuts with four equal even-triple cells, which have **no** opposite cells. More generally both sides just need to retain some dense pool. Each can differ on a linear number of marks from every reference cut.

Let $`B=2^{C_1 h}`$, $`A=B(1+w)+u`$. Use $u=0$ for the direct pool condition. An individual log range $w$ gives

```math
 \begin{aligned}
 P & = O\left(Jq^2\big(B(q+w)+u\big)\right),\\[0pt]
 R+1 & = \Omega\left(\frac{P}{\log_2^2(2A)
                         \big(B\log_2(2A)+Bw+u\big)}\right).           \qquad (6)
 \end{aligned}
```

For the inversion put $F=P/J$. Then $`q=O(\log_2(2+F))`$ and $`F=O(A\log_2^3(2+F))`$, implying $`F=O(A^2)`$ by comparison with the square root. Substitute back into the first line. In particular the following conclusions hold for every sufficiently large order and on each subsequence, at $`P^8`$ and at any other fixed degree.

* Bounded $h,w,u$ force $`R+1=\Omega(P)`$ and $`k\ge\ell-O(1)`$. This excludes **every growing saving** with any fixed number of unrelated reference partitions, even when the original four-position law admits the [seventy-group redesign](../l3-score-cuts/splice.md).
* At bounded $w,u$ the bound is $`k\ge\ell-C_1h-3\log_2(2+h)-O(1)`$. If $`C_1h\le L/2-3\log_2 L+O(1)`$ it reaches $`\ell-L/2-O(1)`$. At $`h=o(L)`$ it gives $`\ell-o(L)-O(1)`$, for example a loss $`O(\log_2 L)`$ for $`h=O(\log_2 L)`$. A saving $s$ tending to infinity with bounded $w,u$ forces $`h=\Omega(s)`$ somewhere in the polynomial test, or failure of the stated pool condition.
* At bounded $h$ and $`1+w+u=O(\sqrt\ell/L^2)`$ the lower midpoint follows. In general use the denominator in (6). Order $`O(\sqrt\ell)`$ reaches halfway, $`o(\sqrt\ell)`$ excludes the upper halfway target and $`o(\ell)`$ excludes the upper endpoint. When the denominator is $`O(\ell/f(P))`$ for diverging $f$, the gain over the lower comparison in this class is at least $`\log_2 f(P)-O(1)`$.

For completely unrelated cuts, without an $h$-pool condition, [the low-degree conclusions](records.md#arbitrary-unrelated-cuts-without-a-common-collection-of-pools) remain. They do not force a large $R$ in general. Treating each of $`d_*`$ producers as its own pair of pools would cost $`2^{O(d_*)}`$ in (5) and even leave the proved range for $h$.

## The actual signed source

Take any raw decision $C$ on the residual of physical size $s$ with $k$ NOTs. List its NOT inputs in topological order as the integer $p$, first bit most significant. As in the [supervisor extraction](../../reports/2026-12-29-030129-alignment.md#exact-price-for-a-decoder-on-two-scores), $a=p+C$, $b=p$ are increasing, since a fall needs a strict increase in $p$. Set $`T=2^k`$. For $`0\le i\lt T`$ use the actual positive comparisons

```math
     A_i=[2p+C\ge 2i+1],\qquad B_i=[2p+C\ge 2i+2],\qquad
     A_i-B_i=[p=i]C .
```

Their sums give precisely $a,b$ and $`R\le T-1`$. Each pair may use any cheaper implementation of its two threshold functions. Individually one substitutes guessed NOT complements and folds the comparison from the last bit backward, using an AND for a guessed one and an OR for a guessed zero. The first differing digit fixes the answer. This replaces each removed NOT by at most one binary gate. Keeping both final tests permits sharing the substituted cone. For different guessed words the upper bound by separate construction is $`2T(s+O(1))`$ jointly. The original physical cost is still just $s$ and a lower bound may not charge it $T$ times.

In fact with $`T=O(P)`$ even **four** pools suffice per hit, using the two independent balanced cuts of $`A_i,B_i`$. Take the law with the corresponding fixed fraction. With the predictions of (1) given the index and that positive hit, summing (2) forces $`\Omega(P)`$ mean incoming information under the actual positive index. There is exactly one hit on every positive and none on negatives. The same sum of unconditional costs is at least this much. If each pair admits unconditional cost at most $w$, then $`2^k w=\Omega(P)`$. The on-hit version even rules out sublinear positive log ranges on every such pair. This recovers the [earlier signed test](../l3-weak-cuts/margin.md#which-conversions-this-excludes) on the new law. The argument also allows each pair to be determined by a bounded number of other cut outputs in arbitrary order using (1), with an explicit loss $`2^{O(b)}`$ for $b$ such outputs in range. For that last extension sum over the local answer cells with fixed joint predictions.

Computing all the comparisons is unnecessary to test the actual execution at its own word. In the direct substitution implementation, condition on $p=i$. Every original gate outside the NOTs has its genuine value on that event. The added folds and the substituted constants require at most $`O(k+1)`$ additional crossing bits per pair. When the same original placement is used for both comparisons, common sources can be predicted jointly once. Alternatively apply (1) to the **single signed graph itself**, with just two pools at a balanced cut and its one final decision. This already forces linear incoming information with the physical gates shared exactly as built. The reviewed $`O(P^6)`$ full decision with $`k\le\lceil\ell\rceil-17`$ must meet that price too. Placing all gates on one side and sending the other raw inputs costs at most $P$ bits for every decision. Thus the linear communication charge alone cannot distinguish a rapidly growing saving.

A lower bound $`R+1=\Omega(P/\sqrt\ell)`$ or $`\Omega(P)`$ with **no** record premise for these particular comparisons from every $`s\le P^8`$ source would give the corresponding full lower bound by $`R+1\le2^k`$. There is no proof here converting physical size into the needed small records. This distinction also applies to $`s=P^a`$ with any other fixed exponent.
