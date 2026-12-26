# NATIVE · conservation and local prediction

**Candidate for [native](../../../../../../OBLIGATIONS.md). No.** The slope-two conservation law does not provide [the adaptive local tests at 09b86a498](https://github.com/amcnamara/research-complexity/blob/09b86a49884e4ee60cafe6a4fef7c6a65fe08d17/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-deficit/prediction.md). A second test, which sums successes on words with **many** pivotal labels, suffices for the desired deficit and succeeds on the separating family. Whether conservation provides that second test in general remains open.

## The separation

Let $`P=\Theta(k^2)`$ and take one increasing vector, with at most $k$ essential inputs per output and mass $`2|x|`$ on the full cube. Keep one fixed conjunction of required outputs. In [the construction](ranks.md) each of two sides consists of $b$ blocks of length $b$, with $`k=2b`$ and $`b=4s^2`$. Sort each block, then compare ranks on cyclic matchings of the two sides. Duplicate the entire result. The shared map uses at most $`4b^3+2bs`$ positive binary gates. Only one copy of each compared OR is required.

For each of $s$ possible ranks of one left label, there is a high family on which it breaks a different required position. Each such position has $`\Omega(k)`$ simultaneous present pivots. Its second block differs for each rank. One collection with combined support at most $`uk`$ can include at most $`4u`$ of these positions.

A test may read $`dk`$ bits of a word obtained by independently resampling each free input with probability $`t=1/(32a)`$. For every accepting path the probability under the relevant noisy high family is at most $`O(\exp(12d)/\sqrt t)`$ times its probability under fair bits. This counts adaptive probes anywhere, including outside the blocks of the selected position. The same tests have to serve **all** high words for that label. For fixed $`d,u`$ and positive constant success probability, even after allowing a fixed exceptional set of $`o(P)`$ labels, [the necessary average number passing](ranks.md#summing-the-costs-of-all-tests) over fair words and uniform free labels satisfies

```math
B=\Omega_{d,u,\beta}(\sqrt{k/a}),\qquad
\ln(k/a)-2\ln B\le O_{d,u,\beta}(1).
```

[Noisy count tests](ranks.md#sharp-upper-cost-and-the-role-of-restrictions) attain this order at constant success probability. In particular no choice of $`1\le a\le k`$ supplies the required gap $`\eta\sqrt{\ln k/\ln\ln k}`$ for fixed $`\eta\gt0`$. The lower bound already holds on the empty restriction and survives arbitrary fixes of up to $s$ bits per block. Biased fixes totaling $`o(P)`$ can make prediction cheap. The original hypothesis has to hold after **every** sequence of such small restrictions.

## What still suffices

The lower bound uses separate high families for individual positions. The [actual log deficit](ranks.md#the-true-simultaneous-deficit) of acceptance with at least $`P/8`$ distinct pivotal present labels on this cube is $`\Theta((P/k)\ln k)`$. It follows directly by conditioning on the counts of one side and counting exact hits on the other.

[The total score test](aggregate.md) offers a different route. Write $`F=\sqrt{\ln k/\ln\ln k}`$, take a cutoff $`r=k\exp(-cF)`$ for fixed $`c\gt0`$ and use noise with $`tr\to\infty`$. On every restriction fixing $`o(P)`$ bits ask for at least $`\beta P`$ expected successes **in total** at each high word with at least $`P/32`$ labels breaking required positions with at least $r$ pivots. Each success must pass and its assigned conjunction must retain at least $`tr/2`$ live pivots. Repetitions are charged. Under the same local observation and support budgets, a fair total passing budget $`PB`$ with

```math
B\sqrt{k}/(r\sqrt t)\le\exp(-\gamma F)
```

for fixed $`\gamma\gt0`$ suffices for log deficit $`\Omega((P/k)F)`$. The proof iterates a sum of nonnegative local functions and uses [the earlier deletion bound](https://github.com/amcnamara/research-complexity/blob/09b86a49884e4ee60cafe6a4fef7c6a65fe08d17/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-deficit/deletions.md) for the dispersed labels. It does not seek a better direct pattern comparison.

[The cyclic family](neighbors.md) satisfies even a version covering all words with at least $`P/32`$ pivots, under arbitrary $`o(P)`$ fixes. A tight rank constrains the ranks of nearby tight blocks by the cyclic shift in the matching. Either many tight blocks lie close to the top of the compared ranks, or many have another tight block a bounded distance away at a nearby rank. Repeated top tests and tests of two noisy counts meet the budget with $`F=\ln k`$ and $`r=b/64`$. In particular the example distinguishes the two hypotheses. It is still within the earlier two-block certificate class, and it is not asserted to implement a native placement.

## Native consequence and circuit accounting

Take native HALF-CLIQUE at threshold $`\lceil v/2\rceil`$ on $`n=\binom v2`$ labelled links and similarly at physical order $V$ with $`N=\binom V2`$. In [the one-weight placement model](https://github.com/amcnamara/research-complexity/blob/549e5a48a31a0f929469b7f3e20dc6e808f6a555/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-substitutions/groups.md#assumptions) each nonconstant output of one increasing map occupies its own eligible link. Assume full weight slope two, arity at most $`k=\lceil Cv\rceil`$, and correctness on **every** old graph of one fixed weight in the middle third. For the [distributed supports](https://github.com/amcnamara/research-complexity/blob/549e5a48a31a0f929469b7f3e20dc6e808f6a555/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-substitutions/robust.md) with at most $`C_0 V^2/(\ln V)^2`$ forbidden links, write $`f_v=\sqrt{\ln v/\ln\ln v}`$.

For $`V\le c_C v f_v`$ with sufficiently small constant, use [necessity (14)](https://github.com/amcnamara/research-complexity/blob/549e5a48a31a0f929469b7f3e20dc6e808f6a555/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-substitutions/single.md#what-an-unrestricted-one-weight-escape-would-need). It averages over test words $T$ on a common reservoir of $`P=\Theta(v^2)`$ free labels. A single physical witness $W$ specifies all the required positions for a word. There are at most $`2^V`$ choices of $W$ and $`(P+1)^l`$ upward extensions per exceptional word with $`l=O_C(\sqrt v)`$ deletions allowed. Including the middle-layer cost, the minimum pivotal event deficit obeys

```math
\min_{T,W}D_{T,W}\le V\ln2+(l+1)\ln(P+1)+\ln(1/\theta)
=V\ln2+o(v),\qquad
\theta\ge 2^{-14}\lfloor\sqrt v\rfloor^{-1/4}.
```

Thus the total score condition applied uniformly to those reservoir conjunctions gives $`V=\Omega(v f_v)`$, matching [raw placement](https://github.com/amcnamara/research-complexity/blob/56bfa3ef55b2b509dbeefefbafbaccb0d28d5076/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-local/mapping.md#placement-of-an-arbitrary-residual-vector) in order. Greater physical orders already meet the lower bound. The example shows why the earlier per-label premise cannot simply be inferred from the local weight law on the reservoir. The [general lower bound](https://github.com/amcnamara/research-complexity/blob/fb40f758acb09298cf37dca563a51f033cdb9dea/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-pivots/result.md#native-consequence) remains $`\Omega(v\ln\ln v)`$ without a further implication.

The structural tests have no implementation requirement. For the [separate circuit conversion](https://github.com/amcnamara/research-complexity/blob/549e5a48a31a0f929469b7f3e20dc6e808f6a555/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-substitutions/result.md#exact-cost-of-the-conditional-conversion), retain the hypothetical eventual ordinary size $`n^{A_0}`$. Additionally require at each sufficiently large chosen $`V=\lceil C_3 v f_v\rceil`$, for a large enough fixed $`C_3`$, one signed circuit of size $`N^{B_0}`$ correct on every physical graph in a central band of $`D_{\rm band}\to\infty`$ consecutive weights. Its full negative support, including links used with both polarities, must meet the size constraint. Raw placement and shifts tie those inputs to constants. In the binary AND and OR, unary NOT basis, count input inversions and allow free wires, constants and fan-out. Since $w$ old weights span $`2w-1`$ physical weights, the exact output has

```math
w=\lfloor(D_{\rm band}+1)/2\rfloor,\quad
M=\lceil n/w\rceil,\quad q=\lceil\log_2 M\rceil,\quad
\#\mathrm{NOT}\le q,
```

```math
\mathrm{size}\le G+MN^{B_0}+2n^2+4(2^q-1)+q+2M+1.
```

Count the union of positive preprocessing gates $G$ with genuine sharing only. Raw wiring costs $`G=0`$. The remaining terms pay for every shifted source, prefix thresholds, selector, inversions and masked outputs with a zero guard. With $`G=O(n^H)`$ and fixed exponents this gives one size bound $`O(n^{\max\{H,2B_0+2\}})`$ since $`N=O(n\ln n/\ln\ln n)`$. The signed source is an extra premise. The tests on noisy observations are counting devices and supply no circuit implementation.

## Review and next decision

[Comparison and verification](checks.md) give the primary references, seven Lean lemmas, finite integer checks and remaining hand arguments. Priority and independent review remain open.

**Next decision.** Retire the attempt to obtain the per-label criterion from conservation. Test whether the simultaneous score can be forced without the cyclic ordering. A first adverse case would replace the shifts by unrelated matchings and check whether any bounded number of observations identifies correlated ranks on sufficiently many tight blocks. A failure of one particular two-count predictor would still leave the total score condition undecided.
