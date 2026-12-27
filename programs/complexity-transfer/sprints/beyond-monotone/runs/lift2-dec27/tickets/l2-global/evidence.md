# GLOBAL handback and replay

## What changed for the circuit obligation

The [two-block restriction](projection.md) keeps at most the original binary gate count at one NOT. The [stronger identity](span.md) says the answer on the projected cube is an exact disjunction of total binary span predicates. The lower bound is conditional on the stated fixed-alphabet lifting and rational degree results, plus the minor theorem for arbitrary hosts. The same-host comparison follows from pricing the row DNF. In terms of supplied size $s$, its price is $`(s+1)^{O_{\alpha,\Delta}(\log\log(s+4))}`$ for all the expanders in (1), since (1) implies $`\log v=O_{\alpha,\Delta}(\log\log(s+4))`$. It is polynomial on the four-regular examples (5). No efficiency for finding the minor, the chosen slice or a minimum circuit is assumed.

The pre-comparison prediction was that a global producer would still leave a superpolynomial cost. The initial meet and join test fails to choose a continuation, even on a full product that is expensive by itself. See [the actual circuit and product](span.md#a-costly-reverse-region-can-occur-in-an-actual-circuit). The useful change was to make two instances coexist in one projected word.

Count the all-host exponent once. The [supervisor's packing argument](https://github.com/amcnamara/research-complexity/blob/dbcffb5f0ed855d9d5763413ebbcb9ba0c6f4892/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/packing.md) uses successively chosen rows and a comparison on the NOT outputs. That route handles different connected subgraphs. This route embeds an entire product of identical span predicates simultaneously. I saw the supervisor argument after submitting [the first proof](https://github.com/amcnamara/research-complexity/blob/60de8f6c624eb7fd450db1a1a07b83c8b1d8a19e/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-global/projection.md) for delivery. This ticket supplies no independent verdict.

The next distinction for a review is whether an arbitrary host's *own* monotone complexity is polynomial in its one-NOT complexity. Either a stronger extraction on that host or a linear lower exponent for all hosts would suffice. A construction allowed to choose the graph does not resolve that distinction. The one-NOT superpolynomial test is already positive under the stated premises. Larger negation allowances beyond (3) and unrestricted computation remain separate.

## Mechanical coverage

[Restriction.lean](Restriction.lean) checks the one-NOT extraction for arbitrary length, port projection and disjoint OR promise, with zero in the negative set. A bank gives the wire functions available so far. A binary step appends one function, retaining all earlier functions. The cut input is free. The program must still supply the producer, independent of that cut input, in the same bank as the output. Every original circuit with one physical NOT has such a representation by cutting all of its outgoing wires simultaneously and reading the remaining gates in topological order. Equal functions can use any available representative when translating a bank back into gates. These two representation arguments are by hand. The Lean theorem `extract` preserves the step count exactly, allowing unused wires.

[Trees.lean](Trees.lean) checks the span-to-certificates part of (4) over $`\mathbb F_2`$. Leaves of a coordinate tree name the source ports using that coordinate. A selected center sends its bit on **all** its occurrences. At a fork the two child values sum to the parent demand. Degree-two leaf vertices carry the same bit on their two edges. Join the two data roots with a virtual zero-demand fork, equivalent to equality on their link. Group the charge tree by block, each block appearing once in the upper tree. A positive block supplies demand one there and other blocks supply zero. Replacing disabled vectors by zero gives the same span. The proof of `negative` uses a functional on the quotient by that span, normalized to take value one at the target. The `treeVertex` calculation checks the common-label parity condition.

In `exactOR` the hypotheses that the output accepts `RowOK` and rejects `ColOK` are explicit. The inference from those local certificates to the actual enabled tuples, the graph construction and minor routing, the fixed charge correction, gate-to-rectangle accounting, iteration beyond one NOT and asymptotic estimates remain hand arguments. Neither file imports McGuire's development. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` passed with trust zero. Eleven printed axiom lists use only `propext`, `Classical.choice` and `Quot.sound`.

## Finite adverse tests

[Pairs](pairs.py) uses two independent two-bit words. Each accepts $11$, rejects $00,01$ and leaves $10$ free. It enumerates all 168 monotone truth tables on the combined four bits and all ordered pairs of continuations with every producer. There are 44,444 valid triples. The upper continuation works on the first slice in 38,779 cases. The remaining 5,665 admit a fixed negative and the lower continuation on the second slice. Across legal pairs the producer patterns $00,01,10,11$ occur 320,568, 37,008, 666,215 and 220,641 times. Both continuation tests fail on 7,764 of the reverse pairs. The enumeration measures no minimum circuit size.

[Port checks](check.py) subdivide every fifth guest edge and complete a simple four-regular graph with a single charge outside the subdivision. Each enabled constant port must have identically zero parity residual. Each variable port must have exactly its source residual as an affine form in **independent** Bob cells, including the constant term from the charge. Coefficient comparison covers all table assignments. Addresses for each tested row are obtained by adding the selected leaves modulo two on each subtree. The replay checks the resulting port at every host vertex. Even the projection of zero has more than $v$ ones.

| Source | Blocks | Host order | Ports | Always enabled | Row and gap tests | Independent cells |
|---|---:|---:|---:|---:|---:|---:|
| Three-vertex path, middle charged | 2 | 217 | 3,472 | 306 | 10 | 8 |
| Subdivided $`K_4`$ | 1 | 723 | 11,568 | 1,122 | 129 | 14 |
| Subdivided $`K_4`$ | 2 | 1,450 | 23,200 | 2,254 | 258 | 28 |
| Subdivided $`K_4`$ | 4 | 2,901 | 46,416 | 4,514 | 516 | 56 |

The path is a low-degree test. Endpoint centers use one wire. Its eight source bits permit all 256 words per block. Four raw supports and four further minimal span supports are checked against all 16 source columns, with the supports routed separately into each block. Of 65,536 pairs, 24,649 have two negative words and 39,615 have a raw support in some block. The other 1,272 require the additional span supports. The core used for finite degree checks has a cycle and an opposite matching. No asymptotic expansion estimate is drawn from that example.

## Source and status record

I compared the shared and historical indices, semantic search, indexed full text and the academic graph for single negation, disjoint OR, monotone span programs, parity search and graph realizations. Some historical vectors were stale. The local window includes S2AG CS v2 dated 10 November 2026, partial Crossref links through July, arXiv metadata through 25 December and selected OpenAlex updates. Citation searches in both directions had partial coverage for the minor paper and the Kardeş preprint and DOI, and no resolved S2AG records for the Thompson and Xie release DOIs. I checked the indexed Cruz primary text and the linked Kardeş, Chuzhoy–Nimavat and external Lean statements. The release pins and exact model differences are in the two proofs. No priority claim follows.

## Replay from the checkout root

```sh
set -eo pipefail
d=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-global
python3 -B -Werror "$d/pairs.py"
python3 -B -Werror "$d/check.py"
node graph/github_math.cjs "$d/"*.md
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Restriction.lean")
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Trees.lean")
```
