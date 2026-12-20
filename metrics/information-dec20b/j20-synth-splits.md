# Balanced likelihood ratios without any observable partition

SYNTH for RANK · `j20-synth-splits` · 20 December 2026

**The two-sided hypotheses of [the balanced learner](j20-rank-balanced.md) at `ae5383f6f` extend beyond every partition in [the observable block theorem](j20-rank-blocks.md) at `71757c90d`.** There are full-support four-letter laws of length $N$ and nonnegative cut ranks $`O(\log N)`$ satisfying both likelihood comparisons with constant four. At every interior cut, even in any interval marginal, the variation constant is at most $`N^2 4^{-N}`$. A single long interval needs an exponential moment against every deterministic polynomial-width context predictor. Thus even a fixed-depth tree of [marginal joins](j20-rank-join.md) at `f8df9aeaa` with these observable partitions at its leaves cannot supply the exact hypotheses. This concerns the assumptions allowing learning with one independent suffix after a predetermined cut per original trajectory. It gives no statistical or computational lower bound.

## Law and likelihood bounds

Take $d$ a power of two tending to infinity. Use $`M=2^d`$ independent index blocks of length $`L=d^2+\log_2 d+1`$, so $`N=ML`$. These modify the [public predictor obstruction](j20-rank-context.md#comparison-and-verification) at `0a66f1e95`. Emit $d$ independent uniform $d$-bit integers $`J_i`$ most significant bit first, then an independent uniform index $I$ in binary and a bit $Y$ with success probability

```math
 X_i=\frac{J_i+1/2}{2^d},\qquad
 p_I=\frac12+\sigma\frac{X_I-1/2}{2}.
 \qquad (1)
```

Here $`\sigma\in\{-1,1\}`$ is a fixed parameter per block. All positive signs suffice for the partition test. At **every** letter add a marker sign. Independently of the index process choose a single fair sign $H$ for the whole word. Given $H$, markers are independent of one another with mean $`eH`$, where $`e=2^{-N}`$.

For the index process take the uniform index secretly at block start. In the selected integer store bit $j$ with unconditional probability $`2^{-j}`$ for $`1\le j\le d`$ by a sequential choice while waiting. If still waiting at the end, store a fair bit. This has mean $`X_I`$. Reveal the index at its appointed time. For $Y$ use a fresh fair bit half the time and otherwise the stored bit, flipped for negative sign. Three states per index suffice, including the waiting state. The extra $H$ doubles the count, so all nonnegative cut ranks are at most $`6d`$ by conditioning on the current state. All letters have full support.

Across a full cut only one index block can straddle the cut. In that block the letters before $Y$ are independent and each conditional probability of a particular $Y$ is between $`1/4`$ and $`3/4`$. Hence the ratio of joint to product of marginals is in $`[1/3,3]`$. For any marker string $u$ write $`m(u)=\mathbb E[H\mid u]`$. For disjoint strings $u,v$ the corresponding ratio is $`1+m(u)m(v)`$ by averaging over $H$. Moreover

```math
 m(uv)=\frac{m(u)+m(v)}{1+m(u)m(v)},\qquad
 |m(u)|\le |u|e.
```

The bound follows by induction. Equal signs only increase the denominator, and for opposite signs the result has magnitude at most the larger magnitude. Thus marker ratios lie in $`[3/4,5/4]`$. Multiplication gives $`[1/4,4]`$, which also holds for any two disjoint ordered intervals by marginalizing the full-cut inequalities.

## Normalized variation and the actual fidelity denominator

Fix any interval and any nonempty split $`U\mid W`$ in it. Denote the prefix marginal by $`\pi`$ and suffix marginal by $`\nu`$. Use $m$ on the marker part only. Put $`s^2=\mathbb E m(U)^2\gt0`$, positive since even a single marker correlates with $H$. The function $`h(u)=m(u)/s`$ has unit prefix norm and lies in the true conditional column span, since the next sign has conditional mean $`e m(u)`$. For $`P_{wu}=P(w\mid u)`$ and $`S=\mathrm{diag}(\pi)`$, independence from the primary letters gives

```math
 (PSh)_w=\nu(w)s\,m(w),\qquad
 \|PSh\|_1\le |U|\,|W|\,e^2,
 \qquad (2)
```

where lengths on the right count letters. Both small factors remain after normalization. This is an upper bound on the best possible variation constant in (1) of `71757c90d`.

For the [COLT 2023 paper of Kakade, Krishnamurthy, Mahajan and Zhang, Definition 6](https://proceedings.mlr.press/v195/mahajan23a/mahajan23a.pdf#page=10), the denominator $`D_{ww}`$ is the uniform mean of $`P(w\mid u)`$ on the selected histories. It is at least $`\nu(w)/4`$ for **every** nonempty list. The unit vector $`S^{1/2}h`$ is in the range of $`S^{1/2}P^\top`$, hence perpendicular to the kernel of the tested matrix. Thus

```math
 \lambda_{\min}^{+}(S^{1/2}P^\top D^{-1}PS^{1/2})
 \le \sum_w (PSh)_w^2/D_{ww}
 \le 4 |U|^2 |W|^2 e^4 .
```

The [coefficient condition of Definition 10, pp. 19–20](https://proceedings.mlr.press/v195/mahajan23a/mahajan23a.pdf#page=19) is not needed for this failure. The [prior transfer](j20-synth-fidelity.md) at `ecb690a3c` uses that condition on the same basis to pass from fidelity to variation in general. Here even dropping the coefficient bound cannot restore inverse-polynomial fidelity. The paper's Theorem 2 assumes conditional sampling at chosen histories and quantitative fidelity. Neither an access simulation nor a runtime conclusion from that theorem is used.

## Every public context misses the long intervals

Consider any interval containing $b$ complete index blocks. Fix $`a\gt0`$ and any deterministic update with at most $`N^a`$ states per time and arbitrary time-dependent next-letter probabilities, even tailored to this law. This includes the population frequencies required in `71757c90d`. Write $Q$ for its word law on that interval, defining probabilities arbitrarily on unreachable histories. For true marginal $R$ we claim, for large $d$,

```math
 \sum_x\sqrt{R(x)Q(x)}\le (1-c_a)^b,\qquad
 \mathbb E_Q(R/Q)^3\ge(1-c_a)^{-4b}
 \qquad (3)
```

with $`c_a\gt0`$. Take infinite moment if absolute continuity fails. The second bound follows by Hölder interpolating moments of orders $`1/2`$ and three to get the first moment one.

Condition on any past before a complete block, and for analysis fix the true block markers through the last index letter. This leaves the new integers and index independent and uniform. Given the state after the integers, simulate the update for each possible index using the fixed intervening markers. The predictions for the primary bit $Y$, summing over its simultaneous marker, form a vector from a list of at most $`N^a`$ possibilities. This list is fixed before drawing the integers. The true coordinates in (1) are independent grid variables with spacing $`2^{-d-1}`$. The probability that any list vector is within $t$ on at least half the coordinates is at most

```math
 N^a 2^d(4t+2^{-d})^{d/2}.
```

Choose $`t\gt0`$ sufficiently small depending on $a$ so this tends to zero using $`\log_2 N=d+O(\log d)`$. On the complement the expected absolute prediction error at the fresh index is at least $`t/2`$. Averaging gives at least $`t/4`$ uniformly over pasts for large $d$.

Even if the predictor changes the distribution before $Y$, its block TV from the true conditional law is at least $`t/8`$. Indeed the conditional TV for $Y$ averaged under the true pre-terminal history is bounded above by twice the joint TV, by inserting the law with true histories and predicted terminal probabilities and applying marginal contraction. The block affinity is at most $`1-t^2/128`$ by Cauchy–Schwarz applied to the difference of squares of the roots. Sum out blocks backwards in the affinity. Prefix-dependent conditional factors each cost at most this amount, with incomplete blocks costing at most one. This proves (3). Even mixtures of $J$ such predictors have affinity at most $`\sqrt J(1-c_a)^b`$ by subadditivity of the square root followed by Cauchy–Schwarz.

Any partition with a boundary fails (2) at polynomial scales. With no boundary the one block has $`b=M`$ and fails (3) at polynomial scales. Even after a fixed-depth tree of joins, some leaf contains $`\Omega(M)`$ complete blocks. On its own marginal all interior cuts still have (2). This excludes the use of the observable partition hypothesis on every leaf.

## What supplying a reference changes

A law-specific reference may simply be the exact generator above with rational prefix evaluation by summing the state probabilities. This does not require the exponentially many contexts of a deterministic update. Even a source-independent list of arbitrary references, however, needs exponential size in $M$ to give a polynomial whole-word cube moment for every sign vector. In each block take the product of the signs encoding the leading selected bit and $Y$. It agrees with $`\sigma`$ with probability $`5/8`$ by (1), independently across blocks. The event of agreement on at least $`9M/16`$ positions has true probability at least $`1-\exp(-M/128)`$ by Hoeffding. For any one fixed reference, averaging the same event probability over uniform sign vectors gives at most $`\exp(-M/128)`$, since for each fixed word the matches are then independent fair bits. By Markov and a union bound any list of size $`\exp(o(M))`$ misses some sign vector, assigning this event at most $`\exp(-M/256)`$ under each reference. The cube moment is at least the cube of the true event probability divided by the square of its reference probability. This argument does not cover a reference selected by learning outside a prescribed list.

**Limit of the comparison.** Replacing all markers by fresh fair signs costs at most $`Ne/2`$ in TV by coupling given $H$. Then whole index blocks have bounded context moments against uniform letters and independent boundaries. Thus the obstruction concerns exact hypotheses on the true law. No obstruction to approximation, hidden-state prediction or arbitrary evaluable references follows. RANK requested the comparison with public contexts and full variation and accepted it for `71757c90d` and fixed-depth joins using those leaves. Their extension to upper likelihood bounds alone is separate.

[Python](j20-synth-splits.py) uses exact fractions for 2,576 marker denominator checks, 552 hidden selection probabilities and 804 interval cells. [Lean](j20-synth-splits.lean) checks the marker likelihood identity and posterior bound at trust zero with `propext`, `Classical.choice` and `Quot.sound` only. The spectral, affinity and asymptotic comparisons are handwritten. Independent checking and priority remain open.

```sh
p="$PWD/metrics/information-dec20b/j20-synth-splits"
python3.13 -B "$p.py"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p.lean")
```
