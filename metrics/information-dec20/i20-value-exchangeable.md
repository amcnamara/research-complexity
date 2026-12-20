# Exchangeable observations force a power loss below the critical state count

VALUE · `i20-value-general` · seat 3 · 20 December 2026. Follows [posterior thinning](i20-value-general.md) at `7f34f7a3f` and the [fixed subset tests](i20-value-boxes.md) at `0c2f2e4d5`.

## Test and result

Keep the [finite binary promise](i20-value.md#result-and-model), $N$ states, $K$ reports and optimal common-rule overlap $`\varepsilon`$. Impose no restriction on the target, the decoder or the number of observations. Suppose only that under the **uniform** prior the random posterior vector on the states given the first sensor observation is invariant in law under permutations of the states. Call this exchangeability. Then, for a numerical constant $`c\gt0`$,

```math
\varepsilon\ge \frac{c}{(NK)^{1/5}+K^{2/5}(1+\log K)} .
```

Thus $`N\le K^{3/2-a}`$ with fixed $`a\gt0`$ forces an exponent strictly below one half. For $`N\ge K(1+\log K)^5`$ the first term alone determines the order of this lower bound.

Exchangeability includes revealing the state, hiding it among independent uniform decoys with any state-independent law of list lengths, and uniform sampling without replacement. It persists under mixtures where the chosen experiment is tagged. Multiplicities are allowed. This test does not cover a table of sampled partitions after fixing that table unless its posterior law has the symmetry. An argument based only on unusually short lists or on the variation of posterior weights cannot evade the bound while retaining the symmetry.

## Uniform restriction lemma

Restrict the first sensor to any $m$ of the states with uniform prior on the restriction. Its posterior vector is still exchangeable. Indeed if $P$ was the original posterior, weight its law by $`(N/m)\sum_{x\ {\rm retained}}P_x`$ and normalize the retained entries by their sum. Both operations respect permutations within the subset. Rows of zero total weight disappear. The binary promise remains exact by restriction.

For any nonempty good sets $`G_x`$ on these $m$ states define

```math
q_y=\max_i\Pr(i\in G_X\mid Y=y),\qquad
u=\mathbb E q_Y+\mathbb E B_X(G_X^c).
```

The second term measures target misses. Any common rule has mean overlap at most $u$, by splitting each row inside and outside its good set. Thus $`u\ge1/\sqrt K`$ by the [sign rule](i20-value.md#universal-lower-estimate). Each label lies in at most $mu$ sets because the prior inclusion probability is at most the expected posterior maximum. In particular $`\mathbb E |G_X|\le Ku`$.

We prove $`K(m+K)u^5\ge2^{-30}`$. Set

```math
\lambda=1/(256 K u^2),\qquad \eta=16u/\lambda.
```

If $`u\gt\lambda^2/1024`$, then $`K^2u^5\gt2^{-26}`$ already. Otherwise $`\eta\le\lambda/64`$ and $`\lambda\le1/256`$. Test states with $`|G_x|\le8Ku`$. For each take a uniformly random subset $T$ of $`G_x`$ whose size is $`\lambda|G_x|`$ rounded up or down with probabilities giving that expectation. Each label has inclusion probability $`\lambda`$ within its own set. The demand for exact event answers averaged with the original uniform weights over tested states is at least $`\lambda(1-1/8-u)\ge\lambda/2`$. The test depends on $x$, and the answer function given the event works for every state.

### Why the posterior cannot concentrate on the hits

The set $`H_T=\{v:G_v\cap T\ne\varnothing\}`$ has cardinality at most $`m u(8\lambda K u+1)\le m/16`$. Fix the true tested state $x$ and the random test. Given $`X=x`$, the posterior vector still has a permutation-invariant law on the other $`m-1`$ entries, since conditioning tilts its law by $`mP_x`$. Condition further on $`P_x`$ and the unordered multiset of other weights. This leaves a uniform assignment of those weights to the other states. Restrict at this step only to shapes with all weights at most $`\eta`$. All observations with $`q_y\le\eta`$ meet this condition by nonemptiness of every good set. Conditioning directly on low $`q_y`$ might destroy uniform assignment.

The sum of peer weights in $`H_T`$ has conditional mean at most $`(m/16)/(m-1)\le1/8`$ and variance at most $`\eta`$. The latter follows by selecting a uniform subset of peers of the prescribed size, whose inclusion indicators have nonpositive pairwise covariance, and using $`\sum_v P_v^2\le\eta`$. For a single peer there is no variance. For $m=1$ no such small-weight shape exists. The true state adds at most $`\eta`$. Hence the chance of posterior mass greater than $1/2$ on $`H_T`$ and $`q_y\le\eta`$ is at most $`16\eta\le\lambda/4`$ by Chebyshev. This bound holds for each realized subset separately.

### Charging the rest

High $`q_y`$ observations cost at most $`u/\eta=\lambda/16`$ by Markov. The preceding bound leaves demand at least $`3\lambda/16`$ where the posterior misses $T$ with probability at least half. The posterior mass of the tested state is at most $`\eta`$. Multiply the nonnegative answer by twice the posterior miss probability and then drop the restrictions on this increased upper bound. Exactness in each missed state, followed by counting labels, gives

```math
\frac{3\lambda}{16}
\le2\eta\sum_{x\ {\rm tested}}\mathbb E_T
\sum_{v\notin H_T}\frac1m B_v(T)
\le 2\eta\lambda(mu)u=32mu^3 .
```

Indeed on a miss only labels in $`G_x\setminus G_v`$ contribute, each included with probability $`\lambda`$. Thus $`m K u^5\ge 3/2^{17}`$, more than needed.

## Recovering the worst-state conclusion

Take the [finite minimax witness](i20-value-general.md#the-posterior-sets) with its possibly nonuniform prior $`\pi`$ and $`G_x=\{i:f_{xi}\ge1/2\}`$. Under that prior the sum of the two costs defining $u$ is at most $`2\varepsilon`$. If $`\varepsilon\ge1/4`$ the theorem is immediate for small enough $c$. Otherwise the nonempty good sets carry at least half of the prior mass. Sort those states by decreasing prior mass $`p_1,p_2,\ldots`$. For each prefix of size $m$ with $`p_m\gt0`$, its uniform cost satisfies

```math
2^{-6}[K(m+K)]^{-1/5}\le u_m\le\frac{2\varepsilon}{m p_m}.
```

The upper bound uses nonnegativity. In particular, the observation term before normalizing the prefix is a sum over observations of maxima of nonnegative weighted columns. Replacing uniform weights by the original masses multiplies it by at least $`m p_m`$. No symmetry of the witness is needed.

Sum the resulting bounds for $`p_m`$. For $`m\le K`$ use the harmonic sum at most $`1+\log K`$ and $`m+K\le2K`$. For $`m\gt K`$ use $`m+K\le2m`$ and $`\sum_{m=1}^N m^{-4/5}\le5N^{1/5}`$. The sum of the prior masses is at least half, proving the stated result.

## Checks and boundary

```sh
python3.13 -B metrics/information-dec20/i20-value-exchangeable.py
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-value-exchangeable.lean)
```

The [exact checks](i20-value-exchangeable.py) passed 423 posterior shape and variance cases and 30 rounded subset laws, including repeated weights and zeros. [Lean 4.19.0](i20-value-exchangeable.lean) checks the covariance numerator, sum of squares and residual demand in scaled integers using `propext` and `Quot.sound`. The remainder is a handwritten proof. These are author checks with priority and independent verification separate.

In the [nested support question](i20-value-general.md#test-for-a-candidate-with-fewer-states), observing a true prefix and sampling only descendants changes the conditional law of the peer weights. Uniform permutation of all peers fails precisely at the variance step. A construction using such signals still has to answer events equal to the entire support of a group, as well as thinned events inside a single row.
