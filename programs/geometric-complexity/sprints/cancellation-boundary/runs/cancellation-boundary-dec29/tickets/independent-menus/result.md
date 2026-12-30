# Independent adaptive menu prices

**OBSTRUCT · Candidate for the third obligation.** A constant fraction of all menu directions is required on **one path of one graph**. With $`m=k^2`$ active rows, $k$ even, $D=m(m-1)$ alternative prices, polynomially many polynomial-order matching graphs and all sufficiently large $m$, the maximum individual rank obeys

```math
h\gt 2^{-25}m(m-2)-\sqrt m .
```

This holds even after minimizing over both supports in the difference on the prescribed three-interaction slice. It closes the order-of-growth gap left by [the earlier adaptive comparison](https://github.com/amcnamara/research-complexity/blob/401dbbe8dc162d03032386c922043d3054baa632/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/adaptive-prices/result.md). That comparison forced $D-o(D)$ **joint** directions at a specified center, and only order $m$ on an individual path for polynomial projected width. Here the expensive input may vary with the representation. Since every joint span has rank at most $D$, the new bound implies a constant fraction of even the largest joint rank. A near-full individual rank remains open.

## What is measured

On [the fixed menu slice](menus.md#precise-test) each deterministic procedure adaptively reads linear forms, with exact answers. Its history can select the graph, mandatory vertices, arbitrary signed affine prices per covered vertex, an affine offset and constants per selected edge. It then maximizes over matchings covering all mandatory vertices. Parallel edges, optional vertices, redesign and shared calculations are allowed. Every additional raw edge direction counts. Take the maximum over procedures. Count the span of the observations supplying **one** procedure, including the shared answers it uses. No earlier price-dependent optimization result can steer the reads or supply its final graph. The probability measure in the proof tests deterministic representations. It imposes no average-case accuracy promise.

| Guarantee | Conditions |
|---|---|
| [Exact real](insertion.md#quantitative-version) | Borel rules and finite executions. Any common compact convex support, with no width or question-height cap. |
| [Uniform absolute error](menus.md#precise-test) | Error at most $`\lambda\epsilon/16`$ with the scale in (1) there. The tolerance is inverse polynomial in dimension and projected width $H$. A translation is free. |
| [One rational grid](grid.md) | Arbitrary decisions, error at most $`\lambda\epsilon/256`$. Use the stated denominator from the height bound for every rational question on the restricted input. There is no height cap on leaf constants or vertex slopes. A single unrestricted real row could encode any preassigned finite grid. |
| [Minimum over pairs](prefix.md#minimum-over-pairs) | The positive graph must approximate the target plus a convex support. Add any negative support approximation error to the error on the difference. Use an actual or uniform projected width budget for positive tolerance. |

## Proof dependencies

1. [Changing winners and reflecting missed signs](menus.md#a-distribution-on-simultaneous-ties) uses a random half of each block's rows and one random alternative label on each such row. Narrow simultaneous tie neighborhoods create independent signs. On each answer fiber an alternating switch between matching winners prevents two good successes on the same orbit of missed signs. Summed over the list, successes with many hits retain positive mass.
2. [Charge one block in one history](menus.md#localizing-the-budget-to-a-single-block) by the trace of the observation projector after adding the block normals. If rank were small, some hit would have small trace. Condition on the other normals and stop before the first question that alone with previous questions nearly captures the tested normal. This keeps the conditional Gaussian variance bounded below by an inverse polynomial. Removing the thin interval costs a factor independent of its thickness. A hit gives a close report in a list of spaces, each extending the observed span by at most one direction.
3. [The insertion estimate](insertion.md#the-probability-estimate-before-normal-conditioning) bounds that event. Add signals in different empty rows where noise correlations, projection diagonals and pairwise projected inner products are small. Given the enlarged word, history and report index, at most one old word qualifies. Two different candidates would differ by a vector nearly in the reported space whose projection is too short. The many available insertions outweigh the simultaneous likelihood cost. No success is assumed on the enlarged words. This is the step giving the constant fraction.
4. [The grid coupling](grid.md#transfer-the-total-mass) preserves the **sum** of successful masses even with different histories and cell shapes. The upper bound also estimates a sum. There is no need for one rounding rule agreed by all graphs.

For the shortest argument use steps 1–3 and add step 4 for the grid. The [first proof by erasure](labels.md) at [0c0ab1844](https://github.com/amcnamara/research-complexity/commit/0c0ab1844359056ca4071aadf8291b34cfd3414d) gives $`\Omega(D/\log m)`$ and is independent of the stronger probability estimate. The new argument bypasses its spectral cutoff, stopped columns and Bernoulli conditioning. It uses the same orthogonal Gaussian experiment and mixture calculation.

## Opposing tests and allocation decision

[The comparisons](prefix.md) separate price rank, precision, maximum depth, sharing, graph size and the matching primitives. A shared prefix of subquadratic observation rank plus subquadratic binary maximum count leaves $`\Omega(D)`$ in the corresponding cost on one continuation. Width times maximum depth can pay this cost, as can direct residual edge rank. This gives no maximum-depth bound with unrestricted width and inputs.

* [CANCEL's optional terminal leaves and bipartite path summand](https://github.com/amcnamara/research-complexity/blob/b809fff95df6a8096663837e8de0dbd3526853a3/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/signed-control/menus.md) are the controls. Count the terminal-leaf construction once. The two-interaction minimum is zero. Adding the same path summand to both terms makes each target separately require $`\Theta(D)`$ rank, while the difference retains minimum zero. The path summand itself has high minimum and an ordinary flow lift of size $O(D)$. With an unrestricted list even that summand has a zero-rank representation by $`2^k`$ alternatives, one choice of the two branches per block followed by independent row stars.
* [RED's shared conversion](https://github.com/amcnamara/research-complexity/blob/70f2703fdc5adf744744c144b47acab0fff42128/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/witness-transfer/squares.md#matching-upper-bounds-with-reuse) converts supplied flows with at most $128m$ binary minima. The number of expanded affine formulas cannot be charged as physical gates. On the path summand, [one earlier matching witness](prefix.md#allow-an-earlier-matching-to-reveal-its-witness) supplies enough labels that the second matching needs zero observations. An invertible linear pullback preserves the bound when both terms and probes move. An [uncharged nonlinear recoding](prefix.md#an-invertible-nonlinear-recoding-on-the-control) reduces the path control to at most $m$ reads.

For **REUSE**, retain the individual lower bound for preparations with paid raw inputs. For **BRIDGE** and **SLACK**, the first missing implication is that cheap representations of the difference must induce a matching preparation with small observation rank and no free earlier optimizing witness. Test that implication on the path summand before using it. The bound alone implies no lower bound for arbitrary lifts or signed circuits. No construction for unrestricted three-interaction scores is asserted.

## Prior work and priority

* The [supervisor's fixed price comparison](https://github.com/amcnamara/research-complexity/blob/e0f525851b3d3e122363a452c917007d5ad25067/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-29-185116-edge-prices.md), [CANCEL's menu family](https://github.com/amcnamara/research-complexity/blob/b809fff95df6a8096663837e8de0dbd3526853a3/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/signed-control/menus.md) and [the fixed-map error analysis](https://github.com/amcnamara/research-complexity/blob/4bc32cf8c0b5d810124551e1cc5fb8d918aaeed6/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/shared-ports/menus-error.md) precede this work. The previous [adaptive reflections](https://github.com/amcnamara/research-complexity/blob/401dbbe8dc162d03032386c922043d3054baa632/programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/adaptive-prices/separate.md) supply the geometry. The proposed change is to charge independently selected labels on adaptive paths.
* [The earlier discovery schedules](https://github.com/amcnamara/research-complexity/blob/53165d86392c7de331635872584c185466795409/metrics/information-dec20b/j20-value-matching-draw.md#first-discoveries-constrain-two-permutations) and [replacement of short observation prefixes](https://github.com/amcnamara/research-complexity/blob/53165d86392c7de331635872584c185466795409/metrics/information-dec20b/j20-synth-matching-recovery-prior.md#replace-short-observation-prefixes-by-fair-signs) use fresh sign words on triples. They anticipate recording discovery positions in the weaker erasure argument. Dense Gaussian questions mix contributions from several columns at once. The insertion argument instead recovers the added coordinates from the enlarged word and a single reported space.
* [Arias-Castro, Candès and Davenport, Theorem 3](https://arxiv.org/pdf/1111.4646v4#page=8) lower bound expected support error for a Bernoulli prior. [Castro, Proposition 4.2](https://arxiv.org/pdf/1206.0648v4#page=20) compares neighboring support sizes with an expected sensing budget. [Castro and Tánczos, Proposition 11](https://arxiv.org/pdf/1410.4593v2#page=21) also require small expected support loss across neighboring sizes. Here one must bound even inverse-polynomial success for one fixed size, with a list of spaces and a trace restriction on the successful paths. The procedure need never output a support.
* [Price and Woodruff before Lemma 4.4](https://arxiv.org/pdf/1205.3518v2#page=10) orthogonalize adaptive sparse-recovery measurements. The predictable Gaussian mixture calculation follows [Abbasi-Yadkori, Pál and Szepesvári, Theorem 3 and proof](https://arxiv.org/pdf/1102.2670v1#page=3). The estimates used here are derived directly.
* Search covered program and combined semantic history, academic titles and abstracts, and online primary texts for adaptive linear measurements, adaptive sensing, sparse support recovery, strong converses and subspace lists. The local index included the arXiv 316 supplement through 29 December 2026, S2AG CS v2 of 10 November 2026 with CS endpoints and citing years from 2020, and Crossref links of July 2026. Local S2AG citation/reference counts under preprint and publication IDs were 27/0 for [1111.4646](https://doi.org/10.1109/TIT.2012.2215837), 5/0 for [1206.0648](https://doi.org/10.3150/13-BEJ555) and 17/0 for [1205.3518](https://doi.org/10.1137/1.9781611973105.47). The [1410.4593 journal record](https://doi.org/10.1109/TIT.2017.2653802) gave 4/0 and its preprint 1/0. The [1102.2670 preprint DOI](https://doi.org/10.48550/arXiv.1102.2670) and arXiv ID gave 57/0 with no separate journal edition identified. The counts indicate incomplete coverage. Unmatched editions, citation gaps and corrections remain possible. Priority is open.

## Verification status

[Insert.lean](Insert.lean) checks the Gram energy and distinct-insertion contradiction under the stated premises. [Replay.lean](Replay.lean) checks the earlier slot reconstruction, timing and squared likelihood calculation. All five print only `propext`, `Classical.choice` and `Quot.sound` on the [pinned build](insertion.md#reproduction-and-remaining-proof-work). The measure, matching, counting and grid arguments remain author proofs. Independent review should attack the first pure hit before its answer, the use of the same report for two possible original words, and the summed grid transfer when winners have different kernels.

[The insertion checks](insert.py) covered 8,640 valid pairs. [The cell checks](cells.py) found both overlaps and gaps at every refinement and checked 13,122 trace comparisons. [The control checks](prefix.py) covered all 73,984 first witnesses on 15,625 inputs. [The erasure checks](labels.py) covered 3,267 replays. Replaying the cited controls also gave residual ranks $0,12,12$ at four bits, 8,192 directed path transfers and 400 fractional mixtures. These counts verify finite instances and identities only.

Replay from the repository root with the adjacent Mathlib build.

```sh
base=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets
d="$base/independent-menus"
for name in labels insert cells prefix; do python3 -B "$d/$name.py" || exit 1; done
for name in adaptive-prices/sections adaptive-prices/controls signed-control/prices witness-transfer/squares witness-transfer/couple; do
  python3 -B "$base/$name.py" || exit 1
done
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for name in Replay Insert; do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j 2 "../$d/$name.lean" || exit 1
  done
)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
