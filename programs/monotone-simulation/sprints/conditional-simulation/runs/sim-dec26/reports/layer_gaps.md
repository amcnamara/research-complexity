# From average separation within layers to exact positive bands

**Supervisor candidate for [family, native and obstruction](../../../../../OBLIGATIONS.md).** The new test lets the reference acceptance probability vary arbitrarily with the weight. It also permits losses on some whole layers. The same input-independent law must separate the hardest yes and no words in aggregate. All length changes below are fixed powers. No law meeting a growing test is derived from ordinary size.

## Statement

Work at main `eff4642cd3135ffcc93608d6da6d17314e1dc6a3` with the [two fixed benchmarks](../../../../../../negation-bounds.md), K3 at $`\varepsilon=1`$ or native labelled HALF-CLIQUE (HC) at ceiling half threshold. Write $`N`$ for the full length on the chosen benchmark, including ignored positions. For native HC use only triangular lengths. Put $`L=\log_2 N`$. Fix any integer cap schedule $`1\le q=q(N)=O(L)`$. Use [LIMIT's factor](../tickets/sim-limit-crossover/result.md)

```math
a=\min(q,\lfloor\log_2 L\rfloor),\qquad C=2^a-1+L\sqrt{q-a}.
```

Use one finite input-independent law per length, consisting of nonuniform single-output DAGs with polynomial mean size. Charge binary AND and OR and unary NOT once per gate, including input negations. Constants, wires and fan-out are free. Each draw has at most $`q`$ NOTs. In a fixed topological order for that draw, after any earlier NOT outputs are fixed, each next NOT input has a positive depth-at-most-two description with unbounded fan-in. Require polynomial mean total description size over all prefixes, even unreachable ones. The final positive continuation has unrestricted depth.

For acceptance probability $`p(x)`$ define on the middle third

```math
Y_w=\min_{|x|=w,\,F(x)=1}p(x),\qquad
Z_w=\max_{|x|=w,\,F(x)=0}p(x),\qquad
G=\max_{J}\sum_{w\in J}(Y_w-Z_w). \qquad (1)
```

Here $`J`$ ranges over **intervals** of whole weights in $`[\lceil N/3\rceil,\lfloor2N/3\rfloor]`$, including the empty interval. Both labels occur on each layer at large lengths. HC admits a planted threshold clique with arbitrary extra edges, and a complete balanced four-partite graph with edges deleted as needed. For K3 pin opposite branches and use ignored bits.

Fix $`\alpha\ge0`$. The following are equivalent as eventual existence statements, allowing a change of polynomial degree.

1. On either one of the two benchmarks there are such laws with $`G=\Omega(C L^\alpha)`$.
2. On **both** benchmarks, for some fixed $`c\gt0`$ every band of $`\max(1,\lfloor c L^\alpha\rfloor)`$ consecutive weights admits one exact polynomial-size positive circuit. It may depend on the start. There is no obligation outside the band.
3. On both benchmarks there are such laws giving each individual middle-third word success at least $`(1+\gamma_N)/2`$ with $`N\gamma_N=\Omega(C L^\alpha)`$.

Use one polynomial bound across all sufficiently large lengths and starts in each conclusion. The cap schedules on the two benchmarks can be chosen separately. The equivalence also holds when replacing the two normalized lower bounds by divergence of $`G/C`$ and $`N\gamma_N/C`$ respectively, and replacing the width by the existence of a common guaranteed width tending to infinity.

Statement 3 implies 1 by taking the whole middle third. The reverse direction allows redesign. Even mixing a successful law with a constant zero output of probability three quarters preserves the order in 1 while making every yes probability at most one quarter. This control uses the successful law as an extra premise.

## From the interval sum to a fixed circuit

The [scattered-weight note](2026-12-26-132218-alignment.md#matching-lengths-and-placements) supplies the outer placement. The [profile test](layer_profile.md) summed **capped advantages over a half**. We now use a consecutive interval, moving the two label averages separately. We also use the smaller factor $`C`$, including through the crossover.

At desired native order $`s`$ take $`v=128s`$ and $`V=v^{1/\beta}`$. Choose the reciprocal integer $`1/\beta`$ as in [the anchored comparison](../tickets/sim-limit-raw/anchor.md#parameters-and-comparison) after fixing the cost bounds. Use K3 length $`8V^2`$ or HC order $`128V`$, respectively. Inside the ambient object expose HC of order $`V`$, with $`B`$ fixed ones and $`F_0`$ optional bits outside it. Put $`Q=\binom V2`$. As in the outer placement,

```math
B+Q\lt N/3,\qquad B+F_0\gt 2N/3,\qquad F_0+1\le N
```

with linear margins on the first two. For K3 the optional bits are ignored. For an HC embedding of order $`z`$ in order $`t\ge128z`$, set $`k=\lceil t/2\rceil`$, $`b=\lceil z/2\rceil`$, join a clique of $`k-b`$ to the data and allow each remaining independent vertex edges to $`k-2`$ fixed vertices in the join. No such vertex enters a threshold clique. The fixed count is $`\binom{k-b}2+(k-b)z`$ and the optional count is $`(t-k+b-z)(k-2)`$. Relative to $`\binom t2`$ the fixed count including all data is at most $`(1/2+1/128)^2+o(1)`$ and fixed plus optional is at least $`(1/2-1/128)^2+1/2-1/128-o(1)`$. This also supplies the inner placement below.

Fill a uniform number of optional bits in a fixed order, independently of the draw. On the remaining HC use [LIMIT's marked experiment and transfer](../tickets/sim-limit-crossover/marked.md#transfer-to-exact-positive-bands). It leaves $`m=\binom v2`$ edges on an independent random $`v`$-vertex subset $`S`$ of a pool of $`P=\Theta(N)`$ edges. Write $`X`$ for the auxiliary product completion, $`W`$ for the full ambient weight including optional ones, and $`H`$ for the number of completed edges on $`S`$. Except with superpolynomially small probability the restriction gives HC on $`S`$ for every replacement, and $`m/8\le H\le m/4`$. The estimate uses $`Q=\Theta(N)`$ and $`q=O(\log Q)`$, and constant pins preserve all frozen guard descriptions. Neither the draw nor the optional pins depend on the product bias.

Fix an interval $`J=[l,r]`$ attaining (1) and a desired band of $`d`$ consecutive weights at order $`s`$, with $`d`$ at most polylogarithmic and $`d\le|J|`$. Draw $`U`$ uniformly on the integers from $`\lceil m/4\rceil`$ to $`\lfloor3m/10\rfloor`$. Use the placement only when the embedding conditions hold and

```math
l\le W+U\le r-d+1 .
```

Otherwise use zero throughout. At band index $`i=0,\ldots,d-1`$ require weight $`H+U+i`$ on $`S`$. These weights are all in the middle third of $`m`$ eventually. Embed HC of order $`s`$ there by the inner join above. Since the weights are consecutive, **one fixed count** of inner optional bits works across the band. Use an independent uniform permutation on $`S`$ before evaluating. The final ambient weight is exactly $`W+U+i`$.

**The endpoint charge.** At fixed completion, $`S`$ and $`U`$ the outside optional count visits every integer start from $`l`$ to $`r-d+1`$ once, by the two margins and $`m=o(N)`$. For a yes at index $`i`$ and a no at index $`j`$ the numerator of their expected acceptance difference is bounded below by

```math
\sum_{t=l}^{r-d+1}(Y_{t+i}-Z_{t+j})\ \ge\ G-(d-1). \qquad (2)
```

Exactly $`d-1`$ yes terms were removed, each at most one. Removing no terms only helps, even when the two omitted sets differ. Divide by $`F_0+1`$ and charge embedding failures unconditionally. A common test against one half at each weight is unnecessary.

**The signed correction.** At fixed optional pins let $`f(W)=\Pr_U(l\le W+U\le r-d+1)`$. This lies in $`[0,1]`$, changes by $`O(1/m)`$ per step and is independent of $`S`$ given the completion. The marked proof gives a coefficient $`u`$ of magnitude at most one, with discard and truncation mass $`o(1/N)`$ and

```math
\mathbb E\left|u-\sum_{e\in E(S)} b_e\Delta_e y\right|=o(1/N).
```

Here $`y`$ is the truncated output on the auxiliary completion, $`b_e`$ is the normalized mark probability and $`\Delta_e`$ is the difference between settings one and zero. Use [its bounded-response estimate (7)–(9)](../tickets/sim-limit-crossover/marked.md#use-the-moments-before-selecting-a-prefix) on $`y f(W)`$. Pulling the factor outside the derivative costs at most $`O((2^a+L(q-a))/m)=o(1)`$ in the full pool sum. The inclusion probability is $`m/P`$. Hence

```math
|\mathbb E[u f(W)]|/m=O(C/N)+o(1/N).
```

This is before conditioning on good embeddings. Restoring their indicator costs at most their failure probability. The independent permutation makes the distinguished edge have mean $`(H+U+i)/m`$. In the difference the common $`H+U`$ cancels exactly. The corrected positive draws therefore have separation at least

```math
\frac{G-(d-1)}{F_0+1}-O((d-1)C/N)-o(1/N). \qquad (3)
```

Choose $`d=\max(1,\lfloor c(\log_2\binom s2)^\alpha\rfloor)`$ with $`c`$ small enough, using $`C\ge1`$. In the divergent case take one plus the integer part of a sufficiently small multiple of $`G/C`$ capped at $`\lfloor L\rfloor`$. These choices fit $`J`$ since $`G\le |J|`$. At separation $`\Omega(1/N)`$, fix $`O((\binom s2+1)N^2)`$ draws by Hoeffding and a union bound on the entire data cube. Use a positive count threshold between the empirical classes or a constant for one label. Truncation and the quadratic count table cost one polynomial in $`\binom s2`$. Discard and selection were independent of the data input.

## Returning to both families

The preceding step gives native positive bands at every large order. These imply ordinary polynomial HC size by the [interval selector](../../../../../STRATEGY.md#unequal-intervals). [ROOT's seed restriction and assembly](../tickets/sim-root-restrictions/restrictions.md) then give ordinary polynomial K3 size. This use of the seed restriction is separate from the earlier verdict on the NOT budget. Use [LIMIT's one-edge padding](../tickets/sim-limit-padding/layers.md#keeping-one-edge-per-bit) for K3 as an increasing bit of length $`n`$ and ordinary size $`s_0`$. Choose native order $`t=640(n+s_0+1)`$, using an integer polynomial upper bound for $`s_0`$. Its central band transfers to any desired K3 start by fixing the unused edges. Each data position occurs once, including ignored positions. The logarithms are comparable and the power is fixed. Truncate widths to at most $`\lfloor\log_2 n\rfloor`$ in the divergent case. This proves 2 without assuming an additional ordinary source in 1.

For 2 to 3 use [LIMIT's bucket comparison](../tickets/sim-limit-crossover/clips.md#a-single-construction-on-both-sides-of-the-crossover) at the original lengths. It samples among all $`N`$ input positions with replacement. Its distribution at a fixed word depends only on weight, and the target enters only via a positive band answer, clipped by positive thresholds. Thus it applies unchanged to K3. At width $`D`$ bounded by a fixed power of $`L`$ it gives $`\Omega(DC/N)`$ signed advantage using at most $`q`$ NOTs and polynomial worst-case size including all frozen descriptions. Trim the divergent width to $`\lfloor L\rfloor`$ first. The exact selector at width $`D`$ has cap $`\lceil\log_2\lceil N/D\rceil\rceil`$.

**Conditional ceiling.** Under [the sparse matching input and native bound (6)](../tickets/sim-limit-padding/caps.md#putting-the-control-inside-both-targets), $`G=O(C\log N)`$ even on individual large lengths. Use $`V=\lfloor\sqrt{N/8}\rfloor`$ for K3 or the ambient HC order divided by 128 rounded down. Take $`s=\lfloor V^\beta/128\rfloor`$ and $`v=128s`$, retaining both margins and $`v=\Theta(V^\beta)\le V^\beta`$. At separation $`1/N`$ fix the sampling degree before the width. An unbounded ratio would let (3) cover an arbitrarily large fixed multiple of $`\log N`$ central layers of this smaller HC at that degree, violating (6). This conditional ceiling is separate from the equivalence.

**Verification boundary.** [Integer controls](layer_gaps.py) tested (2) on 372,736 pairs with 546 nontrivial equalities. In 18,144 cases a positive total still allowed a negative pair after shifting. The tests also covered 101,920 translated sums, 7,980 smoothing differences and 128,000 join parameters. The full argument is a hand proof relying on the cited candidates. No independent verdict on this extension, the crossover or the entire return chain is claimed. Priority open.
