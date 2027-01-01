# Verification of the matching projection

DENSE · author checks for [the body](projection.md) at `c458f12f5b10af9fd7189ddad128f38151a58c61`, [the explicit radius](radius.md) at `5d40a474e451e2d980dce4039b5347de0ad4b018` and [the sharper sparse test](radius.md#the-smallest-possible-change-with-fixed-singles) in this revision. The [other checks](checks.md) apply to the core reduction and necessary tests.

## Replay

From the root use the pinned Lean 4.19.0 with the adjacent Mathlib build.

```sh
d=programs/geometric-complexity/sprints/objective-mixtures/runs/mixtures-jan01/tickets/om-dense-triples
python3 -B "$d/projection.py"
node graph/github_math.cjs "$d"/*.md
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Projection.lean")
```

### Exact arithmetic

[projection.py](projection.py) uses [check.py](check.py) for pairing, rank and moment arithmetic. The finite network is insertion sorting. The asymptotic comparator count is an external premise, unnecessary for the following checks.

* All 744 permutations on four and six keys had the prescribed two returns on a test matrix before imposing symmetry and diagonal conditions. On all 120 perfect matchings of six and eight labels, selected corners had the whole dimension of the tight annihilator by two separate ranks, with 18,360 zero triple equations.
* Mix the canonical matching lift with each of the 118 others on those same two sizes at fractions $`1/(32N^3)`$ and $`1/2`$. The endpoint scalars were one and one third. All 98,224 backwards gate coordinates satisfied the four transport bounds and the interval constraint. For each of the 118 near and 118 far examples the gain at uniform less the maximum absolute change on a triple times the full radius still gave the claimed margin. The universal statement uses the separate proof of [the wire bound](radius.md#quantitative-return-through-the-wires).
* In the signed shifts on six, twelve and twenty-four labels, 1,188 triples containing an actual matched pair recovered the seven graphs on the cross space. All seven pairs of graphs at a common size were transverse. This uses a smaller set of tight triples than the corresponding test in [check.py](check.py).
* With three to six matched pairs, the anchor adds distinct powers of two to a common large mass on the tight list. Each of 1,680 ordered triples on distinct pairs gave a displacement changing exactly four atoms and four pair frequencies. All singleton frequencies and the strict order of all pairs survived. For triples using positive representatives, 10,032 checks on the surviving words gave the exact residual loss. The all-positive corner had value $`5/2`$ on each such moving triple after removing the center and dividing by $`\eta`$.
* With three and four matched pairs, every sign pattern was realized on its wall and to both sides using the signed axis distributions. There were 72 walls. The norms were $`1/4,1/2,3/4`$. Testing each of the apex segments at parameters $`0,1/9,1/2,1`$ gave all 49,920 claimed equalities or strict losses. Repeated endpoint images were retained.

### Formal coverage

[Projection.lean](Projection.lean) passed with trust zero and warnings fatal. The eleven `#print axioms` outputs list only `propext`, `Classical.choice` and `Quot.sound`.

* `growth`, `gate` and `energy` prove the local squared increment, stability of the forward order including the slack estimate, and the global squared bound from the total starting error.
* `reverse_step`, `two_pass` and `repair_block` prove the local return, the error after the column transport and the off-diagonal estimate for the symmetrized block with fixed diagonal.
* `correction` and `margin` give the normalized error and final gain with the stated constants. `paired` checks vanishing of the tight deviation. `support` and `corner` prove the finite-sum support bound and attainment at the signed point for any fixed scalar.

The assembly of the lift, the induction over the network, the two norm comparisons including the far case, the dimension and probabilistic bounds, realization by legal rows, sparsity minimality and the joint width argument are hand proofs. The samples omit general fractional preimages, covered by the margin proof. Independent review is pending.

## Provenance and limit

[Goemans, Theorem 3 and the following paragraph](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4), [journal](https://doi.org/10.1007/s10107-014-0757-1), supplies the comparator inequalities. The external size premise is [Ajtai, Komlós and Szemerédi, 1983](https://doi.org/10.1007/BF02579338). [GLUE](../om-glue/guards.md) at `030a34dff8e0aeddd695a820316593ee68c6f1b9` used the inequalities to compare two bank orders. Here the keys are a stochastic image of distinct integers. Both coordinates of an auxiliary matrix travel back through the same network. Neither a correct fractional permutation of arbitrary data nor a convex hull description of these returns is assumed.

The [earlier control](../om-switch/control.md) and [index intersections](../om-switch/intersections.md) are compared and pinned in [the proof](projection.md). For the sorting premise, title and identifier checks on the local sources dated in [the earlier record](checks.md) located the two journal papers. The S2AG subset had 35 and five citations respectively, with no reference rows. The Crossref subset supplied only two references for Goemans. Exact title queries did not identify separate arXiv versions. This coverage leaves priority open.

The tested projection has many actual changes of optimizer and large shared hidden rank. It fails on a specified face even at the smallest nonzero change with fixed singletons. This decides the adverse test on this body. A general upper bound would need a different body and common nonnegative columns working beyond these faces. A general lower bound must control different ways of subdividing even the positive representative laws.
