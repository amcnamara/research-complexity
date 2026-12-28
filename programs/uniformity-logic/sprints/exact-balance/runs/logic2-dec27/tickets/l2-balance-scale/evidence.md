# Checks on the rescaled clock

[Threshold and comparison orders](result.md) · [Block and alphabet](block.md) · [Replay](controls_scale.py)

## What was tested

The supervisor proposed testing an exact counter delay against the compiled alphabet. The adverse case is an explicit clock with one tag per tick. Its own cell parameter would exceed its delay. Increasing the number of tapes with the counter width can also make the per-cell symbol and head choices exponential. The construction here uses one new tape, three symbols and a linear number of new control states per old state.

I initially considered implementing the old edge last. The proof executes the indexed choice first. An illegal move is therefore disabled at the old boundary, and even a dead end retains its behavior there. The accepting boundary is reached only on the last reset tick. The projected shortcut in [the graph proof](result.md#a-projected-walk-at-every-required-length) deliberately ignores scans. Its projected walk lengths include lengths forbidden for all genuine runs.

### Executable checks

[The script](controls_scale.py) checks the digests of [the original frame controls](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/controls.py), the [compiler replay](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/replay.py) and [its reader](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/pointed.py). The replay pins the underlying [square rule](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/integration.py) and [geometry](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.py).

* The concrete old table has four states, one binary tape, eight indexed rows, two duplicate pairs, a prohibited left move and a disabled read at the blank start. There are five indexed accepting paths, one of length one and four of length three. For counter widths one through nine the expanded tables preserved all 45 paths, old head positions, tape contents and boundary times. A first comparison of finite tuples exposed an explicit trailing blank written by a frozen head. The replay uses blank extension on both sides to compare the one-sided tapes.
* On 10 genuine and 28 headless squares the pinned two-tape local test checked 32,038 cells, including the initial and last rows. The genuine squares had no failures. Every projected square failed only at the corner. One projected test used the full calculated width from this example. Its short walk length is deliberately outside the genuine schedule.
* Here the chosen width is 50, the joint table has 472 indexed rows, and the full product has 26,155,008 letters. The actual $c$ is 209,240,155. The conservative Cartesian bound is 46,032,814,171. The exact $L$ is 4,503,599,627,370,597. These are concrete **test-table** numbers. The theorem uses symbolic counts of the fixed universal table. The test does not materialize the huge graph or run a block of that length.
* There were 24 order checks using sample exponents $`2,7,13`$ and including 12 malformed words, plus immediate successes and valid dead starts. These verify parsing, monotonicity, residue, corner arithmetic and output lengths. They do not simulate the universal machine for its numerical time.
* A separate check used 3,754,618 numerical cases for $`3\le c\le16`$, $L=4c+1$, $`K=(L+1)^2`$ and every $`0\le h\lt c`$. It varied the cell count from $K-3$ to $K+3$, the number of corners through $3c$, the isolate and residual counts, and the losses $`0,c-1,c,c+1`$. Clean sums were relaxed to their necessary residue. The test checks the numerical classification, without assuming every numerical ledger is a graph.

### Formal coverage

Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` accepted all four files with warnings as errors. The table gives the dependencies reported by `#print axioms`.

| File and declarations | Checked implication | Dependencies |
|---|---|---|
| [Delay.lean](Delay.lean) · `BlankDelay.traverse` | A carry crosses the lower blank digits at the stated time, preserving an arbitrary suffix | `propext` |
| [Delay.lean](Delay.lean) · `BlankDelay.reset` and `firstExit` | For one selected old edge, the new tape resets at the exact length and cannot finish earlier | `propext`, `Quot.sound` |
| [Budget.lean](Budget.lean) · `CellBudget.margin` | Both counts of letters fit the bound given the old field counts and choice of exponent | `propext`, `Classical.choice`, `Quot.sound` |
| [Projection.lean](Projection.lean) · `ProjectedDelay.oneEdge` | Each projected old edge lifts with any nonnegative number of extra ticks | `propext`, `Quot.sound` |
| [Projection.lean](Projection.lean) · `ProjectedDelay.everyLength` | A positive old walk lifts to all lengths from its stated bound onwards | `propext`, `Classical.choice`, `Quot.sound` |
| [Window.lean](Window.lean) · `BalanceWindow.sumResidue` | Sums of accepted areas give the number of terms modulo the stretch | `propext` |
| [Window.lean](Window.lean) · `BalanceWindow.classify` | The one-isolate identities and `StructureLaw` imply the aligned and offset alternatives | `propext`, `Classical.choice`, `Quot.sound` |
| [Window.lean](Window.lean) · `BalanceWindow.cornerCount` | The headless vote count gives the required deficit | `propext`, `Quot.sound` |

The formal pieces are separate. The old tape projection, the link from indexed instructions to the control relation, simple path selection, the graph interpretation of `StructureLaw`, construction of the witnesses and the complexity reductions are by hand. In particular the [one-isolate review](https://github.com/amcnamara/research-complexity/blob/fc49d11bdf3fbabbffe70ac59fdcfda44104bbb5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-squares/review.md) and [clock layout review](https://github.com/amcnamara/research-complexity/blob/3d7716e17bb40eb0935bfe503e2a9d3b9e0b287c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-layout/review.md) concern the indicated earlier inputs. Independent review of this combined claim is pending.

Run from the root with built dependencies in the indicated location.

```sh
set -e
d=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-scale
python3 -B "$d/controls_scale.py"
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
cd lean
export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
for f in Delay Budget Projection Window
do
  "$HOME/.elan/bin/lean" -j1 -t0 -DwarningAsError=true -R "../$d" "../$d/$f.lean"
done
```

## Comparisons and attribution

* [Earlier BALANCE](https://github.com/amcnamara/research-complexity/blob/7dd0aeb3ebb08e11392df2d8456c9b9c50000512/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance/squares.md) supplied the modular idea for a prescribed tolerance. Its [alternative machine](https://github.com/amcnamara/research-complexity/blob/7dd0aeb3ebb08e11392df2d8456c9b9c50000512/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance/tolerance.md) made additional sides legal. All accepts here are rescaled old accepts. The [unchanged-clock result](https://github.com/amcnamara/research-complexity/blob/849eff792ce6774bce58349cb271bc1eb1e2d469/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-threshold/result.md) uses an eventual period argument and isolates through three votes on a padded slice. Its unresolved sums of five or more areas remain a separate problem. The [canonical-history proposal](https://github.com/amcnamara/research-complexity/blob/3f61503bfbae6904c4962ea1b731b5d1e732ebdd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-canonical/canonical.md) changes a digit rule for a graph counting purpose. The present indexed bijection precedes graph compilation.
* As an easy control, suppose every old nonnegative time is accepted and apply the same scaling. Each scheduled time then gives one accepted square automatically. Congruence still excludes smaller positive deficits, and misalignment still excludes exact balance on the offset orders. The hard bit requires the specific accepted set. The [inclusive slack result](https://github.com/amcnamara/research-complexity/blob/b4173980cd93c3cbe330ade64c3b9e4a1fb37823/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-slack/result.md) permits smaller graph orders. The [sublinear minority result](https://github.com/amcnamara/research-complexity/blob/99dcd500cdd93afb29bfef609abd23738844d0ed/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-degree/review.md) requires only $o(n)$ vertices of each sign. Here each sign must be within a fixed constant of half at one prescribed order.
* For the counter idea compare [Brady, 1983, Figure 2 and equation (2)](https://gwern.net/doc/cs/cellular-automaton/1983-brady.pdf#page=5) and [Ligocki's worked induction](https://www.sligocki.com/2022/06/14/counter-induction.html). The exponential elapsed time of a binary counter is classical. The needed accounting includes reset, legal moves and the full product alphabet after synchronous composition with every old transition.
* [Dawar and Kopczyński, Definition 2.3 and Theorem 2.4](https://lmcs.episciences.org/4050/pdf#page=4) encode partial injections using bounded-degree graphs with unary predicates and an affine order transformation. [Corollary 4.2](https://lmcs.episciences.org/4050/pdf#page=11) uses residue classes for ordinary spectra. Those claims do not give a count of singleton successes on identical uncoloured edges under a two-name restriction. The [preprint, version 4](https://arxiv.org/pdf/1609.01789v4#page=4) uses the same theorem numbering.

**Priority remains open.** I compared published program results, lexical and semantic matches for clock stretching, projected headless walks and binary counters, and the cited primary evidence. The historical index reported staleness and the program vector coverage varied by query. The academic graph used S2AG CS v2 dated 2026-11-10 with citing years from 2020, arXiv 316 through 2026-12-25 and Crossref to arXiv dated 2026-07. Queries included time constructibility, Turing machine counters and bounded-degree spectra. Both directions were checked for arXiv 1609.01789 and DOI 10.23638/lmcs-13(4:6)2017, with two S2AG citing leads and no indexed references, and for Brady's DOI 10.1090/s0025-5718-1983-0689479-6, with eight S2AG citing leads and no indexed references. These searches do not establish full edition or citation coverage.

**Independent test.** Check whether some tag field grows with the elapsed time, whether the last transition can accept before reset, and whether a checked corner with no successful tail can occur at positive offset. Failure of any of these premises would change the scope of the transition.
