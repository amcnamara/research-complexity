# Can a rare exceptional set evade the width test?

**Yes, for uniform distinct promised prints at locality three.** This is a candidate obstruction for the [uniform obligation](../../../../../../OBLIGATIONS.md). The fraction of promised prints that must be set aside to make the first truth bit exact is $`2^{-\gamma m+o(m)}`$ with $`\gamma\gt3/10`$. Both colours separately have this exponent. Removing all promised second steps suffices. Keeping the full promise still requires correctness even there.

| Finding | Scope and witness |
|---|---|
| [Promised denominator and universal deletion](density.md) | Count each distinct padded string once, including redundant names. An entropy maximum gives the exponent for each colour. Joint types price a second step. Guards eliminate stray components without changing the exponential rate. |
| [Exact rank and overlap](families.md) | At growing $r=o(m)$ divisible by 24, the union of **all** expensive faces and the smallest fraction hitting them have the same exponent as the deletion. Free positions can include names. Even through $`r\le m/32`$, the union is exponentially sparse. Disjoint one-entry-per-site controls give matching sublinear rates and explicit deletion guarantees. |
| [Constant numerical error](robust.md) | With only truth entries free, exponential width at root mean square error $1/3$ costs an extra $`\Theta(r\log m)`$ bits of density loss once $`r=\Omega(m/\log m)`$, up to $m/100$. Shorter products recover the sharp exponent. A Boolean completion can be wrong on $1/9$ of a product face and still requires exponential width. |

The only circuit upper bound needed on both constructed unions is one polynomial-time generated, polynomial-size Boolean family with access to the entire print. The definition of the unions and the proof of their sizes are existential. Neither recognition of the layouts nor advice identifying the data positions is given to that family. All randomness in the counts and the existence proofs is separate from evaluation.

**First missing implication.** A small set in this measure can carry every difficult input of interest. Exact tree width on a restriction does not force expensive computation there, and an arbitrary separator cannot discard even one promised print. A worst-case argument would still have to exclude every polynomial time bound while allowing arbitrary sharing and redesign. This work gives no such conversion. A separate test suggested by the proof is to free **name bits** on the approximate faces. The return relation in the partition lemma is then no longer fixed. Does the extra $`\Theta(r\log m)`$ loss persist at linear dimension?

## Predictions and comparisons

I had already derived the [optional statistic and its promotion](../bit-optional-statistic/maps.md) and the [quadratic width calculation](../bit-optional-statistic/barrier.md) at `6a20926a8440bfc40285a8d1322b3b36aa9b92a5`. Before new comparisons I recorded the prediction that prescribed clock links would make that construction sparse even after varying names. I expected both high approximate width and cheap uniform evaluation to survive on a union, with a gap between breaking completeness and destroying rank. The competing explanation was that redundant arguments and isolated padding would cancel the cost. Those earlier proofs contain no count in the promised measure.

The fixed clock was a poor guide to **exact** rank. Permuting the checks and copies while keeping one composite cycle leaves enough independent choices to achieve the sharp rate for every growing sublinear data size considered here. The exact example fails the constant-error test even without deletions. The separate prediction that return wiring constrains approximate rank led to the partition and product bounds. The adverse tests for disconnected cycles, surviving fixed tails, simultaneous changes of names, and errors after breaking the original faces are in the linked proofs and scripts.

At starting revision `af7644ef53d6bf1bc10246d73ff37c9e0046526c` the [model](../bit-model/proof.md) prices all wiring. The [common-tree](../bit-common-trees/matching.md) and [fixed-wiring](../bit-common-trees/fixed.md) controls already use short paths, switching local checks and crossing matchings. They work with two increasing zero-based names at locality two. Here a single cycle enforces every pair constraint with one stop bit. Counting its ordered layouts, coupling to arbitrary guarded backgrounds and accounting for overlapping faces use the specified locality-three print with ordered distinct one-based names. Neither the denominator nor the error law is transferred from the earlier encoding.

## External comparison and priority

* For the type count and fixed points see the [primary comparisons](density.md#verification-and-comparison). In particular [Moisset de Espanés, Osses and Rapaport, v1, Section 2.1](https://arxiv.org/pdf/1203.1595v1#page=4) concern a random Boolean network with source values fixed. The [related journal record](https://doi.org/10.1016/j.biosystems.2016.10.003) was not assumed identical. Edge conditioning here breaks full input symmetry, so we prove the expectation bound within each weight class.
* [Razgon, IPEC 2021, Theorem 14](https://drops.dagstuhl.de/storage/00lipics/lipics-vol214-ipec2021/LIPIcs.IPEC.2021.25/LIPIcs.IPEC.2021.25.pdf#page=7) bounds ordered binary decision diagrams for monotone graph CNFs by a matching parameter. [Bova et al., v3, Theorem 4](https://arxiv.org/pdf/1411.1995v3#page=10) use expanders to lower-bound decomposable negation normal form size. Complementing input bits gives the independent-set interpretation. Here an induced matching gives a literal rank minor, and the count concerns the surrounding promised descriptions.
* [Li, Wu and Yang, v3, 11 June 2025, Corollary 4.6](https://arxiv.org/pdf/2403.03530v3#page=15) discuss average depth for exact CNF and DNF evaluation. Our last-step split permits constant distributional error. Its depth bound is proved directly, after a two-step constraint on a free successor entry. [Conference](https://doi.org/10.1007/978-981-95-0215-8_15) and [related journal](https://doi.org/10.1016/j.tcs.2026.116192) records were checked for discovery only.

Program, legacy and paper searches included semantic search and the offline academic graph. Terms included promised prints, planted fixed points, Boolean networks and attractors, method of types, feedback, decision trees and bounded-width DNF. Reference and citing searches sampled arXiv and publication identifiers where found, including `1203.1595`, `2103.09115`, `1411.1995` and `2403.03530`. The graph reported S2AG CS-to-CS dated 10 November 2026 with citing years from 2020, arXiv 316 with metadata through 25 December 2026 and Crossref to arXiv from July 2026. The legacy index reported staleness. Some identifiers had no resolved graph node or incoming records. Direct primary checks supplement the index. Later editions and citation coverage remain incomplete. Priority is open. No external theorem is needed as a premise.

## Author verification

* [counts.py](counts.py) checks 258 ordered address pairs and 5,884 omitted-set and type combinations. The small complete counts in [density.md](density.md#verification-and-comparison) include actual syntactic multiplicities. Larger second-step ratios are diagnostics.
* [cycles.py](cycles.py) checks all 131,072 vertex cases on 32 printed words in four small faces, both orientations, and the single raw positions of the varying entries. Disabling the pair test gives one extra edge. Disabling the stop or disconnecting the cycle gives two each.
* [feedback.py](feedback.py) checks 70,304 two-bit local toggles using increasing name lists. On the 7,904 cases without either return dependency there were no changes to the predicted bit. With just the direct or just the two-edge dependency there were 1,600 and 2,080 changes respectively. It also tests eight small products and two broken guards. The tiny controls test the equations, without testing asymptotic expansion.
* Under Lean 4.19.0 at trust zero, [Guards.lean](Guards.lean) proves `typeBound` and `shellBound` with `propext`, `Classical.choice` and `Quot.sound`, and `guardEdges` and `liftNext` with `propext` and `Quot.sound`. [Cycle.lean](Cycle.lean) proves `propagate` with no axioms, `allTails` with `propext` and `Quot.sound` and `next` with `propext`. [Feedback.lean](Feedback.lean) proves `sameReturn` and `incompatible` with no axioms and `productEdge` with `propext`. The probability laws, actual names and cycle orbit, guard choice, entropy, coding counts, rank, partition and uniform resource bounds remain hand arguments. These checks have no independent review credit.

Run from the repository root. The guard proof uses the sibling Mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -e
D=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-dense-control
T="$PWD/$D"
python3 -B "$D/counts.py"
python3 -B "$D/cycles.py"
python3 -B "$D/feedback.py"
for f in Cycle Feedback; do
  (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --root="$T" "$T/$f.lean")
done
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true --root="$T" "$T/Guards.lean")
node graph/github_math.cjs "$D/"*.md
node --test graph/test_markdown_math.cjs
```
