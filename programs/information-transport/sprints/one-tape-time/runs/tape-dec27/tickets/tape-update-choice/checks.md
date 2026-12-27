# Checking the randomized scan

These are author checks of the [counterexample](choice.md) at `f4b38afd6122ab142607aae86c6ac7e4450ae250`. The [converse for choice sites](sites.md) at `1799bbeee4dac00d2784ed9c10ffb26f2044ce5c` uses the earlier [common-set formalization](../tape-update-address/Address.lean) at `6b522e2256723c9a8259acf6d72de4d7b1247a57` with the interpretation stated there. None of these claims has an independent verdict.

From this directory run the repository's pinned Lean version and Python with assertions enabled.

```sh
lean +leanprover/lean4:v4.19.0 -DwarningAsError=true Sweep.lean
python3 -B local.py
```

## Winning probabilities

[Sweep.lean](Sweep.lean) uses integer counts. In a stage with $a$ bits give each divider a separate uniform outcome in a set of size $`D=64^a`$. A divider at depth $j$ succeeds on the first $`64^{a-j}`$ outcomes. This gives exactly the probabilities of the fair-coin tests. Preassigning unused coins inside a test or after a sweep winner does not affect the first success. A genuine interval rooted at depth $`a-h`$ has a middle with numerator $`w=64^h`$ and the same list of numerators `weights h` on each side in physical order.

Let $X$ count all outcome tuples on one side and $Y$ the tuples giving no success there. The disjoint counts for a nonmiddle winner, middle winner and no winner are

```math
(X-Y)DX + Y(D-w)(X-Y),\qquad YwX,\qquad Y(D-w)Y .
```

`Sweep.partition` checks the partition. `Sweep.weightIdentity` proves that the sum of the numerators on one side times 62 is $`64^h-2^h`$. `Sweep.unionBound` controls $`D(X-Y)`$ by that sum times $X$. `Sweep.sweep` derives that 31 times the nonmiddle count is at most the total success count. It works at all legal depths and retains the left-to-right stopping rule.

`Votes.majority` proves that among weighted trial histories with at most $`2s`$ binary good or bad outcomes and conditional bad mass at most $`1/16`$ at every branch, at most a $`4^{-s}`$ fraction have at least $s$ bad outcomes. The proof allows early termination. For the application, a fresh draw aggregated over failed sweeps has rational probabilities by the geometric sum. Its sample space of winners is finite. Even after grouping histories by good or bad, the conditional bound is preserved by averaging. Clearing denominators gives the finite integer masses in the formal statement.

The checked `#print axioms` for `Sweep.weightIdentity`, `Sweep.unionBound`, `Sweep.partition`, `Sweep.decisive`, `Sweep.sweep`, `Votes.bound` and `Votes.majority` all report `[propext, Quot.sound]`. The translation from the physical scan, repetition, union over batches, timeout, full cost bounds and mixture argument remain hand proofs.

## Physical path tests

[local.py](local.py) closes the one-stage transition table before choosing an array, query or randomness. There are 56 states including the two answers and 5,994 nonterminal triples of state and scanned symbols. Only tests on physical divider marks have different actions for the two coin outcomes. One work step moves by at most one and reads no position. The simulator measures moves, distinct edits, distinct choice positions and total choices externally. It asserts that the two sets of positions are disjoint and that $`E\le 2d+19s+4`$ and $`B\le6d\,2^d\,2^{12s}`$ for $`s=d+3`$.

The external scripts exercise possible coin paths, without giving the machine an instruction to choose a particular divider.

* For lengths one and two exhaust all arrays and queries. For lengths three through five use one seeded array and one reversed array. Exercise every query up to length three, then a match and a mismatch per address. Test direct successful splits and a second script with failed sweeps, ties, rejected proposals and narrow passing votes where available. All 8,864 answers and exact script lengths agree.
* Force a wrong singleton, a nonsingleton end, an early empty set of dividers and exhaustion of the proposal slots. Use identical row values so that comparison of the data alone would miss the wrong address. In two further tests reduce only the sweep counter width to four bits. A last successful sweep exactly at the limit passes and the next required sweep is disallowed.
* The 8,870 scripted runs together take 159,767,203 unit moves and 3,419,019 choices. The largest measured edit count is 63 and the largest choice-site count is 232.
* A separate seeded bit stream supplies individual tosses for 40 one-bit and four two-bit address queries. All 22 positives are accepted and all 22 negatives rejected. Totals are 68,158,718 unit moves and 491,532 choices. These few random samples test operation only. They give no asymptotic error estimate.

The explicit table tests the counterexample with one digit covering the entire address. The multiple-stage level test and the zero-error retry variant are hand constructions.
