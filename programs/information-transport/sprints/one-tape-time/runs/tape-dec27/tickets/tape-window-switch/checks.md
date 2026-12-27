# Reproduction and verification scope

## Formal checks

[Switch.lean](Switch.lean) and [Bounds.lean](Bounds.lean) passed Lean 4.19.0 with warnings as errors and Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Use the repository's `lean/lean-toolchain` and set `MATHLIB_PACKAGES` to the built Lake packages directory containing Mathlib and its dependencies. From the repository root run

```sh
ticket="$PWD/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-window-switch"
cd lean
export LEAN_PATH="$(printf '%s:' "$MATHLIB_PACKAGES"/*/.lake/build/lib/lean)"
lean -j 2 -t 0 -DwarningAsError=true "$ticket/Switch.lean"
lean -j 2 -t 0 -DwarningAsError=true "$ticket/Bounds.lean"
```

All six `#print axioms` reports give `propext`, `Classical.choice` and `Quot.sound`.

| Declaration | Checked conclusion |
|---|---|
| `WindowSwitch.small` | A positive integer bounded by $`2^K`$ has a nondivisor between two and $`4(K+1)`$. The proof uses the central binomial coefficient at row $`2(K+1)`$ and bounds the prime powers dividing it. |
| `WindowSwitch.separate` | A $W$-bit candidate outside a finite pool of at most $r$ such integers has a residue test true there and false throughout the pool, with modulus at most $`4(Wr+1)`$. |
| `WindowSwitch.witness` | A chain of observations for every test, with donor changes requiring a matching reference result, implies a supplied pair. |
| `WindowLower.count` | The elementary disjunct-matrix row bound by induction, allowing fewer columns than the cap. |
| `WindowLower.deletion` | A uniform class lacking any replaceable member injects into the sets of size one less. |
| `WindowLower.force` | In a fixed class, closure under support coverage forces the disjunct-matrix price on the actual union of records of a replaceable member. |

For `witness` take $`W=2b`$. The chain consists of observations along the measured sweep for a flag, or at successive visits to that flag bit. A two-digit observation can use two adjacent indices with the same donor. Extra steps can be retained with dummy observations. A change of donor pair implies a change of donor. The physical reasons the hypotheses hold in each orientation are in [the guard proof](guard.md). The [prior prefix induction](../tape-window-local/Local.lean) at `5b7b19e46e9be16c1ae653e65e457b0e142a6154` proves the last membership step abstractly in `LocalWindow.live_chain`.

For `force` a common support function is required for words in the class. Determinism on a fixed start and the hand proof assigning the previous donor to a cut justify these hypotheses. Neither file formalizes the tape machine, full replay, the external spectral bound, the asymptotic prices or the probability estimates. No independent review is claimed.

## Finite tests

Run `python3 -B trace.py`, `python3 -B motion.py` and `python3 -B finite.py` from this ticket directory with assertions enabled. All three use the standard library. Small layouts use reduced widths and test segments of the constructions. They need no free table during the measured scans.

### Binary scan groups

[trace.py](trace.py) starts immediately after the flags have been prepared, with the input on the marker. A logical cell has six bits. It takes 18 physical steps to load, rewrite and reposition. The program checks each measured triple, all writes to immutable tracks, and the common trajectory. For a candidate run, a donor must match each actual local step including its reads. At an allowed change a control test resets the set of feasible donors and intersects with the donors of this step. Without a matching reference port it retains only the previously feasible donors for this intersection. With only the cell rule, do the same calculation independently for the last donor of each physical cell. The reference bit cannot change between consecutive visits since the schedule is common. This gives exact feasibility on the measured segment for the respective rule with unconstrained external links.

* The [previous two-reference failure](../tape-window-local/switches.md) used the four weight-one words of length four. With the same single zero padding digit, modulus three supplies a group excluding the zero candidate under either rule. The trace has 2,610 steps.
* Use length six followed by a zero digit. The real inputs have integer values $`1,2,4,3,12,48`$. For the zero candidate every one of the 5,166 physical steps of the modulus-three group occurs on one of the last three donors. With just the first three allowed as references and **all six as donors**, either rule excludes the candidate. Letting the last three be references gives an assembly even for both rules with one active reference per cut. Explicit checking gives 320 horizontal and 950 vertical changes. Of the 63 nonempty reference pools on these six donors, 13 fail both separate feasibility tests, nine pass just the cell test, and 41 pass both separate tests. The two separate tests do not by themselves certify simultaneous feasibility. The modulus-five group excludes the candidate for all 63 pools under either rule.
* A final group for modulus eleven with a nonzero old residue and one unused flag slot also excludes the candidate under either rule in 3,780 steps.

These are statements about measured segments. The assembled segment for one modulus does not imply failure of the complete list.

### Translating the interval

[motion.py](motion.py) tests the [blank construction](motion.md) after initial layout and before final clearing and answering. Its transition takes one state and one constant-alphabet cell including the mark track. The observer alone sees global addresses. Over all 510 nonempty words through length eight the tests check left safety, restoration of the traveling interval, head return, counter resets, mark clearing, and equal duration at each length. They compare the sets of absolute time and head position throughout active scans and the sets of time and cell index throughout every lit interval against all other words. Neither kind of overlap occurs. In this implementation for $n$ bits the measured segment takes

```math
2^{\lceil n/2\rceil}(2(4n+1)+2n+1+6n^2)
```

logical steps. For $`n=8`$ this gives 7,472. Constant-time binary compilation and the layout before the segment are hand arguments.

### Arithmetic and set counts

[finite.py](finite.py) checks 298,720 candidate and reference-set examples. It also compares the pair projections across two batches for words $`00000`$ and $`10001`$. Modulo two admits two extra words, whereas modulo three leaves only the originals. This tests the need for binding the old prefix in addition to isolating the block.

For [the walk](saturation.md), exact integer traces of the 64th adjacency power give spectral checks on 4, 16 and 64 vertices only. The 15 nonzero differences of four-bit inputs each give uniform eight-bit outputs over all seeds. In a two-batch example with 12-bit words, width six and four supplied words, the first vertex misses some demands and the first two together satisfy all 8,192 layer and candidate demands. A fixed pseudo-random draw selects the example walk, with no inference about other draws. The spectral proof uses the cited general theorem independently. Finally the finite deletion check enumerates 33,824 families of fixed-size sets and verifies the bound on the number of members failing replaceability, including 22,819 families above the forcing threshold.
