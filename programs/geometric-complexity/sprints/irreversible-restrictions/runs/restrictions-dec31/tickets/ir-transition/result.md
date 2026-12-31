# Can two adjacent derivative graphs share their savings?

**Open for [signed](../../../../../../OBLIGATIONS.md).** On a supplied exact graph, the extra $B$ deletions suggested by one crossing can require **exactly $B$ repairs** even with arbitrary joint substitution within the span of both sides and the wall. The two sides compute the same scalar for every direction. Recovering all changed internal readings can cost much more. Neither the unrestricted circuit rate nor the unrestricted two-lift rate has changed. These are author results.

This challenges [(19) of the opening result](../ir-eliminate/result.md#a-second-rule-when-signs-conflict) at `e1919659d1befee4672c0a21efc15b8715b75c21`. Work with $`h_m`$ on all singles and distinct unordered products at every real price. Count each physical binary maximum once with arbitrary signed real affine operations, raw bypasses, depth, sharing and redesign. Passing to the positive scaling limit removes biases and any bounded absolute error on the whole space.

## What one crossing buys

[The example and vector prices](crossing.md) use three removed labels. The face permits at most one of them on, with every retained word admitted. One fixed projection retains all $n=m-3$ labels and their pairs. Two relatively open cells in the same exposing cone meet at the equality of two negative pair prices. Every branch computes a genuine maximum of word scores. At the wall it is possible to see a third chain of internal readings.

Write $`N=2^n`$, $`L=2^r`$ for $`2\le r\le n`$, and $`B=N/L`$. The supplied parent costs $M=8N+16B$. On each side $16B+5$ maxima are strict, with union $24B+5$. Each of the two derivatives and the wall derivative prunes to **one** whole child costing $N-1$. This already saves $`M-(N-1)`$ on the supplied graph. Once the same seven redundant trees have been discarded, only $B$ exclusive strict comparisons per side remain in play.

| Requirement after that pruning | Physical cost |
|---|---|
| Add all internal changes to one side | Exactly $N-2B$ additional maxima by (24) |
| Return only the mixed readings of (19) with both weights nonzero | At least $N+B-1$ total |
| Return the scalar alone, using any readings in the joint linear span of sides, wall and raw inputs | Exactly $N-1$ total by [the scalar proof](span.md) |
| Choose a strict side at every available position in the retained tree | $N-B-1$ surviving maxima and exactly $B$ repairs within that span by [the closing calculation](merge.md#record-inequality-and-adverse-test) |

The scalar proof does not prescribe any internal outputs or order. A triple tie prevents skipping a prefix step. A first bend between the two initial words requires a separate step. Tag fields allow two prospective changes in distinct blocks to be tested at the same price, where one hinge cannot make both changes. This gives (25) even after adding the wall readings.

## Two ways to test a more general repair

* [New independent readings](escape.md). With a single block there are orders for which a saving of order $`N/n`$ over the pruned side requires at least $`D_n-O(n\log n)`$ independent new functions modulo all old readings, where $`D_n=n(n+1)/2`$. The same subspace of raw rows has to account for every skipped stretch in (26). This is a restriction on the change of representation. The total cost lower bound from this dimension alone is weaker than the reviewed baseline.
* [New bends](order.md). Even leaving that span, any child graph with $g$ maxima whose readings are linear wherever the entire word-score order is fixed obeys $`2^n\le1+g\,2^{\lfloor(n-1)/2\rfloor}`$. In an unrestricted polynomial graph, violations are necessary near exponentially many disjoint sets of top words. For some arity from two through four, (34) forces an inverse-polynomial fraction of the tests to fail. One hinge can already witness a positive fraction of all pair failures. Counting tests cannot by itself charge separate gates.

## A joint deletion rule at a putative minimum

[Equations (28)–(31)](merge.md) apply to arbitrary actual adjacent cells with the same full child projection. Choose a derivative per gate, using a strict one whenever available. Pay only for the signed changes entering chosen gaps and the final output. The latter has two equivalent expressions by equality of the entire scalar. A telescope can include several adjacent cells. One graph providing all corrections for cost $C$ gives net deletion at least $`|U|-C`$, for $U$ the strict union on that path. No directional case split is required in the returned circuit.

There is also an exact price for two fixed alternative recipes per common intermediate function. Charge a base $`c_*`$ once and take the complete remaining left and right ancestor sets for each request. Connect every left-right pair belonging to one request. Dropping left gates $D$ requires just the union $`\Gamma(D)`$ of the other side's affected ancestors. Let $`L_*`$ be the left inventory. The net saving guarantee for a direct child is

```math
           M-c_*-|L_*|+\max_{D\subseteq L_*}(|D|-|\Gamma(D)|).      \qquad (35)
```

For recipes supplying only the corrections, replace the initial $M$ in (35) by $`|U|`$. The cost includes duplication wherever a label needs different inputs. Growth is possible if many requests depending on distinct left computations use a much smaller shared union on the right. In the example every such comparison between two pruned sides staying within the span has $`|\Gamma(D)|\ge |D|`$.

### Rate decision

At a strict record low of $`G(m)/f(m)`$, divide the net saving by $`M=G(m)`$ and compare with $`1-f(m-k)/f(m)`$ in [test (2)](../../../../SPRINT.md#the-test-at-a-hard-length). A sufficient direct condition is $`c_*+|L_*|\le M`$ and a set of size at least $`\gamma M`$ with $`|\Gamma(D)|\le(1-\eta)|D|`$. For every fixed integer $`A\ge4`$, with no ceiling on $A$, $`\eta\gamma\ge Ak/m`$ at all sufficiently large putative records would rule out a polynomial bound. For example $`\eta\gamma\ge m^{-1+\epsilon}`$ with fixed $`\epsilon\gt0`$ would suffice for $`k=O(\log m)`$. A fixed positive fraction at all large minima yields $`2^{\Omega(n/\log n)}`$ on iteration. Cubic needs only $`3k/m`$. For near cubic use the exact threshold

```math
          1-(1-k/m)^3\left(\frac{\log_2(2m)}{\log_2(2(m-k))}\right)^2.
```

The lost increment can occur at the scale of these tests. For each fixed $`A\ge3`$ take $k=3$, $L$ through powers of two and $`m=\lfloor16AkL/33\rfloor`$. Then the following are asymptotic equivalents, with the middle one also applying to near cubic for $A=3$.

```math
       \frac{16B+5}{M}\sim\frac2L,\qquad
       1-(1-k/m)^A\sim\frac{33}{16L},\qquad
       \frac{16B+5+B}{M}\sim\frac{17}{8L}.
```

Thus even an extra $B$ would cross the threshold from the strict count alone. Fixed $L$ instead gives a fixed $`B/M=1/(8L+16)`$. These are scale comparisons only. The example has exponential starting size, no minimality guarantee and a large legal saving by ordinary pruning alone. It refutes an automatic **extra** benefit from merging after that pruning, within the stated classes of repairs.

**First missing implication.** At a true minimum with sparse strict sets on all admissible short descents, there is no proof of enough shared opposite ancestors in (35), or of cheap joint error sums in (28). A concrete next test is to take the basis relations of the directional changes in [the alternative recipes](merge.md#exact-price-for-a-fixed-list-of-alternatives), minimize the required ancestor unions over bases, and ask whether every large matching in (31) needs independently paid changes inside strict score orders. The single-hinge example in (34) rules out a charge based on incidence alone. There is no improvement beyond [the reviewed bound](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) $`\Omega(D_n\log D_n)`$ and no matching upper bound here.

**Unrestricted lifts remain open separately.** The computation compares shared scalar readings. It supplies no deletion of rows for arbitrary lifts of $Q$ and $`C_m+Q`$, including unbounded fibers. [The reviewed direction](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-triangular/review.md) is $`V(m)\le4(G(m)+1)`$. A restriction on circuit readings gives no reverse implication.

## Comparison and verification

[Golovnev, Hirsch, Knop and Kulikov, TR16-119, Definitions 1–2 and Theorems 1–2](https://eccc.weizmann.ac.il/report/2016/119/download/#page=7) compose a Boolean function with gadgets on disjoint input blocks. For a bounded number of arbitrary substitutions, weak stability lets untouched positions force either gadget output regardless of the substituted positions. Rebuilding one gadget per touched block controls the loss of a subadditive measure. The stronger stability isolates each chosen variable up to negation within a protected set, controlling the input term too. See the [conference](https://doi.org/10.4230/LIPIcs.MFCS.2016.46) and [journal](https://doi.org/10.1016/j.jcss.2018.04.005) editions. Here the restricted labels are optimizing bits, and the inputs are real prices. Projection gives no disjoint input gadgets with bounded reconstruction cost, especially for growing substitution budgets. Depending on all other bits is already permitted in their substitution model. The useful common test is the full price of reconstruction.

[Bolte, Boustany, Pauwels and Pesquet-Popescu, v2, Theorem 3](https://arxiv.org/pdf/2206.01730v2#page=8) relate evaluating many scalar directional derivatives to matrix multiplication in a program cost model. We vary the center, hold the child projection fixed and charge physical maxima for functional identities in every direction. [Moran and Rashtchian, Lemma 16 and Theorem 7](https://drops.dagstuhl.de/storage/00lipics/lipics-vol058-mfcs2016/LIPIcs.MFCS.2016.70/LIPIcs.MFCS.2016.70.pdf#page=8) compare Boolean evaluation rank with shattering. The direct argument in (27) instead reduces monomials using leading pairs in linear relations. The [order proof](order.md#provenance-and-checks) gives locators for the conforming network and cut results. The [strict-source control](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/shared-sources/bypass.md), [pruning control](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/shared-sources/pruned.md) and [running maximum example](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/surviving-jumps/chain.md) at `e1919659d1befee4672c0a21efc15b8715b75c21` motivate testing actual surviving branches and scalar redesign. The last concerns sums of running maxima at dimension-tight size. Here the scalar is a single support function with dependent scores.

**Priority open.** Search included the program and older local indexes, lexical and semantic paper searches, and references and citations on the offline academic graph. Terms included shared derivatives, simultaneous hinges, adjacent walls, Boolean quadric neighborliness, braid compatibility, Hilbert functions and bipartite coverings. Coverage reported arXiv 316 with selected updates through December 29, 2026, S2AG CS through November 10 and Crossref links through July. The old local graph warned of staleness. The braid preprint had links but the NeurIPS DOI did not resolve locally. The Boolean conference paper resolved but its journal DOI did not. The cut and shattering lookups had incomplete reference lists. The derivative theorem was checked in the preprint, with the conference PDF inaccessible in the direct check. The comparisons are not a priority or independent correctness review.

**Checks.** [Wall.lean](Wall.lean), [Requests.lean](Requests.lean) and [Order.lean](Order.lean) verify eleven local statements. Their axiom reports show only `propext`, `Classical.choice` and `Quot.sound`. They do not formalize the global circuit, geometric, rank or rate arguments. [check.py](check.py) checks 3,375 closing cases, 7,203 directional cases, simultaneous-field ingredients through $r=6$ and exact rational sample ranks at four small parameter choices. Replay from the repository root.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-transition
python3 -B "$d/check.py"
node graph/github_math.cjs "$d"/*.md
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Wall Requests Order
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean" || exit 1
  done
)
```
