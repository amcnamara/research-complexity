# Formal scope of the auxiliary coloring calculation

[Reversals.lean](Reversals.lean) checks the algebra used for minimal bridge number in the [geometry proof](proof.md). It imports only `Std`. From the repository root run

```sh
"$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/one-filling/Reversals.lean
```

The checkout pins Lean 4.19.0. The four `#print axioms` reports were as follows.

| Theorem | Dependencies |
|---|---|
| `OneFilling.center` | `propext`, `Quot.sound` |
| `OneFilling.restored` | `propext`, `Classical.choice`, `Quot.sound` |
| `OneFilling.disjoint` | `propext`, `Quot.sound` |
| `OneFilling.merge` | `propext`, `Quot.sound` |

## Main statement

Define a slot by its **zero-based** left index and its signed exponent. It adds $h(b-a)$ to both entries of a neighboring pair $(a,b)$ for exponent $h$. The total definition leaves an out-of-range slot idle. Printed indices are all in range. Work on integer colors first, reducing componentwise by $q=2P+1$ with `red`. The paired list `caps l` repeats each entry of the integer list `l` twice.

`restored` takes any integer $P$, a prefix slot list $w$ with signed entries $e$, and two lists of indices $c,d$. The following three pieces act in sequence.

1. `front` replaces each exponent in $w$ by $4P+e$.
2. `layerWord` puts exponent $-2P$ at each index in the concatenation of $c$ and $d$.
3. `back` takes $w$ in reverse order and uses exponent $(2e-4)P$.

Assume that, on the actual prefix output, $c$ and $d$ can each be executed as a positive reversal. Precisely, tag the *auxiliary* input to each reversal in increasing order and record its successive positive unit crossings on integer colors. Every swap must have increasing incoming tags and the ending tags must be decreasing. Pass the colors unchanged between reversals, resetting the tags. These tags follow the unit crossings modulo $q$. The physical permutation of a box of even exponent is the identity. The conclusion is that the whole three-piece output agrees with `caps l` after reduction. Neither the modulus nor the input length is fixed.

## What was checked

* `exchange` proves invariance of insertion into descending tag order under the local positive move. The key identity is that reflecting twice and then changing the order of the reflections preserves the transported color when the reflecting color is also updated. `Moves.invariant` extends the identity to arbitrary crossing sequences on increasing tag pairs.
* `colors` identifies this result with a recursive reversal. `twice` computes two reversals as applying the entire ordered reflection list to every entry. `sweep_formula` expresses that action using the alternating sum. On an even list of sum zero in this alternating convention it is the identity, as used by `center`.
* `run_balance` preserves the alternating sum and length through arbitrary signed slots. `Moves.run_word` connects tagged moves to actual positive unit updates. `middle_mod` justifies the negative center powers, while `mirrored` proves the inverse effect of the suffix modulo $q$. `restored` composes these statements.
* In the printer, slots in a reflected row are read from left to right. A full reversal of slot order reads them right to left. Any adjacent reordering within one row is legal by `disjoint`. Similarly one can interleave the two middle rows so that the two powers at each index are adjacent. `merge` turns these into a single power $-4P$.

The argument that the specific two index lists $`(XY)^b`$ and $`(YX)^b`$ have the required increasing swaps and reversed endpoints is the strand walk in [the proof](proof.md). Each pair crosses exactly once, so no swap can have already reversed the order of its two tags. An ordinary induction executes those swaps on any given list of colors to supply the `Moves` witnesses. This application, the reordering of the concrete lists, the correspondence of the Python output to them, and the dihedral interpretation and topology are outside the Lean theorem. [Replay checks](checks.md) test the emitted bytes separately.
