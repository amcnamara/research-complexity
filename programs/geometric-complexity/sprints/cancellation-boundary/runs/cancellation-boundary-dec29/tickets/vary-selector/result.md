# Varying the selector does not remove the depth obstruction

**Decision for BRIDGE and the [faces obligation](../../../../../../OBLIGATIONS.md).** Retire the proposed shortcut of choosing a more favorable correlation image while losing only $`O(\log n)`$ correlation bits. A single inexpensive addition defeats every such choice on the two supplied terms, even if one chooses real maps and all the exposing prices after seeing the addition. [Independent review](../check-images/review.md) at `53165d86392c7de331635872584c185466795409` confirmed this statement on the four files at `3f4cf0acfbd04c10782285618089db6f81e4c054`. Those files are unchanged. The extensions below are **candidates**.

## The reviewed counterexample

Let $`C_n`$ be the hull of binary singles and unordered distinct products, $`D=n+\binom n2`$, $`m=n-k\ge2`$, $`k\ge0`$, $`p\ge1`$ integral. Choose [one full-dimensional indecomposable rational pyramid](windows.md) $T$ with at most

```math
2D+2+(2p+2)J,\qquad
J=\begin{cases}
3^{k+1}7^{2k+4}& n\ge3k+5,\\[0pt]
2^{4n}& n\lt3k+5
\end{cases}
```

lift inequalities, with free equations. Take any finite chain of whole maximizing faces and real linear maps taking $`C_n`$ exactly to $`C_m`$. Write $`T'`$ for its action on $T$ using the same scores. For **every** nonempty terminal polytope $S$, computing $`h_{T'+S}`$ to unit absolute error at all integer prices of infinity norm at most $`12\cdot 2^p+6`$ forces

```math
1+2^{p-1}\le L\prod_{i=1}^d(1+B_i).
```

Use finite signed real affine and maximum networks with biases, constants and arbitrary reuse. Count maximum depth from inputs and constants, charging $`B_i`$ as the sum of $`\binom{s}{2}`$ over physical maxima at longest depth $i$ with $s$ slots each. Allow a free final maximum over $`L\ge1`$ outputs. At $`p=n`$ and polynomial $`L,\sum_iB_i`$, depth is $`\Omega(n/\log n)`$. At logarithmic loss and polynomial $p$ the addition also has polynomial wiring and binary description.

For any supplied identity $`C_n+Q=R`$ add $T$ to each side term $`Q,R`$. Both new supports satisfy the bound after every allowed chain, since exposed faces and linear maps preserve sums. The identity does not assume cheap lifts exist for both terms. A redesign can remove $T$ whole. On the [matching product control](samples.md#matching-control) both enlarged lifts really are cheap and subtraction restores the simple cube. An invertible reparametrization transports prices by inverse transpose. The real-input consequence is invariant. The integer radius refers to the specified terminal units, and rational changes require paying for the matrix and clearing denominators. Approximation is tested on the restricted objects. It need not propagate through face restriction.

The point of the [rectangle argument](windows.md#a-small-library-of-directions) is that a list of surviving representatives supplies two independent alternating differences in a short predetermined list. Many arbitrary representative tables might never occur as faces. The upper bound works even on that relaxation. The lower tests below use genuine exposures.

## What changes with the model?

* **Initial mixed copy can vary.** [Sections](sections.md) at `c54d87b708bdcb75b4f22ab26c70bad9c75ce3f7` gives one polynomial pyramid for all clique path copies on $`O(n^2)`$ labels before any choice of paths, readers or downstream maps. The price radius is $`48\cdot 2^p+24`$. More generally the conclusion holds if polynomially many bounded-degree maps on a fixed grid with coordinate sum $`O(n^2)`$ cover the required preimages. The maps may change with the chain. Two close rows with many common columns allow the column positions to be chosen after the rows. This keeps the source differences sparse in unknown coordinates. An arbitrary mixed surjection has no such section guarantee here.
* **Overlapping polygon calls have a threshold.** [Register bound](oracles.md) at `5fa90d8781604d1cb9def8634c617d121f171b10`. If $`J\lt2^k`$ planar supports have affine inputs, one choice of face and projection on any prescribed deletion set turns each into at most one binary maximum. Signed consumers may share everything. With downstream ordinary depth $`d_0`$ and comparison budget $`B_0`$, universal protection then requires $`1+2^{p-1}\le(1+B_0+J)^{d_0+1}`$. Thus for $`p=n`$, polynomial budgets and $`d_0=o(n/\log n)`$, logarithmic loss is the right order in that model.
* **Implicit support gates.** In the [general schedule](oracles.md#statements-and-costs) charge a call of affine dimension $r$ the least number of stages $t$ with $`r\le t(t+1)/2`$, splitting $r$ debits across them. Ordinary maxima of arity at least two cost one stage and their slot pairs. Unary maxima are free. Let $`G_i`$ be the stage totals and $`u=\sum_i\lceil\log_2(G_i+1)\rceil`$. If the graph computes $`h_Q`$ exactly on all real prices, any lift of $R$ has at least $`(3/2)^{n-u}`$ inequalities for $`n-u\ge1`$. The positive lift is unrestricted, including unbounded auxiliary spaces and free equations. For ordinary maxima, $`\lceil\log_2(B+1)\rceil`$ lost bits per layer suffice for total budget $B$. Linear total debit and a polynomial positive lift force at least linear stage depth. A joint optimization need not admit such a cheap decomposition into observations.
* **Cost of completed lists.** [Sampling](samples.md) at `8be9b6caea9e0f1e4574fc8a7b8daf8fb671d77e` gives a nonuniform $`O(n^5(p+2^k))`$ inequality bound for all coordinate selectors, and all real maps when $`m\ge k+8`$. One choice works simultaneously. Selection may use randomness and evaluation uses none. A list meeting every fixing face must have at least $`2^k`$ entries even before the covering-array improvement. This prices that way of meeting the faces.
* **Signed guesses from arbitrary shared lifts.** [Finite test](contacts.md) at `cc2668dbff56945f4ab21f46f074aacc255b1abb`. For one discarded set of size $k$, even allowing a different correct answer on each test and arbitrary overshoots of the others, $H$ signed affine readouts optimized separately over lifts with at most $b$ inequalities each require $`Hb=2^{\Omega(k)}`$ to give the target support to unit error. The test prices have magnitude polynomial in $`k,H,b`$. One lift can serve all readouts. Thus a positive lift and a list of affine guesses for the negative support have this same tradeoff. A difference of two arbitrary optimized values is outside this test.

**Next falsification test.** For BRIDGE, seek a cheap replacement of a given pair after removing common terms, or a quantitative reduction to the priced gate or contact hypotheses. Test first whether the proposed premise survives the matching control and both signed optimizations. For FACE, a distinct limit is a mixed face with no polynomial cover of the stipulated sections. For an independent check of the register result, test a support whose hidden entries cancel retained entries at some weights, with wires skipping several stages. For the list result, test whether a row and a column from different winning grids can still be combined when all auxiliary constraints are shared.

## Provenance and verification

Count the fixed-selector completion step once. [Earlier FACE](../face-transfer/survival.md) at `175b98aac0e0136faccf006a10fb3f48b27d72e6` and [CANCEL](../deep-summand/register.md) at `4e4f14dd3e0acd715a1b9fc637402c6cf96549e3` already covered that case. CANCEL supplied [the polygon lift, line bound with convex additions and matching example](../deep-summand/depth.md) at `bb5e533ce46c6439ec5c783fd82d2e5d04d83891`. Its [flag tests and shifted cuts](../deep-summand/result.md) at `80dfffbf8b3a5cf27b68ccf956e3c5abeba09fd1` use additional output or span conditions. Here the universal addition can lie outside the target. [COMMON](../face-reuse/result.md) at `69f640cbca7ecb66fb06078ee910d523356ac8ba` prices preservation of the old point in a section. [Adaptive prices](../adaptive-prices/result.md) at `401dbbe8dc162d03032386c922043d3054baa632` counts joint observations. Neither premise is needed for the counterexample.

The supervisor supplied the weighted binary register and the separate [finite-box transfer](../../reports/2026-12-29-192116-depth.md) at `720ed8d2bb853df6ec8e6e18545bbf2205740073`. The [exact review](../check-depth/review.md) at `8cc0adacd0a635709d6830de6c9320275e05a665` of [the earlier register](../face-transfer/projected.md) at `d89cc794046f4455e8069670c14ac220c6a9e71b` covers the loss $`\lceil\log_2(2nB+1)\rceil`$ and corrects the path argument. [Projection review](../check-transfer/review.md) at `5b4c4a34c3cb5082261f5b9682efb0351b181f14` checked the direct path construction and converse at `ba12fc3c5e637c344a42e707c530ef53d5877021`. These verdicts do not extend to the new claims.

Primary comparisons and theorem locators accompany the proofs. The local history, program and semantic searches included rectangle counts, signed moments, low-degree sections, bounded-rank evaluation, support depth, covering arrays and forbidden intersections. Offline metadata covered arXiv snapshot 316 with selected updates through December 29, 2026, S2AG CS v2 of November 10, 2026 with CS citing years from 2020 and abstracts from 2018, and Crossref to arXiv matches from July 2026. Reference and citation samples used preprint and publication identifiers including arXiv 1810.02296, 1401.8138, 1306.5722, 1111.0587, 1711.00891, 2105.10386 and 2303.16015. Local matches were incomplete for the Kővári–Sós–Turán count, Alon's grid theorem, the Flanders–Atkinson lemma and the published forbidden-intersection bound. The notes link the external statements and give the particular elementary arguments where used. The [published forbidden-intersection inequality](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/forbidden-sparse-intersections/A26EB22B5CD8BD135BFCBABE4BC3AFD1) is the external quantitative input in the list test. The earlier [virtual extension bound](https://arxiv.org/pdf/2411.03006v4#page=12) and [maximum depth comparison](https://arxiv.org/pdf/2601.01417#page=2) address different resources. Priority remains open.

All five Python replays and Lean files passed locally. The Lean checks cover rectangle counts, small signed supports, simultaneous polynomial avoidance, the grid center, slope and rank-one estimates, and the translated counts. Each printed axiom set was `propext`, `Classical.choice` and `Quot.sound`. The geometry, LP duality, external inequalities and full network proofs remain human arguments. See the [independent coverage record](../check-images/checks.md) separately.

Run from the repository root with Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` in the sibling checkout.

```sh
set -e
D=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/vary-selector
for f in windows contract contacts samples sections
do
  python3 -B "$D/$f.py"
done
node graph/github_math.cjs "$D"/*.md
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Rectangles Moments Register Contacts Sections
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$D/$f.lean"
  done
)
```
