# Verification scope and reproduction

Run from the repository root with Python 3. Set `MATHLIB_PACKAGES` to the built Lake packages directory containing Mathlib and its dependencies. I used Lean 4.19.0 at the repository toolchain pin and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
ticket=programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-window-clock
python3 -B "$ticket/formal.py"
python3 -B "$ticket/example.py"
python3 -B "$ticket/travel.py"
node graph/github_math.cjs "$ticket"/*.md
```

## Lean

[formal.py](formal.py) builds [the earlier disjunct and deletion lemmas](../tape-window-switch/Bounds.lean) in a temporary directory and checks [Clock.lean](Clock.lean) with warnings as errors. The earlier code and the movement transitions below are from `b662246dc2d4147d957cd72e06741aca34567fe9`.

| Declaration in `WindowClock` | Conclusion | `#print axioms` |
|---|---|---|
| `splitBound` | For a replaceable member of a fixed-size class satisfying `TwoCover`, twice the step support size is at least $M$ or twice the link support size is at least $`\min(M,r^2)`$. Uses `WindowLower.count`. | `propext`, `Classical.choice`, `Quot.sound` |
| `laterBin` | Events separated by at least the positive width lie in distinct bins. | `propext` |
| `anchor` | At consecutive protected observations with an anchored first occurrence and forced immediate successors, donor identity and ordinal agree throughout. | `propext`, `Quot.sound` |
| `grids` | The sum of two cut bin indices determines both indices. | `propext`, `Classical.choice`, `Quot.sound` |
| `reuse` | Repeating a lifted slot at a different trial forces the same base address and at least $g$ trial increments. | `propext`, `Classical.choice`, `Quot.sound` |

The name `fine` in `TwoCover` is the step support and `plain` is the link support. The proof requires no refinement relation. The [record argument](records.md) supplies the hypothesis by choosing witnesses independently of the ordinary donors. The [lists](slots.md) supply the consecutive-observation hypotheses by ruling out the reference cuts. The compilation to actual steps, counting exception fractions, asymptotics, spectral input and conversion to independent clocks are hand arguments.

## Binary examples

[example.py](example.py) runs the full binary table in [the examples](examples.md), checking exact reads, writes and both ports. For width one it checks the admitting certificate with untimed cuts and separately rules out all five outsiders under each of the three possible terminal references with timed cuts. For the exclusion direction it drops all links before the terminal plateau. It checks each rule alone and both, first by equality of donor names on a common timed trajectory, then by propagating actual occurrence constraints. The latter test passes even when the donor step times are removed. The script also checks the reversals at widths 19 and 20 for step bins alone and 26 and 27 when cuts have bins too.

## Local schedule tests

[travel.py](travel.py) tests a single input plateau with four logical cells in the moving interval. It calls the [published single-cell transition](../tape-window-switch/motion.py) on the scanned logical cell and separate mark bit. The harness supplies the trial outputs, row order, shift directions, loop bounds and guard ticks. It checks every physical move of the **logical** head, the displacement and blank cells after movement, the actual marker values, tags and complete measured scans, extra visits in the gaps, equal timing and return to zero. Counts exclude computing the schedules and their counters, the binary simulation and all input work. The [cost proof](slots.md) includes these costs.

* Serial slots use the residues modulo two through seven on all 16 four-bit words. Across the 27 rows each individual active row is shared with another word. Each target and every pool of up to two other words has a separating slot, with minimum one clear row over 1,936 demands. Each path pays 312 unit shifts and 5,427 logical steps in this segment.
* Step bins use a small whole-supply test family. Drop each of four bits in turn. A different word can agree in at most one trial. For all targets and pools of three others, eight widths from one to eight, four power-of-two displacement ranges up to eight and every bin offset, all 1,048,320 demands have a private active step against the pool. This uses the physical timing and location of the active start. It tests the layout independently of the large walk's existence proof.
* For cut bins use two digits in radix four, prime three, and four two-bit coefficient strings padded with zeros. Eleven widths through 100 give 988 combinations of target and offset. A separating list with disjoint positions or cut bins exists against all other words in each case. At phase zero, 464 other-word lists could use the same location in **different** trials if there were no step labels. Their complete tag and read sequences still encode the other word. The test includes a separate check of the minimal guard gap at every offset.

These are finite tests of the indicated steps. No independent review of the full result is claimed.
