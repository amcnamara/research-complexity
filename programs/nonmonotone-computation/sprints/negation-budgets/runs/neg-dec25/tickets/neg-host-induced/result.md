# HOST handback · induced expanders at every size

**Yes. Candidate for `extract`.** For every sufficiently large $n$ there is one logspace-generated simple graph on $n$ vertices with absolute bounded degree. For **every integer** $`\lceil\log_2 n\rceil\le v\le n`$ it admits disjoint sets of order exactly $v$ covering a constant fraction of the vertices, each inducing an edge expander with one common positive expansion bound. At each size the induced graphs contain isomorphic expanding spanning graphs. Different sizes can overlap arbitrarily. This is a hand theorem with finite checks and partial formal verification, pending independent review.

## What changes

The [earlier reachability obstruction](https://github.com/amcnamara/research-complexity/blob/91a860f1e557f2ba944972185c6f2ebc76a16ef6/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-nonabelian/result.md) does not extend to unrestricted induced sets. The new choices impose linear equations on the list of moves. A short walk can use moves common to many equations. It does not force the closure under all changes to the coordinates it visits.

* [Uniform expansion](gap.md) follows by averaging over a whole generating space of a finite algebra. A random shear has probability at least six sevenths of lowering the relevant leading degree. This avoids a loss depending on the number of generators.
* [Prescribed orders](words.md) use at most 25 scalar equations at each requested size. A missing marker disables long words outside one band. Within that band an equation selects several bits together. Complementary short dictionaries cancel the variation in baseline order. Long words add bounded increments of log group order.
* [The host](packing.md) pays a vertex per move at every group element and uses a bounded-degree expander on the move labels. Four such constructions suffice for the full range, including the endpoint costs. Enlarging each vertex to a bounded cluster gives exact integer sizes.
* [The edge and walk tests](reuse.md) distinguish this result from the two earlier interlaced packings. Here linearly many physical edges are used at a logarithmic number of scales each. A walk of order $`\log\log n`$ steps is sufficient and sometimes necessary to identify one dyadic size from a constant fraction of starting points.

## Separate consequence for matching

Expansion alone does not certify hardness of an individual graph. [The conversion](matching.md) adds every required bounded-length endpoint pair, applies the fixed CF separation theorem and pays for clones, paths and the final cycle embedding. It yields a separate logspace-generated connected cubic bipartite expander family at every admissible length $N=3m$, with one independent essential bit per edge. The same host works for PM and EVEN separately. For unrestricted-depth, shared, binary Boolean circuits with both gate caps on every outcome of a finite input-independent distribution and pointwise success at least $2/3$ throughout any $D$ consecutive layers through either center, the resulting bound is

```math
D=O(2^q\log_2(s+2))
```

for $s$ gates and $q$ charged NOTs, uniformly in both budgets. For example, the full cube at $`q=\lfloor(\log_2 N)/2\rfloor`$ now requires log size $`\Omega(\sqrt N)`$. The [previous comparison](https://github.com/amcnamara/research-complexity/blob/5c9a04ba3d3905f4db751036f4db1b940d21b918/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-scales/budgets.md) lost a fixed arbitrarily small power of $`\log N`$ there. The polynomial-size and zero-NOT endpoints were already covered. Independent copies at the chosen size still do the extraction. No [cover projection](https://github.com/amcnamara/research-complexity/blob/4787fef243206f16c312f5e781e131e1694ec811/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-host/cover.md) for EVEN is used.

## Review and decision

[Shears.lean](Shears.lean) checks finite mass and projection inequalities. [Weights.lean](Weights.lean) checks the subset sum coverage. [Stock.lean](Stock.lean) checks the input charge from separation, the vote cost and the all-budget implication from a stock of restrictions. All passed under Lean 4.38.0-rc2 with standard axioms only. [The finite controls](words.py) passed on 40 paired dictionaries, 768 extensions and 117 rounding trials. The group gap, word-algebra realization, graph packing, logspace generation and geometric stock remain hand proofs. The files give replay commands and external pins.

The closest operations include [Kassabov's valuation argument, Lemma 2.7](https://arxiv.org/pdf/math/0502237#page=15), [the replacement product, section 6.2](https://arxiv.org/pdf/math/0406038#page=26) and [CF's finite vote transfer](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/PackedNegations.lean#L181-L198). [Oveis Gharan and Rezaei](https://arxiv.org/abs/1511.02786) study finding a large induced expander in a given graph. Our quantifier is one host supporting many disjoint expanders at every size. [Cruz, TR26-361](https://eccc.weizmann.ac.il/report/2026/361/) extracts from an exact OR on disjoint bits. Here the separate finite AND transfer uses the same projection for all coin outcomes. Priority is unresolved.

**Next decision.** Independently check the graph theorem first, especially simultaneous parameter restrictions, short-word costs in inactive bands and uniform expansion. Then check the matching conversion on its own quantifiers. A depletion claim based solely on support size and bounded congestion already fails with one-edge routes. The broader `extract` obligation stays open. This construction does not show how to preserve a hard residual after an arbitrary first shared NOT without independent copies, and it does not move the class threshold.
