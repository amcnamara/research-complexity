# Prefix laws and the two rates

This checks the [single-process claim at 850215e34](https://github.com/amcnamara/research-complexity/blob/850215e34d5b103389e823bb9ff09d8edbd87c6b/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-width/purification.md#all-widths-and-all-horizons-on-the-same-process). Use the [controlled copy](tree.md) at scale $`k\ge2`$ of length $`s_k`$. The schedule is fixed before $`N,W,\delta`$.

## Consistency and local flags

At positive block index $i$ with $`v_2(i)=k^6`$ place one copy at scale $k$. At every other index place one fair bit. Replace a copy with zero rotation normalizer by $`s_k`$ independent fair bits. This can only affect finitely many scales. Draw all blocks independently. This single product experiment defines the prefix laws and makes them consistent under marginalization.

Write $`D=144(t+1)+8`$. Whole blocks of the real local purification connect across scalar bonds. To stop after a nonempty partial block, let $`u(x,a)`$ be its row vector after the last retained bit, with visible and flag words $`x,a`$. Let $`v(y,b)`$ be the continuation column on the rest of that block. Then

```math
 \sum_{a,y,b} (u(x,a)v(y,b))^2
 =\sum_a u(x,a) G u(x,a)^\top,\qquad
 G=\sum_{y,b}v(y,b)v(y,b)^\top .
```

Choose $`G=LL^\top`$ with at most $D$ columns, including singular cases. Multiply the last retained core by $L$ and pair the column label with that site's existing flag. Scalar endpoints, bond at most $D$ and local alphabet $`F=2D`$ suffice even when the first bit is the last retained one. This is the [historical unfinished-block operation](https://github.com/amcnamara/research-complexity/blob/d27f426d35af5163930612aee2e0b325535e9bec/metrics/information-dec20b/j20-supervisor-prefix.md#an-unfinished-block-and-a-growing-width-bound). It uses the permitted horizon dependence of the core. Summing amplitudes across different discarded words before squaring would change the law.

## Which blocks count

Write $`C_k(J)`$ for the number of positions at scale $k$ among the first $J$ block indices. Exactly

```math
 C_k(J)=\lfloor J2^{-k^6}\rfloor-\lfloor J2^{-k^6-1}\rfloor,\qquad
 J2^{-k^6-1}-1\le C_k(J)\le J2^{-k^6}.
```

Slot count per group is $`O_t(k^4)`$, bits per slot $`O_t(k^6)`$ and group count $`2k`$. Thus $`s_k\le B k^{11}`$ with $`B=2+160t^4(36\cdot10^7(t+1)+1)`$. The length through $J$ is $`J+\sum_{k\ge2}C_k(J)(s_k-1)\le AJ`$ for $`A=1+\sum_{k\ge2}s_k2^{-k^6}\lt\infty`$. Even $`1+B`$ works by $`k^{11}\le2^{k^6/2}`$ and summability. Hence the first $`J=\lfloor N/A\rfloor`$ blocks are complete. At most $N$ blocks have started by bit $N$, including any partial final block.

## Lower bound by completed copies

Take $`k=\max(k_0,2+\lceil t\log_2 W\rceil)`$, where $`k_0`$ suffices for the rotation obstruction, positivity and the mask probability. This gives $`W^t\le2^{k-2}`$ and $`k\le B_1\ln(2W)`$ for an absolute $`B_1`$ even at $`W=1`$. Keep just the $`C_k(J)`$ complete copies. Everything else, including a partial prefix of the same scale, is an independent remainder.

I use [the independently checked amplification inequality](../cr-amplify/proof.md) at `cb0cde52ac49f258a5e3d82db2fc85009f388d48`. The [two mean squares](tree.md) apply to each topology before the control is seen. The inequality permits interleaving copies arbitrarily. In the rooted case it marginalizes the future by a terminal map of rank at most $W$, then tests conditional affinities. It charges mixtures after bounding each scalar amplitude on its own tree. Specifically, if the amplitudes have positive total squared norm, drop null terms and use the remaining normalized laws $`Q_j`$ with weights $`w_j`$ equal to their fractions of that norm. With $`Q=\sum_j w_jQ_j`$ and affinity $a$,

```math
 (1-\delta)^2\le a(P_N,Q)^2
 \le \left(\sum_j\sqrt{w_j}\,a(P_N,Q_j)\right)^2
 \le M\exp(-C_k(J)\gamma),
 \qquad
 \gamma=\min\left(\frac\alpha4,
 \frac{2^{-2b}}{6\max(1,8\ln W/\alpha)}\right),\quad \alpha=\ln(6/5).
```

The first step uses whole-word TV at most $\delta$. The zero-copy version is immediate. Global normalization leaves no freedom to boost the total weight of exceptional components beyond one. Since $`b=O_t(k^6)`$ and $`\ln W=O(k)`$, $`2^{-k^6-1}\gamma\ge e^{-B_2 k^6}`$ for an absolute $`B_2`$. Both floor losses combined cost at most two using $`\gamma\le1`$. Thus

```math
 \ln M_\delta(N,W)\ge
 A^{-1}N\exp(-B_2 B_1^6[\ln(2W)]^6)-2+2\ln(1-\delta).
```

This also allows $\delta$ approaching one. If the right side becomes negative, the trivial lower bound zero on the logarithm remains available.

## Exact upper bound by started copies

A fixed-time prefix of a block at scale $k$ has a scalar train for the square root of its probability. Here is my check that finite deterministic states suffice. Enforce completed quotas, inactive zeros and the visible header along the way, sending violations to a dead state.

* An empty or one-bit header uses its marginal, counting compatible branches.
* In the signal branch, after a complete header, store the current count, whether the slot is active and the ordered selected payload bits read so far. If $p$ selectors are known in the current group of quota $q$ with $j$ hits, its mask factor in the probability is $`\binom{m-p}{q-j}/\binom mq`$, taking impossible counts to zero. Each earlier group contributes the reciprocal of its binomial count. The clock gives all group positions. Multiply by $`1/3`$ and the rotation marginal on the stored bit prefix. This holds just after a selector and in the middle of its payload because every admissible completion uses the same ordered rotation labels for the bits already read.
* In the check branches retain the first member of any unmatched pair. The probability of a valid prefix is $`2^{-h}/3`$ where the clock determines how many independent draws $h$ have been seen, including a draw awaiting its duplicate.

Take the square root at the final transition. One deterministic path per word suffices. There is no computational efficiency assumption on the table. Live strings have length at most $`S\ell=O_t(k^7)`$. Summing over all lengths and adding the constant control states fits width $`\exp(B_3 k^7)`$ for a fixed $`B_3\ge1`$. At a length-one horizon the terminal readout is simply a vector on the single bit.

Use this train for every started scale with $`B_3k^7\le\ln W`$. Else expand a block or partial block into at most $`2^{s_k}`$ point masses with their square-root weights. Fair bits need width one. Concatenate across scalar resets and distribute the product of sums. Each resulting scalar train has an allowed tree with labelled leaves. For $`W\ge2`$ use a chain of cores and physical edges of dimension two to separate bit leaves as needed. For $`W=1`$ put the factors directly on the leaves of a product tree. This construction pays for every term. Since at most $`C_k(N)`$ copies have started,

```math
 \ln M_0(N,W)
 \le N\ln(2)\sum_{B_3 k^7\gt\ln W}s_k2^{-k^6}
 \le N\ln(2)\,2^{-(\ln W/B_3)^{6/7}/2}
       \sum_{k\ge2}s_k2^{-k^6/2}.
```

The last sum converges. For $`W\ge2`$ use $`\ln W\ge\tfrac12\ln(2W)`$ and enlarge the prefactor to include $`W=1`$. Taking the smaller positive $c$ and larger $C$ across the two estimates preserves both. Exact representations are admissible at every allowed tolerance, yielding the middle inequality.
