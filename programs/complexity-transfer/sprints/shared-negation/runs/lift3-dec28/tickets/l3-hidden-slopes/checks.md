# Detector and placement checks

Run from the checkout root using Python 3, the sibling Mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`, and the project toolchain (Lean 4.19.0).

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-hidden-slopes
python3 -B "$d/detector.py"
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Detector.lean")
node graph/github_math.cjs "$d/"*.md
node --test graph/test_markdown_math.cjs
```

## Core and guest

[Detector.lean](Detector.lean) checks the three-coordinate argument given a closed span and the two additivity implications, preservation of the protected region at every round, and acceptance given the conditional span implication. `shortSpan` prints `propext`. The other two print `propext`, `Classical.choice` and `Quot.sound`. The finite stabilization argument, incidence cancellation, graph construction, guest nets and gate estimates are hand deductions.

[detector.py](detector.py) enumerates all 256 local three-bit lists, 16 direction spaces and 52 hulls including the empty one. On the complete graph of order four the detector was compared with direct edge assignment enumeration for all 212,992 choices of an affine list at the first site and linear spaces at the other three. The direct test found 137,216 successes. All passed. On the 69,740 cases where the single missing zero lies inside the protected region the tests agreed. There were 27,244 rejections. A separate cubic graph has a triangle with three contacts, three possible lengths each, and spare edges. On all 729 combinations of lengths and ternary states the guard held and the detector rejected. Keeping just the enabled demand unit made the guard fail every time. This confirms the deletion limitation. Neither finite graph purports to be the ordered host.

### Nearby results and source scope

* [An earlier binary support argument](https://github.com/amcnamara/research-complexity/blob/956d99050bf7caac34831782a8f2c2a006a9749d/branches/characteristic-two-matching-signatures-of-planar-sat-witnesses.md#binary-affine-supports) already uses generation by singles and pairs and the component parity calculation. [Earlier simultaneous cancellations](https://github.com/amcnamara/research-complexity/blob/749c8a5c227ce9135a852936d41ecb4b79d17c00/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-minimal-faces/components.md#many-unknown-correlated-releases) use such generators at interfaces of auxiliary components of treewidth at most two. The [three-bit detector](detector.md) works on a core of arbitrary width, using one upward guard. The [earlier high-density test](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-edits/tests.md#a-bob-row-after-up-to-three-deletions) requires every local list to have at least five points when it runs its parity calculation. A contact with an extra pin and arbitrary unused zero sites violate that threshold.
* The [guest computation](guest.md) combines the cited Lift2 ball and net bounds with the reviewed physical implementation in Lift3. I checked the primary preprint [Kardeş, v1, Lemma 5.1, page 10](https://arxiv.org/pdf/2612.00464v1#page=10) for clipping a monotone function on an interval. The shared restrictions, shifted counts and merged readout are inherited work. The use here concerns the two guest answers coupled to a hidden extensive obstruction. The size calculation does not charge paths in an unfolded circuit.
* Searched the program and cumulative history semantic indexes for hidden identifications, unary and pair generators and parity components. The local history index reported staleness. The academic index uses the CS S2AG snapshot of 10 November 2026 with citations from 2020, abstracts from 2018, Crossref to arXiv July 2026 and arXiv changes through 25 December 2026 plus selected updates. The Kardeş preprint had no resolved S2AG record or separate journal identifier in the lookup. Coverage is partial. The proofs here do not establish priority or an independent verdict.

## Additional checks for the combined decision

In the same shell, with the same Mathlib and project toolchain, run

```sh
python3 -B "$d/banks.py"
python3 -B "$d/deficit.py"
python3 -B "$d/dual.py"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Selector.lean")
```

[Selector.lean](Selector.lean) checks the positive decoding of two rank cuts at a fixed sum and the omission calculation above the default. Both print `propext`, `Classical.choice` and `Quot.sound`. The fixed-XOR obstruction to Cartesian mixing prints no axioms. Exact nonreachability via the local recurrence on a closed set of good starts prints `propext`. The closure and identification of the actual neighbors in this recurrence are hand arguments. The formal checks do not certify the circuit construction, graph packing, probabilistic lower bounds or prices.

* [banks.py](banks.py) enumerates the 877 partitions of seven successive crossing edges and all 128 choices of offsets. At each of the 785,792 steps it tests compatibility of both activations including the next slope forced to zero. The bound on nondifficult steps holds for every class threshold from zero through seven. A separate shared-hub adaptive test on six ternary coordinates verifies the conditional distribution of hits after stopping at the sample boundary for all 540 fixed choices of sample and exterior state. The asymptotic argument uses a smaller sampling fraction.
* [deficit.py](deficit.py) compares both endpoints of 9,500 single-port changes on complete graphs of orders four and five and a triangle with doubled edges. It checks the increasing flags and representative count and compares the simultaneous quotient decision to direct summation of local affine choices. It also checks all 512 local permission lists at a two-edge socket with three labels per edge, comparing the deleted-coordinate encoding with odd sums. On 3,000 sampled triangles the decision agreed with the full marginal calculation. The combined comparisons include 21,859 nonempty words, 95 starts in components requiring the extra nonreachability test, and two words with both such starts and remaining representatives. These are finite incidence tests only. The actual statement uses the original fixed alphabet.
* [dual.py](dual.py) compares the signed correction to both direct summation and the first quotient calculation on 7,601 nonempty words. These include all pairs of the 51 nonempty affine spaces on three parallel edges and 5,000 sampled instances on complete graphs. The odd closed walk test succeeded 4,215 times. With no odd walk the residual correction gave 153 more witnesses. Omitting path signs changes 1,435 answers in this latter calculation, so a quotient retaining only connectivity would fail. All the finite experiments are deterministic or use the fixed seed in [deficit.py](deficit.py).

### Related calculations

The [previous supported-sign windows](https://github.com/amcnamara/research-complexity/blob/b4e0ce4afa1d01d652482dae1726d4637447ffbb/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-supported-signs/packing.md) fix the repeated slope locations before testing a cover. Here lengths vary inside the physical word. The [adaptive sampling argument](banks.md#even-adaptive-local-probes-cannot-find-a-cover) bounds probes per predictor, allowing even a common hub read by all of them. The read-family tail bound of [Gavinsky, Lovett, Saks and Srinivasan, Theorem 1.1](https://www.cs.toronto.edu/tss/files/papers/1205.1478.pdf#page=2) bounds the number of functions reading a given variable. That bound is absent here. The argument uses elementary conditioning and a direct exponential moment. Lookup under `arXiv:1205.1478` and the [journal DOI](https://doi.org/10.1002/rsa.20532) in the snapshots above found 39 S2AG citing works and two Crossref citations with no resolved references in the local lookup. Edition and citation coverage are incomplete.

The [logical reduction](whole.md) uses the existing total permission function. The [independent-bin calculation](https://github.com/amcnamara/research-complexity/blob/a975697560133ca097e5d33f171177ca603be2b6/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-independent-bins/dimensions.md) already uses the affine encoding. The new counts discard the first constraint or the first dimension everywhere and pay for unresolved components together with the exceptional sites. The [remaining product](residue.md) adapts the earlier full-installation tests and transcript comparison, with an exterior chosen to force all clipping defaults. The comparison on that product is conditional on the cited hand deduction within the original three-premise framework. No new independent review or priority finding is claimed.
