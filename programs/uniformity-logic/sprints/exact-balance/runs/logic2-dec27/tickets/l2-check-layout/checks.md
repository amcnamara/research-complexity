# Independent checks of framing and exact timing

These checks target the [published CLOCK layout](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md) at `bab9e693be0929557b1865c31e2ba1d4125ccc46`. All six pinned files, including the result, matched their recorded digests via `git show`.

## Reproduce

From the checkout root with Python 3 and the repository's Lean 4.19.0 toolchain, run

```sh
set -eo pipefail
rev=bab9e693be0929557b1865c31e2ba1d4125ccc46
src=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-layout
git show "$rev:$src/controls.py" | python3 -B -
git show "$rev:$src/Encoding.lean" | (cd lean && "$HOME/.elan/bin/lean" --trust=0 -j1 -DwarningAsError=true --stdin)
python3 -B "$here/audit.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -j1 -DwarningAsError=true --stdin < "../$here/Relay.lean")
```

The pinned fixtures reported 16 malformed inputs, 2,047 short words and 12,282 framed round trips. The independent [control script](audit.py) printed

```text
table strings, legal, extra malformed (131071, 121, 8)
supplied traces 125
timer instances, joint ticks (73, 82166)
```

## What could have failed

**An early state check could admit malformed input.** I loaded the pinned fixture parser and trace checker after checking the source digest. The expected short table set was generated independently from the field lengths. For zero rows, $`q+k+r+4\le16`$ and the three lower bounds leave seven units of slack, giving $`\binom{10}{3}=120`$ choices. One row requires at least two states, eleven header bits and five row bits. Equality forces every row field to be zero. The row is syntactically valid and its left move is illegal on the initial configuration. Two rows cannot fit. The pinned parser agreed on every table string of length at most 16 wrapped with word `00` and no extra ones. Every accepted frame failed after appending `1110`.

Further fixtures challenge the initial accept with a missing row, an outgoing instruction, an extra field, a broken header, a missing or incomplete word and a bad deadline. The supplied paths check duplicated rows, a prohibited exit of the second tape despite a legal first tape, reads after simultaneous writes, an empty word and accepting on the second versus third transition when the budget is two. The script supplies valid row indices. It does not enumerate histories or decide the language.

**A carry could be delayed by a tick.** The control records the setup head and the two actual delimiter positions. It snapshots all timer heads before each simultaneous move and compares the resulting positions and directions with a reflected walk. Let $`B=j+2`$ and number timers from zero. After $n$ test ticks define

```math
z_i=\lfloor n/B^i\rfloor\bmod(2B),\qquad
x_i=\min(z_i,2B-1-z_i).
```

The expected direction is right for $`z_i\lt B`$. The repeated endpoints account for the tick spent reversing in place. The sample includes $`j=1`$, powers of two through 64, and their positive neighbors, with depths from one through five in the sample as a whole. Synthetic held bits include a success a tick early, a success on the last tick, a later success and an early rejection. The gate sees the old bits. A result first written on the terminal tick would be too late. For $`j=1,d=2`$ the correct full duration is 14. Relaying on arrival would give 9, and charging a separate halt would give 15. These are timing controls with illustrative parameters.

## Formal boundary

[Relay.lean](Relay.lean) uses only Std. For a rightward head at position $x$ put $`a=x`$, and for a leftward head put $`a=j+1-x`$. The value of a list of heads is $`\sum_i a_i B^i`$. The proof derives the digit update from positions, directions and the two endpoint comparisons.

* `unary_split`, `frame_split`, `unique` and `suffix_zero` show that two unary length fields and a trailing string of ones cannot be repartitioned, including after a zero and an arbitrary continuation have been appended.
* `one` checks head bounds, excludes subtraction at zero and proves the two effects on the digit. `bounded`, `step` and `before` prove the range, synchronous update and value after every proper prefix of ticks. A final relay requires the old value to be $`B^d-1`$. Without a relay the value increases by one.
* `gate` and `exists_final` give the first and only final relay up to the prescribed stop. `charged` includes the five setup costs and proves that a bit stored strictly before the end is already available. The recursive definition of `tick` describes the simultaneous update of a fixed tuple. It is a mathematical description, with the finite joint table justified by hand.

The eleven independent axiom checks and seven in the parent's `Encoding.lean` reported only subsets of `propext`, `Classical.choice` and `Quot.sound`, with zero trust and warnings as errors. The parent covers sentinel separation, timer margin, conditional recovery and bit lengths including composition. Its reduction takes both exact image equalities as inputs.

The formal results do not build the setup table, parse arbitrary machine rows, verify a universal machine implementation, prove its runtime, or implement the graph compiler. Setup, simulation, product control, class bounds and transfer from the assumed compiler are hand arguments. No graph search or independent verification of the compiler was undertaken here.
