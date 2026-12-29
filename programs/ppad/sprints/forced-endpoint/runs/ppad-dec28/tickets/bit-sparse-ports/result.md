# Can sparse ports replace a short perimeter?

The signed grid with polynomially many actual ports per box maps uniformly to the [common first bit](../../../../../../CONTROL.md) at fixed locality if and only if **zero versus one accepting word** maps there. A positive answer would collapse the polynomial hierarchy to its second level. This consequence already holds with two ports allowed per box and a supplied triangle whose entire isolated component is fixed.

This is a candidate for [alternative](../../../../../../OBLIGATIONS.md) in the [forced endpoint sprint](../../../../SPRINT.md). All reductions are deterministic polynomial-time many-one maps on printed descriptions, exact on both promised sides. One may use $K=12$ as the fixed target. A map to any other fixed locality can also go through the [labelled trace conversion](https://github.com/amcnamara/research-complexity/blob/b0788d5989d3f34732c4eefdc782c913de70b683/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-agreement/traces.md) with the original first bit as label.

## What the port bound buys

Use the [binary geometry and promises](geometry.md#geometry-and-promise). Nonzero signed counts agree within each half. Every occupied box is covered by a charged box in the same half within the permitted radius. The question is whether the right sum is positive. Include all labels' gates, wires, geometry and any supplied data in the input length. There is no advice about absent ports.

| Available data | Consequence |
|---|---|
| At most two ports per box, $t=2$, $R=1$ | [One accepting word adds two pairs](geometry.md#a-sparse-change-along-the-seam). The right sum changes from zero to two. Three ports suffice at $R=0$. |
| Known polynomial cap, no list, any legal $R$ | [Converse](comparison.md) by parallel tests of sorted lists and a product graph for each actual port. This works even with exponentially many boxes. |
| Trusted unsigned counts per box | [The criterion changes](comparison.md#which-input-makes-enumeration-cheaper) to the bit of a promised unique active word. Presence is known, position and polarity need not be. |
| A circuit listing all ports or covering all possible positions in each box with polynomially many candidates | Direct rank matching gives a common-bit reduction. A single explicit exhaustive list for the entire board even gives polynomial-time summation. |

The [previous small-side reduction](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/result.md) could scan each perimeter. Sparsity alone gives no way to tell that the scan is finished. A [single hidden cancelling pair](geometry.md#one-genuinely-hidden-cancelling-pair) defeats a purported exhaustive list, yet adding one such pair cannot reverse the decision with a fixed valid face. Two separated pairs circumvent this constraint. In the converse, every endpoint in a box's product graph decodes the same exhaustive list. Join equal endpoint words of opposite copies at matched ports. Only unmatched ports vote and their **original** directions determine the votes. No chosen path or unique answer is assumed.

## Why a reduction would collapse the hierarchy

Suppose first that only the two-port subfamily maps to common colour. On input a printed circuit $C$ promised to have zero or one accepting word, construct its grid and then its image. Guess an endpoint other than the zero source, require first bit zero and check that exactly one mutuality equation holds. A finite graph with a valid source has another endpoint, by summing indegrees minus outdegrees. Agreement applies even to detached components. We obtain a polynomial-time predicate $V$ and polynomial witness bound with

```math
\begin{aligned}
\#C=0 &\implies \exists w\ V(C,w),\\[0pt]
\#C=1 &\implies \forall w\ \neg V(C,w).
\end{aligned}
```

Here $`\#C`$ counts accepting words. A malformed graph can be rejected. There is **no** condition at two or more accepting words. The same predicate would follow from any polynomial-time translation to nonempty polynomially verifiable, polynomially bounded answers with a polynomial-time bit decoder correct on **every** answer. This already puts $`\mathrm{UP}\subseteq\mathrm{coNP}`$ by applying the construction to unambiguous verifiers. The full promise implication is stronger than the observation about total languages.

The general collapse implication was already stated by [Grochow, comment of 1 May 2017](https://cstheory.stackexchange.com/questions/38071/unambiguous-sat-and-sparse-languages). It combines [Valiant and Vazirani, Theorem 1.1, p. 87](https://ics.uci.edu/~vazirani/ValVaz.pdf#page=3) with the [short interactive proof theorem of Boppana, Håstad and Zachos, 6 May 1987, abstract](https://www.sciencedirect.com/science/article/pii/0020019087902328). Here is a direct verification including the quantifier order.

Consider any $`\Sigma_2^p`$ language given by $`\exists u\ \forall v\ D(x,u,v)`$ with a polynomial-time test, $p$ bits in $u$ and $n$ in $v$, both polynomial in the length of $x$. Fix $x$. For each $u$ let $A$ be its set of counterexamples $v$. Restrict the circuit for $`\neg D(x,u,v)`$ by requiring a random binary matrix with $k$ rows and $n+1$ columns to send $`(v,1)`$ to zero over $`\mathbb F_2`$. The circuit inputs are just $v$. The matrix is hardwired and adds $O(k(n+1))$ gates.

For $`s=\lvert A\rvert\gt0`$ take $`k=\lceil\log_2(2s)\rceil`$, between one and $n+1$. Each word passes with probability $`2^{-k}`$. The augmented vectors of two different words are linearly independent, so the events are pairwise independent. For the number $Z$ of passing counterexamples and $`\lambda=s/2^k`$, we have $`1/4\lt\lambda\le1/2`$ and

```math
\Pr[Z=1]\ \ge\ \mathbb E[Z-Z(Z-1)]
=\lambda-\frac{s(s-1)}{2^{2k}}
\ \ge\ \lambda(1-\lambda)\ \ge\ 1/8.
```

Indeed $`Z-Z(Z-1)`$ equals one at a singleton and is nonpositive otherwise. Use **all** lengths $`1,\ldots,n+1`$ in each trial, with independent matrices. Use $8(p+1)$ independent trials. The same collection is used for all $u$. It takes $`8(p+1)(n+1)\sum_{k=1}^{n+1} k`$ bits. The verifier never has to estimate $s$ or recognize a successful trial.

Consider the following $`\Pi_2^p`$ condition.

> For every collection of matrices there exist one $u$ and witnesses under $V$ for **all** its restricted circuits.

There are polynomially many circuits and witnesses. If a good $u$ exists then all its restrictions have zero accepting words, for every collection. Otherwise, for each fixed $u$ the probability that no restriction has exactly one word is at most $`(7/8)^{8(p+1)}\lt 2^{-(p+1)}`$. A union bound over $`2^p`$ choices gives **one collection** with at least one singleton for every $u$. Each choice is vetoed by its singleton even if every unpromised restriction admits witnesses. This proves the condition equivalent to the original assertion. Thus $`\Sigma_2^p\subseteq\Pi_2^p`$. Complementation gives equality and successive merging of like quantifier blocks collapses the hierarchy to this level.

Already for a single counterexample set, sending the random collection and requiring proofs for all restrictions gives $`\mathrm{coNP}\subseteq\mathrm{AM}`$ with perfect completeness and soundness at most $`(7/8)^8\lt 1/2`$, reducible by repetition. A polynomial-time decision from the printed grid and an arbitrary original triangle would give another consequence. Use the fixed triangle to decide zero versus one in polynomial time. Apply it to all restrictions and accept existence if any says yes. An empty set never yields yes, and a nonempty one has a singleton with probability above one half. This would give $`\mathrm{NP}=\mathrm{RP}`$.

## A separate query obstruction

Give access only by deterministic vertex-label queries to the two-port family on $`M=2^n`$ candidates, including the same fixed triangle. Supply no circuit or counts. On the empty instance fix any accepting certificate for the zero answer. Every possible active index must occur on its verification trace, including preprocessing. Each label query depends on at most one index. If an index is missed, activating it alone preserves the trace step by step, contradicting soundness.

In particular suppose a reduction spends $a$ probes determining the target width $m$ and other preprocessing, then needs at most $q$ probes to return any one requested pointer coordinate, including its wiring if needed. The target is a fixed graph for each input. Fix a zero-coloured answer on the empty input. Both composition checks cost at most $4m$ coordinate calls. Consequently

```math
a+4mq\ge M .
```

A completely printed target from probes alone has $q=0$. The bound also covers adaptive deterministic evaluation with the same fixed witness. It does not apply to reading gates of the original printed circuit. [The count and position controls](geometry.md#positions-counts-and-polarity) separately price unsigned counts and promised presence.

## Comparisons and attribution

* I authored [the signed seam](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/result.md), [neutral patches](https://github.com/amcnamara/research-complexity/blob/2a0932b4734483f486e215e0be9581e65cfb017a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-neutral-patches/result.md) and [the relative boundary analysis](https://github.com/amcnamara/research-complexity/blob/e71d3d57dbaef663bfa9eed7e290b913542a1a67/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-relative-boundary/decision.md). I knew the unambiguous counting and isolation comparisons. Before comparisons here I expected $d=3A-1$ from $A$ active words and up to five ports, and predicted that zero versus one would force short certificates for emptiness. The split placement improves this to two. Before checking composition results I predicted a decreasing sequence of tuple queries and reversed graph copies. The parallel version avoids any adaptive dependency.
* The signed boundary identity follows [Friedl, Ivanyos, Santha and Verhoeven, v1, Definition 8, Theorems 1–2 and Fact 3](https://arxiv.org/pdf/quant-ph/0505185v1#page=5), [journal](https://doi.org/10.1007/s00224-008-9121-2). The [parallel census proof, v1, Theorem 2.6 and attribution in Section 3](https://arxiv.org/pdf/cs/0007025v1#page=3), [Glasser and Hemaspaandra, SIGACT News](https://doi.org/10.1145/356458.356459), already recovers a polynomial list despite arbitrary answers at ambiguous sizes. Compare the exact-count case with [Baumeler and Wolf, v2, Theorem 2](https://arxiv.org/pdf/1611.05641v2#page=6), [journal](https://doi.org/10.1098/rspa.2017.0698), on unique certificates for total functions.
* Reversal occurs in [Goldberg and Katzman, TCS 980, 2023, Theorem 6, pp. 16–22](https://doi.org/10.1016/j.tcs.2023.114218). The locator refers to the extended text in the Oxford repository. Numbering in [the earlier preprint](https://arxiv.org/abs/2207.09962) may differ. The present proof uses the [internal product](https://github.com/amcnamara/research-complexity/blob/0eb6bbbcb294ec30b0b4eff356935c8220f2d589/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-parallel-labels/product.md) before converting locality. Independent verification of [the trace step](https://github.com/amcnamara/research-complexity/blob/1ab26ca31db20960d262f325e7ac7810cec5323b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-agreement/review.md) does not verify this installation of copies indexed by actual perimeter incidences. Here the graph has to use a list at each **local** address without listing all boxes or assuming consistent replies to off-promise calls.
* The isolation argument uses a list of lengths, as opposed to producing one output with constant isolation probability. Compare [Valiant–Vazirani, journal](https://doi.org/10.1016/0304-3975(86)90135-0) and [STOC](https://doi.org/10.1145/22145.22196) with [Ben Daniel, v1, 24 September 2026, abstract](https://arxiv.org/abs/2609.29302). No claim from that recent preprint is needed.
* Searches of program records and history included sparse ports, perimeter crossings, unique satisfiability and unambiguous certificates. The semantic history search reported a stale index. The [academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph) covered arXiv release 316 through 25 December 2026, the S2AG CS subset of 10 November 2026 with citing years from 2020, and July 2026 Crossref links. Both citation directions were queried for the comparisons. The Valiant–Vazirani conference record and Boppana–Håstad–Zachos had 150 and 35 citing records respectively and no local references. The former's journal DOI did not resolve locally. Parallel census had scant links. Goldberg–Katzman had 4 citing records and 28 references for the preprint and 0 and 21 for the journal, with a conference gap. Baumeler–Wolf had eight preprint citations but no S2AG references. The signed flow records had no local edges. External search and primary statements supplemented these gaps. Priority for the particular grid restrictions and equivalence is open.

## Verification and decision

Run from the repository root with the pinned Lean 4.19.0 toolchain.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-sparse-ports
python3 -B "$d/replay.py"
python3 -B "$d/checks.py"
(cd lean && "$HOME/.elan/bin/lean" "../$d/Census.lean")
(cd lean && "$HOME/.elan/bin/lean" "../$d/Splice.lean")
```

* [Geometry replay](replay.py) checked 174 boards and 888 full faces. [Finite controls](checks.py) checked 221 reply patterns, 15 joins with 351 answers, and 3,002 pairs of nonempty set and affine map over 19 sets up to four words. Voting by final direction gave 156 errors. These are finite tests.
* [Census.lean](Census.lean) verifies `Census.read_bit` under the ordered sublist and reply hypotheses using `propext` and `Quot.sound`. Its `Absence.probes` and `Absence.one_pair` verify the covering and adjacent-threshold inferences given trace persistence and nonzero occupied-half totals respectively, also using `Classical.choice`. [Splice.lean](Splice.lean) verifies `Splice.System.source`, `reciprocal` and `ends` using only `propext`, under the [matching premises](comparison.md#verification-limits). These are the dependencies from `#print axioms`. The concrete maps, uniform cost, application of the abstract lemmas and collapse proof remain hand arguments. This candidate awaits independent review.
* The first missing step is a uniform common-colour map for zero versus one or a reason excluding it on **printed** circuits. Neither the query bound nor the collapse consequence excludes it unconditionally. The uncapped PP hardness used many actual crossings and does not transfer by this argument. No equality between NP and coNP or separation follows here. A distinct test is the [two-port case at radius zero](geometry.md#sharpness-of-the-examples). Every answer then admits a short signed witness. Can one produce a graph carrying that sign on all endpoints without having to certify a port's absence?
