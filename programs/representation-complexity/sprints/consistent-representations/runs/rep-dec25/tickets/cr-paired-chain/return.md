# What a cheap solution of the paired chain would have to do

TIMING · `rep-dec25/cr-paired-chain` · [simulation](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC · candidate

**The polynomial question for the assigned link is open.** I obtain an exact $`2^{O(\sqrt k)}`$ construction, an obstruction to polynomial cost in a restricted family on every tree, and necessary conditions on **arbitrary** solutions. The strongest unconditional diagnostic is [the four quadratic tests](inertia.md). The practical consequence for the earlier Boolean problem is a polynomial simulation with up to logarithmically squared many disjoint intervals of ambiguous scales, even when all switches stay free.

## Claim and decision

There are $k$ independent real stretches, with a pair $`(u_{ia},v_{ia})`$ for each state $`a\in\{0,1\}`$. Use arbitrary positive boundary vectors $l,r$ and the same link $`M=\left(\begin{smallmatrix}1&1\\[0pt]1&2\end{smallmatrix}\right)`$ throughout. Seek

```math
 \sum_{j=1}^m f_j^2
 =
 \sum_{z\in\{0,1\}^k}
 l_{z_1} r_{z_k}\prod_{i=1}^{k-1}M_{z_i z_{i+1}}
 \prod_{i=1}^k (u_{i,z_i}^2+v_{i,z_i}^2)
```

on every real tuple. Each amplitude is homogeneous linear in each stretch, with arbitrary real coefficient vectors and one common, freely chosen binary tree. Count all outputs and expanded edges including the explicit self-products and final sum. Only the final equality is required. The bounds are structural, with real scalars.

The prediction recorded at `a8d135b3373aa664df9de15b43f8d5065ccfcfbd` was superpolynomial cost via compatibility of the Gram constraints across cuts. **Keep that as an unproved conjecture. Change the proposed test.** The two-site solution cancels different orientations with different weights. Leading coefficients need not vanish. Low cost need not bound the number of directions of a given solution. The rank-one reset control even permits the maximal count of exceptional prefix coefficients. The next discriminating question is whether cancellations on an uninterrupted chain can sustain the large negative subspaces below on many cuts while retaining polynomial shared ranks. Counting failures alone does not settle it.

## What holds without restricting the output directions

* [Inertia](inertia.md) derives four quadratic forms from the actual vector at each chronological cut on the binary slice. They vanish at every reachable prefix. Count a cut when an individual form has negative index at least a sixteenth of the joint prefix rank. For $h$ such cuts one has $`k\le8h+3\log_2 m+5`$. Extending just those equalities to the full spans everywhere would cost at least $`2^{(k-4)/2}`$ outputs. The test repeats after fixing any omitted stretches to have positive mass in both states. It applies without assuming a circuit for the vector.
* [Tree cuts](tree.md) transfers this obstruction to the layout itself, conditional on the external price premise below. Write $`L=\log_2 k`$. A polynomial-output solution on any proposed layout admits either a real restriction with many such failures on nested edges, or one with at least $`k^{1/50}`$ disjoint subtrees whose joint ranks $r$ are at least $`2^{\sqrt L/20}`$. In the second case each subtree has **no** linear subspace of dimension $`r^{L^{-1/16}}`$ or larger satisfying all the quadratic identities of the reachable inputs. The spaces are recomputed after restriction. The proof uses six rounds of selecting separated groups. This alternative is necessary and may be feasible.
* [Mixed coefficients](profile.md) gives a second necessary condition. On separated intervals use $q$ prefix choices per interval. If the normalized vectors of these words have $B$ nonzero mixed classes in their squared norm on the new letters, then the product of the $t$ new sums of squares has a representation by $`m+B`$ products of multilinear forms. Conditional on the price bound, $`m+B\ge 2^{\Omega((\log k)^{5/4})}`$ for $`t=\lfloor\sqrt{\log_2 k}\rfloor`$ and $`q=\lfloor\sqrt k\rfloor`$. Each exception requires opposite signs in the orientation expansion. A single binary character for each difference, or reuse of a normalized Gram for $k$ different homogeneous weights, forces $`B=0`$. Neither follows from the assignment.
* [Universal readout](readout.md) tests changing that extraction. One linear readout independent of the solution needs exactly $`\lceil q/4\rceil`$ copies for a $q$-variable squared norm. This lower bound even tests polynomial solutions if one such family exists. Independent block readouts with Cartesian support pay at least $`(q/4)^t`$ copies. A joint or solution-dependent extraction is open.

## Construction, restricted obstructions and controls

| Evidence | Decision |
|---|---|
| [Signed chunks](chunk.md) | A chronological common tree with $`2^{O(\sqrt k)}`$ total cost for arbitrary nonnegative links. The exponent also follows from the earlier [cuts](../cr-free-range/edges.md) at `a97a9ffb9f41b6ef433508a7bf5a3e7cbe995780`. The explicit linear labels and quadratic signs enable a matched test. |
| [Run parity](run.md) | On the binary slice assume normalized coefficients are a quadratic sign times a direction indexed by a linear binary label. Polynomially many labels and polynomial total edges cannot coexist on any tree. Distinct coordinate labels require $`2^{\Omega(k^{1/3})}`$ cost, improved to $`2^{\Omega(\sqrt k)}`$ for chronological layout. Arbitrary implicit labels remain outside this conclusion. |
| [Two sites and resets](reset.md) | The exact output minimum is six for one positive full-rank link and four for rank one. Separating full-rank pairs by rank-one resets gives 32 outputs for every length, even with all tested prefix classes exceptional. The fixed-link [transport proof](../cr-switch/link.md) at `56b972c0ee379624a0b86730288326bba0043a5f` uses additional assumptions on the operators and incoming vectors. |
| [Varying strength](contrast.md) | Sufficiently large explicitly bounded positive homogeneous weights force superpolynomial outputs under the price premise, even allowing new directions for each weight. The threshold grows with length. Conversely a polynomial answer here would cover independently varying cross ratios in $`[8/9,9/8]\cup\{1/2,2\}`$ by constant insertions. |

## What transfers to Boolean inputs

For fixed stretches with two estimated alternatives on each, the missing hypothesis is exactly the outer identity in [cr-free-range/lift.md](../cr-free-range/lift.md#statement) at `a97a9ffb9f41b6ef433508a7bf5a3e7cbe995780`. For total Boolean size $N$, fixed internal bond, polynomial estimate width and polynomial log distortion, an outer cost $S$ gives $`(N+S)^{O(1)}`$ compiled edges on one common tree. The construction here gives polynomial cost at $`k=O(\log^2 N)`$. A polynomial identity for arbitrary $k$ would cover arbitrary numbers of such fixed stretches.

[Optional switches](transfer.md) gives more than the fixed-pattern consequence. Let $w$ bound the width of an unambiguous factor-two winner on each ordinary data interval and let $`\nu`$ be the maximum disjoint packing of exceptional intervals. With $n$ data bits and every choice between identity and $M$ still free, the exact total cost is at most $`(nw)^{O(1)}2^{O(\sqrt{\nu+1})}`$. The repeated graph-digit example has $`\Theta(\log^2 n)`$ disjoint ambiguous scales at polynomial width and is covered. The earlier [linear repetition test](../cr-switch/gap.md) at `b83b72bda1ed9b3e36eb3ee03a75dbde9d2e0f6c` remains beyond this guarantee.

[Transition entries](edge.md) change the formal problem. With an independent variable pair per transition, inconsistent paths have zero coefficient vector. The prefix restriction then gives exact composition at width two, so the price premise forces superpolynomial output count. The same result holds on the private Boolean edge flags with the specified per-layer degree cap. Removing that cap permits a polynomial exact vector for the very same Boolean counter by [cr-joins](../cr-joins/review.md) at `c81ba0cdc223e095732b1c2371513354502855a9`. More generally, a Boolean target can use features outside the prescribed linear span on a stretch. A formal lower bound alone supplies no obstruction to that redesign.

## Attribution and verification

**Uptake.** I adopt the distinction in [cr-attribution/simulation.md](../cr-attribution/simulation.md) at `5a97ba559263c544e9cb92f31404c21b4624352f`. [Quist et al., KR 2026, Theorems 3–4](https://proceedings.kr.org/2026/52/kr2026-0052-quist-et-al.pdf#page=6) convert given outputs. [H. Zhang et al., Theorems 3.8 and 5.1](https://arxiv.org/pdf/2411.12256v2#page=8) cover restructuring and balancing. [Loconte, Mengel and Vergari, Section 2 and appendix](https://arxiv.org/pdf/2408.11778v3#page=11) supply compatible multiplication. I count all copies and squares after constructing one vector. Converting the scalar source and squaring it gives its square, which need not equal the source. The binary branching support example in [cr-scope](../cr-scope/projection.md) at `ac3ec6a93c4782a325561964ef29d2cc8df898f1` also explains why the [Zhang chain comparison](https://zenodo.org/records/25632540) cannot exclude a redesigned tree. The broader [Open Question 1](https://arxiv.org/pdf/2408.11778v3#page=6) remains open here.

**External premise.** Conditional steps above use the [Euclidean prices preprint of 24 November](https://raw.githubusercontent.com/openai/math/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex) and [Sra v1, Theorem 3.2 and Corollary 3.3](https://hexagonmath.org/pdf/2611.01066v1#page=6) as in [profile.md](profile.md#quantitative-implication-under-euclidean-prices). I checked the statements and substitution. Their proofs remain external. No such premise is needed for the signed construction, its label obstruction, the four-test inequality, the linear readout bound, the six-output minimum or the switch upper bound.

**Search limits.** The scoped index, local text and semantic search, primary texts and scholarly graph were compared for compatible squares, orthogonal designs, composition, operator invariance and polynomial minima. The academic snapshot includes CS citation data to 10 November 2026, Crossref-to-arXiv to July and arXiv metadata to 25 December. Some local vector indexes fell back to text. The search included preprint and published identifiers for the AAAI comparison. The December records and DOI matches have incomplete references or citations. No independent priority or review verdict is claimed.

**Evidence.** Each linked note records the proof, its limitations and replay commands. Set `T` at the repository root as below. The ten Python files test finite examples and arithmetic. The ten Lean files check 34 local steps at trust zero with warnings as errors. Their axiom reports use a subset of `propext`, `Classical.choice` and `Quot.sound`. Global reductions, size bounds and the growing-parameter arguments are hand proofs. The independent review priority is [the signed overlap calculation](inertia.md#two-steps-of-rank-growth) followed by [simultaneous extension and the six rounds](tree.md#simultaneous-extension-across-independent-blocks).

```sh
T=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-paired-chain
for part in chunk run profile reset transfer edge contrast readout inertia tree
do
  python3 -B "$T/$part.py" || exit 1
done
node graph/github_math.cjs "$T/"*.md
node --test graph/test_markdown_math.cjs
```
