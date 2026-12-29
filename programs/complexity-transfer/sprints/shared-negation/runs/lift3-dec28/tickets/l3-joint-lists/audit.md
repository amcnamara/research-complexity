# Verification, related work and limits

## Reproduction

Run from the checkout root with the repository's Lean 4.19.0 toolchain and the Mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -e
ticket=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joint-lists
for example in small examples colours
do
  python3 -B "$ticket/$example.py"
done
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
for name in Parity Compare Menus
do
  (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$ticket/$name.lean")
done
node graph/github_math.cjs "$ticket"/*.md
node --test graph/test_markdown_math.cjs
```

The scripts and nine axiom reports passed. The only axioms reported were `propext`, `Classical.choice` and `Quot.sound`.

* [Parity](Parity.lean) gives the unit projections, characterization by odd support size and lower arity from added agreements. [The nine-vertex test](small.py) and its [counts](joint.md#checks) distinguish the old known pairs from the new overlapping test. In particular a single unused coordinate can restore full support.
* [Compare](Compare.lean) checks one common row and column from the count threshold hypothesis, all steps on one grid point by double counting, and the descent sum. The threshold cost, distribution bound, guard and instantiation on the mixed product are hand arguments.
* [Menus](Menus.lean) checks the strict transition from the finite event bound, the number of loose groups and the distance of two candidate count vectors. [The small color table](colours.py) checks 6,561 independent-edge inputs, 10,577 live names and 17,504 same-rank single refinements on eight edges. Reducing the four chosen colors to three gives an explicit collision. The test uses a special small coloring. Existence for growing width is the hand proof in [the count construction](counts.md).
* [The mixed and tree checks](examples.py) give 2,205 negative and 355 positive profiles of three small tasks with five possible extra trees. The tests check the two ports at an activation, directions on a stem and triangle, and the second-leaf rule. On the three-dimensional cube they enumerate 384 spanning trees and all 4,096 edge subsets. At subset sizes zero through twelve the maximum numbers agreeing with any prescribed bit pattern are 384, 224, 130, 75, 45, 24, 16, 8, 5, 3, 2, 1 and 1. The checks use integer inequalities against the one-edge marginals for inclusion and exclusion and the resulting mixed-pattern estimate. These finite tests do not establish the general probability estimate.

The large-order placement, expander estimates, local consistency invariant, joint linear checks, probability laws and asymptotics, full raw gate budgets, growth rates of the oriented records, signed counterexamples and implications on the fixed host are mathematical arguments. They have not received independent review here. No solver, alternate charge, extra lifting premise or sampled runtime decision is used.

## Overlap inside the program

* [Prior CERT](../l3-minimal-faces/masks.md) at `45f4869a5013715a7aecdc9394ceb1c606f47e94` left a known-pair escape. The new result allows simultaneous agreement throughout overlapping scopes and reuses one hidden set of edges across the entire fixed catalogue. Its [dual companion](trees.md) concerns the common reference itself, even with the full homogeneous relation. The [original physical assumptions](../../../../SPRINT.md#one-fixed-comparison), the [activation tree](../../reports/2026-12-29-003129-core.md), the [positive guard and direct map](../l3-product/product.md) and the [reviewed pair](../l3-review-projections/review.md) are retained. The signed pricing uses the [reviewed receiver](../l3-review-residual/review.md) and the earlier [simultaneous face check](../l3-review-faces/review.md) for their respective claims.
* [PRIOR's reference-union comparison](../l3-reference-unions/result.md) at `d96de7c82981321db562d9767e1fd38df967e420` asks for a monotone decision over a short interval for all specified short paths with all additions, with subdivision overhead in the transfer. Equation (9) uses NOTs and identifiable types of unit demand and accepts only a specified positive subfamily with its enlargements. It is not such a supplier. The [new persistent comparison](channels.md) adapts [the named-alternative argument](../l3-reference-unions/blocks.md) to independent **physical** pins. It need not locate the short paths inside the socket instance. The [coupled-projection obstruction](../l3-correlated-projections/interface.md) at `2d82aebc507849fd556525236acdf45353c978b4` concerns summaries of a full affine relation. Here a single trial can be granted every valid correction at every star. Its limitation is the family of allowed joint reference assignments.
* [PREFIX's quotient](../l3-coupled-marginals/quotient.md) at `a217144a5224359b86a7fb4fa0b8ae38ec45f811` and [moving sites](../l3-coupled-marginals/moving.md) at `3d83b1bf44fffae6a0574ee61e6fc02b9f5e9875` use certified releases on owner cut data with controlled residual dimension and bag costs. The moving defect and free edges here are in the physical core. A large system tuned to the word can test a different projection. The [row-law construction](../l3-row-mass/evidence.md), [one-sided law](../l3-reused-piece/survival.md) and [returned-assignment example](../l3-row-mass/alternation.md) at `33066f097db661f355f5d8dda17ef010d197efd4` are relevant respectively to sampling, hard coverage and changes of actual outputs. Here the two independent sets of tasks support opposite signs simultaneously. The count concerns actual changes on the same raw exteriors. It is not a universal short-prefix gain, a claim about a particular minimizing tie or a restriction on redesign of every correct decision.
* [Guest routing](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-direct/routing.md) supplies the expansion and short subdivision argument. The extra point of [the group restriction](support.md) is to place leaf controls at arbitrary prescribed **ports**, while keeping both signs inside the smaller disagreement and allowing all exterior signs. The constants in that application can be very small.

## Primary sources and search coverage

[Atserias, Bulatov and Dalmau, Definition 2 and Theorem 1](https://doi.org/10.1007/978-3-540-73420-8_26) relate local consistency and width. [Dalmau and Opršal, Definition 3.10](https://arxiv.org/pdf/2301.05084#page=8) formulate the consistency reduction. [Lichter and Pago, Theorems 1.1–1.3 and techniques](https://arxiv.org/pdf/2407.09097#page=2) separate particular affine and local relaxations. [De Colnet and Mengel, Theorem 1](https://arxiv.org/pdf/2103.09609#page=2) concern regular resolution length for Tseitin formulas. These comparisons do not supply the full-alphabet lower premise on this host. The additional work here includes the fixed common placement after a family of simultaneous masks, conditional agreement on overlaps, physical prices, and the readout and its limits. For the inversion model see also [Fischer, Theorems 4.1 and 4.3–4.5](https://engineering.yale.edu/application/files/8117/3688/9867/tr1104.pdf#page=16). We retain the actual cost of the positive computations.

[Burton and Pemantle, Theorem 4.2](https://arxiv.org/pdf/math/0404048#page=16) give the determinant method for tree probabilities. [Kleinberg and Rubinfeld, page 9 of the scan](https://people.csail.mit.edu/ronitt/papers/path.pdf#page=9) use the local lemma for path choices. The particular finite estimate and the use of allowed sets of endpoints are justified in the ticket.

I searched the program records, history and semantic index for conditional lists, Tseitin parity, joint marginal consistency, treewidth, linear masks and transfer impedances. The recorded offline academic search uses S2AG CS v2 dated 10 November 2026, with citing years from 2020 and abstracts from 2018, arXiv metadata through 25 December and Crossref associations from July. Two-way citation queries on `2407.09097` returned 5 citing and 30 referenced records in S2AG, with additional Crossref matches. The ICALP identifier `10.4230/LIPIcs.ICALP.2025.166` did not resolve there. The query on `2103.09609` returned 9 and 30, its journal identifier `10.1613/jair.1.13521` unresolved. The Atserias et al. DOI returned 11 and 0. On `2301.05084` and `10.1145/3661814.3662068` there were 29 and 54, plus 5 and 2 Crossref. On `10.1109/SFCS.1996.548467` there were 17 and 0. The tree paper was found as `math/0404048` but neither that record nor `10.1214/aop/1176989121` yielded a resolved S2AG citation graph. The local corpus and historical and DOI vectors can lag the checkout. Older references, unresolved editions and recent citations remain material coverage gaps. No priority claim.
