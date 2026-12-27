# Which obstruction can reach arbitrary release checks?

The [ordinary register comparison](joins.md) consumes the second register during a join. Here is a control changing **just that permission**. This gives a failure that includes unrestricted final verification, relative to the earlier shared oracle and with an enlarged competitor class. It leaves the original implication open.

## Costs

In addition to the destructive join allow a retained join on distinct registers

```math
 X_i\leftarrow X_i X_j,\qquad X_j\leftarrow X_j.
```

Count both types in the total number of joins. Use polynomial upper bounds on the raw word length as well as the path and decoder clocks. Since no bit is lost, cap length counters at one past the bound. Number the bit insertions distinctly even when their values coincide. The multiplicity of an insertion is its number of copies in the final raw word, including positions the decoder will ignore. There is no random access to a raw string during construction.

**Ordinary positive result.** A constant bound on multiplicity costs only a constant factor in registers and joins, even with arbitrary numbers of retained joins. In particular any fixed constant bound on the number of retained joins suffices. The ordinary $W$ and $C$ equivalences still hold for respectively $`O(L)`$ total joins and arbitrary joins under this restriction.

**Relative negative result.** Adopt the [charged common oracle convention](../logic-proof-cubic/relative.md) at `0680d819f24d71937e4f461a48c2f61a5ae88648`. Subject to the [earlier oracle lemma and construction](../logic-proof-onesided/relative.md) at `90abfb181bc76e009188dbe6e6b5b4f8da8e0b75`, one recursive oracle grants $`P^O(C)`$, hence $`P^O(W)`$, yet defeats the enlarged register class for **every** positive nondecreasing unbounded $f$ computable on unary $a$ in polynomial time and $`O(a^2)`$ work. This holds simultaneously under all the following restrictions.

- At most $`O(L)`$ registers and $`O(L)`$ joins in total.
- At most $`f(L)`$ retained joins and at most $`f(L)`$ copies of each inserted bit.
- No path queries, no prepending, and only one pair of registers used for retained joins. Within the custom producer only the forward decoder makes oracle calls.

The last assertion concerns polynomial-time writers, without any bound on how an unrestricted target verifies release beyond its own polynomial clock and common oracle. It does not separate proof lengths.

## Constant multiplicity

Suppose each insertion has multiplicity at most a fixed integer $K$. Guess at each step the number of future occurrences of each current **nonempty** register's contents in the final word. Follow occurrences through the actual assignments, even when the same string value occurs elsewhere. Every nonempty register has a positive count bounded by $K$, since all of its bits will travel together. Empty registers need no count. The following backward rules uniquely determine these counts.

1. Each final nonempty register has count one. Unchanged registers keep their counts. At a bit insertion the old nonempty register has the count of the new one, and the inserted bit has that count too.
2. In a destructive join each nonempty old operand has the count of the new result.
3. In a retained join the nonempty old first operand has the result count. The nonempty old second operand has the **sum** of the result count and its retained count.

The checked path verifies these equalities going forward using adjacent guesses. Represent each current nonempty register of count $q$ by $q$ physical registers. Insert each new bit separately into the required copies. In a join use disjoint copies of the second operand, consuming one per result copy. The remaining copies of a retained operand persist. Use empty registers or bookkeeping renamings for empty operands. The terminal count condition guarantees the exact same final string. At most $K$ physical joins per old join and a constant factor of extra registers suffice. No test of unknown string equality is needed. Guesses for a given path are obtained by a backwards traversal of its instruction history, in polynomial time. This also checks a host version of the multiplicity bound. If only the number of retentions is bounded by $c$, take $`K=2^c`$ since each retention at most doubles any bit count.

The [bounded-copy and copyless comparison of Filiot and Reynier, Theorem 5.2](https://pageperso.lis-lab.fr/~pierre-alain.reynier/publis/fi20.pdf#page=13) is a finite-state antecedent. Here the finite paths permit guesses of exact future demands. The quantitative point is simultaneous linear dependence on the original register and join counts with a constant multiplicity bound.

With the oracle convention, keep a squared cap on charged query cells even on the cubic path. A history check can issue the real query from the old row, checking the entire word, reply, reset and visited extents with squared space. The decoder uses its own charged queries. Both the rank simulation and the stream simulation therefore still work in this convention. In particular the positive oracle premise grants translation for the consuming models.

## Why an unbounded allowance changes the relative test

Use the same oracle and the same family of diagonal competitors $`A_i`$ as in [the pinned construction](../logic-proof-onesided/relative.md#one-varying-output-candidate-per-target). The premise used is the following precise consequence of that argument. For every clocked candidate target $`V_i`$ sound on the final oracle, the candidate $`A_i`$ restricted to $`v\le f(a)`$ is globally sound and no polynomial-time oracle writer into $`V_i`$ works for it. Here $v$ is an input field, with $`1\le v\le a`$. In the diagonal, a sufficiently large **fixed** $v$ can depend on the proposed writer clock. All such multipliers are eventually admitted. The stage argument uses the [short path lemma](../logic-proof-logcross/mixing.md#statement) at `8627d01fc3c12ba8393d468b09c9858f52a77487`. We do not assume such a defeat for any one prescribed multiplier.

Transport this candidate to the register model. At parameter $`m=2^a`$, $`a\ge5`$, let $`h=2a^2`$ and $`k=va`$. Reject all other types. Choose the prescribed multiplier, an $h$-bit row and $k$ labels of $h$ bits each. Verify $`v\le\min(a,f(a))`$ and that the old fields including the multiplier and row fit in $m$ bits with zero padding. The following operations require $a+1$ registers.

- In the first register write the multiplier and row. For each label bit choose it **once** and append its value separately to the other $a$ registers before choosing the next bit. This needs just the bit and a loop counter besides the parameters. Each of the $a$ registers now contains one entire list of $k$ labels.
- By $a-1$ destructive joins place all these lists in a single block register. Append that block to the header register with $v-1$ retained joins. Use the final permutation to put the header register followed by the block register and any empties. The raw result has the header followed by **exactly** $`av=k`$ identical lists. All repeats of one insertion have multiplicity at most $v$. Since $`L(m)\ge a`$, both claimed bounds by $`f(L)`$ hold. The total number of joins is $`a+v-2\le2L`$. The raw length is polynomial even in $a$.
- On list number $r$ the forward decoder retains label $r$ and checks its required edges to all later labels of that copy, using the actual oracle. Store the row, anchor and next label and the charged query words of $`O_i(a^2)`$ bits. Verify the header, type, number and lengths of copies. The common construction of the copies is **intrinsic**. On success print precisely the old formula querying the row's mark with variable suffix. It is a negated one-clause formula with ordered arguments and squared arity. On failure give $`\tau`$. Query bits, replies, resets, work extents, last moves, time and syntax are covered as in the original competitor.

Every output is from the old restricted candidate or the fallback. Hence this one register description is globally sound for a sound target $`V_i`$. Conversely the writer from an old supplied proof takes its fields, copies the choices into the typed polynomial path format and sends invalid cases to the empty proof. It preserves the fixed branches, failure and successful outputs exactly. A writer into $`V_i`$ for the new description would compose with this polynomial-time mapping to a writer on the old inputs. The diagonal already quantifies over this composition, including its query transcript. This is the contradiction.

This transfer is why allowing repeated **use** of growing substrings is a consequential hypothesis. Granting such use at no cost to the join elimination argument would also have to explain its failure under the charged access convention. A consuming join by itself cannot create the repeated lists in this reduction. The same oracle grants both original writer requirements.
