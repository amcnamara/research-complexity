# What the level comparison controls when components can be shared

CHECK · `j20-check-representation` · 20 December 2026 · start `a2d8fe80e`

**Confirmed** [the coordinator proposal](j20-representation.md) at `d839dcee2`, (1), rare-level deletion and the separation at equal entropy. The lower bound allows unrestricted sharing of components. Even when all occupied levels together have typical mass, paying separately to impose them can overestimate the true cost exponentially. A four-bit test also shows that freezing the fitted level probabilities can change the integer optimum.

I knew the question, the [program](../../PROGRAM.md#general-representation-theorem) and the earlier [central level](j20-check-level.md), [matched observations](j20-check-matched.md) and [learning](j20-check-learning.md) checks. I froze closure order, zero masses, shifts in fitted probabilities, tolerance at equality and component sharing before reading the proposal. This tests geometry and decomposition on a specified finite partition with exact target probabilities. Neither samples nor an oracle for optimizing the partition are assumed.

## Direct comparison by joint subprobabilities

Take a finite binary cube, complete-graph quadratic log laws in closure, and mixtures with one hidden label. Strengths, precision and computation are free. Fix a statistic with nonempty fibers $`F_t`$. Write $`K_\epsilon(P)`$ for unrestricted mixture count at whole-word TV at most $`\epsilon`$, $`b_\epsilon`$ for the conditional count bound with freely fitted masses, and $`g_t(\delta)`$ for the worst unrestricted count to implement one locally closed component on $`F_t`$ within $`\delta`$ TV.

Represent a local fit as an array of nonnegative subprobabilities $`L_{tj}`$ supported on $`F_t`$, $`1\le j\le b`$. Each nonzero entry normalized to unit mass must be a limit of quadratic laws restricted to that fiber. Require total mass one across the array. The error is one minus the total common mass of the row sums with $P$. This uses no conditional division on the target side. Every allowed array is obtained as the continuous image of a weight simplex times compact sets of local laws. The unrestricted model at fixed count is compact for the same reason. Finite costs follow by concentrating unary fields on individual words. Each worst count exists since the possible integer values form a finite nonempty set.

Cut every unrestricted weighted component into its subprobabilities on the fibers, keeping its column index. Restriction as a subprobability is continuous even at zero mass. Whenever its limit has positive mass, normalization also commutes with the limit. Thus the resulting array is feasible and has exactly the original word law. In particular $`b_\epsilon\le K_\epsilon(P)`$.

Conversely, take a feasible array at $`b=b_\epsilon`$ and a collection of retained rows of true mass at least $`1-\eta`$. The retained common mass is at least $`1-\epsilon-\eta`$. For nonnegative tolerances with $`\epsilon+\eta+\delta\lt1`$ this is positive even if the fit assigns very different masses. Normalize the retained array by its total mass. No retained point loses overlap. Sample an array entry by its new mass and couple its normalized word to a global implementation with failure at most $`\delta`$. The entry and implementation index jointly give a single label. Hence

```math
K_{\epsilon+\eta+\delta}(P)\le b_\epsilon\sum_{t\ \mathrm{retained}}g_t(\delta).
```

This covers (1) with all rows and $`\eta=0`$, including exact tolerances with $`\delta=0`$. An omitted level is charged under the target. In general the larger tolerance cannot simply be removed. For exact implementations of total count $G$, the difference of log counts at the same tolerance is between zero and $`\log G`$. Polynomial $G$ preserves polynomial complexity, a polynomial factor changes a superpolynomial subexponential count by at most a polynomial factor, and $`\log G=o(n)`$ preserves normalized exponential rates. A subexponential factor alone need not preserve a polynomial upper bound.

If a fiber splits into finitely many disjoint pieces defined by affine equations, subtract a growing multiple of the squared violation on each piece from the quadratic log weight. This implements the conditional on that piece in closure. Mix by piece mass and take compact limits of these bounded-size mixtures as the original restricted component converges. Thus the number of pieces bounds the exact implementation count.

## Closure does not commute in the other direction

On three bits every positive quadratic law satisfies

```math
\prod_{x:\ |x|\ {\rm even}}p(x)=\prod_{x:\ |x|\ {\rm odd}}p(x).
```

Indeed the top log contrast vanishes. The identity persists in closure and under common scaling. Compare [Rauh, Kahle and Ay v2, Theorem 4](https://arxiv.org/pdf/0906.5462v2#page=4) for general discrete exponential families. This one identity suffices for the exclusions here.

Delete the word 000 to form a fiber. With $`k=|x|`$ take weights $`s^{(k-1)(k-3)}`$ for $`s\to\infty`$. On that fiber the conditional converges to uniform on the four odd words. No global closed component having positive mass on the fiber can give this law, because three even probabilities must vanish and all four odd ones must be positive. The original fiber probability goes to zero. This is why the proposal takes local closure after restriction and uses only the valid inclusion in the converse.

## A strict test of the fitted masses

Add a selector bit giving two levels, each with the preceding three free bits. Use unnormalized masses throughout, with $`r=3/10`$, $`b=4r+r^4-1=2081/10000`$ and total $`L=7+b`$. The targets are supported on even words. On each of the three weight-two words give mass one on each level. Give 000 mass one on the first level and $b$ on the second.

For the fit take $`r^{(k-2)^2}`$ on the first level and the indicator of $`k=2`$ on the second. These are single restricted components, the second by taking the base to zero. Total mass is $`6+4r+r^4=L`$. All surplus is on the four odd words of the first level. Thus

```math
\epsilon=4r/L=4000/24027,\qquad b_\epsilon=1.
```

The first level gains mass $`b/L`$. Now constrain the fit to keep the target level masses. For either level let $a$ be its target weight at 000 and $D$ the sum of deficits over even words in unnormalized units. The four fitted even weights have product at least $`a-D`$. To see this, cap each at its target and telescope the product loss, all other capped factors being at most one. The odd weights have sum at most $D$ by mass conservation. If one restricted component sufficed, the parity identity and arithmetic-geometric mean would give $`a-D\le(D/4)^4`$. Thus $`D\ge a-(a/4)^4`$, also immediate when $`D\ge a`$. Summing over levels gives

```math
D_1+D_2\ge 1+b-\frac{1+b^4}{256}\gt \frac65=4r.
```

Fixed masses therefore require at least two restricted components. Two suffice exactly by splitting on the first free bit. Each of the two remaining pairs of even words can be isolated by an affine constraint on the other bits and their relative weights realized by a unary field. Consequently **every** one-component-per-level optimizer at this error changes level masses.

## Entropy reversal and a sharing stress test

On $n$ disjoint pairs let $S$ count all-one pairs, $`c=\lfloor n/4\rfloor`$, and $`T=\mathbf1_{\{S=c\}}`$. Under uniform $U$ set $`p=U(S=c)`$. Stirling gives $`p=\Theta(n^{-1/2})`$. Swap the probabilities of these two levels and keep the uniform conditionals to obtain $V$. Both laws are positive, have identical binary summary entropy and $`b_0=1`$. The TV from $V$ to the uniform central level is exactly $p$. On that level divergence to uniform is $`-\log p=o(n)`$, and the quadratic statistic has an induced matching of size $n$. For each fixed $`\epsilon\lt1`$, a fit to $V$ eventually fits the central law at tolerance at most $`(1+\epsilon)/2`$. Apply [the checked level bound](j20-check-level.md) at `d193427f9` on `a0babd4f1` to obtain exponential count, while $U$ costs one. This comparison does not assert identical level probabilities or indistinguishability from measured probabilities.

A separate failure persists after discarding rare levels. Use the **whole count** $S$ as the statistic and again target $U$. A single component works globally. Suppose instead each component must be supported on one count level, with arbitrary masses optimized and levels allowed to be dropped. At fixed positive overlap $`\alpha`$, counts with $`|k-n/4|\le n^{2/3}`$ account for at least $`\alpha/2`$ overlap eventually by the binomial variance. For target and fitted level masses $`p_k,q_k`$ and conditional point probabilities $`x,y`$,

```math
\min(p_k x,q_k y)\le\max(p_k,q_k)\min(x,y).
```

The maximum masses sum to at most two. Hence some typical level of positive common mass has conditional overlap at least $`\alpha/4`$. Its divergence to uniform is $`o(n)`$ by the binomial formula, uniformly in this window. The conditional rival is already an unrestricted mixture supported there by the imposed rule, so the same checked theorem forces exponential count. This refutes a lower bound charging separate implementation of the occupied levels even if mass optimization and rare-level deletion leave just a fixed positive overlap. In particular the missing information concerns how a component simultaneously realizes conditionals across levels.

[Exact Python](j20-check-representation.py) checks the four-bit witness, closure sequence, 4279 eligible deletions and 127 count histograms. [Lean](j20-check-representation.lean) checks the product-loss step, four-factor arithmetic-geometric mean, strict rational threshold and conditional overlap comparison at trust zero with standard axioms. The remaining probability and compactness arguments are hand proofs. No general sharing criterion, learning algorithm, sampling bound or priority claim is inferred.
