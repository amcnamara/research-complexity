# Where the modular example loses the unary premise

Use the [same formula and notation](modular.md) as in `ed26680a21ba3e934504adf667f4a8c3116521d6`. Two consequences pinpoint the loss for the receiving test.

## Every nonbasic order is one

[UNARY's conversion](../ge-unary/conversion.md) at `687def1de032af7963a4922f810d037e20fb9f50` uses a nonsingular row restriction $R$ of a column basis. It controls both the individual orders of the other columns modulo the integer basis lattice and the maximum absolute row sum of $`R^{-1}`$. Consider the full axiom list at degree $w$.

* every column basis expresses every omitted column with entries in $`\{-1,0,1\}`$, so all individual orders are one,
* a full-rank row and column minor has determinant of absolute value one,
* **every** such basis and nonsingular row restriction satisfies
```math
\max_j\sum_\ell |(R^{-1})_{j\ell}|
\ \ge\ \|R^{-1}\mathbf1\|_\infty
\ \ge\ \frac{1+2^m}{3}.
```

**Proof.** First use the unsplit parent indicators as columns. For each register parent pick a base point of its own special row with exactly its prescribed word. This is possible since the other three registers and tag have independent nonempty fibers. Among parents in this layer only the chosen parent fires. The only other parents firing belong to the preceding layer. Append every filler point, and put the filler columns last. The resulting square submatrix is lower triangular with diagonal one.

After private completion the only dependencies are the individual differences of the two partitions. Indeed, fix a base point of one parent. Varying just one of its private blocks in a zero combination forces all coefficients on that block to be equal. Now collapse the blocks. Independence of the parents forces the two coefficients for each parent to sum to zero. The dependencies have disjoint supports, so every basis omits precisely one column per parent, with the stated coordinates.

For the determinant, omit the zero pattern of every second block. Extend the selected base rows by zero private bits. For each parent, using its own selected row, add one row for each nonzero pattern in each block by changing just that block. Subtract the unmodified row. This isolates the nonzero pattern column in the second block, and the nonzero pattern minus the zero pattern in the first. The original rows see only first-block zero patterns. Ordering the other columns and difference rows correspondingly gives a triangular block matrix with determinant one.

Finally every basis representation of one has constant coefficients within each block when omitted coefficients are set to zero, by the same variation argument. One block per parent therefore vanishes, leaving the full parent weight on the other. The parent weights are unique and the last register parents have weight $`c_m=(1+2^m)/3`$. Restricting to any invertible row set recovers precisely that representation. This proves the inequalities. Thus removing the inverse bound from the UNARY test fails even for a support with a unimodular minor and disjoint integral dependencies with unit entries. No assertion of total unimodularity is made.

## The terminal cost also changes at the tag width

Use [Göös et al., Definition 5](https://arxiv.org/pdf/2205.02168v3#page=28) and [Alekseev–Gaevoy, Definitions 9, 17–20](https://doi.org/10.4230/LIPIcs.ITCS.2026.8). Ordinary reversible Resolution needs only $O(n)$ split or merge operations at width $w$. With terminals, even allowing a returned catalyst, width below $w+k$ requires at least
```math
2^{w-k}\,\frac{2(1+2^m)}{3}
```
combined initial and terminal nonempty clause occurrences after removing the catalyst. At width $w+k$ there is a construction without catalysts in $O(nm)$ operations.

**Lower bound.** Sum the indicators of the falsified clauses on the board. Each split or merge preserves the sum, and excluded middle contributes zero. Cancel the catalyst and subtract remaining terminal weakenings from starting axioms. The result is an exact signed identity of degree at most the width. The [row argument](modular.md) applies. If multiple copies of the empty clause were allowed, the lower bound scales with their count. Under rule-based size accounting cancel untouched occurrences too. The remaining endpoint difference in absolute multiplicity is bounded by the number of premise and conclusion occurrences.

**Construction.** Start from all clauses of the first block of each parent, including fillers. Without terminals, merge private completions to each parent, split to base points, and merge one copy of every point into the empty clause. Leave any surplus. The total number of leaves used in these operations is $O(n)$, by the parent counts and bounded overlap.

For terminals, **before merging any register pads**, split each starting register clause on all $k$ tag bits. Park the wrong-parity leaves as final weakenings of their own starting clauses. For each matching tag word, merge private completions and then split to base points. Merge filler completions to their points as before. Each special point now occurs exactly once. Each nonspecial point occurs at least once from its filler. Keep one copy per point to merge to the empty clause. Split every surplus point on the private bit of its first filler block. These two leaves are the actual filler clauses, hence legal terminals. This never uses Copy. Every parked clause is legal even when the first split tree creates exponentially many leaves in $k$. There are $`2^k=m+1`$ per starting register clause. Matching tag words partition a subset of each parent's points. Thus there are $O(nm)$ operations, at most $O(nm)$ clauses on any board, and $`O((nm)^2)`$ summed board cardinality. The direct representation of rule inputs and outputs uses $O(nmw\log n)$ bits.

This is a hand derivation. The point-count check in [check.py](check.py) verifies the tag selection and required filler correction for the tested labels. It does not generate reversible proofs. The same $F$ has small Resolution, nonterminal reversible proofs, modular proofs and binary NS at $w$. Thus the [terminal theorem](conversion.md) cannot be strengthened by substituting those premises and requiring a width loss smaller than $k$ on these instances. Its actual $O(w)$ width allowance accommodates the construction.
