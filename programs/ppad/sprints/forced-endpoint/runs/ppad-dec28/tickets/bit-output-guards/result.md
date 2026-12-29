# One forced output can reuse the work of a linear correction

**Candidate for the [circuit obligation](../../../../../../OBLIGATIONS.md).** A linear extra cost for keeping the output correct on a set of errors can disappear when the ordinary circuit also has other compulsory work. We give this counterexample on printed inputs with both colours. On the **full** promise we improve three lower estimates, including for ordinary separators with no stability requirement.

Use [all ordered locality-two descriptions](../../../../../../CONTROL.md) of length $`N=2w+1+2m(2w+6)`$, $`m=2^w`$. Pay for each physical AND, OR and NOT once. Constants, raw inputs and reuse are free. A single arbitrary, nonuniform DAG answers every required row. Optimize independently over designs and over every completion, with no mixed answers prescribed. No internal signal must be preserved.

For a required family $X$, write $`C(X)`$ for ordinary size. For $`U(X)`$ require ordinary correctness as well as correctness of the sole output at every prefix in every topological freezing order off the parent control rows $`T'`$. The last binary gate always errs at the fixed flip row, so requiring even that row throughout would be impossible for any output needing a binary gate. Use the unmodified [basic law](https://github.com/amcnamara/research-complexity/blob/90fcafbbd474108f2c84d584852fa9257830e2a2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-guards/law.md) or [delayed law](https://github.com/amcnamara/research-complexity/blob/90fcafbbd474108f2c84d584852fa9257830e2a2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-guards/delay.md). Columns are on the entire promised domain even when measuring a smaller family. The total rules are equivariant. They take at most 54 fixed additional rows per output on jointly generated operands. No actual separator gets those probes.

## Why an isolated price does not transfer

Both rows of the table concern subsets of **the same promise under the same operations**. All first-order terms have additive error at most $`O(m)`$.

| Required prints | Ordinary optimum | Stable output optimum | Additional cost |
|---|---|---|---|
| Entire common error set $E$ | $N$ | $`3N/2`$ | $`N/2+O(m)`$ |
| $E$ plus the grid tests | $`3N/2`$ | $`3N/2`$ | $`0\le U(X)-C(X)\le O(m)`$ |

* [The printed family](grid.md) includes **every** common error row. The new tests require OR and AND on pairs of raw bits and AND on moving triples with all eight assignments. They give no public answer bit. If two tested inputs merge before either forks, the two-bit restrictions at the output could differ only by a complement. This fails for OR and AND. Counting the compulsory forks raises ordinary cost.
* [The joint circuit](switch.md) uses the same pair gates in two groupings. One grouping gives correct ORs before a single switch changes. Alternating AND and OR trees supply the other ORs once frozen. A paid contradiction forces the switch to wait for all the trees and forces the first grouping to wait for the switch. In ordinary evaluation both sets of gates compute functions demanded by other tests. Every port, guard, selector and synchronization dependency belongs to the one DAG. Gate-by-gate accuracy would rule out this construction.
* On $E$ alone nearly every input position is essential. A binary on every path from a uniquely varying input to the output cannot flip. This forces a fork or a guard at many early gates, giving a genuine linear gap in isolation. Thus even a lower bound on the **actual stable root optimum** of a subfamily cannot be added to ordinary cost on a larger family without a new joint argument.

## What holds on the full print

Let $`C_N,U_N`$ denote the full minima and $`H_N`$ the weaker minimum for which a wrong final output must have undergone a correct-to-wrong transition. Then

```math
(9/4-o(1))N\le H_N\le C_N\le U_N\le C_N+O(N),\qquad U_N\ge(5/2-o(1))N .
```

The upper estimate for $`U_N`$ is the [previous linear patch](https://github.com/amcnamara/research-complexity/blob/90fcafbbd474108f2c84d584852fa9257830e2a2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-guards/comparison.md#keeping-only-the-root-stable). The new lower estimates already hold counting only binary gates. **They cannot be subtracted** to give a lower bound on $`U_N-C_N`$.

1. [Feedback restrictions](feedback.md) match successor and predecessor records by permutations in paired blocks. The first slots give the parity formula. Each assignment of the low feedback digits separately admits a single-bit opposite-colour test at each digit, leaving all other feedback digits fixed.
2. [Ordinary cost](count.md) counts extra uses and the opposite ports at controlling single uses. Escape paths and external input ancestry keep those charges separate on an arbitrary shared graph. This improves the earlier [fixed-input estimate](https://github.com/amcnamara/research-complexity/blob/19540bf22b62739b79a662feea7b8b984505c299/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-observable/stronger.md) from coefficient two to nine fourths. It uses the earlier [parity block elimination](https://github.com/amcnamara/research-complexity/blob/19540bf22b62739b79a662feea7b8b984505c299/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-observable/wiring.md#restrict-any-separator-and-eliminate-physical-gates).
3. [Output stability](stable.md) uses additional pairs in $E$. A compulsory flip of the only remaining signal distinguishing two rows would equate opposite answers. Each of two complementary matchings therefore forces extra port charges, giving coefficient five halves after averaging.
4. [Directed comparison](robust.md) preserves the ordinary estimate despite the allowed exceptional rows. With the parent's grouped correction this gives $`C_N\le(89/9+o(1))H_N`$ for the basic law and $`C_N\le(17/9+o(1))H_N`$ with delay $`\lceil\sqrt w\rceil`$.

The first missing implication for the full promise is whether an optimal ordinary design already contains work that can be shared with stable evaluation on $E$. The grid answers that question only on its explicit union. No superpolynomial estimate follows. A separate next decision is whether the ordinary coefficient can reach five halves by using the constraints from **both** choices of free slot in each record. The current proof discards a singly used bit's extra charge when the fixed literal is neutral and its other parent remains live. Test a circuit feeding many such neutral gates from one value already needed for parity.

## Provenance and comparison

I authored the [parent signal and root bounds](https://github.com/amcnamara/research-complexity/blob/90fcafbbd474108f2c84d584852fa9257830e2a2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-guards/result.md), earlier generated and intrinsic laws, directed tests and wiring restrictions. Before comparisons I predicted that a shared change of phase could hide erroneous internal gates at sublinear added cost on the sensitive examples. The single-carrier obstruction disproves this on $E$ alone. The prediction survives after adding independent ordinary tasks. I recorded the matched feedback and simultaneous sensitivity tests before the new counts, and the grid and switch tests before the joint construction. These are author deductions with no independent review claimed.

* The classical single-parity elimination bound is due to [Schnorr, 1974](https://doi.org/10.1007/BF02246615). I used [Carmosino, Dang and Jackman, February 2024, Theorems 8 and 11](https://mcsp.work/opt-xor-shape.pdf#page=15) for the single-block argument and the contrast with characterizing optimum XOR circuits. The disjoint-block extension is the linked earlier hand proof.
* [Carmosino, Dang and Jackman, April 2026, Theorem 12](https://arxiv.org/pdf/2604.23958v1#page=8) eliminate data variables on a multiplexer restriction that will ignore them. Here feedback values must respect a matching for the parity argument. Opposite-label pairs on other legal prints supply compulsory exits on the fixed slice. [Their February 2026 preprint, Theorem 13](https://arxiv.org/pdf/2602.17942v1#page=11) studies convergence of circuit simplification. We use a particular marked set and count its binary ports directly.
* [Golovnev, Hirsch, Knop and Kulikov, MFCS 2016, pp. 46:1–3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol058-mfcs2016/LIPIcs.MFCS.2016.46/LIPIcs.MFCS.2016.46.pdf#page=1) discuss limits for specified types of gate elimination. Our claims concern linear coefficients. The [parent's comparison with structured approximation and hazards](https://github.com/amcnamara/research-complexity/blob/90fcafbbd474108f2c84d584852fa9257830e2a2/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-guards/result.md#exposure-provenance-and-priority) explains why a prefix test on Boolean columns differs from resolving uncertain ternary inputs.

Local semantic and lexical searches covered fixed wiring, gate elimination, sensitivity, feedback, ordinary sharing and printed parity. I checked the offline academic title index, references and citing records under the Schnorr and MFCS identifiers and both 2026 preprint identifiers. The graph reports S2AG CS v2 from 2026-11-10, citing years from 2020, arXiv 316 with changes through 2026-12-25, and Crossref links through 2026-07. The Schnorr record had no resolved S2AG ID, the MFCS reference list was empty, the February 2024 title did not resolve locally, and no citing items appeared for the 2026 preprints. I used current public searches and the linked PDFs. I did not verify the full German text or identify separate publication editions of these manuscripts. Priority is open.

## Verification

* [Feedback.lean](Feedback.lean) checks the reserve and entry count and its cancellation. [Stable.lean](Stable.lean) checks the unary suffix, disjoint port accounting and complementary average. [Switch.lean](Switch.lean) checks the single-merge conflict, alternating tree and final choice given the two timing conditions. With Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, `escape` and `count` report `propext`, `Classical.choice` and `Quot.sound`. Theorems `price`, `pair_price`, `conflict` and `alternating` report `propext` and `Quot.sound`. Theorems `sole` and `select` report `propext`. The circuit and path hypotheses, graph constructions, reductions and asymptotics are hand proofs.
* [feedback.py](feedback.py) at $`m=8,q=2`$ exhausts 2048 prescribed pairs and 256 parity assignments on each of four frames by enumerating all vertices. The small tests choose block sizes directly. All eight feedback positions also have common-error pairs.
* [grid.py](grid.py) uses a scaled layout with $`m=128,r=2,s=4`$. It checks each of 44 pairs in two modes and 32 triples, in total 608 prints. It verifies the differing physical positions and ordinary answers and checks every choice of phase and three feedback bits. Other tail coordinates are determined by substitution in this template. This uses the template argument instead of enumeration of $`2^{128}`$ vertices.
* [replay.py](replay.py) charges 7932 gates on the scaled layout, including wrapper guards. On 5546 common rows and 160 grid tests it checks ordinary accuracy and all 256 potentially changing steps in each of five topological orders. Replacing the row seed by a free zero leaves the ordinary answer unchanged but changes 1698 common answers at a legal prefix. The replay uses the proved local behaviours on these rows. It does not evaluate the entire column law or exhaust all orders.

Run from the repository root with the pinned fixtures present.

```sh
here=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-output-guards
pkgs="$HOME/Workspace/math/.lake/packages"
export LEAN_PATH="$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
for f in Feedback Stable Switch
do
  "$HOME/.elan/bin/lean" +"$(cat lean/lean-toolchain)" -j 2 --trust=0 -DwarningAsError=true "$here/$f.lean" || exit 1
done
for f in feedback grid replay
do
  python3 -B "$here/$f.py" || exit 1
done
```
