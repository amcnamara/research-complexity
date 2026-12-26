# Scattered layer gaps with a different negation cap on each draw

**Supervisor candidate for [obstruction](../../../../../OBLIGATIONS.md).** This addresses the question at the end of [LIMIT's scattered-gap handback](../tickets/sim-limit-scattered/result.md) at 8d3ee12e341647d62f4f35c76e17dc33753bbc5d. A refined decision tree determines which bits are marked, even though the marked set itself need not be a stopped read set. Only the original marks enter the signed cost. The additional reads serve to leave an independent set of unqueried bits for the weight shift.

## Claim

Take the [labelled HALF-CLIQUE law and gap sum (9)](../tickets/sim-limit-scattered/transfer.md) with threshold $`\lceil t/2\rceil`$, $`N=\binom t2`$, $`\ell=\log_2 N`$. One finite input-independent law has polynomial mean binary AND, OR and unary NOT size, charging input inversions and allowing free constants, fan-out, wires and sharing. After fixing any earlier NOT outputs in topological order, the next NOT input admits a positive unbounded fan-in description of depth at most two. Require polynomial mean total description size over all prefixes including unreachable ones. The remaining positive computation has unrestricted depth. Allow each draw its own count $`0\le q\le K_0\ell`$ of NOTs for a fixed constant $`K_0`$. Set

```math
a=\min(q,\lfloor\log_2\ell\rfloor),\qquad r=q-a,\qquad
C_q=2^a-1+\ell\sqrt r,\qquad D=1+\mathbb E_{\rm draw} C_q .
```

For each middle-third weight $`w`$ take the minimum yes acceptance minus the maximum no acceptance under the **whole law**. Let $`M`$ be the sum of the positive parts of these differences. At each sufficiently large order with $`M\ge1`$, [the every-start conclusion (10)](../tickets/sim-limit-scattered/transfer.md) holds for

```math
1\le d\le n+1,\qquad (d-1)D\le cM. \qquad (1)
```

Specifically $`V=\lfloor t/128\rfloor`$, $`s=\lfloor V^\beta/128\rfloor`$, $`n=\binom s2`$. Each band of $`d`$ consecutive weights in $`[0,n]`$ admits a positive binary circuit of size at most $`n^{B_*}`$ exact throughout the band on labelled graphs of order $`s`$. The constants $`c,\beta\gt0`$, integer $`1/\beta`$ and exponent $`B_*`$ can be fixed from the cost bounds and $`K_0`$ alone. Take $`t=128(128s)^{1/\beta}`$ to cover every large target order. Thus $`M/D\to\infty`$ suffices for growing width. For instance, if a fraction $`1/\ell`$ of draws use the full logarithmic cap and the rest use one NOT, the sufficient denominator is $`O(\sqrt\ell)`$.

## Identifying the marks

Fix a surviving draw after the cost truncation of [the transfer](../tickets/sim-limit-scattered/transfer.md#two-sets-of-free-edges). Pin all except $`F=\Theta(N)`$ coordinates. Use product bits $`X`$ with bias $`p`$ uniform on a fixed nondegenerate closed interval $`I\subset(0,1)`$. Write $`k=|X|`$ on these coordinates. Use [LIMIT's two-stage masks and prefix ordinal](../tickets/sim-limit-crossover/range.md) and [marks (5)](../tickets/sim-limit-crossover/marked.md). Here $`P`$ encodes the first $`a`$ NOT inputs, $`U`$ is the set of live pivots of $`P`$, $`Q_t`$ the set read by the fresh suffix tree at prefix $`t`$, and $`Q=U\cup Q_{P(X)}`$. Write $`\theta=\Theta_I(1/\ell)`$ for retention and $`b_e=\Pr(e\in Q\mid X,p)/\theta`$. With zero NOTs use empty sets.

The following bounds from those arguments apply with fixed pins and draw. Write $`\mathbb E_p`$ for the expectation at a fixed bias.

```math
\mathbb E_{p\in I}\mathbb E_p\left|\sum_{e\in Q}(X_e-p)\right|
=O_I(\theta(2^a-1)+\sqrt r). \qquad (2)
```

For clarity about the bias range, use the mask probabilities in [variation (2)](../tickets/sim-limit-scattered/variation.md#reading-the-guards) with $`\rho=\min_{p\in I}\min(p,1-p)`$. The record ratio in [range (3)](../tickets/sim-limit-crossover/range.md) is at most $`16tw/\rho=1/32`$ at retention $`t=\rho/(512w)`$ for width $`w`$. The mean prefix spread plus one stays bounded since $`\theta(2^a-1)=O(1)`$. The signed-offset count gives mean maximum suffix depth $`O_I(r)`$ over prefixes between the lower and upper completions. The fixed-prefix second moments summed over this range, then Cauchy–Schwarz as in [marked (8)](../tickets/sim-limit-crossover/marked.md), give $`O_I(\sqrt r)`$ in (2). The prefix contribution follows by integrating the derivative of $`\mathbb E_pP`$ and multiplying by retention. The same switching bounds with the full polynomial prefix count give maximum depth at most $`L=O_I(\ell)`$ for both the prefix tree and all fresh suffix trees except with probability $`O(N^{-6})`$ at each fixed bias. Indeed take the first-stage width and then $`L`$ sufficiently large for the polynomial counts. These depth events concern the restriction alone.

On each restriction, construct a decision tree as follows.

1. Evaluate the prefix tree and save its queried set $`A`$. No live pivot can lie outside $`A`$ since toggling an unqueried bit preserves the path.
2. For every $`e\in A`$ replay that same tree with the answer at $`e`$ flipped, revealing additional live bits when needed. The changed prefix values identify $`U`$ exactly. Never add extra replay positions to $`A`$.
3. Simulate the fresh suffix at the **original** prefix. Follow its original choice of queries even for answers already in the cache. Record every position it would have queried. This recovers the exact $`Q`$ and the full transcript.

On the depth event the refined tree exposes at most $`L^2+2L`$ distinct live bits. Failure can use full exposure while computing the same marks. Given the restriction and refined leaf, the unread bits have their original independent law. The marked positions, their values and the transcript are fixed. Conditioning on the marks alone would require an additional justification.

## Arbitrary weight selectors

Let $`y`$ denote the actual output. For any selector $`|f|\le1`$ on integer weights, the integrated estimate is

```math
\mathbb E_{p\in I}\left|\mathbb E_p\sum_e b_e f(k-X_e)\Delta_e y\right|
=O_I(C_q). \qquad (3)
```

Here $`\Delta_e`$ subtracts the value at zero from that at one. By own-bit invariance of the marks, multiplying the inner expectation by $`\theta p(1-p)`$ gives exactly

```math
\mathbb E_p\left[y f(k)\sum_{e\in Q}(X_e-p)\right]
+(1-p)\mathbb E_p\left[y\sum_{e\in Q}X_e\,(f(k-1)-f(k))\right].
```

Use (2) for the first term. On a refined leaf with $`h`$ unread bits the conditional mean of $`y`$ at unread weight $`j`$ increases with $`j`$, since the frozen continuation is positive. By [variation (7)](../tickets/sim-limit-scattered/variation.md#moving-the-multiplier-past-a-read), the absolute conditional expectation of $`y(f(k-1)-f(k))`$ is at most $`1/\sqrt{(h+1)p(1-p)}`$. This follows by summing by parts, since multiplying the binomial masses by this increasing mean in $`[0,1]`$ cannot increase their total decreases. Except with probability $`O(N^{-6})`$ the live count exceeds $`F\theta/2`$ and the depth bound holds. Then $`h\ge F\theta/3`$ eventually and $`|Q|\le2L`$. Before division the second term costs $`O_I(L/\sqrt{F\theta}+FN^{-6})=o(\theta)`$. For $`q=0`$ both terms vanish. This proves (3). The same bound with $`f(k)`$ inside (3) follows by averaging the distinguished bit, using $`(1-p)f(j)+pf(j+1)`$ at fixed bias. The proof is uniform over selectors even when chosen as a function of the bias.

## Two uses, with different conditioning

* **Optional edges.** Apply [variation (8)](../tickets/sim-limit-scattered/variation.md#from-a-signed-sum-to-layer-variation) to each draw with the selector of its decreasing steps and an interval extending beyond the desired interior range in both directions. The residual $`(1-b_e)\Delta_e y`$ is nonnegative since a transcript change forces marking. Integrating (3) bounds the total decreases by $`O(C_q)`$, so the full interior variation costs $`O(1+C_q)`$. Truncation changes it by at most twice the number of weights times the discarded mass. Average by convexity. In [transfer (12)](../tickets/sim-limit-scattered/transfer.md#shift-only-in-the-comparison) use the **original common** positive-gap weights, with shift cost $`O((d-1)D)`$. Individual draws need not separate the labels.
* **Graph pool.** Now fix the outer optional settings and use $`I=[5/32,7/32]`$. For (13) use [the marked literal correction](../tickets/sim-limit-crossover/marked.md#transfer-to-exact-positive-bands) on the full planted cube before the inner join. Its joint error uses the original marks, their fixed-bias tail, own-bit invariance and mandatory marking. The refined tree changes none of them. The path expansion and all switching prefactors stay polynomial for $`q\le K_0\ell`$. Choose the truncation exponent and the smaller order as in [transfer (13)](../tickets/sim-limit-scattered/transfer.md#signed-correction-on-the-other-pool), enlarging constants for that polynomial. In (14) the reference selector depends on the auxiliary pool count and fixed offsets independently of the final vertex subset. After removing the bad placement event and averaging the subset, apply (3) with the full-count multiplier **under the bias integral**. This gives slope $`O(\mathbb E C_q/N)+o(1/N)`$. No pointwise-in-bias improvement is asserted.

Thus [transfer (15) and exact recovery](../tickets/sim-limit-scattered/transfer.md#exact-recovery) retain separation at least $`1/(2N)`$ for small enough $`c`$ in (1). A fixed list of $`\lceil256(n+1)N^2\rceil`$ draws and a single positive count threshold per band suffice at one polynomial degree.

**Evidence and boundary.** [refinement.py](refinement.py) checks 4,096 mask and input pairs on six bits. Prefix replays expose extra positions on 960 paths. The script verifies the pivot set by all flips, own-bit invariance, product subcubes and tilted variation on 2,298 leaves, and 896 selector coefficients with 798 nonzero corrections. These are finite tests. The asymptotic argument, including the inherited transfer, awaits independent review. Priority is open. The law is an additional hypothesis. Ordinary polynomial size alone has not supplied it or a growing saving.
