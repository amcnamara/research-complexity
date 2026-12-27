# Verification of the positive-set argument

These checks cover [the encoding and the selector](signals.md). They use the [SOURCE shared circuit model](https://github.com/amcnamara/research-complexity/blob/c84c83f65b2f928ee26f1b5ff192483c34b193fa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source/Loss.lean) at the indicated revision. Reproduce from the root with

```sh
q=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-scale-typical
python3 -B "$q/proofs.py"
python3 -B "$q/check.py"
python3 -B "$q/repair.py"
python3 -B "$q/edits.py"
node graph/github_math.cjs "$q"/*.md
node --test graph/test_markdown_math.cjs
```

[The Lean driver](proofs.py) verifies the pinned dependency by digest and compiles in a temporary directory with the repository toolchain, trust zero, and warnings fatal. All twelve printed ticket declarations passed under Lean 4.19.0. They use at most `propext`, `Quot.sound` and `Classical.choice`.

* [Decode](Decode.lean) takes representatives correct on the positives and a separating sample of positives. `recordKeys` proves existence of an argument key per gate, recoverability of a label and both directions of the consistency check. `uniqueMatch` shows uniqueness. `decode` recovers the output set exactly. `unordered` proves that only membership of keys matters. The decoder reads labels of primary wires, constants and the output, and the representatives at the indicated labels. The full label map is a proof witness. The Lean assumptions do not require correct representatives off the positives.
* [Selector](Selector.lean) appends the selector, guard and chosen inputs to an arbitrary trace and checks the budget in `total`. The last index in this file is one less than the number of signals. The availability hypotheses on the two sequences can be met by repeating any corresponding primary or wire after the last index. The one-hot hypothesis concerns only the used indices. `preserved` compares with the baseline $`G_0\land X_A\land\neg y`$ outside the allowed region, and `probe` reads the chosen wire at a positive address.
* [EditedGraph](EditedGraph.lean) checks the cost correspondence in [the ordinary operations](edits.md). Each wire is a pair of Boolean signals indexed by a mode bit. The ordinary input predicate is instantiated with the primary wires other than that bit. An ordinary gate reads earlier wires. Each additional group reads an ordinary source and can be used any number of times. `resolveGroup` proves that in each mode a group resolves to a single ordinary source. `normalize` turns a shared trace into the two lists at equal combined size, even when a gate reads an already computed wire equal to the mode bit. `compile` performs the converse. `price` checks equivalence for outputs different from the raw mode bit. `baseCost` gives a trace of ordinary length for the original mode. The grammar permits unused groups, which can be discarded when minimizing. Identifying uses of a group with one set of pins, applying this to the address coordinates, counting constants, and the statistical estimates are hand arguments.

[Finite checks](check.py) enumerate 154,440 ordered three-gate traces on two bits and both constants. Of these, 63,454 merge argument keys. Using only the output representative fails on 76,060. Even after enforcing input and constant labels, 10,180 require the gate equations to get the set right. All traces decode correctly with the equations. This enumeration realizes 14 functions, omitting XOR and its complement. A second test constructs 2,977 distinct final blocks summed across all sixteen small payloads and reads 8,931 one-hot probes. It varies wire values away from the probes, tests the earlier portions and checks the exact arithmetic of the selector and set count on finite ranges. The [wrong-string tests](repair.md) and [two independent finite minima enumerations](price.md#finite-audit) record their own coverage.

The first-occurrence dictionary construction, sample size, enumeration of descriptions, asymptotic probabilities, choice of minimum circuits, availability of the address probes and first-crossing argument remain hand proofs. No large circuit minimum has been computed. These checks give no independent review or priority finding.
