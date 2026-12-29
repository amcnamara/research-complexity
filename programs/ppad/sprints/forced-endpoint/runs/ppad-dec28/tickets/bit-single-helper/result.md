# One shared Boolean helper preserves the linear rank requirement

**PROOF · mass · candidate.** Yes. On the switched count chain, with $S$ first-link switches and original absolute mass $`O(S)`$, joint affine rank $`\Omega(S)`$ remains necessary under substitution even with one arbitrary Boolean helper shared by every term. The bound allows any count or comparison failure in any link, including a count change of two. Binary XOR helpers attain $`O(S)`$ rank and mass without using the extra Boolean reading.

Every original term fixes a complete forbidden lifted pattern and may add any ordinary or helper literals. There is one finite real list, evaluated exactly on every lifted assignment at consistent helper values. The one unrestricted output may depend on all original bits, even with unlimited computational power. The other readings have a common affine span on those bits. No other nonlinear intermediate values are available for free. The result concerns substitution. It requires no correctness on arbitrary wrong gate rows.

## Improvement at the same mass

I proposed this question in [the preceding handback](../bit-linear-mass/result.md#related-results-and-limits) at `b5c291e25952b0b1fbb9fbcf2fc13aa85a057138`. I wrote that proof and the earlier extension, affine-budget and even-violation arguments. I disclosed this exposure before comparisons and predicted that the linear bound survives. The competing explanation was a selector spending the large corrections only on rare joint failures.

Freeze the Boolean helper to zero and one to get $`F_0,F_1`$. For each input either sum may be the one that equals one. Using $`F_0+F_1-F_0F_1=1`$ to eliminate the helper gives mass at most $`2A+A^2`$ for an initial mass $A$. At linear $A$ the [earlier polynomial-mass estimate](../bit-even-violations/threshold.md#scales-and-matching-upper-bounds) yields only $`\Omega(S/(\log n\log\log n))`$. The new estimate recovers the factor $`\log n\log\log n`$. It also preserves the full affine-only rank order $`\Theta(S/(d\log_2(d+2)))`$ at mass $`S\,2^{O(d)}`$ throughout $`1\le d=o(n)`$.

The [finite theorem, (8)](selector.md#finite-claim-and-the-earlier-signed-law) and [application, (11)](selector.md#why-one-factor-cannot-amplify-the-other-for-free) price the two factors **before** multiplying their total masses. The steps are as follows.

1. Use disjoint sets of windows, each carrying the earlier signed input law. A factor forcing a violation outside the chosen windows is zero on the support. This remains true when multiplied by any character.
2. On the separate space of affine masks, weight each mask by its agreement with a test frequency on selected coordinates. Omit coordinates carrying too much ordinary literal mass. A rank bound controls how many of the remaining bits fail to favour zero strongly at the zero frequency. The [correlation calculation, (1)–(5)](correlation.md) controls how much those preferences can move under perturbations, using a single field strength for the whole list.
3. Clip the preferences to be constant near either extreme. With two exterior factors we can subtract a zero in each variable, leaving a mixed difference. It is bounded by twice the smaller influence and vanishes unless at least one influence is appreciable. This gives the **product** of the two local costs in [equation (6)](correlation.md#two-simultaneous-changes). The small exponential loss is absorbed by the private two-bit lifts. The argument allows correlations between the two settings, overlap between the cubes and arbitrary signed cancellation.
4. Sum the individual costs across the disjoint choices. One choice has small total cost. Evaluate the pointwise identity there to get (8). The proof needs no distribution on the selector and no correlation assumption between its value and the inputs.

## A selector for which both frozen sums fail

Use [the linear-mass batch proof](../bit-affine-budget/batches.md) with two positions per batch for a baseline $`B=1`$. Across a first-link copy boundary the final and initial switches on one consecutive pair share both intermediate wires. Let $Z$ indicate that the first switch rises from count zero to two, and $V$ that the second falls from two to zero. Both can happen with net change zero. Use $`z=Z`$ and the two lists

```math
F_0=B-3Z+5ZV,\qquad
F_1=-2B+3Z+6V-6ZV.
```

Each occurrence of $Z$ or $V$ expands into 16 forbidden lifted patterns. Their product has 64 settings of the six sites, retaining one of the failures as the source. Refine each list by its corresponding helper literal. If the baseline has mass $`A_B`$, the displayed lists cost at most $`3A_B+896`$ before collection and use the same affine readings. The separate circuit for $z$ uses four binary XOR decodes, a NOR on the two inputs, an AND on the outputs and a final AND. This adds seven binary gates, fourteen input incidences, depth three for this output and one additional literal per unit. None of its intermediate names is read.

| $Z$ | $V$ | Lifted settings | $`F_0`$ | $`F_1`$ |
|---|---|---|---|---|
| 0 | 0 | 3648 | 1 | −2 |
| 0 | 1 | 192 | 1 | 4 |
| 1 | 0 | 192 | −2 | 1 |
| 1 | 1 | 64 | 3 | 1 |

The first two rows force the coefficient of $`F_1`$ in any constant linear combination equal to one to vanish. The last two force the coefficient of $`F_0`$ to vanish. Thus neither choosing a fixed setting nor taking a fixed linear combination can replace this selection. The example tests the proof argument. The baseline already attains the upper bound.

## Verification and replay

This is a candidate hand proof with partial formal coverage. The [independent review](https://github.com/amcnamara/research-complexity/blob/5bad9b799fbfa3db64b75300a2e76ddd89aaa3cb/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-seventeen/review.md) covers the unextended construction. The [activity law](../bit-even-violations/activities.md) and [window substitution](../bit-even-violations/fold.md) used here are earlier candidate results at `b769f6445c7f50a804bccb5646451211723359c2`.

* [Comparison.lean](Comparison.lean) proves domination for exponential sums against sign characters, the two-copy identity and comparison (1) for unnormalized covariance numerators on finite additive groups. [Interaction.lean](Interaction.lean) proves the mixed bound given the individual differences and the constant region, then the absolute sum estimate for two exterior factors from zero rows and columns. Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound` for all five printed declarations. The choice of field, gradient bounds, application of the signed law, Fourier accounting and final rank deductions remain by hand.
* [checks.py](checks.py) checks all 67 subspaces on four coordinates, every choice of positive, zero and negative fields of a common magnitude, and all ordered coordinate pairs. All 86832 numerator comparisons pass. Directly comparing the normalized absolute covariance to the positive-field covariance fails in 8848 cases. The denominator estimate in (5) matters.
* For the space generated by the all-ones word on four blocks of 4096 bits, take $`t=64`$ and $`\beta=(\log 2)/8192`$. The four means at zero, either single block reversal and both reversals are $`15/17,3/5,3/5,0`$. The two individual changes **after clipping** vanish, yet the mixed difference is $`-1/2`$. This explains why (6) uses the pre-clipping bounds. The script also checks the 4096 adjacent-switch settings above and the integer estimates at 4096 scales, with three physical sizes per scale.

Run from the root with the sibling math checkout.

```sh
set -eo pipefail
root="$PWD"
work="$root/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-single-helper"
python3 -B "$work/checks.py"
node graph/github_math.cjs "$work/"*.md
node --test graph/test_markdown_math.cjs
export PATH="$HOME/.elan/bin:$PATH"
cd "$root/../math"
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
for file in Comparison Interaction
do
  lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/$file.lean"
done
```

## Prior work and scope

* [Braulov, Filmus and Smal, v1, Definition 2.1](https://arxiv.org/pdf/2612.37676v1#page=5) give the pointwise weighted weakening convention. [Filmus et al., ITCS 2024, Theorem 3.11 and Proposition 3.12](https://drops.dagstuhl.de/storage/00lipics/lipics-vol287-itcs2024/LIPIcs.ITCS.2024.48/LIPIcs.ITCS.2024.48.pdf#page=13) and [v2, Theorem 4.17 and Proposition 4.18](https://arxiv.org/pdf/2302.06241v2#page=25) give a short route for Tseitin through parity resolution and affine partitions. The present price concerns absolute real mass, a common span and one additional output on consistent evaluations.
* Writing the affine space in basis coordinates turns its signs into products of independent uniform spins before weighting. [Abdesselam, v2, (1) and the following duplication formula, pp. 4–5](https://arxiv.org/pdf/2207.07603v2#page=4) presents the coefficientwise Griffiths–Kelly–Sherman inequalities. Nonnegative expansion coefficients for the cleared covariance give exactly the kind of signed-field comparison in (1) here. [Sokal and Starinets, v1, Appendix C.1, Theorems C.1–C.2](https://arxiv.org/pdf/hep-lat/0011043v1#page=51) state positivity of covariances at nonnegative interactions and a comparison of ordinary moments. We prove the needed numerator inequality directly and claim no priority for it. The use here is to select and round frequencies and pay for the two simultaneous perturbations.
* I searched the published programs, archive, semantic index and public literature for single-output extensions, affine rank, weighted hitting, duplication and correlation inequalities. The [older centred-table argument](https://github.com/amcnamara/research-complexity/blob/956d99050bf7caac34831782a8f2c2a006a9749d/branches/centered-correlations-on-two-signed-prism-gates.md#obstruction-to-a-common-centered-table) tests nonnegative correlations on physical gates. Here the positive spins parameterize masks in a proof. I sampled references and citations under preprint and conference or journal identifiers where available. The academic graph reported S2AG CS of 10 November 2026 with citing years from 2020, Crossref to arXiv of July 2026, arXiv metadata through 25 December and some OpenAlex updates of 26 December. Local history reported staleness. The ITCS DOI, the December hitting preprint and several statistical-mechanics identifiers did not resolve to S2AG records. I checked the cited versions directly. I did not verify the original Kelly–Sherman or Ginibre editions or a separate journal edition of the coefficientwise formulation. Priority of this application remains open.

The [mass obligation](../../../../../../OBLIGATIONS.md) would require an additional conversion. For example, a separator on promised printed descriptions would have to yield a single exact list on every lifted input, with the stated forbidden patterns, one unrestricted output, $`O(S)`$ mass and $`o(S)`$ joint affine rank to contradict this bound. Agreement with a colour after merging many sources supplies no such list. This establishes no necessary property of arbitrary separators.

The first point to recheck is the subtraction when both ordinary cubes are exterior but their affine masks touch every window. A distinct next decision is whether **two** shared unrestricted outputs also preserve linear rank. Four possible settings lead to products of four residuals. The minimum of four individual influence estimates and one large influence do not give a product of four small costs. The argument in (6) only closes the two-factor case.
