# SHARE handback on uniform error for signed tournament identities

**Receiving decision.** Reject both polynomial transfers at uniform error $`1/3`$. The [candidate theorem (14)](result.md) gives superpolynomial support and superpolynomial sum of absolute coefficients **for every fixed error below one**. Either polynomial budget forces worst-case error at least $`1-o(1)`$. The empty sum attains one. All inequalities refer to the **untagged** real sum, allowing every literal refinement and arbitrary redistribution across witnesses. The lower bound even tolerates a guarantee only on tournaments without a winner.

This changes the [reuse](../../../../../../OBLIGATIONS.md) assessment for this cross-model test. A small exact shared witness circuit still gives no polynomial conversion to such a static sum. The single-output decision question in the register is open. No claim about the hardness of general Boolean circuits or general proof systems follows.

## Prior and change of view

At `c57e8ecd89d21cdb7e7681a17c0ed6bd29b9e0f9` I already knew the [earlier exact comparison](https://github.com/amcnamara/research-complexity/blob/3767d3bd71a56ef941ee8c1496e8b82d7b61fbb5/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-proof/transfer.md) and its reviewed ordering input. I had briefly considered tolerance and coverage. Before testing, I predicted the known high-norm functional would fail at constant error and tentatively expected polynomial approximation by accounting for winners and triangles in random subsamples. The first prediction held. The second was wrong. Sampling instead gives nearly indistinguishable signed comparison laws. Matching their marginals exactly then excludes cheap support even with unbounded coefficients.

Keep the original $`N=\binom n2`$ Boolean comparisons. No promised orders, free circuit values, extension variables, randomness at evaluation or tag preservation. A real column fixes a full winning star or one orientation of a cyclic triple, plus any other comparisons, and identical columns merge. Each distinct binary AND or OR and unary NOT costs one, with free fan-out. The earlier deterministic selector needs $`\Theta(n^2)`$ gates in binary and $`\Theta(n^3)`$ for one bit per answer. Charging the ordinary $`\Theta(n^5)`$ one-hot unfolding separately also leaves superpolynomial loss.

## Evidence and review order

| Evidence | Check first |
| --- | --- |
| [Earlier error budget](tolerance.md), `759fda9cddb6a95fef7a4720802241a22a213580`, and [newer budget](updated.md), `009699acb92b7fd8a8471e72f7a7937e0d47c598` | For any one witness functional the exact positive threshold from the norm is $`1/V`$. In both pins an observable sink forces exponential variation in the block size. The second calculation checks the two-mark constraint needed after source deletion. |
| [Thinning](sampling.md) and [stacked blocks](blocks.md), `31747fd2de17e5abb27e2c6226241856615b2950` | Verify (6) with landing probability included and the right endpoint fixed. Check the order of the constants. In (8) compare the sum of the single-component laws with the stack on bad patterns for each observation of fixed depth. Their difference is small in absolute sum to any desired inverse power. |
| [Stability and deletion](repair.md), `a51dc57d967e4a4293a2bc7b763ea9b122b86547` | Check (10) using extra labels, compatibility of adjacent splits and triangularity in (13). Then check the number and cost of the matching transcripts and the extra row for deleting winners. [Explicit constants (16)](bounds.md) give a sufficient precision before constructing the blocks. |
| [Two independent charges](result.md), `7f583175db1f6fa164632f26e81d1d816a3f9302` | Test the support bound with arbitrarily large coefficients. Use a fixed restriction before averaging the counts of surviving columns. The proof of mass averages their absolute coefficients separately. Under mean absolute error on a uniform tournament, bare cycles suffice at mass eight and cubic support. Mere coverage is also cheap. |

**First remaining checks.** The [receiving assessment](https://github.com/amcnamara/research-complexity/blob/dab3055f048090b2f44b79aaf80ba29b4f49f4b7/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-085058-alignment.md#the-constant-error-comparison-changed) checks (14) conditional on the internal law. An independent reviewer should test the statement for all literal refinements before reading the construction. The most consequential new inputs are (5), the step to arbitrary accuracy in (7), and the stability bound (9). All are hand proofs with partial formal checks below. In (16), fixing the observation depth and the exponent of polynomial loss before the block construction is essential. There is no claimed matching rate for positive constant error. The proof fixes the row budget before the block size. A quantitative lower bound approaching the exact exponent would need improved control of that dependence or another argument. The exact upper construction remains valid for this relaxed target.

## Attribution and comparison

* [Potechin and Zhang, ICALP 2024](https://doi.org/10.4230/LIPIcs.ICALP.2024.117), [Definitions 5–9, 30 and Theorem 32](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=5), fix the twins, ordering equations and an exact nonnegative construction of cost $`2^n-n`$. PDF SHA-256 `a401a225e14eb2fbb7440508c5cb6f8ed44e1d1273927220ee16d5a0522e3bc1`. Interpret smaller as beating larger in the represented order, swapping twins to match the selector convention. Boolean side equations vanish. Every expanded multiplier term times its axiom gives an allowed column or zero, so merging cannot increase either cost. Here the guarantee is an inequality on Boolean inputs and arbitrary real lists.
* [Göös et al., Section 4.1, (4)](https://arxiv.org/pdf/2205.02168v3#page=13) already study the uniform residual in approximate Nullstellensatz. [Section 4.2, Lemma 1](https://arxiv.org/pdf/2205.02168v3#page=14) gives a degree lower bound for SoPL at error one half. Neither bounded degree nor the SoPL encoding is imposed in (14). Even one winner already uses $`n-1`$ literals. Results about sparsity allowing unrestricted subcubes also have a different hypothesis. Without requiring each term to force a violation, one constant cube represents one exactly.
* For the tail bound in (5) and (7) see [Bardenet and Maillard, Proposition 1.2](https://arxiv.org/pdf/1309.4029#page=2). Apply it to the number of common dominators as sample size. The degree of interpolation is chosen independently of the final sampling fraction.
* The exact pins and SHA-256 checks are in [the first comparison](tolerance.md) and [the update](updated.md). The proofs inherit the placement argument, exact gap compatibility and character construction cited there and in [the repair](repair.md). The tolerance calculations, signed thinning, block induction and norm-controlled correction are proposed contributions to this receiving test. The matching estimate itself is inherited.

The shared index searches included `approximate Nullstellensatz`, `signed tournament identity`, `approximate ordering signed certificates` and `ordering principle`, with lexical and semantic searches, source checks, academic citations and web follow-up. The local S2AG CS snapshot of November 10, 2026 has citing years from 2020 and abstracts from 2018. Crossref to arXiv runs through July 2026 and the arXiv window through December 25. Some vectors were stale. `scholar cite` found one S2AG citation for `arxiv:2205.03577`. The ICALP DOI had two OpenAlex citing records and no resolved S2AG ID. These are incomplete sources. Priority and independent proof review remain open.

## Verification boundary

* [Correction.lean](Correction.lean) proves `RowCorrection.correction` for additive projections. Given compatibility and triangularity, it establishes all targets simultaneously at a geometric sum times the initial discrepancy. For a fixed number of steps this cost is polynomial in the projection bound.
* [Filter.lean](Filter.lean) proves `RowFilter.combine`. Coordinate permutations with character signs give contractions along every path. A single correction has norm at most the sum of the input norms and takes each uniquely assigned character from its designated input. [The replay](repair.py) and this file were first delivered at `28a86beaebe4e0cd4c3027ced1636cde770e43db`.
* [Price.lean](Price.lean) proves `UniformPrice.price`. From the laws for each restriction, bounds on the columns and the per-column probability bound, it derives both inequalities in the proof of (14), in the form $`1\le\alpha T`$ and $`1/V-\epsilon\le\alpha M`$ with $`\alpha=(8m/n)^{k+1}`$ and $`V=1+\eta`$.
* All three declarations report only `propext`, `Classical.choice` and `Quot.sound`. Formal coverage excludes the sampling estimates, the block construction, the polynomial instances of the correction hypotheses, the transcript enumeration and the tournament restriction probabilities.

[Sampling replay](sampling.py) checks 43,236 ratios on the common support, 27,937 one-sided count atoms, a rational interpolation law of norm $`339/235`$, sink weights and the mean-square control through six vertices. With no non-dominating unmarked labels in the original sample population, keeping length instead of the right endpoint fixed moves the common-dominator count to disjoint values. The interpolation test then fails by a constant. Finite comparisons of signed and unit shifts show no universal improvement at small sizes.

[Repair replay](repair.py) checks 1,792 insertion inequalities on a signed combination of relabeled tournaments on seven vertices. It checks 3,870 and 19,495 moment identities after the ordered updates at two sets of parameters, including the $`b_t=(2K+1)2^{K-t}`$ schedule for $`K=3`$ and 34 slots. Reversing the order already breaks a previous constraint at level two. At six vertices, 61 transcripts repair all 18,880 accepted character indices and leave 13,888 rejected ones unchanged. The test uses one transitive target law and verifies all two-row marginals. This small test cannot witness the asymptotic winner deletion argument since its target puts all mass on winners.

## Replay

Run in Bash at the repository root. This uses the existing sibling `../math` checkout with Lean 4.19.0 and mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The three printed source hashes are recorded in the tolerance notes.

```sh
set -e
d=programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-error
g=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets
git show 499b4c7c01a23efe920cc08283def77f3d4a9c78:"$g/ge-check-seven/review.md" | shasum -a 256
for file in insertion mass; do
  git show 1364ef00983c603e3b6993c044db6d13605d8f88:"$g/ge-order-local/$file.md" | shasum -a 256
done
(
export PATH="$HOME/.elan/bin:$PATH"
td="$PWD/$d"
cd ../math || exit 1
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b && test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)" || exit 1
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
for file in Correction Filter Price; do
  lean -t0 -DwarningAsError=true -j 3 --root="$td" "$td/$file.lean"
done
)
python3 -B "$d/sampling.py"
python3 -B "$d/repair.py"
python3 - <<'PY'
from math import comb
for m in range(7,513):
    b=2**((m+1).bit_length()-2)
    assert 2*b-1<=m<=4*b-2 and m-b-b//2>0
    assert sum((-1)**j*comb(m,j+1) for j in range(b))==1-comb(m-1,b)
print("506 newer sink checks")
PY
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```
