# Which proofs does the threshold-circuit theorem cover?

**Decision.** The inference fails at the input quantifier. Knowing that a proof is valid in threshold Frege does not establish that it satisfies the Resolution hypothesis.

## Printed scope

Arteche, de Rezende, Khaniki and Risse, [*The Proof Analysis Problem for Constant-Depth Frege*, arXiv:2611.08305v1](https://arxiv.org/abs/2611.08305v1) (5 November 2026), place the two restrictions on different objects.

- [Theorem 3.7](https://arxiv.org/pdf/2611.08305v1#page=30) quantifies over satisfiable CNFs $`\varphi`$ on $`n\ge n_0`$ variables, $`s\ge n^2`$, and every **Resolution refutation** $`\pi`$ of $`\mathrm{Ref}_s(\varphi)`$. This last qualification restricts the proof supplied as input.
- [Theorem 3.8](https://arxiv.org/pdf/2611.08305v1#page=32) retains the problem for Resolution with $`s\ge n^2`$. Its P-uniformity, polynomial size, constant depth, multiple outputs and threshold gates describe the circuits. [Theorem 1.1](https://arxiv.org/pdf/2611.08305v1#page=5) is the informal statement.

## First failed inference

Fix the other hypotheses and the circuit family. Write $R$ for the permitted Resolution refutations and $G$ for the opaque guarantee. To apply $`\forall \pi\in R,\ G(\pi)`$ to a particular proof, that very proof must belong to $R$. Proving the same end statement does not establish membership.

A Resolution line is a clause, a disjunction of literals. Each line must also be an allowed initial clause or follow by a permitted Resolution rule. Threshold Frege has its own axioms and rules for formula lines. In the abstract syntax test, suppose a threshold-Frege proof contains the line $`\mathrm{Maj}(x,y,z)`$ on three distinct atoms. The outermost connective is majority, so the line as written is neither a literal nor a disjunction of literals. The proof fails the clause requirement before any rule check. The circuit specification leaves that requirement unchanged.

The [sprint brief](../../../../SPRINT.md) already flags this distinction at revision `bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699`. This statement-only audit makes no priority claim. The example concerns syntax alone and leaves open both the form of any particular printed proof and the truth of an analogous theorem for threshold Frege. The source proof was taken as opaque. There was no computation or formal verification.
