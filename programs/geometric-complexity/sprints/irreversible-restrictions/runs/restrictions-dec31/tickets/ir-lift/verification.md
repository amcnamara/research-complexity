# What survives a change of lifts?

**Open** on [faces](../../../../../../OBLIGATIONS.md) under the [sprint test](../../../../SPRINT.md). These are author results. The reviewed $`\Omega(D_m\log D_m)`$ rate stands for the unrestricted two-lift cost $`V(m)`$ and the signed maximum count $`G(m)`$. No upper construction at that rate or class conclusion follows.

| Permitted changes | Finding | Evidence |
| --- | --- | --- |
| Expose both supplied lifts, choose any preimages and project | A simultaneous simple perturbation permits at most $`2(D_m-D_{m-k})`$ forced rows in total on any child. Its supplied lifts may be expensive. | [Deletion and perturbation](deletion.md) |
| Minimize the descriptions of both bodies before and after any short restriction | One common addition makes every such saving at most a $`1/(2m^2)`$ fraction. Every projected face on each side still contains a face mapping onto the same polygon up to translation. | [Polygon construction](polygon.md) |
| Replace both bodies | Removing the addition gives a legal child at the original unaugmented cost or less. Whether some other argument forces [the record loss](deletion.md#what-can-actually-be-deleted) for minimizers of $V$ is open. | [Full redesign](polygon.md#5-consequences-for-deletion-and-for-redesign) |
| Restrict along one path, with common columns and small surviving slack changes | The losses add on successive blocks. Even a fraction of the tests with small mean absolute error suffices at the stated scales. Many distinct negative maximizers alone do little to control that error. | [Mean bound and negative faces](challenge.md) |

**Decision.** Retire the universal claim about forced rows on arbitrary pairs. The costed child in (7) and (8) reaches the full smaller support simultaneously at all prices and tests every fixed power, with the logarithmic constant allowed to grow with the exponent. Its certificate with a single fixed logarithmic budget does not ensure a fixed fraction for arbitrary size. Reopen if one can control the surviving slack changes for enough successive blocks on a minimizing pair, or enforce that control by a change of bodies whose excess cost still leaves the loss required in (2) of the brief. One choice of column preimages must serve all successful rows at a node. The bound on signed circuits would use the reviewed transfer in its forward direction, $`V(m)\le4(G(m)+1)`$.

## What the stability comparison permits

[Golovnev, Hirsch, Knop and Kulikov, original ECCC TR16-119, Definitions 1–2 and Theorems 1–2](https://eccc.weizmann.ac.il/report/2016/119/download/#page=8) compose a Boolean outer function with copies of a Boolean gadget $g$ on disjoint blocks. An $r$-substitution can set up to $r$ **inputs** to arbitrary functions of the remaining inputs. Global dependence is already allowed. Weak stability lets one force either gadget value using the untouched positions. This lets a circuit for the restricted composition recover the original with at most $r$ gadget copies. Strong stability allows isolating any nominated bit up to complementation in any set of at most $`r+1`$ positions by fixing outside it. This protects essential inputs and bounds the loss in gates plus $`\alpha`$ times input count by $`r(\mathrm{gates}(g)+\alpha)`$ for $`\alpha\ge0`$. The numbering is version specific. Compare the [conference version, Section 3.3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol058-mfcs2016/LIPIcs.MFCS.2016.46/LIPIcs.MFCS.2016.46.pdf#page=7), [journal record](https://doi.org/10.1016/j.jcss.2018.04.005) and [author version, Theorem 3](https://golovnev.org/papers/limits.pdf#page=9).

The transferable idea is recovery from **any** representation of the restricted object. In the polygon proof an equation and a projection recover a polygon from each restricted body without an extra inequality. The restricted bits in this sprint label optimizing words. The actual inputs are arbitrary real prices, transformed by exposure and a linear pullback. There is no disjoint input composition or essential-input charge here. The pair-sum argument tolerates completions depending on every retained bit by counting winners in fibers. Its overhead grows with the allowed number of lost labels. A replacement pair for the support difference has no obligation to retain the polygon. The Boolean theorem gives neither a barrier for $V$ nor a guarantee for $G$.

## Other sources and differences

* The common-face identity and the network to virtual formulation direction appear in [Hertrich and Loho, v4, Theorem 4.1 and Lemma 4.4](https://arxiv.org/pdf/2411.03006v4#page=12). For the exact counting convention here use the [reviewed triangular map](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-triangular/review.md). Ordinary face codimension savings are already in [Grande, Padrol and Sanyal, Corollary 2.2](https://arxiv.org/pdf/1601.02416v2#page=4). The perturbation uses the [deformation and normal fan relation](https://www.lix.polytechnique.fr/~pilaud/documents/publications/PadrolPilaudPoullot_DeformationConesNestohedra.pdf#page=1) and the same generic choice as the [prior counting argument](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-image-faces/proof.md) at `20bf9a4e5e37dbabfead626cb746d9746ed077b2`. Two parameter values make both supplied systems simple while preserving the support difference.
* [Black, Hertrich, Kober and Loho, v1, Theorem 1.3](https://arxiv.org/pdf/2610.15909v1#page=2) concern extremal **virtual** polygon complexity. Here one uses the ordinary cost of a chosen polygon, recovered from each of two fixed terms after arbitrary admissible projections. The binary pair-sum collision uses elementary counting. Compare the definition of binary $`B_2`$ sequences in [Sima, Li, Shomorony and Milenkovic](https://arxiv.org/pdf/2303.12990v1#page=1). Their constant-weight bound is unnecessary.
* Ordinary join additivity follows from a block-diagonal slack matrix, as in [Liu, v2, p. 20](https://arxiv.org/pdf/2611.33631v2#page=20). A common summand can destroy that matrix structure. The [earlier two-level transfer](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/join-strict/transfer.md) charges a reserve in a signed graph. Here the join fits many separate tests into a short restriction, and (4) isolates only the rows that become equations on a particular child. [Kaibel and Weltge](https://arxiv.org/pdf/1307.3543v6#page=3) supply the rectangle bound in (10). For the information method see [Braun and Pokutta, revision 5, Theorems 4.1 and 4.4](https://eccc.weizmann.ac.il/report/2013/056/revision/5/download/#page=11). The specific four-entry estimate and prior variable-height version are pinned in [deletion.md](deletion.md) and [challenge.md](challenge.md). The changes here concern which rows can be charged together, the error laws and the cost on one path.

For earlier checkout references without a separate pin use the starting revision `81a9c69df9ff40ecefe28213ffb707354b12f65e`, including the [counting baseline](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md). The shared program, public and paper searches covered virtual formulations, common optimizers, lifted faces, block-diagonal slack and normal cones. Title and citation searches included stable gate elimination, virtual extension complexity, binary pair sums, face bounds and disjointness. Both reference and citing searches had gaps, including missing Scholar links for the gate elimination proceedings and journal records and the recent join discussion. The historical local index also warned of staleness. Use the linked versions for the comparisons. Priority of the specific constructions and estimates is open.

## Replay and coverage

Run from the repository root with the checkout's Lean 4.19.0 toolchain and built Mathlib dependencies. The example uses the sibling Mathlib checkout available here. `Changes.lean` continues the exact earlier file via standard input.

```sh
set -eo pipefail
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-lift
old=programs/geometric-complexity/sprints/recovering-unique-disjointness/runs/udisj-dec31/tickets/ud-check/Entropy.lean
pin=676dbacef24cfc41c31edfe48084f5c79a2e8301
python3 -B "$d/checks.py"
python3 -B "$d/mean.py"
node graph/github_math.cjs "$d"/*.md
check_lift_lean() (
    cd lean
    export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "$@"
)
check_lift_lean "../$d/Ratios.lean"
{ git show "$pin:$old" && cat "$d/Changes.lean"; } | check_lift_lean --stdin
```

* [Ratios.lean](Ratios.lean) checks `LiftRatios.samples` and `LiftRatios.ratios` by induction on the dimension of possible kernels. It establishes strictly increasing positive real samples valid for all later nonzero coefficient vectors. The rational refinement and the geometry using these samples are hand arguments.
* [Changes.lean](Changes.lean) checks `DisjointCheck.LiftChanges.width` for nonnegative products with total disjoint masses in $`[7/9,1]`$ and one-hit masses at most $`1/9`$, giving (6). These declarations report only `propext`, `Classical.choice` and `Quot.sound`. The conversion of slack differences to the factors, embeddings, perturbation, projected extraction, (8) and (10) are hand arguments.
* [checks.py](checks.py) enumerated all words at $`m=14,18`$, finding $`528,8208`$ winners with $`512,8192`$ retained base words respectively. It checked $4816$ pair-sum collisions yielding $1771$ distinct forms on six positions, and $3072$ endpoint patterns over $64$ prices and three translated triangles. [mean.py](mean.py) checked the exact averaging coefficients and a rare spike at $`s=8`$ with $10$ of $28$ rows selected and mass $`3645/32768`$ under each law. These finite tests do not verify the general proofs or the entropy inequality independently.

No independent review of the present ticket is included.
