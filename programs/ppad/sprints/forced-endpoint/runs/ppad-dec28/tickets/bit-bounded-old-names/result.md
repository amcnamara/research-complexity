# A width gap with eight old references

**Yes, as an author proof awaiting review.** For every fixed $`\eta\gt0`$ and all sufficiently large old widths $m$, the [successor argument](width.md) forces

```math
                     n\gt(8/3-\eta)m .
```

In particular $`\epsilon=0.15`$ works in the question. With $L$ old and $N$ new printed bits, two fixed binary names per record and bounded record overhead, this gives

```math
        N\ge(32/3-o(1))m\log_2m,\qquad N/L\ge8/3-o(1).
```

Each direction separately costs $`2n\log_2 n+O(n)`$ bits. The claim addresses [structure and locality](../../../../../../OBLIGATIONS.md). The bound applies even when the layout may first see the entire old truth vector.

## What is charged

- **Old graph.** Use the [mutual-edge convention](../../../../../../CONTROL.md). There are $4m$ old name fields across the two maps. Each record has two essential, distinct sorted arguments. Every old coordinate has at most eight named uses across both lists, including helpers, tag copies and disabled rules. It suffices to cover a family with fixed tables, the same blue source edge and either no other edges or one detached blue–red–blue path.
- **Printer.** Fix the width and every printed output bit before seeing the old names. Allow any constant or positive or complemented copy of one old printed bit. Count every occurrence and every physical name field. Target locality is at most two. Use of target vertex coordinates is unrestricted.
- **Labels and crossings.** Require a valid zero source and an exact directed subdivision plus isolates preserving zero and every embedded word's colour. The embedding may vary with the instance. Both requested normalisations work. For old signed imbalance $`\delta`$ and $`h=2^{m-1}`$ these prescribe $`(h+\delta,h)`$ or $`(3h/4+\delta,3h/4)`$ in blue-to-red then red-to-blue order. The proof uses only a common total on the tested inputs, where $`\delta=0`$. No stretch bound or matching is used.

The cost belongs to this representation requirement. The signed change on each replacement path telescopes to the endpoint colour difference for **any** subdivision. That geometric cancellation gives no need for a printer or a particular layout. A decision procedure can answer blue throughout the tested family. No unrestricted separator bound follows.

## What changed

I wrote the earlier subdivision, copy and width tests, including [the essential-input argument](../bit-essential-inputs/result.md) at `547f1e8f361a90463962eb286f2c8baf793c7a76`. My starting revision here was `92ff69dd0cd668417059b12c48cbbf1df2c48b7b`. Before new comparisons I expected that copying whole old fields would obstruct the earlier global concentration, but that an iterate image bound might leave room to hide a few switches.

The obstruction is real. Literal whole-name copies must name at least $`m/2`$ different addresses. Also, a cube of independently editable old name digits can have dimension at most $4m$. The [capacity tests](tests.md) attain $`4m-o(m)`$ with one common source edge. A subset of the changes moves endpoint bits independently. Across $`O(\ell^{1/4})`$ base prints for $`\ell=\lceil\log_2m\rceil`$, almost all printed positions individually move a blue endpoint. These are different claims about simultaneous freedom and sensitivity.

The [new proof](width.md) replaces the iterate estimate with a charge for fixed reads.

1. [Bounded switches](controls.md#reciprocal-switches) use neighbouring layers and reciprocal names. A lower positive input or an upper negative input can impose a condition on the same witness. We pay for the other incidence of the red word. A separate two-digit comparison forces almost all low digits to occur somewhere in the successor.
2. [Removing rows](width.md#2-stop-the-propagation-through-fixed-fields) leaves at most $`2n-4m+o(m)`$ active fields in the retained rows, in the sense of an arbitrarily small fixed linear slack. Each retained row except a small boundary needs an outgoing fixed read **within** the retained set. An active field there can block at most one candidate through its two fixed ports. Blocking both switch orientations costs two offset incidences. Comparing $2m$ candidates to $`3(2n-4m)/2`$ losses, up to the same slack, gives the coefficient $`8/3`$.
3. [Local repairs](width.md#5-repair-the-other-reads) avoid reads into a bounded protected set. Matching adjacent layers after the layout is fixed prevents one forbidden old destination from ruling out an entire field's choices. A repeated literal can transfer a hit to another field. Charging these difficult steps gives bounded repair size. Sparse selection then leaves $`m/(\log m)^{O(1)}`$ disjoint switches.
4. [The predecessor lists](width.md#7-use-the-actual-predecessor-addresses) count even addresses reached after a switch changes. Two switches escape every common list. Opposite conditions on the shared witness would preserve all the source path's crossings while demanding two more on a detached path.

On the larger family allowing many detached paths, [the physical count](uses.md) also forces all but $`O(L/\log\log m)`$ old positions into **both** maps at linear width. Injective address assignments keep the mixed prints under the cap. A rank bound explains why the same terminal-label test with whole-record mixtures cannot simply demand a unique detached path. With a separate block scale, one copy overall forces $`\Omega(m\log m)`$ vertex width. The [two-copy upper comparison](../bit-two-map-copies/result.md) at `4d2e694bf4e6138bec5ed0b127c59a4cf38a30c5` remains linear and unspecialised to the cap. The leading constant is open.

## Prior comparisons and coverage

- [Aracena et al., v1, pp. 3 and 5, Theorem 1](https://arxiv.org/pdf/2511.11174v1#page=5) constrain the image size of a nonbijective automata network with bounded interaction indegree. Compare the [journal identifier](https://doi.org/10.1007/s11047-026-10064-x). [Enciso and Just, v2, Theorem 1](https://arxiv.org/pdf/0711.2799v2#page=3) construct cooperative networks with both degrees at most two and exponential periods. These results concern the dynamics of one map. Our restriction is on named occurrences across two lists and the charged conversion is a literal projection of their descriptions.
- [Liao, Sotiraki and Zampetakis, v1, Definition 3.7 and Theorem 3.11](https://arxiv.org/pdf/2612.13413v1#page=10) concern exact search at fixed locality. [Yoon-Jong Lee, v1.0.0, Theorem 4.1 part (1b)](https://zenodo.org/records/25293698/files/Main.pdf#page=10) gives the locality-two search comparison, checked on the indexed primary pages. The present argument imposes extra conditions on the full graph, crossing counts and printed use of each bit.
- The [three-use comparison](../bit-linear-uses/verify.md) at `88c2a2a5a876348c1a8fd3105b7e2ec99d3f5c34` constrains the **target**, allows computed routing in its linear upper bound and has no crossing normalisation. Here the eight-use test concerns the **input**. The [paired-name obstruction](../bit-linear-subdivision/bounds.md) at `dd920eac518286780f7b67a218f8b4541a422786` and the [earlier sparse comparison](../bit-live-digits/result.md) at `5b7a7298b5c918b3cc38992efcabe36fd978db87` did not control this input load.

I checked published program records, historical and semantic search, the offline academic graph and current public sources for bounded-degree networks, input reuse, exact local endpoints and the rectangle rank argument. The historical index reported staleness. The graph reported S2AG CS v2 from 2026-11-10 with citing years starting in 2020, arXiv 316 through 2026-12-25 and Crossref to arXiv from 2026-07. I checked incoming and outgoing leads by preprint and available DOI for the automata, cooperative network and local search comparisons, the Zenodo identifiers and the communication survey. Coverage was partial, especially for recent works and older references. I did not verify equivalence of editions. Priority is open. No external theorem is needed for the bound.

## Verification and next decision

The [Boolean checks](Gates.lean), [fixed-read charges](Closure.lean), [repair lemmas](Repairs.lean) and [injection and rank estimates](Names.lean) have $19$ axiom reports using at most `propext`, `Classical.choice` and `Quot.sound`. The allocation, probability estimates, proof that every required repair has a legal choice, application to whole graphs and asymptotic combination remain partly or wholly by hand.

[Controls](controls.py) checks $256$ digit comparisons, $144$ switch prints and $64$ endpoint movements with $`8{,}960`$ old references per print. Both motion banks and the tag reach eight. [Separation](separation.py) checks $108$ more permuted prints, a two-step repair, a sample of a $160$-digit independent cube and $64$ further individual moves. Its small successor probe checks confinement only. [Batches](batches.py) checks $192$ diagonal and mixed prints. These are finite tests, with no independent review credit.

Replay with Lean 4.19.0 and the sibling Mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -e
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-bounded-old-names
node graph/github_math.cjs "$d"/*.md
for f in "$d"/*.py
do
    python3 -B "$f"
done
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
cd lean
for f in ../"$d"/*.lean
do
    ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$f"
done
```

**Next decision.** Does a strict gap over $`5/2`$ survive a cap of **four** across both old maps? With two names at every record, $4m$ uses then force exact balance at every coordinate. A single redirected read can no longer use a spare destination. A first test would replace the individual repairs by exchanges preserving the counts, including the helper and tag distribution.
