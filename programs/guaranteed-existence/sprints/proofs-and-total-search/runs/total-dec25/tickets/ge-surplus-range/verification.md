# Growing surplus · handback

[Range and construction](range.md) · [Rate and crossover](rate.md) · [Register](../../../../../../OBLIGATIONS.md)

The all-column comparison gives the order of functional real mass through $d=O(\sqrt n)$. For $`d/\sqrt n\to\infty`$ even the best one-hot perturbation preserving every preceding single-deletion marginal loses a diverging factor against this upper certificate. [Equation (9)](rate.md) concerns the specific centered lift. It separates the point where the lift loses constant-factor agreement with the upper from the later point where the older matching witness overtakes it. No change to the plain upper bound is proved.

## Prior work and dependency status

* This extends [ge-surplus](../ge-surplus/verification.md) at `fee87b8599904f2a4d16103e0f111a156913c96f`. The files `check.py` and `upper.py` there supply the general atom formula and upper expansion for replay. The symmetric multilinear diagonal reduction is proved in [loss.md](../ge-surplus/loss.md). The initial range argument and exact checks were published at `029e44589bf5a86fc3cc87a8b007e0b19fc07c7a`. The rate calculation strengthens the bracket on logarithmic loss there.
* [Potechin–Zhang, ICALP 2024](https://doi.org/10.4230/LIPIcs.ICALP.2024.117), §4 question 1, published 2 July 2024, asks how the cost depends on surplus and functionality. [Tripodo, Hexagon 2611.01187v1](https://hexagonmath.org/2611.01187v1), 27 November 2026, external preprint with reported Lean companion, already has the functional transition and a matching-supported lower witness. Proposition 14 and Lemma 15 compare $m I(d,n)$ with $R I(d,n)$ for $n\ge4$. We use the same columns. The upper identity and integral comparison are given in the range proof. The earlier lower witness is used only for comparison. Its formalization was not replayed.
* [Carlen–Lieb–Loss, Theorem 1.1](https://arxiv.org/abs/math/0508096v1), March 2006, controls products in either matrix direction. [Roos, Theorem 1.2 (19)](https://arxiv.org/pdf/1906.06176v2#page=7), version of 10 May 2020, [published article](https://doi.org/10.1080/03081087.2024.2436061), controls normalized permanents by block moments. We use pairs and singletons to detect sign agreement. Proofs of the needed cases are included here or in the parent. No priority claim for either inequality.
* Starting at `1953090b968b2c42f1cde2b57e6d86e21cb7b043` we checked the published program index, searched the shared collections for disjoint subset convolution and permanent estimates, and revisited the online primary texts and later surplus searches. The parent records the additional offline citation and semantic searches, using November 2026 S2AG CS, July 2026 Crossref links and arXiv through 23 December. Coverage is incomplete. Priority of this application is open.

## Replay

Use the repository's Lean 4.19.0 pin and the local compiled Mathlib revision `c44e0c8ee63ca166450922a373c7409c5d26b00b`. From the repository root,

```sh
d=programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-surplus-range
python3 -B "$d/range_check.py"
python3 -B "$d/signed_check.py"
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/Mixed.lean")
```

[Direct sums](range_check.py) verify mass, deletion, the two levels, identical boxes and (6) in rational arithmetic. Permuting rows and hole names fixes one collision. Permuting outside rows reduces boxes to multisets of row masks. Selected results follow.

| Holes | Surplus | Box representatives | Peak |
|---|---|---|---|
| 2 | 1 | 4 | $1/4$ |
| 2 | 3 | 20 | $5/16$ |
| 2 | 6 | 84 | $5/16$ |
| 3 | 3 | 330 | $88/729$ |
| 3 | 4 | 792 | $320/2187$ |
| 4 | 3 | 15504 | $25/512$ |

At surplus three, the upper certificate evaluates to one on all 1,024 boards at two holes and 262,144 boards at three holes. The script also evaluates the exact common-box formula at larger sizes. At $n=4096$ and $d=512$ the complementary difference alone forces over $`28000\beta`$. These large controls use (7), without enumerating boards.

[Signed matrix checks](signed_check.py) compare (10) to (3) in 196 cases including identical sets, alternating complementary sets and seeded heterogeneous sets. They verify the block inequality for consecutive pairs, the pair moment with the diagonal removed and a relaxed squared version of the weighted unpinned bound at nonzero column norms. Printed large-size ratios use floating point only for the final comparison.

[Lean checks](Mixed.lean) prove `Mixed.normalized` for square tables of nonnegative squared entries with row sums at most their dimension, and `Mixed.mixed` for the complete subset sum (4). The latter sums over all choices of slots, so each permutation reindexes the subsets directly. `Mixed.complement` proves the complementary change identity given zero proper subproducts of the difference. `Mixed.convolutionStep` and `Mixed.penalty` verify the conditional norm inequality and final quadratic optimization. All five declarations printed just `propext`, `Classical.choice` and `Quot.sound`. Construction of the signed measure, passage from columns to moments, the block induction, sign agreement, analytic estimates and final asymptotics remain hand arguments. No independent review is claimed.

**Next decision.** Review (1) independently of the sharper rate. For the latter, test whether individual row flips or a single very biased row invalidate the uniform column variance estimate (11). For an extension beyond this range, allow changes in more than the highest interaction and specify exactly which smaller marginals remain fixed.
