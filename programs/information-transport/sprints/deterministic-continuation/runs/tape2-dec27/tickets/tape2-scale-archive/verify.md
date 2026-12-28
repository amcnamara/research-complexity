# Evidence and limits of the archive bound

## Prior work and dependency check

* [MOTION's representation](https://github.com/amcnamara/research-complexity/blob/27eae3d5aac2b9a0597616ab5c71ed7123a9448d/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-budget/archive.md#statement) and [transfer](https://github.com/amcnamara/research-complexity/blob/27eae3d5aac2b9a0597616ab5c71ed7123a9448d/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-motion-budget/transfer.md#one-switch-of-width) at `27eae3d5a` give the upper bound. In particular, the true model is never eliminated once exclusions are allowed, literal exceptions include both blocks of a conflict, and the model and partial table are available together. The marker movement bound here ends before the virtual decider is run on its recovered suffix. The [two files in the completed handback](https://github.com/amcnamara/research-complexity/blob/673770eb290987bfbacc62fc8c4970fff38cffc5/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/results/tape2-motion-budget.json) agree byte for byte with the assigned versions.
* [SOURCE's field, catalogue and local portions](https://github.com/amcnamara/research-complexity/blob/00a6203de16fc16c67f955a248179fc6786e8963/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/joint.md#source-and-sizes) supply the coordinate counts and a precedent for cutting at advances. Its [concentration argument](https://github.com/amcnamara/research-complexity/blob/00a6203de16fc16c67f955a248179fc6786e8963/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/joint.md#a-tile-cannot-account-for-too-many-advances-on-typical-inputs) uses many simultaneous changes preserving acceptance. [LAYOUT's prehistory](https://github.com/amcnamara/research-complexity/blob/76babb457651c8f3b1a77246760b320507ec2a05/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pins/transport.md#step-1-the-prehistory-cannot-concentrate-the-designated-advances) has an accepting continuation and its [recovery test](https://github.com/amcnamara/research-complexity/blob/76babb457651c8f3b1a77246760b320507ec2a05/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-pins/transport.md#faithful-local-recovery) preserves a signaled output. A common acceptance argument cannot be assumed for these scattered changes. Here a **single** short substitution stays within the set of genuine negatives on which recovery is required. If the record point depends on the input even when the entire marker trajectory is the same, [the observation count](local.md#even-an-unmarked-designation) still applies.
* [LAYOUT's later comparison](https://github.com/amcnamara/research-complexity/blob/cb1f05a645d0f8c70f54a65a6ac82886f7181211/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-witness/result.md#what-one-head-pays) considers literal observations for a rejection and further movement on ordered homogeneous copies. Our bound ends when one interval suffices to decode. Neither the fixed exterior of that comparison nor any prescribed decoding layout at arrival is assumed here. Its post-recovery charge cannot be added without the same input, ordered representation and time boundaries.
* [Hennie 1965, Theorem 1, pp. 557–558](https://www.eecs.tufts.edu/~aloupis/comp260/lectures/hennie-1965.pdf#page=5) gives the crossing-sequence replacement principle for an off-line tape. [Maass 1985, abstract and introduction](https://igi-web.tugraz.at/PDF/25.pdf#page=1) treats an additional one-way input and simulation lower bounds. Here the exits must also account for the held input letters until arrival. [Cheraghchi, Hirahara, Myrisiotis and Yoshida 2021, Theorem 2 and discussion](https://drops.dagstuhl.de/storage/00lipics/lipics-vol187-stacs2021/LIPIcs.STACS.2021.23/LIPIcs.STACS.2021.23.pdf#page=3) give an overall randomized time lower bound for MCSP for a particular large threshold exponent. That result does not price this intermediate point at the present small exponents.
* [Thistlethwaite, 2026, Theorems 1–2 and simultaneous windows](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L51-L143) and [Khanukov, v1.0.2, adaptive records and projection counting](https://github.com/khanukov/mcsp-adaptive-splicing/blob/c98b0f6e4bee36ea14909ed381137e19aa0bcef6/paper.tex#L35-L125) are close external precedents. I checked their pinned texts for the accepted products and time conclusions. No independent audit of their formal developments is claimed. Our two counts fix opposite parts of the joint draw. In the short tile one fixes flips and exposes many seed bits. At the final destination one grants the seed and prices the missing flip offsets.

Searches covered local history, program records, paper search and the partial academic index, including one-tape simulation, crossing sequences, marker records and lossless recovery. The local history index reported staleness. Citation checks for Hennie and Maass had restricted coverage, and the STACS DOI did not resolve there. The direct texts above are the basis for the comparisons. Priority is open. The result is an author-checked **candidate**.

## Reproduction

From the repository root use the pinned Lean toolchain.

```sh
q=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-scale-archive
python3 -B "$q/checks.py"
for name in Portions Observation; do
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -j2 -DwarningAsError=true \
    --root="../$q" "../$q/$name.lean") || exit 1
done
node graph/github_math.cjs "$q"/*.md
```

### Formal coverage

[Portions.lean](Portions.lean) uses an inside and an outside store. Each call carries a label and the list of letters it advances.

* `LocalArchive.sameArrival` extracts the inside visits of a second path with the same labels and endpoint snapshots, then substitutes them into the first while preserving both stores and all exterior chunks. The outside itinerary of the donor need not match. `#print axioms` reports only `propext`.
* `LocalArchive.held` checks the next unread symbol at every port of the concatenation, with empty chunks allowed. It uses only `propext`. `LocalArchive.readBack` checks uniqueness of the final inside store for fixed labeled visits under local determinism, with no axioms.
* [Observation.lean](Observation.lean), `ArchiveObservation.slow`, proves the finite obstruction (4) for a list of distinct words. At each move number the frozen part can be arbitrary. The decoder can see that part, the current state, the scanned symbol and the chosen width. More words than the product bound force a late designation. The axioms are `propext`, `Classical.choice` and `Quot.sound`.

These are Lean 4.19.0 checks of the stated interfaces. The instantiation with departure-cell transitions, input-cursor endpoints and the frozen off-head tape, the geometric selection of portions and boundaries, all asymptotic and probabilistic estimates, the gate counts and the parent construction remain hand arguments. No new machine implementation or end-to-end formal theorem is asserted.

### Finite adverse tests

[checks.py](checks.py) runs without external libraries. The controls below were checked with Python 3.14.0.

* Two work sites and ten input bits give two inside runs of three advances and a separate pause-only visit. All 32,768 ordered pairs agreeing on the full record preserve the entire final work tape and the fixed control and head. Of these, 21,504 give a word different from both originals. Dropping the entry letter, exit letter or final snapshot gives respectively 32,768, 65,536 and 32,768 failures over the corresponding enlarged pair sets.
* The two crossing budgets hold simultaneously on each side in 59,049 walk and split cases of length nine, including zero-length phases. The window-intersection bound passes on 917,506 subsets over all valid balanced partitions up to length fifteen.
* Integer checks cover 1,512 parameter and block choices, including the enlarged neighborhood inequality, rounding of widths, divisibility, entropy and circuit catalogue margins. These checks only test examples. They do not establish eventual behavior.

## Next distinction

The cost attaches to **recovery**. To apply it to a proposed verdict method, first locate one contiguous decoding window on the very same nearby negatives. Even a list of size $`2^{o(Z)}`$ containing the suffix would suffice in the scattered case. In the [larger neighborhood option](decision.md#larger-neighborhood-option), multiply (4) by the list size, still below $`2^{m/2}`$, and add $o(Z)$ index bits in (6). The same worst-case order follows. This observation uses a single fixed list rule, without a time stamp or an extra tape. A useful further test is whether a proposed method can leave more uncertainty than that at every local observation while still reaching a sound verdict. The present proof gives no such recovery requirement from exactness alone.
