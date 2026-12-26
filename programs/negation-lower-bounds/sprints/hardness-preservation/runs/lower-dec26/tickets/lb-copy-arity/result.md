# Logarithmic span permits polynomial cost exactly at logarithmic sides

**COPY · candidate for [copies](../../../../../../OBLIGATIONS.md).** None of the superlogarithmic sides in the question permit polynomial size. For the fixed three-slot sparse matching seed, the candidate size at every $`h/\log N\to\infty`$ and span $`d=O(\log N)`$ is $`2^{\Theta(h)}`$, even with unrestricted arity and repeated wires. This includes arbitrarily slow divergence through $`h=O((\log N)^2)`$. The argument obtains a lower bound directly on shared circuits. It gives no increase in the ordinary NOT budget for HALF-CLIQUE or K3.

## The quantifiers

Let $`N=\binom v2`$ be the number of independent HC edge inputs. At side $h$ use the [same concrete host](https://github.com/amcnamara/research-complexity/blob/74d685c58e31624a46f45dc356dffe8ad86e27b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/matching.md#the-same-graphs-in-three-slots), fixed independently of circuits and coins. For each left vertex there are three slots. Each valid slot names one neighbor, and the input bit says whether that edge is present. All subsets of edges are legal. Require a perfect matching, or equivalently one flagged choice per row with distinct partners. Ignore invalid slots and up to two trailing bits. The proof uses a new set of test subgraphs **inside this host**. It does not ascribe the result to every degree-three graph or every abstract witness of a Boolean hardness theorem.

A gate reads an arbitrary finite list of bits. It is increasing, zero below list weight $a$, one above $`a+d`$, and otherwise arbitrary subject to monotonicity. The threshold $a$ may vary by gate. Count positions with multiplicity. Charge one per gate, including binary AND and OR. Wires, fan-out, constants and descriptions are free. Allow nonuniform redesign, arbitrary depth and unrestricted sharing. Require one answer on the entire cube.

**Claim.** There are absolute $`\delta,c\gt0`$ such that for all sufficiently large $h$ and $`d\le\delta h`$, the number of gates $s$ satisfies

```math
\log_2(s+2)\ge c h .
\qquad (18)
```

The same holds for input-independent finite mixtures with pointwise success at least $`2/3`$ and both caps on every draw. The constants are existential and can be extremely small.

The [deterministic proof](descent.md) excludes a sequence $`h\to\infty`$ with $`d=o(h)`$ and $`\log(s+2)=o(h)`$ simultaneously. If the uniform claim failed, take $`\delta=c=1/j`$ and choose a strictly increasing counterexample side for each $j$, giving exactly that sequence. For mixtures take the majority of $`O(h+1)`$ independent samples. The error per input is exponentially small in the number of samples by the bounded independent trials inequality. A sufficiently large constant makes the sum over at most $`2^{3h+2}`$ inputs less than one. Thus one fixed list gives a correct deterministic circuit. Its final majority is a threshold of span zero. The extra factor $`O(h+1)`$ in size is absorbed after reducing $c$.

Conversely a positive DNF with at most $`3^h`$ terms of length $h$ lists every valid choice of distinct partners. It accepts all supersets of every such choice, handling rows with several flags. This proves the upper bound for $`h=O(\log N)`$. For any side schedule with unbounded $`h/\log N`$, take a subsequence with that ratio tending to infinity. Equation (18) defeats every fixed polynomial there, so even an oscillating schedule has an eventual polynomial bound exactly when $`h=O(\log N)`$.

## Why large arity does not help

[The prior simulation](https://github.com/amcnamara/research-complexity/blob/74d685c58e31624a46f45dc356dffe8ad86e27b7/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-matching/result.md#the-size-and-arity-bounds) paid for a list of possible deleted signals of length $d$. At unrestricted arity the resulting necessary condition $`(d+1)\log(s+h+2)=\Omega(h)`$ left the interval in this question unresolved. [Independent CHECK](https://github.com/amcnamara/research-complexity/blob/01f6f80267d0ba1bcd032cc0aaf2542df618e51e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-matching/review.md) covers the earlier inequalities. The following argument needs its own review.

1. [Couple the two words](coupling.md) by a near matching. Use a permutation on the first side, an index on the second, and two parallel colors per move. One side's small set of queried coordinates usually leaves the unmatched pigeon movable. The two words also have correlation bounded away from one for arbitrary statistics.
2. [Charge movement](concentration.md) at the earliest gate with separated witnesses. If an incoming bit is on in a positive witness and off in a negative one, each of the two individual probes must fail. The correlation bound then forces a positive increase in its mean proportional to the probability of differing from a fixed bit. Summing with multiplicities puts the two laws within expected distance $`10d`$ of one common pattern on distinct signals.
3. [Handle many simultaneous flags](ball.md) with one filter for extra flags and another for missing flags. Around a given pattern, any increasing function can be tested by a bounded number of Boolean layers on real comparisons. The real scores are prepared before the pattern is known. A list of partitions ensures the typical witnesses on both sides share a part.
4. [Fit the new word test](host.md) in the original graph. [Certify the formula positions](certificates.md) by summing squared errors across disjoint parts. There can be exponentially many possible reference patterns. The number of partitions and positions is subexponential.
5. [Return to an earlier gate](descent.md#the-bounded-number-of-boolean-levels) with the full density guarantee after at most eight local Boolean levels. The density loss never compounds down the original DAG. This contradicts the earliest gate choice.

## Decision for the sprint

For $`h/\log N\to\infty`$ and $`h\le\lfloor v/24\rfloor`$, [the selector and adverse rank](transfers.md#recovery-using-the-order-and-range-only) now meet at $`q=\log(N/h)+O(1)`$ for guaranteed polynomial recovery from order and range alone. The upper obstruction prices any number of nested comparisons in polynomial total size. One projected comparison suffices on the other side of the constant window. A way forward would have to use information beyond that rank promise, for example a common small implementation that makes the adverse transcript impossible.

[The signed comparison](transfers.md#actual-signed-computations) separately extends the existing lower scale to binary increasing real gates with freely thresholded multislice inputs and threshold branches when the span is a small fraction of $`\min\{v,N/2^q\}`$. It does not resolve the constant window for ordinary NOTs. See [sources, checks and review priorities](verification.md).
