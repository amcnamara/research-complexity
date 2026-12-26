# A conservative vector that defeats all the local score tests

There is an increasing vector of mass $`2|x|`$ on the full $P$-bit cube, arity at most $k$ per output, with $`P=\Theta(k^2)`$, and one fixed conjunction of its outputs for which **the [total score condition](https://github.com/amcnamara/research-complexity/blob/484875f2ea37ef055d773ecb92c37fc5cf9133d7/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-prediction/aggregate.md#model-and-scope) fails**. The empty restriction suffices. The obstruction works for every fixed query and support multiplier, arbitrary adaptive observations, arbitrary multiplicities and every noise rate. In the large-position version take any $`0\lt r\le b/3`$ below, in particular any $`r=o(k)`$. In the version requiring the score on all high words with many pivotal labels it works at every positive cutoff. It excludes every gain tending to infinity in the exponent of the cost condition.

The construction still uses systems of unrelated permutations. It has **additional comparisons** between sorting and the required OR. [Single ORs on corresponding ranks](partners.md) behave differently for random matchings. The negative result is about a consequence of conservation alone.

## What suffices for an obstruction

Write $U$ for the fair law. We construct a law $\mu$ on high words with the following properties.

1. With probability at least $`1/5`$ at least $`P/8`$ distinct labels are pivotal at requirements with at least $`b/3`$ present pivots each, where $`b=\Theta(k)`$.
2. For every fixed $`a\gt0`$ there is a constant $`C_a`$ such that, on every set of at most $`ak`$ coordinates, the probability of each pattern under $\mu$ is at most $`C_a`$ times its fair probability.

Here and below a pivotal label is a present input whose deletion makes a required output low. Apply these properties to tests with at most $`dk`$ queries per path of the noisy word, assigned conjunctions of combined support at most $`uk`$, and expected fair number passing at most $PB$. Let $`0\lt t\le1`$ be the marking rate. Marked bits are replaced by fresh fair bits. A passing test scores when its conjunction is true on the original input and has at least $`tr/2`$ marked present pivots.

The expected total score $`Z(x)`$ on original word $x$ is a nonnegative linear combination of pattern indicators of width at most $`(d+u)k`$. Indeed, fix the test randomness, mask, fresh values and a passing path. Inspect the original bits on this path and in the support of its assigned conjunction. These suffice to decide whether this path scores. Sum indicators of all scoring assignments there and average. Compute $Z$ without inserting any check of the global high event.

On a fair original word, conditional on the observed word and mask, the original marked bits are fair. With $l$ marked bits in the support, the expected number of present marked pivots at acceptance, zero on rejection, is at most $`\sqrt l`$. It equals the covariance of the conjunction with the sum of the $l$ signs by monotonicity. The mask is independent of the observation, so for each passing path the conditional mean of $l$ is at most $`tuk`$. Thus by Markov and concavity, as in [the fair score bound](https://github.com/amcnamara/research-complexity/blob/484875f2ea37ef055d773ecb92c37fc5cf9133d7/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-prediction/aggregate.md#fair-score-and-its-decomposition), a guarantee of $`\beta P`$ implies

```math
\frac{\beta P}{5}
\le \mathbb E_\mu Z
\le C_{d+u}\mathbb E_U Z
\le 2C_{d+u}\sqrt u\,P\,\frac{B\sqrt k}{r\sqrt t}. \qquad (5)
```

This rules out a vanishing ratio. In fact the same comparison works for **any** nonnegative linear combination of bounded-width pattern indicators. The upper bound on the fair score does not need independence between tests.

## Blocks and incidence

Take an odd integer $`s\to\infty`$. Use fixed constants and dimensions

```math
D=16,\quad n=(2^{D+6}s)^2,\quad b=8Dn,\quad
k=b+2Dn+s .
```

* There are $b$ left blocks of $b$ bits, indexed by $p$. The middle $s$ ranks are $`r_j=b/2-(s-1)/2+j`$ for $`0\le j\lt s`$.
* For each row $`e=(p,j)`$ there is a separate block of $s$ bits. Its majority bit is $`M_e`$.
* There are $D$ disjoint parts of $b$ vertices each. Each vertex $v$ carries **two** blocks of $n$ bits, called plus and minus.

Thus $`P=b^2+bs^2+2Dbn\lt4b^2/3`$. All these labels are distinct.

For each part and each index $j$ match the left blocks bijectively to the vertices of that part. Let $`N(e)`$ be the $D$ matched vertices. A vertex occurs in exactly $s$ rows. Choose the permutations so that any nonempty set $I$ of at most $`L=\lfloor s^{7/4}\rfloor`$ rows contains a row with **two** vertices occurring only once within $I$.

To see existence, use independent uniform permutations. If $m$ rows violate the condition, at most $m$ incident vertices have multiplicity one, and at most $`(D+1)m/2\le 9m`$ vertices occur in total. For chosen rows and a covering set of $`9m`$ vertices the probability is at most $`(9m/b)^{Dm}`$. This uses sampling without replacement within a part and index, then independence between them. For $`1\le m\le L`$ the probability of any such cover is at most

```math
\binom{bs}{m}\binom{Db}{9m}(9m/b)^{Dm}
\le \left(C s(m/b)^6\right)^m
\le (C' s^{-1/2})^m . \qquad (6)
```

Sum over $m$. Fix a successful list nonuniformly. This estimate and [the rectangle estimate](partners.md#vector-and-deterministic-hypothesis) can even hold simultaneously on every part by a union bound.

## One fixed vector and one fixed witness

Sort every block into increasing threshold functions of its count, with threshold indices starting at one. For a vertex consider a promise on which its plus block has high count and its minus block has low count, or conversely. Here high and low are the intervals

```math
n/2+[\sqrt n/16,\sqrt n/8],\qquad
n/2-[\sqrt n/16,\sqrt n/8].
```

On this promise let $`Z_v\in\{1,-1\}`$ be the sign of the high block, and $`H_e=\prod_{v\in N(e)} Z_v`$. We need a wire $`A_e`$ which equals one when $`H_e=-1`$ and zero otherwise on the promise. Take an OR over the $`2^{D-1}`$ sign assignments with product minus one, each term the AND of a threshold wire from the indicated block of each vertex. Always take **fresh rank wires** from the interval

```math
[n/2,\ n/2+2^D s-1] .
```

These wires all give the desired high or low indications on the promise. There are enough even counting every occurrence at a vertex over its $s$ rows. The two signs use separate blocks, with no input inversions.

For every row require the one output

```math
g_e = [\text{left count at }p\ge r_j]\ \lor\ (M_e\lor A_e). \qquad (7)
```

Each binary gate of the formula including (7) is a comparison. Pass the desired AND or OR forward, storing the other result as a final output. Store the last result and all unused wires too. Each left rank and majority wire is used only once. Finally duplicate this whole vector. Only one copy of each $`g_e`$ is required.

Consequently on the **entire cube**, without any promise, this is an increasing vector with $`2P`$ outputs and mass $`2|x|`$. Sorting preserves count and each comparison uses two wires and returns two with the same sum. Every output lies within a single block or a single row's union of at most $k$ inputs. All outputs change between the extreme words. In binary positive gates, with wires and duplication by fan-out free, one shared realization costs at most

```math
2(b^3+bs^3+2Dbn^2)+2bs(D\,2^{D-1}+1)=O(k^3). \qquad (8)
```

The first term uses at most two gates per prefix threshold table entry. Each row needs $`2^{D-1}(D-1)`$ internal ANDs, $`2^{D-1}-1`$ combining ORs and two more ORs, with both comparison outputs charged. The auxiliary distribution below is only a way to test the fixed vector.

## A distribution on simultaneous successes

Independently sample left blocks from the fair law conditioned to lie in the middle $s$ ranks. Let $`J_p`$ be the unique index of the sampled count. Independently choose fair signs $`Z_v`$. Given them sample vertex blocks independently from the fair law conditioned to the indicated high and low intervals. For row $`e=(p,j)`$ set

```math
\sigma_e=\begin{cases}
-1 & j=J_p,\\[0pt]
1 & j\ne J_p .
\end{cases}
```

Independently given the indices and signs, sample each separate row block fairly conditioned on

```math
2M_e-1=\sigma_e H_e. \qquad (9)
```

For $`j\ne J_p`$ one of $`M_e,A_e`$ is always one. For $`j=J_p`$ the left threshold itself is one. All words are high. When $`H_{(p,J_p)}=1`$, both other inputs at the selected rank are zero, so every present left bit there breaks the same requirement. This happens with probability $`1/2`$ per left block. No independence across left blocks is needed. The expected fraction is $`1/2`$, so with probability at least $`1/5`$ the fraction is at least $`3/8`$. Each contributes at least $`4b/9`$ distinct labels for large $s$. The product $`(3b/8)(4b/9)=b^2/6`$ exceeds $`P/8`$. This proves property 1.

[The projection proof](patterns.md) proves property 2 uniformly over all bit patterns, completing (5). The argument depends on the signs only in the distribution and in analyzing the positive sorted wires. The gate graph, designated positions and supports are common to all words.
