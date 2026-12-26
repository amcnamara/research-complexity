# ORDER decision · mixing block sizes

**Candidate ceiling for a specified family.** Let $`L=\log_2 n`$. A feasible signed dual in [the family of (32)](local.md#statement) has objective at most $`2^{L^2/4+O_r(L\log L)}`$. This limits a method of proving lower bounds on real coefficient mass. It leaves the unrestricted optimum open.

Use the ordering principle on $\binom n2$ bits. A column specifies a full outgoing star or a directed triangle and arbitrary extra comparison literals of either polarity. The proof is an exact real identity on all tournaments. Evaluating it on a signed measure with absolute mass at most one on every column bounds its total mass by the absolute coefficient sum. No restriction is placed on degree. The dual family here uses one law at each row budget $k$ and leader count $m$, with the rank moments and exact zero above the character cutoff of [the response lemma](response.md), sources removed, and a transitive tail. There are no errors in the required identity or in the definition of the tests.

Allow every integer pair with $`k\ge\lceil(\log_2 L)^2\rceil`$ and $`(2k+1)2^k\le m\le n/L^{10}`$. Arbitrary real weights can mix budgets and sizes. Aggregate label weights at each pair. At fixed $k$ mark the midpoints of changes of sign between occupied sizes in coordinate $\sqrt k\ln m$. Require at most a fixed $r$ such midpoints per unit interval. Then some actual triangle refinement has absolute mass at least $`2^{-L^2/4-O_r(L\log L)}`$ times the sum of the absolute aggregate weights. The objective is the sum of those weights. The assertion includes every signed combination on the dyadic grid and every fixed number of adjacent sizes per budget. A coupling of nested placements with unchanged marginals leaves a linear combination unchanged.

## Review targets

The strongest statement and all its mathematical dependencies in this folder are at `a969b73a9fd97699e123f2f2761f01ef8f2c5132`. No independent verdict is claimed.

1. Start with [the grid theorem (8)](grid.md) and [triangle extraction (4)](response.md). The grid needs only $`L^2`$ specified refinements and gives a separate decision with no hypothesis on the signs there. Disjoint partial stars make the response vanish above the test budget before deletion. Check the case of one missing row in (4) and the source intersection in (7). The [supervisor calculation (2)–(4)](../../reports/2026-12-26-053558-truncated-mass.md) at `b121d45f6e3cbf2fb67337acb04b9c3c9828c431` resolves the mixed-profile concern. We use the normalized difference bound on fixed, potentially different profiles, with its proof in [the quantitative premise](response.md#the-quantitative-premise). No independence of label profiles or clipping estimate is needed.
2. The [integer formulation](sizes.md) gives the shape of the response and the gap widths for all sizes. The [sampling reduction](slope.md#exact-reduction-to-sampling) conditions on precisely the triangle and the active centers. The [first derivative argument](changes.md) treats separated sign changes. This intermediate conclusion is optional for the strongest theorem.
3. For [the general result (32)](local.md), check [the smooth extension](smooth.md), particularly the impossible samples newly included by (28), the complex comparison (31) and its normalization by $`\beta_0^k`$. Then check interpolation at possibly very close sign changes, the local error in (34), and the approximation of finitely many fixed tests in the sum of derivative suprema. A factor $`n^{4r}`$ is paid once after the recurrence. Repeating it at every budget could change the leading constant.

## Verification coverage

The supporting files at `72c6def7d0af98d589f864a3ef61be4f0c9c34ae` passed the following checks.

* [Rank and character sums](stars.py) checked 505 marked-order cases and 706 pre-deletion triangle cases, using [the gap implementation](../ge-order-peak/gaps.py) as at `86bdb0850df64e66d66cf8498e6ff1c2e57df56a`. For $m=20,21,23$ with $k=2$ the relative order law is uniform through ten labels. At eleven the first two positions both marked give eleven times the uniform sum. Two stars of five leaves each give $-29/24576$ on a triangle, versus $169/73728$ under an unjustified extension of the product formula. The exceptional occupancy estimate matters.
* [Sampling](sampling.py) checked 87 exact projections and changes of sample size. In 51 the newly possible hit count contributed. For $n=4096$, $k=3$ and matched sizes $128,256,512$ the normalized dyadic responses peak at the intended tests. Two tests with opposite slopes separate each matched size from its successor, with margins of order $1/m$ in these examples.
* [Alternation](alternation.py) checked all 256 sign patterns on an irregular eight-point mesh and exact spacing losses of powers one through ten on rational coordinates. The sampling polynomials agreed at 324 nodes. Discarding sets impossible at the expansion point changes 18 of 24 first derivatives. Both sampling scripts concern the reference product. They do not compute the full signed measure or verify asymptotics.
* [Scales.lean](Scales.lean) proves the source edge count given exact cover cost, factorial rescaling, the scalar recurrence and perturbation absorption. [Local.lean](Local.lean) proves the summation and absolute recovery inequalities given signs, interpolation error and margins. All five declarations report only `propext`, `Classical.choice` and `Quot.sound`. The measure construction, combinatorial extraction, analytic estimates, interpolation premises and their assembly remain hand proofs.

Run at repository root with Python 3.14, Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -e
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-order-scales
for f in stars sampling alternation; do python3 -B "$d/$f.py"; done
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && for f in Scales Local; do
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/$f.lean"
done)
```

## Closest comparisons and next decision

[Potechin and Zhang, ICALP 2024](https://doi.org/10.4230/LIPIcs.ICALP.2024.117), Definitions 5–9 and 30, §4 question 2 and Appendix C Theorem 32 give the model, external question and $`2^n-n`$ upper comparison. Their [preprint §4.2](https://arxiv.org/pdf/2205.03577v1#page=15) gives finite experiments. The [reviewed integer construction](../ge-check-two/review.md) at `56464b631f16faf61c752bee85b0ce4d15356ea7` gives the closer general upper exponent $`L^2/2+O(L)`$. For bounded leading intervals [the rational list (20)](../ge-primal-sharing/lift.md) at `f1a032d51733060ecfbd2f1223356a5cec79f05e` and [the integer extension](../ge-primal-intervals/coherent.md) at `dcdc4ca1fafe2fe039e70e810c5df4e4d4a64441` are polynomial at fixed interval size. Even the latter estimate $`n+3^K\binom nK`$ is too large at $K$ of order $\sqrt n/L$.

[CHECK](../ge-check-seven/review.md) at `15c281545b822697ed307b41e2dfbbfcd765b87c` confirms the original real lower exponent $`L^2/4-O(L^{3/2}\log L)`$ at `7dc259d7786f0365906407946d239a1175225214`. That verdict excludes the [exact-cutoff refinement](../ge-order-peak/exact.md) at `23815365fee47d73d610e1388f72c4366eb44aac`. The latter candidate uses a pair on our grid and would match the ceiling up to $O(L\log L)$ in the exponent. The ceiling does not assume either lower bound.

I compared the program index by lexical and semantic search, the academic graph, public searches on ordering and total coefficient size, and the primary sources. The [earlier comparison](../ge-order-growth/verification.md#published-comparison-and-priority) records neighboring results. Rechecking references and citations in both directions under `arxiv:2205.03577` and the conference DOI resolved the preprint only in S2AG. Its citing hit concerned unary Sherali–Adams for clique. The graph reports S2AG CS v2 of November 10, 2026, Crossref to arXiv through July 2026 and arXiv metadata through December 25, 2026. Coverage is partial. The priority of the obstruction remains open.

**Next decision.** Independently test (8) before (32). To escape (32) without changing the model, a sequence improving the leading constant must have unbounded local sign changes. A distinct adverse test would apply growing-order signed differences to nearby sizes and measure both the retained total mass and the largest actual refinement, including terms outside uniform occupancy. The small response of any one smoothed test alone cannot decide it. Changes to high-cover moments, multiple completions per pair, observed-comparison corrections and arbitrary signed tournament laws also remain open.
