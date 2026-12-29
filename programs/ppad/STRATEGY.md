# What would force an efficient separator to pay?

## Start with the conclusion

Assume a single deterministic polynomial-time machine reads explicit tables and wiring and returns the forced bit. It can inspect every input bit, use any intermediate representation, and answer arbitrarily on a mixed instance. Derive a necessary property of its input-output behaviour. A concrete sufficient bridge would convert **every** such machine into a representation of cost at most a fixed polynomial in its running time and input length, and rule out every polynomial cost on one fixed family. A direct time lower bound can bypass the representation argument.

A circuit version must quantify over every Boolean completion of the promise and arbitrary sharing. A superpolynomial lower bound against unrestricted circuits suffices. A lower bound on formulas, decision trees, bounded-width diagrams, proof degree or communication must include its missing conversion. Report all size parameters in the description length. Exponential cost in a parameter logarithmic in that length may be polynomial.

## Two competing explanations

**Cancellation could be necessary.** Try to separate red and blue descriptions by a signed functional supported entirely on promised inputs. Starting from the [reviewed unary bound](STATE.md), identify what happens to each source term under a change of input. Bound the weight or number of terms contributed by one physical gate, including at reconvergence. Show why the same construction cannot simply encode the desired answer at unit cost.

**Cancellation could be avoidable.** Compare the parity and signed formulas in [the controls](CONTROL.md). Test an implementation that discards endpoints in pairs, an alternative Boolean completion, and a circuit that shares a single global predicate. Seek an explicit separation between the cost of computing the decision and the proposed necessary statistic. Success eliminates a proposed bridge even if the main question remains open.

## Transfer requirements

For any comparison fix the following before interpreting the bound.

1. State the domain, accessible coordinates, source, promise, labels, uniformity, exact error convention and input length. Show that yes and no instances land on opposite promised sides.
2. Identify the map from a cheap target computation to a cheap source object. Price all extensions, coefficient precision, queries, storage, fan-out and preprocessing. Give the inequality with constants or exponents.
3. Test a case where a hypothesis fails. Include disjoint cycles, many endpoints with the same bit and a mixed input. Check the cost again after any relabelling or added helper.
4. State the strongest surviving consequence and the first missing implication. Separate evidence about a restricted model from a lower bound for ordinary polynomial time.

The sprint concerns unconditional complexity lower bounds for combinatorial graph families. Use synthetic instances. Keep cryptographic constructions, assumptions about primitive hardness and attacks outside scope.
