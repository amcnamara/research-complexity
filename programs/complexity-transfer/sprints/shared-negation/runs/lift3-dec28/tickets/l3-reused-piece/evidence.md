# Reusing the same piece after a positive move

**Decision for the circuit obligation · candidate.** On the reviewed seven-rank implementation it is possible to keep an exponentially hard comparison and take one strict step for every 63 distinct disabled ports. Each round conditions on choices of actual surviving rows inside the piece. Directly repairing the original opposing labels has a different cost. The estimates below concern one descending sequence of promised physical positives with one order of the actual NOT inputs. They do not require independent copies.

Use [SPRINT](../../../../SPRINT.md) and [CONTROL](../../../../CONTROL.md) at `c060812c806717c8acbca153a2de1d39121b3dfc`. Retain the fixed ordered split family, charge on the first core vertex, both full closures, zero error, and physical gate cap $`P^8`$. Write $`\ell=\log_2 P`$, $`K=2^k`$, $T$ for installed owners and $F$ for distinct ports disabled. All starting hardness and positive reuse conclusions retain the induced packing, fixed-alphabet Index lifting and rational Tseitin degree premises. The rank obstructions only need the given implementation and the stated hardness thresholds.

| Requirement | Result |
|---|---|
| Keep the original low rows beneath one of the original common repairs | [Impossible](survival.md#the-first-failed-move) at `76ad33747adeacf1fd7170bf5d693929a1aee94f`. The repair port becomes compulsory, and all those rows lack it. |
| Reuse the original owners and retain a hard subproblem, allowing other witnesses for the drops | [Linear reuse](seven.md) at `f640bc911e3305572f60f15bf102d2e7a530ec8b`. On the reviewed circuit, $`\Omega(T)`$ unit drops, $F=63m$ for $m$ steps, $`W=\alpha=1`$. The terminal hard pair is below every top. Any previous conflict clipped to a later top can still pay for the next drop. |
| Cross an expensive pair of labels at each step, even choosing the restrictions adaptively | [The band limit](bands.md) is $`O(F/\ell)`$ at `f3e6fca3d0fe778960b04fd5000635d19d7991d1` on the same circuit, up to constants. The positive-side bound is unconditional for every top. The negative-side version alone uses a dependency condition. |
| Pick a best direct repair from a common negative label requiring exponential cost on $O(T)$ variable ports | [Rank loss](repairs.md) at `bc3b1b55890704c828f41e25b7e43925685cd49f` is $`\Omega(T)`$, allowing $o(T)$ repair ports and arbitrary new classes. At polynomial price see the support-dependent bound (6). |
| Any correct implementation | [The survival condition](survival.md#from-conditional-mass-to-one-sequence) suffices. A drop retaining a $`2^{-b}`$ fraction of conditional row mass at each reached top gives $`\lfloor a/(2b)\rfloor`$ drops with $`a=\Theta(T)`$. A small $K$ forces a reachable obstruction. |

The general implication missing is a bound on the **retained fraction** for arbitrary producers. At $`T=\Theta(P)`$ taking $`b=o(\ell)`$ would improve the old count. A counterexample to a universal constant-loss test would need to account for the choice of hard class and law. In particular $`K=\Theta(P)`$ on the rank control. No new unconditional bound on optimum NOT count follows.

## Related work and priority

* [The stable classes](../l3-selected-runs/ties.md) at `a54615ddcad9b046c791bd4360e601ddef82b4e4` and [one-sided laws](../l3-selected-runs/filters.md) at `f2449d46778af62890a731e346e8b93980333b17` provide the starting comparison. The latter uses conjunction on the negative side. Here one positive law controls all subsequent clamped comparisons. [The earlier fast walk](../l3-selected-runs/rank.md) at `d551c87926de79b7ca25c774ff29217f1905976a` assigns fresh probes and reserve factors. Here the changes hit the actual support of surviving rows, with no fresh reserve.
* [PRODUCT](../l3-product/product.md) at `86682b0a0c758623998ecc4f32f4378a58c4789a` and [PREFIX](../l3-prefix/prefix.md) at `77502b1a38b160fc759a7eb50fb447cf271af927` use the affine hitting estimate for minimizing positives. The positive half of (4) is its application to the whole traversed interval with telescoping across adaptive tops. The negative half uses tests on components of changed groups. Compare [Lift2's connected local tests](../../../../../beyond-monotone/runs/lift2-dec27/tickets/l2-escape/alice.md) at the brief's pin. [GUARD](../l3-guard/bands.md) at `63a2cf5948f84dd0ea86a9c6bf23b2703041d148` extracts hard reversed labels. Only the [underlying window selector](../l3-review-windows/review.md) at `1f42985a23d9f3b842688c7f2759ab1c7040c197` carries the earlier independent verdict used for the seven-rank implementation. These new deductions await review.
* The greedy covering principle is classical. See [Naszódi and Polyanskii v2, introduction, p. 1](https://arxiv.org/pdf/1608.01292v2#page=1) on the Johnson, Lovász and Stein estimate. [Bishnoi, D'haeseleer, Gijswijt and Potukuchi v3, proof of Theorem 1.1, p. 11](https://arxiv.org/pdf/2301.09457v3#page=11) give the random binary affine blocking argument. The [earlier source comparison](../l3-selected-runs/evidence.md) at `64768756b204782a993d9e7b92bcf544a15ac5fa` records ordered-word antecedents including Xie's Lemma 17 after Cruz. A threshold on transcripts or an average on unrelated inputs would give no such path by itself.
* I searched the program and cumulative indexes including semantic matches for residual restrictions, hard copies, overlap, monotone covering and descending positive chains. I checked the primary texts and both citation directions for `1608.01292` and `10.1016/j.ejc.2017.08.001`, and `2301.09457` and `10.1112/jlms.12938`. The academic snapshot reports S2AG CS v2 on 10 November 2026 with citing years from 2020, Crossref links through July and arXiv metadata through 25 December. Local and DOI vectors reported staleness. S2AG had no citation edges for the multi-cover record and 32 citing and 39 reference entries for the affine preprint. The editions were identified by metadata. I used the linked preprint texts. Priority remains open.

## Verification and adverse cases

Reproduce from the root with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
s=programs/complexity-transfer/sprints/shared-negation
b=$s/runs/lift3-dec28/tickets
t=$b/l3-reused-piece
python3 -B "$s/control.py"
python3 -B "$b/l3-selected-runs/check.py"
python3 -B "$t/check.py"
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && for file in Survival Seven Bands; do "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/$file.lean" || exit 1; done)
node graph/github_math.cjs "$t"/*.md
node --test graph/test_markdown_math.cjs
```

[The replay](check.py) at `e9ac0cbf249f53618352aeaf5d43d885d2cbc068` checks seven sequential moves on 128 active vertices of the square of a 130-cycle with singleton groups. The labels go from 74 to 67. All 28 historical conflict checks pass. It conditions 67 binary choices, checks every remaining local completion, four original columns, eight original common repairs and 441 distinct deletions. A fixed low row has label 1 and the last checked column after final clipping has label 48. This is a control of the physical witnesses and selector. The distribution on this toy has no hardness guarantee.

The hyperplane check gives maximum intersection after repair of five in 3,600 trials. On four cyclic groups, 183,885 feasible tests pass and 24,024 low-loss infeasible tests fail as required, with 160,731 cases outside the loss cutoff. In the separate 12-cycle square example the top imposes equalities along a path of length five. Two opposite endpoint pins lose two dimensions and form a legal negative. All 36 tests on singleton groups and physically adjacent pairs pass, since either the all-zero or all-one path fits each such set separately. The two nonadjacent ends cannot be extended together. Thus the physical adjacency graph alone can violate the dependency premise. This example leaves the unrestricted subset test (6) intact.

[Survival.lean](Survival.lean) checks clipping, original repair loss and path existence given conditional counts. [Seven.lean](Seven.lean) checks the fiber count, majority choice, fresh edge supply from the incidence bound, step phase and conditional losses. [Bands.lean](Bands.lean) checks component gluing for independent edge domains given the component assignment, change counting, the band and direct-repair inequalities and cumulative charge. The printed axiom sets use at most `propext`, `Quot.sound` and `Classical.choice`. The distribution construction, hardness inputs, graph interpretation, physical circuits, enumerated test prices and asymptotics remain hand arguments.

**Next decision.** Test whether one can force a step losing few bits of mass for a general producer by choosing the initial hard row law after reading the circuit. A proof requiring each such step to carry an expensive traversed label pair would meet (4) on the seven-rank implementation. Conditioning on a growing saving would need its own argument.
