# What the assigned comparisons can span

**TENSOR · signed · author candidate.** Full dimension in [the test preceding (45)](https://github.com/amcnamara/research-complexity/blob/045dc46dc0f371c6a6c05674581ddcac9f98a8fc/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/matched-flips/angles.md) is compatible with the counting budget **if that budget is attainable at all**. In fact any supplied graph can acquire this property at **every** reference for $`O(D)`$ extra binary maxima. Full dimension can occur with zero overlap with the target. Conversely at a nominated reference, one legal assignment can retain almost all the **actual** mixed sign functions at constant-factor overhead.

Thus a universal deficit of assigned dimension in the counting class would already rule out the entire class. No balanced counting-size graph is established here. The cost bound below exceeds counting under a separate hypothesis on changes of output directions.

## The same table under redesign

Keep one acyclic scalar graph working on all real prices. Free signed affine wiring includes skips, arbitrary coefficients and fan-out. Charge each physical binary maximum once. Pointwise sublinear error along each dilation ray suffices by homogenization. Use the original [allocated two-bank prices and penalties](https://github.com/amcnamara/research-complexity/blob/c4af289580a0276041083cf577ecb2ca30b82225/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/two-changing-banks/crossed.md), arbitrary genuine incident continuations and the [determinant assignments](https://github.com/amcnamara/research-complexity/blob/c4af289580a0276041083cf577ecb2ca30b82225/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/two-changing-banks/destinations.md). No external advice is supplied. The [precise definitions](corners.md#hypotheses-and-what-is-measured) fix the forward rows at one reference and measure backward vectors on the whole table.

At balanced sizes $`D=n(n+1)/2`$, there are $`d=tq`$ destinations and $`e=m^2`$ data coordinates, each of order $`n^2`$. Put $`N=de`$. Let $u$ be the matrix span dimension of the centered aggregate, counting each label in a union only once. Its scalar entries need not be in the $N$-dimensional target space $W$ of mixed signs. All of the following changes preserve polynomial backward line counts modulo separate terms, the scalar value everywhere and the true incident endpoint gradients. Costs include both the designated and omitted comparisons. Add the marker readers of [the hypotheses](corners.md) if needed. For the original price array these are affine.

| Choice and quantifiers | Total comparisons from a graph of cost $G$ | What survives |
|---|---|---|
| [Simultaneous, (26)–(30)](simultaneous.md) · every reference, section and maximum matching | $`G+O(D)`$ | One assignment gives $`u=N`$ and a scalar span orthogonal to $W$. All eligible labels together also give $`u=N`$ with arbitrarily small overlap. |
| [Forced, (3)–(6)](corners.md) · one chosen reference, every section and assignment | $`2G+3e+5`$ | Just $e$ eligible labels give $`u=N`$ from rare corners. The simultaneous reading advantage is $`2^{-l}`$ for a matching of size $l$. |
| [Packed, (7)–(12)](packed.md) · one chosen reference, every section and maximum matching | $`6G+11e+6`$ | Every assignment has $`u=N`$. The eligible sum gives the true table. At $`G=O(D\log D)`$ one assignment contains at least $`N-O(n^3\log n)`$ true scalar directions in its aggregate span. |
| [Common moving address, (14)–(20)](motion.md) · one chosen reference, forced assignments | $`2G+O(D)`$ | Almost every one-bit edge changes all $e$ assigned directions. A shared record of $`O(\log n)`$ bits specifies them. The two aggregate spans can be arbitrarily close. |

The simultaneous construction sends zero net changes to the address inputs. Two hinges at each position calibrate in one group of destinations while a third hinge cancels their remote signal without any own calibration. The packed construction uses a different mechanism. Independent calibration columns allow successive independent lists of old forward rows to enter one assignment. The omitted rows then have small joint rank. The proofs pay for all helpers, including those whose signs or incoming weights change at ties. They concern representations with the indicated overhead. Exact minimum size and universal retention of the actual sign functions at every reference remain open.

## How much change is indispensable?

[The dimension test (13)](motion.md) forces total affine dimension at least $u$ and at least $`u/2`$ line incidences. This alone allows common choices. [The record argument (21)–(25)](information.md) tests a different condition. Require the labels $I$ under charge to reproduce a fixed positive fraction $`\delta`$ of the target after projection, on random four-corner differences with the tolerance in (21). This holds identically for all participating labels, and on the retained data space in (8).

Permit arbitrary separate subtractions and a common discrete record of entropy $`o(n^2)`$ bits. For each label use any affine line containing the residual, with the line menu and numbering allowed to depend on that record. Let $`\nu`$ be the expected number of label indices changing on a uniform random one-bit edge. The [subset bound (31)–(32)](cost.md) gives

```math
       |I|\ \ge\ \frac{\delta e}{8}
                  \left(\frac{\delta d}{8}\right)^{1/(1+C_\delta\nu)} .
```

A sufficiently small constant mean implies $`\Omega(D^{3/2})`$ maxima. Any constant upper bound gives a polynomial gain. At counting cost one needs $`\nu=\Omega(\log n/\log\log n)`$ even after removing all labels in any half-dimensional forward row subspace of the full graph. These statements do not require a bound on the number of lines. The record and the sampling law are measurements of a deterministic table.

The [folded product](https://github.com/amcnamara/research-complexity/blob/045dc46dc0f371c6a6c05674581ddcac9f98a8fc/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/matched-flips/folds.md) has constant indices, costs $`3N+o(N)`$ overall and leaves $`\Omega(N)`$ labels to pay outside its assignments. In the simultaneous control all original labels are omitted by the designated assignment and still carry the whole target. In the two forced controls (20) gives nearly full target trace on the omitted labels. The [angle bound (45)](https://github.com/amcnamara/research-complexity/blob/045dc46dc0f371c6a6c05674581ddcac9f98a8fc/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/matched-flips/angles.md) then gives $`\Omega(n^3/\log^{3/2}n)`$ total cost if polynomial lines hold and a balanced merge tree has $`O(G_{\rm total}\log^2 n)`$ nontrivial principal cosines above $`1-2^{-1/3}`$. Near dependence can defeat that test. No bound on the number of these cosines follows from the two aggregate spaces.

**Next decision.** Retire a deficit of $u$ for all eligible labels as a preliminary step at counting size. Test whether every competing graph admits a choice of actual continuations and a subset satisfying (21) with $`\nu=o(\log n/\log\log n)`$ after a short common record. This would force $`\omega(D\log D)`$. An obstruction must survive the deletion of redundant common address changes. The first missing implication is control of the number of indices changed by a bit in a graph with arbitrary sharing. There is no unconditional gain here.

## Verification and reproducibility

[Attribution and coverage](sources.md) give the closest internal and primary sources. The projection tail is an application of [Vershynin, Theorem 1.4](https://arxiv.org/pdf/1905.00802v5#page=3). The common record, simultaneous slot measurements and charge for exceptional labels are additional deductions. These are working proofs with partial formal and computational checks. Priority is unresolved.

* [Identity.lean](Identity.lean) proves strict selection, the active data identity, disjoint corrected tents and the zero routed adjustment under the indicated inequalities. [Packing.lean](Packing.lean) proves the rank left after successive independent lists in two classes over an arbitrary field. [Simultaneous.lean](Simultaneous.lean) proves cancellation in (27) under the margin certificate and trivial kernel of the coefficient equations after (30). Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reports only `propext`, `Classical.choice` and `Quot.sound` for the printed results. Graph semantics, generic completion, orthogonality, concentration and the complete lower bounds are outside this formal coverage.
* [checks.py](checks.py) replays exact arithmetic on the basic tractable product of tetrahedra with $`t=q=3,m=2`$ and a nonzero reference. It counts 268 and 801 comparisons including one marker reader. Each graph passes 1,752 lexicographic incident words at 73 settings including all calibration corners, all 36 paired tests, diagonal dominance for all unions containing the data gates and 64 additional prices. The packed example uses a fixed scaled identity for the data basis and checks specific completions. The separate eight-row test checks 4,096 distinct sign characters and all single-bit changes of the ideal address.
* [simultaneous.py](simultaneous.py) tests the new address signals at $`t=q=4,m=2`$. All 65,536 settings fall into 512 equal classes. It checks the bank transition masks, 111 physical maxima after ten parity comparisons, 786,432 scalar calibrations and all nine possible union matrices per data position. The adjustment calculation uses the unit address property of the original graph.

Replay from the repository root with the pinned Lean installation and built sibling mathlib dependencies.

```sh
set -e
T=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/assigned-aggregate
python3 -B "$T/checks.py"
python3 -B "$T/simultaneous.py"
(
    cd lean
    export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
    for file in Identity Packing Simultaneous
    do
        "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$T/$file.lean"
    done
)
node graph/github_math.cjs "$T"/*.md
```
