# What failures of the comparison must cost

**PREFIX · circuit · candidate.** Suppose a separator at $`P^8`$ has $`K=2^k=o(P)`$ actual NOT-input words available. On a single linear-size hard piece, at almost every position of a linear pin sequence, the columns failing [comparison (2)](comparison.md#a-local-comparison) for almost all their repairs still require **exponentially many monotone gates** against the positives. This conclusion is conditional on the three Lift2 premises and the supposed saving. It does not assume that such separators exist.

Conversely, at logarithmic piece size one sufficient input to (3) is an inexpensive monotone test for the failures. Tests can vary with the position and with **every setting of the other repairs**. They need no joint implementation. This gives a criterion in terms of the separation cost of a specified subset of negatives, without assuming that a sequence of transcript values has already been found.

## Hard columns with many different repairs

Use the fixed [model and resources](comparison.md#fixed-model-and-resources) at `1d70969bf7302a25727958663195553d42afd944` throughout. In particular the graph, order, singleton charge, all required answers, physical accounting, nonuniformity and cap are unchanged. No randomness or new gates enter the separator. Let $T$ denote the number of owners in one packed piece, with $`C\ell\le T\le c_0 P`$ for sufficiently large fixed $C$ and small fixed $`c_0\gt0`$. The [packing and boundary calculation](../l3-prefix/switch.md#direct-installation) at `86776e03576e6c0ac760925189493f018671a5f0` applies over this range by choosing $`c_0`$ below the asymptotic skeleton fraction. Take it small enough also to leave $`N=\Theta(P)`$ unused exterior pins. With the boundary constant $`\lambda`$ there put

```math
 \gamma=\lambda/(8\cdot768),\qquad H=2^{\gamma T},\qquad
 L=\lfloor\min(1,\gamma/16)T\rfloor .
```

Enlarge $C$ so that $`H\ge P^{12}`$. The raw piece needs more than $`H^4`$ monotone binary gates against its singleton-marked columns. Indeed $`768\lceil\log_2(4H^4+2)\rceil\lt\lambda T`$ eventually. This uses the same induced packing, fixed-alphabet Index lifting and rational Tseitin degree premises as the logarithmic application. One fixed mark per piece suffices.

For a full negative column $y$, consider the component of the mark using only internal edges of slope one. There is a monotone test of size at most $H$ accepting all local positives and rejecting every column with this component smaller than $L$. For each connected set of fewer than $L$ vertices in the piece, require the existence of coherent tuple choices just on that set. Test by OR over assignments to the incident edges of AND of the corresponding port bits. There are at most $`|U|4^{2h}`$ connected sets of size $h$ on the vertex set $U$ of the piece, using traversals of spanning trees on a graph of maximum degree four. Each has at most $`2^{4h}`$ assignments. This costs $`O(|U|L^2 2^{8L})\le H`$ eventually since $`|U|=O(T)`$. The small marked component itself fails the test by parity summation. This auxiliary charge is for a contradiction to **piece hardness**.

For every remaining column (component size at least $L$), fix $L$ different vertices there. For each vertex choose a simple slope-one path from the mark to it. Set the addresses on the path to one and the rest to zero. Exactly the chosen vertex violates its equation, including the empty path case. Adding its missing tuple gives a positive $`u_{y,a}`$ supported by that coherent row, for $`1\le a\le L`$. The repair ports are distinct. These lists can be fixed independently of the separator, by labels.

## A necessary exponential cost on one piece

Fix an order of $N$ exterior pins and take $`n=\lfloor N/d\rfloor`$ steps of $d$ pins apiece. All other exterior data are fixed compatible positive settings. Use $`Y_r(y)`$ and $`X_r(y,a)`$ for the physical words after $rd$ pins with this column and its indicated repair respectively. At position $r$ let $`B_r(\eta)`$ consist of the remaining columns for which **fewer** than $`\eta L`$ repairs give

```math
 p(Y_{r-1}(y))\gt p(X_r(y,a)),\qquad 0\lt\eta\le1. \qquad (7)
```

A test for $`B_r(\eta)`$ must accept **all local positives** and reject this subset of local columns on the raw piece ports. It can do anything else subject to monotonicity. Then

```math
 \#\{r:\ B_r(\eta)\text{ has a test of size at most }H\}
 \ \le\ \frac{K-1}{\eta}. \qquad (8)
```

For each fixed $y,a$ the repaired values form a nonincreasing sequence. Each win in (7) forces a strict drop since $`Y_{r-1}(y)\le X_{r-1}(y,a)`$. Hence at most $K-1$ wins. Summing over $a$, at most $`(K-1)/\eta`$ positions can lie outside $`B_r(\eta)`$ for this column. If more positions admitted cheap tests, AND **all those tests**, together with the small-component test. Every column is rejected and every positive accepted. Even paying separately at all positions costs at most $`(P+1)(H+1)\lt H^4`$. This proves (8).

For $`d=o(P/K)`$ one has $`K/n=o(1)`$. Use $`\eta=\sqrt{K/n}`$. At least a $`1-\sqrt{K/n}`$ fraction of positions require more than $H$ gates even for negatives losing on a fraction greater than $`1-\eta`$ of the fixed repairs. At $`T=\lfloor c_0P\rfloor`$ the price is $`2^{\Omega(P)}`$. The expensive subset can depend on the position, circuit, order and other exterior settings. No claim of one common hard subset for all positions is needed. This is a **necessary property of low-NOT producers**, without an unproved step about finding an eligible product.

## Turning cheap tests into one selected run

Use $`T=\lceil C\ell\rceil`$, $M$ probe pieces and $M$ reserve hard pieces as in [the comparison proof](comparison.md). Reduce the fixed constant in $M$ if needed. On each probe piece there exists a law on the remaining columns giving rejection probability at most $`\varepsilon=P^{-2}`$ to **every** monotone test of size at most $H$ accepting all local positives. Otherwise on any nonempty residual set of columns some such test rejects a fraction greater than $`\varepsilon`$ under its uniform law. Conjoin successively chosen tests. Starting with at most $`2^P`$ columns leaves none after $`(P+1)P^2`$ choices since $`(1-\varepsilon)^{(P+1)P^2}\le e^{-(P+1)}`$. Include the small-component test. The resulting price is below $`H^4`$, a contradiction. This is one-sided and needs no distribution on positives.

Sample a column from each law independently and a uniform repair on each sampled column, independently conditional on the columns. Fix any pin order. For probe $i$ and position $r$ freeze **all other repaired probes**, keeping the hard factors high. Evaluate (7) varying only the column and repair of $i$ for that pair of pin settings. Use the resulting $`B_{i,r}(\eta)`$. Suppose that for a fraction $`\rho`$ of the $nM$ cells a monotone test of size $H$ for this bad subset exists **for every exterior choice of those other repaired probes**. Neither the test nor the subset needs to be the same for two exterior choices. Conditional on those choices, the local column still has its original law. With probability at least $`1-\varepsilon`$ it lies outside the bad subset, giving conditional win probability at least $`\eta`$ over the repair. Therefore some fixed set of repaired probes gives

```math
 \delta\ge\rho(1-\varepsilon)\eta,\qquad
 \frac{\alpha(m+1)}{W}\ge\rho(1-\varepsilon)\eta\lfloor N/d\rfloor. \qquad (9)
```

Use (3) with its specified $j$, one product and the displayed tie choice for the second inequality when the bound is positive. Alternatively $`\rho`$ may be the mean fraction of easy cells over the other repaired probes under these laws. The conditioning argument is identical. Only this latter version requires knowledge of the laws to state the condition. The first is a finite, possibly expensive test of the producer. It suffices to exhibit the indicated monotone circuits. Even separate tests at the original $`P^8`$ cap would fit.

**Boundary.** At constant $d$ and constant positive $`\rho,\eta`$, (9) would exclude $`K=o(P)`$. More generally $`\rho\eta/d=\Omega(\ell^{-\beta})`$ buys the exponent $`\beta`$ in (3). The first missing assertion is that these specific losing columns become easier for monotone circuits. The actual test (7) uses the separator on two different words. Neither its negation nor a decision about many repairs supplies the requisite monotone separator. In particular (8) quantifies exactly why treating a comparison failure as an easily detected local defect would be substantive.
