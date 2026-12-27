# GLOBAL · cost after eliminating negations

**Candidate structural result for the circuit obligation.** The checked disjoint argument has the right worst-case residual order even allowing adaptive overlap. A single cheap network of physical producers suffices to witness the limit. At the critical logarithmic order one product can be tabulated within the cap. But one output required to solve **all** overlapping embeddings of even the one-edge game already contains the binary span window question, under the separate minor premise below.

## Decision and quantifiers

Keep the first valid labelled choice of [the four-regular construction](../l2-uniform-host/proof.md) at `3b08d31999346ead42f6f26b64432e6cfdf6d510`, with all tie breaks and the singleton charge at the first core vertex as in [the cap comparison](../../reports/2026-12-27-170342-rank-budget.md) at `0a2da9124592e0ddc1f568b36a2af4256162a328`. Make these choices at each sufficiently large order $v$ before all budgets. Every compliant choice with the same constants works. Use the $`P=16v`$ two-address ports. Require exact acceptance above every coherent row and rejection below every enabled column, and leave all other answers free. Count physical binary AND, binary OR and unary NOT once, including input complements, with free wires, inputs, constants, depth and reuse. Allow arbitrary redesign. Logs are binary.

1. [Comparison rule and counter](counter.md), [disjoint lower guarantee](scale.md). Fix one prefix of $d$ NOT outputs in all their uses and apply the first-mismatch guards. Allow arbitrary adaptive selection of one full product with a fixed source answer per directed input rectangle. The worst guaranteed order is $`\Theta(v/2^d)`$ for $`v\ge8\cdot 2^d`$. For one common selector DAG, every successful product has weight gap at most $`\lfloor(15v-16)/2^d\rfloor`$, halving with integer rounding at each step. [The exact price](gap.md) of a connected source is attained on every induced piece up to half the host order. This sharpness is about feasible comparisons.
2. Take $`k=\lceil\log((15v-16)/(18\log P))\rceil`$. At this growing saving, the selector plus even one chosen single-label image task of degree at most four per final prefix costs $`o(P^8)`$ for separate answers. [Full row tabulation](counter.md#the-polynomial-cap) suffices, with an analogous single-product bound for every fixed $`a\gt1`$ after a constant shift. **Correction.** The first intermediate `c6009ec546d370483ea033537af82461ac5a5ef4` omitted row locality for the sharper tree computation on images. [The corrected proof](gap.md#pay-for-the-residual-on-the-original-host-inputs) at `671aa12fd69a6f01f092dc7b6f9e114830e77aae` includes a counterexample. The chord calculation with 84 in place of 18 applies to the source itself or tuple-determined row bits.
3. [Answer lists](lists.md), [boundary estimate](boundary.md). A list of $l$ possible vertices per position gives $`n\le l(W+4)`$ on a connected source of order $`n\gt l`$ and gap $W$. On bounded-degree bridgeless expanders, if every list misses $h$ vertices then $`W\ge c\min(n,\exp(c h))`$, with matching form up to constants in the exponent over arbitrary word encodings. In particular the linear price survives very long lists. Even on the checked lifted pieces the order bound survives lists naming a fixed small fraction of all vertices, by pulling back to the expanding socket graph and its central bridgeless component.
4. [Joint tests](joint.md). All small geometric trials with a local odd slope component admit a single cheap monotone answer at a constant shift of the budget. In contrast, common monotone tests for every two-vertex product in intervals widened down by 30 layers suffice for full separation using one shared selector. The one-round guard keeps the selector dependent only on a histogram of original vertex tables.
5. [Exact width comparison](span.md). Let $`J(G,I)`$ be the minimum size of **one** monotone answer for all wire-only two-vertex products with all six images at a common weight in $I$. Let $`H(n,d)`$ be the worst binary span cost on $n$ independently enabled columns and an interval of at most $d$ weights. For any $d$ consecutive weights $`I\subseteq[3v,6v]`$, under the stated minor premise,

```math
 n^2\le c v/\log v
 \quad\Longrightarrow\quad H(n,d)\le J(G,I)\le H(P,d).
```

There is no selection or map input to that output. One such interval of logarithmic width occurs inside a terminal bin of the counter. Even a polynomial bound on one prescribed interior interval of growing width per order would settle the polynomial span-window question, allowing a change of exponent.

## What remains open

Write $`K_a(P)`$ for the least NOT count at size at most $`P^a`$, or infinity if infeasible. The [checked lower bound](../l2-check-uniform/review.md) at `a5152c21b5bcc4cd3d59f9aecc257d41ff818359` still gives

```math
 \log(2C_k+1)\ge c(\log v+v/2^k),\qquad
 K_a(P)\ge\log P-\log\log P-O_a(1).
```

Here $`C_k`$ is the minimum size allowing at most $k$ NOTs. The proof assumes simultaneous induced expanding packings on one bounded-degree skeleton at each sufficiently large order $N$, covering a fixed fraction for every integer size from $`\lceil\log N\rceil`$ to $N$. It also assumes McGuire's Index lifting at fixed alphabet $`2^{32784}`$ from a rectangle DAG of size $s$ to rational polynomial calculus degree $`D=256\lceil\log(2s)\rceil`$, and the connected Tseitin obstruction for odd charge and order at least four requiring minimum inclusive middle-third boundary at most $`3D`$. See [the checked statements](../l2-check-uniform/review.md#inputs-to-the-implication) and [the external release](https://github.com/shmcg/lifting/tree/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG). I did not rebuild that release. The external minor theorem enters (20) separately.

**No improvement to the unrestricted NOT bound is claimed.** A cheap selector with cheap individual residuals may require an expensive common continuation. A correct unrestricted-size example with these producers is given in [the counter proof](counter.md#where-the-argument-stops). No size-$`P^8`$ implementation at a growing saving is known from this argument. Conversely, arbitrary producers need not tie on an interval. The next distinct test is whether one can force high **simultaneous** cost on the successful two-vertex products of some prefix for every small producer network, without imposing total weight or a histogram on the network. Even for weight selectors the span comparison leaves the cost at growing widths unresolved. This is a statement about a partial circuit problem only.

## Verification by the author

* [Prices.lean](Prices.lean) verifies the ordinary and discounted integer charges from the affine span and normal counts, the endpoint summation given coverage, the interval implication and integer halving. [Flux.lean](Flux.lean) proves diagonal summation given the character eigenvalue and expansion, the zero-boundary identity with unnormalized sums, and the squared estimate given the two energy bounds. Across eight declarations the only reported axioms are `propext`, `Classical.choice` and `Quot.sound`. The graph, coding, interpolation and circuit arguments include hand proofs. No independent verdict is asserted.
* [prices.py](prices.py) checks 65,808 nonempty point sets and 262,938 endpoint prices through degree four, and 889,044 normalized columns on all 771 connected labelled graphs of orders two through five. Padding changes the comparison in 662 graphs.
* [counter.py](counter.py) uses 450 lanes on a four-regular eight-vertex example, with 2,942 sorting gates, 246 flag and selection gates, six NOTs and 24 wrapper gates besides the truth calculation. It checks 57,150 prefix cases. An induced star of gap five survives through depth four. A cycle of gap eight stops at depth three. It checks the tree computation on these maps and reproduces two missed positives under the false nonlocal inference.
* [boundary.py](boundary.py) checks all 256 row predicates on the triangle and 257 sampled or prescribed predicates on four complete vertices. In 26,196 mask and list cases with one edge deleted the exact flux agrees with its spectral expression. In 186 cases positive flux uses only shores larger than half. This finite law tests identities, without approximating the asymptotic thinning constants.
* [joint.py](joint.py) tests the complete graph of order five on all rows, all normalized columns and prescribed enlargements or erasures. With the single guard it constructs 3,072 positive and 23,808 negative products, testing 430,080 source words including the closures. The maximum drop is 30. The iterative pruning control tests 327,936 words and changes the weight used for selection.
* [span.py](span.py) uses a concrete four-regular completion of order 90 and the three columns of the nonzero binary vectors of dimension two. It checks every input at 274 offsets, with 1,370 positive and 822 negative witnesses, 13,152 tied raw images and 35,072 closure words. This test builds its own routed example. It does not test the external minor theorem.

Replay from the repository root with Lean 4.19.0 and built Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Override `PACKAGES` if the pinned dependencies are elsewhere.

```sh
set -e
t=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-residual
for f in prices counter boundary joint span
do
  python3 -B -Werror "$t/$f.py"
done
node graph/github_math.cjs "$t"/*.md
packages=${PACKAGES:-"$HOME/Workspace/math/.lake/packages"}
export LEAN_PATH="$(printf '%s:' "$packages"/*/.lake/build/lib/lean)"
for f in Prices Flux
do
  (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/$f.lean")
done
```

## Priority and source coverage

[The earlier two-address interface](../l2-same-host/interface.md) at `b3b3b02857863019bc0820cc1f63097e470350c5` counts nonincidences between points and affine hyperplanes. [The dense star law](../l2-mass/stars.md) and [the spectral test](../l2-mass/spectrum.md) at `84b18df185282c0c292a9ef0d58d37215e8b0882` give the local rigidity and active-cut precedents. Here the endpoint discount optimizes the **weight gap**, and the boundary calculation deals with lists of answers on arbitrary global encodings. The entropy deficit inequality is the chain-rule idea of [Madiman and Tetali, Theorem V and Corollary VII](https://arxiv.org/pdf/0901.0044#page=11). It is proved in the needed form in (12).

The [shared layer calculation](../../reports/layers.md) at `1c24fffd0d411e7ca08f80817fd18daacab3ecef` already prices a digit decoder. See [Markov's inversion result as discussed by Blais et al., Section 2.1](https://arxiv.org/pdf/1410.8420#page=4), [the negation-limited inverter abstract](https://epubs.siam.org/doi/10.1137/S0097539794275136) and [Batcher's sorting networks](https://doi.org/10.1145/1468075.1468121). [Kardeş v1, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) use blocks of layers for fixed savings on total monotone functions. [Andrades v1, Theorems 1.1 and 2.1](https://arxiv.org/pdf/2611.41792v1#page=2) concerns CLIQUE and covers boundary edges by monotone tests using the Amano–Maruoka reduction. These precedents motivate the comparison with one common output on a full product of a partial problem. The selector and the disjoint argument themselves are prior techniques.

For (20) see [the earlier affine projection](../l2-escape/projection.md), [the port span representation](../l2-escape/bounds.md) at `79d997fc471f24135a695d148b0d44f9291dbf96`, and [the histogram argument](../../reports/2026-12-27-171842-profiles.md) at `5269bf6978608dfbb7eab23e3fbbaf69ca6fa073`. The additional claim is exact membership of each projected word in a **six-image, equal-weight wire product** inside one prescribed interval. [Chuzhoy and Nimavat v2, Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=3) is used as an external existence statement with its vertices-plus-edges convention.

I searched the shared program, historical and semantic paper indexes for negation restrictions, thresholds, span, Fourier and projection terminology. Local history was stale. The offline academic snapshot covers S2AG CS from 10 November 2026, July Crossref links and arXiv updates through 25 December. I checked both citation directions under the arXiv and DOI records for `2612.00464`, `2611.41792`, `1410.8420`, `0901.0044` and `1901.09349`, plus the Markov, Batcher and negation-limited network records including both conference and journal identifiers for the last. Recent preprints had gaps in reference coverage. The direct Markov and Batcher publisher pages and the indexed CLIQUE edge-packing record `10.5281/zenodo.25165297` could not all be inspected in full. I checked the indexed preprints and journal abstract cited above and have not reconciled every edition. Priority remains open.
