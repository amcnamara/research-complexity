# Positive corrections can cost more than any fixed power of the face cap

**Candidate for alternative.** The proposed correction step fails for general sparse scores and for valid two-board representations, even with both answers varying within layers. It can fail for boards that compute parity with vanishing distributional error. **The exact parity lower bound $`\ln H=\Omega(n^{3/5})`$ remains open.** The example misses specified even layers. There is also a conditional transformation preserving both bits of any hypothetical cheap exact pair.

## Quantifiers and price

Use the [parent observation model](https://github.com/amcnamara/research-complexity/blob/74efcdca84fdcdf132a32b2728d4c59a8626145c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layer-gap/tradeoff.md#from-observations-to-a-fixed-cube) with at most $n$ marks among $`4^n`$ addresses. The two actual unsigned face counts include both halves and all cancellations. Let $H$ be the larger cap. Use the [parent correction convention](https://github.com/amcnamara/research-complexity/blob/74efcdca84fdcdf132a32b2728d4c59a8626145c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layer-gap/trends.md#a-stronger-necessary-condition) of minimum one. For a strictly positive function $A$ this charges

```math
 \mathcal P(A)=\frac{\|A\|_{\rm coef}}{\min A},
```

where the numerator sums absolute coefficients in the ordinary multilinear membership basis. If the minimum is ignored, a scaled reciprocal makes all ratios one for any signs, at the expense of the margin.

For $`\sqrt n\le\lambda\le n^{3/5}`$ there are fixed nonuniform polynomial-size prints with $`\ln H=\Theta(\lambda)`$. After seeing both, choose **any** coordinate restriction $`X=B\cup Y`$ with $`Y\subseteq R`$, $`B\cap R=\varnothing`$, $`|B|+|R|\le n`$ and $`|R|\ge\delta n`$. Choose any independent biases in $`[\delta,1-\delta]`$ for the free bits and any two positive corrections $`A_1,A_2`$, even unrelated real functions. Here $`0\lt\delta\lt1/2`$ is any fixed constant. For the two normalized board scores $`z_1,z_2`$ consider

```math
 Y_{a,c}=|A_1z_1|^a |A_2z_2|^c .
```

The following estimates hold uniformly. The powers can be chosen last.

* If $`\mathcal P(A_i)\le H^{O(1)}`$, then **every** pair of nonnegative powers with $`a+c\ge c_0 n/\lambda`$ has $`\ln(\|Y_{a,c}\|_4/\|Y_{a,c}\|_1)=\Omega(n/\log^{14} n)`$. This includes the [required exponent pairs](https://github.com/amcnamara/research-complexity/blob/74efcdca84fdcdf132a32b2728d4c59a8626145c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layer-gap/tilts.md#statement).
* For the [variable-size construction](price.md), getting even **one** ratio at most $`H^C`$ for $`a+c\ge c_0 n/(\lambda\ln n)`$ requires $`\max_i\mathcal P(A_i)\ge H^{\Omega(\ln n)}`$. The constants $`c_0,C\gt0`$ are fixed. There is a version giving the extra factor only to the first board when $`a\ge c`$.

The [earlier common factor](https://github.com/amcnamara/research-complexity/blob/74efcdca84fdcdf132a32b2728d4c59a8626145c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layer-gap/trends.md#a-control-that-passes-the-uncorrected-tests) could be neutralized by subtracting one affine trend in the log magnitudes. Here even arbitrary positive corrections face a large price.

## What the boards compute

[The unconditional pair](boards.md#an-unconditional-pair-with-both-answers-varying) accepts any prescribed collection of at most $`\lfloor\lambda/\lceil\log_2 n\rceil\rfloor`$ even sizes and rejects all other inputs. It is correct on every odd input. On every sufficiently interior odd layer of every large restriction all three means of the two scores and their product are positive. Each of the three rejecting sign patterns occurs. Choosing the central even sizes for $`\lambda=n^{11/20}`$ makes the error $o(1)$ under uniform subinputs of **every** top set of size $n$. It errs on every input of each omitted even size.

The [full costs](boards.md#observation-protocol) include preparation of both boards, each padded face inspection including setup and labels, and all decoder branches. The example has polynomial inspection cost, no setup or decoder probes, a fixed valid supplied face and the same answer for every valid choice of supplied face. The prints use polynomial-length advice selected by existence. No online randomness or independent selection after observing the placements is available. Physical gates may be reused.

[The separate transformation](boards.md#what-would-follow-for-exact-parity) multiplies both original scores by the same positive signed sum, retaining the answer bits, arbitrary decoder, setup observations and valid supplied data. Its log activity stays of order $\lambda$ for original log caps at most order $\lambda$. The obstruction holds on all common restrictions certified by the named inspection argument. If exact parity at $`\ln H=o(n^{3/5})`$ were possible, this would give such a pair in the nonuniform model defeating the proposed correction on every such restriction. **Existence of that original exact pair is an unproved premise.** This is no lower bound against ordinary printed separators with free mixed answers.

## Why choosing the corrections first fails

1. [One sparse sample](sample.md) gives signed sums over marked subsets. On a central window its normalized elementary symmetric coefficients have exponentially small averages against every membership monomial at high orders. Shared subset counts control the covariance even with arbitrary fixed ones.
2. [The transfer](transfer.md#tilting-the-signs-without-paying-for-the-corrections-twice) uses an even power of the corrected scores to pay for the coefficient norm just once. The weighted expectation of a truncated product of sign factors is close to a polynomial of much lower degree in one parameter. Interpolation away from zero forces mass on unusually large signed sums. A first moment bound on the positive part of that product permits lifting to the requested powers.
3. A high even power of the signed sum plus a positive offset preserves both bits. The rare inputs now carry at least half the first moment of the mixed power. Hölder forces a large fourth moment. [Variable subset sizes](price.md#keeping-exponentially-many-samples-at-every-size) reduce active cost enough to obtain the stated correction price.

**Next decision.** Allow the representation itself to change while keeping both answer functions fixed on the same cube. Does a pair minimizing total coefficient norm among integer unit-margin representatives have small corrected ratios on some linear restriction? The new positive factor is removable by going back to the original pair. The argument here applies only to rescaling given scores. A minimum over redesigned scores is a genuinely different test.

## Exposure and prior comparisons

I wrote the linked parent and the two earlier studies of parallel counts and the geometric layout. Before new comparisons I predicted an obstruction from many rare peaks for unrestricted scores, even allowing adaptive choices of restriction and rescaling, while leaving open whether parity itself rules them out. The first prediction is borne out. The proof is an extension by an exposed author and has no independent verification credit.

* Feinsilver and Kocik, [7 February 2007 version, pp. 16–17](https://arxiv.org/pdf/quant-ph/0702073v1#page=17), give the elementary symmetric sign generating function and its Krawtchouk interpretation. O'Donnell, [Theorem 9.21](https://arxiv.org/pdf/2105.10386#page=262), [book](https://doi.org/10.1017/CBO9781139814782), gives the moment inequality in the sign variables. See also [Claim 4](https://www.cs.columbia.edu/~rocco/Teaching/S24/Scribe/2024-02-27-scribe-notes.pdf#page=4) for polynomial evaluation producing limited independence. These ingredients are prior.
* Keevash, Lifshitz, Long and Minzer, [journal Theorem 1.3](https://people.maths.ox.ac.uk/keevash/papers/GlobalHypJournal.pdf#page=3), [preprint](https://arxiv.org/abs/1906.05568), control a fourth norm after noise assuming small generalized influences. Here the norm ratio is for unsmoothed mixed powers and there is no small-influence premise. Hypercontractivity is used in choosing advice.
* The signed geometric correspondence is prior in Kontogiannis, Panageas, Pollatos and Yan, [v3, Section 4, Lemmas 4.3–4.5](https://arxiv.org/pdf/2609.23879v3#page=23). The [pinned seam construction](https://github.com/amcnamara/research-complexity/blob/74efcdca84fdcdf132a32b2728d4c59a8626145c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layer-gap/mixing.md#advice-active-terms-and-geometry) and the [earlier moment argument](https://github.com/amcnamara/research-complexity/blob/74efcdca84fdcdf132a32b2728d4c59a8626145c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layer-gap/mixing.md#a-single-sign-table-works-for-all-placements) are reused. The weighted layers and the obstruction uniform over real corrections are derived here.

Priority remains open. I searched program and historical records, semantic matches, the [offline academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph) and external primary texts for positive rescaling, restrictions, hypercontractivity, signed sums, Krawtchouk polynomials, moment matching and interpolation. Reference and citing checks covered the linked preprint and book identifiers, the chapter identifier `10.1007/0-387-23394-6_5` and journal identifier `10.1090/jams/1027`. Local metadata reach 25 December 2026 for arXiv, July 2026 for Crossref links to arXiv and 10 November 2026 for S2AG CS with citing years from 2020. Historical and DOI vectors had reported staleness. Several identifiers lacked local S2AG matches and some lists were empty. I checked the sign formula in the linked preprint. Correspondence with the chapter edition remains unchecked.

## Verification and replay

* [sample_check.py](sample_check.py) checks 20,480 symmetric coefficients, 4,036 overlap entries, 108 even-moment expansions and 363 product laws. [transfer_check.py](transfer_check.py) checks 560 interpolation powers, 6,525 roundings, 2,463 tilt truncations and 16,128 finite power transfers.
* [boards_check.py](boards_check.py) checks 1,458 word expansions, 1,056 slice bounds, 153,624 size cases and 27 complete small boards with the pinned enumerator. [price_check.py](price_check.py) checks 5,586 tagged totals, 10,920 overlaps and 65,812 scaled inverses.
* [Correction.lean](Correction.lean) verifies twelve finite lemmas using Lean 4.19.0 with only `propext`, `Classical.choice` and `Quot.sound` or subsets. These cover coefficient tests, extraction of a node given interpolation weights, positive mass after signed error, a finite integer-power transfer with constant slack, the exceptional-set fourth-moment inequality and the bit and charge identities. The uniform probabilistic estimates, Taylor truncation, interpolation formula, real powers, asymptotics, full wiring and all-placement arguments are hand proofs. The tests do not select a successful large advice string or serialize oracle circuits.

Replay from the repository root with the pinned sibling math checkout.

```sh
set -eo pipefail
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-positive-corrections
for f in sample_check transfer_check boards_check price_check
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
lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/Correction.lean"
```
