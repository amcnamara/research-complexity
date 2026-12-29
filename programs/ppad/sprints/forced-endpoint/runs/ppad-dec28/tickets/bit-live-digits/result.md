# A live address costs more than a printed copy

**Candidate obstruction for [structure](../../../../../../OBLIGATIONS.md), with a consequence for locality.** Width $`(5/2+o(1))m`$ fails for general source-valid graphs. In the fixed literal format at locality two, exact directed subdivision with preserved colours and either prescribed crossing count requires, for all sufficiently large $m$,

```math
                 n\gt 2.51m,\qquad
                 N\ge 10.04m\log_2m-O(m),\qquad
                 \frac NL\ge 2.51-O(1/\log m).
```

Here $`m,n`$ count bits in a vertex and $`L,N`$ count bits in the two complete descriptions. **Three old edges suffice** for the lower bound. Every endpoint in these tests is blue, the graphs are acyclic and every path has length at most two. The coefficient is a lower bound. Its optimal value is open.

## Scope and accounting

Use the [mutual-edge and source conventions](../../../../../../CONTROL.md). A valid zero source is required on both sides. The input maps $`S,P`$ have $m$ records each and the output maps $`F,G`$ have $n$ each. A record contains two zero-based binary input names, a truth table and at most constant extra data, including any arity. Allow ignored arguments and sorted distinct names. Use widths $`\ell=\lceil\log_2m\rceil`$ and $`w=\lceil\log_2n\rceil`$, allowing bounded extra high padding. Including any fixed logarithmic headers,

```math
             L=4m\log_2m+O(m),\qquad N=4n\log_2n+O(n).
```

Each output direction alone costs $`2n\log_2 n+O(n)`$, hence at least $`5.02m\log_2m-O(m)`$ bits. These length inequalities follow by monotonicity of the lower estimate for large $n$. They charge every field, including redundant occurrences.

For each $m$, fix $n$, the layout and the source of every literal before seeing the input. Each printed bit can be a constant or any old printed bit with either sign. Allow arbitrary omission, repetition, fan-out of vertex bits and nonuniform choice of the layout. Require a legal output print whose graph is exactly the directed subdivision plus isolates. Embed every old vertex injectively, preserving zero and the first bit. The directed replacement paths have disjoint interiors avoiding the embedded vertices. The embedding may depend on the full instance. No stretch cap, matching condition, prescribed encoding of other labels or decoder is needed.

Write $`h=2^{m-1}`$ and $`\delta`$ for the old number of blue-to-red crossings minus the reverse count. The two prescriptions, in this order of directions, are

```math
                     (h+\delta,h),\qquad (3h/4+\delta,3h/4).
```

Either one, fixed at each width, gives a common total $`T\ge h`$ on the sparse tests since $`\delta=0`$. Just this common lower-bounded total on the specified tests suffices. The [variation argument](spread.md) also treats a larger family. For $`0\le s\le\lfloor m/10^6\rfloor`$, allow up to $`1+2\cdot2^s`$ edges and a total varying over an interval of length $`2^s`$ above the same floor. This uses the sparse refinement below. The graph and colour guarantees remain exact.

## Proof and adverse cases

1. **Force occurrences.** [Capacity, Section 1](capacity.md#1-many-variable-positions-in-the-successor) uses the [two-digit test](../bit-subdivision-width/proof.md#step-2-force-occurrences-even-with-unlimited-reuse) at `c74266c09c0979b41a8743d3b0b73af4a580e25a`. For $`n\le2.51m`$, all but $`O(m)`$ of the $`4m(\ell-12)`$ low name digits from the two old maps must occur in successor names. Two omissions in different rows would otherwise have to share a predecessor record for every such pair.
2. **Count fields and their outputs.** [Concentrating the reads](capacity.md#2-concentrating-fields-with-shared-digits) on a fixed blue edge leaves at most $`(4.02+o(1))m`$ large successor fields. Giving each digit a single chosen occurrence deals with shared and complemented copies. Packing forces at least $`3.9795mw`$ digits into retained fields with a unique occurrence in the entire successor print. A different setting concentrates these fields on rare addresses. The [second image](capacity.md#4-the-second-image) still needs at least $`2^{m-2}`$ distinct heads. Only $`1.082m`$ retained fields can then lie in rows whose output indices are in the set of possible reads $R$.
3. **Choose the old wiring.** [Simultaneous selection](selection.md) samples compatible reciprocal indices before seeing $R$. For the promised version apply [the blue controls](blue.md) throughout, replacing the original XOR table by NOR, changing the helper defaults, and charging an extra return record when needed. After deleting conflicts, $`\Omega(m/w^4)`$ disjoint pairs of old records can each switch between two opposite requirements on the same witness bit. One name digit moves between actual opposite signals. Each switch can affect future successor iterates only inside its own region, away from colour. The address set of an exceptional read is determined before excluding interactions between regions.
4. **Charge the reverse direction.** [The segment argument](arms.md#separating-the-effects-of-different-arms) counts both the printed predecessor record of length $`C=2w+O(1)`$ and the coordinates it can read after one switch, as well as its returned position. For $a$ independent regions it forces $`a(a-1)\le n(3+5C)^2`$. Otherwise two conflicting settings each spend every crossing on the source path, while a compatible combination preserves the shorter segment and forces a separate blue–red–blue path. This contradicts the count. The lower bound on $a$ exceeds this capacity for large $m$.

The [original two-record equations](arms.md#old-records) alone could leave mixed endpoints. The [replacement equations and revised deletion budget](blue.md#charging-the-return-record) ensure a shared red middle vertex. Thus the proof uses the promise throughout. The different input settings charge **one and the same** projection. Only the proof chooses random auxiliary objects, by averaging to obtain deterministic tests against that layout.

For the full domain and $`n=O(m)`$, the [previous physical use bound](../bit-linear-subdivision/bounds.md#4-what-if-the-printer-repeats-bits) at `dd920eac518286780f7b67a218f8b4541a422786` additionally forces all but $`O(L/\log\log m)`$ old positions into **each** new map. That argument uses larger comparison graphs and counts possible terminal labels for a common predecessor. The three-edge proof uses the direct predecessor record bound instead. The [earlier segment test](../bit-linear-subdivision/control.md#two-directions-of-the-path-test) used a common forward orbit. Here even the successor words can differ.

## Reducing the test to one or three old edges

The [blue placement](blue.md) first uses five edges at the baseline for its second-image estimate. The following modification avoids ever invoking correctness on that baseline. It preserves the stated $`1.082m`$ bound for the **same** set $R$.

After sampling the compatible pairs and fixing nonadjustable positions, make the default helper choices of [selection Section 3](selection.md#3-realizing-the-baseline-before-choosing-the-arms) with [the blue tables](blue.md#local-equations). Regard this as an assignment of bits only. All kept fields are in the weight tails $`\mathcal P`$. Now take one compatible pair with $`i\ne j`$ and eligible $`S_i,P_j`$, without testing visibility. Such pairs exist because the [degree count](selection.md#2-compatible-pairs-before-deleting-any-rows) starts at $`1.995mD`$, loses at most $`0.206(1.001)mD`$ to ineligible and reserved records and at most $m$ to equal indices.

Change only adjustable digits of the four names of $`S_i,P_j`$. Plant the reciprocal pointers and use a fixed successor requirement $`A=t\oplus r,B=t`$. The sampled bits are compatible at the ports. The two offsets can select their helpers by the uniform subcube property, since at least $`0.799w`$ positions are adjustable in each. The result has just the source edge and **one** detached path, at $`r=0`$. Apply correctness to this input.

At most $4k$ old digits changed. Each has a unique occurrence in $F$, in a kept name. All other fields retain their previous values. Let $E$ be the legal input indices read by those changed fields. The whole successor now reads only $`R\cup E`$, with $`|E|\le4k`$. Among rows of $R$, the $V$ kept fields read only $`\mathcal P\cup E`$. The extra rows in $E$ cost at most $`2|E|`$ more inputs. Hence the number of inputs determining $`F^2`$ is at most

```math
                2|R|-V+|\mathcal P|+12k .
```

All heads except possibly the first of each path lie in this second image. There are at least $`2^{m-1}-2\ge2^{m-2}`$ of them after subdivision. As $`12k=o(m)`$, the [visibility calculation](capacity.md#4-the-second-image) is unchanged, absorbing this term into the vanishing error. Undo the four temporary settings. Membership in $R$ depends only on fixed positions and the weight tails, so the ensuing selection uses exactly the visibility bound just proved.

For the final two-arm comparisons only the four settings with both chosen arms active need to be legal targets. On the diagonal there is just the source edge. Off it there is also the one detached path. In counting [predecessor reads](arms.md#separating-the-effects-of-different-arms), idle and single-switch strings may be inspected as raw records, ignoring out-of-range names. For the escaping pair every actual read on a tested input is among these codes, because at most one switch affects the record. Likewise successor confinement is needed only between tested settings. The separate first-stage comparisons already use one or three edges. In [the variation argument](spread.md) the temporary requirement gives only $`2^s`$ detached paths, yielding the claimed smaller family there too.

## What the width excludes

At the same `c74266c09c0979b41a8743d3b0b73af4a580e25a` revision the [previous lower bound](../bit-subdivision-width/proof.md) was $`5m/2-O(m/\log m)`$. The following comparison constructions there require each old name bit once per direction and each table bit once overall.

| Old descriptions | Width at locality two | Reason the test differs |
|---|---|---|
| [One fixed blue edge with arbitrary names](../bit-subdivision-width/singleton.md) | $`(5/2+o(1))m`$ | Identical signals make arbitrary reads within the designated ranges harmless, even with a path of length $`\Theta(2^m)`$. |
| [Dense involutions](../bit-subdivision-width/dense.md) | $`2m+39`$ or $`2m+44`$ with two names and four truth bits per row | The payload labels are reused on short cycles with stretch at most five. |
| All source-valid descriptions | $`n\gt2.51m`$ here | A single active digit can change whether a detached component exists. |

The [two-copy construction](../bit-two-map-copies/result.md) at `4d2e694bf4e6138bec5ed0b127c59a4cf38a30c5` still gives a candidate linear upper bound, with the same locality and either offset. This sharpens a cost within that representation class. The signed sum on a replacement path always telescopes to the difference of its endpoint colours, irrespective of the labels, physical uses or crossing total. No separator is required to print a graph or perform this normalisation. A constant blue answer suffices on the whole lower-bound family. Free redesign and the unrestricted separation question remain open.

## Prediction and prior work

I wrote the earlier padding, exact subdivision, copy-count and width comparisons, including both restricted constructions above. Before further comparisons I predicted that serial access to the printed data and a rotating store could attain five halves even on live reads. My first test was to move a proposal with one name digit while keeping a long path possible. The competing concern was loss of access to the other wires under concentration. A changed hidden label can affect mutuality, so hidden digits alone did not refute the prediction. Pairing incompatible requirements and counting all possible return reads does.

- [Jahanjou, Miles and Viola, Local reductions, v3, Theorem 1](https://arxiv.org/pdf/1311.3171v3#page=3) controls the locality of generating a clause from its index. The [2015 publication](https://doi.org/10.1007/978-3-662-47672-7_61) is a bibliographic comparison. The width and two-map printing conditions here are separate.
- [Liao, Sotiraki and Zampetakis, v1, Definition 3.7 and Theorem 3.11](https://arxiv.org/pdf/2612.13413v1#page=10) give the exact endpoint convention and a fixed-locality completeness result. [Lee, v1.0.0, Theorem 4.1 part (1b), pp. 10–12](https://zenodo.org/records/25293698/files/Main.pdf#page=10) gives a locality-two search reduction. I checked the latter through locally indexed primary pages. The search guarantees do not require a fixed literal print with these preserved colours and crossing totals.

I checked the program and historical indexes, semantic search, public literature and the offline academic graph for local reductions, exact endpoint maps and address projections. The historical graph reported staleness. S2AG CS v2 was dated 2026-11-10 with citing years from 2020, arXiv 316 had updates through 2026-12-25 and the Crossref mapping was from 2026-07. Both citation directions were checked under the preprint and DOI records, including the 2015 DOI and Lee's concept and version DOIs. Incoming leads were sparse outside local reductions and reference lists incomplete. I did not establish edition equivalence or priority.

## Verification and replay

This is an author proof awaiting independent review. [Segments.lean](Segments.lean) checks survival and colour agreement, [Budget.lean](Budget.lean) the disagreement permutation and margins, [Footprints.lean](Footprints.lean) the predecessor and conflict counts, [Blue.lean](Blue.lean) the corrected Boolean rules and losses, [Images.lean](Images.lean) the second image and variation estimates, and [Sparse.lean](Sparse.lean) the input count after changing four names. The axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. The simultaneous assignments, probability estimates, graph placement, correspondence with printed records and asymptotic combination remain hand arguments.

[arms.py](arms.py), [adverse.py](adverse.py) and [budget.py](budget.py) check the initial controls, changing predecessor inputs and conditional disagreement counts. [blue.py](blue.py) found just the predicted paths on $`4{,}097`$ prints, including $`2{,}112`$ active one-digit changes toggling a detached path. These are finite implementation checks. Replay from the checkout root with Lean 4.19.0 and the sibling Mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -e
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-live-digits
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

**Next decision.** Does the gap above five halves survive when every named argument of every old two-input table must be essential? The present proof uses unrestricted names of constant tables to concentrate the reads. A replacement would need both independent digits and enough forced heads under this requirement.
