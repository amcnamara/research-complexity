# One sampled decoder list works on every row

CHECK · `j20-check-transfer` · 20 December 2026 · start `c71089d60`

**Confirmed** [the coordinator comparison](j20-transfer.md) at `4971a6abc`, including composition with the stated decoder closure and prior conditions. I had checked [single-law clipping](j20-check-clipped.md) at `c404bb046` on `55bee6c0e` and saw the program summary. Before opening this proof I flagged row-dependent choices, null inputs, postprocessing, timing of information and learning under an unknown channel. I use a single draw of a long list with all empirical weights retained. No search over successful groups is needed.

## What transfers without loss

Take a known finite channel $P$ and a nonempty compact family $C$ of output laws. With private coins, no shared seed or side data, the common structure is a row-stochastic factorization $`Q=AD`$ with $k$ columns of $A$ and rows of $D$ in $C$. Sampling from row $`A_x`$ and sending the resulting index gives a one-message implementation with $`\lceil\log_2 k\rceil`$ fixed bits. Conversely the decoder's law given the index is input-independent, and the actual index probabilities give $A$. At a classical memory cut draw the prefix with the prescribed law $`\pi`$, use $`A_x`$ to set the state, then generate from its row of $D$ with fresh randomness. Conversely conditioning a valid implementation gives this factorization on positive prefixes. These operations preserve the simulated rows exactly. They price only the $k$ crossing states and allow unbounded work on either side. For unrestricted decoders an exact nonnegative factorization becomes stochastic by absorbing each positive right-row sum in its left column and dropping zero rows.

The mean TV equals joint TV with the prescribed prefix marginal. In particular a joint product mixture must have that marginal before posterior label selection implements it. A joint law alone does not test null prefixes. Worst-row comparison including them requires the encoder or state kernel to be specified on them too. On the binary identity a constant output zero has joint TV $t$ if input one has probability $t$, yet row error one there. This remains a distinction as $t$ tends to zero.

## Simultaneous approximation

Use the parent's random pair $`(q,w)`$, with $`q\in C`$, $`0\le w_x\le B`$ and $`\mathbb E w_x\le1`$. The vector of weights is attached to each draw **before** selecting any row. The expectation coordinates for feasibility and scores are a convex hull of a compact image in dimension $`|X|(1+|Y|)`$. Consequently finite attainment follows by Carathéodory and continuity. For an actual menu take a uniform label $i$ and $`w_x=kA_{xi}`$. At every point the minimum of $`P_x(y)`$ and the sum of component masses is unchanged by first capping each summand at $`P_x(y)`$. This proves $`O_k\le V(k)`$ even with row-specific zeros.

Draw $M$ independent pairs from a witness. Fix a row and suppress its index. Let $`r(y)=\mathbb E\min(wq(y),BP(y))`$, let $`\hat r`$ be its empirical version and $S$ the empirical mean of $w$. A lower certificate for empirical overlap is

```math
H=\sum_y\min(P(y),\hat r(y))-(S-1)_+.
```

Indeed, the empirical unclipped measure dominates $`\hat r`$. When $`S\gt1`$ dividing all weights by $S$ removes exactly the charged mass. Otherwise add the remainder to the first label, including when every empirical weight vanishes.

Write $`s=\sum_y\min(P(y),r(y))`$. The positive deficit of a centered real variable has expectation at most half its standard deviation. The coordinate variances are bounded by $`BP(y)r(y)/M`$, and $`\mathrm{Var}(S)\le B/M`$. Thus

```math
s-\mathbb E H\le\frac12\sqrt{B/M}\left(\sum_y\sqrt{P(y)r(y)}+1\right)\le\sqrt{B/M}.
```

This applies separately to every row without dividing by its prior. Averaging gives a deterministic list with at most this mean loss under any one prescribed prior.

For the simultaneous guarantee reveal list entries in order. Replacing one entry by a zero weight while keeping denominator $M$ fixed decreases both terms defining $H$ by amounts in $`[0,w/M]`$. The score difference has absolute value at most $`w/M`$. Given the past, subtract this empty-slot baseline and average over future entries. The resulting function $Z$ of the next draw still has $`|Z|\le w/M`$. Its centered version is the Doob difference. Hence the conditional variance is at most $`\mathbb E[Z^2\mid\text{past}]\le B/M^2`$ and the absolute increment at most $`2B/M`$.

Apply [Freedman's scalar inequality in Tropp v1, Theorem 1.1](https://arxiv.org/pdf/1101.3039v1#page=2) to the negative martingale with the initial mean removed, stopped after $M$ draws. Predictable variation is bounded by $`B/M`$. At $`M\ge16B/\eta^2`$, $`0\lt\eta\lt1`$, the remaining deviation is at least $`3\eta/4`$, so

```math
\Pr(H\lt s-\eta)\le\exp\left(-\frac{M(3\eta/4)^2}{2B(1+\eta/2)}\right)\le \exp(-3M\eta^2/(16B)).
```

Taking $`M=\lceil16B/\eta^2\rceil\lceil\log_2(2|X|)\rceil`$ beats the union bound. One fixed list with the stated normalization achieves **every** witness row score up to $`\eta`$, hence works for every prior on those same scores. It need not optimize all priors. The list is selected offline. There is no shared randomness at execution and no second transmitted index. With $`\log |X|`$ polynomial, monotonicity in the cap and taking $`\eta=1/n`$ give the polynomial feasibility equivalence in the parent. This provides neither an algorithm for optimizing over $C$ nor a short description of all the weights.

## Composition and failures of converse

For $`P:X\to Y`$, $`R:Y\to Z`$ write $RP$ for the composite. Push each first decoder through $R$ for a fractional witness. The new inner clipped vector dominates the old clipped vector pushed through $R$ since each pushed summand is below both pushed caps. The same argument at the outer minimum preserves the row score. Conversely, from a second-channel witness use $`w'_x=\sum_y P_x(y)w_y`$. The cap and expected-weight constraint persist, and both minima dominate the corresponding averages over $`P_x`$. This gives the max of the two unrestricted scores, with the second mean evaluated under the pushforward prior. If $`SRP=P`$ exactly then applying postprocessing again gives the opposite inequality for the first score.

For actual menus $`\widehat R\widehat P`$ can be sampled at the price of either stage, moving one simulation to the sender or receiver. For mean TV insert $`\widehat R P`$ between the simulated and true composites. Contraction charges the first error at the original prior and convexity charges the second under the true intermediate prior. The sum also bounds worst-row error. Preprocessing the second menu always preserves its final decoders. Postprocessing the first requires the pushed laws to be allowed.

* On two outputs restrict both menus to point masses. A constant zero followed by a fair bit has exact costs one and two, with composite cost two. At cap one a point-mass decoder witness on a fair target gives score at most one half since the inner clip limits its sole nonzero coordinate to one half. The constant first stage has score one. Thus even the fractional monotonicity from stage one can fail.
* A deterministic identity on $N$ symbols at cap one has unrestricted optimal minimum and uniform-mean score $`1/N`$ since all rows are dominated by the same mean decoder. With a point prior it has mean score one. Thus replacing the pushed prior by a point prior when the reachable law is uniform would give an invalid lower bound. In the parent's two-register example the second stage is constant on reachable inputs even though its full-domain cost is exponential.
* The simultaneous empirical weights still depend on the full input. For a binary word of length $n$ and a requested index available at encoding, two labels answer exactly. If the decoder alone learns the index later, any two different words must have disjoint message supports for exact answers, since a differing position separates them. This costs $`2^n`$ values. This timing check does not require an assertion about consistency across multiple memory cuts.

## Information and learning

For a permutation under uniform inputs the sum of correct probabilities is at most $k$ by dropping the encoder factors and summing each decoder row once. The fractional score is exactly $`\min(1,B/N)`$ for either uniform mean or minimum. The sum of the row scores is at most $B$ by the weight cap and distinct outputs. Choose a uniformly random output point mass and give only the corresponding input weight $`\min(B,N)`$ to attain equality.

At reveal probability $`0\lt t\le1`$ and otherwise erasure, every nonerasure symbol needs a message used solely by its corresponding input. With just $N$ messages this forces the message to determine the input and costs $`\log_2 N`$ bits of information. Sending the actual output uses at most $`N+1`$ values and only $`t\log_2 N`$ bits of information, optimal by the Markov chain through the message. Thus the minimum fixed alphabet and minimum information can have different witnesses.

For an unknown permutation, $d$ distinct noiseless training inputs leave a uniform posterior permutation among the remaining symbols under the uniform permutation prior. For $`d\lt N`$ even a stochastic prediction on each unseen row has expected overlap at most $`1/(N-d)`$. Total expected mean overlap is at most $`(d+1)/N`$. This gives the linear sample lower bound by averaging. A translation by a binary vector is recovered from one example since the input and output determine that vector. Individual exact menu costs therefore do not determine learning cost.

[Exact diagnostics](j20-check-transfer.py) check 1,092 empirical score cases with missing outputs, over- and underweight rows, all single-slot deletions and conditional variance bounds, plus seven-symbol posterior counts. [Lean](j20-check-transfer.lean) checks the deletion inequality, centering, exponent arithmetic and nested minimum comparison at trust zero with standard axioms. The martingale and model conversions are hand arguments. No general efficient optimizer, simultaneous multi-cut construction or priority claim.
