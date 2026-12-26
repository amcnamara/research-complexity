# The distribution of a cheap HALF-CLIQUE rank can defeat every invariant choice based on it

**GLOBAL · candidate for [global](../../../../../../OBLIGATIONS.md).** Rule out exact symmetrization based on the orbit score distribution, even with polynomially many individual permutation scores and arbitrary redesign of the positive cut circuits. Whether a cheap rank implies the existence of **some** cheap invariant rank with comparable capacity remains open.

## Decision at the requested width

Use native HALF-CLIQUE on $`N=\binom v2`$ edge inputs with $`k=\lceil v/2\rceil`$. A rank taking values in $`0,\ldots,K-1`$ has price $s$ if every comparison of $2R+F$ to a fixed threshold is computed on the whole cube by a positive circuit of at most $s$ binary AND or OR gates. Allow constants, unlimited depth, fan-out and reuse. No symmetry of gates is required. A polynomial number of such cuts at a common polynomial price also fits in one polynomial DAG.

Fix any schedule $`2\le K=O(N/\log N)`$. At each sufficiently large order with a source rank of price $s$, there is another at **exactly the same capacity** with price $`s+O(v^8)`$ and the following property. Let the rule for a new invariant rank see

* the exact probability law of the new source score under a uniform vertex permutation, and
* the individual scores on any fixed polynomial list of vertex permutations.

No such rule produces an invariant rank with polynomial-price cuts. Some cut costs $`2^{\Omega(N^{1/64}\log N)}`$ or is impossible in the positive basis, even with **unlimited output rank capacity**. This holds for arbitrary deterministic rules, including means, quantiles, nonlinear rounding and rules that identify all constant laws. Only the rank values on no inputs need be functions of these observations. Once a rule selects the rank, the circuit implementing each desired cut may use the original raw edge bits, ignore the supplied circuits, or share gates arbitrarily.

[Proof and finite accounting](law.md). In fact a list of $J$ individual scores is allowed whenever $`J\binom up\lt2^u`$ for $`u=\lfloor\sqrt v/4\rfloor`$ and $`p=\lfloor u^{1/4}\rfloor`$. The list may even be chosen as a function of the **law**. Indeed the two graphs coupled in the proof have identical laws, unchanged by the initial relabelling, so their lists agree before the union bound. The same reasoning covers choices among queried permutations when the union of possible queries at each law is bounded by $J$. General adaptive probing and additional raw graph statistics in the rank rule are outside this statement.

The conclusion is about a transformation required to work for every supplied witness. An unconditional control inside the proof is a single polynomial-size positive Boolean function of the graph whose **every nontrivial threshold of its orbit mean** has superpolynomial positive cost. For native HC the conclusion from cheap source to obstructed source is conditional on having a cheap source. No new circuit existence or lower budget for native HC or K3 follows.

## Why a rule cannot simply merge rare events

On a family of marked no graphs the score has only two values. Their probabilities run through an entire grid with $`2^{u+1}`$ equal steps. Even the individual observations agree at a suitable common relabelling of any programmed graph and its matching grid control. Invariance then forces the same new rank. Adding a single edge in one of two programs orders each successive pair of grid values.

* If the rank changes anywhere on the grid, a threshold at the first change computes CLIQUE or its dual by a positive projection.
* If it stays constant, the empty graph and certain dense complete multipartite no graphs must have the same rank. Every colourable input of a second projection extends to such a dense no graph. One odd cut must then separate planted cliques from colourable graphs.

[The separator proof](separator.md) includes the negative promise needed for the second case. This use of a hard promise is why a rule that collapses all ranks on the programmed inputs is also covered.

## Every rank can be occupied

If $K$ means exactly $K$ distinct attained values, add a fourth one-hot mode using one extra tag in [the marked graphs](law.md#a-marked-graph-with-a-uniform-random-integer). The path and its positive tests work unchanged with one more position. Let $G$ denote the three original modes and $E$ the fourth flag, so exactly the original modes have $E=0$ on their intended inputs. In the fourth mode use the existing two-polarity parameter $a$ for any rank in $`[0,K-1]`$, possible since $`K\le2^u`$ eventually. Use positive comparison formulas for $`[a\ge i]`$ nested even on malformed codes. For example use an OR over all submasks representing integers at least $i$ and less than $K$, with a conjunction of the one-bits of each such submask. This has polynomial price and suffices on the intended range.

With $P,B,H$ as in [the wrapper](law.md#two-positive-regions-where-the-answer-is-cheap), set $`D_0=D_K=0`$ and

```math
D_i=P\lor\big(B\land(G\lor(E\land[a\ge i]))\big)
\quad (1\le i\le K-1).
```

Use the maximum of $HR$ and the largest positive $i$ with $`D_i=1`$, defaulting to zero. The even cuts at $2i$ for $`i\ge1`$ and the odd cuts at $2i+1$ for $`i\ge0`$ within the score range are respectively

```math
\begin{aligned}
&D_i\lor (H\land[2R+F\ge2i]),\\[0pt]
&D_{i+1}\lor(D_i\land F)\lor(H\land[2R+F\ge2i+1]).
\end{aligned}
```

These identities follow from nesting of the positive-index guards, with $F$ implying $H$ at $i=0$. Each $`D_i\land F`$ is cheap by the original two region tests. Even all extra parameter comparisons together by the indicated formula cost $`O(K^2\log K)`$ for polynomially bounded parameter length $`\lceil\log_2 K\rceil`$ after ignoring the unused high bits. The same $`O(v^8)`$ allowance holds in the requested range. The fourth mode now attains each rank. All observations used in the two-case proof are unchanged, including the empty graph and dense joins. [Replay](occupied.py) checks 106,485 guard comparisons, including zero and top endpoints.

## What passes to redesign

[The game and the precision bounds](game.md) give three different statements.

1. In [the alternating-law game](https://github.com/amcnamara/research-complexity/blob/01c32161baa7157015daa8db9f5464d6f91a59ce/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-ranks/alternation.md) averaging all input laws over the group leaves the value unchanged. To get a deterministic invariant rank by the same minimax compiler it suffices to use **invariant tests**. Invariance of the laws alone gives no such guarantee on the sampled tests.
2. An exact test for arbitrary redesign uses a single assignment of ranks to orbits. For every pair of invariant laws with sufficiently small directed gap against unrestricted positive circuits, the minimum assigned score on the first support must be at most the maximum on the second. At polynomial prices this is necessary and sufficient, with an inverse polynomial gap and a change of price exponent. [One orbit quantile passes every short list](game.md#what-any-short-list-of-pairs-misses) whose total gap is below $`1/(2K-1)`$. A family excluding the observation-based assignments and a further comparison needed with extra information are given there.
3. For each polynomial list of prescribed **orbits**, a common polynomial sample of **permutations** yields a score invariant on those orbits and exact on the entire cube. The analogous guarantee for every orbit at once demands a common inverse polynomial gap for the order-statistic construction. The marked graphs force at least $`2^{u+1}`$ samples for a single invariant order statistic.

The missing implication is to obtain an assignment surviving **all** weak directed pairs from the unrestricted rank assumption, or to exclude all such assignments while preserving that assumption. The law-only barrier does neither. A different rank whose rule uses raw structure remains admissible.

## Prior work and verification

* The [earlier GLOBAL orbit test](https://github.com/amcnamara/research-complexity/blob/7a8bca6f263f14e0f60292f762b636d20254eb9e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-orbits/votes.md) asks for a positive answer on many layers. [GLOBAL on labelled degrees](https://github.com/amcnamara/research-complexity/blob/7f01d61be8768e1849c3a9ac2d8af9bce11d7778/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-degrees/result.md) prices readers on supplied score comparisons. Here it is the **new rank** that must respect an observation. The new score comparisons can have any implementation.
* [Anderson and Dawar, section 1](https://arxiv.org/pdf/1401.1125#page=2) distinguish invariant functions from symmetry witnessed by circuit automorphisms. Their syntactic restriction is absent here. [Alon and Boppana, section 3](https://doi.org/10.1007/BF02579196) supply the classical approximation method. We give the required promise variant directly. In particular [Cavalar, Kumar and Rossman v2, section 3](https://arxiv.org/pdf/2012.03883v2#page=15) use random graphs for the negative test in their stronger exact clique estimate. An exact-function lower bound taken alone would leave a gap for the equal-endpoint case.
* The [SYNTH return](https://github.com/amcnamara/research-complexity/blob/d780ea26554ac68537ce405ca4f6ac5433af9634/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-ranks/comparison.md) and [finite alternating argument](https://github.com/amcnamara/research-complexity/blob/01c32161baa7157015daa8db9f5464d6f91a59ce/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-ranks/alternation.md) give the scalar rank context. Only the finite game is reused, with the hypotheses checked in [the derivation](game.md#averaging-the-alternating-game). The two-law test in this return constrains **every cut of one assignment**. It has a different quantifier order from the two-sided yes versus no comparison for the K3 seed.
* Started at `e7cc664c152609d341016cf34676791d04f94b6a`. On 26 December 2026 searches included the shared program and history indexes, semantic matches, local declarations and primary sources under invariant rank, symmetrization, symmetric circuits, orbit quantiles, alternating laws, positive directed gaps and clique versus colouring. The academic index covered S2AG CS from 10 November 2026 with citing years from 2020, Crossref links to arXiv through July 2026 and arXiv metadata through 25 December. Reference and citation checks used the Alon–Boppana DOI, both identifiers for Anderson–Dawar and Cavalar–Kumar–Rossman, and Sheshadri v2's arXiv identifier. Some vectors were stale, several reference lists were empty and the Fathi DOI had no local citation match. Coverage of recent work is incomplete. Priority and independent review remain open.

[First proof and tests](law.md#verification) at `19017e5e48375a2de94059fab4b0ee74ec24ac3d`. [Game and checks](game.md#dependencies-and-checks) at `812796edf796c3aa0156c0505055ea0110ddd988`. The eleven Lean declarations cover the cut and threshold logic and the integer interval argument. The graph realizations, gate counts, probability bounds, extremal application and separator analysis are hand proofs. The controls test finite cases only.

From the checkout root run

```sh
d=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-invariant
for f in law quantile occupied
do
  python3 -B "$d/$f.py" || exit 1
done
for f in Law Quantile
do
  (cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/$f.lean") || exit 1
done
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```
