# What the endpoints determine

**Return for the barrier obligation.** I wrote the [parent](https://github.com/amcnamara/research-complexity/blob/371839b4e7835ecc85c5ae3eebe6d137b396c701/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-live-copy/comparison.md). This is a continuation by the same researcher, testing the suggested grouping of known zeros. Keep its exact signed decision and full observation profile at $`m=2^a`$, $`k=\lfloor3a/4\rfloor`$, $`w/a\to\infty`$, $`w\le a^2`$.

[The transfer](groups.md) allows the source head to move through prepared marks and consume real zeros while the virtual stream is paused. It also allows checking real zeros in a paid detour and then sending virtual zeros through the original source computation. The old work contents and remaining live selector hits must still be correct. For $T$ worst-case moves on all finite words it suffices to pay $`T+O(m)`$ when the five gap equations and sparse exclusion test hold. A more general criterion tests the inverse lists for exact decision even if the pairing between real and virtual positives changes. Both tests use one fixed rule across lengths with common preparation.

[The variable endpoint example](countdown.md) shows strict enlargement for supplied sources. It has masks with a nonconstant residual ratio, no allowed deleted prefix and a quadratic cost to reproduce the individual labels near the old requests. For these very sources grouping works in linear movement. The proof charges the marked walk and all source movements through halt. The lower bound on printing labels gives no superlinear bound against a redesigned target. Gate cost already transfers by the [earlier correction](https://github.com/amcnamara/research-complexity/blob/38a2dc25d62a7f89a242b1139c44d5477467b454/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-correction/correction.md#gate-transfer).

## Moving just one check can defeat every suffix permutation

Here is a failure test for replacing the five gap lengths by their sum. In the countdown family with $`u\ge2`$ unchanged rows, alter the successful procedure. If the marked walk finds a later live row, check only three zeros at the first such row and save a flag. Pay the missing zero just before taking the real marker. This changes no work-head route. The source sees the same virtual bits on its successful traces.

In each inverse list affected, the block of column slots moves left by one position and a zero appears at the end. Each list still has length $`4u+4c`$ and weight four. The row hit is always in its original pair. No row hit is lost since the displaced slot is in a **later** row. With the natural suffix layout the two column hits now straddle two different signed pairs or straddle the row and column fields. Every affected string is invalid. For every parity this accounts for $`2(u-1)c`$ false positives. The altered rule still has $`2uc`$ distinct accepting suffixes at that parity by the inverse property.

In fact **no single permutation of those suffix slots repairs the rule**. Across both parities the very last slot occurs just when the last unchanged row is hit and the last signed column is selected. Both row signs occur in that collection. Apart from the last slot, only its immediate predecessor appears throughout that collection. But this predecessor occurs also for every earlier row hit with the last signed column shifted left. Hence the last slot has no other slot with the same incidence across positives. Every legal suffix layout gives each slot such a twin. This argument rules out a change of suffix permutation for this particular faulty feed. It allows replacement of the feed itself.

## What remains open

There is no general construction here of a suitable grouping for every source. A physical end flag, a state transition or a paid scan has to supply the end of a virtual phase. A real zero check needs an opportunity at the right point between live hits. Even a known length does not in general specify the work tape after an interval of source activity. The examples use the source to compute its own exit. A distinct next question is whether an arbitrary linear source can be changed at linear cost to expose boundaries of forced runs between **separated** copies, when its accepting paths at the same local state require different numbers of real zeros before the next hit. This is a possible follow-up, with no new assignment or class consequence.

## Attribution and comparisons

The [projection](https://github.com/amcnamara/research-complexity/blob/371839b4e7835ecc85c5ae3eebe6d137b396c701/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-live-copy/transfer.md#the-projection), changed-row reader and [two-boundary count](https://github.com/amcnamara/research-complexity/blob/371839b4e7835ecc85c5ae3eebe6d137b396c701/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-live-copy/cost.md#counting-what-can-be-emitted-locally) are reused. The contribution here is the inverse test on sparse accepting runs, its five-gap specialization, the variable-length realization and the test that defeats a single delayed check. The use of identical incidence sets to recover copies and elementary counting to certify exhaustiveness require no new general graph or counting theorem.

* Mikołaj Bojańczyk, [Transducers with Origin Information, Theorem 2.1, p. 10](https://arxiv.org/pdf/1309.6124#page=10) (September 2013, [ICALP 2014](https://doi.org/10.1007/978-3-662-43951-7_3)), characterizes regular string functions with origins by finiteness of the left and right derivatives. This makes precise how much more one can ask for by retaining where an output came from. In a zero gap we can lose the correspondence to individual requests. We assume no regularity of the prepared work-tape computation.
* Sougata Bose, Shankara Narayanan Krishna, Anca Muscholl, Vincent Penelle and Gabriele Puppis, [On Synthesis of Resynchronizers for Transducers, MFCS 2019, Theorem 4, p. 69:9](https://drops.dagstuhl.de/storage/00lipics/lipics-vol138-mfcs2019/LIPIcs.MFCS.2019.69/LIPIcs.MFCS.2019.69.pdf#page=9) ([June 2019 version](https://arxiv.org/abs/1906.08688v2)), show for functional one-way transducers that ordinary inclusion is equivalent to origin containment after some resynchronization and to origin equality after a rational resynchronizer. They establish decidability in that setting. Here even a permissible reassignment must be performed locally with one paid head sharing the work tape. Our criterion tests a given implementation and makes no general synthesis claim.
* Joel I. Seiferas and Paul M. B. Vitányi, [Counting Is Easy, JACM 35 (1988), especially p. 987](https://ir.cwi.nl/pub/1644/1644D.pdf#page=3) ([journal record](https://doi.org/10.1145/48014.63141)), simulate a fixed number of counters in real time on one tape. Their tracks share an oblivious head schedule. This does not put a counter wherever an independently moving source needs one. The variable example retains the source's own narrow counter and charges visits to marks for the other count.

I searched the program records and the local semantic and title indexes for finite transducers, sweeps, monotone cursors and one-head counting, then checked the cited papers directly. Some local vectors were stale. The local citation search covered the November 10, 2026 S2AG CS release (CS edges with citing years from 2020, abstract coverage from 2018), arXiv through December 25 and the July 2026 Crossref-to-arXiv links. Under the resolved identifiers, the three searches returned 26, 4 and 0 incoming S2AG links respectively, no outgoing S2AG references and no matching Crossref edges. The MFCS DOI did not resolve locally. I used the proceedings above. These partial search results establish no priority. This continuation has had no independent review here.

## Verification and reproduction

[ZeroRuns.lean](ZeroRuns.lean) models a deterministic feed by its next action, with zero checks between fresh requests. It proves exact inversion and uniqueness of the successfully fed word, the acceptance and decision criteria with finite filtering, the gap count and reconstruction from gap lengths. On Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` all six printed axiom reports passed with warnings treated as errors. `acceptance_test` and `decision_test` use `propext`, `Classical.choice` and `Quot.sound`. `inverse_exact`, `feeds_unique` and `gap_count` use just `propext` and `Quot.sound`. `gap_test` uses no axioms. The machine implementation, movement bound, sparse input premise, checks per visit, exclusion, layout reconstruction and separation argument are hand proofs.

[walk.py](walk.py) compares source motion and virtual reads through the **first column bit**. It tests the row scan, detour, regional initialization of the countdown and every decrement. After removing detour moves, the two traces coincide, as do final cells and head position. In all 556 tests the extra movement was twice the distance from the hit to the strip end. Both signs and both next bits were tested at every unchanged row through $`a=7`$ and at five rows per larger size. The two maxima in a row of the table may be attained on different inputs. The test omits the class rank, lookup and later parts of the full reader.

| $`a`$ | Cases | Maximum source moves | Maximum grouped moves |
| ---: | ---: | ---: | ---: |
| 3 | 16 | 139 | 217 |
| 4 | 32 | 299 | 401 |
| 5 | 64 | 555 | 777 |
| 6 | 128 | 1125 | 1427 |
| 7 | 256 | 2263 | 2709 |
| 8 | 20 | 4549 | 5267 |
| 10 | 20 | 17351 | 19877 |
| 12 | 20 | 70103 | 78837 |

[certify.py](certify.py) checks the accepting sets separately. It uses both directions of the table pair, all twenty balanced tails for $`a=3`$ and an irregular and an alternating order each at $`a=4,5`$. In the 48 ordered cases it tests every sparse source positive against both parities. Of 277,248 tests, 138,624 failed on changed rows, 131,072 on payload and 7,552 survived. All survivors matched the direct target test, the gap counts and the recovered copy pairs with a checked witness for the signed edge colors. Delaying a check kept the lengths, weights and parity counts but produced 6,288 false positives. The copy test failed in all 48 cases. These are finite functional comparisons. The asymptotic parameter range and lower bound are handled in [the argument](countdown.md).

From the repository root with Python 3.14.0 and the sibling Lean project used here, run

```sh
R=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27
D=$R/tickets/sb-zero-runs
P=371839b4e7835ecc85c5ae3eebe6d137b396c701
git diff --exit-code "$P" -- "$R/tickets/sb-live-copy/motion.py" "$R/tickets/sb-correction/check.py"
python3 -B "$D/walk.py"
python3 -B "$D/certify.py"
F="$PWD/$D/ZeroRuns.lean"
(cd ../math && export LEAN_PATH=$(printf "%s:" .lake/packages/*/.lake/build/lib/lean) &&
  "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true "$F")
node graph/github_math.cjs "$D"/*.md
node --test graph/test_markdown_math.cjs
```
