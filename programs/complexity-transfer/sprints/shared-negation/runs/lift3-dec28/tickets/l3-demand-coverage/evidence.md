# Comparison and replay

This is a STRESS return for the gadget question based at `dfcfcd45f2115dfb6df8ee44776ba98907f8ded1`. The new claims concern demand coverage and physical wires in specific presentations. All are candidates. I did not conduct an independent review.

## Distinctions from related results

* [The earlier label test](https://github.com/amcnamara/research-complexity/blob/a8ffa1bbb580418fbeb43a7f3fe51564279e797b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-prefix-coverage/labels.md) forces collisions in preimage records checked equation by equation. Its [loss argument](https://github.com/amcnamara/research-complexity/blob/a8ffa1bbb580418fbeb43a7f3fe51564279e797b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-prefix-coverage/loss.md) forces deficiency even across different orders for full surjectivity. Here [actual image votes](vote.md) allow a strengthened test at the mark's own label. [The tilted normal](terminal.md) quantifies alternatives for arbitrary final projections under its specified lower-record premise. It permits losses of admission as an escape.
* [The individual-term test](https://github.com/amcnamara/research-complexity/blob/a165a50863f60819da71c8a6f452720e378cfd31/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-covered-bases/cover.md) provided the hyperplane and a compulsory pair seen separately. Its [whole-trial count](https://github.com/amcnamara/research-complexity/blob/a165a50863f60819da71c8a6f452720e378cfd31/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-covered-bases/result.md) explicitly left sharing open. The new arguments use the intersection of a kernel with a template space, compulsory alternatives with a common choice word, and separating probes or distinct values on successive restricted domains. They count wires even if later circuits have no way to identify a successful reader.
* [Changing measurements](https://github.com/amcnamara/research-complexity/blob/ad993985b492ae5d391ccf13cbe3c7f39acd3d8a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-changing-measurements/records.md) studies the cubic cost of local records and limited communication, including [a common cache](https://github.com/amcnamara/research-complexity/blob/ad993985b492ae5d391ccf13cbe3c7f39acd3d8a/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-changing-measurements/adaptive.md). In this ticket there is no communication restriction. The projections can depend arbitrarily on the mark and cut. The price uses coordinate answers or whole rows of simultaneous observations. Each model permits operations outside the other.
* [Dispersion of one joint operand](https://github.com/amcnamara/research-complexity/blob/0baa18045797540feed64c8bf527eda39957f645/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joint-operands/joint.md) tests adaptive inspections and lists computed on the prefix. [The common-positive rank test](orders.md) fixes orders before the mask but allows choice among all prelisted maps after the full suffix. Its rank lower bound uses only future terms compulsory in every expression. The subsequent blocked construction at `f690b576f8e3757d4c98f9882d6422392de2029f` was seen after the wire arguments. I traced [how it can escape](escape.md). The subquartic upper calculation is credited to that separate candidate. Its [subsequent transfer](https://github.com/amcnamara/research-complexity/blob/f15965fc762bd9b3435e0632c274aeaaefe8a994/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joint-operands/transfer.md#exponents-and-comparison) gives the same threshold exponents.

## External comparisons and limits

[Wegener, Definition 2.1](https://www.mobt3ath.com/uplode/book/book-95108.pdf#page=2) describes a slice with only one nontrivial weight. Here a legal upper-layer negative can inherit the positive flags of numerous lower masks. [Kardeş, v1, Theorem 1.3](https://arxiv.org/pdf/2612.00464v1#page=3) allows a fixed additive saving for general monotone families in polynomial size. The growing saving compared here uses the special span predicate, fixed port construction and fixed physical degree.

[Forbes and Guruswami, Definition 2.4](https://www.ias.edu/sites/default/files/math/csdm/14-15/ForbesGur.pdf#page=5) counts rank-loss events or their sum under a family of linear maps. The individual future requests, simultaneous coordinate exposure and physical gates supporting those observations are additional requirements here. [Pitassi and Robere, Theorem 2.2](https://www.cs.toronto.edu/~toni/Papers/pr-stoc18.pdf#page=4) states the algebraic tiling characterization of monotone span program size. Our array already specifies a span test and the charge is for a Boolean circuit deciding it on an interval. [Fulman and Goldstein, v4, equation (1)](https://arxiv.org/pdf/1211.0504v4#page=1) gives the distribution of one rectangular rank. The small loss estimates here use direct subspace counts. The position tests and tilted law use other arguments.

I searched the shared program index by operation and by the assigned pin, including semantic queries for projected images, marked systems, prefix terms and covered bases. Some queries ran with stale vectors or gave no hits. I followed actual paths and revisions. The older local graph reported staleness. The offline academic snapshot reported S2AG CS v2 of 2026-11-10 with citing years from 2020, abstracts from 2018, Crossref to arXiv of 2026-07 and arXiv changes through 2026-12-25 with partial later updates. Title searches included monotone span programs, slice functions, limited negations, rank distributions and universal classes. Citation and reference samples used arXiv `2612.00464` and its DataCite identifier, `1411.7455` and [the proceedings identifier](https://doi.org/10.4230/LIPIcs.APPROX-RANDOM.2015.800), `1211.0504` and `10.1214/13-AOP889`, and publication identifiers `10.1145/3188745.3188914` and `10.1016/0304-3975(85)90209-9`. Some identifiers had no resolved S2AG record or no indexed references, including the proceedings lookup for rank condensers. The locator above uses the longer manuscript. I did not infer equivalence of every edition. Recent OpenAlex leads including `10.5281/zenodo.25446092` and `10.5281/zenodo.25165297` were not used as evidence. Web checks covered the primary statements cited above. A separate Carter–Wegman copy was inaccessible in this pass. No argument requires it. Priority remains open.

## Replay from the repository root

```sh
r=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets
d=$r/l3-demand-coverage
for file in pin probes selective orders reuse blocked
do
  python3 -B "$d/$file.py"
done
git show a8ffa1bbb580418fbeb43a7f3fe51564279e797b:"$r/l3-prefix-coverage/transfer.py" | python3 -B
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
for file in Demand Selective
do
  (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$file.lean")
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

[Demand.lean](Demand.lean) checks the flat membership equivalence, a forced sign from a kernel-annihilating observable, retention of an image, the necessary kernel direction and injective wire count. [Selective.lean](Selective.lean) checks recovery from chosen lifts, missing-operand silence at the level of the equation, branching counts, a large-name inequality and wire distinction. Both ran on Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, warnings fatal and trust zero. The printed axioms use only `propext`, `Classical.choice` and `Quot.sound`, with subsets or none for individual lemmas.

| Script | Observed finite checks |
|---|---|
| [Pin](pin.py) | 4,165 shorter maps, 104,230 rank transitions, 69,904 list-error pairs, 163,931 mixed keys and 120,468 padding cases |
| [Probes](probes.py) | 256 same-cut valuations, 64 opposite signs, 1,024 different-cut valuations, 334,960 clock substitutions, 18,547,006 lost pairs counted by support, 27 character expansions and 2,718 size tuples |
| [Selective](selective.py) | 15,126 restriction sets, all 65,535 nonempty two-level families, 447,200 count checks and 152 budget tuples |
| [Orders](orders.py) | 288 dimension budgets and 76,808 complement counts |
| [Reuse](reuse.py) | 5,454 slot events, 4,390 tight, and 720 permutations with two common words |
| [Blocked](blocked.py) | 256 reply patterns, 160,673 distance comparisons, 24,752 windows and 770 block scales |
| Earlier placement | 2,778 selector words, 1,523,930 guesses, 124 padding budgets and 5,120 dual guards |

These are structural and combinatorial tests. The instance choices, global estimates, sampling, induction over all paths, sufficiency of the specified interfaces and scaling are written arguments. Neither the Lean fragments nor the finite counts verify the entire circuit construction or establish an unrestricted lower bound.
