# Full layers can have a hard union query

**No, as a candidate answer for [reuse](../../../../../../OBLIGATIONS.md).** Even for $`m=2k`$, both acceptance slices can be ORs of individual positions and the classifier on two layer members can cost $`s=O(m^4)`$, while deciding whether two independent words contain any accepted layer pair requires

```math
S_0(F)\ \ge\ 2^{\Omega(m^{1/8}/\sqrt{\log m})}
```

on an infinite sequence. This rules out a single polynomial in $`m+s`$ for the exact positive union evaluator. The lower bound allows arbitrary nonuniform redesign, depth and sharing. Inputs and constants are free. Binary AND, binary OR and unary NOT gates count once each. Even the whole increasing union function has an ordinary circuit of polynomial size.

**Effect on the sprint.** The query can be the only missed prime in a small one-NOT circuit at its minimum feasible width. In this example the total output depends on the classifier at the exact layers and has a cheap positive redesign. A second choice of parameters gives union queries with $`S_1(F)\ge 2^{\Omega(m^{1/12}/\sqrt{\log m})}`$ as well. Such a query cannot itself serve as the cheap one-NOT side of a separation at this scale. The general one-miss deletion and stability questions, unrestricted deletion of the last NOT and the adjacent-budget question remain open.

**Overlap survives.** In [the matched-point variant](rectangles.md), $`2^{n/2}`$ distinct maximal rejecting rectangles share $`\binom{n/4}{k}^2`$ ordered layer pairs, where $`m=2n^2`$ before padding. Negative tests sample the overlapping family. Both bounds and the one-miss realization survive, including when some prime products already fit the missed relation.

## How to check the counterexample

1. [Use two halves of a polynomial graph](lower.md#two-full-layers-of-observations). Each position is a point and a possible value. A pair rejects when its observations lie on one graph of degree below the layer size. A fixed member determines at most one such graph. The opposite acceptance test therefore asks for a position off that graph. The rejecting unions can be much larger than the layer pairs. Adding unrestricted fillers gives the central case by restriction.
2. [Compare the two test distributions](lower.md#a-hitting-estimate-for-mutually-exclusive-labels). A uniform low-degree polynomial supplies independent values on sufficiently few distinct points. Two labels at one point are mutually exclusive. For the centered moment in (4), isolation must be tested on points. The multiplicative weight in (5) counts exact repeated observations. Scanning tuples in both directions yields the required bound.
3. [Compress a shared DAG](lower.md#a-separator-estimate-for-shared-gates). Compress the list at every size through twice the retained width **before** dropping long terms. Bound each error once per physical gate. The conclusion (10) precludes separating sparse independent observations from complete graphs with a small positive circuit. [Two uses of (10)](lower.md#why-the-hard-query-itself-is-no-cheap-one-not-source) on a thinned and a full graph give the separate one-NOT lower bound.
4. [Substitute both witnesses](application.md#two-substitutions-on-the-same-input). The first slice supplies an enabled left proof. Taking the other slice at that proof supplies an enabled right one, even for unions from arbitrary shared gates. Thus an exact local evaluator would work in the mixed-table construction. [The forced miss and the clipping circuit](application.md#the-hard-query-occurs-at-a-forced-miss) show where that approach spends too much. The positive redesign may answer differently on large unions that the low cofactor already accepts.

**Controls.** The [suggested inequality relation](application.md#the-simpler-test-where-only-the-projected-lists-fail) at $`m=2k`$ forces every projected witness to keep all its positions, in both orientations. Even a mixture of the two lists needs exponentially many entries, but the union answer is a simple threshold calculation. Its full rejecting gap is zero. The graph examples instead give an unbounded gap and a lower bound for every positive implementation of the union query. Thus the proposed universal projection test from [the earlier handback](https://github.com/amcnamara/research-complexity/blob/ef095a7fd949fa08b3545f4cdc909b8045f247a8/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-two-labels/result.md#comparisons-and-limits) also fails. The bounded-label theorem there is unaffected.

**Next decision.** Seek independent review of (4)–(10), the padding restriction and the actual prime matrices in (12). A successor on deletion would need to exploit freedom on inputs already settled by the low cofactor or by a disabled exterior. Exact reconstruction of every missed answer, even on the actual child wires, is too strong.

## Prior results and limits of the search

* The method is Razborov approximation. Compare [Cavalar, Kumar and Rossman, version 2, Lemmas 2.10–2.11](https://arxiv.org/pdf/2012.03883v2#page=9) ([journal](https://doi.org/10.1007/s00453-022-01000-3)) on closure and short minterms, and [Cavalar et al., Theorem 3.3 and Section 4.2](https://arxiv.org/pdf/2512.19515v1#page=19) ([STOC 2026](https://doi.org/10.1145/3798129.3800911)) on spread positive inputs, sunflower bounds and binary rank tests. In the present proof the negative law need not hit any term giving competing values to a single point. Both samples used for positive error accounting can be restricted to sets without such conflicts.
* [Cavalar et al., Definition 2.2 and Theorem 2.3](https://arxiv.org/pdf/2611.23109v1#page=11) already use a centered high moment and intersection patterns. Their pseudo-independence hypothesis on the raw Boolean coordinates would require a mixture of products with positive marginals on any two labels. Two rival labels here have zero joint probability. The [bounded independence theorems and core extraction of Sheshadri, version 2, Theorems 1–2 and Corollary 3](https://arxiv.org/pdf/2608.07611v2#page=6) make the bit independence condition and the representative core argument explicit. [Theorems 4–5](https://arxiv.org/pdf/2608.07611v2#page=7) give stronger bounds for other families. Here the structural requirements are the two full layers and OR slices. The hand proof gives the needed observation bound directly.
* The table application uses [shared prime tables](https://github.com/amcnamara/research-complexity/blob/ef095a7fd949fa08b3545f4cdc909b8045f247a8/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/transfer.md#building-the-tables-once), the [selected-column substitution](https://github.com/amcnamara/research-complexity/blob/ef095a7fd949fa08b3545f4cdc909b8045f247a8/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pairs/repair.md#a-local-test-with-an-ordinary-circuit) and the [projection definition](https://github.com/amcnamara/research-complexity/blob/ef095a7fd949fa08b3545f4cdc909b8045f247a8/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-two-labels/projection.md#what-may-be-projected). The [Cslib adjacent transfer](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/NegationTransfer/Transfer.html) can attach a nonmonotone function. [Kardeş, version 1, Theorems 5.2 and 6.3](https://arxiv.org/pdf/2612.00464v1#page=10) concern fixed savings from a logarithmic allowance and a separate class premise. Neither gives a last-NOT comparison for these examples.

**Priority unresolved.** I searched the programs index, semantic retrieval with some stale local vectors, academic metadata and public sources on layer unions, approximation, bounded independence and polynomial graphs. The S2AG computer science subset is dated 2026-11-10, with citing years from 2020 and abstracts from 2018. Crossref mappings are from July 2026 and arXiv metadata extends through 2026-12-25. I sampled references and incoming citations by arXiv and publication identifiers for the first two papers, and by arXiv for the later preprints. The Sheshadri lookup also returned a different title about quintic forms. I excluded the unrelated matches. The November moment paper and Kardeş had no resolved local S2AG identifiers. I used the linked preprint versions for the theorem comparisons. No external Lean library was rebuilt. The exact lower bounds above invoke no external circuit lower bound or complexity-class premise.

## Replay and verification status

Use the repository root with Lean 4.19.0. Python imports from [the earlier controls](https://github.com/amcnamara/research-complexity/blob/ef095a7fd949fa08b3545f4cdc909b8045f247a8/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-pairs/checks.py) and the common-wire compiler were checked against `ef095a7fd949fa08b3545f4cdc909b8045f247a8`.

```sh
tickets=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets
here="$tickets/sn-layer-unions"
python3 -B -Werror "$here/layers.py"
python3 -B -Werror "$here/moments.py"
python3 -B -Werror "$here/rectangles.py"
for file in sn-layer-unions/Overlap sn-layer-unions/Cofactors sn-pairs/ProbeRepair
do
  (cd lean && lean --trust=0 -DwarningAsError=true "../$tickets/$file.lean") || exit 1
done
node graph/github_math.cjs "$here"/*.md
node --test graph/test_markdown_math.cjs
```

[Verification details](checks.md) map the two formal proofs to the hypotheses in the hand derivation and report their axioms. [Overlap.lean](Overlap.lean) checks the weighted double count over a finite pool. [Cofactors.lean](Cofactors.lean) checks the two-test contradiction given the comparison bounds and the cofactor properties. The earlier `ProbeRepair.splice` checks the two substitutions without axioms. [moments.py](moments.py) tests the moment expansion against direct enumeration, limited independence, thinning and constants. [layers.py](layers.py) checks the slice examples, the table profile and the [finite control cases](application.md#finite-checks). [rectangles.py](rectangles.py) tests maximality against both full layers of 9,180 members at eight sites. These checks are by the author. The full mathematical claims are candidates for independent review.
