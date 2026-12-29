# Minimum weight does not guarantee small mixed moments

**Candidate for [alternative](../../../../../../OBLIGATIONS.md).** The proposed step fails with **both board answer functions fixed**. One synthetic pair defeats every tied minimum, every common linear coordinate restriction and every permitted positive correction. The same example gives a quantitative obstruction to repairing its even layers while keeping its odd answers. **The proposed $`\ln H=\Omega(n^{3/5})`$ lower bound for general exact parity remains open.**

## Quantitative decision

Use the [two-board observation protocol and costs](boards.md#what-is-observed-and-charged). There are at most $n$ marks in $`4^n`$ locations. The two questions are valid on the whole domain, prepared together and decoded by AND. For the larger actual unsigned face cap $H$,

```math
 \Lambda=n^{11/20},\qquad \Gamma=n^{23/40},
 \qquad \ln H=\Theta(\Lambda).
```

The two succinct prints and their advice are polynomial in $n$. They have a fixed valid supplied face each, polynomial verification, $`O(\Lambda)`$ membership probes per padded face inspection including all labels, and zero setup and decoder probes including all branches. There is no payment per reuse of a physical gate. [Active counts](boards.md#counting-every-active-word) include both signs before any cancellation. The advice is fixed for all placements. Efficient uniform selection is an open issue.

On any common top cube minimize total coefficient norm over integer scores of absolute margin at least one giving the same two signs. Use ordinary multilinear membership monomials with the constant charged. One may first fix more coordinates, or do so afterwards, leaving at least $`\delta n`$ free for fixed $`0\lt\delta\lt 1/2`$. For **every** minimizing pair $`u_1,u_2`$, the individual log norms on this restriction lie between $`\Omega_\delta(n^{33/80})`$ and $`O(\Lambda)`$. This comparison charges the norm on the cube, with [separate costs](boards.md#paying-for-replacement) for tabulating and printing a minimizer.

Under any independent free biases in $`[\delta,1-\delta]`$, take arbitrary strictly positive real corrections $`A_i`$ with $`\ln(\|A_i\|_{\rm coef}/\min A_i)=O(\Gamma)`$. Even after observing everything above, choose any real $`P\ge c n^{17/40}`$ for a fixed $`c\gt0`$. Then

```math
 Y=|A_1u_1|^{2P}|A_2u_2|^P,\qquad
 \ln(\|Y\|_4/\|Y\|_1)=\omega(\Gamma).
```

In particular these ratios exceed every fixed power of $H$. [The same proof](boards.md#all-minimum-scores-on-a-common-cube) covers every fixed rational direction and every low-cost real representative with these signs. The direction displayed suffices inside the [required exponent range](https://github.com/amcnamara/research-complexity/blob/74efcdca84fdcdf132a32b2728d4c59a8626145c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layer-gap/tilts.md#statement). The choice among optima cannot change this conclusion. A positive multiplier shared by the original scores could simply be discarded during minimization. Here the sign changes themselves force the loss.

## Exactly where parity fails

* Every odd input is rejected. The original two scores and their product have positive means on every [linear interior odd layer](boards.md#interior-layers), even with arbitrary fixed ones. Every one of the three rejecting answer pairs occurs there.
* Any prescribed set of at most $`\lfloor\Lambda/\lceil\log_2 n\rceil\rfloor`$ even sizes can be accepted, and the error set consists of **all inputs of the other even sizes**. [A central choice](boards.md#exceptional-even-sizes) makes the error at most $`2\exp(-\Lambda^2/(2n\lceil\log_2 n\rceil^2))=o(1)`$ under uniform subinputs of every top set of size $n$.
* With the [further simultaneous sample choice](layers.md), if the odd answers are retained and each new log norm is $`O(\Lambda)`$, only $`O(\Lambda/\ln n)`$ even layers per interior interval of length $`\Theta(n^{29/40})`$ can be entirely correct. This matches the central construction in order. Full repair forces **each** log norm to be $`\Omega(n^{29/40}\ln n)`$. The estimate depends on those odd signs.
* [An exact redesign](layers.md#what-an-exact-redesign-must-change) with log norms at most $`L=O(n^{3/5})`$, accepting exactly even inputs by AND, must realize **each** rejecting pair on odd inputs with $`|Z|\gt2n^{23/80}`$ with probability at least $`\exp(-O(\Gamma+L))`$ under each allowed product law. The original pair has only the double negative there. The weighted test permits a different pair which meets that condition.
* [If only the final bit is fixed](boards.md#if-only-the-final-bit-is-fixed), even the central example permits a cheap redesign with ratios one on a linear restriction after minimization there. For the emptiness specialization a redesign has unique full-cube minima and bounded corrected ratios. Neither free answers on mixed descriptions nor unrestricted physical computation is controlled by this fixed-sign result.

## Why the obstruction survives minimization

1. [A signed count](projection.md) has almost disjoint underlying sign sets at far inputs. For moments of its characteristic function, isolate inputs with mostly private signs. A forest of close pairs controls the exceptional tuples. [Several independent blocks](precision.md) resolve offsets exponentially small in the subset size. Uniform smoothing then projects every low-norm weight on every linear restriction to a polynomial times a Gaussian with exponentially small absolute error.
2. [The sign test](oscillation.md) assumes a small ratio and normalizes by a moment. A parity test puts sufficient weight on odd inputs. Damping and local root counting keep this weight visible on both sides of many thresholds. A repeated geometric-scale sign comparison would force total logarithmic contrast of order at least $`n^{59/80}`$, but the degree allows only $`O(n^{58/80})`$. This uses the same fixed sample for all candidate representatives.
3. [The layer test](layers.md#finding-many-negative-odd-answers-together) finds a base from which **every** addition of up to order $`n^{29/40}`$ free marks among a linear number of choices has large signed count. On the resulting odd inputs both answers are negative. Averaging each score over the additions suppresses high degrees, and each wholly correct even size consumes a root.

**Next decision.** For a hypothetical cheap exact pair, test the simultaneous occurrence of all three patterns on the much smaller families of extensions in step 3, for every low-cost sample and every base. The simple tail test only gives aggregate mass. It does not preclude distributing rare patterns across different bases. Establish a common obstruction to that distribution or construct low-cost answers passing these localized tests. The missing implication is from exact parity with freely chosen odd patterns to a necessary cost. No lower bound on arbitrary separators reading printed descriptions follows.

## Exposure and prior work

I authored [the positive correction parent](https://github.com/amcnamara/research-complexity/blob/72ef5cb9bd261b016e6ae8464e3bf9759378b64a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-positive-corrections/result.md), [the earlier mixed-moment argument](https://github.com/amcnamara/research-complexity/blob/74efcdca84fdcdf132a32b2728d4c59a8626145c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layer-gap/result.md) and the earlier parallel-count and geometric studies. Before comparisons I predicted that the common multiplier was dispensable and that alternating signs on rare inputs could force a margin obstruction. The competing possibility was that a minimum on a smaller cube always sheds the peaks. The proof is by an exposed author. Independent verification is pending.

* Newman, [1964, pp. 11–14](https://doi.org/10.1307/mmj/1028999029), [Lemmas 3 and 4 on p. 13](https://people.math.ethz.ch/~hiptmair/Seminars/RAP_22/NEW64.pdf#page=3), already uses the logarithmic integral per complex root and factors a polynomial to bound its contrast. Sherstov, [v1, Theorem 2.4](https://arxiv.org/pdf/0910.1862v1#page=16), [journal](https://doi.org/10.1137/100785260), gives the geometric sign construction. We use these ideas at many spaced centers. The step here is recovering enough simultaneous contrast from prescribed Boolean signs after smoothing, for any low-cost weight.
* Bun and Thaler, [preprint, Corollaries 6 and 7](https://arxiv.org/pdf/1311.1616#page=6), [conference record](https://doi.org/10.1007/978-3-662-47672-7_22), give degree-dependent and unrestricted threshold weight lower bounds for particular circuits. Their sign-character basis differs from the positive membership basis here. Our main conclusion concerns moment ratios of all low-weight representatives under common restrictions. It is not inferred from an extremal threshold weight.
* Feinsilver and Kocik, [2007 preprint, pp. 16–17](https://arxiv.org/pdf/quant-ph/0702073v1#page=17), give the symmetric sign generating function. O'Donnell, [Theorem 9.21](https://arxiv.org/pdf/2105.10386#page=262), [book](https://doi.org/10.1017/CBO9781139814782), gives the Boolean moment inequality. [Claim 4 of the limited-independence notes](https://www.cs.columbia.edu/~rocco/Teaching/S24/Scribe/2024-02-27-scribe-notes.pdf#page=4) gives the polynomial evaluation construction. These are prior ingredients.
* The signed geometric correspondence is prior in Kontogiannis, Panageas, Pollatos and Yan, [v3, Section 4, Lemmas 4.3–4.5](https://arxiv.org/pdf/2609.23879v3#page=23). The pinned [seam realization](https://github.com/amcnamara/research-complexity/blob/74efcdca84fdcdf132a32b2728d4c59a8626145c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layer-gap/mixing.md#advice-active-terms-and-geometry) and [layer averaging formula](https://github.com/amcnamara/research-complexity/blob/9a44d91305e806ec5456a282fb242d6babaf2faf/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-parallel-counts/layers.md#what-any-subexponential-exception-must-do) are reused. No analytic hardness result about geometric search is assumed.

Priority remains open. I searched program and history records, semantic matches, [the offline academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph) and external sources for minimum sign weights, mixed moments, restrictions, oscillations, signed sums and rational sign approximation. I checked references and citing entries by the linked preprint and publication identifiers where available, including the chapter identifier `10.1007/0-387-23394-6_5` and preprint DOI `10.48550/arXiv.2609.23879`. Local arXiv metadata reach 25 December 2026, Crossref links to arXiv July 2026, and S2AG CS 10 November 2026 with citing years from 2020. Historical and DOI vectors had reported staleness. Some lists were empty and some identifiers, including Newman's DOI, lacked a local S2AG match. The scanned Newman proof and the specified preprints were checked. Equivalence of other editions, including the chapter, remains unchecked.

## Verification

* [projection_check.py](projection_check.py) verifies 3,549 conditional projections and 210 cross moments. [oscillation_check.py](oscillation_check.py) checks 672 series coefficients, 20,514 joint projections, 5,874 sign comparisons, 2,223 root comparisons and the exponent arithmetic.
* [boards_check.py](boards_check.py) checks 40,032 word and size cases, 5,472 sign and tie cases, the limiting means and 81 complete small boards with the pinned enumerator, including 6,561 ordered pairs. [layers_check.py](layers_check.py) checks 237,615 suppression bounds, 4,092 slice averages, 5,110 edge counts, 4,092 weighted parity entries and 9,072 sign increments.
* [Minimum.lean](Minimum.lean) and [Layers.lean](Layers.lean) verify fifteen finite lemmas in Lean 4.19.0. These cover odd mass, the dyadic comparison, stability to additive error, the squared root-distance comparison, integer signs and charges, a common surviving base, truncation and weighted probability bounds. Reported axioms are subsets of `propext`, `Classical.choice` and `Quot.sound`. The probabilistic construction, asymptotics, Fourier analysis, complex bounds and full realization are hand proofs. No successful large advice string, minimizing table or complete circuit serialization was computed. The all-optima assertion follows from a uniform inequality.

Replay from the repository root using the pinned sibling math checkout.

```sh
set -eo pipefail
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-minimum-scores
for f in projection_check oscillation_check boards_check layers_check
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
for f in Minimum Layers
do
  lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/$f.lean"
done
```
