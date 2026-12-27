# A saturated swap need not isolate the first ends

**SYNTH decision for MERGE.** Keep the one-bit restriction in [the two-pass result](https://github.com/amcnamara/research-complexity/blob/ab8f267c84d8c46ecd346661878a7f9a7fd8f512/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-two-pass/two-pass.md). The swap of $`01`$ and $`10`$ does **not** inherit that argument from symmetry, saturation and common backgrounds. A minimum-size positive table can admit a change on two first ends at exactly the same cost, even inside one address parity class. There are also precise obstructions to replacing the ignored bit by two cheap selector gates.

The model is $`N=2^n`$, $`s=n^2`$, $`B=\Theta(n^4\log n)`$, unit price for binary AND and OR, unary NOT and constants, free inputs, output designation and fanout. The decision uses minimum cost $C$ over all shared circuits, with no error. The examples below are structural tests of the inner table. They give no additional unrestricted gate lower bound or class implication.

## What the examples settle

The desired family must cover every required sparse support $S$ on a polynomial list of stages common to the supports. At least one positive stage per support must reject **every** nonempty change on the first ends alone. An exact crossing for every support is insufficient.

| Test | Finding at the square threshold | Limit |
|---|---|---|
| [Equal mixed rows, nonconstant extreme](orbit.md) | At a singleton support, a free permutation moves a one between two equal-weight first ends at **every** stage. Every support has an exact crossing. | The fixed row $`11`$ on the sparse slice contains a marker. |
| [Zero extremes, unequal mixed backgrounds](zero.md) | At a three-context support, two **selected** first ends can be toggled at the same cost at every stage. The equal-row XOR and the unequal arm are both positive at a stage where at least one costs exactly $s$. | The calculation does not identify which one reaches $s$. |
| [Majority](majority.md) | For every nonconstant $P$, majority of $`a,b,P`$ costs exactly $`C(P)+4`$. At a genuine minimum of $s$, the supervisor's internal-arm substitution admits a two-entry positive edit. | These two test sites are background sites and differ in one context bit. |
| [Masked XOR](xor.md) | A raw input killing the payload at one saves a gate. The surcharge is three or four. Both tables are positive with base minimum $`s-1`$ or $s$. At exact base cost $s$ the edit costs at most $`s+1`$, or at most $s$ in the four-gate case. | The three-gate case still has a one-gate uncertainty. |
| [Whole-input rewiring](rewiring.md) | A global substitution of raw inputs and constants preserving $`00,10,11`$ must preserve $`01`$ for both fixed-row masks. | This does not constrain internal replacements such as the majority arm. |
| [Two-gate extension](ports.md) | If $`C(F)=C(F_{10})+2`$ and both mixed rows are nonconstant and different from the extremes, $`C(F_{01})\le C(F_{10})-2`$. Even allowing unequal backgrounds, substituting a selector on every use of a raw input cannot cover the required supports. | The last step uses exact toggling of both entries and the stated pool size. Partial uses may escape it. |

The first two examples allow $`1000n`$ selected contexts from a pool of size $`\Theta(N/n^{41/20})`$, and either choice of the hidden address parity class. Their first partitions can keep all selected changes and the unilateral edits even. Their common paths cost at most one more gate per step on an **optimal** circuit. In particular the adverse comparisons do not assume a specific implementation at the final stage. These are counterexamples to proposed inferences, without a claim that every stronger family fails.

## Consequence for the two passes

[MERGE's earlier argument](https://github.com/amcnamara/research-complexity/blob/11fba9bad1800d4c3825651c90aeaca160e35d01/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-feedback/feedback.md#an-exact-size-witness-with-one-unused-input) gets strict increase by recovering the entire function of cost $s$ on the untouched restriction of a previously unused bit. The [protected substitutions](https://github.com/amcnamara/research-complexity/blob/43feca606369c015f639e56d6855897cc1965304/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-preprocess/cap.md#an-exact-cost-core) still work with the swap geometry. The missing implication is the increase in minimum cost after changing the first ends.

Thus the [reviewed conclusion](https://github.com/amcnamara/research-complexity/blob/728c9a9f5c6df05da5cec7029deea4466e05838b/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-check-two-pass/review.md) remains at $`|U|\ge(1/2+\delta)N`$ for fixed $`\delta\gt0`$, with $`(5/2-o(1))N`$ raw pins when both full passes and fixed extra outside reads are charged. These tests provide no decision upper bound at half density. To reopen this transfer one needs an explicit family protecting all the permitted first-end changes. For example, the low price case in [the XOR test](xor.md) leaves the behavior of two single readers of the same type unresolved. A proof about exchanging input names alone cannot do this.

**Attribution and response.** The supervisor proposed the unequal majority and XOR arms before this test. MERGE's [published position](https://github.com/amcnamara/research-complexity/blob/44a57bb8f6724a856867c33f5528670793cbfbfc/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-two-pass/result.md) uses an ignored bit and identifies the edge-free parity class. No separate MERGE prediction or acceptance of a swap extension was supplied. The supervisor [tested the corrected orbit rows](https://github.com/amcnamara/research-complexity/blob/cc1ad9245acad3c1fdebb334a6cfa50b6db48220/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-113944-isolation.md) and [retained the gap](https://github.com/amcnamara/research-complexity/blob/7b1f09bd24a51702b7add137f754a7c80570e3b7/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/reports/2026-12-27-115444-residue.md). Use the [corrected singleton](https://github.com/amcnamara/research-complexity/blob/f12c1fb37f694ef310e2cc2581aea617e0da70ca/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth-swap/orbit.md). The initial version did not implement the stated local rows.

## Source comparison

* [Williams, CS294, October 2018, pp. 2–4](https://people.csail.mit.edu/rrw/cs294-2018/gate-elimination.pdf#page=3) presents Schnorr's parity bound in Theorem 1.2 and the restriction property in Proposition 3. That $`U_2`$ price permits negated inputs or outputs on a binary gate. The simplification argument transfers. The parity price does not supply an additive cost for a masked XOR with a separately hard payload and charged negations.
* [Carmosino, Dang and Jackman, STACS 2026, Definition 2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol364-stacs2026/LIPIcs.STACS.2026.23/LIPIcs.STACS.2026.23.pdf#page=8) gives the pertinent simple extension framework. In the nondegenerate case, equality at two additional gates in [the port test](ports.md) has key $`10`$. [Theorem 8](https://drops.dagstuhl.de/storage/00lipics/lipics-vol364-stacs2026/LIPIcs.STACS.2026.23/LIPIcs.STACS.2026.23.pdf#page=14), [v1 Corollary 13](https://arxiv.org/pdf/2511.16903v1#page=22) and [v1 Theorem 19](https://arxiv.org/pdf/2511.16903v1#page=25) give the single-read and extension-tree structure. The paper distinguishes binary-gate and total-gate measures on page 2. The [short XOR statement, Lemma 6](https://drops.dagstuhl.de/storage/00lipics/lipics-vol364-stacs2026/LIPIcs.STACS.2026.23/LIPIcs.STACS.2026.23.pdf#page=12) is about optimal parity circuits with free negation. Here the two-selector proof directly accounts for paid NOT gates, the forced opposite row, and common backgrounds for many supports, including when unused context variables are present.

The local program, paper and full-text searches used gate elimination, parity, majority, optimal circuits, cofactors and substitutions. Available results were lexical. The academic snapshot covered S2AG CS v2 of 10 November 2026 with partial CS-to-CS citations for citing years from 2020, arXiv 316 through 25 December and Crossref-to-arXiv of July 2026. I checked both citation directions for the extension paper. The arXiv record gave 40 references and two citing records, while the STACS DOI had no resolved local corpus ID. I compared the primary statements above. A mined reference from the parity literature to [arXiv 1410.2456](https://arxiv.org/abs/1410.2456) concerns the antichain basis. No priority claim or complete audit of the earlier parity editions follows.

## Verification and replay

* [Swap.lean](Swap.lean) checks the corrected symmetric rows and the exact two-entry change, assuming closure of cost under relabeling. `SwapControl.symmetric` is axiom-free and `SwapControl.unilateral` uses `propext`.
* [Joint.lean](Joint.lean) checks both pairs of first entries and the maximum crossing. `JointControl.identities` is axiom-free. `JointControl.simultaneous` uses `propext`, `Classical.choice` and `Quot.sound`. Unit-step bounds and the endpoint costs are premises.
* [Rewiring.lean](Rewiring.lean) proves `MaskedRewiring.rigidity` under finite coordinate permutations using the same three standard axioms. The masked table has an independent mixed pair and a one in row $`10`$. Reduction from input identifications, majority, gate counts, the pool estimates and the path construction are hand proofs.
* [controls.py](controls.py) checks $`61{,}440`$ masked entries and $`1{,}024`$ first-end changes, $`16`$ small supports per family, $`64`$ common paths with $`768`$ substitution steps and all raw substitutions with constants on three through five address bits for both fixed-row masks. [paths.py](paths.py) checks $`596`$ loop or parallel cases and $`48{,}640`$ path differences grouped by endpoints on five vertices. All $`250`$ raw substitutions from either extreme fail in a partial-use control, with no optimality assertion. These checks never estimate a circuit minimum.

Run from the repository root with the pinned Lean toolchain and the adjacent math checkout.

```sh
T=programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-synth-swap
python3 -B "$T/controls.py"
python3 -B "$T/paths.py"
node graph/github_math.cjs "$T"/*.md
node --test graph/test_markdown_math.cjs
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(
  cd lean || exit 1
  for name in Swap Joint Rewiring
  do
    "$HOME/.elan/bin/lean" --trust=0 -t0 -DwarningAsError=true -R "../$T" "../$T/$name.lean" || exit 1
  done
)
```
