# Comparison, limits and replay

[Finding](result.md) · [loss accounting](loss.md) · [geometry](geometry.md) · [prefix](prefix.md) · [path](path.md) · [budget](budget.md)

## Scope of the change

I used the [confirmed zero-score implication](https://github.com/amcnamara/research-complexity/blob/7002ba4dcaa189c3dbe5b82b32fb7df50df0709a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-free/review.md) with [its parent](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/result.md) and checked the original arguments for [conditional marker moments](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/reading.md), [physical transport](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/motion.md), [one shared time reference](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/rows.md) and [exhaustion of decisions](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/decisions.md). The [separate earlier order check](https://github.com/amcnamara/research-complexity/blob/24ec71b5b6d129c2c75cdb19df72175723032a06/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-order/review.md) includes an [exact proof with individual time distributions](https://github.com/amcnamara/research-complexity/blob/24ec71b5b6d129c2c75cdb19df72175723032a06/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-order/DecisionMass.lean). The [compiler review](https://github.com/amcnamara/research-complexity/blob/fc49d11bdf3fbabbffe70ac59fdcfda44104bbb5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-squares/review.md) and [layout review](https://github.com/amcnamara/research-complexity/blob/3d7716e17bb40eb0935bfe503e2a9d3b9e0b287c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-layout/review.md) support the physical premises. The scalar gap requires additional quantitative arguments throughout. Those earlier reviews do not cover these.

The first risk was a sequence of extremely small conditional probabilities when retaining the earliest possible action or nearest possible marker. Keeping just the heaviest possibility may miss earlier occurrences. The [sparse countercontrol](https://github.com/amcnamara/research-complexity/blob/8f2db019633118424c4834f8e81ee9377820cde0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-defect/result.md) tests this issue on the same physical scans. It had been compatible with either answer at polynomially many bits. The replacement of a **whole** short list, the determinant after reducing to marker features and the direct time-mass estimates are the additional steps used here. The [supervisor's mean result](https://github.com/amcnamara/research-complexity/blob/d49ad9d0221f07e53aa8f09d2bb105d67c82a987/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/mean_vote.md) is relevant to comparing precision regimes. No independent verdict on it is supplied here.

Earlier results on [square-root slack](https://github.com/amcnamara/research-complexity/blob/b4173980cd93c3cbe330ade64c3b9e4a1fb37823/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-slack/result.md) and [sublinear minority thresholds](https://github.com/amcnamara/research-complexity/blob/99dcd500cdd93afb29bfef609abd23738844d0ed/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-degree/review.md) involve full graphs. The former permits a smaller order through a bound. The latter concerns an $`o(n)`$ threshold for each sign. Here the given order is fixed, and it is one linear expression in the joint probability entries that can have a tiny nonzero value. A full graph at an even rejected size has a squared deficit at least four.

## External comparisons

* [Göös, Hollender, Jain, Maystre, Pires, Robere and Tao, v3, Appendix A, Theorem 15](https://arxiv.org/pdf/2205.02168v3#page=42) give an integer-coefficient bound of magnitude $`\exp(n^{O(d)})`$ for a degree-$`d`$ Sherali–Adams refutation of an unsatisfiable CNF with $n$ variables when that degree suffices. They bound rational data for an explicit system, then clear denominators. The bit exponent in this generic route depends on the degree. Our order of observation grows. We take a determinant only in the projection to the short moment inequalities. No encoding of the present model as a CNF refutation of comparable degree is assumed.
* [De Rezende, Potechin and Risse, v1, Definition 3.2 and Proposition 3.3](https://arxiv.org/pdf/2404.16722v1#page=9) relate Sherali–Adams coefficient size to a normalized functional with small errors on monomial multiples and near-nonnegativity on monomials. Here every applied restriction, nonnegativity and structural test is exact. We have only one small scalar and no input estimates for its products with arbitrary tests. Charging its nonnegative defect terms before reindexing is crucial. The known dual relationship by itself gives no bound on these time and prefix losses.

I searched the program and cumulative history for conditional markers, ordering, short prefixes, precision, local probability hierarchies and approximation, as well as semantic paper matches for proof bit complexity and the academic graph for Sherali–Adams coefficients. For the first comparison I checked both link directions for [the preprint](https://arxiv.org/abs/2205.02168), [the FOCS edition](https://doi.org/10.1109/FOCS54457.2022.00111) and [the journal identifier](https://doi.org/10.1145/3663758). The shared S2AG matches had 42 incoming and 67 outgoing records, Crossref two and one respectively. Local December 26 OpenAlex updates for the journal and preprint showed 21 citations each. For the second I checked [the preprint](https://arxiv.org/abs/2404.16722) and [the conference edition under the unary title](https://doi.org/10.1109/FOCS57990.2023.00008), linked by [the author's publication list](https://derezende.github.io/publications.html). Their S2AG results differed, with three and eight incoming records and zero and 24 outgoing records respectively. I used the preprint statements and numbering. I did not assume identical numbering across editions.

The local graph includes the November 10, 2026 S2AG computer science snapshot with citing years from 2020 and abstracts from 2018, July 2026 Crossref links and arXiv release 316 through December 25. Aliases overlap and some reference lists are empty. I sampled the results. Neither historical indexing nor forward citation coverage is complete. **Priority remains open.**

## Verification boundary

Four Lean files check fourteen component declarations.

| File | Declarations and scope |
| --- | --- |
| [Loss.lean](Loss.lean) | `charge` proves the rank recurrence, `replaceLast` the decrease for a set of integer keys, `duplicate` and `reindex` two absolute error inequalities. |
| [Minor.lean](Minor.lean) | `projectMinor`, `slackBound` and `paySlack` show the determinant charge for a positive coordinate at an integral active system with nonzero determinant, then its application to an observation's mass. |
| [Coverage.lean](Coverage.lean) | `propagate` and `excess` give a bound for a full traversal of the residue circle with errors, and `prefixCut` handles the arithmetic after reindexing a violation. |
| [Decision.lean](Decision.lean) | `otherHit`, `compulsory`, `advance` and `finishList` bound the individual time masses, advance and final count under the indicated comparison inequalities. |

Every declaration reports only `propext`, `Classical.choice` and `Quot.sound`. The extraction of the inequalities, their composition, the marker separation argument from the parent, the active vertex and size estimates, graph and machine steps, and the ultimate exponent remain hand arguments. This is an owner proof awaiting independent review.

## Finite tests

[The marker script](prefix.py) uses integer masses on finite words over blank and two marker symbols. It checks 2,428 retained lists, 5,670 earlier replacements and 40,416 feature inequalities. In the adverse case the probability of an omitted earlier marker after retaining one marker is $`2^{-200}`$. It becomes one after a further marker is fixed. The replacement still pays for the absolute mass. The full-prefix binomial identity and a factorial bound are also checked on small dimensions.

[The decisions script](decisions.py) uses separate past and current masses, including assignments without a common witness. It computes the error allowance directly and tests 267,331 cases, including ten zero-error cases, plus 54,209 extensions and 28,457 replacements by an earlier final cut. It also exercises a single exceptional unit in base mass $`2^{2048}`$. These do not represent a simulation of the complete machine.

For controls I reran the order checks including 1,260 clipped steps, 28,712 ticks and 14,725 decision matrices. The parent cut controls passed on 18,585 partial frames, 443,358 arc cases and 1,552 abstract laws. The earlier sparse tests passed on 770 prescribed traces, 440,640 field windows, nine exponent comparisons, 15 square controls and 30 adjacent misses, 189 reduced-port ball comparisons and 10,201 deletion cases. The mean checks included 960 remote hits and 32,895 integer totals. These are finite tests of the indicated implications. The exponent and port experiments use illustrative constants where the complete construction leaves them symbolic.

Replay on Lean 4.19.0 build `6caaee842e94` and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` from the checkout.

```sh
D=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-bits
for src in prefix decisions ../l2-check-order/controls ../l2-realize-free/cuts ../l2-balance-defect/stream ../l2-balance-defect/bands ../l2-balance-defect/test_copies; do
  python3 -B "$D/$src.py" || exit
done
python3 -B "$D/../../reports/mean_vote.py"
node graph/github_math.cjs "$D"/*.md
node --test graph/test_markdown_math.cjs
(
  cd lean || exit
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  for file in Loss Minor Coverage Decision; do
    "$HOME/.elan/bin/lean" --trust=0 -j1 -DwarningAsError=true -R "../$D" "../$D/$file.lean" || exit
  done
)
```
