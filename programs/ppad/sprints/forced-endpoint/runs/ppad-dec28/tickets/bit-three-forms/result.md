# A negative direction for three signed forms

**Candidate for [alternative and mass](../../../../../../OBLIGATIONS.md).** In the synthetic two-board model, **yes**. At $`\ln H=o(n^{3/5})`$ some admissible family has a negative direction in one of the three quadratic forms. This holds even for arbitrarily redesigned scores with errors, counting every input having the specified sign pair. A second argument using exactness gives the stronger bound

```math
 \boxed{\ln H=\Omega(n^{3/4}/\sqrt{\ln n})}
```

for parity. Both conclusions are author proofs awaiting independent review.

## Precise tests

On at most $n$ marks among $`4^n`$ addresses prepare two valid signed right-charge questions before receiving either bit. Charge both complete prints, supplied faces, all inspection including address validation, preparation and all four continuations with $`q_0,Q=2^{o(n)}`$ as in [the observation and cost model](boards.md#shared-implementation). Count every actual full face on either half of each board before cancellation, with cap $H$ per board. Permit arbitrary physical sharing, any valid supplies and any Boolean decoding with the charged observations. First choose both answer functions, weights and decoder. The common top restriction then gives a fixed table and two signed unit expansions. Constant, projection and XOR tables up to flips fail exactness or already have exponential cost. Orient the remaining case to put the exceptional cell at $`(+,+)`$ and complement the target parity if necessary.

For the first result let $f,g$ be the two oriented scores. Define $`F_{10}=f,F_{01}=g,F_{11}=fg`$ with respective sign cells $`C_{10}=(+,-)`$, $`C_{01}=(-,+)`$, $`C_{11}=(-,-)`$. On any good top cube take the further common zero restriction in [the degree calculation](grid.md#consequence-for-two-printed-boards). For each prescribed $`m=\Theta(n^{29/40})`$ the [group argument](forms.md) gives one base, a disjoint pool of $`q=\Theta(n)`$ addresses, one partition into $m$ groups of $`b=\lfloor q/m\rfloor`$ addresses with unused addresses allowed, one cell $`C_e`$, and one real group polynomial $p$ such that

```math
 \deg p\le\left\lfloor m/2-\frac{\ln(4H^2)}{2\ln(2b-1)}\right\rfloor,
 \qquad
 \mathbb E_\mu\left[p^2|F_e|(\mathbf1_{C_e}-3/8)\right]\lt0.
```

Independently in each group the law $\mu$ chooses no mark with probability one half or one uniform mark otherwise. No other data are returned. The polynomial is an analytic direction on this family, with unrestricted coefficients and [separate table costs](boards.md#shared-implementation). The sign-cell bound implies the same failure counting only rejecting-parity occurrences. It contradicts the [parent nonnegativity proof](https://github.com/amcnamara/research-complexity/blob/11ad207e1a4981811c4ac2391e59dc632ceff813/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-local-patterns/groups.md#simultaneous-consequences) under exactness. A bound for one preferred fitted weight would not justify the quantifiers here.

For the second result use the [local correlation argument](grid.md#a-local-parity-correlation) on a separate ordinary Boolean cube. The improved log bound also holds for the [mean total number of faces](boards.md#shared-implementation), with no worst cap premise in that version. At polynomial activity in an outer length $P$, this limits ambiguity to $`O((\ln P)^{4/3}(\ln\ln P)^{2/3})`$ under the probe assumptions. The earlier general lower bound on log activity was of order [square root](https://github.com/amcnamara/research-complexity/blob/74efcdca84fdcdf132a32b2728d4c59a8626145c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layer-gap/tradeoff.md#a-larger-leading-constant). The [previous route to the power three fifths](https://github.com/amcnamara/research-complexity/blob/74efcdca84fdcdf132a32b2728d4c59a8626145c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layer-gap/tilts.md#statement) required an additional upper bound on mixed moment ratios.

Both tests also hold for [real membership weights](tradeoff.md#coefficient-weights-without-integrality) when $H$ bounds the sum of absolute coefficients relative to minimum margin. More generally, on an ordinary $N$-cube with arbitrary real polynomials of degree at most $d$, let $L$ be the larger log ratio of maximum to minimum absolute value, floored at one. [Exact parity by a fixed table](tradeoff.md#degree-and-magnitude-can-be-separated) requires $`d^3 L=\Omega(N^3/\ln^2 N)`$.

## Mechanism and adverse cases

1. [Common restriction](restriction.md). For a mixed power start with an exterior law tilted by that power in a norm just above two. A derivative estimate makes high restricted degrees negligible **relative to the local norm**. A change of measure on a short interval of slopes selects one exterior for all the tests. Controlling each power under its own unrelated exterior would leave a gap.
2. [Lattice and exactness](grid.md). Round the mixed exponents in two directions of determinant one. Split each into two nearby integer halves in those same directions. This keeps the local norm ratio small even on a cube much smaller than $L$. A grid of nearly affine log moments cannot give the designated cells enough mass at all vertices. Exact correctness would force at least $`4/9`$ on each by parity cancellation. Inexactness can avoid this implication only by incurring error exceeding $`5/72`$ in a particular weighted test.
3. [Returning to the prescribed groups](thinning.md). A single randomly thinned base works. A narrow interval controls the moments. A second, broader one bounds a small **exact** factor of the fitted square at every extension, protecting against the cost of a large leftover score. A [change of the group probabilities](forms.md#changing-the-law-while-controlling-group-degree) spends less degree than the slack below half the groups. Average over partitions **after** fitting the weights to extract one negative direction.
4. [Omitted even layers](boards.md#other-omitted-sizes-and-free-answers). The new direction applies to the earlier inexact examples as well. On a [fully priced finite control](boards.md#a-fully-costed-finite-control) all three constant tests pass on one family even counting only correct odd occurrences. A degree-one square on the same family makes two forms negative. Every positive even input is wrong. Exactness is needed to equate the parity-weighted sign to the cell indicator with its prescribed orientation.

**Boundary and next test.** A symmetric answer already gives the [stronger exponential bound](https://github.com/amcnamara/research-complexity/blob/9a44d91305e806ec5456a282fb242d6babaf2faf/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-parallel-counts/layers.md#just-one-symmetric-answer-suffices-for-an-exponential-lower-bound). The gain here is for two unrestricted asymmetric answers. Gate reuse does not remove the actual-face count on a common top set. Freely chosen answers on mixed descriptions outside the oracle protocol have no such expansion supplied by this argument. Neither an unrestricted separator lower bound nor the full exponential price for arbitrary sparse answers follows. A distinct next test is whether the restriction estimate can hold on a fixed interval of norm exponents above two at degree a small constant times dimension. That would permit a constant radial width in the grid and target removal of the square-root logarithm in the denominator. The scalar estimate used here only gives that width shrinking with dimension.

## Exposure and sources

I authored [the local tests](https://github.com/amcnamara/research-complexity/blob/11ad207e1a4981811c4ac2391e59dc632ceff813/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-local-patterns/result.md), [the mixed-power argument](https://github.com/amcnamara/research-complexity/blob/74efcdca84fdcdf132a32b2728d4c59a8626145c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layer-gap/tilts.md) and the earlier [minimum-score](https://github.com/amcnamara/research-complexity/blob/a54ece1d11c9afdd03194bd7ff43800f9265cd92/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minimum-scores/result.md) and [positive-multiplier](https://github.com/amcnamara/research-complexity/blob/72ef5cb9bd261b016e6ae8464e3bf9759378b64a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-positive-corrections/result.md) examples. Before comparisons I predicted that inexact pairs with separated magnitude peaks might pass all three forms. That prediction failed. Restricting each power on its own typical inputs would have left this possibility open. The change of measure and the small exact factor give a common test after redesign.

* **External published estimate used.** Eskenazis and Ivanisvili, [8 September 2020, v2, Theorem 14, equation (28)](https://arxiv.org/pdf/1902.02406v2#page=6), [authors’ copy](https://webusers.imj-prg.fr/~alexandros.eskenazis/bernstein.pdf#page=6), [Probability Theory and Related Fields 178, 235–287](https://doi.org/10.1007/s00440-020-00973-y), give the scalar bound on the Walsh Laplacian stated in [the first step](restriction.md#relative-error-for-one-power). I use their theorem near exponent two, iterate the resulting derivative estimate on distinct coordinates and apply it under biased exterior sampling. The external theorem is accepted as published. Its proof has not been independently audited here.
* Sherstov, [v1, Theorem 2.4](https://arxiv.org/pdf/0910.1862v1#page=16), [journal](https://doi.org/10.1137/100785260), gives the Newman rational sign construction. Multiplying shifts is prior. The [earlier score-only comparison](https://github.com/amcnamara/research-complexity/blob/74efcdca84fdcdf132a32b2728d4c59a8626145c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layer-gap/moments.md#a-sharp-limitation-of-multiplying-the-two-norms) explains the loss from multiplication. Here a polynomial power is analyzed in the original input variables and the curvature contradiction uses a single actual conditional distribution.
* Laurent and Slot, [Theorems 1 and 3](https://arxiv.org/pdf/2011.04027#page=3), [journal](https://doi.org/10.1007/s10107-021-01745-9), analyze polynomial optimization on a binary cube using sums of squares and Krawtchouk roots. The [group estimate](forms.md#changing-the-law-while-controlling-group-degree) instead transports the entire sparse degree space between two measures, including the choices of different marked addresses inside one group.
* Kontogiannis, Panageas, Pollatos and Yan, [v3, Section 4, Lemmas 4.3–4.5](https://arxiv.org/pdf/2609.23879v3#page=23), establish the signed endpoint correspondence. The concrete [seam accounting](https://github.com/amcnamara/research-complexity/blob/11ad207e1a4981811c4ac2391e59dc632ceff813/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-local-patterns/boards.md#printing-and-verification-of-both-boards) is also prior. The new lower bounds apply once the two actual charged counts restrict together.

Priority remains open. I searched the published program and cumulative history, semantic matches, [the academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph) and external sources for intersections of polynomial thresholds, parity, weighted squares, Walsh derivatives and restriction inequalities. Reference and citation searches used the preprint and publication identifiers above where available, including `10.48550/arXiv.2609.23879`. The local arXiv metadata window reached 25 December 2026, Crossref links to arXiv July 2026, and S2AG CS 10 November 2026 with citing years from 2020. Historical and DOI vectors had staleness warnings. The cited Laplacian paper lacked a resolved local S2AG identifier and some other reference lists were empty. I checked the author and preprint statement of the estimate and the publication metadata. The numbering and equivalence of other editions are unchecked.

## Verification and replay

* [restriction_check.py](restriction_check.py) checks 7,623 two-point comparisons, 1,503 mixed Walsh derivatives and 8,232 exterior changes of measure. [grid_check.py](grid_check.py) checks 326 intervals, 47,922 splits, 35,208 cells, 864 signed identities with errors, 180 comparisons of tilts and 40 telescoping rows.
* [groups_check.py](groups_check.py) checks 756 thinned projections, 2,070 binomial ratios, 476 grouped states and the finite board counts and mass fractions. [weights_check.py](weights_check.py) checks 4,096 table and shift cases, 3,024 fractional perturbations and 10,100 choices of degree and log magnitude exponents.
* [Restriction.lean](Restriction.lean), [Grid.lean](Grid.lean) and [Groups.lean](Groups.lean) verify 21 finite lemmas in Lean 4.19.0. These include the density identity and reflection, the norm-ratio cancellation, curvature constants, one-group quadratic estimate and strict loss after perturbation. Reported axioms are subsets of `propext`, `Classical.choice` and `Quot.sound`. The restriction and selection arguments, tensorization, asymptotics and full physical interpretation remain hand proofs. The finite scripts are diagnostics. No large direction or full circuit serialization was computed.

Replay from the repository root using the pinned sibling math checkout.

```sh
set -eo pipefail
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-forms
for f in restriction_check grid_check groups_check weights_check
do
  python3 -B "$d/$f.py"
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
work="$PWD/$d"
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
for f in Restriction Grid Groups
do
  lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/$f.lean"
done
```
