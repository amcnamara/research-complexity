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
