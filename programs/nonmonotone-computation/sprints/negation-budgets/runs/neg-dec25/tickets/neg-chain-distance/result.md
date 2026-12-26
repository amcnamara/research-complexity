# A polynomial boundary price is unnecessary for one-NOT elimination

**Candidate for [reuse](../../../../../../OBLIGATIONS.md).** The answer to the necessity question is **no**. I expected failure because the two faces of one input can favor opposite boundary directions. The main risk was that one increasing replacement could approximate both faces cheaply. The count below allows every increasing replacement, with no complexity cap.

Use $n$ independent bits, a single output and exact nonuniform binary AND and OR circuits with one shared NOT of $G$. Charge every gate, including the NOT and the computation of $G$, in $s$. Wires, constants and inputs are free. The output must be increasing on the entire cube. The positive rewrite allows unrestricted sharing, depth and redesign.

## Exact separation

Let $`u,v`$ count minimal ones and maximal zeros and let $t$ be the larger directed disagreement height, counting words on strict chains. [BAND's sufficiency result](https://github.com/amcnamara/research-complexity/blob/91cd5d49f310852509ec2cf114773a01badf3f6b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-distance/transfer.md) bounds positive size by $`3sP(G)`$. For every sufficiently large $n$ the [self-dual example](switch.md) has

```math
P(G)=\min_{H\ \mathrm{increasing}}
\left(1+\min(u(H),v(H))\right)\sum_{j=0}^{t(G,H)}\binom nj
=1+M+S=2^{n-o(n)}.
```

The selector requires a majority in every block on the zero face and in at least one block on the one face. The blocks are disjoint and odd in size. Here $M$ is the product of their central binomial coefficients and $S$ their sum. Every bit matters. The [level count](price.md) proves that only $`H=G`$ attains the minimum. This achieves the largest possible limiting exponential rate. Equation (8) of the same BAND proof gives $`R(G)\ge 2\sqrt{P(G)}-1`$, so its additive cover cost is also exponential here.

Yet **every** compatible source has positive size at most $`(2S+1)s-1=O(n^2s)`$. The [backward sweep](sweep.md) uses one frozen branch copy per rule plus a default, even with arbitrary alternation of positive acceptance tests and negative rejection tests. The [source control](switch.md#both-consumers-can-matter) needs both consumers of the NOT. Dropping total monotonicity can produce individually increasing faces with a decrease across them.

## What remains after changing the price

* Allowing each coordinate face its own optimized price and covering fractionally still costs $`2^{n/2-o(n)}`$ on [two banks of majorities](cover.md). This strengthens the earlier pair count. The mixed identity is shared with that example.
* Even replacing the boundary by arbitrary real-weighted conjunctions and paying just the maximum of the two costs leaves a [fractional lower bound](parity.md) of $`(3/2)^m`$ at $`n=3m+1`$. All compatible sources admit positive size at most $`(n+3)s`$. This rules out necessity even for ordinary decision lists. The [comparison](parity.md#a-stronger-adverse-test) distinguishes the concurrent read-once example.

**Decision.** Retain the price as a sufficient test. The lower bounds concern representation costs alone. The parity guard meets [the stronger composition hypotheses](parity.md#compatibility-with-composition) on arbitrary replies, so comparison with such positive circuits remains useful. General one-NOT elimination and lower bounds under arbitrary redesign stay open.

[Checks and comparisons](checks.md) separate the hand proofs, Lean lemmas, finite replays and prior results. Priority and independent review remain open.
