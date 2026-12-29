# Which size bound matters for the signed threshold?

The uncapped printed decision is **PP-complete**, even for two boxes per dimension in each half, radius zero, and a fixed supplied full triangle. The restriction to small boxes has a different classification. If the box side is polynomial in the printed length, a change of search graph gives a reduction to the common first bit at fixed locality, with **no radius bound**. The converse holds already for constant box side. This is a candidate for [alternative](../../../../../../OBLIGATIONS.md) in the [forced endpoint sprint](../../../../SPRINT.md).

## Claims and dependencies

Here $N$ includes the binary geometry, every gate and wire and any supplied address. A box has side $S$, each half contains $`t\times t`$ boxes and the search radius $R$ is in box units. Nonzero box counts must agree in sign in each half. Every box containing a full triangle must have a nonzero box in its own half within distance $R$. The decision tests positivity of the signed count $d$ on the right.

| Restriction | Consequence | Evidence |
|---|---|---|
| No geometric cap, even $t=2$, $R=0$ | PP-complete with or without a supplied answer | [Explicit lists both ways](maps.md) |
| Restrict instead to $`d\in\{-1,2\}`$ or $`\lvert d\rvert\le N^c`$ for a fixed positive integer $c$ | Total languages mapping into the promise are exactly SPP | [Signed slots and bounded gaps](maps.md#a-restriction-on-the-count) |
| $`S\le N^c`$, arbitrary legal $R$ | Maps to the common first bit at locality $12$ | [Box matching](boxes.md#pair-crossings-in-each-box) and the [reviewed trace comparison](https://github.com/amcnamara/research-complexity/blob/1ab26ca31db20960d262f325e7ac7810cec5323b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-agreement/review.md) |
| $S=36$, $R=0$, no face supplied | Equivalent to that common bit | [Routing and placement](boxes.md#place-a-labelled-graph-on-constant-boxes) |
| $S=36$, $R=t-1$, arbitrary face supplied | Equivalent to that common bit | [Fixed pair after tripling](boxes.md#what-changes-when-a-face-must-be-supplied) |
| $`S(R+1)\le N^c`$, arbitrary face supplied | Polynomial-time extraction by a clipped perimeter | [Earlier result](https://github.com/amcnamara/research-complexity/blob/2a0932b4734483f486e215e0be9581e65cfb017a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-neutral-patches/result.md#an-observable-valid-on-every-component) |

All maps are deterministic, uniform and exact, with arbitrary decisions off promise. Equivalence means a many-one map in each direction, on the indicated domains. The first row uses a PP language agreeing on the promise and promise-preserving hardness. The second row makes a statement about reductions from total languages. A polynomial bound on a **count** can coexist with exponentially many cancelling faces and exponentially long perimeters.

## What the fixed witness shows

I wrote [the perimeter result](https://github.com/amcnamara/research-complexity/blob/2a0932b4734483f486e215e0be9581e65cfb017a/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-neutral-patches/result.md) and [the signed seam analysis](https://github.com/amcnamara/research-complexity/blob/e71d3d57dbaef663bfa9eed7e290b913542a1a67/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-relative-boundary/decision.md). Before comparing sources I predicted that three signed seam pairs per word and one bias pair would keep both bottom boxes charged. The adverse cases were ties, a single word, the exterior corner, and wiring that might require a separate gate list per word. The later comparison by matching perimeter crossings was prompted by the internal agreement result.

The forward construction has right sum $3G-1$ and left sum $2-3G$ for strict majority gap $G$. In particular the tie case is promised and negative on the right. The complete set of full face addresses is the same at each fixed input width. The bottom exterior arc always terminates at the same fully labelled face. Thus even a polynomial-time decoder using the entire printed list plus **any** original answer would give $`\mathrm{P}=\mathrm{PP}`$ on this uncapped problem. The converse holds by ignoring the answer and using the PP extension. This is stronger than a local-view counterexample. It uses a polynomial-time way to supply one legal answer on every hard image.

The earlier clipped-perimeter proof charges $4S(2R+1)$ labels. The new comparison pairs all opposite perimeter crossings **within each box** and leaves only its surplus ports as endpoints. It pays for one box at a time in the printed maps. A supplied original triangle can belong to a box for which the new graph gives no answer. This distinction is necessary to interpret the two constant-side rows.

## What a reverse transfer would imply

For [the fixed-locality control](../../../../../../CONTROL.md), both output values have polynomially checkable certificates on the promise. Guess a nonzero endpoint, check both compositions and read its first bit. The signed sum of incoming minus outgoing incidences over red vertices is also a GapP function. Red internal vertices, loops and isolates contribute zero. If all answers are blue the sum is zero. If all are red it is one since the only omitted imbalance is the blue source. Hence **every total language mapping into the control lies in SPP and in both NP and coNP**. This applies even if locality is dropped while keeping polynomial-size explicit maps and a polynomial-time label.

Consequently a promise-preserving polynomial map in the other direction, from the unrestricted signed threshold into that control, would imply

```math
\mathrm{PP}=\mathrm{SPP}=\mathrm{NP}=\mathrm{coNP}.
```

Indeed PP-hardness puts PP inside each of the other classes. Positivity of a characteristic gap puts SPP in PP. For NP use one selector bit to accept all words on one branch and exactly the valid witnesses on the other, giving strict majority exactly for existence. Thus PP equals NP and inclusion of NP in coNP gives equality by complementation. This is a necessary consequence, with no assertion of separation.

Even a general polynomial-size search presentation with at least one polynomially checkable answer and a polynomial-time bit decoder correct on **all** those answers would put the uncapped PP-hard family in NP and coNP by the same certificate argument. It would need an additional signed identity to give the SPP conclusion. The fixed-witness argument above uses the original graph, so it does not supply a known answer to an arbitrary new presentation.

## Status and comparisons

* **Counting.** Fenner, Fortnow and Kurtz, [JCSS 48(1), February 1994, pp. 116–148](https://doi.org/10.1016/S0022-0000(05)80024-8), give the gap framework. In the [author PDF](https://www.cse.sc.edu/~fenner/papers/gaps.pdf#page=11), Proposition 4.2 tests positive gap, Definition 5.1 specifies SPP, and Theorem 5.9 identifies Gap-Few with SPP. This last established theorem is used in the bounded-count row. Akmal and Williams, [v2, 15 November 2021, abstract and introduction](https://arxiv.org/pdf/2107.02748v2#page=1), distinguish strict from weak majority for SAT. See also [FOCS 2021](https://doi.org/10.1109/FOCS52979.2021.00103). Our starting lists are unrestricted Boolean circuits. We gave the direct completeness argument to keep the treatment of ties explicit.
* **Geometry.** Friedl, Ivanyos, Santha and Verhoeven, [v1, 24 May 2005, Definition 8, Theorems 1–2 and Fact 3](https://arxiv.org/pdf/quant-ph/0505185v1#page=5), give the signed boundary flow. The [journal article](https://doi.org/10.1007/s00224-008-9121-2) appeared in volume 45 in 2009. The use of planar rerouting is attributed [with the construction](boxes.md#attribution-and-replay). The [Chen–Deng report](https://eccc.weizmann.ac.il/eccc-reports/2006/TR06-037/index.html) is dated 10 February 2006. I checked indexed passages of Lemmas 3–4 and Mehrabian's detailed proof. The report server was intermittently unavailable. I did not check numbering in the [ICALP version](https://doi.org/10.1007/11786986_43) or journal version. The 2025 [withdrawal of an analytic degree preprint](https://arxiv.org/abs/2307.08724) concerns a different model and supplies no premise here.
* **Scope of the internal comparison.** The [labelled trace lemma](https://github.com/amcnamara/research-complexity/blob/b0788d5989d3f34732c4eefdc782c913de70b683/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-agreement/traces.md) and [its check](https://github.com/amcnamara/research-complexity/blob/1ab26ca31db20960d262f325e7ac7810cec5323b/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-agreement/review.md) concern the compilation after all answers have labels. They do not establish the new perimeter matching or the layout direction. This ticket has no independent review. The opening prediction, later graph comparison, formal coverage and priority evidence are separate.
* **Coverage.** Program and history searches included signed seam, majority circuits, signed counts and GapP. Semantic search for a succinct Sperner winding threshold returned unrelated winding paths and majority results. The history index reported staleness. The [academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph) used arXiv release 316 with updates through 25 December 2026, S2AG CS dated 10 November 2026 with citing years from 2020, and Crossref links from July 2026. Title searches included winding number, Brouwer degree, Sperner counts, majority and gap-definable classes. Both citation directions were queried. The Akmal–Williams preprint had nine citing records and 52 references locally. The 1991 [gap conference record](https://doi.org/10.1109/SCT.1991.160241) had 26 citing records and no local references. The Sperner flow record and the analytic preprint had no local edges. The FOCS, JCSS and both Chen–Deng publication DOIs did not resolve locally. Current external searches and primary statements supplemented these gaps. Priority for the particular restrictions and size bounds is open.

## Verification boundary

* [Seam.lean](Seam.lean) proves the exact length and downward sum of a list of signed slots, including the tripling, bias and padding. It proves the two nonzero box votes, the Boolean gap formula and strict majority after adding one neutral coin pair per padded row. The axiom reports list `propext` and `Quot.sound` for `biased` and `boolean`, plus `Classical.choice` for `boxes` and `reverse_majority`.
* [Ports.lean](Ports.lean) checks rank matching and the placement deductions. The reports list `propext` for `mate_reverse` and `same_half`, with `Quot.sound` also for `has_end`, `vote` and `threshold`. The vote theorem takes agreement and conservation as hypotheses. Neither file formalizes the full grid compiler or the complexity-class statements.
* [Gate and face controls](maps.md#finite-replay) and [routing controls](boxes.md#attribution-and-replay) are finite. For the general claims use the hand proofs of the circuit layouts, incidence, uniform costs and promise maps. No oracle lower bound is used as a printed lower bound.

From the repository root with the pinned Lean 4.19.0 toolchain, run

```sh
ticket=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam
python3 -B "$ticket/replay.py"
python3 -B "$ticket/routing.py"
(cd lean && "$HOME/.elan/bin/lean" "../$ticket/Seam.lean" && "$HOME/.elan/bin/lean" "../$ticket/Ports.lean")
node graph/github_math.cjs "$ticket/maps.md" "$ticket/boxes.md" "$ticket/result.md"
```

**Next decision.** Test a restriction allowing an exponentially long perimeter with a polynomial-size, verifiable description of its unmatched ports. Require a uniform way to match the complementary ports and identify all unmatched labels, including at detached components. A bound on the net sum alone leaves the SPP comparison above and supplies no such access method.
