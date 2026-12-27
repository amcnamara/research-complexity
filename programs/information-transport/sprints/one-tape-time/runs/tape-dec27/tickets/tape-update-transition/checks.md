# Verification of the bounded lookup calculation

The [argument](transition.md) is a candidate hand proof for the update obligation. No independent review is claimed. Run these from this ticket directory with the repository's Lean 4.19.0 toolchain and Python 3.11 or later.

```sh
lean +leanprover/lean4:v4.19.0 Replay.lean
lean +leanprover/lean4:v4.19.0 Bill.lean
python3 -B visits.py
python3 -B walk.py
python3 -B prices.py
```

## Formal coverage

[Replay.lean](Replay.lean) treats one visited tile and its entire complement as the two stores. The common list gives entry and exit states, including the work head and any scratch, and cursors for visits and their intervening gaps. A gap can include arbitrarily many steps elsewhere. The formal model permits a relation of legal steps and input stays. Each step may change only its active store.

* `reread` derives replay on the closed cursor interval from individual steps. It reports no axioms.
* `paste` combines the donor tile with the reference complement across the entire list. It needs equal input symbols at the right endpoints and takes the two evolving stores from different runs. `projection` concludes equality on the donated positions given an agreeing starting tile, a sound outside context and isolation. Each reports `propext`.

The outside context premise allows the original path before the first visit and after the last to accept with the prescribed final tile if outside input agrees. The hand proof establishes that premise by the initial and final snapshots or absence of other uses, and by the symbol at the first entry. Translating actual tape paths to the two-store relation, matching their lists, obtaining the context and proving isolation by distance remain outside Lean.

[Bill.lean](Bill.lean) formalizes the accounting separately.

* `linkCount` bounds visit breaks and long breaks for any sequence of adjacencies. Local splits imply an input advance and an advance implies erased scratch. A crossing and a local split can coincide. `bill` derives (2) given the incidence bounds on windows, visits, private endpoints and snapshots. `cheap` obtains a record of cost $`L\ge32B`$ consuming more than $`2L`$ bits and touching at most $`k/2`$ symbols. It assumes the partition, cap, fragmentation inequality and that each of the three terms in (2), after collecting crossing terms, is at most $`n/8`$. These declarations report `propext`, `Classical.choice` and `Quot.sound`.
* `grouped` bounds total occurrences assigned to codes of length $L$ given at most $`2^L`$ bins, each containing at most the full source count divided by $`2^{2L}`$. `tail` sums these integer bounds over a finite table of lengths starting at any minimum. Starting at $`32B`$ gives (3). Empty bins or missing lengths are allowed. No code with $`2L\lt j\le h`$ needs length beyond $h$. Both report `propext` and `Quot.sound`.

The shift, link incidence, endpoint widths, row count, interpolation and uniform cylinder probabilities, encoding of command states, construction of the table of bins and the implementing walk are hand arguments. The two files verify separate lemmas, leaving the path-to-record translation and their composition to that argument.

## Unit traces and a negative control

[visits.py](visits.py) uses all 128 even-parity words of length eight. The machine pauses on ones, combines bits by exclusive-or on a fixed walk and computes the answer by one delayed five-cell command with private state and writes. The initial tape is nonblank. It tests every shift for widths one through five and local advance caps one, two, three, four and eight.

Across 9,600 tilings there were 8,576 advancing marks on crossings, 30,976 visits without an advance, 51,200 long endpoints and 26,880 adjacent pairs of local parts. The script checks the incidence bounds, coverage and snapshot counts. Within each group of equal records it swaps every other member with the first in both directions. In all 78,124 trials the instruction sequence with the donated visits exactly equalled the actual mixed run, comparing the state, heads, observed symbols and written cell on each step. Of these trials, 2,860 used unequal durations and 33,596 involved multiple visits. The donated projection changed in 3,952, with 992 outcomes distinct from both parents. This is a replay test on a language where large parts can admit different projections.

For an adverse case consume two bits on one tile. Check that the first was zero and compare the second with the paused third bit before crossing. Advance over the third on the other side and report the saved verdict. Inputs `000` and `011` agree in the first record except for the exit symbol. Deleting it would permit replacing the first two bits of `000` by those of `011`. The resulting `010` fails the comparison.

## Matching walk and integer bounds

[walk.py](walk.py) generates legal words directly from coefficients. Independently the machine computes each contribution by the interpolation formula on a frame. A command receives just its fixed parameters, opcode and tuple of cells reached on the walk. The simulation writes them on the return and verifies seed preservation, span and membership. The examples are small analogues with $`k=q/2`$, chosen to make enumeration possible. They do not test the asymptotic lower bound.

| Field bits | Span in cells | Inputs checked | Moves per input |
|---|---|---|---|
| 2 | 4 | All 256 words, 16 legal | 37 |
| 3 | 6 | All 4,096 legal words and one flipped suffix bit per word | 331 |
| 3 | 12 | Same tests with a larger batch | 145 |

The marginal test fixes each prefix and takes every subset of $`k/2`$ remaining rows. All 12 and 960 resulting histograms, respectively, were uniform on the appropriate field tuples.

[prices.py](prices.py) checks 13,624 integer cases for the actual parameter family, including widths immediately on either side of the powers used for batching. It uses $`p=Db`$, $`F=\lfloor n/h\rfloor`$ and the move budget

```math
T_0=\left\lfloor \frac{wn}{8(64B+2p)} \right\rfloor .
```

It checks the coordinate and count ranges, the three expense inequalities used in `cheap`, distance and row thresholds, the numerical tail comparison and frame divisibility. For example take $`\ell=32`$, $`g=8`$, $`D=64`$, $`b=2B=192`$. Then $`\lfloor T_0/N\rfloor=204`$ while $`(N+K^2)/N\lt1.001`$. This comparison assumes that the machine's short fields fit within the stated widths and the long ones within $p$ bits. The script generates no words at these sizes.

**Next decision.** The matching bounds settle the span question for this example over $`2B\le b\le K`$ subject to review. For the target problem, first test a specific restriction on computing the catalogue transition on the machine. A per-cut name count alone misses the walk, while frame-wide free lookup at log catalogue size already suffices for linear travel.
