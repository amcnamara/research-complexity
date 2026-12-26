# What the negative example costs

## Even growing query budgets have a loss

In [the projection argument](patterns.md#many-partial-majority-observations) take a width multiplier $`a\ge1`$, possibly growing. There are fixed $`K,c\gt0`$ such that

```math
C_a\le 2\exp(K a),\qquad 1\le a\le c s^{1/4}. \qquad (14)
```

Indeed $`\sum_e|a_e|\le C' a s^{3/2}`$ with $`C'`$ fixed. Choose $c$ so that $`3C'c\lt(\ln 2)/2`$. The tail bound after (13) then stays below one for every such $a$ at large $s$. The exponents for observed left bits and observed vertex bits are each at most a fixed multiple of $a$, since $`k/b,k/n`$ are bounded.

Thus **every** nonnegative linear combination $Z$ of width at most $`ak`$ pattern indicators that takes value at least $`\beta P`$ on the high words with $`P/8`$ large pivotal labels satisfies

```math
\mathbb E_U Z\ge \frac{\beta P}{10}e^{-Ka}.
```

Here the large cutoff is at most $`b/3`$ as in [the example](construction.md#what-suffices-for-an-obstruction). In particular for the noisy test model with $`a=\max(1,d+u)`$ within (14),

```math
\frac{B\sqrt k}{r\sqrt t}\ge
\frac{\beta}{20\sqrt u}\exp(-Ka). \qquad (15)
```

At $`F=\sqrt{\ln k/\ln\ln k}`$ this rules out the target $`\exp(-\gamma F)`$ even for $`a=o(F)`$ and fixed positive $`\beta,\gamma`$. More generally, an iteration that pays the full $`ak`$ fixed labels for such a score can gain at most $`Ka+\ln 10`$ in the logarithm of the ratio of its guaranteed value to its fair mean on the initial cube. One cannot infer a gain growing faster than the width multiplier from the local mass law. The argument does not bound the performance of an iteration exploiting cheaper individual terms or more information than the total score.

## The actual deficit is still large

Let $E$ be the high event on the full cube with at least $`P/8`$ distinct present pivotal labels. Then in the same counterexample

```math
-\ln U(E)=\Theta((P/k)\ln k). \qquad (16)
```

For the lower bound on the deficit, use [the random-order count for short certificates in blocks](https://github.com/amcnamara/research-complexity/blob/549e5a48a31a0f929469b7f3e20dc6e808f6a555/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-substitutions/single.md#short-certificates-in-blocks). Keep each left and vertex block separate. Group the $s$ separate majority blocks belonging to one left block into one group of size $`s^2`$. Every group has size $`\Theta(k)`$ with fixed constants. Every required position uses at most $`2D+2`$ groups. To see the count directly, generate the word by independent permutations within groups and independent fair binomial prefix lengths. Conditional on a word in $E$, the expected number of groups whose last present bit is pivotal is $`\Omega(P/k)`$, since each pivotal bit has probability at least the reciprocal group size. Reveal the lengths in random group order, with permutations public. In each such group choose a broken position in advance of the order. With probability at least $`1/(2D+2)`$ its other groups all precede it. The length is then the least one compatible with a high completion, since one step down breaks that position. The number of groups is $`\Theta(P/k)`$, so with constant probability $`\Omega(P/k)`$ predictions are exact. Unconditionally each has conditional success probability $`O(1/\sqrt k)`$ given the past. A union bound over at most $`2^{O(P/k)}`$ subsets of steps gives the result.

Conversely give every left block count exactly $`r_{s-1}`$, put every vertex's plus block high and minus block low in [the two intervals](construction.md#one-fixed-vector-and-one-fixed-witness), and give each row at the top index low majority. There are no other requirements on the counts. Then the left thresholds ensure acceptance, and every top row has $`H_e=1`$ and $`M_e=0`$, hence all present left bits are pivotal. This costs $`\exp(-O(b\ln b))`$ in fair probability by the central layers, the constant interval masses and $b$ independent majority conditions. This proves (16).

The random-order proof exposes an unbounded number of previous groups when predicting a length. That distinction matters here. The example blocks a deduction of the local total score from conservation while retaining the desired deficit.

## A boundary within the simpler family

The [specific two-count lists](partners.md#test-lists-and-cost) can fail on a deterministic list of permutations even though **other lists meet the full criterion on that same vector**. Split each side into halves. At the middle index $`j_*=\lfloor s/2\rfloor`$ match like halves. At every other index match opposite halves. Independently within the two opposite pairs of halves choose permutations so that each top $h$ list, omitting the middle index, has the empty rectangle estimate on its own pair of halves with a constant in place of $C$. Here $`h\ge2`$ is dyadic. This is possible by the same random argument as (1), since at least $`h/2`$ permutations remain and one can double the constant. The global estimate (1) fails on like halves for large dyadic $`h\lt s/2`$.

Take all counts in the first left half equal to $`r_{j_*}`$, all counts in the first right half zero, and every other block full. All positions are high and only the first left half contributes pivots. More than $`P/32`$ labels are pivotal for large $s$. Only the middle requirements can score. For each middle edge with pivots, the second checked left block in the specified pair lists must be in the other half and is full. In the reverse orientation the first checked block of this edge is empty. Such a count needs $`\Omega(b)`$ resamplings to pass, while the mean number is $`w^2`$. The probability is exponentially small in $b$ by a binomial tail. There are only polynomially many copies. The specified lists have total expected score $`o(P)`$ there.

To repair them, add $b$ single-count copies for the middle rank per kept block in both orientations, and run the band tests separately on opposite pairs of halves with the middle index omitted. The extra cost divided by $P$ is $`O(w/s)`$. If at least $`b/128`$ active blocks are at top or middle indices together, those single checks suffice. Otherwise one opposite pair contains at least $`b/256`$ remaining active blocks on the selected side. Use (3) within that pair with $`b/2`$ blocks per side and thresholds in the two summable band bounds reduced by a constant factor if necessary. The same copies suffice and (2) is preserved. This isolates a failure of particular lists from the [failure of every permitted score](construction.md) in the larger class.
