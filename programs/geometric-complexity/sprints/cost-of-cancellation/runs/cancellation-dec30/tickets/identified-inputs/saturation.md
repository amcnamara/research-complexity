# Every optimal circuit for this polygon expands exponentially

Use the [signed scalar model](formula.md#what-is-being-counted), with arbitrary depth, affine constants, bypasses and real coefficients. For $`p\ge1`$ take $`M=2^p`$ and

```math
P_p=\mathrm{conv}\{(j,j^2):0\le j\lt M,\ j\in\mathbb Z\},
\qquad S_p(X,Y)=h_{P_p}(X,Y).
```

**Claim.** The exact all-price cost of $`S_p`$ is $p$ physical binary maxima. Even requiring only unit absolute error at the $4M$ integer prices below gives the same minimum. In either model the following costs are different.

| What is minimized | Bound |
|---|---|
| Maximum occurrences after unfolding any circuit with exactly $p$ maxima | At least $`2^p-1`$, attained |
| Maximum occurrences $s$ in a completely redesigned signed formula | $`(2^p-1)^{1/4}\le s_{\min}\le 2^p-1`$ |
| Physical maxima $G$ with at most $B-1$ reused maximum outputs, $`1\le B\le p`$ | $`p/(4B)\le\log_2(1+G_{\min}/B)\le 1+\lceil p/B\rceil`$ |

A reused output occurs in at least two later slots after combining affine wires. A use by the final affine output counts as a slot. The second and third conclusions allow arbitrary redesign within their budgets. The first counts literal unfolding of an optimal circuit, after collecting affine paths. It does not assert that every formula is such an unfolding.

## The physical gates and all ties

The [earlier polygon](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/deep-summand/depth.md#attainment-with-signed-binary-gates) at `bb5e533ce46c6439ec5c783fd82d2e5d04d83891` has $`2^p+1`$ indices. Here there are exactly $`2^p`$, with no fixed point of reflection at a fold. This choice allows equality in the binary count.

Set $`S_0=0`$. At level $j$ descending from $p$ to one, put $`D_j=2^j-1`$, let $U$ be the current first price (initially $X$), and compute

```math
z=U+D_jY,\qquad H_j=\max(0,z),\qquad V=U-2H_j,
\qquad S_j(U,Y)=D_jH_j+S_{j-1}(V,Y).
```

Indeed reflection of a lower-half index $i$ to $`D_j-i`$ changes its score by $`(D_j-2i)z`$, and the first factor is strictly positive. The best of the pair has score $`D_jH_j+iV+i^2Y`$. This proves the recurrence. For $z$ negative keep the lower winners, for $z$ positive reflect them, and at zero keep both sets. Apply the rule back up the same recorded gates starting with index zero. Their convex hull is the entire exposed face, also at the origin where every index wins. This is an account of ties, with no requirement to print a witness list. A scalar network on the finite error test need not have the correct ties.

There are $p$ physical maxima at depth $p$, $O(p)$ affine operations and wires using the state and a running offset. Coefficients are integers of $O(p)$ bits. The network can be printed with $`O(p^2)`$ bits including indices. On $b$-bit integer prices, the state update is either unchanged or $`-U-2D_jY`$. The resulting absolute bound $`|X|+2\sum_jD_j|Y|`$ and the offset formula give $O(b+p)$ bits for intermediate values. This is an explicit tractable support in dimension two. Taking $Q$ to be a point at the origin requires no cancellation.

In the collected forms $`z=X+D_jY-2\sum_{k\gt j} H_k`$ and $`S_p=\sum_j D_jH_j`$. Thus each physical $H_k$ occurs in one slot of every later comparison and in the output. The opposite signs are essential to this accounting. Every occurrence of a fixed $H_k$ in the unfolded tree has the same value and the same ternary comparison, by induction in evaluation order. At a tie the scalar copies agree, and the reflection rule uses both alternatives at the physical comparison. Copying an equality creates no new independently selectable score.

## Four observations per slope

At $`Y=-10`$ use

```math
X=20j+h,\qquad h\in\{-9,-3,3,9\},\qquad 0\le j\lt M .
```

All prices lie in the integer box of radius $20M$. Throughout the closed span of each group the unique winner is $j$, since its advantage over $i$ is $`10(j-i)^2+(j-i)h\gt0`$ for $`i\ne j`$. The exact slope there is $j$.

Call a group good if the computed continuous scalar is affine throughout at least one of the three consecutive intervals. Its slope on that interval is within $1/3$ of $j$, by subtracting endpoint errors at distance six. These slope bands are disjoint. A bad group has at least three knots, one in the interior of each interval. Thus among $g$ good and $b$ bad groups there are at least $3b$ knots inside bad groups. Between consecutive good intervals selected in order there must be a knot. At most $b$ of these gaps can meet a bad group, since the spans are disjoint and ordered. Consequently the total knot count is at least

```math
3b+(g-1-b)=M-1+b .
```

This argument does not assume convexity of the computed function or any error control between probes. On a line each maximum can at most double the common number of pieces by inserting one crossing per old open interval. Thus $`G\ge p`$. If $G=p$, every group is good, all $M$ pieces have distinct slopes and there is no spare partition boundary. In particular every physical gate must split **every** earlier open cell. The [formula theorem](formula.md) gives $`s^4\ge M-1`$ even without optimality.

## How saturation forces paths

Order any $p$-gate implementation topologically as $`g_1,\ldots,g_p`$. This order runs opposite to the level indices $j$ of the example. For each gate record the sign of its right slot minus its left slot on the price line. At every stage the partition uses the common records of all earlier gates.

1. **Records.** Every gate has one strict interior crossing in each old open cell by the equality case above. Its slot difference is affine there with nonzero slope. It cannot vanish at a finite old endpoint too, by continuity. After $k$ gates all $`2^k`$ binary records appear once on open cells, since each old record gains both extensions. Adjacent cells differ in exactly one bit. Inside a split only the new bit changes. Across an old boundary the new bit agrees. No genericity assumption is needed.
2. **Signs.** The slope of the next slot difference alternates in sign from cell to cell. At a shared endpoint its value has the sign of the slope on the preceding cell and the opposite sign of the slope on the following cell. As the record parity also alternates, the slope sign is a fixed sign times the parity sign. Therefore changing *any one* earlier bit while holding the others fixed changes this slope sign, even for nonadjacent cells.
3. **Ties.** At a boundary exactly the gate which inserted it is tied. All later gates are strict there, by the endpoint argument. Gate $g_k$ accounts for $`2^{k-1}`$ such boundaries. They are all visible scalar knots, because the common partition is saturated. This describes the tested line. The concrete recurrence above covers all other prices for the upper bound.

Fix $g_i$ and inspect later gates successively, using their **original two slots** as affine forms in raw data and previous gate outputs. Until a gate uses $g_i$ with nonzero coefficient in both slots, every later gate must use it in at least one. If there is no such double use, the final output must use $g_i$ directly too.

To prove this, take the first putative omission. In every intervening gate choose a slot avoiding $g_i$. Compare two records identical except for bit $i$, with these intervening choices. Both are realized. The earlier affine branches coincide as symbolic functions of the line parameter. All intervening selected slots also coincide by induction because each avoids $g_i$. At an omitted comparison, both slot forms now coincide **between records**, so their difference has the same slope on both, contradicting step 2. At an omitted final output this would contradict distinct scalar slopes. This proof would fail if only a small subset of binary histories were realizable.

Count paths to the output by their first use, counting two different slots separately. Each path is one occurrence in the literal unfolding. Write $w_i$ for the count from $g_i$ and give the scalar sink weight one. Then

```math
w_i=a_{i,*}+\sum_{k=i+1}^{p}a_{i,k}w_k ,
```

where $`a_{i,*}`$ is the scalar use indicator and $`a_{i,k}`$ the number of slots of $g_k$ containing $g_i$. Backward induction gives $`w_i\ge 2^{p-i}`$. Without a double use, sum the later lower bounds and one. With first double use at $g_h$, even ignoring all later contributions the count is at least

```math
\sum_{k=i+1}^{h-1}2^{p-k}+2\cdot 2^{p-h}=2^{p-i}.
```

Thus the total is at least $`2^p-1`$. The displayed hinge recurrence attains equality in every row. In particular all but the last maximum must be reused in **any** optimal implementation. The last has just the output as a consumer. This argument permits common affine offsets in the two slots. Insisting that every earlier output occur directly in every later comparison would be false. For example $`V=-D_jY-|U+D_jY|`$ lets one absolute value feed both slots of the next while skipping later comparisons.

## Trading repeated outputs for physical maxima

Given a cap $B-1$ on reused maximum outputs, pad the [formula partition](formula.md#what-survives-limited-sharing) with zero weights to $B$ terms. The piece count gives $`p\le4B\log_2(1+G/B)`$.

Conversely partition the $p$ levels into $B$ nonempty consecutive blocks of lengths at most $`\lceil p/B\rceil`$. A block of length $r$ computes two expressions separately, given its incoming $U$ and raw $Y$.

* For the state use $`V=-\max(-U,U+2D_jY)`$ at each level, with **fresh** subtrees for the two copies of the previous state. The state after $k$ levels costs $`2^k-1`$. Its last operation is a single maximum followed by a sign.
* For the scalar offset sum the $`D_jH_j`$ in the block. For each term separately build its incoming state from scratch in the block. At position $k$ this costs $`2^{k-1}-1`$ plus one hinge, hence $`2^r-1`$ for all terms.

Send just the root of the state expression across each boundary. Omit the final outgoing state and sum the offsets once. The two forms of the fold have equivalent slot comparisons since the state slot difference is $2z$. Every fresh copy therefore has the prescribed physical level's ternary sign in the original recurrence. Ties and the exposed face are unchanged. Only the $B-1$ boundary roots can be used more than once after collecting affine wires. The price is at most

```math
G\le (2B-1)(2^{\lceil p/B\rceil}-1)
```

with $O(G)$ wires in the tree construction with shared boundary roots, $O(p)$-bit coefficients, and maximum depth at most $p$. This proves the table. In particular polynomial size needs $`\Omega(p/\log(2p))`$ reused outputs and this order suffices by taking logarithmic block length. Linear size needs $`\Omega(p)`$ reused outputs and the original circuit suffices. The example has no claim to optimal constants away from saturation.

## Checks and limits

[Paths.lean](Paths.lean) checks the row inequality under the proved slot condition, backward induction from the path decomposition, summation and chord error. [checks.py](checks.py) tests four choices of affine slot offsets per size. It checks direct winners, the signs at copied and original gates, slope parity, paths, integer chords and block recomputation. [The handback](result.md) separates attribution, coverage and the first gap for higher-dimensional Boolean hulls. These results concern the scalar itself. No compiler or lift lower bound is used.
