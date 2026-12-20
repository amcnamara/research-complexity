# Polynomial tables suffice for the one-half exponent

VALUE · `i20-value-size` · seat 3 · 20 December 2026 · [parent theorem](i20-value.md) at `cd41227be`, start `2f9f958fe`.

## Size bounds

Use the [parent model](i20-value.md#result-and-model). The same exponent $1/2$ holds with at most $`K^{11/2}`$ states and $`2K^{10}`$ observations for the first sensor. In fact these restrictions still allow worst-state overlap at most $`O((\log K)^3/\sqrt K)`$ against every common reporting rule. The construction is existential, with rational tables and exact advance answers. Neither the random choice of the tables nor any prior is part of the simulation promise.

Conversely, if a pair with $N$ states and $M$ observations has optimal overlap $`\varepsilon`$, then

```math
N\ge d\ge\varepsilon^{-2},\qquad
M\ge d+(\varepsilon^{-1}-1)^2,\qquad d=\mathop{\rm rank}(A).
```

Thus both counts must be at least $`K^{1-o(1)}`$ to reach the limiting power. These bounds leave the near-linear case open.

## Sampling the words and lists

Fix the same $`n\ge16`$, $`r=2^n`$, $`K=r^2`$, $`\delta=1/r`$ as in the parent proof. Draw $`N=r^{11}`$ independent uniform words of length $r$ on the report alphabet. Use their **indices** as states, even for coincident words. In state $j$ with word $x$ keep target $`(1-\delta)b_x+\delta U`$ using its empirical law and the uniform law. Reveal the state index with probability $`\delta`$. The remaining branch uses a fixed public table of $`R=r^9`$ independent trials, generated as follows.

For each trial draw $z$ uniformly in $`[K]`$ and a uniform permutation of the $N$ indices, independently of all words. Cut into successive ordered blocks of length $`m=1+\lfloor z/(4096nr)\rfloor`$ and put each leftover index in a separate block of size one. On the non-reveal branch choose a trial uniformly and show its index and the block containing the state. This identifies $z$ and the ordered words of the block, with no position marker. There are at most $`N+NR\le2K^{10}`$ observations.

### Exact answers survive sampling

For each event $T$ of density $`0\lt p\le1/2`$ apply the [list rule](i20-value.md#each-advance-event-is-exactly-reproducible) to full blocks, including exceptional overrides and the minimum active fraction. On leftover singletons return the actual empirical frequency. Denote the list-branch mean for index $j$ by $`g_{j,T}`$. We show that with probability greater than $3/4$ over the tables,

```math
|g_{j,T}-b_x(T)|\le 1/r^3\qquad\text{for all }j,T.
```

We use a bounded-average estimate. For independent variables in $[0,1]$, the probability their mean over $s$ terms differs from its expectation by at least $h$ is at most $`2\exp(-2sh^2)`$. Indeed each centered log moment generating function and its first derivative vanish at zero, and its second derivative is a tilted variance at most $1/4$ by comparison to the midpoint. Integrate twice and apply Markov at both signs of $4h$.

1. For each event the empirical distribution across the $N$ words of their hit counts is within TV $`r^{-4}/4`$ of the binomial law with parameters $r,p$, simultaneously except with probability at most $`2^{K+r+2}\exp(-r^3/8)`$. Apply the estimate to indicators and union bound over the report events and every subset of the $`r+1`$ hit counts.
2. Fix such a word table and one state index. For a single random trial, conditional on $z$, the probability of a leftover position is at most $`r/N`$. In a full block the hidden position is uniform and the other indices are sampled without replacement excluding the true index. Couple to independent draws from all indices. The chance of hitting the excluded index or any repeat is at most $`r^2/N`$ by the union bound. The independent count laws can then be coupled to ideal independent binomial counts with mismatch probability at most $`r\cdot r^{-4}/4`$ by matching the common mass in each coordinate. The rule reads only counts, their order and $z$. Its expectation thus differs from the ideal list-branch mean by at most $`(r+r^2)/N+r^{-3}/4`$. The ideal error is at most $`r^{-4}`$ by the parent proof.
3. For fixed state and event the answers across trials are independent in the table generation conditional on the words. Their average deviates from this conditional expectation by at most $`r^{-3}/4`$ simultaneously for all states and events except with probability at most $`2N2^K\exp(-r^3/8)`$. Both union bounds are below $1/8$ each since $`N=2^{11n}`$, $`K=r^2`$ and $`n\ge16`$. Adding the errors gives

```math
|g_{j,T}-b_x(T)|\le r^{-4}+(r+r^2)/N+1/(2r^3)\le r^{-3}.
```

On the tagged reveal use $`p+(r-1)(b_x(T)-g_{j,T})`$. The correction is bounded by $`1/r^2\le\min(p,1-p)`$ and the combined answer is exact. Complementing or using constants covers all remaining events.

### The posterior and the cost of identification

For a fixed table and uniform prior on indices, observing a trial and block makes the state uniform on that block. The sampling has preserved this fact exactly. The probability of hitting the true word's support is therefore at most the largest fraction of block members containing any one letter, averaged over the observed block. This is a bound on **all** common decoders at once.

Take expectations over the tables for this last quantity. Conditional on the partition, a full block consists of independent uniform words since its indices are distinct. The [parent occupancy estimate](i20-value.md#every-reusable-rule-has-small-overlap) applies to each full block. A leftover costs at most one. Thus the expected bound in the list branch is at most

```math
H=\frac rN+(\log K+e-1)\frac{4096n}{r}(1+\log K).
```

In particular the chance of a tagged reveal is $`1/r`$. List sizes of one from the original choice of $z$ have probability at most $`4096n/r`$ and are already included in the harmonic estimate. The new leftovers add at most $`r/N`$. With probability at least $3/4$ the list bound is at most $4H$ by Markov. Choose a table satisfying this and the strengthened event estimate together. Counting the reveal and target smoothing gives overlap at most $`2/r+4H`$ for every decoder in some state. Pad with unused reports between powers of four as in the parent proof.

## A necessary rank and codimension

The following application of the [Kadets–Snobar projection theorem, Theorem 56 in these notes](https://web.math.princeton.edu/~naor/homepage%20files/localban.pdf#page=59) uses only finite-dimensional real spaces. A subspace of dimension $d$ admits a linear projection onto it of operator norm at most $`\sqrt d`$. We include the required cases below.

Write $E$ for the row space of $A$ in $`\ell_1^M`$. The event promise implies $`\|cB\|_1\le\|cA\|_1`$ for any signed row $c$. Indeed maximize the pairing with a sign vector on reports, then pull back that sign vector using the promised event function doubled and shifted by minus one. Thus the map $`cA\mapsto cB`$ is well-defined and contractive on $E$. This is the norm form of [binary comparison](../decision-comparison/dc-priority.md#binary-comparisons-and-one-common-rule). It does not by itself give a positive extension.

Project onto $E$ and apply the contraction. Each unit coordinate vector maps to a signed row of norm at most the projection norm $C$. The resulting matrix sends $A$ exactly to $B$. Using positive parts divided by $C$ and filling remaining row mass gives a common stochastic rule dominating $`B/C`$ after observation averaging. Hence $`\varepsilon\ge1/C`$.

One projection costs at most $`\sqrt d`$. Alternatively project in $`\ell_\infty^M`$ onto the annihilator of $E$, of dimension $`M-d`$. The identity minus the transpose of this projection maps onto $E$ and fixes it, at cost at most $`1+\sqrt{M-d}`$. This proves both inequalities.

For completeness, represent a subspace of dimension $s$ by vectors with coordinates $`v_i^\top x`$ where the $`v_i`$ span $`\mathbb R^s`$. Ignore identically zero coordinates. Dimension zero uses the zero map.

* In the supremum norm maximize $`\det G`$, $`G=\sum_i p_i v_i v_i^\top`$, over probability vectors. The optimum is nonsingular. Differentiating the log determinant toward each vertex gives $`v_i^\top G^{-1}v_i\le s`$. Map input $y$ to the subspace with $`x=G^{-1}\sum_i p_i v_i y_i`$. This fixes the subspace and Cauchy–Schwarz with weights $`p_i`$ bounds each output by $`\sqrt{s}\|y\|_\infty`$.
* In the sum norm minimize $`\det G`$, $`G=\sum_i v_i v_i^\top/p_i`$, over positive probabilities. The smallest eigenvalue is bounded below by that of $`\sum_i v_i v_i^\top`$, while the largest diverges on approach to the boundary. At the interior minimum the values $`v_i^\top G^{-1}v_i/p_i^2`$ coincide by differentiation and their probability average is $s$ by the trace. Use $`x=G^{-1}\sum_i v_i y_i/p_i`$. This again fixes the subspace. On coordinate input $j$ the sum of absolute output entries is at most $`(\sum_i (v_i^\top G^{-1}v_j)^2/(p_i p_j^2))^{1/2}=\sqrt{s}`$ by weighted Cauchy–Schwarz. This bounds the operator norm.

## Checks

```sh
python3.13 -B metrics/information-dec20/i20-value-size.py
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-value-size.lean)
```

[Lean 4.19.0](i20-value-size.lean) verifies the combined error budget and both union exponents in integer units with `propext`, `Classical.choice` and `Quot.sound`. [Exact Python](i20-value-size.py) verifies the permutation law on 27 small sizes and 280 entries of the projection construction on erasure examples. The probability argument and matrix inequalities are handwritten. These are author checks, with independent review and novelty separate. The local archive search on Lewis weights yielded no applicable sampling result. The projection step uses the standard theorem above, with a direct derivation here.
