# What survives the removal of the singleton Fourier level?

**FOURIER · author handback · [signed](../../../../../../OBLIGATIONS.md).** The two balanced sign lower bounds reduce to a class in which every sufficiently sparse combination has arbitrarily small singleton projection. In the same class one can lose exactly one surviving dimension per changed column while preserving every activation, every singleton coefficient and each column's conditional second moments. This isolates the rank problem left by the projection approach. **The unrestricted bounds and the full-grid decision remain open.**

## Claim and decision

Take the [sprint model](../../../../SPRINT.md) over the reals. The dictionary is fixed before data and request. Only the request and the design determine the common index set and the linear decoder. There is no error or additional data access. Charge each selected index once across all outputs. All auxiliary choices below can be fixed at design time. The sign test uses uniform words to measure cost and requires exact recovery at every word. The full-grid cost is worst case.

After deleting dependent columns, the dimension in question is $`\Delta=\dim\ker((I-P_1)A)`$, where $`P_1`$ keeps precisely the singletons. In particular the constant remains in the simultaneous constraints. Use $`d=u^2`$, $`L\le u^3`$ and mean vector activity $s$.

* [Reduction (13)–(16)](normal.md). Fix either $`F(u)=u^2/\log_2 u`$ or $`F(u)=u^{3/2}`$. The uniform lower bound $`s=\Omega(F(u))`$ at $`\Delta=d`$ is equivalent to the same bound for independent odd columns of activity at most any fixed $`0\lt\delta\lt1/2`$ satisfying (13). In those lists $`\|P_1 f\|^2\le 2p_f\|f\|^2`$ for every allowed combination $f$. The factor two can be replaced by any prescribed positive $`\epsilon(u)`$ whenever its vector support probability $`p_f`$ is at most $`1/2-u^{-b}`$. The allowance includes all dense component mixing at up to $`\lceil u^a\rceil`$ sign translations per component, for any fixed $`a,b\gt0`$. The construction takes side $n$ to $`u=\Theta(n)`$ and mean $`s_0`$ to at most $`O(s_0+n\log n)`$. The analogous worst sign cost holds separately.
* [Perturbations (17)–(19)](jump.md) and [pivot formula (20)](pivot.md). In the reduction there are $d$ designated columns with arbitrarily close replacements. For **every subset** of $r$ of them, changing just those columns gives $`\Delta=d-r`$ at the same individual supports, singleton matrix and moments (18). The other columns stay fixed. This attains the largest possible loss for $r$ changes. Rotating all columns even eliminates all nonzero scalar linear functions under the allowed translated mixing. Only the central list is required to answer the full sign problem. The other lists test inference about rank.
* [First loss and sharp price (1)–(3)](proof.md). Summing singleton projections upper bounds survival with a lower frame bound on the surviving space. With unit lower bound on the whole space, the minimum of $`\sum_f p_f\|f\|^2`$ can be exactly $`d/2`$ at mean activity $`O(d/\log u)`$. This rules out a uniform price $`O(s)`$ even with arbitrary basis choice in that span and polynomially many translations. The price here has no logarithmic weight. The two-column test also shows why retaining only nonzero singular values or ignoring the constant is insufficient. Point indicators test the opposite error of equating singleton rank to survival.
* [Two shortest sign policies (4)–(6)](shortest.md) and [unique shortest policy (7)–(12)](forced.md). Even unique minimum lists on one dictionary can force quadratic price for a unit lower bound on a specified $`(1/2-o(1))d`$-dimensional singleton subspace. Allowing ten readings per block and output instead of four suffices for a cheap family in the example. [One anchored bit subgrid](grid.md) retains these unique minima inside a full-grid store at the checked rate. [Complementary subtraction](proof.md#consequences-at-the-assigned-sizes) separately realizes (2) for a chosen grid policy. Neither example constrains every redesign of the store.

**First missing estimate.** For a fixed positive fraction of the surviving singleton space in the balanced full case, one needs a family with unit lower frame bound at price $`O(s\log u)`$ for matching or $`O(s\sqrt u)`$ for the milestone. By (16) either uniform assertion with the corresponding price is exactly as strong as its sign target. The universal pair frame costs $`d/2`$. Using it alone gives no estimate in terms of $s$. The [grid implication](../../../../TRANSFER.md) would then use $`s\le2T(u)`$. There is no faster design here. A distinct next test would allow a constant increase in the common list length and a new exact decoder **before** seeking a cheap frame. Fixed-span optimization alone fails the examples.

## Prior work and coverage

The starting revision was `bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699`. The [earlier metric test](../../../../../simultaneous-linear-queries/runs/queries-dec31/tickets/slq-metric/covariance.md) at that revision also permits overlapping directions. Its [forced example](../../../../../simultaneous-linear-queries/runs/queries-dec31/tickets/slq-metric/forced.md) obstructs a logarithmically weighted price on much of a covariance image on a positive-density grid event, already in one special output. Here the subspace is inside the actual singleton target across all outputs and the price is unweighted. The unique-list transfer concerns an anchored subgrid. The [checked address construction](../../../../../simultaneous-linear-queries/runs/queries-dec31/tickets/slq-check-address/review.md) at `abd149c26812e2b05651285c69e6307c2260ebcd` supplies the grid rate. [Shared auxiliary directions](../../../../../simultaneous-linear-queries/runs/queries-dec31/tickets/slq-tensor/reuse.md) at `fe87c3306cf7cbe00b7e80dad2bae95fafe8bbf7` motivate the masking step. None of these examples is an input to the sign equivalence.

[Prior comparisons](proof.md#attribution) give the primary locators for sparse frames and independence of translated functions. For the slice argument compare [Chang and Fang, v3, Theorem 1.2](https://arxiv.org/pdf/2510.13705v3#page=2) on exact support of a low-degree function. Here a degree-two polynomial only approximates the function on the zero set. The needed coefficient estimates are proved by differences. These are comparisons, with no external lemma needed for the new arguments.

The published program and history searches used singleton Fourier, decoder covariance, support price and frame terminology. Semantic and academic searches included sparse tight frames, full spark Gabor systems and degree versus cube support. The local S2AG computer science snapshot was dated 10 November 2026, arXiv metadata ran through 29 December 2026 and Crossref links through July 2026. Both citation directions were checked under preprint and published identifiers where available. Coverage was thin. For Casazza and coauthors there were three incoming S2 records and no outgoing references locally. For Malikiosis no S2 identifier was found and two incoming Crossref links were mined. For Chang and Fang there were 27 references and no incoming S2 record, with no separate edition identified. **Priority remains open.** This is an author proof with no independent verdict.

## Reproduction and limits

From the repository root, with the checkout's pinned Lean 4.19.0 and existing mathlib build, run

```sh
set -e
ticket=programs/geometric-complexity/sprints/simultaneous-query-lower-bounds/runs/query-lower-dec31/tickets/ql-fourier
for name in checks normal_check grid_check jump_check rotation_check
do
    python3 -B "$ticket/$name.py"
done
git show abd149c26812e2b05651285c69e6307c2260ebcd:programs/geometric-complexity/sprints/simultaneous-linear-queries/runs/queries-dec31/tickets/slq-check-address/stress.py | python3 -B -
node graph/github_math.cjs "$ticket"/*.md
(
    cd lean
    export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
    for name in Support Slices Local Rotation Drop
    do
        "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$ticket/$name.lean"
    done
)
```

* [Exact controls](checks.py) include three perturbation scales, six point-list tests with basis changes, 16,384 sign words for the grid difference, 15 selected tag tests with controls, two policies at block sizes three through seven, 16,384 incident-edge comparisons, 8,192 words for the lifted integer identity and 81 swap slices. These tests do not enumerate all candidate four-label sets.
* [Local checks](normal_check.py) give ten kernel ranks and 832 split columns with maximum observed support $`19/64`$, verifying all 4,096 representatives at scales $`10^4`$ and $`10^{40}`$. [Pencil checks](jump_check.py) give survival eight versus zero before and after a dense basis change, with the activation count recomputed. [Vector checks](rotation_check.py) give survival 22 versus zero, all 1,024 pairs of moments (18) equal at parameters $`0,\pm10^{-40}`$ and all 23 nested pivot losses. These finite tags test the unshifted identities. Generic independence on all large subsets and the uniform estimates over all combinations are hand proofs.
* [Grid checks](grid_check.py) cover 8,104 mixed subsets and 81 matrix entries in a toy store at $`u=3`$. The pinned address stress replay covered 256 requests on a $`4\times60`$ instance with both faulty digit rules failing as expected. This replays the earlier control without independently establishing its asymptotic theorem.
* [Support.lean](Support.lean) proves affine interpolation and the sharp support step given the pair and row hypotheses. [Slices.lean](Slices.lean) checks avoidance and the coefficient bound given the quadratic edge formula. [Local.lean](Local.lean) checks the finite difference recurrence after interpolation and the majority edge estimate. [Rotation.lean](Rotation.lean) proves vanishing given translated row independence, small supports and the discrepancy kernel representation. [Drop.lean](Drop.lean) checks the rank loss and equality under the detection and pivot hypotheses. All twelve printed axiom lists contain only `propext`, `Classical.choice` and `Quot.sound`. The constructions, the required hypotheses, compactness, asymptotics, uniqueness and grid transfer remain hand arguments.
