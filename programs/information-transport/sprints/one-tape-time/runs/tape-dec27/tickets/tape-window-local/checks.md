# Reproducing the WINDOW checks

Run `python3 -B replay.py` and `python3 -B finite.py` from this directory with assertions enabled. Both use only the standard library. The mathematical claims are candidates. No independent review is claimed.

## Physical trace checks

[The binary implementation](replay.py) has nine tracks per logical cell. It loads the block, rewrites it in reverse order, then moves or stays for a full block length, 27 physical steps total. The halt costs one more step. Every phase of a measurement retains its logical state. The observer's guard index is excluded from local transition keys. The optional omission of the unused last update defines a second fixed machine. Widths in these small tests satisfy the arithmetic constraints directly. The proof uses a larger upper bound to handle all catalogues.

* The tests record 61,586 distinct observed local entries across both variants, including the variant bit in the key. The deterministic transition receives no time or address. The tests check the expected stored pair at each measurement, the residues against direct integer reduction, common schedules including partial and exact last batches, and input lengths from one through twenty on selected cases.
* The two [counterexamples](switches.md) use direct step-for-step replay of a specified assignment. The audit checks the previously exposed symbol, state and positions at every switch, the observed read and transition, and an intervening cut with the active reference bit at every cell transfer. All paths have a common position schedule, so the bit at a gap cut on a given reference equals its read at that cell's next visit.
* With modulus three and width three, use the three pairs $`(00000,10001)`$, $`(00001,10111)`$ and $`(11111,01110)`$. For each choice of reference and all 32 candidate words, equality with a supplied history is equivalent to feasibility in the test retaining the control rule alone, and also in the test retaining the cell rule alone. That is 192 tests of each rule. For a given word determinism fixes its history. Track the set of feasible last donors, resetting to all possibilities before a step when the control port matches the reference. Otherwise keep only continuations from the same donor. Then filter by the entire actual step. The cell-only version keeps one such set per cell and allows a reset when the transferred bit matches the reference. There are no intervening visits on that reference because of the shared head schedule. The history already fixes the work contents. The two tests are separate relaxations, sufficient here since every supplied word is trivially feasible in both.

## Other finite checks

[The arithmetic checks](finite.py) cover the least common multiple divisibility assertion through row 256. They test the modulus and absent-extension mask on all nonempty catalogues up to half the cube through length four, plus 27 structured larger cases, 39,403 tests in all. They also simulate complementary counter delays on 1,022 chunks of up to nine bits and check exclusion counts for 28,203 pairs of balanced projections on eight bits. These are finite sanity checks. They neither simulate the entire blank machine nor prove the growth rates.

## Lean coverage

Use Lean 4.19.0 as in the repository's `lean/lean-toolchain`. [Local.lean](Local.lean) needs `Std` only. [Menu.lean](Menu.lean) uses Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. With `MATHLIB_PACKAGES` pointing to a built Lake packages directory containing this Mathlib and its dependencies, run from the repository root

```sh
ticket="$PWD/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-window-local"
cd lean
export LEAN_PATH="$(printf '%s:' "$MATHLIB_PACKAGES"/*/.lake/build/lib/lean)"
lean -j 2 -t 0 -DwarningAsError=true "$ticket/Local.lean"
lean -j 2 -t 0 -DwarningAsError=true "$ticket/Menu.lean"
```

Both passed. The reported axioms for `LocalWindow.live_chain` were `propext` and `Quot.sound`. For `witness`, `single`, `fibre` and `simultaneous` in the same namespace they were `propext`, `Classical.choice` and `Quot.sound`.

* `witness` derives one supplied frame from readings, coverage, a switch condition and separating tests. With control switches the rows are measured sweeps and the observations are cells. With cell transfers transpose those roles. `single` supplies separation from coordinate extensionality against one reference.
* `live_chain` proves final membership from the existence of each frame witness, the empty start, prefix extension, final separation and injectivity **on supplied prefixes only**.
* `fibre` proves the fixed-side dichotomy from pairwise agreement on at least one projection.
* `simultaneous` derives a pair defeating every successful entry of a group from the vector count and the separate bounds on how many partners give trivial mixes. The successful entries may depend on the vector. The numerical estimates and the assembly of groups with disjoint prefixes are hand arguments.

The physical machine, the derivation of the row conditions from legal execution, modulus existence, substitution validity, all cost bounds, iteration and soundness comparisons remain hand proofs.
