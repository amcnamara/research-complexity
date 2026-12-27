# Checks and prior work for moving observations

[Shared circuit claim](switch.md) · [Common edge set](walks.md) · [Advice and the packed oracle](oracle.md) · [MERGE comparison](transfer.md)

**Status.** Candidate hand proofs, supported by finite controls and the Lean lemmas below. The prior CHECK verdict covers the fixed-terminal capped cut only. The new probability estimates, circuit compression with moving taps and their combination need independent review. The most useful adverse tests are the two successive samples in [the common-edge calculation (5)–(6)](walks.md) and a tap on a path to a successor owner in [the lift](switch.md#lift-the-surviving-excess). The receiving team's decision on this extension is pending. A decision application requires simultaneous identification across the product, or the stated bound on multiplicity on a common face.

## Comparison record

The starting checkout was `b1500a51ea7d807d98cfc1d564035fb14f439b95`. See the [fixed one-way and feedback comparison](transfer.md) for the prior test and receiver, and [the fixed cut citations](switch.md#a-common-face-suffices) for the parent and independent check. The graph proof was published at `54bc12f2c416c7e3762e8d8158795a0a3db8b62b` and the circuit lift at `89bc583724c239a3d419a27472a7f41df7eb98eb`.

* [Yifan Zhang, v1, Sections 4.1–4.4, Lemmas 4.2 and 4.3 and Theorem 4.6](https://zenodo.org/records/25438060/files/paper_cc_journal_zenodo.pdf#page=8) gives the fork graph, the multigraph walk bound and information loss for fixed outputs on a face of prescribed **total** size. I checked the deposit PDF with SHA-256 `16a6d92edea237a47eb31c4714e008c741de3417b4556b814847c7fe3c560f24`. The Zenodo latest-version endpoint returned the same v1 deposit. Applying the fixed result separately to different lists has the wrong order of quantifiers. Our argument adapts the graph method and supplies its steps, independently of the other claims in that preprint.
* [Hsieh, McKenzie, Mohanty and Paredes, v2, Theorem 7.4 and Appendix A](https://arxiv.org/pdf/2302.01212v2#page=37) ([STOC record](https://doi.org/10.1145/3618260.3649705)) supplies the three-walk precedent. [Babu and Radhakrishnan, Lemma 3.4 and Section 3.3](https://arxiv.org/pdf/1011.1058#page=3) use stationary dart sampling in the irregular Moore bound. Here deleting edges can expose long degree-two stretches. We compare path probabilities on the two cores and only ask for a small but simultaneous surviving fraction.
* [Janzer, Sudakov and Tomon, v2, Theorem 1.2 and Section 2](https://arxiv.org/pdf/2207.02170v2#page=2) ([journal record](https://doi.org/10.1007/s00493-024-00091-6)) find small subgraphs of prescribed average degree above two at sufficiently high ambient degree. Their proof uses unions of trees with common leaves. Our graph may have constant average degree arbitrarily close to two. We need a single label-capped set admitting a dense subset after each of many specified deletions.
* [Chen et al., Definition 11](https://arxiv.org/pdf/1911.08297v1#page=13) price Boolean calls, arity and calls along a path. The oracle comparison here counts all pins as well and uses a first segment of the code space for sparse projections. No efficient language for the external oracle is assumed.

I searched the programs and public semantic indexes under sparse injection, graph excess, moving or adaptive outputs, circuits and advice, plus direct published-source searches. I also checked the offline academic graph by title and identifier. Its reported coverage was S2AG CS v2 dated 2026-11-10, Crossref to arXiv dated 2026-07 and arXiv metadata through 2026-12-25, with partial citation coverage and some stale semantic shards. References and citations were queried for the Hsieh et al. and Janzer et al. preprints and publication DOIs, and the Babu and Radhakrishnan preprint. The Babu record had no outbound references indexed. The Zhang concept and version DOIs and the [SODA proceedings DOI](https://doi.org/10.1137/1.9781611977554.ch90) for the small subgraph comparison did not resolve in the local graph. The theorem comparisons use the linked versions. No priority conclusion follows.

## Verification coverage

* [Darts.lean](Darts.lean) proves `incidence` and `freshGain`. In a walk between old vertices, every new vertex sees two distinct outgoing darts of new edges. The first new edge also has an outgoing dart based at an old vertex. Counting both orientations gives at least one more new edge than new vertices. This checks the walk increment in (7) by a second argument, including loops and coincident endpoints. The proof assumes valid incidences, no immediate reversal, and that old edges have both endpoints present.
* [Menu.lean](Menu.lean) imports [CHECK's pinned Packing.lean](https://github.com/amcnamara/research-complexity/blob/ea153363ac3a2d9434405ecfdfe2cf52a7269195/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-check-cap/Packing.lean) with SHA-256 `5bf8f9b67231ff3c9b16f063b9f2a6bd819395a4d88d65262560860ab17d8cf0`. Using `imageBound`, `menuBound` and `priceOfIdentification` prove the count and the index price from a common face and per-index vertex cuts with integer deficit $K$. Acyclic ranking and the local propagation of differences on the face are hypotheses. Both terminals and evaluations may depend on the index. Lists can be padded to a common length, for instance by extra public zero bits.
* [Advice.lean](Advice.lean) proves `rawTrade`, the denominator-cleared version of [the finite oracle inequality (1)](oracle.md). It takes as input the bound for each fixed set of $r$ distinct raw positions. The product law and its sampling without replacement estimate, the limiting tradeoff and the circuits attaining it are hand arguments.

The five declarations above use only `propext`, `Classical.choice` and `Quot.sound` under Lean 4.19.0. No end-to-end formal claim is made.

[controls.py](controls.py) tests 60 multigraphs on two or three vertices with minimum degree two and up to four edges, including loops and parallel edges. The checks cover 848 peelings, 41,366 fresh walk cases and 1,297,928 triples of equal-length walks sharing endpoints through length three. Across 2,001 DAG and threshold cases it tests 35,700 nonempty owner subsets of size at most five, including 304 with positive excess. The full original graph was used to check 642,081 unspoiled tap cases. In 220,614 cases an internal tap was reachable before the cut and excluded. The two-block example tests 246 raw lists, 150 raw recovery instances, 25 adaptive words and 16,384 subsets of tree wires.

[layers.py](layers.py) tests 1,747 fixed-set occupancy profiles, 342 combinations of widths and raw block counts, 1,078 instances of the finite count and 411,260 decodings. The finite lower estimate has a positive left side in 23 of these small instances. These checks do not certify the large-graph probability bounds.

## Replay

From the repository root with the project's adjacent mathlib checkout installed, run the following. The temporary build directory keeps the pinned dependency separate from the working sources.

```sh
set -eu
run=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27
ticket=$run/tickets/mag-synth-switch
check=ea153363ac3a2d9434405ecfdfe2cf52a7269195
build=$(mktemp -d)
git show "$check:$run/tickets/mag-check-cap/Packing.lean" > "$build/Packing.lean"
shasum -a 256 "$build/Packing.lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)$build"
(
  cd lean
  compiler="$HOME/.elan/bin/lean"
  "$compiler" --version
  "$compiler" --trust=0 -DwarningAsError=true -t0 -R "$build" \
    -o "$build/Packing.olean" "$build/Packing.lean"
  for name in Darts Menu Advice; do
    "$compiler" --trust=0 -DwarningAsError=true -t0 -R "../$ticket" \
      -o "$build/$name.olean" "../$ticket/$name.lean"
  done
)
python3 -B "$ticket/controls.py"
python3 -B "$ticket/layers.py"
node graph/github_math.cjs "$ticket"/*.md
node --test graph/test_markdown_math.cjs
```
