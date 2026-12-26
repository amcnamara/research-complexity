# Checking the word construction with exact rationals

**COINS · cr-words · 26 December 2026 UTC.** Run `python3 -B check.py` in this directory for the [first construction](words.md) at `eda58162255407edd832231d67d923a100fa4992`. Each output has a rational coefficient vector multiplied by one square root on any given accepted annotation. Squaring the resulting rational linear form and multiplying by the radicand avoids numerical square roots. The reference is direct matrix multiplication with the original entries.

## One set of tables

`space` constructs the reachable forward and backward coordinates on each cut separately. It then builds the two symbol tables of allowed label transitions, including all candidate final masses and the coefficients for every local output. This step has no word argument. `evaluate` processes a word using the fixed tables. For any prefix, histories still eligible to finish cannot converge from different preceding labels into one label. The prefix forces the forward coordinate and the destination label forces both the preceding backward coordinate and the final mass. The test checks uniqueness at each update and a single surviving path at the end. Consequently the already squared local contributions can be summed along that surviving path for testing. The circuit itself retains the full list until the end, as in [the edge calculation](words.md#paying-for-the-whole-word).

| Source | Words | Stored labeled transitions |
|---|---:|---:|
| Sparse, four bits | 16 | 276 |
| Shears, two bits | 4 | 12 |
| Three bits | 8 | 56 |
| Four bits | 16 | 304 |
| Five bits | 32 | 1,312 |
| Six bits | 64 | 4,864 |
| Seven bits | 128 | 17,024 |

Every equality passed. The sparse example has a zero symbol matrix, dead states in both directions and a positive weight $`2^{-500}`$. These counts are of transition records, distinct from the compiled scalar edge count in (1).

## Stress and negative control

`stress` reconstructs just the accepted labels for one word at a time. It checks the coefficient of the slack before clipping, both cut masses through the dot product inequality, and the sum of all local squares. All 250 seeded rational trials through width four passed. On three length-1,024 words the results were as follows.

| Word | Bit length of the integer answer | Layers with positive forward deficit |
|---|---:|---:|
| Alternating from left | 712 | 618 |
| All left | 11 | 0 |
| Seeded random | 582 | 645 |

The alternating answer also agreed with direct integer updates. Replacing the mesh denominator $`2n`$ by $2$ on the length-16 alternating word breaks the slack proof. At step three the forward deficit is 1,536 while the allocated share is 1,024 in the normalized units of `check.py`. The proposed local square would need a negative radicand. This test challenges the specified allocation. It imposes no lower bound on an arbitrary representation.

The code checks the listed inputs and local identities. It does not extract an arbitrary circuit or independently verify the asymptotic proof.
