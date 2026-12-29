# What polynomially many observation values can buy

**SPREAD · reuse · candidate.** Keep the [fixed host, signs, physical gates and width-seven selector](rows.md#fixed-inputs-and-count). Write $F(A)$ for its unweighted count with the monotone side vector $A$. There are two distinct conclusions.

* [Small one-way observations](rows.md) have exactly $`F_0=1+\lfloor(D-2)/7\rfloor`$ levels. With only a **polynomial joint range** restriction even one scalar can save a positive fraction of these levels at the literal $`P^8`$ cap. The count for that example is exact.
* **Over fixed polynomial degrees**, getting $`F(A)=o(P)`$ with polynomial joint range and polynomial monotone production is equivalent to getting a growing NOT saving by unrestricted redesign. This remains true with one scalar produced in full. It works either on all sufficiently large orders or along the specified subsequence. In particular a universal linear lower bound for these grids would imply the requested lower bound against all redesigns. The existence of a growing saving remains open.

Here production in full supplies all threshold wires in one monotone DAG. A separate estimate below charges selected comparisons of an implicitly represented scalar, including the work that would have produced its value. No observation is free advice about the current input.

## Pay for the supplied code

Let $C_7$ be the original decision. Supply every threshold of $`U=2p+C_7`$, where $`p=\lfloor R/7\rfloor`$. This is possible in cost $`W_7=O(P^7)`$ with zero NOTs. Use the shared monotone rank thresholds for even tests. For threshold $2i+1$ return

```math
 [R\ge 7i+7]\ \lor\ \big([R\ge 7i]\land C_{7,i}\big),
```

where $`C_{7,i}`$ is the [reviewed fixed-start test](../l3-window/proof.md#price-including-selection) on ranks $7i$ through $7i+6$, with its nonemptiness check. It gives the same decision on that interval even on gap inputs. The test costs $`O(P^6)`$ for each of $`O(P)`$ intervals. This price includes all rank and local hull computation. Above and below the range use constants.

For a vector of $d$ finite ordered coordinates, let $S$ pay for all its coordinate thresholds on the whole input cube, sharing physical binary gates. Let $M$ count the distinct joint values and $n$ the number of attained promised cells. We have $`n\le (1+\lfloor D/7\rfloor)M`$. If using another encoding include every comparison needed to obtain the stated thresholds. Put $`F=F(A),\ h=\lceil\log_2 F\rceil,\ Q=2^h`$. A sufficient total price for an exact decision with $h$ NOTs is

```math
 W_7+S+dM+4n+2F+6Q . \qquad (2)
```

To prove it, expand the cell $`(i,a)`$ to one code $`(2i+s,a)`$ for each supported sign $s$. This is just $`(U,A)`$ on promised words. A positive-to-negative change on an increasing code chain projects to a charged pair of cells since $`2i+1\le 2j`$ forces $i\lt j$. Delete identical consecutive projections. Conversely list the endpoints of the charged pairs along any cell chain, positive then negative for each. A negative endpoint followed by the next positive start is ordered even if the cells coincide. Thus the maximum number of sign falls on a code chain is exactly $F-1$. This identifies the setting of the [supplied-code decoder](../l3-interfaces/order.md) at `1302e010cb4458c00bb747385b5864fb7fd52081`. Any decoder seeing **only** these threshold wires needs at least $h$ NOTs at any size. Along such a chain, the decoder's NOT inputs followed by its answer are lexicographically nondecreasing by the first differing digit. Each fall strictly increases its NOT word. This optimality concerns the decoder at the stated interface.

For a cell $z$ let $L(z)$ be the maximum number of charged steps ending there. The maximum over all cells is at most $F-1$ since one can truncate after the last charge. It is nondecreasing and increases strictly on a charged pair. Give the expanded code $`(2i+s,a)`$ the label $`2L(i,a)+s`$. These labels are ordered on comparable codes, including ties in selector value, by exactly the preceding step rule. On arbitrary arguments define

```math
 V(u,y)=\max\big(\{0\}\cup
 \{2L(i,a)+s:(2i+s,a)\le (u,y),\ s\text{ supported at }(i,a)\}\big).
 \qquad (3)
```

Hence $`V(U,A)`$ is a monotone scalar in $`[0,2F-1]`$, with the desired parity on the promise. All table choices are off-line choices of connections. To supply all its thresholds, compute $`[A\ge a]`$ once per profile by conjunction at cost at most $dM$. Conjoin with the appropriate $U$ threshold for each of at most $2n$ codes. OR these indicators by label and take suffix ORs, costing at most another $`2n+2F`$. This proves the production part of (2). It also shows that replacing the vector by this scalar never increases the count, by the parity bound below.

Select the integer half by the binary flag search with one NOT per depth. A right interval starting at $j$ tests threshold $2j$, including high padding. At most $`4(Q-1)`$ gates suffice including the NOTs, as in the [reviewed selection](../l3-review-windows/review.md). Gate threshold $2j+1$ with leaf $j$ and OR over leaves, at most $2Q$ more gates. This also covers $F=1$. Thus (2) prices every producer, every comparison, every flag and the final decision. In particular polynomial $S,d,M$ suffice. At eight (2) is a literal sufficient test. For example it fits eventually if $`S+dM=o(P^8)`$ and $`M=o(P^7)`$. For class counts the direct method in [the first note](rows.md#physical-meaning-and-checks) avoids this table even if its bound is large.

## Put a redesign into one scalar

Take **any** exact separator $C$ with $k$ physical NOTs and $u$ binary gates. Let $`N=2^k`$ and $t$ be the actual NOT-input word in topological order, high bit first. Set $`Z=2t+C`$. It is nondecreasing on the entire cube, by the same first-digit argument. Each charged pair in the grid for $Z$ goes from $2t+1$ to some $`2t'\ge2t+1`$, so it increases the integer half by at least one. In between, the half never decreases. Hence

```math
 F(Z)\le N. \qquad (4)
```

More generally any monotone scalar in $`[0,2B-1]`$ of required parity gives at most $B$ levels.

For a fixed threshold of $Z$, cut the NOTs and feed their uses the complements of the proposed transcript digits. Compare each producer against the corresponding digit, with the cut output last. From a terminal one fold backwards by $`(d\land a)\lor((d\lor a)\land y)`$, where $d$ is the read bit, $a$ the complemented proposal and $y$ the tail. Through the first disagreement the producers are genuine. At that disagreement equal wires force the comparison, masking all later errors. Earlier opposite wires pass the tail. This is the [ordered-sign comparison](../../reports/2026-12-28-ordered-signs.md) at `d040a7b5cfc0b7d33665d81a8adef5eccad821ce`.

Let $b$ count binary gates with a NOT ancestor, **including** those needed only for the final output. Compute the other $u-b$ gates once. For all $2N-1$ nonconstant candidate thresholds together the price in (2) can use

```math
 S\le u-b+(2N-1)\big(b+4(k+1)\big),\qquad d=1,\quad M\le 2N . \qquad (5)
```

Take $`k\le\lceil\log_2 P\rceil`$ for a proposed growing saving. Then (2) and (5) stay polynomial and (4) gives $`o(P)`$ levels. Conversely (2) for $`F=o(P)`$ gives $`\lceil\log_2 P\rceil-h\longrightarrow\infty`$. On a subsequence use the width-seven family on all other large orders if a total family is desired. This proves the equivalence. Under [the three Lift2 inputs](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#why-the-lower-comparison-survives-sharing) every such polynomial implementation has $`F=\Omega(P/\log_2 P)`$, by applying the packing, fixed-alphabet lifting and rational degree bound to (2). No step gives $`\Omega(P)`$ without further assumptions on the observations.

## Selected comparisons at eight

For a tag $Z$ as above there is also a direct implementation of this **same grid** with $`F=F(Z)`$ levels, without building an array of all thresholds of $Z$. It evaluates the implicit scalar anew as needed. Use the following sufficient total price instead of (2) with (5).

```math
 W_7+u+hb+(h+1)(2N+4k)+8N(2Q-1)+2(Q-1)+h . \qquad (6)
```

Here $b$ still includes output-only gates affected by NOTs. Unlike replaying only a transcript prefix, a test even at an internal split may depend on the low bit of $Z$.

Fix the current value of $U$ for the argument. To test $`V(U,Z)\ge T`$ for the active threshold $T$, traverse the cut gates of $C$ in one pass. At each cut take the largest possible scalar $z$ extending the tentative earlier transcript with a zero here, with all remaining bits including the answer equal to one. Supply $`[V(U,z)\ge T]`$ to every use of this NOT. As long as supplies have complemented the producers, the next producer is $`[Z\gt z]`$. Equal ones force the desired test true, equal zeros force it false. Opposite bits pass the true complement along. Use the reverse fold above on the cut pairs, now starting with the test at the tentative full tag including the cut output. This is the [grid comparison](../l3-spread/grid.md#monotone-queries-from-one-pass) with the scalar as the traversed argument. The terminal uses two thresholds, one for each output value, combined by OR of the zero-bit test with the AND of the output and the one-bit test. Arbitrary later answers after the first forcing pair are harmless.

For every fixed $z,T$ the test on $U$ is a single threshold by (3). Expand tentative prefix indicators from the root using the producer and supply as the two rails. At most $2(N-1)$ ANDs and $4k$ fold gates are needed per pass. For each target position OR the products of active flag, tentative prefix and the corresponding threshold. This takes at most three gates per proper prefix with OR aggregation, and five per full prefix including the output rule. There are $N-1$ proper and $N$ full prefixes, giving at most $8N$ gates per target position. There is just one live target per pass. Make one pass per depth and one at the leaves with the same targets as in (2). The $2Q-1$ positions, child products and actual NOTs now give (6), since only the $b$ affected gates need additional copies. This is an implementation from raw ports and constants. It does not return all threshold wires as outputs.

**Slack tests.** Suppose $`k\le\lceil\log_2 P\rceil`$ and $`u\le(1-\delta)P^8`$ for fixed positive $`\delta`$.

* For simultaneous production, (2) and (5) fit eventually if $`Nb=o(P^8)`$. This includes $`u=O(P^7)`$ and $`N=o(P)`$.
* Selected comparisons (6) fit eventually if $`b=o(P^8/\log_2 P)`$. This includes $`u=O(P^{8-\epsilon})`$ for fixed $`\epsilon\gt0`$.
* From $`u+k\le P^8`$ alone, the respective guarantees are $`O(P^9)`$ and $`O(P^8\log_2 P)`$. Neither guarantees the original cap. If $`k=K_8(P)`$ and either literal price fits, then $`\lceil\log_2 F(Z)\rceil=k`$ by optimality and (4). This is a conditional statement about an optimizer.

## An exact contrast on the original selector

Partition the ranks from zero through $D-2$ into $B$ consecutive windows with starts $`a_0=0,a_1,\ldots,a_{B-1}`$. Use lengths at least seven except possibly the last. Let $q$ be the zero-based window index, assigning ranks $D-1,D$ to the last. Use the affine feasibility decision $C_7$ including rejection of empty lists. Observe

```math
 A=2q(R)+C_7,\qquad F(A)=B. \qquad (7)
```

The observation has increasing thresholds. The even ones use the window starts. For the odd one in each window, OR the threshold just beyond the window with the conjunction of the start threshold and its monotone fixed-window decision. For the last window use $`[R\ge D-1]`$ as the upper test. The argument for (1) shows that even a gap input there is feasible and nonempty. A final window shorter than seven can use the seven-rank test restricted to it. The parity bound gives $`F(A)\le B`$. For the reverse, at every start there is a negative and a positive of that rank by the [conflicting-edge and coherent pins](rows.md#pairing-the-two-signs). Their side values are $2j,2j+1$ respectively at start $`a_j`$. Read the negative then the positive at each start. The old selector $p$ strictly increases between starts since they are at least seven apart. Stop at the last negative. This charges $B-1$ falls including when the last window is short.

For all windows of width eight up to the last truncation, $`B=\lceil(D-1)/8\rceil`$, versus $`F_0=\lceil(D-1)/7\rceil`$. Use a binary flag selection of $q$ and the [reviewed width-eight computation](../l3-window/proof.md#price-including-selection) to obtain this tag as a NOT-input word and answer. Stop the flag starts at the last real window and use constant zero for padded splits. For $`R\ge D-1`$ override the answer by that threshold. This source costs $`O(P^7)`$ and uses $`\lceil\log_2 B\rceil`$ NOTs. Thus (6) is $`O(P^7\log_2 P)=o(P^8)`$. The separate simultaneous threshold bound here is only $`O(P^8)`$.

**Even with all thresholds produced simultaneously** a constant fractional gain fits. Fix $`C_8\ge1`$ large enough that one clipped width-eight comparison costs at most $`C_8P^7`$ eventually, uniformly in its start. Take

```math
 m=\min\left(\left\lfloor\frac{P}{4C_8}\right\rfloor,
              \left\lfloor\frac{D-1}{8}\right\rfloor\right),
 \qquad B=m+\left\lceil\frac{D-1-8m}{7}\right\rceil .
```

Use $m$ initial widths of eight followed by sevens and any final remainder. The wide comparisons consume at most $`P^8/4`$. The remaining production, all of $W_7$, the $`O(P^2)`$ table work and the final decision cost $`O(P^7)`$ together. Thus (2) fits. Since $`m=\Theta(P)`$, (7) removes $`m/7+O(1)=\Theta(P)`$ levels. This need not change a rounded logarithm. For any fixed width $`w\ge7`$, simultaneous production and (2) give $`F=\lceil(D-1)/w\rceil`$ at $`O_w(P^w)`$ by the same construction with a test of width $w$ on any final remainder. Arbitrarily small fixed ratios are possible when the degree may change.

## First failed premise

Small output range does not imply small one-way row counts. Take the OR of products of a distinguished port $t$ and its partner's corresponding one-bit tuple port, across both sets of pairs. Here $m$ denotes the size of each matching from the two-cut test. This one bit costs at most $4m-1$ gates. To distinguish two subsets, enable a single partner port on an index of disagreement and zero all other partner ports. Thus all $2^m$ rows on each indicated cut are distinct. This test refutes the small-message inference. Formula (7) separately shows actual compression.

At the opposite limit $A=x$ has $2^P$ values and gives $F=1$ since no positive is below any negative. Its raw wires are free. A monotone decision by OR of all coherent rows costs at most $`v2^{2v}`$ gates, and under the three lower premises no polynomial monotone decision suffices. Even polynomial **output** range without cheap production could hide the whole answer in a single monotone bit, by that same OR. These examples explain both restrictions in the equivalence.
