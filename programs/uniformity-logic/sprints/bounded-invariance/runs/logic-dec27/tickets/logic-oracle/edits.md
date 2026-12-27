# A single change tests the oracle quantifier

The [length construction](length.md) supplies an adverse case for replacing oracle gates by ordinary formulas. Keep all query lengths available here. Change just one requirement by asking for the **same** machine to be correct across a family of oracles. The family has an infinite polynomial hierarchy, a bounded inspector and p-optimal translation at each individual oracle.

## The test

Take the constructed $B$. Choose an index $r$ of a machine always answering “not invariant”. Its trial is never true, so no marker is ever set in column $r$. For each $`n\ge r+4`$ write

```math
W_n=\{10\,1^r0\,x:x\in\{0,1\}^{n-r-3}\}.
```

Use the family consisting of $B$ and $`B_w=B\mathbin{\triangle}\{w\}`$ for every $w$ in any $`W_n`$. **Do not regenerate the summaries after an edit.** With membership oracle $D$ in this family, consider two questions.

1. Is $`E_r`$ invariant through $n$?
2. Is the circuit $`x\mapsto\neg D(10\,1^r0\,x)`$ valid on all inputs of length $`n-r-3`$?

At $B$ both answers are yes. Flipping any one word in $`W_n`$ changes both answers to no. The circuit has polynomial encoding length in $n$, with the constant bits and query wires explicit.

A deterministic machine correct on the family must, on the run at $B$, query every one of those $`2^{n-r-3}`$ words. An omitted word could be flipped without changing the transcript, by induction on the next step. This holds with arbitrary longer queries and even if the computation can additionally ask fixed, oracle-independent questions. In particular a common preprocessor producing an ordinary propositional formula whose tautologicity answers question 2 has the same lower bound. Its output string would otherwise be identical with opposite required truth values.

## Why the individual guarantees survive

For each fixed $w$, simulating either oracle with the other takes one query per original query and complements the answer at $w$ only. Comparison and query writes cost polynomial time. This preserves every hierarchy level. For inspection, compile the supplied evaluator into one for $B$ which implements this correction and enforces the original clock on simulated steps. The new polynomial clock includes the comparison overhead. Its description is independent of $n$. Simulate the checker for $B$ with the reverse correction. The query lengths are preserved in both simulations, including the vertex cap when imposed.

For translation let $P$ be the system for $`L_B`$ from [the longer-query construction](length.md#where-the-information-is-stored). Build a polynomial-time injective map $`T_w`$ from well-formed circuits for $`B_w`$ to circuits for $B$. At every oracle gate complement the reply precisely when its ordered input equals $w$. This preserves truth under every assignment, including at dependent gates. Make the map polynomial-time invertible on its image by adjoining the original circuit bits as syntax. For instance, conjoin the transformed circuit with a left-associated OR starting at constant one and appending one constant per source bit. Use ordered children, a fresh chain and a fixed serialization. Peel the chain, parse the source and re-encode to check the image.

A system for $`L_{B_w}`$ runs $P$ with reverse correction, decodes its output if in the image of $`T_w`$ and otherwise outputs a fixed tautology. Truth preservation and surjectivity of $P$ give exactly the required range. For any competing $G$ for $`L_{B_w}`$, make a competitor for $`L_B`$ that outputs $`T_w(G(x))`$ on $`0x`$ with corrected oracle access and runs $P$ on the other branch to cover its full range. Map the empty input to a fixed tautology. Apply the query-free translator into $P$ to $`0x`$. Decoding now returns $G(x)$, again with no query by the translator.

Thus even single changes distinguish the two quantifier orders. Individual machines can depend on the exceptional word. The transcript argument excludes a common efficient machine receiving only query access to which oracle was chosen. It gives no lower bound on an ordinary-formula reduction tailored to one fixed oracle. This is a hand deduction, separate from the [Lean diagonal](Diagonal.lean).
