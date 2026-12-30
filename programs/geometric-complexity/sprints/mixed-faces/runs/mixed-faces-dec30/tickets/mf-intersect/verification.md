# Verification and source comparisons for the sampling bound

**Author checks for [the argument](sampling.md)** at `cdd3c3f6353e5db272c9edadddfe1bf158bccc1b`. These checks give no verdict on independent replication or priority.

## Replay from the repository root

```sh
d=programs/geometric-complexity/sprints/mixed-faces/runs/mixed-faces-dec30/tickets/mf-intersect
python3 -B "$d/replay.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Sample.lean")
node graph/github_math.cjs "$d/sampling.md" "$d/verification.md"
```

[Sample.lean](Sample.lean) proves `FiberSample.weightedSampling` with Lean 4.19.0. A uniform draw from a nonempty finite set requires a subset of the positive-frequency slots. Suppose each sample $R$ covers at most a fraction $`\exp(-b)(1+v)^{|R|}`$ of the draws for $`v\gt0`$. Then $`b\le 2\sum_i\sqrt{v c_i}`$, where $`c_i`$ are the slot frequencies. Here the local parameter $b$ is a real **exponent**, distinct from the lift size. For (4) use $`b=k(\ln 2)(m/2-1-r/(2m))`$ and $`v=\lambda`$. This checks the weighted selection, the powerset sums for coverage and exponential moment, the finite Jensen step and the scalar estimates. `#print axioms` reports `[propext, Classical.choice, Quot.sound]`. The LP, affine dimension, geometric probability, application to the labels and asymptotic conclusions remain hand arguments.

[replay.py](replay.py) uses integers and rational arithmetic. It checks the following finite examples.

* All 16 atoms in the first test give four affinely independent winners. Of 84 mixtures in sixths, 56 use the altered atom with positive weight. Precisely those violate the mixed equation after the change.
* With two bits per bank, all 512 subsets of nonzero outer products generate spaces checked against (3). With three or four bits, all 66,048 coordinate spaces satisfy the bound, including 26,379 with a tangent bound strictly below one.
* For all 64 tests with two labels and two bits per bank, form coordinate indicators for the nonzero signed products in (2). Merge occurrences of the same signed coordinate across labels within that test. There are 128 such shared occurrences. Across 16,384 joint draws, the union frequencies agree with the independent-label formula. All 5,824 possible samples over these tests satisfy the two averaging identities at rational probabilities and moment parameter two. At this small size the tangent bound alone is vacuous. Merging per test exercises the common vectors within the sampling step only. It gives no cross-test formulation.

## Scope of literature checks

Searched 30 December 2026. The local programs query `winning fibers slots` reached the [two-bank argument](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-181502-two-banks.md) at `8e7b3be30e7f21f022d82383f89a891b633d44c5`. The all-source semantic query `sparse dictionary outer products` mostly retrieved signal recovery. The academic index queries `vector matrix vector rigidity`, `extension complexity polyhedral pairs` and `Pelleriti Pokutta` led to closer comparisons. Snapshots reported S2AG CS v2 of 10 November 2026, arXiv bulk 316 with the local metadata window through 29 December, and Crossref to arXiv through July. Checked local `scholar cite` in both directions for arXiv 1910.11921, 1204.0957 and 2612.14834 and the first two publication DOIs below, screening sample results only. No local identifier match for the ITCS DOI, no S2AG corpus match for the tree preprint and incomplete references. No full version reconciliation or priority search.

* [Natarajan Ramamoorthy and Rashtchian, ITCS 2020](https://doi.org/10.4230/LIPIcs.ITCS.2020.35), [arXiv v1](https://arxiv.org/pdf/1910.11921v1), Theorems 2–3 and Lemma 14. Both the rank-one query set and sampling idea have precedents. Their systematic binary model allows raw entries plus redundancy. In the present result each slot may carry an arbitrary real direction and its use requires membership in **both** projected fiber sets. The charge is to those sets and then to lost inequalities, so (1) gives no comparable unrestricted linear data structure lower bound.
* [Braun, Fiorini, Pokutta and Steurer](https://doi.org/10.1287/moor.2014.0694), [arXiv v3](https://arxiv.org/pdf/1204.0957v3#page=7), Theorem 1. The nested polyhedra theorem provides the factorization perspective. Here the perturbations depend on the actual outer body. We derive the needed common support directly from duality.
* [Pelleriti and Pokutta, Hexagon v1](https://hexagonmath.org/pdf/2612.04008v1#page=3), Theorems 4–6, compared with [arXiv](https://arxiv.org/abs/2612.14834). A near-cubic spanning-tree bound in the Hexagon edition prices specific numerical tree slacks. Our signed readings use the joint zeros of perturbed rows and no lower bound on their positive entries. We do not transfer the tree conclusion or assume matching theorem numbers between editions.
