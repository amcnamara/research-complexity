# How far does the restriction need to shrink?

Consider the [fixed-pool experiment](pool.md#embedding) with $V$ ambient vertices, a specified pool of $`B=\lfloor V/4\rfloor`$ and a uniform set of $v$ live vertices in the pool. Let $`N=\binom V2`$, $`n=\binom v2`$. The support method aims for mean residual support $`M=O(n/N)`$, so the mean slope $`M/n`$ is $`O(1/N)`$.

**For fixed depth, a shrinkage factor $`\exp(C\sqrt{\ln V})`$ suffices. For this particular experiment the order of the logarithm of that factor is necessary in the worst case.** The lower bound concerns uniform control of residual support for shallow guards. It is not a lower bound on the width available from a law by any method. A separate result below covers all independent constant and wire projections, with a weaker scale.

## A near-linear schedule

Fix a shallow depth bound $h$ and mean shallow size bound $`V^A`$ as in [the conversion](pool.md#statement). Use

```math
C=64(A+16),\quad
V=\left\lceil v\exp(6Ch\sqrt{\ln v})\right\rceil,\quad
s=\lceil\sqrt{\ln V}\rceil,\quad
B_i=\lfloor B\exp(-iCs)\rfloor,\quad U=B_h .
```

Here $`V=v^{1+o(1)}`$ and $`\ln(V/v)=(6+o(1))Chs`$. In particular $`v\lt U`$ eventually. All size, conditioning and pivotal arguments in [the pool proof](pool.md) still apply, since $`v=o(V)`$ and $V$ is polynomial in $v$. We replace the worst-case intermediate support bound by a moment estimate.

**Tail version of switching.** For terms of vertex width at most $s$ run the [same path encoding](switching.md#a-finite-estimate), stopping at $t$ queried vertices with $`2\le t\le s`$. For $r$ endpoints in the stopped path we have $`t\le r\le t+s`$. There are at most $`\binom r2\le rs`$ queries and blocks. The unary block count, lists of endpoint positions and path bits together cost at most $`4rs+1`$ bits, using $`1+\lceil\log_2s\rceil\le s`$. There are at most $`2^{5rs}`$ codes. The forced query assignments cost a factor at most $`8^{rs}`$ in probability. Thus for the canonical tree at stage $i$, given eligible child trees, the chance of vertex depth at least $t$ is at most

```math
\sum_{r=t}^{t+s}\left(2^{8s}\frac{2B_i}{B_{i-1}}\right)^r
\le \exp(-Cst/2) . \qquad (15)
```

Indeed the base is at most $`4\exp((8\ln 2-C)s)`$ and the geometric sum fits the stated bound eventually.

At threshold $t=s$, a union bound over gates up to size $`V^{A+6}`$ and the mean-size tail gives failure at most $`2V^{-6}`$. Work on the event of success. If necessary, extend the output to level $h$ by identity gates, increasing the number of gates by at most $h$ without changing the asymptotic bound. Equivalently these identities can be used only for the decision-tree analysis. For the last tree of vertex depth $Y$, its support $K$ satisfies $`K\le2^{\binom Y2}`$. Conditional on any eligible history before this last stage, (15) implies

```math
\mathbb E[K^2\, [Y\lt s]\mid\text{history}]
\le 1+\sum_{t=2}^{s-1}2^{t(t-1)}\exp(-Cst/2)\le2 .
```

A depth-one path on edge queries cannot involve just one vertex. The estimate uses the unconditional contribution on the successful part of the last stage, with no division by a conditional success probability.

After the final uniform $v$-subset, with $X$ residual relevant edges, the ordered-pair estimate now gives

```math
\mathbb E[X\, [X\ge2]]\le 2nV^{-6}+2(v/U)^3=o(n/N).
```

In fact $`(v/U)^3/(v/V)^2=(v/V)(V/U)^3=\exp((-3+o(1))Chs)`$. The singleton estimate (9) and the factor of two for conditioning therefore still give $`M\le512n/N`$.

**Cost of the conversion.** This refinement only needs the first moment. To realize the corrected score for any $X$, keep the two positive cuts giving $y+g$. If $u$ is the weight on the $X$ relevant positions, add $`1+u-g`$. Its cut at $j+1$, $`0\le j\le X`$, is the OR of $`[u\ge j+1]`$ with $`[u\ge j]\land D_j`$. Here $`D_j`$ computes the complement of the guard on $u=j$. Obtain it by fixing irrelevant inputs in a separate positive guard copy, dualizing and replacing each input complement by the threshold at $j$ on the other relevant positions. The frozen continuations retain their original positive wires. This costs at most $`O(n(S+n)+n^3)`$ in mean for mean original binary size $S$ by sharing prefix tables, with score range at most $n+2$. Thus the mean is $`1+\Pr(y=1\mid x)+M|x|/n`$. For (7) in [the conversion](pool.md#statement) its separation is at least $`\gamma/2`$. Use $`J=\lceil1024(n+1)(n+2)^2/\gamma^2\rceil`$ independent scores, the same simultaneous Hoeffding and Markov argument, and an integer threshold on at most $`J(n+3)`$ positive bits. The total cost is $`O(J(n(S+n)+n^3)+J^2(n+3)^2)`$. This remains one polynomial at $`\gamma\ge 1/N`$.

## A matching obstruction for the fixed pool

Suppose $`v=o(V)`$ and $`v/V\ge\exp(-\sqrt{\ln V}/8)`$. The guard designer knows the designated pool, but does not see the live subset, the exterior bits or the density. In the pool take $`m=\lfloor B/r\rfloor`$ disjoint vertex blocks of size $`r=\lceil2\sqrt{\ln V}\rceil`$. OR the $m$ conjunctions of all edges within the respective blocks. This positive depth-two guard costs $`m\binom r2-1`$ binary gates.

The mean number of fully live blocks is

```math
\mu=m\frac{(v)_r}{(B)_r}\ge m(v/(2B))^r\ge V^{3/4-o(1)} .
```

Here $`(v)_r`$ denotes a falling factorial. Two different blocks have nonpositive covariance of their all-live indicators, since after one is included the next inclusion probability is at most the original one. The variance is at most $`\mu`$. With probability tending to one there are at least $`\mu/2`$ fully live blocks. For any fixed live set a block with no live edge is forced true with probability at most $`4^{-\binom r2}`$ and no other block can be forced true. Hence with probability at least $`1-m4^{-\binom r2}=1-o(1)`$ there is no forced term. The intersection still has probability tending to one after the HC conditioning. Every fully live block then contributes all its edges to support, by disjointness. In particular $`M\ge V^{2/3}`$ eventually.

This rules out the desired uniform mean bound at the smaller logarithmic shrinkage scale even after averaging the exterior density throughout $`[1/8,1/4]`$. It relies on the fixed pool. Randomizing which vertices form the pool against these particular conjunctions is outside this lower bound.

## An obstruction independent of placement

The following lower bound uses one law of depth-two **guards** at each $V$. It works for any projection substituting constants or positive input wires into the $N$ original positions, allowing arbitrary multiplicities. The projection may be random provided it is independent of the sampled guard. It need not preserve HC. Suppose each projection uses at least $`\delta N`$ distinct input variables, $`1/\ln V\le\delta\le1`$. For absolute constants $`c_0,c_1\gt0`$, the expected number of relevant variables left is at least

```math
c_0\delta\exp(c_1\delta\ln V). \qquad (16)
```

In particular no uniform $`O(n/N)`$ mean-support bound holds when $`\delta=n/N`$ and $`\delta\ln V\to\infty`$. At constant ratio the obstruction is polynomial. Unlike the preceding example, the law is independent of the designated pool, the density, the projection and even $`\delta`$.

**Guard law.** Put $`m=\lfloor\sqrt V\rfloor`$ and $`R=\lceil\log_2(4m)\rceil`$. Choose $r$ uniformly in $`1,\ldots,R`$. Take $m$ tribes of width $r$ on a uniform matching of $mr$ edges. Use either this OR of ANDs or its monotone dual AND of ORs, with equal probability. There are enough matching positions eventually and binary cost is at most $`mR-1`$.

**Fix the projection first.** Further fix to zero all variables occurring more than $`2/\delta`$ times. This discards at most $`\delta N/2`$ distinct variables, and can only decrease support. Let $f$ be the remaining fraction of positions occupied by variables, so $`f\ge\delta/2`$. Select for the lower bound the orientation whose fraction $a$ of fixed favourable positions is smaller. In the OR-of-ANDs view favourable means one. In the dual view exchange zero and one everywhere, also complementing the data and the output in this analysis, which preserves semantic support. Consequently $`a\le(1-f)/2`$. Set

```math
q=a+f/2,\qquad u=\ln(1/q),\qquad
r=\left\lceil\ln(4m)/u\right\rceil .
```

Then $`\delta/4\le q\le1/2`$, this width is available, and $`mq^r\le1/4\lt mq^{r-1}`$. The selected orientation and width have mass $`1/(2R)`$ in the pre-existing law.

**Charged positions.** Temporarily distinguish all variable occurrences. Mark a slot if it is a variable and every other slot of its block is a variable or favourable. Its probability is $`(1+o(1))f(a+f)^{r-1}`$ by sequential exposure. Indeed, deleting $`O(R)`$ vertices deletes at most $`O(RV)`$ edges from a class of size at least $`\delta N/2`$, and $`R^2/(\delta V)=o(1)`$. This estimate is uniform over placements. Conditional on the entire marked block, any specified other block consists solely of favourable constants with probability at most $`(1+o(1))a^r`$. For this upper bound just keep the original numerator and decrease the available edge denominator at each step. It holds also at $a=0$. A union bound and $`ma^r\le1/4`$ show that at least half the marked-slot expectation survives discarding every sample with a forced term.

The probability of a repeated variable among all $mr$ slots is $`O((mR)^2/(\delta N))`$. Indeed any two matching slots are uniform disjoint edges, and the first variable has at most $`2/\delta`$ occurrences among $`\Theta(N)`$ possible second edges. Discard these samples entirely. The loss in the expected count is at most

```math
O\big((mR)^3/(\delta N)\big)=o(\delta)
```

uniformly for the stated $`\delta`$. In every remaining sample each surviving marked slot is relevant, since it belongs to a nonempty residual term disjoint from all the others and no term is forced. Thus averaging over the law gives a lower bound of

```math
\frac{mr}{4R} f(a+f)^{r-1}(1-o(1))-o(\delta).
```

**Uniformity in the retained fraction.** We have $`r/R=\Omega(1/u)`$ and $`r-1\ge(\ln V)/(3u)`$ eventually since $`\ln 2\le u\le\ln(4\ln V)`$. Use $`\ln((a+f)/q)=\ln(1+f/(2q))\ge f/(4q)`$ to lower bound the last display by

```math
\Omega\!\left(\frac{\delta}{u}\exp\!\left(\frac{\delta\ln V}{24}\frac{e^u}{u}\right)\right)-o(\delta).
```

Split the exponential factor into equal halves. The first half dominates $`\exp(\delta\ln V/48)`$ as $`e^u/u\ge1`$. The second half divided by $u$ is bounded below by a positive constant because $`\delta\ln V\ge1`$ and $`\exp(e^u/(48u))/u`$ tends to infinity at infinity and is positive continuous for $`u\ge\ln2`$. This proves (16), including random independent projections by conditioning on their value.

**Boundary.** The second lower bound covers positive wire projections, including arbitrary vertex relabellings. It does not cover preprocessing by general monotone functions. Neither obstruction assumes an advantage law can be realized with the displayed guard distribution. Both concern a uniform support estimate for the conversion. The two scales leave a gap for projections with unrestricted placement.

## Checks

[Scale.lean](Scale.lean) checks the thinning algebra, score identity, relevance of a marked input in disjoint nonempty residual terms and subtraction of discarded mass. Printed axioms are within propext, Classical.choice and Quot.sound under the [pinned setup](tribes.md#checks). [scale.py](scale.py) imports [switching.py](switching.py) and replays 2,281 stopped paths with variable thresholds, 8,764 live subsets for the block moments and 8,192 projected formulas against direct support. Another 40,400 floating-point width and density calculations are diagnostics. The tail argument, asymptotic schedules and universal projection estimates are hand proofs.
