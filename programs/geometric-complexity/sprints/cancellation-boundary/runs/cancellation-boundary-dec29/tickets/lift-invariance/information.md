# What a representation would have to report

The [two-path example](coupling.md#a-difference-invisible-to-subgroup-sizes) gives a distinction between separate comparisons and a single comparison. This yields an exact information cost in a restricted reporting model.

## All subgroup and quotient maps agree if one forgets the pairing

Fix two settings $u,v$, both congruent to one modulo $11$. In each transposition copy use the identification of the active triple in [the construction](geometry.md). Put $`s=v/u`$. Fix the first path's ordinary coordinates and multiply the second path's ordinary coordinates **and all three terminal coordinates** by $s$. This invertible group map carries the first path's columns exactly to their new versions and the second path's columns to $s$ times their new versions. Apply the identity outside the block. The map acts as the identity after reduction modulo $11$.

It follows that a **single** group isomorphism carries the cyclic subgroup of every individual lift to its counterpart. For every subset it identifies the generated subgroup and the quotient by it, and commutes with all inclusions and quotient maps. It even preserves the lattice obtained by taking sums and intersections of these subgroups. This includes the module data of the represented matroid over a ring, in the sense of [Fink and Moci, v6, `2 and Definition 2.11](https://arxiv.org/pdf/1209.6571v6#page=8). Column rescaling by units is precisely a freedom those quotient data allow.

**No such single isometry exists** at full activity for $`u\ne v`$. A generator of each cyclic subgroup has self-pairing a fixed unit divided by $121$. A paired isomorphism of the named cyclic subgroups must therefore take each generator to a multiple $a$ with $`a^2=1`$ in $`\mathbb Z/121`$. Only $`a=\pm1`$ work since $11$ cannot divide both $`a-1`$ and $`a+1`$. The signed test in the two-path proof precludes this even allowing either transposition copy independently. Conversely one **proper** labeled sublist at a time does admit an isometry. For these sublists the span on each copy is a primitive free summand. Indeed the path equations have only the full-support kernel line even modulo $11$, so an appropriate minor on the retained columns is a unit. Existence of extensions is also explained by [Schulze-Pillot, v2, Theorem 1.44](https://arxiv.org/pdf/2008.12847v2#page=22) applied to these regularly embedded submodules. The explicit maps here account for their cost.

There is no conflict between the two comparisons. The isomorphism preserving all the subgroups rescales a unit norm by $`s^2`$, generally changing the pairing. The isometries for proper sublists need not agree on one global map. The pairing on the named generators themselves, viewed as a matrix of numbers, agrees in full.

## Exact extra reporting cost

Use $B$ disjoint two-path blocks, each with the eleven options. Assume some specified configuration activates every label of every block, as in the [matching and mixed examples](result.md). Choose the settings before objectives. Consider one decoder fixed across the $`11^B`$ replacements. Give it for free the following data.

* The complete labeled observation table on the matched classes, all signed values, all tied sets, and any fixed pair of projected formulations for those same scores.
* On each class the abstract ambient group with pairing, all pairwise linking values of the named lifts, and their aligned reduction modulo $11$.
* The abstract unpaired diagram of cyclic subgroups and quotients up to one common group isomorphism. Separately give every sublist's ambient isometry type for sublists omitting at least one label of each variable block. Controls may always be included.

These data are separate invariants. The decoder does not get coordinates identifying the pairing with the full subgroup diagram, a shared ambient basis for all sublist isometries, the filling choices or the printed mesh. All free data can be identical at all settings by the preceding results. No resource bound on computation is needed.

Require a single fixed-length $b$-bit message, allowed to depend on the replacement, that lets the decoder answer **all** the signed relation tests at the specified configuration. For each block exactly one of eleven tests succeeds. Thus the complete answer determines the settings. Distinct settings require different messages, giving the exact minimum

```math
b=\left\lceil B\log_2 11\right\rceil .
```

The upper bound just encodes the settings in base eleven and prints the index in binary. Straight integer conversion takes polynomial bit time. Even allowing independent random coins and shared randomness independent of the settings, success probability at least $`1-\epsilon`$ for the **whole** answer at every setting implies $`2^b\ge(1-\epsilon)11^B`$. Fix all coins and count successes under a uniform setting, then average. No such conclusion is drawn from success on a single designated query.

This is a cost of **reporting the particular extra relations**. A decoder with access to the printed filling choices can read those choices. A score evaluator or an arbitrary pair of lifts is free to ignore them. Even a generator required to give a faithful representation of one freely chosen presentation could pick a fixed setting. A lower-bound argument must derive a mandatory relation from the lifts or bound the cost uniformly after minimizing over all allowed replacements.
