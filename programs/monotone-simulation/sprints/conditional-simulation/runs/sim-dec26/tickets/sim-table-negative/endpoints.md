# Two weights suffice even with unrestricted requests elsewhere

Use [one short proof per low yes](slots.md) and the [fixed edge set of (6)](eligible.md). The following strengthens the sufficient hypothesis on signed rejection. It also localizes the [matching obstruction](lower.md) to **any one specified gap** in a range.

Let $`M=|E|\ge N^\alpha`$ for a fixed $`\alpha\gt0`$, with arbitrary incidence. Assume (6) on every true weight-$w$ graph with $w$ central. Assume genuine rejection of every false graph at the single weight $`w+g`$, where for fixed $`\delta\in(0,1]`$ and one constant in the order bound,

```math
g\to\infty,\qquad g\le M/1024,\qquad g=O(M^\delta\log N).
\qquad (18)
```

Then polynomial signed size at every sufficiently large order implies positive continuations on growing intervals at one polynomial degree. No correctness of the signed circuit on the intervening weights is required. Neither a short proof nor (18) follows here just from ordinary size.

## Retain both kinds of edges

Let $r$ be the number of old inputs and $L$ the [certificate cost](placement.md#a-separate-pair-of-parts-for-each-input). Suppose $`V\ge\max(2048r,256L)`$, $`r\ge1`$, $`M\ge 2^{28}r^2`$. For each shift $`0\le a\le r`$ there is a template with all $`U_i`$ and $P$ inside $E$, satisfying

```math
B\ge M/(2^{28}r^2),\qquad F\ge M/256. \qquad (19)
```

Reserve $`\lfloor V/4\rfloor`$ uniformly chosen vertices $D_0$ for spares, leaving vertices $A$. For any distinct ordered pair of edges of $E$, the first lies in $A$ with probability at least half. Conditional on this, the second crosses with probability at least $`1/8`$. For incident edges the remaining endpoint lies in $`D_0`$ with probability at least $`1/5`$. For disjoint edges even one orientation has probability at least $`(1/5)(2/3)`$. Thus the expected product of the internal and crossing counts is at least $`M(M-1)/16`$. Fix a split attaining that much. Each count is at least $`M/32`$ since neither exceeds $M$.

Apply [the star or group packing (8)](eligible.md#packing-hidden-positions-in-an-arbitrary-set) within $A$ to its internal edges. This gives the stated $B$, allowing a factor two for the floor, with room for all certificate parts in $A$. Now choose the new singleton vertices, including the two excluded ones, uniformly without replacement from the remaining vertices of $A$. The $`K+e\le13V/25`$ nonspare vertices fit. Each crossing edge going to an existing part is available for spare use. For any other crossing edge, its endpoint in $A$ has probability at least $`(K-p-2)/V\ge1/3`$ to become a nonexcluded singleton, using the notation of (4). Fix the singletons so at least $`M/96`$ crossing edges are available.

Keep $`F=\lfloor M/128\rfloor`$ of these links as $P$ at zero. They may go to different vertices of the same part. A spare still misses two parts, and all spares are independent, so the entire pool is safe. Of the representative links counted in (4), at most $F$ have been reserved. Since $`F\le N/128`$, the margin $`N/64`$ there suffices to set the base weight to $`w-a`$ without touching $P$. This proves (19), even for a highly concentrated set $E$.

## Common size with one upper no test

Allow $`a+g`$ to exceed $r$. If $`a+g\le F/2`$ and $`t\le F/4`$, the positive size for accepting all true inputs at weight $a$ and rejecting every false input of weight at most $`a+g`$ is bounded by

```math
(s+1)
\left\lceil 2(r+1)\exp\left(4(a+g)t/F\right)\right\rceil
\sum_{j=0}^{h}\binom rj,\qquad
h=\min\{r,\lfloor 2t/B\rfloor\}. \qquad (20)
```

Apply the [two-rail table](slots.md#one-wired-copy) with a reserve of $`a+g`$ edges selected uniformly in $P$. The same completion to the one upper weight is valid on every no input in range, even below $a$ and after deleting arbitrary present bits of the mask. On a low yes the selected proof need only meet the count inside $E$. Conditional on the revealed positions, at least half the draws of the hidden positions have a paid mask. Independently the reserve misses that proof's requests with probability at least

```math
(1-2t/F)^{a+g}\ge\exp(-4(a+g)t/F).
```

Use $`\ln(1-z)\ge-2z`$ on $`[0,1/2]`$. Thus the number of draws displayed in (20) leaves failure at most $`\exp(-r-1)`$ per low input. Union bound and pay for the whole list. Only existence of one successful list is needed.

For (18), take $`V=\lceil r^b\rceil`$ with $`b\ge2/(\alpha\delta)`$ fixed and large enough also for $L$. Then $`M^\delta/r^2\to\infty`$, $`h=0`$ eventually, $`r+g\le F/2`$ and $`(r+g)t/F=O(1+\log N)`$. Equation (20) is polynomial at one degree.

For **any** increasing target with the certificate bound, partition its positive weights into $`m=\lceil r/(g+1)\rceil`$ consecutive blocks of at most $`g+1`$ weights. For each weight $a$ in a block build (20) and OR these circuits for that block. On a true input use its own weight. Every false input in the block has weight at most $`a+g`$ for **every** term. This covers targets whose minterms have different sizes. The total before selection is at most $r$ times the maximum bound (20) plus $r$ gates. Add [the selector charge (5)](placement.md#one-degree-for-a-growing-band) with $m$ blocks, using $`\lceil\log_2 m\rceil`$ NOTs. A nonzero value at the all-zero word makes an increasing target constant. This proves the statement for HC, and also for a target such as K3 with its own polynomial ordinary size hypothesis by the [record construction](placement.md). For a genuine signed interval of width $D$ one can simply take $`g=\min(D-1,\lfloor M^\delta/1024\rfloor)`$. The direct interval argument (7) does not require this shortening.

## What a single distant no weight forces

Use the same sparse matching input as in [(9)](lower.md#external-input-and-hard-distribution). For each fixed size exponent $C$ take $`u_0=\lceil c\log_2 N\rceil`$ with $`c\gt4(C+1)/\lambda`$. For **any** integer $`2u_0\le g\le M/1024`$, rejection at $`w+g`$ and acceptance at the low yes inputs force at some such input at least

```math
\Omega_C\left(\frac{M}{\max\{\log N,\sqrt g\}}\right) \qquad (21)
```

distinct negative requests in $E$ on every proof. For the proof choose the matching side $`u=\max(u_0,\lceil\sqrt g/4096\rceil)`$, with $`u\lt r\le3u`$ actual host edges and $`a=u`$. Then $`2u\le g`$ eventually. The order bounds of (19) hold for large $N$ because $`u_0=o(\sqrt M)`$ and the square-root term gives $`2^{28}r^2\le576g\le M`$ when it dominates. Also $`a+g\le3g/2\le F/2`$ and $`g\le2^{24}u^2`$.

If $`t\le\beta M/u`$ were sufficient at every low true input, the circuit in (20) would compute the full matching predicate. Indeed $`a+g\ge r`$ and every true matching input contains a minterm of size $a$. For sufficiently small fixed $`\beta\gt0`$, we have

```math
2t/B\le6\cdot2^{28}\beta r\le\eta r,\qquad
4(a+g)t/F\le1024\beta(1+2^{24})u\le(\lambda\ln 2)u/16.
```

Here $`3H_2(\eta)\le\lambda/8`$ as in (10). Thus the masks cost at most $`2^{\lambda u/8}`$, the number of draws at most $`O(r)2^{\lambda u/16}`$ and the source at most $`2^{\lambda u/4}`$. This contradicts the $`2^{\lambda u}`$ lower bound and proves (21). In particular one does not need simultaneous signed rejection across the whole gap for this obstruction.

For fixed $`\delta`$, (21) excludes a bound $`M^{1-\delta}`$ at logarithmic through sufficiently small constant times $`M^{2\delta}`$ gaps, intersected with the stated range and with the lower logarithmic coefficient above. The short proof hypothesis at a **smaller** diverging gap is still open. A full signed source, or an answer correct on an interval long enough for (10), is already subject to the stronger long-interval bound there.
