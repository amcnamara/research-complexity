# Integer ordering proofs can be reduced to optimal degree

**PRIMAL · candidate for independent review.** The degree question has a positive answer. The comparison of unrestricted integer mass with unrestricted real mass remains open.

For a static signed list equal to one on all tournaments on $N$ labels, allow arbitrary literal refinements of an outward star or a directed triangle. Delete contradictions, merge equal columns across sources and count every specified comparison, including the violation. Write $J$ for support and $M$ for the sum of absolute coefficients. There are no auxiliary variables, approximate evaluations or dynamic inferences.

The [conversion theorem](integral.md) at `7455e76d201e711e48d0acb078dd2f0309779e79` takes **any integer list** to a single integer list with

```math
d'\le N,\qquad J'\le 2^{O(\log N\,\log\log N)}J,\qquad
M'\le 2^{O(\log N\,\log\log N)}M .
```

The cost $`M'`$ counts actual unit multiplicity. Its triangle terms each have just one undirected cycle and a cover of $`O((\log N)^2/\log\log N)`$ rows. The list also proves the support comparison over the reals if mass control is dropped. For a real or rational input with $`J=2^{O((\log N)^2)}`$ one can take a sufficiently large constant in the cutoff to preserve **both** costs at the displayed scale and keep any common denominator. Specifically, replace $K$ in the proof by $`cK`$ for fixed positive integer $c$ larger than the implicit constant in the input support exponent. The new $`B^{cK+1}`$ dominates four times the support account in (4) and the lifting depth is still $`O(\log\log N)`$.

Degree $N$ is optimal for $`N\ge3`$ by the [alternating row argument](../ge-primal/limits.md) at `b032da4373ebd584d814385bc14b73558dd6b86c`. With degree at most $`N-1`$ every star is bare and must have coefficient one on a transitive order with that winner. Taking the full difference in one row sees its star alone because every triangle needs a nonincident edge. The constant target has zero difference.

## What changes compared with the real conversion

The [real-only control](../ge-primal-degree/record.md) at `9318f471a171c8acfdc23f81676d5007264b76a6` used sign averages, symmetrization and division in forest pruning. The new argument uses the same normalization, chain insertion, placement estimate and balanced split, with two changes.

1. [One Boolean anchor](anchor.md) at `6c36248f1b149f7b52b1273728c037ba48ebe91e`. Work in the literal basis of disagreement with a common tournament. At a greedy matching query the match branch always occurs and consumes a covering label. The constant branch occurs with probability one half. For a residual cover of $h$ rows, the mean number of signed records is at most $`2^h`$. Coefficients stay integral on each draw.
2. [Select a whole draw](integral.md). Charge a prohibitive support penalty if any surviving occurrence has too many matching endpoints among the leaders. The placement estimate pays the penalty in expectation. One draw simultaneously controls both costs without such survivors. If the discounted support account is too large to apply this argument, the direct integer proof already fits the requested bounds, since nonzero integers cost at least one. The one-cycle property keeps the degree cap at every terminal size during lifting.

This establishes the same leading coefficient of the squared-logarithm exponent for the two integer degree regimes, including separate upper and lower limits. [CHECK two](../ge-check-two/review.md) at `56464b631f16faf61c752bee85b0ce4d15356ea7` confirmed the half upper coefficient for the signed balanced proof. [CHECK seven](../ge-check-seven/review.md) at `15c281545b822697ed307b41e2dfbbfcd765b87c` confirmed the quarter lower coefficient even for unrestricted real mass. The numerical gap persists. Neither earlier review verifies this handback.

## Two obstacles to real-to-integer conversion

**Symmetry.** [Bounds (10)–(16)](symmetry.md) at `957e18ece95a824199682a4d806969a73fbb4373` concern merged literal lists, allowing the designation of the source violation to change. Real mass can always be symmetrized for free. Closure of the support under all permutations already requires at least $`\binom{N-1}{\lfloor N/3\rfloor}`$ terms. Invariance of the actual integer coefficients requires $`2^{\Omega(N\log N)}`$ support and mass, and degree at least $`2p`$ for each prime $`5\le p\le N`$. In contrast the symmetric rational split achieves the half leading mass coefficient with exponential support and linear common-denominator bit length. Both ancillary costs have matching orders there. For integer proofs with one triangle per triangle term, an equivariant random output requires min-entropy at least $`\log_2(N!)-O(N)`$ bits.

The arithmetic test transfers to ordinary and functional pigeonhole lists on $`n+1`$ rows and $n$ holes. A simultaneous rotation of disjoint colliding pairs and their distinct holes fixes the board. Unless the prime divides the common denominator, some active column must be fixed, hence must encode all those pairs. Their projected positive pattern has factorially many images, irrespective of extra negative literals. With all moved rows in a single hole, a fixed merged column can instead contain all collisions at no row-orbit cost. Thus absence of a fixed individual violation is insufficient. The factorial lower bound is for **invariant** integer lists. Without symmetry the known integer upper is singly exponential. The functional rational construction in the note shows the linear denominator-bit threshold at that cost scale.

**Linearity of the coefficients.** [Bounds (17)–(20)](locality.md) at `0b5d116ed752d117f541f423b9e243c22b23d8bf` give exact prices for two kinds of linear replacement. If all refinements of a triangle must map to terms with that same unique triangle, the least worst-case mass amplification for a prescribed one-cycle output is the mass of its heaviest triangle class. This holds even with arbitrary relabeling asymmetry. More generally, if output coefficients are linear in the input function and the expected cost of simple input terms is subleading, almost all output mass must come from coordinates that see some tournaments with leading component larger than $`(1/4-\epsilon)\log_2 N`$ for every fixed $`0\lt\epsilon\lt1/4`$. The test charges only single-cycle inputs of degree $N$ but requires coefficient linearity on the whole triangle span. The anchored map preserves equality of functions and allows different literal expansions.

[The two-list rounding theorem](../ge-unary-ratio/ceiling.md) at `6204b221ac26a48b900125dae39ea18399075da9` gives integer mass at most $`2R+2^{d+2}kl`$ from an integer list of support $k$ and a rational one of mass $R$ and support $l$ at degree at most $d$. Here $`d\ge N`$, and even the rational support can be exponential after averaging. That estimate does not give the desired comparison. None of these obstructions excludes an asymmetric procedure that uses the supplied presentation or arbitrary input triangles.

## Sources and priority

* [Potechin and Zhang, ICALP 2024](https://doi.org/10.4230/LIPIcs.ICALP.2024.117), Definitions 5–9 and 30, Remark 10, section 4 question 2 and Appendices B and C, give the pointwise model and the upper comparisons. Theorems 29 and 32 give the unary pigeonhole control and the $`2^N-N`$ ordering construction. The new conversion is for signed pointwise lists. Any formal accounting that separately charges twin equations needs a further argument.
* [Dawar et al., MFCS 2025](https://doi.org/10.4230/LIPIcs.MFCS.2025.40), Example 6 and Theorem 20, and [the longer proof in Appendix C.3](https://arxiv.org/pdf/2504.16820#page=32) are the closest orbit comparison found. An orbit obstruction in positive characteristic is prior. Their polynomial source variables and circuit size differ from (11) and (13). [Müller, Proposition 1](https://arxiv.org/pdf/math/0310200#page=1) supplies the affine automorphism bound. An elementary weaker estimate is also included.
* [Tripodo, Proposition 14](https://hexagonmath.org/pdf/2611.01187v1#page=6) supplies the functional empty-hole multiplier. Compare [the surplus application](../ge-surplus/proof.md) at `fee87b8599904f2a4d16103e0f111a156913c96f`. The symmetric line expansion and denominator comparison here use one surplus pigeon. We make no new unrestricted pigeonhole mass claim.
* Local search used semantic and lexical program and paper indices, lexical history where vectors were stale, and the offline academic graph. Search terms included symmetric Nullstellensatz, pigeonhole, ordering, total coefficient size and degree. The snapshots cover S2AG CS on 10 November 2026, Crossref links of July 2026 and arXiv metadata through 25 December 2026. Citation and reference checks used both arXiv and published identifiers for Potechin–Zhang, Dawar et al. and the permutation theorem. The two conference identifiers lacked resolved S2AG corpus IDs, and coverage of the group theorem and Hexagon was sparse. Web searches and primary texts supplemented the graph. Priority and independent verification remain open.

## Reproduction

From the root, with Python 3.14, Lean 4.19 and the pinned sibling dependencies, run

```sh
set -e
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-primal-integral
for f in anchor integral symmetry locality; do
  python3 -B "$d/$f.py"
done
test "$(git -C ../math/.lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
(cd lean
 export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
 for f in Anchor Selection Faces Orbit Local; do
   ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/$f.lean"
 done)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

| Evidence | Author checks |
|---|---|
| [Anchor](anchor.py) and [selection](integral.py) | Exhaustive partial assignments and anchors through four labels starting at three. All 1,920 single draws on each of the six-label integer and denominator-five inputs, polynomial equality and degree six after lifting. |
| [Symmetry](symmetry.py) | Central faces, orbit and denominator controls, invariant rational ordering and functional pigeonhole examples, plus the common-hole failure. |
| [Locality](locality.py) | Every tournament on three through six labels, point and guard tests, promise failures and the two attaining coefficient maps. |
| [Anchor.lean](Anchor.lean) and [Selection.lean](Selection.lean) | Record bound for the specified scans on shared bits, summation and joint selection under the supplied probability bounds. |
| [Faces.lean](Faces.lean), [Orbit.lean](Orbit.lean) and [Local.lean](Local.lean) | Monomial detection from faces, weighted fixed point on a finite prime-power action and mass inequality from support on a promise. |

The six printed declarations use only `propext`, `Classical.choice` and `Quot.sound`. The constructions, graph reductions, probabilistic hypotheses, asymptotics, finite duality and full composition are hand arguments. The finite checks do not certify optimality.

**Next decision.** Independently check (2)–(5) with conflicting covers and high-cost survivors first. For the remaining comparison, test asymmetric lifts on a presentation already compressed to one cycle. In particular test whether allowing a coefficient to read larger leading components permits a cheap integral realization without assigning an arbitrary common source to all its input refinements.
