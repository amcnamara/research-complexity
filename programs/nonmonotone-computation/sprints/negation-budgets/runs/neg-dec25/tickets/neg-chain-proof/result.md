# Where proof tables overprice one negation

**Candidate for [reuse](../../../../../../OBLIGATIONS.md).** Keep [the proof-table transfer](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/transfer.md) as a sufficient test. Reordering all products, mixing orders by ORs and sharing arbitrary decomposable subcircuits still leave an exponential gap to the optimum positive answer. With unrestricted producer and language changes a linear certificate exists on the same family, even keeping the producer function fixed.

## One paid source

For every sufficiently large $n$, take the union of [two spanning paths](cut.md#linear-source-lengths-and-costs) on $n$ vertices with at least $`n/20`$ edges across each balanced cut. The maximum degree is at most four. Use $`N=2n`$ independent ports, two per vertex. Let $D$ require every vertex occupied, $C$ detect a double occupancy, and $G$ detect an edge with both one-ports present. The source $`D\land(C\lor\neg G)`$ costs $`4n+2|E|-1`$ binary gates including the guard and one additional NOT. Replacing the complemented guard by the conjunction of the zero-port clauses for all edges works on the full cube at the same binary cost. For two consumers of the signal $`q=\neg G`$, replace its occurrence by $`(q\land z_v)\lor(q\land o_v)`$ inside the source. This adds three gates and keeps both cofactors. The empty and singleton $`\{v\}`$ orientations each need a different consumer.

## Which redesigns help?

* [Gate cuts](cut.md) give $`bw\ge(17/16)^{n/80}`$ for every producer of size $b$ and mixed table width $w$ with the default support test, assuming soundness and positive pivot coverage. For any sound covering language the same bound holds under syntactic decomposability. Allowing even $`2^{-16}n`$ shared labels across one balanced cut in one proof per maximal independent orientation still gives exponential cost. Missing products can be priced at zero for these lower bounds.
* [One context](exceptions.md) explains what any subexponential description must permit. At a single gate with one fixed context the language accepts exponentially many distinct supports, each with linearly many double occupancies **and** linearly many violated edges.
* [Two reads](twice.md) suffice for width one, zero misses and linear gates with the exact cofactor $D$ and acceptance by answer value on the support. Even [one common label per product](escape.md) suffices when repeats can accumulate. [Disjoint essential inputs](reads.md) restore the obstruction for support languages on the cofactor, while proof tags bypass it.
* For the total answer itself, [positive read one](reads.md#a-consequence-for-the-answer-itself) requires $`2^{\Omega(N)}`$ gates. Syntactic read two costs $`10n-3`$. The dual has linear syntactic read-one size.

I predicted the decomposable obstruction before reading the transfer. Counting rectangles directly avoids having to preserve decomposability through table repairs. [Checks and attribution](checks.md) separate the earlier single-tree test, path construction, literature, finite replays and partial Lean proofs. Priority and independent verification remain open.

**Decision.** Test any proposed necessary condition against the two-read producer and the exceptions it accepts. With completely free tags one can insert an existing positive answer as a branch. The general cost of removing a shared NOT remains open.
