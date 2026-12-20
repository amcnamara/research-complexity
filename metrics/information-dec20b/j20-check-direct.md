# Branch support across the full direct price range

CHECK · `j20-check-direct` · 20 December 2026 · start `efa666f49`

**Confirmed** [VALUE at all rates](j20-value-plain-local.md) `9d08202d4` including the [high-rate input](j20-value-plain-direct.md) `25255a2bc`. Use the [consistent-word formula](j20-value-word.md) `b15f44e97` checked at [`a4079ddcb`](j20-check-word.md). With constant observation and baseline, fixed $`k\ge1`$ and extra TV $`0\lt\delta\lt1`$, a support bound depending only on $`k,\delta`$ suffices with no rate increase. It bounds the lottery for each prior. Bob prepares a single answer word before any positions are known. The result does not bound coding randomness or general joint decoding after announcement.

I knew the price and earlier lottery reviews and both titles. Before opening I froze vanishing price, prior dependence, large alphabets, rare and null letters, and average versus individual costs. I give an alternate exponential estimate for the reference drift and truncate product demand before testing the zero-rate approximation.

## Positive rates and the work prior

Use binary logs. Put $`t=\delta/(20k)`$, $`J_0=\lceil4/t^3\rceil`$ and $`H=\max(1,(2+\log(J_0/t))/t)`$. Fix any positive prior $`\pi`$. For each test prior $`\lambda`$ use a feasible strategy at $`\nu=(1-t)\pi+t\lambda`$. Independently substitute a constant with probability $t$ at each use. Even disclosing the flag, the cost at $`\pi`$ is at most $R$ in each branch by concavity of information in the prior. The cost at $`\nu`$ remains at most $R$. Tuple TV grows by at most $`kt`$. For the resulting mixed one-site channel, the output under $`\nu`$ dominates every row in support, and mean divergence of those rows to this output at $`\lambda`$ is at most $`R/t`$. This follows by forgetting the independent branch and using $`\nu\ge t\lambda`$.

Fixing this strategy and reference gives strict slack for the larger bound $`(R+1)/t`$ in a neighborhood of $`\lambda`$. Compactness gives a finite selection. Minimax applied to the row divergences gives a mixture of the selections meeting the larger bound in mean at every state. Use joint convexity to mix the references into $r$. The full strategy index remains in the branch for the tuple test. Thus every branch still pays at most $R$ even though the row divergence guarantee is for the mixed one-site law.

Grouping states in either positive-rate argument uses independent draws from $`\pi`$ within each group for **each occurrence** in the tuple, including repeated states. The original mixed product inequality holds at each drawn tuple. The target slot laws have TV diameter at most $t$ per group, so the new slot error is at most $`e+2kt`$. A uniform one-site bound on mixed supplied tail mass survives averaging.

## High rates

At $`R\ge H`$ let $q$ average $r$ with the target marginal at $`\pi`$. A letter null under $q$ has neither demand nor mixed supply in any state. The score $`a(x,z)=\log\max(1,C_x(z)/q(z))`$ exceeds $`J_0tR`$ on a set of $q$ mass at most $`2^{-J_0tR}`$. Binary divergence bounds supplied tail mass at every state by $`((R+1)/t+2)/(J_0tR)\le t`$. In each branch the mean score is at most $`R+\log3`$ because $`\sum_x\pi(x)2^{a(x,z)}\le3`$ and comparison to this normalized tilt bounds the posterior mean score by posterior divergence plus $`\log3`$.

Round scores up into $`J_0`$ levels of spacing $`tR`$ with separate null-demand and tail slots of charge zero. Group by target slot probabilities rounded down at mesh $`t/(J_0+2)`$. Averaging within groups preserves each branch's mean charge, bounded by $`R+\log3+tR`$. Carathéodory on all group and slot tuples preserves the whole mixed table and hence the mixed tail bound. The group count is at most $`(1+\lceil(J_0+2)/t\rceil)^{J_0+2}`$, giving the pin's support bound.

Restore ordinary slots of demand at least $`t/J_0`$ using the conditional demand at that state, otherwise use $q$. This restoration takes place in the local channel given the state. Null slots carry no overlap. Tail and small slots lose at most $`kt`$ each by supply and demand respectively. The good slot at level $j$ has restored density at most $`2^{jtR}J_0/t`$ relative to $q$. Convexity therefore bounds each branch cost by $`R+\log3+tR+\log(J_0/t)\le(1+2t)R`$. Independent replacement by a constant with probability $`2t`$ pays down to $R$, with total error at most $`e+6kt`$.

## Intermediate rates

Assume $`t^3\le R\le H`$. Now take $q$ to average $r$ and the actual mixed output at $`\pi`$. With $`D=2^{(H+3)/t^2}`$, states have supplied tail mass at most $t$ by the same binary divergence estimate on $`C_x\gt Dq`$, including $q$ nulls. Use $`J=1+\lceil D/t\rceil`$ bins for the tail and ratios of ordinary demand to $q$ at resolution $t$.

With $l$ letter cells, group the states by rounding target slot masses and per-cell reference bin masses at mesh $`\min(t,\eta)/(lJ)`$. Write $`v_{x,L}`$ for the bin law under $`q_L=q(\cdot\mid L)`$ at state $x$. Write $`a_G(z)`$ for the bin law at letter $z$ under states drawn within group $G$. If (1) fails in the all-rate pin, refine by rounding all $`a_G(z)`$ to mesh $`\eta/(2J)`$. The new cell means then differ from the old by more than $`\eta/2`$ in mean absolute sum. These means are the within-group averages of $`v_{x,L}`$. Jensen and the vector norm inequality imply mean squared change of $v$ greater than $`\eta^2/(4J)`$. By conditional averaging this is exactly the increment of the mean squared norm of $v$, which is at most one. State regrouping leaves this energy unchanged. Each refinement uses a bounded grid given the current sizes. This proves a finite recursion independent of the underlying alphabets. Attaching null letters to a positive cell changes no reference average.

For branch $b$ with marginal $`m_b`$, use the pooled slot laws $`p_{b,G}`$ from the channel and $`s_{b,G}`$ from independent $`m_b`$. Data processing on the joint state and letter, then forgetting the state within the group, gives (2) of the pin. The second slot law has cell masses $`m_b(L)`$ and conditional bin distribution $`d_{b,G,L}`$. Write $`\Delta=\|d_{b,G(x),L}-v_{x,L}\|_1`$. Under the reference on triples $`\rho(b,x,L)=w_b\pi(x)m_b(L)`$,
```math
\mathbb E_\rho \Delta\le 3\eta.
```
Indeed the comparison to the $`q_L`$ average of $`a_G`$ costs at most $`2\eta`$ by the partition estimate and $`\sum_b w_bm_b\le2q`$. The remaining cost is at most $`\eta`$ by within-group diameter. Null cells for a branch have zero pooled supply by the finite divergence bound.

Follow the restoration at cutoff $u$ in the pin. Tiny ordinary slots have combined demand at most $`DJu\le t`$. For the retained ordinary slots, replacing demand by its mass times the conditional reference costs at most $t$ overall at each state by bin width. The mixed tail still costs at most $t$ in supply. Thus mixed error after restoration is at most $`e+5kt`$. Restoring $v$ gives density at most $`1+Ju`$ relative to $`q_L`$, including the fallback contribution from small bins. Every single restoration density is at most $`1/u`$. Therefore restoring $d$ gives density at most $`A(\Delta)=1+Ju+\Delta/u`$. Compare restored supply first to restored reference by data processing and then to the state-independent law $`\sum_Lm_b(L)q_L`$. This yields cost at most $`R+B_b`$ with $`B_b`$ as in (4).

**Alternate payment.** Replace $`m_b(L)`$ in $`\rho`$ by $`p_{b,G(x)}(L)`$ to get $P$. By (2) of the pin $`D_{\rm KL}(P\Vert\rho)\le H`$. Take $`\lambda=2(H+1)/t^6`$. The convex chord on $`[0,2]`$ and the pin's choice of $`\eta`$ give
```math
\mathbb E_\rho A(\Delta)^\lambda\le A(0)^\lambda+(3\eta/2)A(2)^\lambda\le 2A(0)^\lambda .
```
Comparison to the normalized exponential tilt of $`\rho`$ therefore gives
```math
\sum_b w_b B_b=\mathbb E_P\log A(\Delta)\le(H+1)/\lambda+\log(1+Ju)\le t^6 .
```
Replace branches with $`B_b\gt tR`$ by a constant, losing mass at most $`t^6/(tR)\le t^2`$. Compress the remaining slot product table at its original total mass by Carathéodory. It needs at most $`1+(glJ)^k`$ retained branches for $g$ state groups, plus the constant. Restoration is branch independent, so compression does not change the mixed answers. Independent replacement with probability $t$ brings each retained cost down to $R$. The total error is at most $`e+6kt+t^2`$.

## Tiny and zero rates

If $`R\lt t^3`$, for each test prior replace each branch by its marginal there. The mean one-site TV loss is below $t$ by Pinsker and Jensen. Boundary priors follow by compactness of the fixed-width price formula. As in the reference step, keep each set of choices and marginals fixed on a neighborhood and use finite minimax on the losses. Every state now has mean loss at most $t$. Mixing the old lotteries with these same weights preserves their uniform tests. Thus $`Q=\sum_b w_b m_b^{\otimes k}`$ has error at most $`e+kt`$ against every target tuple. All branches have zero cost.

Write $r$ for its one-site marginal. Remove points of $Q$ of density above $`B=a^k/t`$ relative to $`r^{\otimes k}`$, where $`a=1/t`$, to form $F$. For each product demand $T$, independently zero each marginal where its density exceeds $a$, also zeroing its mass on reference nulls. Write $`T'`$ for this subproduct. Loss of overlap against $Q$ from reducing demand is at most $`kt`$ by the marginals of $Q$. The removed supply then costs at most $`a^k/B=t`$ by the bounded density of $`T'`$.

Use the two nested common partitions of the pin for coarse and fine conditional averages $`F_0,F_1`$ of $F$. A box discrepancy exceeding $`b(l)`$ for current coarse size $l$ can be made measurable by refining on all its sides. This increases squared density energy by at least $`b(l)^2`$ by Cauchy, multiplying the current size by at most $`2^k`$. For fixed coarse size this ends since energy is at most $B$. Promote the fine partition whenever $`\|F_1-F_0\|_1\gt t`$, charging more than $`t^2`$ of the same energy. Hence both sizes are bounded recursively for any prescribed positive decreasing $b$. Compare [Tao, v2, Lemma 2.6](https://arxiv.org/pdf/math/0503572v2#page=11) on paired partitions and energy increments.

**Simplified box test.** The factors of $`T'`$ have reference densities in $`[0,a]`$. Round each down at mesh $`h=t/(k a^{k-1})`$. The product density falls by at most $t$ pointwise by telescoping. The region where this rounded density exceeds the coarse density is a disjoint union of at most $`N(l)=[l(2+a/h)]^k`$ boxes. It estimates the positive excess of $`T'`$ over $`F_0`$ within $t$. Choose $`b(l)=t/N(l)`$. On this region replacing $`F_0`$ by $`F_1`$ then $F$ costs at most $`2t`$. Consequently overlap of $`F_0`$ with $`T'`$ is at least that of $F$ with $`T'`$ less $`3t`$. Averaging the entire $Q$ dominates $`F_0`$, and $T$ dominates $`T'`$. This proves the uniform error bound $`e+2kt+4t`$. The partitions were chosen before the individual target tests.

Restoring from the common conditional $r$ in each cell preserves the identical-factor product form within each branch. Keep the joint cell table with at most $`1+l^k`$ branches. In all three regimes the overhead is below $`\delta`$. The support bound is independent of alphabet sizes, priors and price. Continuity in the prior at fixed finite support extends the result to the boundary by subsequences. [Lipton and Young, v1, Theorem 2](https://arxiv.org/pdf/cs/0205035v1#page=2) has dependence on opponent count. No such count enters this bound.

[Python](j20-check-direct.py) verifies 400 product comparisons on mixtures with rare and null cells, including eight strictly truncated supply laws. [Lean](j20-check-direct.lean) proves the finite product rounding estimate and branch payments at trust zero with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, using `propext`, `Classical.choice` and `Quot.sound`. Both parent Python and Lean checks replayed. Minimax, divergence, partition and operational arguments remain hand proofs. No priority claim.

```sh
python3.13 -B metrics/information-dec20b/j20-check-direct.py
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20b/j20-check-direct.lean)
```
