# The weaker directed test

The full-promise ordinary bound is robust enough to improve the comparison even for witnesses which need neither ordinary correctness everywhere nor stability. Use [the parent's directed definition](https://github.com/amcnamara/research-complexity/blob/90fcafbbd474108f2c84d584852fa9257830e2a2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-guards/comparison.md#passing-the-directed-test). One DAG is tested on all rows and topological orders. If a final approximate output is wrong, the root must have changed from correct to wrong at some freezing step. Denote this minimum by $`H_N`$ for the chosen law. On a row without any local hit, the ordinary output must therefore be right.

The parent gives a bound of $`\lfloor s/(m+1)\rfloor`$ on the number of distinct hit rows off $`G\cup E`$ for a size $s$ witness. Here $G$ means all predecessor tables are zero or every successor record is nullary. The delayed operation with delay $d$ only decreases the bound, to $`\lfloor s/(d(m-1)+2)\rfloor`$. In particular, if $`s\lt 9N/4`$, there are only $`O(w)`$ exceptions outside these two sets. For all larger sizes the desired lower estimate already holds.

Both ingredients of [the ordinary proof](count.md) can avoid **any** such set of exceptions. All the following tests lie outside $G$ and $E$, since many flag records are binary on both lists with nonzero predecessor tables.

1. For each assignment to the feedback digits and each tested bit, [the differing pair](feedback.md#testing-every-assignment-of-the-second-slots) can use any noncolour dummy in $`[0,q)`$. The phase coordinate is unused in those tests. The dummy in the tested first slot distinguishes $`q-1`$ disjoint pairs. Both rows of at least one pair are unexceptional.
2. For each of the two required [parity restrictions](feedback.md#restricting-to-a-permutation), put a unary successor copy of a flag at one spare coordinate outside colour and phase in the first block, retaining zero predecessor there. No other rule reads that coordinate. Its successor bit vanishes at the source and every possible further tail, since both have all flags zero. The path and all labels are preserved. Vary the copied flag over $p$ choices, giving disjoint full cubes with the same feedback word. One cube is entirely unexceptional.

Here $`q-1`$ and $p$ both grow faster than $w$. Fix the surviving tests and cubes, which may depend on the circuit. The ordinary evaluation of the witness is correct on their union. Minimize ordinary binary size on just that union with free signs, obtaining a cost at most $s$. This step licenses the deletion of a useless constant subcircuit in [the external ancestry argument](count.md#which-paths-are-needed). There is no need to keep the approximation history when making that deletion. Nothing else in the proof of (2) tests other inputs, so $`H_N\ge(9/4-o(1))N`$. This lower bound would still hold with an order chosen separately for each row.

For the upper comparison use the [parent's equation (8)](https://github.com/amcnamara/research-complexity/blob/90fcafbbd474108f2c84d584852fa9257830e2a2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-guards/comparison.md#share-the-ors-with-all-point-corrections), which shares the exceptional-name digit ORs with a batch of point tests. Putting $`d=1`$ for the basic rule gives

```math
(9/4-o(1))N\le H_N\le C_N\le \left(1+\frac{8+o(1)}{d}\right)H_N+(2+o(1))N. \qquad (9)
```

Thus $`C_N\le(89/9+o(1))H_N`$ for the basic rule and $`C_N\le(17/9+o(1))H_N`$ for the delayed rule with $`d=\lceil\sqrt w\rceil`$. The corresponding ratio tends to one for the delayed rule on any subsequence with $`C_N/N\to\infty`$, as already follows from the parent. The directed test does not require the stable-root single-carrier constraint on $E$, so the larger coefficient in (5) is unavailable by this inference.
