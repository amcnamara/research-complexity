# A shared deletion proof and its limits on the positive slice

DESIGN · [pin](../../../../../../OBLIGATIONS.md) · [registered test](../../../../MODEL.md) · author candidates

**Decision.** The projection certificate closes every positive reveal, including genuine overlaps, at polynomial recognition cost for a restricted root family. It fails coverage even at the positive fixed-mean center. For replacements with a common symmetric triple, a safe first update on the [proper slice](../../reports/2027-01-02-proper.md) already supplies one on **arbitrary genuine original pairs**. This settles the proposed family and rules out several implicit representations. The whole-grid polynomial or quasipolynomial separator remains open.

| Finding | Essential condition or escape |
|---|---|
| [One recognized projection certifies all histories](frames.md). A two-hit example has overlapping constraints, indistinguishable hidden laws and exponentially many possible supports as the block count grows. | The sparse sign criterion applies only at the root. Even unrestricted projection mixtures with uniformly small changes to the means fail on a mate pair of the center. |
| [Recover the original transition](transfer.md). Whole-group ties force conditional means. Mixed differences cancel the ambiguity between mates. A position expansion projects simultaneous safe updates back to the original array. | The tensor must be symmetric after pooling. The first readout costs polynomially many sums and a scale. A real existence proof does not give a bit implementation. |
| [One triple can require remote observations](switches.md). Even all three complete incident rows leave it undetermined. Two families force linear rational degree in bits and quadratic adaptive pair probes, respectively. | These are costs of supplying an update. Reading the entire input or using sufficiently nonlinear calculations remains possible. |
| [Limits on sharing formulas](readouts.md). Even with arbitrary preprocessing, distinguishing zeros of all homogeneous prefix losses through half depth requires $`L\binom{m+D}{D}\ge\binom{2r+t}{t}`$ at $`t=\lfloor r/2\rfloor`$ for $m$ common features, $L$ joint branches and degree $D$. One first-step scalar requires exponential degree in a single exact numeric rational formula. | Cheap high degree, separate branch decisions, input-dependent nonlinear updates and early terminals can evade the corresponding bounds. The differentiability obstruction requires entire real segments. |

The previous [explicit-library result](../cc-design/result.md) at `1a09b51e203c6ab2dd6a100083a513243bec9937` leaves the number of implicit states open. Here the transfer and bounds do not limit that number. The [proper report](../../reports/2027-01-02-proper.md) at `608eaafd4d17b252226883710401d01e0c3711fc` supplies the embedding and the full-support law on fewer slots. The new step is the extraction from *conditionally safe* profiles using its transversal zeros. No assumption of an underlying law for the children is needed.

**One choice per observation.** In [the fiber check](fibers.py) three different laws have equal complete positive pair data and different valid first triples. The rule may choose one response without reproducing the hidden law. In contrast the designated entries of the switch examples are forced for every such choice. No result charges a second response to the same input. The positive test decodes both fields including arbitrary cancellations, accepts zero and rejects negative entries or strictly negative losses. It can miss genuine inputs. The counterfamilies use legitimate encodings among the required ones. The free gap remains unrestricted. The tests concern one common separator throughout, with no change of winner or separate responses to different objectives. There is no improvement claimed in the unrestricted lift or mixture price.

**First missing implication.** A replacement must cover every genuine input with a paid common proof. The transfer requires it to handle the full conditional problem even where all entries are positive and the means fixed. The most informative remaining test is a joint nonlinear update or a different sound early terminal on those very images, with total recognition cost. Asymmetric reinsertion is a separate possibility. The [earlier example](../cc-design/simulation.md#plain-padding-and-limitations) explains why averaged recovery by itself cannot be used for the mate cancellation.

## Verification and attribution

```sh
sprint=programs/geometric-complexity/sprints/clique-cut-separator
run="$sprint/runs/clique-cut-jan02"
ticket="$run/tickets/cc-design-closure"
python3 -B "$sprint/controls.py"
python3 -B "$run/reports/proper_slice.py"
for src in "$ticket"/*.py; do python3 -B "$src" || exit 1; done
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$ticket/Disclosure.lean")
node graph/github_math.cjs "$ticket"/*.md
node --test graph/test_markdown_math.cjs
```

* [frames.py](frames.py) checks 1,331 positive revealed sets, 360 nonempty block misses, sparse sign consistency, strict perturbations and the binary AND bounds. The lift counts all four AND inequalities including output nonnegativity.
* [fibers.py](fibers.py) uses three groups of three options, starting with unit weight on all 27 choices and adding zero or either sign of the parity trade on two options per group. It checks equal physical pairs including filler completion, three different triple masses, and 972 paired prefix readings under reduced dilation.
* [switches.py](switches.py) checks 124 switch assignments, 16 hidden triangles and 1,536 signed position readings. [readouts.py](readouts.py) checks 32,104 prefix sets with explicit reduced-scale laws, small real incidence ranks by integer operations, two tight spans and parity trades.
* [Disclosure.lean](Disclosure.lean) checks five steps, namely cancellation, saturation, inheritance of zeros, equality by two cuts and propagation through arbitrary finite switch sequences. Lean 4.19 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound`. The embeddings, cost accounting, universal quantifiers and final limitations remain hand arguments. No independent review.

[Projection sampling and moment recovery sources](frames.md#source-boundary) supply the probabilistic context. The factor argument is related to [Warren, Theorem 2 and p. 95](https://www.cs.rice.edu/~jwarren/papers/unique.final.pdf#page=2) on vanishing barycentric coordinates. Here a hit contribution to conditional loss replaces a vertex coefficient and a finite grid box replaces a continuous facet. The exact inclusion rank is [Gottlieb, Corollary 2](https://www.math.purdue.edu/~gottlieb/Bibliography/Incidence.pdf#page=6). The elementary diagonal bound suffices for the zero test. The [switch discussion](switches.md#verification-and-context) separates the use of triangle inequalities and parity orthogonality from the conditional readout.

Search on 2 January 2027 UTC included program and cumulative graph queries for projection conditioning, common triples, parity consistency and incidence ranks. The historical local shard reported staleness. The offline academic index has partial CS citations, Crossref to arXiv through July 2026 and selected arXiv updates through 29 December. Title searches and identifier checks included determinantal sampling and inclusion matrices. Those searches are incomplete. The linked sources support comparisons of mechanisms, with priority unresolved.
