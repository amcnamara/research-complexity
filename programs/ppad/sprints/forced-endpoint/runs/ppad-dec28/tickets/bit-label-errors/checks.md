# Error bounds, scope and replay

**SYMMETRY · [structure](../../../../../../OBLIGATIONS.md) · candidate.** The [rectangle estimate](errors.md) gives a finite sufficient condition for the old superpolynomial width bounds with errors. The [selected-slice argument](rank.md) strengthens the asymptotic constant and tolerates polynomially many false positives per answer. The [phase control](phase.md) shows why the caps must be fixed before choosing the error fraction.

## Decision

For polynomial padding, fixed positive integer caps $a,b$ and any polynomial-width ordered scans, the liminf of the total number of false positives and negatives divided by $`|F|`$ is at least $`2^{-2ab}`$. Even $`2^{-2ab-1}`$ therefore works as a fixed lower bound at all sufficiently large original dimensions. Choices may vary with the instance and are made before reading the vertex. Every location of the enlarged label is read at most once in a common order. States and orders may be nonuniform. The claims are deterministic.

| Restrictions | Lower bound on limiting error fraction | Construction |
|---|---:|---|
| Either cap at most two, or both layer images affine | $`1/2`$ | Identity gives $`1/2`$ by recognizing one shore |
| Common cap $`c\ge4`$ | $`2^{-2c^2}`$ | At most $`2^{-1-\lfloor(c-2)/2\rfloor}`$ by the row order |
| No common constant across the sequence of caps | No positive bound from print size alone | Growing control sample with polynomial print gives vanishing error |

Every construction counts false positives on the **whole** enlarged cube. The one-sided upper bounds have none. For the earlier [three-local flag involution](https://github.com/amcnamara/research-complexity/blob/b18d259f30e0b8d2ca3ce52c66028fcac476b477/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-extra-labels/flags.md) on this unary family, the eight-state completion is accurate on consistent encodings but accepts many inconsistent labels. The affine result forces almost a whole shore to be lost if one brings this false-positive count down to even a polynomial multiple of $`|F|`$ at polynomial width.

There is no separation consequence for the colour decision alone. On these graphs a constant output already suffices. A missing implication would have to force accurate **membership** on the enlarged cube from cheap decisions on printed descriptions. A further structural question is whether a three-local permutation with three-local inverse can beat the one-half limit. This would distinguish caps three and four.

## Exposure and predictions

I authored the [exact padding result](https://github.com/amcnamara/research-complexity/blob/b18d259f30e0b8d2ca3ce52c66028fcac476b477/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-extra-labels/padding.md), [earlier overlapping example](https://github.com/amcnamara/research-complexity/blob/ee0f279163595e89a1c6e626baa75f1609b490a5/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-overlapping-layers/obstruction.md) and [phase argument](https://github.com/amcnamara/research-complexity/blob/4e115524d3e2a8ea9409e849668d567129e931f8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-conjugacy/comparison.md), and had seen the WIDTH comparisons and summaries before this ticket. This is a continuation with no independent review credit.

Before new comparisons I predicted a constant error obstruction using splices in accepting rectangles. The strongest immediate objection was rejection of an entire rare pinned slice. In the rectangle proof only the few pinned values actually read by a failing equation enter each pattern. I then predicted that averaging a fourth moment over possible choices of pins could give a stronger cut estimate. The final argument selects a pin value using both witness availability and the layer deficit, and takes the fourth moment on that one slice. I also predicted the imperfect phase test on disjoint pairs, the affine one-half bound and the one-input saving before their respective checks. The two proof routes share the geometry and closure construction. Their estimates for a single cut use different observables.

## Reproduction

From the repository root run

```sh
p=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-label-errors
python3 -B "$p/checks.py"
(
  cd lean || exit 1
  "$HOME/.elan/bin/lean" -j1 -t0 -DwarningAsError=true "../$p/Cross.lean" || exit 1
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" --trust=0 -j1 -t0 -DwarningAsError=true "../$p/Moment.lean"
)
for f in errors rank phase checks
do
  node graph/github_math.cjs "$p/$f.md"
done
node --test graph/test_markdown_math.cjs
```

[Cross.lean](Cross.lean) proves complementary recovery and the finite product bound. [Moment.lean](Moment.lean) proves the rectangular real-matrix estimate (6) and the four-entry expansion. Axiom reports, dependencies and remaining hand proofs are detailed in [the first proof](errors.md#formal-boundary) and [the second proof](rank.md#formal-coverage).

[checks.py](checks.py) uses the Python standard library. It numbers vertices from zero. The word's low bit is colour, and the alternating cycle is listed as diagonal edges followed by shifted edges. The extra disjoint chords here are for finite tests. They make no claim to the asymptotic forest condition.

### Full-cube controls

On each example the scan reads a fresh suffix bit as well. Enumerate every word, check involutivity and colour, compute essential names by flipping bits, test the transported proposals for the two-branch transformation and compare both scans against the exact transported answer sets. The row-order variant must miss precisely the same **old** words. The cycle supplies the disjoint pairs directly even on small instances where the general greedy size estimate would not guarantee them.

| Labels per shore | Pairs | Enlarged bits | Answers | False positives | False negatives | Caps, two branches / row order | Actual widths, two branches / row order |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 1 | 10 | 11 | 0 | 1 | 5 / 4 | 4 / 6 |
| 4 | 1 | 12 | 27 | 0 | 5 | 5 / 4 | 5 / 6 |
| 5 | 1 | 15 | 59 | 0 | 13 | 5 / 4 | 5 / 6 |
| 5 | 2 | 15 | 59 | 0 | 5 | 7 / 6 | 5 / 9 |
| 6 | 2 | 17 | 123 | 0 | 13 | 7 / 6 | 5 / 9 |

Widths count distinct residuals in the displayed construction's order, including the empty residual when present. The scan's register bound can exceed this count. For the affine comparison on three labels per shore, fraction-free elimination checked real ranks, (6), and the exact identity between the four-entry count and squared layer size divided by rank. This covered all 512 original prefix sets and 78 prefix sets from three orders on flag-augmented coordinates.

### Rejection of the original pinned slice

Use nine labels per shore. For the diagonal edge bits $`x_i`$, fresh helpers are XORed with $`(1-x_3)x_i`$ for $`i=6,7,8`$. This is a three-local involution. At the cut separating data from helpers, keep old answers only if the three diagonal positions indexed by $`3,4,5`$ are not all zero. Require correctness of just the first $j$ helpers. The all-zero pinned slice is rejected in its entirety, on both shores.

| Helpers checked | False positives | False negatives | Ordered pattern pairs tested across rectangles, checks and shores |
|---:|---:|---:|---:|
| 0 | 6,258 | 125 | 3,456 |
| 1 | 2,682 | 125 | 1,152 |
| 3 | 0 | 125 | 0 |

The paired patterns fix label one to one, label two to zero and label three to zero. The two former values force failure of the opposite layer, using the corresponding incident cycle edges. The latter value activates three different helper comparisons sharing a pin. The program enumerates each designated crossing and complementary word, checks the count against the rectangle bound, and tests the designated-pattern upper estimate and exponential moments. The latter numerical inequalities use tolerance $`10^{-12}`$. All other count and rank tests use integers.

Every pin slice has 64 assignments per shore. For pinned label three equal to zero, all three helper checks are active and the four-entry count is $`64^2/8`$. With label three equal to one, it is $`64^2`$. A slice with the control zero and a different pin one retains all 64 words and all three failures. This is a direct test of the step that would fail if one insisted on counting only the originally pinned words.


## Comparisons and coverage

* The metric is established. [De Colnet and Mengel, IJCAI 2020, Definition 2, Lemma 3 and Theorem 4](https://ijcai.org/proceedings/2020/0254.pdf#page=4) use the same normalization under the uniform distribution, with a disjoint-rectangle argument and exponential bounds for strong approximations of suitably chosen linear codes. I also inspected [v1, 27 November 2020, Sections 4–5](https://arxiv.org/pdf/2011.13721v1#page=4). Here each original layer by itself has a cheap order. The obstruction needs two layers in a shared order and survives a common nonlinear relabelling with extra coordinates.
* [Klauck, v1, 5 August 2002, Section 2, Definitions 1–3](https://arxiv.org/pdf/cs/0208006v1#page=3) gives the distributional rectangle setting, with a [conference version](https://doi.org/10.1109/CCC.2003.1214415). We count two complementary combinations in disjoint accepting rectangles. The normalization by the number of positive labels charges errors even on the many invalid encodings.
* [De Colnet and Mengel, 25 October 2021, Lemmas 13–14](https://arxiv.org/pdf/2110.13014v1#page=8) give the product-rank comparison and a graph cut lower bound. I used the preprint locators and also searched the [KR version](https://doi.org/10.24963/kr.2021/20). [Leland and Choi, v2, 24 October 2025, Theorem 4.1](https://arxiv.org/pdf/2506.01281v2#page=7) concern deterministic decomposable probabilistic circuits approximating a specified law in total variation. That is a normalized output law. Our approximant can be a set much larger than the true answers, and the real-array extension explicitly charges sum of squares.
* The earlier [signed-width comparison](https://github.com/amcnamara/research-complexity/blob/4e115524d3e2a8ea9409e849668d567129e931f8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-width/proof.md) uses a different locality-two family and prices cancellation across product splits. I adapted its [Lean projector construction](https://github.com/amcnamara/research-complexity/blob/4e115524d3e2a8ea9409e849668d567129e931f8/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-width/Cap.lean) for (6). Its literature note led to Marosi's December 2026 working manuscript, where the [crossing cost lemma](https://github.com/Mapika/parity-methods/blob/1398572286ba53182f5d6f6faf85c02f4cd7df15/preprints/Fast-parity-sampling-and-the-limits-of-structured-distributional-approximation-December-14-2026/build/sections/04-affinity-across-an-interaction-cut.tex) bounds Hellinger affinity for a law with bounded log interactions and the [mixed trees theorem](https://github.com/Mapika/parity-methods/blob/1398572286ba53182f5d6f6faf85c02f4cd7df15/preprints/Fast-parity-sampling-and-the-limits-of-structured-distributional-approximation-December-14-2026/build/sections/05-approximation-with-different-variable-trees.tex) addresses structured circuits. The present witness is the indicator of an adaptively selected part of a sparse layer, with the fourth moment bounded by simultaneous splice failures. We do not import an approximation theorem from those comparisons.

I used semantic and lexical searches in the public and program indexes and checked scoped Git history and prior ticket proofs for splicing, label errors, cancellation, rank and ordered scans. In the shared academic graph I searched OBDD approximation, DNNF lower bounds, rectangle bounds and information versus corruption. I sampled both references and citations for arXiv 2011.13721, 2110.13014, 2506.01281 and cs/0208006, and for the corresponding indexed identifiers 10.24963/ijcai.2020/254, 10.24963/kr.2021/20, 10.52202/085713-1432 and 10.1109/CCC.2003.1214415. The sources included the CS v2 Semantic Scholar snapshot of 10 November 2026, arXiv release 316 with changes through 25 December and the July 2026 Crossref to arXiv graph. Some lists were empty, some semantic vectors stale and some graph links appeared unrelated. I checked the source statements on the web. The title of Leland and Choi changed after v1. I used v2 without checking the proceedings edition. Other edition differences, nonindexed working manuscripts and priority remain unresolved.
