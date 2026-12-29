# Randomizing the scan order still requires sixteen truthful rim bits

Candidate for [structure and alternative](../../../../../../OBLIGATIONS.md) · independent review and priority open

## Decision

At radius nine, **sixteen bits are necessary and sufficient** for constant-width membership with error at most $`1/3`$ on each eligible candidate, even if the coins choose both the physical order and the transitions. The same minimum holds at polynomial width. For the affine subclass the minimum falls to **fourteen**. These are worst cases over the indicated classes of changes.

| Whole-cube changes | Minimum at constant width | Cost below that minimum |
|---|---:|---|
| Bounded forward and inverse rows, including three-input involutions | 16 | Exponential width even with unrestricted shared coins |
| Bounded affine rows in both directions, including two-input involutions | 14 | Exponential width even with unrestricted shared coins |

A second threshold concerns probes. Even for the affine class, below sixteen some graph and change require $`\Omega(m)`$ expected physical probes on a legal word, independently of width. The fourteen-bit affine scan uses one full pass. The sixteen-bit deterministic test needs at most $`37b`$ probes for inverse row cap $b$.

## The common input and timing

Use [the signed routing](https://github.com/amcnamara/research-complexity/blob/d2a853179732c090d5645f446848306d4bd276ee/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simplex/geometry.md#the-directed-grid) on a valid-source graph with $m$-bit vertices. Membership asks if the selected triangle is fully labelled. Use the [entire address](https://github.com/amcnamara/research-complexity/blob/d2a853179732c090d5645f446848306d4bd276ee/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-recoded-rim/table.md#inputs-and-cost), the two actual corner coordinates of # Randomizing the scan order still requires sixteen truthful rim bits

Candidate for [structure and alternative](../../../../../../OBLIGATIONS.md) · independent review and priority open

## Decision

At radius nine, **sixteen bits are necessary and sufficient** for constant-width membership with error at most $`1/3`$ on each eligible candidate, even if the coins choose both the physical order and the transitions. The same minimum holds at polynomial width. For the affine subclass the minimum falls to **fourteen**. These are worst cases over the indicated classes of changes.

| Whole-cube changes | Minimum at constant width | Cost below that minimum |
|---|---:|---|
| Bounded forward and inverse rows, including three-input involutions | 16 | Exponential width even with unrestricted shared coins |
| Bounded affine rows in both directions, including two-input involutions | 14 | Exponential width even with unrestricted shared coins |

A second threshold concerns probes. Even for the affine class, below sixteen some graph and change require $`\Omega(m)`$ expected physical probes on a legal word, independently of width. The fourteen-bit affine scan uses one full pass. The sixteen-bit deterministic test needs at most $`37b`$ probes for inverse row cap $b$.

## The common input and timing

Use [the signed routing](https://github.com/amcnamara/research-complexity/blob/d2a853179732c090d5645f446848306d4bd276ee/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simplex/geometry.md#the-directed-grid) on a valid-source graph with $m$-bit vertices. Membership asks if the selected triangle is fully labelled. Use the [entire address](https://github.com/amcnamara/research-complexity/blob/d2a853179732c090d5645f446848306d4bd276ee/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-recoded-rim/table.md#inputs-and-cost), m+6`$ bits each and the half selector, plus the true observations at a single fixed set $M$ of rim bits. No centre labels or duplicate coordinates. Start at the southwest site $`(-9,-9)`$ and go east first, counterclockwise. At site $i$ the tests for labels one and two are numbered $`2i,2i+1`$ respectively, with both set outside.

1. Give the graph and a whole-cube address change fixing zero and the first bit, with bounded row sizes in both directions and unrestricted occurrences. The adverse changes act identically on the suffix for every placement.
2. Choose $M$ after seeing the description. It must be the same at every corner and for both selectors. Each lower bound uses **one** graph and change before this choice.
3. Draw an input-independent tape that specifies a physical order with no repeated position and arbitrary transitions. The draw may depend on the entire description and the chosen layout. The transitions may share the draw. The live state includes all retained candidate-dependent information. No next position depends on answers.
4. Require success separately for every legal address and eligible completion. There is no condition on false observation words.

## Placement and width

A universally successful placement for the general class is exactly one meeting every row of [the 26 comparisons](https://github.com/amcnamara/research-complexity/blob/d2a853179732c090d5645f446848306d4bd276ee/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-recoded-rim/Cover.lean). The first sixteen rows are disjoint pairs. Of the 1,568 optimal placements one is

```math
\{9,12,33,37,39,42,63,69,77,80,101,104,106,113,131,137\}.
```

**Upper bound.** The [residue, range and window test](https://github.com/amcnamara/research-complexity/blob/d2a853179732c090d5645f446848306d4bd276ee/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-recoded-rim/table.md) covers the source, closed bottom row and off-diagonal directions. It uses the selected bits and at most 21 raw filter positions. Take the union of their inverse supports and read each name once. This takes at most $`b(|M|+21)`$ probes and that many bits plus constant control. The scan is deterministic. It can ignore further positions when a complete pass is required.

**Lower bound.** On one eleven-local graph the [three-input involution](addresses.md) gives a full cube of truthful words for every missed row. The only varying physical positions are separate vertex bits of an auxiliary graph. Deciding membership, up to a known complement, means detecting a selected edge. The two-input involution gives the same reduction on the 22 diagonal rows. The first sixteen rows excluding $`2,5,10,13`$, together with rows 22 and 23, pack fourteen disjoint diagonal tests.

The [parent proof](https://github.com/amcnamara/research-complexity/blob/d2a853179732c090d5645f446848306d4bd276ee/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-random-rim/index.md) chose data and a single queried vertex after a fixed order was specified. The [singleton control](bias.md#why-a-single-queried-vertex-can-be-too-easy) attains success at least $`3/4`$ using two orders and linear width on that restricted kind of input. A different hard law for each tape would leave a gap.

Here [one fixed pair of laws](orders.md) suffices. Partition the edges into a constant number of induced matchings. Choose a uniform edge, take the disjoint background on its matching and optionally plant a violation on that edge. A sparse graph guarantees that all but at most one eighth of the edges cross blocks of first visits for **any** order. Each deterministic tape can group those edges by cut. The [conditional query estimate](bias.md) controls their total distinguishing advantage from the state, including the cost of using an orientation chosen after seeing the order. The planted and background laws being compared stay fixed.

For core edge count $E$, degree $`\Delta`$, $`B=512`$ blocks and $`C\le2\Delta^2`$ matchings, at $`E\ge1152C`$ the read-once conclusion is

```math
\mathbb E\ln w\ge E/(108BC),\qquad
\Pr[\ln w\gt E/(432BC)]\ge 1/9.
```

Width $w$ counts states and $`E=\Theta(m)`$. The obstruction persists with arbitrary shared seed support or advice. With rereads [equation (5)](orders.md#claim-on-a-graph) charges the expected number of distinct repeated positions as well. For read-once scans the width is tight up to constants in the exponent. [The distinct probe argument](addresses.md#probe-cost-even-when-the-width-test-does-not-apply) also covers the four crossing rows under the two-input change.

## Affine upper bound and cost conventions

Use [this fourteen-bit placement and its two parity tests](https://github.com/amcnamara/research-complexity/blob/d2a853179732c090d5645f446848306d4bd276ee/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-random-rim/fingerprint.md).

```math
\{9,12,33,37,39,63,70,74,80,104,106,111,131,137\}.
```

It handles the top type with its long carry directly. The other types need equality of two index fields whose difference over the binary field is a fixed linear projection. Composing random parity rows with the inverse gives one coefficient pair per physical position, even with high input use. This works with one fixed order. Balance of each output of a whole-cube bijection implies affinity for rows of size at most two. If either direction is affine, so is the other. No classification of every affine placement missing only crossing rows is needed for the minimum.

* The word length is $`d=2(m+6)+1+|M|`$. Charge the fixed radius and 144-bit layout table in the description. A copy in each word adds its full cost. Proposals, labelling circuit and coordinate maps take $`O(m\log(m+1))`$ printed bits at fixed locality. A selected tape with $F$ extra visits costs $`O((d+F)(\log(d+1)+w\log(w+1)))`$ bits with explicit order and transitions.
* The affine scan uses $d$ probes and at most $`35b+O(1)`$ live bits. Two independent rows take $`2m`$ random bits, $`O(m)`$ prepared coefficient bits and give error $`1/4`$. Alternatively the [deterministically prepared list](https://github.com/amcnamara/research-complexity/blob/d2a853179732c090d5645f446848306d4bd276ee/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-random-rim/sharing.md#a-short-list-of-parity-pairs) has $`S=O(m)`$ choices, $`\log_2 m+O(1)`$ random bits, $`O(m^2)`$ printed coefficient bits and error below $`5/16`$. Names and common instructions cost $`O(m\log(m+1))`$ bits. Carrying an index in live memory multiplies width by up to $S$.
* A distribution over $S$ explicit tapes can be charged for all $S$ tapes and their selection rule. A shared generator must account for its own preparation, seed and access. The lower bound grants all candidate-independent information for free at cuts. The parent's bound $`D+5Sw=\Omega(m)`$ for a different affine example used one common cut and order. It does not by itself prove the optimal seed support for varying orders.

## Scope and next decision

I authored the parent and earlier physical tests. The fixed-order result and its limitation were known to me. Before making comparisons I predicted the same sixteen-bit minimum and exponential width via an induced matching chosen before the coins, a disjoint background and many cuts. The competing possibility was that inexpensive orders could distribute their errors. That possibility is real on the singleton restriction. The proof above addresses the larger truthful family. This is author verification.

The [structure obligation](../../../../../../OBLIGATIONS.md) receives a tight membership boundary in this model. For the alternative decision route, **all adverse graphs have only blue endpoints**. Their unrestricted common colour is constant. There is no implication requiring a colour separator to solve membership on presented faces. No result here bounds arbitrary separators on all completions. A distinct next test is whether the affine fourteen-bit scan still needs linear shared support at constant width when each shared choice can permute the positions. The one-cut packing and the product lower bound leave that question open.

## Related evidence and attribution

* [Kontogiannis et al., v3, Lemmas 4.3–4.5](https://arxiv.org/pdf/2609.23879v3#page=23) supply the signed correspondence. The address model, table, products, parity tests and their finite enumeration are inherited at the pinned links. The [internal permutation result](https://github.com/amcnamara/research-complexity/blob/d2a853179732c090d5645f446848306d4bd276ee/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-permutation/README.md) also averages over public orders. Its table-interval reports give a logarithmic state-bit cost in the total length for a different addressed table.
* [Bova and Slivovsky, v1, Theorems 6–7](https://arxiv.org/pdf/1411.5494v1#page=11) prove deterministic ordered diagram lower bounds for graph formulas via subfunction width and expansion. Here the edge predicate is complementary to a graph formula with complemented inputs. The additional issue is pointwise bounded error when the order itself varies. The explicit wiring option in [the order proof](orders.md#choose-the-wiring) uses the cited torus spectrum. The separate existence proof is elementary.
* [Razborov, 1992](https://doi.org/10.1016/0304-3975(92)90260-M) studies distributional disjointness. [Bar-Yossef, Jayram, Kumar and Sivakumar, Theorem 5.6, Corollary 5.7 and Theorem 6.6](https://people.seas.harvard.edu/~madhusudan/courses/Spring2016/papers/BJKS.pdf#page=13) relate disjointness and the information cost of AND for a fixed division of inputs. [Ďuriš et al.](https://doi.org/10.1016/j.ic.2004.05.002) treat multi-partition protocols and nondeterministic lower bounds. We need one distribution over legal words before the order, with a signed average over several cuts of each tape. The proof here counts predictions directly.
* [Sauerhoff, v2, Theorems 1–2 and Section 4](https://arxiv.org/pdf/quant-ph/0504198v2#page=3) includes an exponential classical randomized read-once lower bound for mixed weighted sum. The disjointness result uses regular quantum programs and a much smaller error threshold, with the [regularity correction in v2](https://arxiv.org/abs/quant-ph/0504198v2). Ordinary disjoint pairs can be read consecutively with constant classical width. The edge family above prevents that escape for a sufficiently large fraction of the planted law.

I searched the program and historical indices by operation and semantic similarity, then the offline academic graph and external sources for randomized read-once orders, graph formulas, induced matchings, multi-partition protocols and disjointness. The historical index warned of staleness. Snapshots were S2AG CS v2 dated 10 November 2026, arXiv 316 through 25 December and Crossref to arXiv July 2026. I checked references and citing records under available preprint and publication identifiers. Several records lacked references in the subset. The journal identifier for the information-cost paper and the Dagstuhl identifier for the quantum comparison had no local S2AG match. The comparisons with Razborov and the multi-partition paper use indexed extracts or abstracts. Later corrections, equivalence of editions and full coverage of randomized diagram bounds remain unresolved. Priority is open.

## Replay and verification coverage

Use Lean 4.19.0 with Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The pinned directories are compared before replay. Inherited scripts check their own earlier pins.

```sh
set -e
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-random-order
b=${d%/*}
p="$b/bit-random-rim"
h=d2a853179732c090d5645f446848306d4bd276ee
git diff --exit-code "$h" -- "$p" "$b/bit-recoded-rim"
python3 -B "$b/bit-recoded-rim/cover.py"
python3 -B "$p/fingerprint.py"
for f in bias orders probes; do python3 -B "$d/$f.py"; done
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Bias Orders Probes; do
    "$HOME/.elan/bin/lean" --trust=0 -j1 -t0 -DwarningAsError=true "../$d/$f.lean"
  done
)
for f in "$d"/*.md; do node graph/github_math.cjs "$f"; done
node --test graph/test_markdown_math.cjs
```

* The inherited tests return 26 comparisons, 1,568 optimal sixteen-bit masks, fourteen disjoint diagonal tests and 768 diagonal optima meeting the extra sufficient conditions. They include the bottom windows and 16,380 compiled address comparisons.
* [bias.py](bias.py) tests all 16 Boolean tables on one pair and all 65,536 on two, plus 1,743 singleton examples. [orders.py](orders.py) checks 2,832 physical support words and all 40,320 orders of an eight-vertex core with parallel edges, including an extra-visit variant. At block size two it uses the actual internal count. The asymptotic expansion estimate uses the separate graph proof. [probes.py](probes.py) checks 512 pairs differing at one physical position.
* [Bias.lean](Bias.lean) checks the exponential moment, cut prediction bound and forced-bit identity. [Orders.lean](Orders.lean) checks the variance charge given the second moment, group summation, finite mixture and tail arithmetic. [Probes.lean](Probes.lean) checks the finite probe charge from the coupling inequalities. All ten reported theorems use `propext`, `Classical.choice` and `Quot.sound`. Graph existence, matchings, conditioning, physical realization, scan reductions and inherited geometry and preparation are hand arguments with the indicated finite tests.
