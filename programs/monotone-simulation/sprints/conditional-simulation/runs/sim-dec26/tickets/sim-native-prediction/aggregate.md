# A sufficient test using the total number of successful predictions

The [counterexample](ranks.md) uses high words where only one output needs to break. For the one-weight application one can ask for **total** success on a much smaller set of words. The number of tests pointing to the same position or the same input is unrestricted. Every passing occurrence is charged. A local counting argument gives the desired deficit, and [the cyclic comparisons satisfy this test](neighbors.md) despite their failure of the per-label hypothesis.

## Model and scope

Use $`P=\Theta(k^2)`$ independent fair bits, an increasing vector of arity at most $k$ per output and mass $`c_0+2|x|`$ everywhere. Hold one conjunction of required positions fixed. On any restriction a high word satisfies the conjunction. A present free label is pivotal for position $g$ if its deletion breaks $g$. Write $`r_g`$ for the number of such labels and call $g$ large at cutoff $r$ when $`r_g\ge r`$. A label breaking at least one large required position counts once in the number of distinct such labels.

Let $`F\to\infty`$, $`0\lt r\le k`$, $`0\lt t\le1`$ with $`tr\to\infty`$. For every sequence of restrictions fixing $`o(P)`$ inputs require the following for large $k$, with the displayed constants independent of the restriction. Use the **original** $P,k$ as reference sizes.

* Each free label $i$ may have a finite list of tests. Each test reads at most $`dk`$ bits of a noisy word $Y$ adaptively, for a fixed $d$. Each test is assigned a conjunction of required positions whose combined support has size at most $`uk`$, for fixed $u$. The tests may depend on the restriction. The only observations during a test are bits of $Y$.
* On a fair word $Y$, the **expected total** number of passing tests over all labels is at most $`PB`$. For some fixed $`\gamma\gt0`$,

```math
\frac{B\sqrt k}{r\sqrt t}\le \exp(-\gamma F). \qquad (6)
```

* Given a high word $x$ with at least $`P/32`$ distinct labels breaking large required positions, mark each free bit independently with probability $t$ and replace the marked bits at random by fresh fair bits to give $Y$. Call the marked set $J$. A test scores if it passes on $Y$ and its own conjunction is high at $x$ with at least $`tr/2`$ present pivots from $J$. Require an expected total score of at least $`\beta P`$ for a fixed $`\beta\gt0`$. This last count is for the proof. It is not information given to the test.

One sufficient way to obtain the score is to identify $`\delta P`$ test occurrences at $x$, each containing a large position and each passing with probability at least a fixed $`\rho\gt0`$. The live pivot count for such a position is below $`tr/2`$ with probability at most $`\exp(-tr/8)`$ by the binomial lower tail. All the other required positions are high at $x$, so every one of those pivots also breaks the test's conjunction. By a union bound and linearity of expectation, $`\beta=\delta\rho/2`$ suffices eventually. Independence of the passing events is unnecessary.

**Conclusion.** Under these hypotheses the probability of a high word with at least $`P/16`$ distinct labels breaking positions large at cutoff $`2r`$ is at most $`\exp(-\Omega((P/k)F))`$.

## Fair score and its decomposition

Let $`Z(x)`$ be the expected total score at $x$, defined on the entire free cube by testing only the individual conjunctions, without checking global acceptance. If $X$ is fair, then $Y$ is fair independently of $J$. Given $Y,J$, the marked bits in $X$ are fresh fair bits and all its others are fixed. For each passing test its conjunction on this subcube is an increasing Boolean function on at most $l$ bits, where $l$ counts the marked bits in its support.

The expected number of present pivots for that conjunction at acceptance, counting zero on failure, is at most $`\sqrt l`$. Indeed, it is half the total influence, equal to the covariance of the conjunction with the sum of the $l$ independent signs. Use Cauchy. Conditional on $Y$ alone, $`\mathbb E l\le tuk`$ for each passing test. Concavity, Markov and (6) give

```math
\mathbb E_U Z\le PB\,\frac{2\sqrt{tuk}}{tr}
\le 2\sqrt u\,P\exp(-\gamma F). \qquad (7)
```

Furthermore $Z$ is a nonnegative linear combination of indicators of cylinders fixing at most $`w=\lceil(d+u)k\rceil`$ free labels each. To check this, fix the noise and an accepting query path of one test. Occurrence of that path depends on at most $`dk`$ original bits. The conjunction and its live pivots depend on at most $`uk`$ more. Enumerate values on this union, then sum over paths, tests and noise with their nonnegative coefficients. There is no bound on the number of terms. The width bound applies to each term separately.

## Iterating the count

Write $E$ for the event in the conclusion, viewed always on the original cube. Its words keep sufficiently many large pivots under any $`o(P)`$ compatible fixes. In fact if $h$ labels are fixed, an unfixed pivotal label retains its status for each same position at that word. A position dropping from at least $`2r`$ pivots to fewer than $r$ loses more pivots than it retains. Across all positions the sum of losses is at most $`2h`$ by conservation. So at most $h$ originally counted labels are fixed and at most $`2h`$ additional labels can lose their last large position. There are at least $`P/16-3h\ge P/32`$ remaining for $`h=o(P)`$.

For a restriction $\sigma$ write $`p_\sigma`$ for the conditional fair mass of $E$. In the current subcube write $`Z=\sum_C w_C\mathbf1_C`$ using the cylinders just described. Each compatible $C$ gives a restriction $`\sigma C`$. Thus

```math
\begin{aligned}
\beta P p_\sigma
&\le\mathbb E_U[\mathbf1_E Z]
=\sum_C w_C U(C) p_{\sigma C}\\[0pt]
&\le 2\sqrt u\,P\exp(-\gamma F)
\max_C p_{\sigma C}.
\end{aligned} \qquad (8)
```

An empty sum forces $`p_\sigma=0`$. For large $k$ the factor after division by $`\beta P`$ is at most $`\exp(-\gamma F/2)`$. This argument iterates the **whole score**. It never compares the individual uniform and conditional derivative sums via a pattern-density parameter.

Suppose along a subsequence $`D=-\ln\Pr[E]=o((P/k)F)`$. Set

```math
H=\left\lceil\frac{4(D+1)}{\gamma F}\right\rceil=o(P/k).
```

All restrictions encountered up to depth $H$ use at most $`Hw=o(P)`$ bits. The test hypotheses apply uniformly there. Otherwise a sequence of failing restrictions of these sizes, extended by empty restrictions off the failing subsequence, contradicts the hypothesis. Iterating (8) with final mass bounded by one gives $`D\ge H\gamma F/2\gt D`$. This proves the conclusion.

## All pivotal words at the placement scale

Let $`F=\sqrt{\ln k/\ln\ln k}`$ and $`r=k\exp(-cF)`$ for fixed $`c\gt0`$. For a high word with $`P/8`$ distinct pivotal labels, either the preceding conclusion applies or at least $`P/16`$ labels break requirements with at most $`2r`$ pivots. For this second family apply [the deletion estimate (7) at 09b86a498](https://github.com/amcnamara/research-complexity/blob/09b86a49884e4ee60cafe6a4fef7c6a65fe08d17/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-deficit/deletions.md) with $`L=\exp(cF)/2`$. Its log deficit is $`\Omega((P/k)F)`$, since $`F/\ln\ln P\to\infty`$. The union preserves this order. With $`t=1/(32a)`$, [the earlier condition (12)](https://github.com/amcnamara/research-complexity/blob/09b86a49884e4ee60cafe6a4fef7c6a65fe08d17/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-deficit/overlap.md) implies (6) whenever $`c\lt\eta/4`$ and $k$ is sufficiently large.

There is a simpler variant when a large-position cutoff is unnecessary. If the score guarantee instead holds at every high word with $`P/32`$ pivotal labels of any type, apply (8) directly to the full event at $`P/8`$. Only the $h$ fixed labels themselves can then be lost. [The cyclic example](neighbors.md) satisfies this stronger score guarantee.
