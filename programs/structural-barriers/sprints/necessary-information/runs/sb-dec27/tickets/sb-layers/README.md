# How much does the last unread bit matter?

[REDESIGN](../../../../../../OBLIGATIONS.md) · sb-dec27 / sb-layers · Candidate, 27 December 2026 · [Proof](layers.md) · [Replay](replay.py) · [Lean](Layers.lean)

**The longest run determines the threshold.** The reader has any ordered pair of addresses, possibly equal. It wants the bit at the address selected by a public function of the weight of the observer's $`h=2^n-1`$ raw bits. Call an adjacent pair of weights a change if the function differs there. Suppose all changes lie within $`o(h)`$ of $`h/2`$. Let $L$ count the most consecutive changes, zero for a constant function. The best worst-input success with bounded observer communication is

```math
1-\frac{L}{4(L+1)}+o(1).
```

Two observer bits suffice. Any feasible fixed positive improvement over the leading term costs $`\Theta(\sqrt h)`$ observer bits. This gives $`7/8`$ for majority, $`5/6`$ for two consecutive changes and $`3/4`$ in the limit for a growing run. Separated isolated changes still give $`7/8`$.

The supplier is silent. Inputs precede public randomness. The observer privately probes individual bits in any adaptive order, with free rereads. Arbitrary turns are allowed. Every visible choice is charged in a public binary tree. On every path the reader sends at most $n$ bits, all before full inspection. Allowing the reader to reply after inspection gives exact success with two observer bits by sending the selector and then answering the requested address. The lower bound concerns this timing constraint. It leaves unrestricted implementations open.

## Where the proof could fail

The construction leaves a random bit unread and divides the risk of a wrong request between the weights incident to each change. For the converse, **check the restriction of each transcript group first** in [equations (3)–(4)](layers.md#pair-executions-separately-at-each-change). The final location and even the change under consideration can depend on the pair at a fixed table. Only after grouping by identical compatible reader sets can one restrict the table side alone. The deadline preserves the reader set when the last bit flips.

Equation (5) centers scores at the mean of the actual weight layer. Equation (6) charges the density lost inside that layer. This avoids paying for a rare weight in the entire cube. The hard input law uses equal mass on the weights in one longest run, independently of the public coins. The events for distinct changes are disjoint at each seed, so (9) accumulates the error without multiplying the slack by $L$.

**Scope and next decision.** Independent review should test the pairing, the density normalization and the order of averaging. Even one change outside the central regime can behave differently. For OR, request using the OR of all but a uniform omitted bit. A mistake is possible only if the omitted bit is the unique one. A fair answer on a mistake guarantees success at least $`1-1/(2h)`$. The present bounds leave open a sharp cost for vanishing improvements. A separate test would fix strict majority and ask for the cost at $`7/8+\epsilon_h`$ as $`\epsilon_h\to0`$.

## Earlier guarantees and priority

* [The parity deadline](https://github.com/amcnamara/research-complexity/blob/9d8dca95bb748079177120f56d3c33f5ab6fe446/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-deadline/deadline.md) gives the $`3/4`$ threshold on the full cube. We reuse its reader sets, two directions of replay and logarithm estimate. Global parity itself changes at the extremes and lies outside this hypothesis. [The majority argument](https://github.com/amcnamara/research-complexity/blob/7129892ba9f625dfab1ff7e095a593357a2bfbca/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-majority/majority.md) pairs two middle layers for exact deterministic recovery. Here the same pointwise randomized protocol must work on all incident weights.
* Podder, Yao and Ye bound classical query bias for distinguishing two weights in [v2, Theorem 1.5](https://arxiv.org/pdf/2309.11279v2#page=5) and [ISAAC 2023, Theorem 5](https://drops.dagstuhl.de/storage/00lipics/lipics-vol283-isaac2023/LIPIcs.ISAAC.2023.55/LIPIcs.ISAAC.2023.55.pdf#page=4) ([journal record](https://doi.org/10.1007/s00037-025-00263-w)). For adjacent central weights and $`h-1`$ queries the upper estimate allows constant bias. These bounds price queries to distinguish weights. Here the observer can finish reading, and the reader must recover an addressed value after its own messages have ended.
* [Impagliazzo, Moore and Russell, v2, Lemma 1](https://arxiv.org/pdf/1205.0263v2#page=1) bounds squared first-level biases on the cube. Applying this directly would include $`\ln(2^h/\binom hw)`$ in the cost, which can exceed $`\sqrt h`$ even at distance $`\lfloor h^{9/10}\rfloor`$ from a middle weight. The moment estimate itself is known. [Barber, v3, Theorems 4–5](https://arxiv.org/pdf/2404.06457v3#page=5) treats centered exchangeable variables. The nonnegative case of Theorem 5 with Cauchy–Schwarz gives (5). The [journal article](https://doi.org/10.1214/24-ECP620) has an [erratum](https://doi.org/10.1214/25-ECP715) whose text I could not verify. The comparison uses the August 2025 preprint. [Lee and Kim, v2, Theorem 1](https://arxiv.org/pdf/2608.04900v2#page=3) gives a sharper signed estimate using projection perpendicular to the constant vector. The proof here derives the needed inequality directly.
* For a first reader message of $`a=n`$ bits and only $`m=2`$ choices, [Miltersen, Nisan, Safra and Wigderson, journal Lemma 13](https://www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/MILTERSEN/JOURNAL/final.pdf#page=13) needs more copies and [Sen and Venkatesh, journal Lemma 4](https://webhome.cs.uvic.ca/~srinivas/papers/sen.pdf#page=15) incurs additive error $`\sqrt{a\ln 2/(2m)}`$. This already fails for a fixed opening message. The protocol can also start with the observer.

**Search limits.** Started at `8b81a570d56be7e7362b5385264ca1180d8f3c9c`. Searched program and historical records, public papers, formal declarations and the [academic index](../../../../../../../../graph/knowledge/README.md#academic-graph) for symmetric query complexity, last adaptive probes, parity, indexed membership, first-level bias, exchangeable Hoeffding bounds and sampling without replacement. Local and DOI vectors were stale. Coverage included S2AG CS v2 dated 10 November 2026 with citing years from 2020, arXiv 316 with updates through 25 December and July 2026 Crossref links. Citation and reference searches resolved the two-weight preprint and journal record to the same 50 references and one citation. The conference DOI missed. The two concentration preprints had metadata only, with no S2AG match for the Barber article or erratum DOI. The cube lemma had eight citing matches, the membership conference version 69 and the Sen–Venkatesh preprint 23. The latter two journal identifiers missed. Priority remains open.

## Verification

From the checkout root with Python 3.14, Node, Lean 4.19.0 and the compiled sibling Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`, run

```sh
dir="$PWD/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layers"
python3 -B "$dir/replay.py"
node graph/github_math.cjs "$dir"/*.md
node --test graph/test_markdown_math.cjs
(
  set -e
  obj="$(mktemp -d)"
  trap 'for f in "$obj/Deadline.lean" "$obj/Deadline.olean"; do [ ! -f "$f" ] || unlink "$f"; done; rmdir "$obj"' EXIT
  git show 9d8dca95bb748079177120f56d3c33f5ab6fe446:programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-deadline/Deadline.lean > "$obj/Deadline.lean"
  export LEAN_PATH="$obj:$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
  cd lean
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true --root="$obj" -o "$obj/Deadline.olean" "$obj/Deadline.lean"
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true --root="$dir" "$dir/Layers.lean"
)
```

**Finite tests.** Exact counts check the split for all 256 selectors and all 128 tables at $`h=7`$, with a separate answer check over all ordered pairs, and 2,666 central runs through $`h=127`$. On one interactive tree the final position changes with the pair on 82 tables and the step changes on 50. Of 6,272 executions, 672 omit the last probe. Flipping the bit changes the leaf in 5,600 cases and preserves the reader set in all cases. The replay checks 90 nonempty group restrictions and the disjoint error sum for all 16 selectors satisfying $`d\le1/2`$ with a common decoder per selector. This is a stress test of the counting argument.

**Formal boundary.** `Layers.centered` derives the score estimate from the restricted moment premise and sign predictions. `Layers.step` proves (8) from the replay counts, squared bias bounds and decoder inequality, using the pinned `Deadline` module. `Layers.longest` proves the final bound given incidences, disjoint error accounting and per-step bounds. `Layers.request` verifies the risk inequality including endpoints. All four report only `propext`, `Classical.choice` and `Quot.sound`. Adaptive replay, the product restriction, the full layer moment estimate, the translation to scores and counts, and averaging over seeds remain hand proofs.
