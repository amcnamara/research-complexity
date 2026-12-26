# Reproduction and limits of the checks

Use the checkout root. The Lean commands use the pinned toolchain under `lean/`.

```sh
d=programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-residual-one
python3 -B "$d/check.py"
(cd lean && "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true "../$d/Ascend.lean")
(cd lean && "$HOME/.elan/bin/lean" -t0 -DwarningAsError=true "../$d/Charge.lean")
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```

## Lean 4.19.0

* [Ascend](Ascend.lean) proves selection at any finite cap from the losing-input transition, recovery at the two-bit proposal allowing any illegal answers, and two group-size calculations. `select` uses `propext`, `Classical.choice` and `Quot.sound`. The other three use `propext` and `Quot.sound`.
* [Charge](Charge.lean) proves `aggregate` for ternary trees and `twoTrees` for the total number of covered labels. At the leaves assume the true base bit fits under the base score and the score increase covers the list of isolated upper-bound rises. The joint bound follows inductively, including when both base child scores and the fresh score vanish. The lists in the application have no repeated indices. The code also checks the local capacity and upper bound, rank crossing, margin, final addition and necessity of a reply change at an uncovered pivot. `increment` and `pairNeeded` use no axioms. `crossing` and `pivotal` use `propext`. `capacity`, `passes`, `charge`, `upper`, `margin`, `account`, `combine`, `aggregate` and `twoTrees` use `propext` and `Quot.sound`.

These checks establish the indicated implications under their explicit inputs. The K3 encoding, score circuits, asymptotic comparisons, sampling and closure, affine-action arguments, set-pair count, choice of losing inputs and applicability of the leaf hypotheses are hand proofs. No formalization of the complete lower bound is claimed.

## Finite tests

[check.py](check.py) enumerates small support and truth tables. It does not run a search procedure on K3 instances.

| Test | Observed |
|---|---|
| Selector graph for a two-bit AND, two panels and two selectors | All 37,180 vertex subsets of the threshold sizes on 16 and 17 vertices. Minimal flag supports exactly equal the four intended pairs. |
| Deliberate errors | Allowing mixed panels gives four extra minimal supports. Removing display agreement allows the empty support. |
| Seven seed slots of a ternary tree of depth two | 279,936 labelings and 440,384 subset tests of the lower and upper score changes. Repeated occurrences of the same source are allowed. |
| Cyclic positive supports | 345,100 position-pair bounds including wraps and incomplete cycles. |
| Two input signals and common cuts | 19,570 integer transcripts, 15,418 separated ranges and 224 one-call rows including arbitrary illegal continuation bits. |
| Set pairs in the toy graph | All 16 pairs across the two orders satisfy disjointness and cross intersections. |
| Affine rescaling | 16,923 sets of size at most four at prime lengths through 23 satisfy the disjoint-sublist bound. |
| Two AND or OR outputs on four bits | 16,224 increasing chains. All 36,720 invisible steps satisfy the product lower bound under thinning at probability one half by exact counting. |

**Active controls.** A leaf shared between two isolated sources can cost only one unit even when both make its upper bound rise. A prefilled leaf can change truth at fixed score. These controls in the tree test explain the hypotheses of [the charging rule](tree.md#two-quantities-for-unrestricted-encoders). For the graph argument, an arbitrary three-input majority is not fixed by just one companion one or zero. For instance, its output still changes with the third bit when the first two are opposite. Thus the AND/OR thinning proof cannot simply be applied gate by gate to a general positive encoder. An easy seed consisting of one literal permits positive recovery without the query, so the common-interval argument would be false for that control.
