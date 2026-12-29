# When can a full separator reuse its changing gates?

**Candidate for [circuit](../../../../../../OBLIGATIONS.md).** The full comparison $`U_N\le C_N+o(N)`$ remains open. We refute the conversion on a larger printed family with linearly many independently variable records. On the full promise we give a necessary test on every group of incomparable flipping gates, a sufficient condition for a cheap conversion, and explicit upper prices.

## Scope

Use the [ordered locality-two print](../../../../../../CONTROL.md) with $`m=2^w`$ and length $`N=2w+1+2m(2w+6)`$. Both minima optimize over arbitrary nonuniform physical AND, OR and NOT circuits, one gate per operation, free fan-out, free constants and raw bits. The only output is the forced endpoint colour. Mixed answers are free. One circuit works for all required prints. There are no random choices or internal observations.

For a required family $Y$, $`C(Y)`$ is ordinary size. In $`U(Y)`$ also require the correct output throughout every topological order freezing one gate at a time off the original controls $`T'`$, evaluating the remaining gates ordinarily. All ordinary answers on $Y$, including controls, are required. Use the unmodified [basic sparse law](https://github.com/amcnamara/research-complexity/blob/90fcafbbd474108f2c84d584852fa9257830e2a2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-guards/law.md) on columns over **all** promised prints even for a smaller $Y$. Its at most 54 fixed additional rows per output on jointly generated inputs belong to the replacement rule alone. We write $`C_N,U_N`$ for the full minima. On the common error rows $E$ a flipping gate is a plain binary fed by a plain binary through any NOTs. A guard has a signed terminal constant input on the full promise. Other binaries are plain. At freezing only the flipping gates complement the ordinary operation on their current inputs there.

## The dense counterexample

Let $X$ contain $E$ and all [parent grid tests](https://github.com/amcnamara/research-complexity/blob/7c3f5f6942f802cd198987d3fc1de3dc20031d41/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-output-guards/grid.md). We asked whether the parent grid's additive $`o(N)`$ conversion extends to every such enlarged domain, allowing a fresh optimal design each time. The following three cases use the same law. Leading costs have additive errors $`O(m)`$.

| Family | Ordinary | Stable | Extra cost |
|---|---|---|---|
| [Common rows alone](https://github.com/amcnamara/research-complexity/blob/7c3f5f6942f802cd198987d3fc1de3dc20031d41/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-output-guards/switch.md#what-changes-when-only-the-error-rows-are-required) | $N$ | $`3N/2`$ | $`N/2`$ |
| [Parent grid](https://github.com/amcnamara/research-complexity/blob/7c3f5f6942f802cd198987d3fc1de3dc20031d41/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-output-guards/switch.md) | $`3N/2`$ | $`3N/2`$ | $0$ |
| [All arrays targeted](dense.md) | $`3N/2`$ | $`7N/4`$ | $`N/4`$ |

More generally, targeting arrays with $a$ cells in total gives $`U(Y_{\mathcal A})-C(Y_{\mathcal A})=a/2+O(m)`$. These are nested under inclusion of target sets. The gap can increase or decrease as required rows are added.

* [Actual prints](dense.md) allow either value of a partner anywhere while one representative changes the required colour. Each cube also has $`\Theta(m)`$ active records on either list and $`\Theta(N)`$ independent essential digits. Choosing the other list for the representative is allowed.
* [The failed step](ports.md) is the initial shared OR of a representative with its partner. When the partner is one this loses an ordinary distinction. All alternative single-use mergers with another cell bit also fail. A weighted count on physical ports converts this fact into the lower bound for **all** designs.
* [One circuit](trees.md) attains the bound. Pair partners within a row, use the representatives in crossed levels of the column computation and force the handover by an actual dependency. The crossed computation preserves the required neutral paths and changes its function elsewhere. All clocks, selectors and guards are paid for. This proof covers every allowed prefix and order.

## What survives on the full promise

* [Antichain test](frontier.md). On $E$, all-prefix stability is equivalent to allowing arbitrary outputs at any antichain of flipping gates, with earlier flipping ancestors already switched and all other gates ordinary. Every subset of the antichain can freeze next. Conversely the maximal frozen flipping gates describe any prefix. A near-minimum stable design must still use at least $`N/2-o(N)`$ potentially flipping gates outside **each** such cut, even after trimming. This includes gates that are still ordinary at that prefix.
* [Final readout](full.md). After arbitrary redesign of the whole circuit, if the last frozen evaluation must also work on $E$ after replacing all but $h$ flipping gates by fixed constants, the design costs at least $`C_N+4(m-2)w-2h-2`$. Here constancy across rows matters. This **stronger** test cannot be imposed for free at $`h=o(N)`$. The proof removes ordinary guards and counts actual input ports. It makes no subtraction of separate lower estimates.
* [Sufficient split](full.md#a-sufficient-condition-with-shared-changing-signals). An initial part may change if the ordinary remainder tolerates those boundary changes on $E$. Delay the first possible flips of the remainder through $f$ shared wires until a decoder of size $q$ on the initial part is completely frozen and gives the label there. The extra cost is at most $`q+f+O(m)`$. With a near-minimum ordinary circuit the goal would follow from $`q+f=o(N)`$.
* [Explicit full bounds](patch.md). Using an ordinary optimum and measuring $f$ with only the token copies in the initial part gives $`U_N\le C_N+\min\{3N/2,N+f\}+O(m)`$. A separate guarded correction passes even the stronger substitution test at extra cost at most $`2N+O(m)`$.

**Decision.** Restricting an ordinary full optimum to the dense family does not control its surplus over the dense optimum. The [prior full ordinary lower bound](https://github.com/amcnamara/research-complexity/blob/7c3f5f6942f802cd198987d3fc1de3dc20031d41/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-output-guards/stable.md) already exceeds the stable dense upper bound in leading order. The decisive counterexample ends the proposed family-wide conversion. To reopen the positive full route, find a near-minimum split whose changing initial computation already supplies the frozen answer at sublinear additional cost and whose ordinary remainder can wait on sublinearly many wires. An adverse test for any proposed structure is to cut an antichain and count the surviving gates by (7). Neither a split nor such a destructive cut is forced here on unrestricted full optima. The superpolynomial circuit obligation remains open.

## Exposure and comparison

I worked on both the [basic law](https://github.com/amcnamara/research-complexity/blob/90fcafbbd474108f2c84d584852fa9257830e2a2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-guards/law.md) and [output comparison](https://github.com/amcnamara/research-complexity/blob/7c3f5f6942f802cd198987d3fc1de3dc20031d41/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-output-guards/result.md). This is an extension by the same researcher. Before comparison I predicted that a cheap handover would fail without control of physical early uses and tested a competing explanation in which mandatory ordinary computation could pay for protection. The dense result and antichain test are author deductions. There is no independent review claim.

* Das and Rice, [Enumerating Independent Linear Inferences](https://arxiv.org/pdf/2111.05209#page=1), LMCS 19(2), article 11, first page, state the four-input **medial** implication. We use that known direction of rewriting. Its equality on the neutral paths and the frozen OR induction are separate requirements.
* Ikenmeyer et al., [On the Complexity of Hazard-Free Circuits](https://arxiv.org/pdf/1711.01904v2#page=2), Definition 1.1 and Theorem 1.3, compare three-valued hazard freedom and monotone complexity. The antichain here permits arbitrary Boolean values at a selected set of internal gates in a specified partial evaluation. It charges physical gates with shared descendants and requires no three-valued semantics on input bits.
* Braverman et al., [CCC 2019, Theorem 1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol137-ccc2019/LIPIcs.CCC.2019.10/LIPIcs.CCC.2019.10.pdf#page=2), treat formulas with a bounded fraction of short circuits per path. Efremenko et al., [journal abstract](https://epubs.siam.org/doi/abs/10.1137/22M1520578), give a quasipolynomial general circuit conversion. Kalai and Saxena, [ITCS 2025, Theorems 1 and 8](https://drops.dagstuhl.de/storage/00lipics/lipics-vol325-itcs2025/LIPIcs.ITCS.2025.90/LIPIcs.ITCS.2025.90.pdf#page=16), give polynomial size for polylogarithmic depth. Those errors forward an input of the faulty gate. Our rule complements a local operation and admits long chains of flips. The additive comparison to the optimum does not follow.
* Pich, [Localizability of the approximation method](https://users.ox.ac.uk/~coml0742/papers/approxj.pdf#page=17), June 2024, discussion following Problem 1 on pages 17–18, considers a structured cover respecting a DAG. A common graph is shared structure. Correctness of a single bit after each possible prefix and the price of reusing that graph require additional arguments.

I searched the shared program index by terms for guards, gate freezing, sharing and medial inference, including semantic matches. The offline academic index used S2AG CS v2 of 2026-11-10, arXiv 316 with updates through 2026-12-25 and Crossref to arXiv of 2026-07. I checked titles, incoming and outgoing records for the linked preprint and publication identifiers where available, including the adjacent [hazard notes](https://arxiv.org/pdf/2012.10976#page=6), and searched public sources. Coverage is partial, with recent CS-only citation edges. No S2AG references appeared for the hazard-free circuit or resilient formula preprint records. The CCC formula DOI and general circuit journal DOI did not resolve to S2AG records, though other editions did. I used the journal abstract for general circuits because the ECCC report was unavailable. I did not reconcile every edition. Priority remains open.

## Verification and replay

[Ports.lean](Ports.lean) checks weighted slot capacity and the price estimate. [Readout.lean](Readout.lean) checks the overlapping cones and which ports can receive a plain source. [Frontier.lean](Frontier.lean) checks the order ideals and the arbitrary input implication for the specified suffix. [Levels.lean](Levels.lean) checks ordinary neutral paths and the frozen column induction. With Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, the four results in Levels use no axioms. Frontier and `price` report `propext` and `Quot.sound`. The remaining printed theorems also report `Classical.choice`. The print constructions, graph hypotheses, port assignments, timing arguments and asymptotics are hand proofs.

* [dense.py](dense.py) checks 288 scaled prints at $`m=2048`$ with 32 or 40 dense records, all three layouts, both lists, both slots and partners including the same cell. It re-reads the padded print, checks the exact changed positions for a fixed partner, evaluates the group signals and tests the two phases and each feedback equation. It uses the proved form of the template to eliminate other tail bits. Group selectors are shared across slot and digit choices at this scale. It samples the cube assignments.
* [levels.py](levels.py) checks 680 neutral paths, every frozen column assignment of lengths 4 and 16, and the failure without the top copies. In two compact two-bank fixtures it checks all 1623 and 3717 reachable prefix sets on all 65536 assignments. Each compact bank has one group playing both roles. Full squares of sides 4 and 16 use sampled schedules. These tests assume the local rule on $E$ and an exact protected readout, without regenerating the whole column law.
* For the small split test over 256 inputs the same script finds no failures over 33 prefixes or the 23 substitutions at 11 antichains. Omitting the delay gives 29 failing prefixes out of 61 and 84 failing substitutions out of 105. Removing the dependence on decoder completion gives 38 out of 101 and 99 out of 143. These are finite checks of both directions of the timing argument.

Run from the repository root with the pinned fixtures available.

```sh
here=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-full-stability
pkgs="$HOME/Workspace/math/.lake/packages"
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
for f in Ports Readout Frontier Levels
do
  "$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" -j 2 --trust=0 -DwarningAsError=true "$here/$f.lean" || exit 1
done
for f in dense levels
do
  python3 -B "$here/$f.py" || exit 1
done
```
