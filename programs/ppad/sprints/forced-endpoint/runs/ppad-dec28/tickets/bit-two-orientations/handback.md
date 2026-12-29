# Orienting two tests by inlining their Boolean gates

**Candidate for [uniform](../../../../../../OBLIGATIONS.md).** The [two-test question](https://github.com/amcnamara/research-complexity/blob/717bff1404b2d3980f33efe1937b91c0ca1f3e57/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-pair-advice/handback.md) for the unrestricted ordinary canonical pair remains open. This handback rules out one form of justification for the last choice. It also gives an explicit way around the lower bound on the same instances.

**Proposed use of the implementations.** Expand the actual Boolean gate equations of both programs, the verifier and printed predicates. To rule out a proposed length table, seek sparse polynomials in the witness bits that vanish on all valid answers but collectively detect every tuple yielding the predicted replies. With no support limit such a certificate exists exactly when at least one prediction is unattainable. Count only the distinct monomials in the final certificate, granting arbitrary prior inspection and reorganization. Intermediate gates need not be expanded in any prescribed order. If the certificate cannot be produced with polynomially many final monomials, charging additional work cannot help that method.

## Decision by scope

* **Ordinary explicit family.** The [ranked graph](orientation.md#an-ordinary-graph-with-many-actual-answers) has as its answers every tuple of nonexceptional names. Its exponentially many witnesses are explicit in the sense that ordinary printed circuits test them. No witness set or verifier is hidden. Two fixed test procedures work for every predicate in the family. The second takes a majority on a polynomial list deliberately containing an exceptional name in the first slot. A membership query immediately reveals the wrong choice to a reader of the graph. Yet even that query needs a large certificate in this model.
* **Choice of query and sharing.** [The affine bound](affine.md) applies to **every** predicate that catches the wrong bit, including arbitrary circuits incorporating the two tests. [The transcript bound](orientation.md#a-single-certificate-can-cover-a-whole-transcript) permits certificates combining many such queries, arbitrary products across queries, term reuse and arbitrary invertible binary affine changes within each joint query. With $r$ queries and ambiguous length $M$, the support must be at least

```math
\frac{2^{\lceil\log_2(M+2)\rceil^2/4}}{rM((256M)^2+1)} .
```

This is superpolynomial in $M$ for each fixed polynomial budget on $r$. Each distinct query keeps its own witness. Every attained prediction can be fixed at an actual answer, even if other mixed predicates on the same graph need different answers. The proof targets a table choice differing from the true one **only** at the length in question. All other lengths may be supplied correctly.

* **All explicit inputs at once.** The [full-menu application](orientation.md#two-tests-and-a-full-domain-quantifier) has an important logical qualification. If a uniform separator exists, it extends the explicit family to a full pair of test programs by serving both on all other descriptions. If a full menu exists and no uniform separator exists, the universal polynomial-time calibration proposal already fails. Hence, assuming there is at least one full menu, no universal polynomial-time orientation by these certificates is possible. The unconditional part constructs the ordinary family and proves its certificate cost. There is no assertion of unconditional existence of a full menu.
* **Layout budget.** [Changing layouts](layouts.md) gives a variant for any prescribed polynomial number of layouts in the slot width, with the exponent fixed before constructing the tests. Small groups of failed requests may even mix all their bits. Conversely a single auxiliary query with a known all-ones answer supplies every complement by an invertible linear change mixing that correct query with the target. One polynomial-size certificate then suffices on the very example above. This is a substantive restriction on (3).
* **Clocks and self-reference.** [Joint printing](printing.md) includes a test of copying a variable-input run. A mixed frame with parity on an ignored payload forces $`\Omega(m\log m)`$ printed bits for a preserved test output in the specified encoding. This prevents universal same-length inclusion at length $m$. A fixed evaluation, special filling, different encoding or optimized joint predicate can evade that count. Ordinary Boolean gate tables do permit symbolic substitution. Exact extraction of even the top coefficient of a general oracle gate would need all its values. The symbolic step therefore goes beyond bare relativizing composition.

**Next decision.** A promising test would allow fresh computed wires, including the correct auxiliary query above, at their actual shared circuit price. It would have to control all choices of the predicate and the verifier's internal representation, or use the implementations in some other nonrelativizing way. The terminal support count alone loses that information. This ticket does not supply an advice-free decision procedure on the full domain, a bound on unrestricted circuits or a result against exact triples. The earlier [exact-three deduction](https://github.com/amcnamara/research-complexity/blob/2a785879b4886536b4a8fb0e5a8c6d88a24d0985/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/reports/2026-12-29-060248-alignment.md#a-uniform-consequence-for-triples) has a separate verifiable-list hypothesis.

## Verification

From this directory run `bash replay.sh` and `python3 -B checks.py`. [Corner.lean](Corner.lean) verifies the product bound at the all-zero point and the transfer from a low density on a restricted subcube to the number of monomials before restriction. The [formal scope and axioms](orientation.md#checked-part-of-the-bound) specify the remaining assumptions. The sampling, rank and clock arguments and full-menu application are written proofs. No independent verdict is claimed.

[Finite controls](checks.py) are scaled tests. They do not build the large sample lists used by the asymptotic statement.

| Control | Result |
|---|---|
| All functions nonzero at the origin for dimension four over two elements, dimension three over three, dimension two over five | 37,642 checks of the corner bound, including 48 equalities. Removing the origin condition fails on a point indicator. |
| Every invertible four-bit binary matrix with two two-bit slots | 20,160 layouts, 645,120 projection checks. In 57,024 slot and column choices the forward minor was invertible and the inverse minor was singular. The proof selects both simultaneously. |
| An eight-bit list over the field of 64 elements | 255 nonempty parity tests. The largest absolute sign sum was 448 out of 4,096, attaining the degree estimate. |
| Small exceptional sets and one to three slots | 399 graph products, 257,115 expected answers. Both endpoint conventions gave the claimed set. |
| All Boolean readouts on two two-bit slots for a scaled example | 65,536 tables, including 65,280 mixed. Exactly 128 predictions by the second test were unattained. All four profiles appeared. |
| Numerical bounds and layout changes | 263 tail checks, four illustrative padding exponents and 60 layout estimates. Both cheap changes of coordinates matched the membership mask on 1,890 values for 133 exceptional sets. |
| Preliminary alternatives | Eight small primes passed the layer checks. The mixed frame had precisely answers $`1,2,3`$, and the test changed under every individual payload flip through length ten. |

See [the comparison record](comparison.md) for the independent prediction, source locators, prior uses and limitations of the search.
