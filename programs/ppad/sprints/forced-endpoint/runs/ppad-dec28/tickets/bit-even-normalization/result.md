# Allowing even nonzero totals preserves the rank order

**PROOF · mass · candidate.** For $`K=\lceil\log_2 n\rceil`$ joint settings and $S$ first-link switches, the least common affine rank at absolute mass $`O(S)`$ is still

```math
\Theta\!\left(\frac{S}{K\log_2 K}\right)
=\Theta\!\left(\frac{n}{\log_2\log_2 n}\right).
```

The partition of first-link steps is fixed, with each comparison pair together. On every lifted input the affine readings and one deterministic register must specify a cell of **any nonzero** integer change and a scalar taking that entire change to one. The lower bound for this rule requires no mass hypothesis or restriction on the computation of the register. The upper bound is a single substituted list of complete lifted failure patterns with additional literals and rational coefficients.

I wrote the [previous odd-cell argument](../bit-joint-cell/rank.md) at `e5e55cc0101bef0e6e8853ed905ece324a549f91` and earlier helper and signed-law arguments. I proposed this extension and already knew that a first switch with two initial ones and two fixed zero outputs defeats the parity filtering step. Before comparisons I recorded that exposure and predicted the same rank order. The first test was to route a single movable discrepancy. A single discrepancy can defeat an even-only rule, but does not charge a large cell for its many possible totals. The proof instead puts all possible failures inside one folded network while changing how the other windows supply the affine readings.

## Improvement and exact scope

[Theorem (5)–(7)](rank.md#a-more-general-lower-bound) actually permits a different real sum at each reading and setting. Each sum uses conjunctions of bounded **ordinary** width fixing a first-link failure and has polynomial total absolute weight. At every input at least one setting must give one. There is no bound on the number of affine or register tests before freezing. Repeated use of a setting or a wire carries no independence assumption.

This includes two cases.

* In [the whole-change model (8)](rank.md#why-this-covers-the-requested-choices) each attainable scalar is at most one in absolute value. The raw local tables give width four and per-setting weight at most $`32S+4M`$ for $`M=2^{\lceil\log_2(8n)\rceil}`$ positions, regardless of the printed representation. In particular a change of two may use $`1/2`$.
* A general list of polynomial absolute mass with bounded ordinary width and all failure sources on the first link may reweight sources separately. Freezing its tests and setting one bit of each private lift to zero gives the same hypotheses. In this case there is no need for a partition, a common scalar within a cell or a rule choosing an odd change.

The [earlier general estimate (15)](../bit-joint-helpers/settings.md#lower-estimate) at `8add699f30d268900e5fb960ce4c8911220ca79c` gives $`\Omega(S/(K^2\log_2^3(K+1)))`$ at linear mass for arbitrary ordinary width and sources on any link. Those freedoms are still open at the sharper order.

## Proof and dependencies

1. [Equations (9) and (10)](rank.md#keep-just-the-readings-needed-to-preserve-a-product) take the product of all $K$ residuals at fixed readings. Its degree is at most $`t=wK`$ for ordinary width $w$. Averaging its square lets us retain only the span of reading masks of weight at most $`2t`$. Their physical support costs at most $`2tr`$ for rank $r$. Perform this step before substituting or identifying wires.
2. [The two window assignments (1)–(4)](windows.md) use the [pinned layout](../bit-affine-budget/batches.md#group-consecutive-levels-of-switches) at `445f5772c4eb338687d2c400dfc0ed4645c09be7`. Embed the first two logical links in one physical sweep, using two identical copies of the second logical link. At the exit each second activity appears four times. In an inactive window use two copies of a bit and two of its complement, generated from fixed inputs. This preserves every count while giving exactly the same exterior binary columns as the four equal bits.
3. [Equations (13) and (14)](rank.md#bound-the-dimension-seen-at-one-window) pay just for the part of each window's exterior image outside the sum of the others. These dimensions sum to at most $r$ per slab. Choose one window with small interior support and small uncovered exterior dimension. A simultaneous linear assignment to the inactive windows cancels the other exterior contributions. The remaining readings have small rank even though one may still read a dense parity of activities.
4. [Equations (15) and (16)](rank.md#one-signed-fiber-and-the-comparison-error) use the [activity parity lemma (7)](../bit-even-violations/activities.md) and [linear moment estimate (2)](../bit-even-violations/linear.md#one-law-for-linear-size-observations) at `b769f6445c7f50a804bccb5646451211723359c2`. This is an earlier candidate hand argument. The signed law is normalized, is supported on correct logical switches, and gives exponentially small moments to a fixed logical comparison mismatch even with an arbitrary activity parity and a bounded number of other observations. The new construction needs that last parity allowance. Some reading fiber has enough signed mass to contradict the expansion of the vanishing product. All estimates concern an exact identity on the entire input cube.

## Upper bound and controls

[Equations (17)–(21)](witness.md) use $`k=\lfloor\log_2 K\rfloor`$, $`J=2^{k-1}`$ eligible singleton cells and a balanced tree on pairs of cells. One $k$-bit register gives priority to a singleton of change two. When none qualifies, it carries the side, sign and magnitude index for the chosen odd cell. The [earlier reciprocal expansion](../bit-logarithmic-helpers/normalize.md#one-shared-output-and-one-reciprocal-expansion) at `f1042abec81a545675a1af3423c3d1340807ba59` supplies masks with total weight one. Both modes occur in the same list.

| Full charge | Bound |
|---|---|
| Absolute mass before collection | $`8J+1024S+32M`$ or less |
| Joint rank including two extra affine readings | Exactly $`g+1`$ for $g$ groups in (17) |
| Definition circuit | $`O(S/\log_2 K)`$ binary gates and gate-input incidences, depth $`O(\log n)`$ |
| Printed proof | $`O(SK)`$ terms, $`O(\log n)`$ literals each, $`O(SK\log^2 n)`$ indexed bits including coefficients |

All gate uses are evaluated consistently. No random coins or probability of error enter the witness. Clearing denominators changes the identity. No integer-unit cost or proof on incorrect helper rows is claimed.

* [priority.py](priority.py) checks all 512 assignments in the [simultaneous test](witness.md#simultaneous-tests) at $`n=32769`$. One fiber forces the first singleton's scalar $`1/2`$. The other allows seven later singletons and two opposite odd selections at the same readings. At $`S=4966055936`$ the full implementation has rank 637599749, 3178127950000 terms, mass 1906876874848 and 133895029625 binary gates. Counts use the fixed lifted table types and gate multiplicities. Off-path even subtrees are replaced by their parity in evaluating the active branch.
* [window_replay.py](window_replay.py) symbolically checks all 4980736 switches of a window at logical parameter two, including 86016 logical switch occurrences, 262096 balanced turns and 48 comparison turns. It checks the 16 variable exit columns and eight target pairs. This tests the wiring below the size range of the signed-law estimate. The check uses the fixed ports from `ab31d097a0f201e4a3538f630ba4c8fdc12df86e` through the [earlier replay](../bit-even-violations/fold.py) at `68459ded0026aeff2f53e06d6feadd1285b29908`.
* [stress.py](stress.py) checks 2825 six-coordinate row spaces, with strict slack in (13) in 2700. There are 1976 strict kernel enlargements across the two tested degrees. The difference of signs on two disjoint $t$-sets vanishes on the zero fiber of their combined parity and can fail after dropping that weight-$`2t`$ equation. At $`K=65536`$, $`n=2^K`$, $`N=2^{48}`$ the exact integer estimates in (12) already imply $`r\gt n/2^{51}`$ for (8).
* [Columns.lean](Columns.lean) proves the aggregate exterior dimension bound and existence of a linear cancellation map. [Fiber.lean](Fiber.lean) proves the translation and zero-transfer statements for a real character sum under the pairwise annihilator hypothesis. Lean 4.19.0 reports only `propext`, `Classical.choice` and `Quot.sound` for all four printed declarations. The degree and annihilator instantiation, geometry, moment estimate and its application, and physical costs remain hand arguments. The [earlier independent review](https://github.com/amcnamara/research-complexity/blob/5bad9b799fbfa3db64b75300a2e76ddd89aaa3cb/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-seventeen/review.md) covers the unextended chain. This result awaits independent review.

Run from the repository root with the sibling math checkout.

```sh
set -eo pipefail
root="$PWD"
work="$root/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-even-normalization"
python3 -B "$work/priority.py"
python3 -B "$work/window_replay.py"
python3 -B "$work/stress.py"
node graph/github_math.cjs "$work/"*.md
node --test graph/test_markdown_math.cjs
export PATH="$HOME/.elan/bin:$PATH"
cd "$root/../math"
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
lean --version
for file in Columns Fiber
do
  lean -t 0 -DwarningAsError=true -j 2 --root="$work" "$work/$file.lean"
done
```

## Comparison and priority

[Braulov, Filmus and Smal, v1, Definition 2.1](https://arxiv.org/pdf/2612.37676v1#page=5) give the pointwise weighted weakening convention. [Filmus et al., v2, Theorem 4.17 and Proposition 4.18](https://arxiv.org/pdf/2302.06241v2#page=25) give a parity-tree route for Tseitin and a conversion to affine hitting partitions. Here we price the joint span across settings and the absolute mass of the single substituted list. [Efremenko and Itsykson, CCC 2025, Theorem 7](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/LIPIcs.CCC.2025.8/LIPIcs.CCC.2025.8.pdf#page=8) bound the size of an amortized closure by the dimension of linear forms. Our cancellation step uses a direct dimension increment and specific complementary assignments obeying all inactive switch counts.

[O'Donnell, corrected v1, Proposition 3.12](https://arxiv.org/pdf/2105.10386v1#page=73) supplies the affine character identity. [Filmus, v2, Theorems 3.1 and 3.2](https://arxiv.org/pdf/1406.0142v2#page=6) give harmonic basis and norm background for the earlier signed estimate. The residual product, short-mask span, complemented routing and reciprocal masks have the internal predecessors cited above. The specific advance here is the combination of identical exterior columns at different integer counts, simultaneous compensation and the squared-product fiber argument.

I searched program records, local history, semantic and academic indexes and public papers on affine restrictions, hitting, parity lifting, closure, harmonic slices and switched counts. I sampled references and citations under available preprint and publication identifiers. Coverage included S2AG CS of 10 November 2026 with citing years from 2020, Crossref to arXiv of July 2026, arXiv metadata through 25 December and selected OpenAlex updates on 26 December. Local history reported staleness. The ITCS identifier and December preprint lacked resolved S2AG records and some older reference lists were empty. Locators use the indicated versions. Priority of the combination remains open.

## Consequence and next decision

The [mass obligation](../../../../../../OBLIGATIONS.md) remains open. The result rules out lowering rank solely by normalizing an even change or by reweighting bounded-width first-link sources within polynomial cost. A separator of explicit descriptions only has to return the promised colour and may reuse gates, merge same-colour answers and act freely on mixed inputs. No implication supplies even one exact identity on all lifted assignments at controlled cost. A threshold sign does not fix a common normalization. The result gives no necessary rank condition for arbitrary Boolean separators.

The first review target is the equality of exterior columns across active choices and the preservation of a **literal** comparison mismatch in (15) after all cancellations. A distinct next question is whether first-link sources alone can beat (7) with arbitrary extra ordinary literals at linear absolute mass. The degree $`wK`$ in (9) then loses control of (10). A proof needs a cost for long refinements that survives joint products.
