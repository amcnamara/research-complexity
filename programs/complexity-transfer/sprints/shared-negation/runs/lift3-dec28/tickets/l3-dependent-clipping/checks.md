# Precedents and verification boundaries

## Earlier results and differences

The [scoped question](https://github.com/amcnamara/research-complexity/blob/483da1b1141c73d59476211223d7516fd7637ba3/programs/complexity-transfer/sprints/shared-negation/SPRINT.md) uses the [original comparison](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/shared-negation/SPRINT.md). The role is MERGE and the proof obligation is reuse.

| Evidence used | Contribution here |
|---|---|
| [Positive preprocessing and the order reversal](https://github.com/amcnamara/research-complexity/blob/286ea4a5045cc5bb4b229b3f4002f02ecc89fc5b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-014629-two-laws.md#consequences-and-an-explicit-escape-on-this-law) | [Padding](padding.md) uses extra raw positive cuts of a local weight less one computed bit. The count is shared even with a linearly changing second bank. |
| [One-dimensional sweep and imperfect tests](https://github.com/amcnamara/research-complexity/blob/286ea4a5045cc5bb4b229b3f4002f02ecc89fc5b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-29-014629-two-laws.md#hard-laws-on-a-single-piece) and [the direct permission tasks](https://github.com/amcnamara/research-complexity/blob/86682b0a0c758623998ecc4f32f4378a58c4789a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-product/product.md#the-map-and-constants) | [Two independent traversals](closed.md) count settings of physical NOT inputs on failed rows while leaving every raw port accessible. |
| [GUARD on global positivity, signed parameters and vetoes](https://github.com/amcnamara/research-complexity/blob/316488dc01033a6cb3dc5b011f2754de21bc34ff/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-weak-guards/computed.md) and [earlier rank omission](https://github.com/amcnamara/research-complexity/blob/24bb0fec3a44f7a7d58a451aaddac7a30ef808f2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-changing-layers/guard.md#expose-the-requested-complements) | [Conditional masks](control.md) allow signed controls from sparse count sets to change what every argument reads. A coherent-row law tests the change. The previous varying veto already handles coherent rows. |
| [Regional review](https://github.com/amcnamara/research-complexity/blob/e19221cea2f5b9a84a12e56f9555f32cd008740c/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md) and [original WINDOW review](https://github.com/amcnamara/research-complexity/blob/1f42985a23d9f3b842688c7f2759ab1c7040c197/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-windows/review.md) | [Coarse comparison on failure](selector.md) prices one actual full decision by masking the fallback word. The scope of each earlier check remains unchanged. |

All new statements here are candidate deductions. An equivalent output can bypass the rotated socket gates. The example checks the cost of the proposed composition. The necessity result uses only the decision and its actual physical word.

## External comparisons

* [Valiant, SIAM Journal on Computing 1986, abstract](https://epubs.siam.org/doi/10.1137/0215037) gives an efficient monotone simulation on one Boolean slice. We use the elementary omitted-bit version and pay for every slice of each supporting bank. [Kardeş v1, Lemma 5.1, p. 10](https://arxiv.org/pdf/2612.00464v1#page=10) concerns a monotone function restricted to a weight interval, with size dependent on interval width. Sharing small local restrictions at growing widths is inherited from the [regional construction](https://github.com/amcnamara/research-complexity/blob/812d6c58bf954295bbc902deddfc45780f44b82a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-projected-budget/budget.md#physical-circuit-cost). The new use of the slice simulation supplies the compensating counts on masked inputs.
* [Fischer, Lectures on Network Complexity, April 1996 revision, Theorems 4.1 and 4.3](https://engineering.yale.edu/application/files/8117/3688/9867/tr1104.pdf#page=16) treats system decrease and size under the full input-inversion allowance. [Amireddy, Jayasurya and Sarma v1, Theorem 4.3](https://arxiv.org/pdf/2301.00136v1#page=17) gives a monotone decision tree of height $k+1$ from $k$ NOTs. These comparisons do not give the distinct settings forced under a fixed failed prefix at the specified physical cap. No claim to the first use of weight substitution, inversion trees or threshold comparisons is made.

I searched the program and cumulative indexes for inversion complexity, monotone composition, dependent inputs, slice clipping, overlapping supports and transcript restrictions, and checked relevant published proofs and later corrections. Some cumulative sources and vectors reported staleness. The academic graph used S2AG CS v2 dated 10 November 2026 with citing years from 2020, arXiv metadata through 25 December, Crossref to arXiv from July 2026 and selected OpenAlex updates. Both citation directions were queried. The searches for `2301.00136` and `10.1007/978-3-030-58150-3_23` resolved to one citing and 23 referenced records. `2612.00464` and `10.48550/arXiv.2612.00464` yielded five OpenAlex citing updates on 26 December and no S2AG reference list. `10.1145/320941.320945` and `10.1137/0215037` yielded eleven and three citing records respectively, with no references in that snapshot. The Yale revision and both arXiv statements were inspected. The Valiant check reached the journal abstract. No exhaustive check of early translations, alternate editions or unpublished developments was possible. Priority remains open.

## Reproduction

From the repository root use the pinned Lean 4.19.0 toolchain with its sibling Mathlib checkout.

```sh
set -e
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-dependent-clipping
for file in selector padding control
do
  python3 -B "$d/$file.py"
done
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(
  cd lean || exit 1
  for file in Deficit Selector Padding Control
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$file.lean" || exit 1
  done
)
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

[Deficit.lean](Deficit.lean) checks scaled telescoping and counting via the reference word. [Selector.lean](Selector.lean) checks proposal values, live recovery and the three fallback regions. [Padding.lean](Padding.lean) checks the compensation guard, cancellation and readout. [Control.lean](Control.lean) checks omitted signs, exact splits, reserve multiplicities and the splice. All twelve declarations passed with trust zero and warnings as errors. The splice uses no axioms. The reserve identity uses `propext`. Recovery and the auxiliary coordinate use `propext` and `Quot.sound`. The remaining declarations also use `Classical.choice`.

[selector.py](selector.py) passed 6,402 selections, 11,424 auxiliary cuts and 56,160 path controls. [padding.py](padding.py) passed 1,284 guard cases and 245,760 padded tests. [control.py](control.py) passed 81,912 control-cell checks and 36,864 switched support tests. These finite checks exercise the gate identities and cost mechanisms. They do not verify the host placement, lifting inputs, probability estimates, coverage of arbitrary distributions, asymptotic prices or novelty. The signed extension and matching lower and upper constructions have no independent verdict.
