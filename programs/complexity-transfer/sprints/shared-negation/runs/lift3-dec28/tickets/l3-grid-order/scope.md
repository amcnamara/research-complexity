# Decision on monotone observations of the seven-rank selector

**Candidate for reuse.** Take $D$ crossing incidences of the fixed 64-cycle grouping and $`P=16v`$ ports. Let $F$ be one plus the maximum number of charged falls in the [specified grid](rows.md#fixed-inputs-and-count). With no side coordinate $`F_0=\lceil(D-1)/7\rceil`$. Keep both closures, physical gates and the singleton charge throughout.

| Side information | Consequence for $F$ | Scope |
|---|---|---|
| Port counts on any $`o(P)`$ classes, including classes chosen after seeing the circuit | [Exactly](rows.md) $F_0$ | Also holds for the two small-message cuts there. No lifting assumption. |
| A polynomial-cost monotone vector taking at most $H$ distinct values on each nested positive chain, with optional rank postprocessing | [At least](height.md) $`F_0-O(H\log_2 P)`$ | Uses the three Lift2 lower inputs. Applies even to observations with many distinct one-way rows. |
| A scalar carrying a wider window index and the decision in its parity | [Exactly](scalar.md#an-exact-contrast-on-the-original-selector) $`\lceil(D-1)/8\rceil`$ at $`P^8`$ with selected comparisons | Producing all thresholds simultaneously still permits a fixed fractional gain via mixed widths. The separate upper estimate for simultaneous pure width eight has an uncontrolled leading constant. |
| Any polynomial joint range and polynomial monotone production | [Sublinear levels are equivalent](scalar.md#put-a-redesign-into-one-scalar) to a growing saving under unrestricted redesign, over fixed polynomial degrees | All orders and subsequences separately. See (2), (5) and (6) for distinct literal-cap tests. |

The first failed inference for generalization is that a small output range forces a small number of different responses to later inputs. [One bit suffices to refute it](scalar.md#first-failed-premise). The upper example changes the level count on the fixed grid. It does not establish that the optimum saves a growing number of NOTs. For the latter, neither a universal linear bound nor a sublinear example at one degree has been proved.

## Inputs and overlap

The three deductions are pinned at `37d531a4b0f389045b688b7e6fd998960110dee1`, `e9c4e3a6bb7b548d62e651b4ce9a44e35429b736` and `934dd225d1e0fa548b0d57d28b1e67cc22f5c192` for [rows](rows.md), [scalar](scalar.md) and [height](height.md), respectively. Their links give the host and source pins.

* The [ordered signs](../../reports/2026-12-28-ordered-signs.md) and [MERGE column](../l3-merge/cover.md) through `27896986554cbc30c260a9548d2489eaf730a204` supply rank witnesses. The two-cut switch adds paired cells at every rank on one positive path. The [earlier width-four obstruction](../l3-prefix/prefix.md) at `77502b1a38b160fc759a7eb50fb447cf271af927` concerns fresh minimizations. Neither that result nor [SPREAD's earlier handback](../l3-spread/scope.md) at `266bbbd23a13e8a6d36c8d7ee72ed9372509f6b3` proves this joint order statement.
* The [ordered-list inequality](../l3-prior/order.md) at `e8816f387c72409eb5c9fa5b3230b85ce9ad62a7` and concurrent [decoder theorem](../l3-interfaces/order.md) at `1302e010cb4458c00bb747385b5864fb7fd52081` overlap on inversion optimality of supplied codes. Count that fact once. The added comparison identifies the exact expanded codes, pays for their production and places an arbitrary redesign into one scalar with explicit overhead. [REDESIGN](../l3-redesign/feedback.md) at `42562350985e0c9169b38c0490bf2b5d786af122` studies signals in a physical partition including feedback. Our two one-way cuts count functions on arbitrary completions of **observations**. An unrestricted implementation can read all raw ports.
* The short-chain estimate uses the reviewed Lift2 installation. Its extra step releases untouched crossing incidences to offset each negative's rank loss. The [width-nine coefficient study](../l3-degree-edge/price.md) at `d0e41b56e639c0499b40fdae8378eb9eb80cde61` treats a weighted score with separate dimension conditions. Its price for a selected start does not by itself price all thresholds of the original unweighted tag.

## Literature and priority

[Fischer, revised lectures, Theorem 4.1](https://engineering.yale.edu/application/files/8117/3688/9867/tr1104.pdf#page=16) treats Markov's inversion count on input chains. Here the decoder sees a product of ordered **codes** and its producer must be charged. [Mande, Sanyal and Sherif, STACS 2022, page 49:9](https://drops.dagstuhl.de/storage/00lipics/lipics-vol219-stacs2022/LIPIcs.STACS.2022.49/LIPIcs.STACS.2022.49.pdf#page=9) give the one-way and matrix conventions. Counting distinct response functions in a deterministic one-way test is elementary. [Kardeş v1, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) uses clipped Hamming intervals for fixed savings. The rank-window costs here come from [WINDOW](../l3-window/proof.md) and its [pinned verdict](../l3-review-windows/review.md), which does not verify the new deductions.

Program and history searches used ordered signs, residual functions, monotone inversion chains and rank padding, with semantic search where available. The local history index reported staleness. Direct Git sources at the cited revisions control. Academic searches covered one-way communication and inversion complexity. The local S2AG CS v2 snapshot is November 10, 2026, with citing years from 2020 and abstracts from 2018. Crossref to arXiv coverage is July 2026 and arXiv metadata runs through December 25.

* For arXiv 2105.01963 S2AG gave four citations and 51 references. The STACS DOI did not resolve there. I used the published PDF.
* Markov DOI `10.1145/320941.320945` and Fischer DOI `10.1007/3-540-07407-4_9` gave eleven and four citations respectively, with no S2AG outgoing references. I used the revised lectures for the inversion statement.
* The arXiv and DOI forms of 2612.00464 lacked S2AG resolution. The December 26 OpenAlex update had five citations. Alternate editions and later work are incompletely covered. Priority remains open.

## Reproduction

Run from the repository root with the checkout's Lean 4.19.0 and matching Mathlib.

```sh
set -e
ticket=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-grid-order
for f in rows scalar plateaus; do python3 -B "$ticket/$f.py"; done
(
 export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
 cd lean || exit 1
 "$HOME/.elan/bin/lean" --version
 for f in Collide Scalar Plateaus; do "$HOME/.elan/bin/lean" --trust=0 -j 2 -DwarningAsError=true "../$ticket/$f.lean"; done
)
```

[Row replay](rows.py) checks 74,196 paired states. [Scalar replay](scalar.py) covers 65,025 vector tables and 522,240 decisions, 4,129 scalar tables and 134,856 decisions using selected comparisons, plus 2,599 mixed partitions. [Interval replay](plateaus.py) covers 368,896 abstract cases and 630 paths. These are finite checks. No independence or asymptotic inference is claimed from them.

[Collide.lean](Collide.lean) checks the collision and level implications. [Scalar.lean](Scalar.lean) checks that ordered level constraints permit a monotone scalar extension, and the arithmetic of a charged scalar step. [Plateaus.lean](Plateaus.lean) checks padding shifts and accounting. The axiom reports give `propext` alone for `saturation`, `propext` and `Quot.sound` for `scalar_charge`, and those two with `Classical.choice` for every other printed declaration. These proofs leave the graph constructions, observation hypotheses, external lower inputs, gate realizations and asymptotic deductions to the cited sources and hand arguments.

**Next decision.** Can one replace the logarithmic cost per change in (8) by a bound charging a whole interval of positive values to one simultaneous test? A useful test case is a scalar with $`\Theta(P/\log_2 P)`$ values whose thresholds share computation. A proof using one separate hard block per change can consume the entire host in that regime.
