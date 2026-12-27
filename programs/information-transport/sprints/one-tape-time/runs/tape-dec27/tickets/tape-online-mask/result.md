# A final masked parity forces repeated crossings

ONLINE · [Online obligation](../../../../../../OBLIGATIONS.md) · Candidate hand proof · Independent review and priority open

**Yes.** With independent fair data and requests, every fixed exact deterministic machine in the assigned model makes

```math
\Omega\!\left(\frac{n^2}{\sqrt{\log_2 n}\,\log_2\log_2 n}\right)
```

work-head moves outside a fraction $`2^{-\Omega(n/\sqrt{\log_2 n})}`$ of the inputs. The charge is on **one completed run**. There are linearly many consecutive work-tape boundaries, each crossed $`\Omega(n/(\sqrt{\log_2 n}\log_2\log_2 n))`$ times on that run.

## What is being decided

One input symbol is the pair $`(x_i,z_i)`$ at each $`0\le i\lt n`$. All $`2n`$ bits are free. The single bit due at halt is

```math
\bigoplus_{0\le i\lt n} z_i
\bigoplus_{j\ge0,\ 2^j\le i}x_{i-2^j}.
```

There are no supplied answers, output deadlines or compulsory resets. The [machine](movement.md#machine-distribution-and-guarantees) has a separate one-way pausable input, a persistent end marker, one initially blank two-way work tape and fixed finite control and alphabet. Count unit moves from preparation through all pauses and post-input computation. Work cells may be coded arbitrarily and reused on every return. No inspection of an external clock or absolute position is allowed.

## What makes the one bit sufficient

* A product of choices at a cut has two independent types of mixed terms. Request bits on one side multiply data on the other and conversely. Taking a mixed second difference removes all terms internal to a side. The [signed rectangle estimate](rank.md#any-split-of-the-positions) charges the **sum of the two cross ranks**. A two-coloring of many parts also detects linear rank when the maximum part size is at most $`n^\alpha`$ for fixed $`\alpha\lt1`$.
* Let $m$ be the largest power of two at most $n$. Sort the first $`m/2`$ advances by the work cells they leave. If the middle [spreads out](movement.md#wide-middle), a fast path has a cheap balanced boundary. If it [concentrates](movement.md#narrow-middle), a short strip has cheap edges and the record pays for the exterior pairs and a snapshot at the prefix stop. These give rank of order at least $`n/\sqrt{\log n}`$ and order $n$ respectively.
* The two recorded quantiles, the selected boundaries and two move subtotals survive pasting. This makes the fast classes disjoint rectangles for a fixed local draw array, even for a restriction to a set of exact move counts. The argument avoids summing signed estimates over overlapping witnesses.

| Variant | Guarantee and limitation |
|---|---|
| Verified guesses | The uniform exception set covers every returning path if every return certifies its bit. For a sound recognizer this applies to accepting paths only. |
| [Fresh independent coins](movement.md#fresh-coins-and-exact-fast-classes) | Fast runs have exponentially small signed advantage. Success at least $`1-\epsilon`$ forces at least $`1-2\epsilon-o(1)`$ joint probability above the movement threshold. A fixed chronological draw string shared across inputs can break pasting. Independent stacks indexed by work cell and phase give the correct per-input law. |
| [Sparse or biased requests](requests.md) | For $`p=\lfloor\log_2 n\rfloor`$ and $`p^{3/2}=o(h)`$, $`h\le n/2`$, uniform placement of $h$ ones or zeros still gives $`\Omega(nh/(\sqrt p\log_2(n\sqrt p/h)))`$ moves typically for exact deterministic machines. The same threshold has the tail bound for fresh coins above. Independent request rates between $`h/n`$ and $`1-h/n`$ also work. The verified-guess estimate replaces $nh$ by $`h^2`$. |
| All requests fixed or just one requested position | Once the position or mask is fixed the sign factors across every split. For one unknown position the promised domain has a small cover. Exact correctness on **all** inputs still forces a linear prefix cost even on these laws. These comparisons give no superlinear assertion at the endpoints. |

For sparse requests one causal step matters. The prefix history of a deterministic machine has to work for all suffixes. For fresh coins, after fixing the local arrays the narrow prefix record determines the resumed configuration before any suffix symbol is seen. [The message estimate](requests.md#signed-estimate-for-one-common-configuration) bounds prediction of the ensuing random parity. A verified guess can choose its prefix history in anticipation of the suffix, so this stronger argument need not hold.

## How far the charge goes

[The ceiling](ceiling.md) matches the uniform order on dyadic lengths for a specified numerical comparison. It prices crossings with one joint monotone cursor list and pays whole marked regions and explicit pairs. One abstract walk at the stated cost defeats the comparison for **every** allowed spatial subdivision. A hierarchy of change counts on disjoint high digits limits the vertices exposed by all the cuts together. The example supplies no fast machine. More efficient recording of actual paths or constraints coupling distinct subdivisions could change the conclusion.

[The raw-table obstruction](tables.md) has two conclusions for a direct encoding. If $K$ different YES outputs are used, a fixed retained encoder state can serve at most $`1+\sqrt{2K}`$ prefix data strings for each fixed prefix mask. Further, even with arbitrary storage a one-tape encoder explicitly writing comparable-length tables with $`\log_2 K=o(n/\sqrt{\log n})`$ already pays the uniform movement order on typical inputs of the selected sign. An exact raw MCSP decider is never required to emit such an encoding. What is missing is a charged transfer or an actual table family giving the requisite signed interaction under the real YES predicate. The [early circuit guess control](../../../../../../LITERATURE.md#what-the-recent-preprints-already-claim) still applies to the uniform all-certified-path theorem. There is no MCSP or class conclusion.

## Verification and related evidence

| Evidence | Coverage |
|---|---|
| [Rank](rank.md#checks) | 8,188 cuts, 26,441 partitions, 358,660 colorings up to reversal and 104,976 signed tests. [Spectral.lean](Spectral.lean) verifies the real inequality given the row Gram conditions. |
| [Movement](movement.md#finite-geometry-check) | 109,656 geometric pastes. Of these, 28,304 produced a walk different from both donors. This tests selection and draw addresses, leaving arbitrary tape writes and states to the hand proof. |
| [Sparse controls](requests.md#checks) | 104,976 weighted cuts and 65,805 partial assignments to messages. [Messages.lean](Messages.lean) verifies the weighted summation given the row cap. |
| [Spatial ceiling](ceiling.md#finite-check) and [output comparison](tables.md) | 917,506 carry tests and 910,332 sets of gaps. The output check covers 65,808 state classes and 6,434 cursor vectors. |

Run `python3 -B` here with `rank.py`, `walks.py`, `requests.py`, `bands.py` and `catalogue.py`. The [Lean commands](rank.md#checks) use 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Both axiom reports contain only `propext`, `Classical.choice` and `Quot.sound`. The complete movement theorems are hand proofs.

* [Clifford, Jalsenius and Sach, §4.2](https://theoryofcomputing.org/articles/v015a002/v015a002.pdf#page=15) supply the online kernel. [Cam et al., v2, Theorem 3](https://arxiv.org/pdf/2606.07110v2#page=9) supplies the numerical induction. [Beame, Saks, Sun and Vee, Lemma 6.1](https://homes.cs.washington.edu/`beame/papers/randomts.pdf#page=26) is the bilinear rectangle precedent. [Ben-Aroya, Regev and de Wolf, Theorem 7](https://arxiv.org/pdf/0705.3806#page=11) concerns parity queries from bounded messages. [Maass, STOC 1984, Theorems 1–2](https://igi-web.tugraz.at/PDF/20.pdf#page=2) treats other languages on one tape.
* Ticket dependencies are [the supplied-claims cut](../tape-online-claims/cuts.md) at `68205afc64fa6a75b56c0a4ce0c1a516bd089234`, [the projection calculation](../tape-online-slack/projections.md) at `1c21db7d6d158f886e19ad40c4e1d5db250d6f41`, [the delayed shift and coin comparison](../tape-reuse-late/coins.md) at `6c1fea4a2c9a7dad0025abbe482fcc7c52885802` and [the streaming reduction comparison](../tape-scale-stream/cut.md) at `c22967b1cf437c538e90a44fade3707fc50ad16b`. The shift comparison uses one preparation for different late challenges. Here the requests arrive with the data, and the uniform argument even holds for verified guesses. [The table note](tables.md#applying-the-obstruction) compares Li's v3 and v4 materializer statements with this different source.
* Shared program, history and semantic searches covered splicing, mixed bilinear terms, random parity prediction and transducers with small images. The offline academic graph used S2AG CS v2 of 10 November 2026, Crossref links from July and arXiv updates through 25 December 2026. Citation and reference searches included the JACM, STOC and FOCS DOIs and the streaming, parity and rank preprints. Older references were sparse, the streaming journal DOI did not resolve locally, and one broad metadata search exhausted its temporary space after finding the JACM title. The DOI follow-up and direct primary text checks succeeded. These comparisons leave priority open.

**Decision.** Keep the raw-table obligation open. Review first whether both canonical cuts survive a change of visit lengths and still determine the exact fast classes. The next distinct test is whether an actual computation forces tighter cursor descriptions than (13) while maintaining a product on a common set of positions. That question could distinguish the geometric ceiling from an obstruction to the computation itself.
