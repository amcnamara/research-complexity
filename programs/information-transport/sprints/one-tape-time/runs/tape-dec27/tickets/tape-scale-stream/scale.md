# How much threshold decrease survives the cost of writing a new table?

**Scope.** This answers the transfer question for the [scale obligation](../../../../../../OBLIGATIONS.md). The [cut](cut.md) and [movement](travel.md) arguments concern a total deterministic one-way reduction with one local work head and a write-only output, exact on every input. They give a candidate obstruction to using this reduction for magnification. They do not prove a class separation.

## The dichotomy

Use $`N=2^n`$, $`S=\lfloor N^\mu\rfloor`$, fixed rational $`1/2\lt\mu\lt1`$, binary AND and OR and unary NOT, and $`M=2^m`$ output bits with threshold $`s`$. Time $`T`$ is worst-case time including all pauses, output and postprocessing. It always satisfies $`T\ge M/c`$ when at most $`c`$ bits are emitted per step.

For polynomial $`M`$ fix any constant $`0\lt\delta\le 1/3`$ in the free-quarter argument. There are positive constants $`c_1,c_2`$ such that for each sufficiently large length, at least one of the following holds.

1. Some YES run makes at least $`c_1 NS`$ work moves **after consuming three quarters** of the source.
2. Every selected prefix $`fff`$ in [cut (2)](cut.md) has at least $`2^{c_2 S\log S}`$ distinct final words on its easy tails. In particular $`M-e'_f\ge c_2 S\log S`$ bits remain to be emitted on each such prefix, where $`e'_f`$ counts bits already emitted. The target satisfies $`s=\Omega(S)`$ with a length-independent constant.

Indeed [travel (7)](travel.md) gives these alternatives with $`D=\Theta(NS)`$ and $`d_0=\Theta(S\log S)`$. For the last inference use [cut (1)](cut.md). If $`s\le S`$ then $`m=O(n)`$ and $`\log(m+s+2)\le\log S+O(1)`$. If $`s\gt S`$ the conclusion is immediate. No injectivity, target decider or assumption on the computability of the stretch function enters this proof.

For $`s=o(S)`$ and polynomial $`M`$ the first case is compulsory. The same run can be forced to revisit a middle-cut interval of at least $`(1-\varepsilon)S\log S`$ bits of capacity for each fixed $`\varepsilon\gt0`$, by [travel (4)](travel.md). For $`s\le\theta S`$ with fixed $`0\lt\theta\lt1`$, [cut (3)](cut.md) with $`U=0`$ alone gives a run with at least $`(1-\theta-o(1))S\log S`$ bits of overlap capacity. This latter width conclusion alone leaves the possibility of linear time.

A fixed-control deterministic machine cannot even make arbitrarily many silent steps while both heads stay put. Repeating the pair of state and scanned work symbol there would loop, since the output is invisible. Thus the final-quarter step count is at most $`O(qa)(L+1+D')`$ for $`D'`$ actual displacements and $`L=N/4`$ bits. The motion statement localizes the cost in the run and permits arbitrary common preprocessing. It does not separate total time from motion plus input length for fixed control.

## A simultaneous bound on one distribution

First choose $`f`$ uniformly in $`I`$, then draw the free quarter $`z`$ from the [row law](travel.md) independently. This distribution precedes the machine. Let $`E`$ be the event that the run has intersection size at most $`r`$ at the middle **and** at most $`D`$ displacements from the three-quarter cut. Under [travel (5)](travel.md), with $`d_0`$ as there,

```math
\Pr[E]\le
\frac{K\min\{C,16qr a^r\}}{|I|\,2^{d_0}}.
```

Here $`C`$ counts all internal middle configurations across the chosen rows. The prefix $`ff`$ fixes that configuration. For a fixed row and a fixed word $`y`$, the conditional probability of producing $`y`$ with at most $`D`$ moves is at most $`2^{-d_0}`$ by the single-word bound. For this same $`y`$, at most $`\min\{C,16qr a^r\}`$ rows can contribute any mass to $`E`$. Pick one successful tail per contributing row. Equal records on two different rows with this output contradict [cut (2)–(3)](cut.md), even for different tails. Sum over words and divide by $`|I|`$. Equivalently on $`E`$ the output and the local record together identify the row, as in [the finite counting lemma](Cut.lean). No independence of small span and small displacement was assumed.

In particular a positive joint probability $`p`$ forces

```math
h+\log\min\{C,16qr a^r\}\ge\log |I|+d_0+\log p .
```

At a given row, if every donor is fast, each particular output has probability at most $`2^{-d_0}`$. No collection of $`J`$ output words can capture more than $`J2^{-d_0}`$ of that row's fast mass even if other donors are slow. This rules out escaping through a large nominal catalogue almost entirely concentrated on a few fast outputs.

## Exact powers

Let $`s=\lfloor M^\nu\rfloor`$ for fixed $`0\lt\nu\lt\mu`$. For arbitrary lengths $`M=2^m`$ the pointwise bound is

```math
T=\Omega\left(\max\left\{M,\min\{N^{1+\mu},N^{\mu/\nu}\}\right\}\right). \qquad (9)
```

For $`M\le N^2`$ use the dichotomy with this one polynomial cap. In its second case $`M^\nu\ge s\ge c_3\lfloor N^\mu\rfloor\ge c_3 N^\mu/2`$ eventually. The print cost gives the second branch of the minimum. For $`M\gt N^2`$ the print cost already exceeds $`N^{1+\mu}`$. The argument also gives $`T=\Omega(NS)`$ whenever $`s=o(S)`$ on the lengths with $`M\le N^2`$.

More precisely if $`M=N^{\alpha+o(1)}`$ with $`\alpha\nu\lt\mu`$, then $`s=o(S)`$ and actual moves cost $`\Omega(NS)`$ regardless of the minimum in (9). The power equality $`\alpha\nu=\mu`$ alone does not fix the ratio. For instance $`m=\lfloor(\mu/\nu)n-\log n\rfloor`$ still has $`s=o(S)`$. The rounding in $`m`$ costs a factor less than two in $`M`$. The additive floors in $`s,S`$ are less than one. Neither rounding licenses a threshold replacement in a decision.

| Target exponent | Guaranteed exponent from (9), besides printing | Effect relative to the high-threshold comparison |
|---|---|---|
| $`0\lt\nu\le\mu/(1+\mu)`$ | $`1+\mu`$ | Reaches the full $`NS`$ scale |
| $`\mu/(1+\mu)\lt\nu\lt1/2`$ | $`\mu/\nu`$ | Strictly between $`2\mu`$ and $`1+\mu`$ |
| $`\nu=1/2`$ | $`2\mu`$ | Meets the earlier exponent. A smaller actual threshold $`o(S)`$ still forces $`1+\mu`$ |
| $`1/2\lt\nu\lt\mu`$ | $`\mu/\nu`$ | This print bound is below $`2\mu`$. A fixed gap $`\alpha\nu\lt\mu`$ again forces $`1+\mu`$ |

For example $`\mu=3/4`$ and $`\nu=2/5`$ give $`1+\mu=7/4`$ in (9), while $`\nu=1/2`$ gives $`3/2`$. A target with $`s=M^{o(1)}`$ costs $`\Omega(NS)`$ to reach, including when $`s`$ is polynomial in $`m`$. A superpolynomial print bill cannot rescue the transfer.

## Padding and its divisibility constraint

Ordinary padding means making the function ignore $`m-n`$ dummy inputs, possibly after permuting variables. Under the stated free-constant convention its minimum size is **equal** to the original. Reuse the old circuit in one direction and restrict the dummy inputs in the other. Consider fixed rational $`0\lt\nu\lt\mu`$ and $`m\ge n`$. For all sufficiently large $`n`$ this particular padding is exact on the whole cube **if and only if** $`\nu m=\mu n`$.

Indeed the difference of exponents, when nonzero, is bounded away from zero by the inverse of a common denominator. After floors one cutoff exceeds the other by a fixed proportion of $`S`$ for large $`n`$. If $`s\lt S`$, compare the packing lower bound for $`Y_n(S)`$ with the upper count for $`Y_n(s)`$. If $`s\gt S`$, choose a fixed small $`\eta\gt0`$ so $`u'=\lfloor(1+\eta)S\rfloor\le s`$ and compare the packing at $`u'`$ with the upper count at $`S`$. The [packing proof](cut.md) uses only $`\log u'+O(\log n)`$ variables and works at any constant multiple of $`S`$. In both comparisons the surplus is $`\Omega(S\log S)`$ in the logarithms, swamping the $`O(S\log n)`$ error. Thus some table is misclassified. This does not require that every intermediate minimum circuit size be attained.

Write $`\mu/\nu=p/r`$ in lowest terms. Exactness requires $`r\mid n`$ and $`m=pn/r`$. It holds for every sufficiently large length by this padding rule only for integer ratio. At the aligned lengths there is an actual one-work-tape implementation with dummy **high** bits. Copy the raw table, count its length by repeated halving sweeps on a spare track, and recover $`n`$. One can flag the live cells, keep alternate live cells per sweep, test parity and stop at a singleton, storing a unary sweep count next to the left marker. This costs $`O(Nn+n^2)`$. Compute $`m-n`$ by the fixed rational rule, then repeat the entire stored table $`2^{m-n}`$ times, rewinding between forward scans. Increment an $`m-n`$-bit counter near the left marker once per scan. This costs $`O(M+2^{m-n}(m-n)+Nn+n^2)=O(M)`$ overall on aligned lengths since $`p/r\gt1`$ is fixed. All output can wait through the end marker. This exhibits the print branch when it is the smaller branch on that subsequence. It provides no prescription for the missing arities.

## Decision lower bound versus conversion lower bound

[Cheraghchi, Hirahara, Myrisiotis and Yoshida, STACS 2021, §§2.1–2.2, Theorem 16](https://drops.dagstuhl.de/storage/00lipics/lipics-vol187-stacs2021/LIPIcs.STACS.2021.23/LIPIcs.STACS.2021.23.pdf#page=11) exclude one-work-tape **decision** in time $`N^{2(\mu'-o(1))}`$ for each fixed $`1/2\lt\mu'\lt\mu\lt1`$ at threshold $`2^{\mu n}`$, even with two-sided bounded error and any language oracle queried on strings of length $`N^{o(1)}`$. This excludes each fixed time exponent strictly below $`2\mu`$ by choosing $`\mu'`$ with room. It does not by that quantifier alone exclude every vanishing saving from $`2\mu`$. There is a one-way read-only input, a two-way work tape, a one-way random tape and a standard oracle tape. The circuit basis is stated as bounded fan-in AND, OR, NOT. The comparison uses the binary reading of AND and OR. For integer gate counts the inequality against the written real bound means its floor. Reinterpreting a threshold as $`2^{\lfloor\mu n\rfloor}`$ would require another argument. Our proof fixes its convention independently.

[Their Lemma 17, Corollary 18 and Remark 19](https://drops.dagstuhl.de/storage/00lipics/lipics-vol187-stacs2021/LIPIcs.STACS.2021.23/LIPIcs.STACS.2021.23.pdf#page=12) contrast this with one-tape oracle time $`M\,\mathrm{poly}(s)`$ and query length $`\mathrm{poly}(s)`$ for small schedules, with $`s\ge m`$ in the streaming lemma. For $`s=M^{o(1)}`$ these are near-linear time and subpower queries. With polynomial stretch the latter are also subpower in $`N`$. For a fixed positive target exponent and positive stretch exponent the stated query upper bound no longer supplies that guarantee. Remark 19 rules out relying on that short-query mechanism at a high threshold. It does not itself lower-bound a reduction that has no attached target computation.

In particular feeding output directly into an arbitrary target one-work-tape decider would use **two** independently positioned work heads. A serial simulation that moves between their positions must pay for every trip. Even for a small record of $`w`$ cells, keeping it beside a moving source head by shifting it one cell per source displacement can cost $`O(w)`$ each time, plus target updates, initialization, and preparing the correct target length and threshold. An unknown-length procedure that copies the entire raw table first, as in the [previous SCALE simulation](../tape-scale/simulation.md), supplies no small record during concurrent emission. Here the separate fixed-word tests use only a counter and a word-specific transition table for the analysis. They never compose two work tapes, and the reduction is not given the word.

## What remains of the scale strategy?

At [SCALE's earlier comparison](../tape-scale/comparison.md), revision `174382ba87511dcbbcfd02eee3099dca327f1ef5`, a conditional upper budget has one fixed, unknown polynomial degree **before** the schedule choice. Even granting free composition as an optimistic cost test, compare the transfer bill

```math
T + M\max\{2,m,s\}^{d}
```

with the known high-threshold scales. The second summand is the budget being tested, with no claim that an actual target computation must spend it. For $`M=N^{\alpha+o(1)}`$ and $`\max\{2,m,s\}=N^{\sigma+o(1)}`$ its exponent is $`\alpha+d\sigma`$. A fixed exponent improvement below a benchmark $`\gamma`$ requires both the materialization exponent and $`\alpha+d\sigma`$ strictly below $`\gamma`$. At equality the actual factors matter.

* To compare with $`N^{2\mu}`$, any fixed $`d\ge1`$ already fails to give a strict saving through this bill. Either the conversion costs $`\Omega(NS)`$, or $`M=\Omega(S\log S)`$ and $`s=\Omega(S)`$, making the budget $`\Omega(S^2\log S)`$. Superquadratic printing is already too expensive.
* To compare with $`NS`$, the same reasoning for $`d\ge2`$ gives $`\Omega(S^3\log S)`$ in the second case, which exceeds $`NS`$ since $`\mu\gt1/2`$. Thus tuning a stretch or threshold separately for every proposed simulator degree cannot beat every degree by this route. A smaller actual cost based on additional structure would need its own proof.

There is no new deterministic low-threshold magnification here. The packet proof after the cut works for locally guessed paths with **one common start** and soundness on all hybrids. A guessing machine allowed to prepare a different starting configuration for each future lacks that premise. Even the deterministic conclusion costs one power of the source threshold above reading time. It fits the [WINDOW accounting limit](../tape-window/ceiling.md). The bound is on a particular sort of reduction and leaves the [scale obligation](../../../../../../OBLIGATIONS.md) open.

A larger tape can store the whole source and revisit enough of it to evade the width obstruction. It still pays (4) with a small image, regardless of the number of prepared cells. For a large catalogue with enough distinct **late** outputs, the proof leaves open whether a fast exact reduction can actually use them. A procedure that computes only the target decision, has a different access model, or promises correctness only on a grid need not supply the total output and hybrid soundness used here. A useful next test is to control those late-output fibers when $`s`$ is a fixed fraction of $`S`$ and counting alone permits them. This is a separate question from improving the powers of logarithms in the time bound.
