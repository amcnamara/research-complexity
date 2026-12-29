# Reproduce the checks

From the repository root use Lean 4.19.0 with the sibling Mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -e
ticket=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-joint-operands
for name in adverse answers packets flags
do
  python3 -B "$ticket/$name.py"
done
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
for name in Adverse Reply Renew Paths CheckFlags
do
  (cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$ticket/$name.lean")
done
node graph/github_math.cjs "$ticket"/*.md
node --test graph/test_markdown_math.cjs
```

## Formal coverage

The 21 `#print axioms` reports use only `propext`, `Classical.choice` and `Quot.sound`, with some using fewer or none.

* [Adverse](Adverse.lean) checks both arithmetic cases of the guessing bound given their counts, the support bound from a sparse generating family over a field, and the size of the union of short supports given the paired incidence counts.
* [Reply](Reply.lean) checks the linear adjustment that kills the homogeneous fiber, soundness with separate witnesses at each functional and exact decomposition on an onto list. Subtraction specializes to binary addition.
* [Renew](Renew.lean) checks interval containment, at most two groups, the vote rule with incomplete flags, the outer fixing inequality and the leading price identity.
* [Paths](Paths.lean) checks attaching flags on a unique pair, existence of a single stable set by maximality, the exposure inequality, the size budget and the resulting bound on the union of lost sources and paths. Its hypotheses include the incidence bounds and the monotone map on exceptions.
* [CheckFlags](CheckFlags.lean) proves the collision count from expansion and touched incidences, the clipped-set contraction, the threshold rule with silent positions, and the integer leaf inequality of (36).

In particular these are local proofs. They leave the random choices and their simultaneous probabilities, the adverse distribution and mask realization, application of the incidence inequalities to the chosen graphs, completeness and upper bounds through all gates, and the full physical size estimates on paper.

## Finite checks and controls

[The projected adverse tests](adverse.py) check all 256 splits of a fixed eight-position matrix and 512 positives with 512 flips. At eight option inspections the optimal single prefix guess succeeds on 384, 416, 342 and 342 of the 512 positives for the four policies, respectively. The latter two choose the next position using permissions already read. The group test checks 4,759 families with an additional unused enabled option. These tests precede top completion and use no estimate of asymptotic constants.

[The scalar tests](answers.py) check 294,912 pairs of partial summand tables, including 6,912 exact cases. The projection can produce four true flags where the explicit partial pairings give three. Without conditioning on the sender label, 8,448 of 15,360 actual checks also admit the wrong bit. In 768 common requests, reusing a receiver label gives 288 mismatches. There are 32,767 full blocks and 269,299 literal transfers with every tested increment pattern, including skips and end padding.

[The shared transport tests](packets.py) change one equation on 80 list and name choices. Even with a third observation wholly absent, or instead giving both flags, the two required observations supply all 1,280 exact flags in each mode. Partial data supply 504 flags and no false ones. The path test counts every pair through each level with 128 vertices. With one vertex fault and one failed edge it closes the exceptional set at sizes from 8 to 12, depending on the failed level. Between 944 and 1,656 surviving paths per case actually use intermediate vertices with untrusted local scans. The small constants test the closure directly, without claiming the large sampler estimate there.

[The check vote tests](flags.py) include all 30,948 local predictions for checks of length through six. In the seven-position parity example with a single arbitrary position and every subset of silent positions elsewhere, all 100,352 output tests satisfy the upper bound. Of them 1,568 require exactness and 84,672 are silent. Another 6,766 admissible clipped-size pairs satisfy (34). There are 28 arithmetic checks of the choices in (35) through $`n=2^{4096}`$ and 3,338 integer leaf checks. These are diagnostics of the mechanism. They do not estimate the asymptotic regime from small samples.

## Main failure tests

The decisive checks for the construction are a label with several realizations at a bad map, two different sender labels on the same actual image, an incorrect index with some empty summands, a silent bit sharing a transfer with a needed bit, and a damaged local scan lying on a reliable transit path. A proof requiring all these bits to be present simultaneously would fail the third-observation test. The [stable set](network.md#a-stable-set-of-exceptions) is essential to the use of the same scans over successive blocks. An argument discarding new receivers at every block would not certify the final vote.
