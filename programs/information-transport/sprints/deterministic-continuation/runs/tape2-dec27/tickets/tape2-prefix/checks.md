# Checks on the shared intervals

**Scope.** The [prefix proof](result.md) is a candidate. The earlier opening statement of the sprint concerns retention alone. No verdict on that statement covers these post-cut claims.

Run in this directory, using the repository's Lean 4.19.0 toolchain and the pinned sibling math checkout for the second command.

```sh
python3 -B replay.py
python3 -B formal.py
```

## Falsification tests

[The replay](replay.py) makes three finite checks. The small field and toy machine examples exercise parts of the argument independently. No finite machine here decides MCSP.

1. For a four-bit outer field, two-bit inner field and two outer coefficients, compare every pair of the 256 chunks. The greatest overlap was 16, with 63 earlier copies of the final coordinate. Varying four seed bits, 512 equal-final-bit donor tests gave signal zero after flipping. Of the corresponding unflipped mixtures, 336 lost the positive signal. The same reply cannot be assumed on arbitrary mixtures of the original words.
2. Give a local control a complete copy of ten bits between two sentinels and one remaining input bit $b$. Sweep left marking occurrences of $b$ and accumulating their count modulo $`2+b`$. The first mark drains the input, or the left sentinel does if no match occurs. Restore the marks on the return sweep, pausing at other symbols. Accept unless the residue is $`1+b`$. For the 422 common positive prefixes, assign each of two tiles to either continuation and choose a record using the gap tables, the full interval visits or an interval trimmed by one at each end. Match the letters at the prefix joins as well. Construct the independent products for each chosen bit separately. All 162,894 trials pass the selected test, 140,106 change the input, 51,674 change duration and 18,630 **fail the other test**. There are 8,790 incidences of a substituted gap record with different edit positions. An initial equal-modulus control did not exhibit the last-bit conflict. The different moduli test the separate products directly.
3. On eight sites vary both sets of low internal edges over all masks. Skip the trivial pair with neither set low. Use widths two, four and eight, giving low edges zero price and all other edges the full width. Check every offset, then select one with the greatest number of defective expensive tiles per width. There were 229,362 offset tests, 93,007 defective tiles and 65,947 selected endpoint charges. None repeated an oriented endpoint at the same width. Their geometric totals respected the component bound. In 210 mask pairs each side has at least three high edges but the intersection is empty. These abstract masks test the counting step. They need not be realized by a machine.

I also reran the [prior signal and clipping test](../../../../../one-tape-time/runs/tape-dec27/reports/2026-12-27-114544-last-bit.py) at `98b2044922641fc50fe29aaeb3e59590d0fe6f0b`. It passed 81,900 clip cases, 6,561 relative-tape checks and 12,080 mixed words. The endpoint product proof still requires the visits and common preparation specified in the hand proof.

## Formal coverage

[Endpoints.lean](Endpoints.lean) uses the Mathlib revision `c44e0c8ee63ca166450922a373c7409c5d26b00b`. [formal.py](formal.py) checks the package revisions and runs with warnings fatal.

* `Prefix.flank` derives a long outer interval from the two-edge inequality and handles the coincident-edge case. Take the integer lower bound $d$ to be the ceiling of $`\lambda w`$ and $h$ an upper bound on the integer low counts satisfying $`4h\le d`$.
* `Prefix.endpoint` sums any subset of geometric widths represented by nonnegative exponents. Index from the smallest width upward.
* `Prefix.commonScale` takes the expensive tiles, a defect predicate and the assignment to endpoints, injective at a fixed width on defective tiles. The cap of each endpoint bounds every width charged to it. If twice the target is available at each scale and the sum of twice these caps is below the number of scales times the target, one scale retains the target after all defective tiles are removed. Use a label per continuation, component and orientation, and cap $`\lfloor 4r/\lambda\rfloor`$ at component length $r$. Take target $`\lfloor\eta N/2\rfloor`$. Strict slack in the choice of the number of scales absorbs rounding for sufficiently large $N$.

The reports list `propext` and `Quot.sound` for `flank`, with `Classical.choice` also for `endpoint` and `commonScale`. The construction of the endpoint assignment on an actual tape, the price lower bound per scale, the source, catalogue, replay and asymptotics remain hand arguments.
