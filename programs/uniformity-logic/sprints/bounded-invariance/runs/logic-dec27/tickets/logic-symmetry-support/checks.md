# Checks of the one-table transfer

The [lemma](projection.md) is a hand proof. The following controls apply to that lemma, before specializing the source to histories. The scripts use zero-based ranks internally.

```sh
d=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-support
python3 -B "$d/tables.py"
python3 -B "$d/names.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true -j1 "../$d/Columns.lean")
node graph/github_math.cjs "$d"/*.md
```

## Exhaustive tables

For two sample sources $`\exists u\,\neg\exists v\,Q(u,v)`$ let $`J_i`$ denote the genuine immediate successor of order $i$.

* **Ends** takes $`Q=J_1(u,v)\lor J_2(v,u)`$. It asks whether the last point in order one is first in order two.
* **Colour** takes one arbitrary unary $U$ and
  $`Q=(u=v\land\neg U(v))\lor(J_1(u,v)\land\neg J_2(v,u))\lor(v\lt_2 u\land U(u)\land U(v))`$.
  Thus the equal assignment, input bits on either argument, reversed contacts and a negated comparison of successor status all matter. Only the input column fits when $`m=1,2`$ under the convention of reserving the whole auxiliary block or none of it.

[tables.py](tables.py) generates the good set from actual rank lists and truth values. Separately it runs the pin checks on **every** labelled table at each size below. It compares membership for each table, verifies the labelled images are disjoint and of size $`n!`$ per canonical source model, and recovers the first point of every traversal from its successor edges. For each table it also tests whether some swap of ranks one and two changes the answer. The pair column uses twice the product of the directly enumerated true and false counts.

| Source | $n$ | Mixed | Good | Support | Ordered pairs |
|---|---:|---:|---:|---:|---:|
| Both | 1 | 0 | 0 | 0 | 0 |
| Both | 2 | 8 | 2 | 6 | 12 |
| Both | 3 | 384 | 0 | 384 | 6,144 |
| Ends | 4 | 57,344 | 24 | 57,320 | 14,135,040 |
| Colour | 4 | 57,344 | 96 | 57,248 | 14,128,128 |

At $`n=4`$ the ends test has 16,576 tables with one detecting start, 24,360 with two and 16,384 with three. The tail of the path multiplies each of these numbers of starts by six for the number of true choices of $T$ per table. Even restricting attention to rank-one swaps, the number of witnessing traversals varies.

At $`m=3`$ the test ranges over all six second orders with fixed first list and matching, and all $`2^9`$ reverse blocks for each. Exactly 2 and 20 pass respectively. At $`m=4`$ it tests valid reverse blocks and all their single-bit changes, including unallocated columns. It checks 102 and 1,980 cases respectively after removing repeats within each order. Of these 6 and 132 pass, all direct images. A change of an input bit can give another model. A further test reverses a nonconsecutive comparison on either side, creating a directed triangle while leaving the tournament test intact. A start detects each such corruption.

## Two-name and formal coverage

[names.py](names.py) writes the ends test with two argument slots. Quantification overwrites one slot and broadcasts the resulting truth value at the other. Each assignment carries the truth vector indexed by all possible $E$ at that size. The input path uses the designated start and an increasing tail. The only read is the test for a missing predecessor. The result is closed and agrees with the set version for every start of every table through four points, including 262,144 table and start combinations at four.

[Columns.lean](Columns.lean) was checked with Lean 4.19.0 and `Std`. The following are the axiom reports.

| Declaration | Statement covered | Axioms |
|---|---|---|
| `nextPoint` | A singleton pin suffices for the immediate successor test. Apply to the reversed order for predecessors. | `propext`, `Quot.sound` |
| `allPins` | With a single-valued surjection, the transitivity tests on the mates are equivalent to transitivity. | None |
| `witnesses` | A total matching relation permits existential quantification by pairs for a test already interpreted on the first coordinate. | None |
| `Test.lookup` | Looking up the first quantified occurrence with correct columns gives the value of the formula. | `propext` |
| `Test.unique` | The equations over all pins hold exactly for the intended occurrence-indexed bits. | `propext`, `Quot.sound` |

The abstract syntax covers atoms with supplied binary semantics, conjunction, negation and existential binding of either name. A closed subformula simply ignores its remaining argument. The file assumes the decoded relation and atomic interpretations. Deriving them from the input bits, generating the literal two-name macros, enumerating labels, the clock and complexity conclusions remain hand arguments. Neither the finite controls nor Lean certify the entire reduction.
