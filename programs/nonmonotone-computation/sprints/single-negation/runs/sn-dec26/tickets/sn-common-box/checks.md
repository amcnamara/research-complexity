# Verification and attribution

**Status.** The [joint comparison](result.md) is a candidate for [saving](../../../../../../OBLIGATIONS.md). It awaits independent mathematical review. The [shared comparisons](https://github.com/amcnamara/research-complexity/blob/03147e0e1e452953f13bef7dab4355e5aac76e60/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-common-box/neighbors.md), [polynomial estimate](https://github.com/amcnamara/research-complexity/blob/48e033942211a09287ac89f4d07af48113875006/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-common-box/proof.md) and [controls](https://github.com/amcnamara/research-complexity/blob/6fa15d99491db8b4fd56695e9b018326f5fec153/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-common-box/examples.md) are pinned separately. No external circuit lower bound is needed for (6).

## Prior results and remaining dependencies

* The [previous one-list estimate](https://github.com/amcnamara/research-complexity/blob/7c6110c78ed9f30bf3b3d58cc8c5a6253526890b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-reverse-box/proof.md#claim) at `7c6110c` and [its iteration](https://github.com/amcnamara/research-complexity/blob/7c6110c78ed9f30bf3b3d58cc8c5a6253526890b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-reverse-box/result.md#a-common-product-for-several-prescribed-solutions) supply the bound at length two. These are earlier candidate results in the same investigation. I use the elementary sorting version and include the source charge throughout. No simultaneous enlargement or rank hypothesis is needed. The [supervisor's audit](https://github.com/amcnamara/research-complexity/blob/1ce9deb26772e2143064569803afff20defe8b36/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/reports/2026-12-27-001346-audit.md#what-the-new-costs-measure) reports finite replay for the earlier decoder.
* [Lipton and Young, Theorem 6, p. 4](https://arxiv.org/pdf/cs/0205035#page=4), [STOC 1994](https://doi.org/10.1145/195058.195447), give small anti-checkers via a game against circuit descriptions and amplification. Their Definition 4 counts encoding length. In (8) we count binary gates and use positive majority on the given labels. I give the argument explicitly, including the factor for counting descriptions. This localization prevents a charge proportional to the size of the entire domain when correcting neighborhoods.
* [Alon, Yuster and Zwick, opening discussion of color-coding](https://math.haifa.ac.il/raphy/papers/color.pdf#page=2), [JACM 1995](https://doi.org/10.1145/210332.210337), use distinct colors on a desired vertex set. Here each outgoing neighborhood needs injectivity in most trials. Independent uniform colors and a union bound suffice. The relevant circuit step is grouping separately for each opposite color to get just two live indices. [Hoeffding's inequality](https://doi.org/10.1080/01621459.1963.10500830) is the standard independent bounded-sum input.
* The [comparison with local oracles](https://github.com/amcnamara/research-complexity/blob/7c6110c78ed9f30bf3b3d58cc8c5a6253526890b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-reverse-box/checks.md#dependencies-and-comparison) remains applicable. [Krajíček, Lemma 3.1](https://arxiv.org/pdf/1611.08680#page=10) controls locality in converting randomized protocols. [Krajíček and Oliveira, Claim 2.2](https://cjtcs.cs.uchicago.edu/articles/2018/1/cj18-01.pdf#page=7) compare unspecified answers with pessimistic values in their setting. Here each purchased circuit is charged by its actual positive size. It must have a specification satisfying the pointwise strict inequality in every list. Small union measure is not assumed.
* The [tag cofactor property](https://github.com/amcnamara/research-complexity/blob/7c6110c78ed9f30bf3b3d58cc8c5a6253526890b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-reverse-box/tags.md#input-from-the-earlier-tag-construction) enters only (10). The one-block and common-pivot applications in [the decision](result.md#what-the-quantifiers-permit) use the reviewed cofactor and the composition of frozen continuations linked there. The proof of (6) is independent of these applications.
* The extra conclusion [after trimming](distribution.md#a-hard-product-remains-after-trimming) uses [SYNTH's equation (2)](https://github.com/amcnamara/research-complexity/blob/a9706a6a7ae9148864a0b2567e3559b261446993/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-margin-prior/pair.md#the-positive-comparison) at `a9706a6`. I already knew this comparison from the prior ticket. The additional use tested here is charging a union of directed neighborhoods by their shared gate count, then retaining a lower bound even on subsets of both supports. The one-sided greedy estimate suffices for the first use alone. No new priority is claimed for the underlying pair or the amplification argument.

**Priority open.** On 27 December 2026 UTC I checked published program and historical evidence, library declarations and academic records for anti-checkers, reversal and positive separation, monotone circuits with local oracles, hard input sets and coloring by out-degree. I checked indexed citations and references under arXiv cs/0205035, 1611.08680 and 1704.06241 and their published DOIs, and the color-coding DOI. The S2AG CS v2 snapshot dates to 10 November 2026, with a restricted citing window starting in 2020. Crossref to arXiv reaches July 2026 and arXiv metadata reaches 25 December. Historical vectors were stale and several reference lists were empty. The statement checks and web comparison do not establish priority or identical numbering across editions.

## Reproduction

Run at the repository root with the pinned adjacent math checkout for Lean.

```sh
set -e
d=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-common-box
python3 -B "$d/controls.py"
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
base=$PWD
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean -t0 -DwarningAsError=true -j 2 --root="$base/$d" "$base/$d/Walk.lean"
lean -t0 -DwarningAsError=true -j 2 --root="$base/$d" "$base/$d/Groups.lean"
```

## Scope of the checks

[Walk.lean](Walk.lean) defines the strict tail by conditioning on one independent step. It proves the fair tail bound, the comparison with a drift of the unfavorable sign, and the final strict bound in (3) from the probabilities, distance and floor inequalities. This is a second scalar proof using a recurrence. In particular $`nq\ge3`$ in this regime, so $`(1-q)^n(1+nq)\le1`$ suffices in place of an exponential estimate. Interpreting the recurrence as the tail of the actual draws and deriving the inputs from the weights are hand arguments.

[Groups.lean](Groups.lean) proves the threshold step in (5), the identification of the two indices in (7), the two-stage Boolean composition under the corresponding product specifications, and the safety of one-sided repairs. Lean 4.19.0 accepts both files with warnings treated as errors. All printed axiom sets are contained in `propext`, `Classical.choice` and `Quot.sound`. The shared gate counts, selection by concentration, small hard set, deletion count, existence of colorings and final asymptotic bound are hand arguments.

[The finite checks](controls.py) use exact integers or fractions for all decisions.

* Of 700 far and 240 near walk cases, the smallest far strict-drop probability was about 0.311524 and the largest near probability about 0.030886. These are grid extrema only.
* All 38,416 two-by-two directed graph and two-color choices with three possible edge labels gave valid comparisons, covering 113,340 group products. The checker tests both extreme values of unspecified answers. It also exercises a vertex of incoming degree 300 and repairs after deleting neighborhoods on both sides.
* The pooling example checks all 5,328 extremal pairs of a twelve-bit total function and 1,727 nonnegative nonzero integer coefficient vectors. The proof handles arbitrary real coefficients. The diagonal example checks 43,435 conflicts through eight lists.

The tests give no verdict on an unrestricted penalty comparison or a class separation.
