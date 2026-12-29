# Two parallel signed comparisons on a sparse input

**Candidate for [alternative](../../../../../../OBLIGATIONS.md).** Two separately valid boards, even with arbitrary Boolean decoding, require a face cap of $`2^{\Omega(\sqrt n)}`$ on at least one board to decide parity of up to $n$ marks among $`4^n`$ addresses. The obstruction persists with one supplied full face on each board. The necessary cap grows exponentially in $n$ if even one answer depends only on the count, or if the decoder is XOR. The unrestricted exponent is open here.

## What is charged

Use [the parent decision and reduction](https://github.com/amcnamara/research-complexity/blob/a86f577887c6d02b338950c60c9ac9fdab2d8405/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-few-faces/counts.md). Each board tests positivity of the literal right charge $d$ with the prescribed exterior, sign agreement within each half, radius coverage and an individual known polynomial cap on **all** full faces. No list or count is supplied. The supplied variant must work with every valid face. Use a polynomial-length binary print with explicit gates, wiring and oracle inputs. Either output is free off promise. On every allowed filling of the synthetic membership oracle, both questions must be valid and the decoded answer exact. No query is allowed to use the other answer when being prepared.

Let $m$ be the outer input length and $`n=n(m)`$ a known polynomially bounded mark cap. Charge all preprocessing and postprocessing, including adaptive membership probes, any supplied data and the physical gates used to inspect a face. In particular, the decoder can see the description and does not have to be the same table on unrelated inputs. Shared gates, shared probes, different cancellations on different layers and disagreement between the two answers are allowed. For the asymptotic parity bounds take polynomial costs in $m$ and $`n=\omega(\log m)`$. Then polynomial probe counts are $`2^{o(n)}`$. Full finite inequalities are in the linked notes.

| Sparse parity regime | Necessary activity or available construction |
|---|---|
| One board | [Sharp parent cost](https://github.com/amcnamara/research-complexity/blob/a86f577887c6d02b338950c60c9ac9fdab2d8405/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-few-faces/weights.md) of $`3^{n+1}-2^{n+1}`$ with coverage |
| Any two parallel comparisons | [Mean total activity](restriction.md#quantitative-consequence) on the top layer at least $`2^{\sqrt n/2-O(1)}`$ |
| Worst individual cap $K$ over all inputs, two questions | [Dyadic product bound](lists.md#consequences) of $`\log_2 K\ge(\sqrt{\log_2 3}/2-o(1))\sqrt n`$ |
| One layer-constant answer, even if the other varies | [Exponential lower bound](layers.md) of $`2^{n/4-O(1)}`$ on mean total activity |
| XOR decoding | [Product lower bound](restriction.md#if-a-pair-of-answers-never-occurs) of $`3^{n/2}`$ on the larger activity on good restrictions, and [two symmetric constructions](lists.md#a-two-board-upper-bound-below-the-one-board-price) with $`O((1+\sqrt2)^n)`$ faces each |
| $r$ polynomially many parallel questions with polynomial caps | $`r\log(2r)=\Omega(n/\log^2 m)`$ is [necessary](lists.md). Asking all $n$ cutoffs suffices. |

The single-board price uses the parent normalization, with the threshold giving the parity bit directly. A frozen complementary output changes orientation in the lower bounds here. Exponential constructions describe the cost with the cap relaxed. For $`n=O(\log m)`$ one board already suffices in ordinary prints by the parent subset expansion. For $`n=\omega(\log^2 m)`$ two polynomial-budget boards fail in this observation model. The range $`n=\omega(\log m)`$ with $`n=O(\log^2 m)`$ remains unresolved for general asymmetric answers with arbitrary decoding. All bounds use actual faces before cancellation. Only the upper constructions and the quoted sharp one-board price need the detailed box promises. The new lower bounds even allow arbitrary signed unit comparisons with a bound on active terms of both signs together.

## Why two questions change the issue

I authored the parent test. I knew its signed restriction weights, the seam layout and the cutoff list before starting. My first prediction was failure of two polynomial-budget questions above logarithmic ambiguity. I expected an easy product calculation for XOR and a possible loss for AND. Products can be positive on a doubly negative input. Averages of the two scores and even their product can all be positive on a rejecting layer, as in the [three-pair board control](layers.md#why-averaging-both-scores-is-insufficient).

* **A single common input.** With high probability under small caps, every nonzero transcript possible on any subset of a random top set fires on that top set. Avoid the empty setup and decoder probes on all four branches as well. This simultaneously charges the supports of both sign polynomials. With an exceptional-entry truth table their two scores and product have **three disjoint error sets** on one parity side. Each must be large by the voting polynomial argument. Restrict again to subcubes and count how many one support can meet. This proves [the mean bound](restriction.md).
* **A second calculation.** For each proposed answer vector use an integer product of shifted scores, with a dyadic shift at each attained magnitude scale. The correct vector outweighs all wrong vectors combined. Each expanded unit follows only the decoder branch it names. Its cost is bounded by multiplying actual activities and shift costs. The [full calculation](lists.md) pays for every negative query. This gives a stronger worst-case constant and a growing-list obstruction.
* **A limit of that calculation.** In the same sparse domain consider two disjoint address parts, each tested against a cutoff near $`\sqrt n`$. Two boards compute the conjunction with linear activity. The [optimal single-board cost](comparison.md) is $`2^{\Theta(\log^2 n)}`$ active faces. Thus a general conversion to a single comparison incurs a genuine quasipolynomial loss. The lower bound uses Sherstov's published intersection-of-majorities theorem. This distinct predicate tests the conversion. Its two-board construction computes the conjunction only.

Write $`\mathcal C_r^O`$ for total languages with $r$ such parallel questions relative to $O$. There is [one oracle](comparison.md#a-single-oracle-distinguishes-the-three-resources) with

```math
 \mathcal C_1^O\ \subsetneq\ \mathcal C_2^O\space
 \subseteq\ \bigcup_{r\ge1}\mathcal C_r^O\space
 \subsetneq\ \mathrm{Few}^O .
```

The union uses a fixed list bound for each language. The inclusions also hold for ordinary prints, where strictness is open here. In particular, the first separation is evidence against relativizing intersection closure of the single comparison of polynomially bounded witness counts. On ordinary inputs the maps to and from such counts, the period-four upper construction and the cutoff list are uniform. A separator reading an explicit circuit can exploit its description. The sparse oracle lower bounds give no unconditional separation for such a separator, no ordinary PPAD lower bound and no inference that every separator constructs these comparisons.

## Comparisons and provenance

* Kontogiannis, Panageas, Pollatos and Yan, [v3, Section 4, Lemmas 4.3–4.5](https://arxiv.org/pdf/2609.23879v3#page=23), already provide the broad signed endpoint, full triangle and zero correspondence. This work uses [the parent exterior and layout](https://github.com/amcnamara/research-complexity/blob/a86f577887c6d02b338950c60c9ac9fdab2d8405/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-few-faces/counts.md#geometry-and-signs). It excludes the withdrawn analytic degree claim.
* Aspnes, Beigel, Furst and Rudich, [1993 text, Theorem 2.2 and Section 3](https://www.academia.edu/24600100/The_expressive_power_of_voting_polynomials), [journal 1994](https://doi.org/10.1007/BF01215346), give the parity error bound. See also Istrate, [v1, 4 October 2026, Lemma 35](https://arxiv.org/pdf/2610.05315v1#page=12), on its random-oracle use. The proof here derives that bound and applies it to three error sets after forcing a common restriction with small total activity.
* Beigel, Reingold and Spielman, [author text, Theorem 27 and Lemma 29](https://www.cis.temple.edu/~beigel/papers/brs-pp-jcss.html), [journal 1995](https://doi.org/10.1006/jcss.1995.1017), already give a logarithm squared in the fan-in for conjunction and use guessed bit patterns for general circuits. Fortnow and Reingold, [author text, Sections 4–5](https://lance.fortnow.com/papers/files/pptt.pdf#page=5), [journal 1996](https://doi.org/10.1006/inco.1996.0001), give PP closure for truth-table reductions. The list estimate here charges only the units active on the same input even when address space and literal fan-in are exponential. The degree estimate in [Sherstov, Theorem 1.10](https://arxiv.org/pdf/0910.1862v1#page=10) is the external published premise for the converse comparison. Its existing threshold density result is discussed [separately](comparison.md#external-input).
* For Few see Köbler, Schöning, Toda and Torán, [Definitions 2.2–2.3](https://www.uni-ulm.de/fileadmin/website_uni_ulm/iui.inst.190/Mitarbeiter/toran/few.pdf#page=3). Compare Beigel and Gill on [counting predicates and fewness](https://doi.org/10.1016/0304-3975%2892%2990084-S). Here every threshold has to meet its own pre-cancellation cap on both promise sides. Supplying arbitrary answers on an invalid question cannot rescue a reduction.

Priority remains open. I checked program and historical search, semantic search, external primary statements and the [academic index](../../../../../../../../graph/knowledge/README.md#academic-graph). Terms included voting polynomial, intersection of majorities, PTF degree and density, sparse parity, few accepting paths, truth-table closure and threshold elimination. I checked references and citations under arXiv 0910.1862, 2609.23879, 2610.05315 and 2612.14138, relevant DOI aliases where available, and the linked papers' journal or proceedings identifiers, including 10.1145/103418.103461 and 10.1145/103418.103426. The S2AG CS snapshot is 10 November 2026 with citing years from 2020, Crossref links to arXiv are from July 2026, and local arXiv updates reach 25 December 2026. The historical index and DOI vectors reported staleness. Some older journal identifiers and reference lists did not resolve, and two broad full-text searches hit a local storage limit. Title, identifier and primary-source checks covered the central leads. Version and theorem numbering refer to the specific linked texts. Other editions and additional priority claims remain unchecked.

## Coverage and next decision

[restrictions.py](restrictions.py) tests 21,627 partial transcripts, 7,392 subinputs, all decoder tables with arbitrary two-bit labelings in dimensions one through three, and the numerical inequalities through $n=4099$. [checks.py](checks.py) tests 493,696 decoded cases, 1,260 layer means and the two period-four signs through 96 marks. [comparison_check.py](comparison_check.py) checks 81,556 support incidence cases and 24 pairs of small boards using the pinned parent cell enumerator. The compact boards check the geometry for the active words. They do not test actual gate serialization.

[Parallel.lean](Parallel.lean) verifies twelve finite lemmas using Lean 4.19.0 with only `propext`, `Classical.choice` and `Quot.sound` or subsets. These cover the two-sign dyadic ratio and worst decoder, error partition given the three lower bounds, two phase identities, incidence summation and final payment inequality. The voting bound, sampling, interpolation, growing-list argument, wiring, oracle construction and complexity comparisons remain hand arguments. No independent review is claimed.

**Next decision.** On every good restriction a hypothetical subexponential pair using exceptional-entry decoding must realize all three rejecting patterns on almost every interior rejecting layer, even after fixing any constant fraction of the variables. Each pattern must carry a majority of the absolute weight of its respective score or product. Can two integer multilinear scores of subexponential coefficient norm satisfy this simultaneously with positivity on every opposite-parity input? A direct impossibility would close the superlogarithmic gap. A finite cube construction would still need a consistent lift across all choices of the marked addresses.

Replay from the repository root.

```sh
set -eo pipefail
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-parallel-counts
for f in restrictions checks comparison_check
do
  python3 -B "$d/$f.py"
done
node graph/github_math.cjs "$d"/{restriction,layers,lists,comparison,result}.md
node --test graph/test_markdown_math.cjs
work="$PWD/$d"
export PATH="$HOME/.elan/bin:$PATH"
cd ../math
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/Parallel.lean"
```
