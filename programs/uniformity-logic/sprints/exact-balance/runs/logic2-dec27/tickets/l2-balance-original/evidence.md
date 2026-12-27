# Evidence for constant tolerance on the fixed clock

[Finding](result.md) · [Local predicates](local.md) · [Arithmetic](packing.md)

## Attribution and prior comparisons

The supervisor suggested erasing every head, repeating guess tags and discarding small terms in a four-square representation. I predicted one local failure per square before testing. The important adverse cases were a destination importing a failed test and an implementation lacking a one-step control loop. The [local proof](local.md) addresses the former. The [progression proof](packing.md) removes the latter assumption.

* [One wrong read](https://github.com/amcnamara/research-complexity/blob/9c19b89f9f1534b027dfd40b7484c72e367faa2d/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-slack/seam.md) already loses a single ordinary tail on arbitrarily large squares for a particular nonaccepting machine with a blank-preserving loop. [The square review](https://github.com/amcnamara/research-complexity/blob/fc49d11bdf3fbabbffe70ac59fdcfda44104bbb5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-squares/review.md) also tests a headless **unmarked** component. It fails the digit constraint. Here the grids have both cuts, valid carries and a marked corner. A control walk for the actual universal machine suffices.
* [Amplification](https://github.com/amcnamara/research-complexity/blob/b4173980cd93c3cbe330ade64c3b9e4a1fb37823/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-slack/result.md) and its [review](https://github.com/amcnamara/research-complexity/blob/43c2bfe688e7d83df62f2b623a7569ebb86c2e78/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-slack/review.md) use another construction and an inclusive size bound. The [sublinear minority result](https://github.com/amcnamara/research-complexity/blob/99dcd500cdd93afb29bfef609abd23738844d0ed/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-degree/review.md) asks for $`o(n)`$ starts of each sign. Here both counts are within a constant of half at the prescribed size.
* [The previous BALANCE proof](https://github.com/amcnamara/research-complexity/blob/7dd0aeb3ebb08e11392df2d8456c9b9c50000512/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance/result.md) controls the original small-deficit regime and changes the schedule for its larger-tolerance example. The new witnesses instead exhaust one entire shortened tail per component. The clock source is [the joint transition ledger](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md). The exact-spectrum premise alone contains no specification of the failed tests.

The [Kari transducer construction, pp. 262–263](https://vpoupet.github.io/coursM2/td/ref/kari96.pdf#page=4) and [Siefken, v2, equation (1) and Proposition 3](https://arxiv.org/pdf/1410.1572v2#page=4) explain the finite carry equation and row multipliers. Here one needs only the displayed finite-square assignment in [the predicate audit](local.md). [Dawar and Kopczyński, v4, Theorem 5.1](https://arxiv.org/pdf/1609.01789v4#page=12) give an evaluation criterion using capped local counts. Joint realization here comes from explicit graphs. [Hirschhorn, 1982, equation (1.1)](https://doi.org/10.1017/S144678870002440X) gives the representation count used for the optional unit-loop sharpening. For clarity, the triple bound there follows by splitting a circle of radius $`R\le\sqrt V`$, $R\ge1$, into $`\lceil 2\pi R^{2/3}\rceil`$ equal arcs. Three distinct lattice points in one arc would have triangle area at most $`(R^{1/3})^3/(4R)=1/4`$ by the circumradius formula, contradicting the determinant lower bound of one half. Thus at most $`16V^{1/3}`$ ordered pairs occur at any fixed squared radius up to $V$, including zero. Fixing a first coordinate gives at most $`48V^{5/6}`$ triples.

**Priority open.** Checked program and history matches for wrong reads, omitted heads, headless components, prescribed sizes, slack and isolate votes, including semantic program search and published originals. The older local shard reported staleness. External searches included graph spectra, majority markings, bounded degree and squares in arithmetic progressions. The academic graph covers S2AG CS v2 of 2026-11-10 with citing years from 2020, arXiv 316 through 2026-12-25 and Crossref to arXiv of 2026-07. Reference and citation queries for arXiv 1609.01789 and its LMCS DOI gave two S2AG citation leads and no indexed references. The checks for arXiv 1410.1572, its journal DOI and Hirschhorn's DOI lacked S2AG coverage. I used Siefken's preprint for numbering. No exhaustive edition or priority claim follows.

## Reproduction

From the repository root run

```sh
d=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-original
python3 -B "$d/headless.py"
node graph/github_math.cjs "$d"/*.md
```

[headless.py](headless.py) checks source hashes before importing the [clock fixture](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/controls.py) and [one-isolate replay](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/replay.py). The replay pins the upstream generator and local rule. The immediate inner acceptance has a 20-bit word and index 2095800. For a **two-tape test table**, every edge expects two nonblank symbols, and the instructions cover all three move directions. All 30 sides from 3 through 32 fail precisely at the initial corner. Restoring heads there alone additionally fails the cell to the right. Replacing the final stop by the loop additionally fails the last two rows.

With one common restricted fixture alphabet, $c=243$. The uncoloured graph replay compares **sets** of successful marks with the predicted tail positions after shuffling labels. All 59,298 individual starts agreed.

| Sides | Isolates | Vertices | Votes | $n-2b$ |
|---|---:|---:|---:|---:|
| 3 | 1 | 4,374 | 1,945 | 484 |
| 4 | 3 | 7,778 | 3,645 | 488 |
| 3 and 4 | 2 | 12,150 | 5,589 | 972 |
| Eight copies of 3 | 12 | 34,996 | 15,552 | 3,892 |

The finite replay uses small controls, without expanding the universal machine, its product alphabet or the sentence. The [Lean replay and axioms](packing.md) cover the general progression arithmetic and the final ledger assuming the counts. The machine projection, local-to-graph argument and optional four-term sharpening are hand proofs. This is owner evidence. An independent check should challenge the availability of the corner letter, the separation of structural and source tests, and the physical length and voting treatment of that corner.
