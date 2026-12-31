# What exact subtraction pays for

**Decision for [faces](../../../../../../OBLIGATIONS.md).** The common exposure test fails at the cost of the base. A restricted size bound and two tests of unrestricted covers survive. The mathematical evidence is fixed at `66111c869e5c1701eca79e94bcc4f1a3d96f4368`. Earlier project references throughout use `bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699`. These are author results. Independent review and priority are open.

## Decision and reading order

* [Common restrictions](flags.md) give $`\mathrm{xc}(T)\le \mathrm{xc}(B)+2`$ for the retained target and base. When a new apex survives, the residual is still an intersection and loses at most one dimension of the aggregate. The [comparison model](../../../../../universal-winner-sets/runs/winners-dec31/tickets/uw-cones/cones.md) pays for a positive sum. Here the available lift of at most $`2g`$ inequalities pays only for the aggregate of $g$ physical maxima.
* [Residual normalization](caps.md) exposes the entire expensive base on that unpaid intersection. One graph at each prescribed precision can pass the section and approximation tests together while missing every generic wall contact, even with exponentially many irrelevant bends. The exact identity on **all** prices is essential.
* [Elimination](elimination.md) handles independent face maps and positive combinations. In the stated concave nondecreasing model, $r$ guaranteed differences can be removed at the cost of at most $`\lceil\log_2(2r+1)\rceil`$ target bits. The remaining positive body must supply a full summand on a projected face.
* [Endpoint theorem](endpoints.md) gives $`s\ge2^{\Omega(\sqrt{k})}`$ when at each maximum one input's edge directions lie in polynomially many subspaces of dimension at most $`(1-\epsilon)d`$ for fixed $`\epsilon\gt0`$. Here the polynomial is in $`s+k`$. The extra fixing after the signed partition and the charging of a whole product from an actual endpoint are the two important review steps.
* [Signed loads](signs.md) and [balanced intersection layers](layers.md) test actual comparisons under unrestricted reuse. For a polynomial-size cover one open patch requires $`\Omega(k/\log k)`$ distinct earlier maxima of each sign after merging uses. The layer test also bounds the size of their contributions after arbitrary prescribed deletions. Its second map reverses the roles of the two layers. Removing that map loses control of the marked mass.

The main open implication is to charge the retained face from the graph. One sufficient route is a paid redesign with a fixed positive fraction of the balanced columns satisfying [the ratio bound (6)](layers.md#2-directional-width-and-the-jensen-gap) for $`B=O(k^{2-2\delta})`$ at some fixed $`\delta\gt0`$. Paired padding defeats this on the supplied wires. A sharper test would bound the mean signed contributions on a small family of row sets after cancellation. The present arguments allow exponentially many sets. They do not decide unrestricted $`L(k)`$.

## Attribution and coverage of prior work

The project's [exact subtraction review](../../../../../parity-of-optimization/runs/parity-dec31/tickets/po-check-accuracy/review.md), [load model](../../../../../parity-of-optimization/runs/parity-dec31/tickets/po-sum-centers/moves.md) and [last comparison review](../../../../../parity-of-optimization/runs/parity-dec31/tickets/po-check-wall/review.md) supply the controls. The signed partition in [shallow-image](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/shallow-image/blocks.md), the rectangle calculation in [vary-selector](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/vary-selector/contacts.md), and the cap reduction in [paired-slack](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/paired-slack/balanced.md) are published project evidence. Their use here confers no new review status. The layer argument restates the cap reduction. The two sign tests without a subspace exclusion do not require the signed partition.

Search on 31 December 2026 included the program and public semantic indices, the academic graph, primary preprints and current bibliographic searches. Terms included Minkowski summands and extension complexity, forbidden intersections, nonnegative rank, rectangle corruption and prescribed intersection layers. The graph reports arXiv release 316 through 29 December, the 10 November 2026 S2AG computer science subset with citing year from 2020, July 2026 Crossref to arXiv, and selective updates including citation lists dated 30 December. Both directions of the citation graph were queried by preprint and journal identifiers for the following sources. Local lists are partial and only selected papers were inspected.

| Primary statement | Use here | Discovery limits |
| --- | --- | --- |
| [Kaibel and Weltge, v6, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3), [journal](https://doi.org/10.1007/s00454-014-9655-9) | Correlation extension complexity in the face and residual tests | Citations available, one Crossref reference and no S2AG references returned |
| [Hertrich and Loho, v4, Theorem 4.7](https://arxiv.org/pdf/2411.03006v4#page=15), [journal](https://doi.org/10.1137/25M180130X) | General obstruction to a summand charge | Preprint lists available, journal identifier returned an OpenAlex supplement without a matched local record |
| [Castillo et al., v3, Theorem 3.3](https://arxiv.org/pdf/2009.07252v3#page=5), [journal](https://doi.org/10.1112/blms.12610) | Weak summand comparison only | No Crossref neighbor hits |
| [Karamanlis and Dodos, v4, Theorem 1.1](https://arxiv.org/pdf/2303.16015v4#page=2), [journal](https://doi.org/10.1017/fms.2025.10067) | Uniform forbidden-intersection estimate in the endpoint and sign tests | No Crossref neighbor hits |
| [Braun et al., v3, Lemma 4](https://arxiv.org/pdf/1204.0957v3#page=10), [journal](https://doi.org/10.1287/moor.2014.0694) | Rectangle case with parameter $`1/4`$ in the layer test | Citations available, no S2AG or Crossref references returned |

The linked versions identify the statements used. Full agreement between editions was not checked. A further comparison is [Sameh Mohamed, The Price of Subtraction for the Assignment Problem, Theorem 1.6](https://ruwad.io/papers/price-of-subtraction.pdf#page=3). That statement requires a small circuit supplying a whole positive sum with the assignment polytope and imposes conditions on directions of the subtrahend. Our first obstruction concerns the cost of just such a positive sum for the apex identity. The endpoint bound instead tests individual suppliers. The [author listing](https://ruwad.io/research/) describes the current text as replacing two earlier reports. I checked the statement, without verifying its proof or resolving the Zenodo version history. It supplies no premise here. No claim of literature priority rests on these searches.

## Replay

Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` passed all six files with warnings as errors and trust level zero. All 48 axiom reports used at most `propext`, `Classical.choice` and `Quot.sound`. Scope by file is given next to the corresponding hand argument. In particular no end-to-end geometric or asymptotic theorem is certified by these reports. The finite layer and hinge checks and the repository Markdown tests are separate from the proofs.

```sh
d=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-subtract
for f in Caps Prefixes Intervals Ends Signs Layers; do
  (cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean") || exit 1
done
python3 -B "$d/layers.py"
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
