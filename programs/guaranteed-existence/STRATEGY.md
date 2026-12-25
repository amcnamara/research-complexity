# Compare proof costs on the same relation

## A certificate ledger

Work modulo Boolean evaluation on all assignments. Let a column be the indicator of a specified violated axiom multiplied by a conjunction of literals. Include both polarities and every consistent weakening. Distinguish equality to one from a cover inequality. For the same identity record the field, permitted monomials, degree, number of distinct columns, largest coefficient, binary description length, total absolute coefficient sum and conversion time. Keep extension variables and dynamic inferences explicit.

**A useful positive control.** If the incidence columns of a supplied integer identity have full column rank and a square full-rank row minor with all cofactors bounded by $B$, then each coefficient has magnitude at most $kB$ on $k$ columns. Restrict to those rows, apply Cramer's rule with a column of ones, and use the nonzero integer determinant. Unary expansion costs at most $k^2B$ copies without increasing degree. This is an elementary sufficient condition. The cost of locating a minor, large cofactors, and rank-deficient supports remain separate. Total unimodularity is enough here. An arbitrary zero-one matrix need not satisfy it.

## A negative test

For a candidate lower bound produce a rational signed functional with a large objective and an absolute bound on **every** column, or an exact structural proof of those inequalities. Check small cases by direct expansion. Include a counterexample to each discarded set of constraints. A dual feasible only for low degree is evidence only for that degree. Symmetry reduction needs the correct orbit multiplicities. Restricting real coefficients to integers only strengthens a lower bound.

## A transfer test

Write the search relation, the allowed oracle answers, the witness decoder and the input length on both sides. Check all valid outputs. Quantify over the object a lower bound actually rules out. To infer a circuit lower bound from a proof lower bound one needs a cheap map **from a hypothetical small circuit to a proof**. A map in the reverse direction alone does not do it. Preserve the same assignment throughout. For a communication lift specify the partition, gadget alphabet and overhead in bits. Separate implicit existence from the cost of producing a proof.
