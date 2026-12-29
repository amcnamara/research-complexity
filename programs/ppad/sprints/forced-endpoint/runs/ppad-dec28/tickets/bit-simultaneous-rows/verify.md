# Four third reads suffice for a polynomial path bound

**Candidate for the local obligation.** In the [forced endpoint model](../../../../../../CONTROL.md) at `0f325eaa7ad7e8675514cfd78627ced9a66aa3bd`, take two arity-at-most-two proposals on $M$ bits. Count every name across both prints. Allow at most three reads per input with at most four inputs read three times. The distinguished blue source $0$ satisfies $`G(0)=0`$, $`F(0)\ne0`$ and $`G(F(0))=0`$. Then the number $L$ of mutual edges on the source path satisfies

```math
 L \lt (100(M+1))^{16}.
```

This resolves the remaining XOR case of [the parent](../bit-four-excess/verify.md) at `1932fa7f68727426b99c404ea509650bd02dae5e`. It allows either colour promise and arbitrary other components, including other paths, isolated vertices and cycles. The length bound also holds off promise. A loop has both incidences. The unused names of a redundant table are charged too. With $2M$ rows, at most $2M+4$ named inputs, $4M$ arity bits, at most $8M$ truth bits and logarithmic framing, the entire input including wiring costs $`O(M\log(M+1))`$ bits and at least linear length. All arguments are exact with the whole description available.

## Proof and first failed alternatives

* [Translated counts](runs.md), `8090d2aa77cfea584f644fc26d854ab811d1d8a7`. Keeping the shifted union of two events gives a linear recurrence for the two NOR cases, including coincident delays that defeat the earlier elimination. Three other coincidences are incompatible with a long path.
* [Finite equations with unbounded delays](window.md), `5683d31ec607fcf63ee215331d11f27b1afde717`. Two normalized bits are sampled at integer translates of the first one. Only the sum of absolute **coefficients** of a translate is bounded. All 46 remaining oriented cases are contradictory even with just one of the two forward rows after the physical reduction. The proof needs the zero past and the actual start condition. No estimate extrapolates from the earlier numerical delay range.
* [Physical test](physical.md). The second forward row really can repeat the XOR. Both forward rows, unit depth multiplicities and exactly four third reads allow arbitrarily large reduced delays. At scale $`q=4k+2`$ the first failed edge is from word $3q$. This rules out bounding the reduced memory by a constant using these costs alone. A finite prefix satisfying the equations does not certify a longer path.
* [Labels and widths](labels.md). Each additional bit in the permutation construction has exactly two joint uses. At matched length, print costs, label counts and even isomorphic coloured mutual graphs, the endpoint indicator on one tree can require exponential width or have constant width. The same contrast is possible at length one with unary rows. The argument uses [the width comparison](../bit-width/width.md) at `765b3e12a8ce6266c588da40b6cbd50809ba5f18`.

* [Free label blocks](blocks.md). For paired copy blocks an exact slot inequality characterizes feasibility with given per-coordinate limits and zero pins. For unary padding, or unary maps on their own with a valid source, the logarithm of single-tree indicator width plus one is of the order of the treewidth of the block intersection graph plus one. Even without a phase bit, a violated equation exposes one side at the cost of at most two pins.

The [earlier exponential example](../bit-excess-uses/tape.md) at `6d22ad506f4e84757f9cda9848aff9ffefbdb404` uses seventeen third reads. Together the bounds place the smallest possible fixed number permitting superpolynomial source length in $`[5,17]`$. This is a length statement. In the present examples exponentially many labels have the same blue bit. The physical occurrence bound alone cannot control the joint incidence width or the width of every exact labelled representation on a single tree. Neither length nor that representation cost gives a lower bound on computing the common colour. The missing decision implication would have to force retention of specified labels despite the freedom to discard components. A next resource test is whether the free-block width bound survives one genuinely binary row per direction at the same two-use cap on padding coordinates. The first gap is the loss of independent free blocks after fixing a violated equation.

I worked on the previous occurrence, excess and four-read arguments, including their startup tests. Before comparisons I predicted a polynomial bound and identified a second forward row repeating the XOR as a competing explanation. The physical test realizes this possibility. The exclusion instead uses the simultaneous first change and, for the NOR cases, a translated count. For the later width test I predicted that pinning a failed equation would expose each partition. I tested whether two assignments of physical names could conflict even though each fit separately. No independent review is claimed.

## Verification and limits

Run from the repository root with Python 3.10 or later and the pinned Lean toolchain.

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simultaneous-rows
export PATH="$HOME/.elan/bin:$PATH"
python3 -B "$ticket/replay.py"
python3 -B "$ticket/physical.py"
node graph/github_math.cjs "$ticket"/*.md
(
  cd lean || exit 1
  for source in "../$ticket"/*.lean; do lean "$source" || exit 1; done
)
```

[Window.lean](Window.lean) and [replay.py](replay.py) verify 46 exclusions using [the supplied finite samples](samples.txt) and freshly checked LRAT certificates. The Lean 4.19.0 replay with its bundled CaDiCaL 2.1.2 used 31,425 clauses in total. The theorem instances use `propext`, `Classical.choice`, `Lean.ofReduceBool` and `Quot.sound`. The compiled checks are part of the trusted base. The trace generator need not be trusted.

[Runs.lean](Runs.lean) checks the local count and coincidence identities without axioms, and the leading degree estimate with `propext`, `Classical.choice` and `Quot.sound`. [Physical.lean](Physical.lean) checks the composition bits without axioms and the first stopping time from the signal equations with these same three axioms. [Transpose.lean](Transpose.lean) proves the read counts without axioms and the supports and pairing under its row and connectivity hypotheses using `propext` and `Quot.sound`.

[Exchange.lean](Exchange.lean) checks that exchanging two cycle targets preserves the read counts and joins the equality constraints under the remaining path hypotheses, with `propext`. The slot inequalities, general block extraction and width estimates are paper arguments.

[Physical checks](physical.py) give lengths 18, 30, 42, 150 and 606 on the five scales, and again 606 with ten additional bits. The four full graph checks give 95, 1,535, 959 and 2,495 answer labels. For a four-vertex path and star the two padding incidence histograms agree. Both unary examples have 32 genuine edges and 63 admissible labels among 8,192 words. These checks inspect the printed truth tables and all words at those small sizes. The physical reduction, coverage of sign cases, interval bounds, global count elimination, graph families and tensor comparisons beyond the displayed Lean lemmas are paper arguments.

## Prior comparisons

[Alcolei, Perrot and Sené, v3, Theorem 3](https://arxiv.org/pdf/1510.05452v3#page=6) give a quadratic asynchronous reachability bound in strongly connected XOR networks containing a specified induced double-cycle. See the [published article](https://doi.org/10.1016/j.entcs.2016.09.016). Here a single synchronous trajectory has to satisfy a second map in reverse. One predecessor gate is nonaffine. A short route under a choice of update orders would not bound this trajectory.

[Noual, v2, Proposition 1](https://arxiv.org/pdf/1011.3930v2#page=2) and [Demongeot et al., v1, Theorem 6](https://arxiv.org/pdf/2204.10686v1#page=16) concern periodic dynamics in double circuits with a common intersection. The latter has a [related book chapter](https://doi.org/10.1007/978-3-030-92551-2_11). A bound on attractor periods does not control a transient that stops at the first failed reverse test.

For the single-tree cost compare [Van den Nest et al., v1, Theorem 3](https://arxiv.org/pdf/quant-ph/0608060v1#page=7) and its [published version](https://doi.org/10.1103/PhysRevA.75.012337) on dimensions and ranks for a given tree. The edge rank argument and tree decomposition are taken from the cited width work. The new comparison changes the physical use count and holds fixed the component structure, lengths and counts of endpoint labels. None of these papers is used as an external mathematical premise.

Shared semantic searches included joint reads, simultaneous XOR shifts and Boolean feedback. I checked the published predecessor proof and the width argument directly. The local history search flagged a stale shard. Offline academic searches covered double circuits, feedback vertices and tensor width. I sampled references and citations under the arXiv and DOI identifiers for the XOR, double-circuit and tensor comparisons. The S2AG CS subset dated November 10, 2026 omits pre-2020 citing years and pre-2018 abstracts. Local arXiv release 316 covers changes through December 25, 2026 and Crossref to arXiv matches use July 2026 data. The publication identifier of the XOR article and the tensor comparison had incomplete citation coverage. Preprint statements were checked directly. Equivalence of all journal and chapter editions, the complete older literature and priority remain unresolved.
