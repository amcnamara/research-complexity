# How much joint input dependence one hit needs

**MOMENT · [slack](../../../../../../OBLIGATIONS.md) · candidate method bound.** One generated inequality can inspect all the ordered rows, perform unbounded computations on each side of an input split and combine their results. Even allowing a different split per inequality, a short list of [integer hits with supplementary squares](probe.md#statement) at `658cdd05704324de0ca5196ceff43f0242de809d` must have a direction with linear communication across **every** balanced split on the family below. The conclusion concerns generation of a joint direction. It leaves open the physical price of an unrestricted separator.

## Price statement

Take all sufficiently large $r$. There is a family of genuine inputs on the [signed grid](../../../../MODEL.md#the-registered-test), parameterized by $`m=\Theta(r)`$ independent bits, with these properties.

1. Each physical bit is constant, one parameter bit or its complement. All entries can be positive, with positive weight on every mask. The parameters can each be recovered from one pair reading. Thus a partition of the parameters is a partition of the varying physical positions into two sides, keeping copies of the same bit together.
2. Generate any list of $P$ integer affine hits $`L_s`$ from the input bits. The list may be produced jointly, in arbitrary order with shared work and switches. Use any fixed indexing of the outputs with unused positions padded. Allow arbitrary nonnegative weights depending on the full input, with no communication charge for choosing those weights, or for any of the supplemental squares. Require the relaxed certificate [in (1)](probe.md#statement) on each family member, at tolerance $`2^{-46}`$ and square base degree at most $`\lfloor\sqrt{r/2048}\rfloor`$. This includes the [unlocalized moment implication](probe.md#consequence-for-moment-tests).
3. For each $s$ separately, split the $m$ parameters into two parts each of size at least $`m/3`$. For a set of edges $I$ of the graph defining the family, make the sign matrix, with row and column indices the assignments on the two sides,

```math
       M_{s,I}(u)=(-1)^{\sum_{ij\in I}\sum_{v\in T_{ij}}d_{sv}(u)} .
```

The $`d_{sv}`$ are the word coefficients output in slot $s$. Write $`R_s`$ for the maximum ordinary real rank over these matrices. It suffices to take subsets of a single matching across that split as below. One can take the **best split for each slot independently**, fixed across the inputs.

With $`h=m/12`$ the bound is

```math
                   \sum_{s=1}^P \sqrt{R_s}\ge 2^{h/16}.                    \qquad (1)
```

In particular suppose the two sides, after communicating at most $`c_s`$ bits interactively, can each produce a bit vector such that their coordinatewise sum modulo two is the parity vector of the record sums in this slot. They can use arbitrary local computations on all of their positions and the transcript. They need not reconstruct the word coefficients, the choices on unused positions may be arbitrary, and computing separate parts of the output is allowed. Then

```math
                   \log_2 P+\tfrac12\max_s c_s\ge h/16 .                  \qquad (2)
```

Indeed each transcript induces a rectangle by the protocol's message rules, and the sign of a sum of the two shares is the product of two signs there. Each parity matrix has rank at most the number of leaves, at most $`2^{c_s}`$. Taking the hardest slot after minimizing over splits shows that a subexponential list requires a slot expensive across every balanced split. A common protocol for all slots pays its communication once in (2). Distinct protocols witnessing the upper estimates for different slots need never run together. Thus no summation of shared gates is assumed.

For example, on these inputs merge all copies of each parameter into one source vertex with local negations as needed. Consider a bounded fan-in Boolean circuit for one generated direction. If deleting $b$ gates separates its remaining graph into two sides with a balanced split of the sources, it gives $`c_s=O(b)`$ by exchanging the incoming bits of the deleted gates in topological order. Each coefficient's parity is an output wire and the two sides take the parity of their respective wires. A separator containing source vertices can assign each such source to one side and send its bit once. This argument requires the split including those sources to be balanced. In a short list some direction must thus resist all such small cuts. The restriction to source bundles matters. Putting copies of every parameter on both sides gives a different claim.

## An interaction graph for all splits

Set $`h=\lfloor r/(12\cdot4096)\rfloor`$ and $`m=12h`$. Use a graph on $m$ vertices with at most $`32m`$ edges and at least one edge between any two disjoint sets of size $`m/4`$. Such a graph exists. Take the union of 32 independent uniform permutations as undirected edges, remove loops and discard duplicates. For fixed disjoint sets the probability one permutation avoids mapping any of the first set into the second is at most $`(3/4)^{m/4}`$ by sampling without replacement. The union bound over at most $`3^m`$ choices gives a failure probability below one. This is existence for a lower test. It assumes no explicit generator for an expanding graph. For any balanced split take a maximal crossing matching. With fewer than $h$ edges it leaves at least $`m/4`$ unmatched on each side, a contradiction. Fix exactly $h$ of its edges for that slot.

Use the [pair array](probe.md#the-arrays) with this graph. At a vertex the pairs between its two triple groups distinguish the two possible parities. Only the fields on those pairs can vary with its bit. One can use the specified zero second fields, so these are actual distinct Boolean corners. The graph and all placements may be disclosed to both sides. The lower bound is on the choices made **after** observing the input, and needs correctness only at these genuine corners.

## A parity estimate with a separate split in each slot

Take all parameter bits independent and fair. For one slot write $`z_i`$ for the predicted parity on matching edge $i$, and $`x_i,y_i`$ for its two endpoint bits. To satisfy [the simultaneous requirement](probe.md#statement) the prediction vector must agree with $`(x_i y_i)_i`$ except on at most $`32m/65536\lt h/128`$ positions. Hold all bits outside the matching fixed arbitrarily. All parity matrices on the remaining bits are submatrices of those already priced.

Fix one discrepancy pattern $`b\in\{0,1\}^h`$. By expansion of the product of the equality indicators,

```math
 \Pr[z_i=x_i y_i\oplus b_i\ \forall i]
   =2^{-h}\sum_{I\subseteq[h]} (-1)^{\sum_{i\in I} b_i}
       \mathbb E\!\left[M_{s,I}(x,y)(-1)^{\sum_{i\in I}x_i y_i}\right].
```

The latter sign matrix on the right is a tensor product of $`|I|`$ two-by-two Hadamard matrices and $`h-|I|`$ all-ones matrices, with operator norm $`2^{h-|I|/2}`$. The first matrix has Frobenius norm $`2^h`$ and sum of singular values at most $`2^h\sqrt{R_s}`$ by Cauchy. Pair each singular direction with the second matrix and divide by $`2^{2h}`$. Each expectation has magnitude at most $`\sqrt{R_s}\,2^{-|I|/2}`$. This gives probability at most

```math
           \sqrt{R_s}\left(\frac{1+1/\sqrt 2}{2}\right)^h .
```

There are at most $`128^{h/128}(1+1/128)^h\lt 2^{h/10}`$ possible sparse discrepancy patterns by the binomial expansion. The parenthesis in the last display is below $`7/8`$, and $`(7/8)^6\lt 1/2`$. Thus after averaging the fixed bits, this slot works with probability at most $`\sqrt{R_s}2^{-h/16}`$. The instance-wise necessity from [the local tests](probe.md#local-tests-force-2) covers every input by the union of these events. This proves (1). Random public coins independent of the input with success probability at least $`\delta`$ on average give the same right side multiplied by $`\delta`$, if ranks are bounded for each seed.

This estimate uses all output parities. Ranks for **single** coefficients alone would be insufficient. Even when separate local entries are simple, many successful simultaneous products need a large combined rank. It is not a count of distinct transcripts of a fixed inspection rule.

## Comparison and checks

The product-bit test is parallel CHSH. Compare [Cleve, Slofstra, Unger and Upadhyay, v2, Theorem 2](https://arxiv.org/pdf/quant-ph/0608146v2#page=4) and [the journal edition](https://doi.org/10.1007/s00037-008-0250-4) for the Fourier approach to parallel XOR games. Only the real matrix calculation above is used. In particular the argument does not assume multiplicativity of the optimal classical score. [The finite check](probe.py) at `658cdd05704324de0ca5196ceff43f0242de809d` includes the two-edge optimum, the error constants and the numerical union bound. Run `python3 -B probe.py` in this directory. The rank calculation, graph existence and communication application are hand arguments.

The earlier [approximate degree](../cc-rational-ordered/bands.md) at `b60e23eb618c20235a7080d1ba196fd96e5397cc` and [bounded-depth argument](../cc-rational-ordered/path.md) at `c0a9a058e396b8c5eb1e1b566acc738fe75b333a` concern support slots and subject their generators to different restrictions. This result concerns integer affine hits with supplementary squares. It permits arbitrary computations on the two sides including full precision and unbounded depth. For example a single jointly generated mask can depend on all bits on both sides by just one parity exchange. The theorem rules out **that level of communication** for every direction of a short successful list. It still allows ordinary polynomial-size computation with many crossing wires.

I checked the primary preprint statement, looked for parallel repetition and communication arguments in the shared index, and checked limited S2AG and Crossref citation and reference results under both identifiers. See [the snapshot and search limits](face.md#verification-and-comparison) at `fc1d272a1131af2265db267d54b2229ab9438cc9`. For the square-degree comparison in [the probe argument](probe.md#verification), the [CCC publication](https://doi.org/10.4230/LIPIcs.CCC.2016.17) is identifiable externally although the local publication identifier query returned no matches. I have not audited the journal changes or exhaustively searched follow-up results. No independent verdict or priority is claimed.
