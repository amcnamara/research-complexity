# When strict gates at different prices can be deleted together

**Open on [signed](../../../../../../OBLIGATIONS.md).** This is an author result on [test (4)](../../../../SPRINT.md#expose-a-smaller-problem-and-eliminate-strict-comparisons). There is no change to the reviewed $`\Omega(D_m\log D_m)`$ rate for unrestricted physical binary maxima, no construction attaining that rate, and no change for the unrestricted two-lift minimum $V$. None of the findings is an independent review.

## Main findings

* **One cone, nearly the whole graph in the union.** [The two-copy proof](cone.md) gives a supplied graph with $`M=(2+o(1))G(m-1)`$. On one full fixing cone only $`O(m)`$ gates are strict at any price. A set of $`(1-o(1))M`$ physical gates takes **each** strict sign somewhere there. No globally correct simultaneous fixing of slots, even with auxiliary fixes, can touch that set. Yet one price allows pruning the derivative to just $`G(m-1)`$ maxima.
* **Every fixing in one nearly minimum graph.** [The star proof](stars.md) starts from a minimum and adds $`O(mt)`$ gates for $t$ chosen labels. On any single cone fixing any of them to either bit, even the union has size $`O(m)`$. All original gates survive arbitrary globally valid simultaneous slot fixing. The added operations themselves can be jointly removed. The overhead is $`o(G(m)/m)`$ for $`t=o(\log m)`$ and $`o(G(m))`$ even for all labels.
* **Every affine one-label child, chosen after the graph.** [The full proof](completion.md), using [the pair construction](pairs.md) and [the star calculation](stars.md), gives one graph of size $`G(m)+O(m^2)`$. Any price with at least half the words winning makes only $`O(m)`$ gates strict. This includes all faces admitting an affine surjection onto $`C_{m-1}`$. Even in this graph one cone has a quadratic strict union. The general construction uses very large fixed constants. The coordinate version needs local tables on just four spin vertices. No simultaneous slot protection is claimed for this extension.

All graphs use real prices on the singles and every unordered product, arbitrary signed affine operations, skips, depth, sharing and fan-out. They are exact and homogeneous. A bounded absolute error on the whole space reduces to this case by deleting biases in the positive scaling limit. Interpreting a supplied graph as globally minimum would invalidate these barriers as answers to the record question.

## A deletion rule on a given cone

Fix a face $F$, its relatively open normal cone $N$ and one map $`P(x)=P_0x+b`$ onto $`C_{m-k}`$ from $F$. For a given homogeneous graph of size $M$, choose finitely many actual prices in $N$. A gate is **contested** in this list if its gap takes both strict signs. A sublist is compatible if it has no such gate.

The sum of a nonempty compatible sublist lies in $N$ and realizes exactly the union of its strict labels. Indeed winners remain tied and every loser stays strictly below. Each comparison can be written as its second slot plus the positive part of its gap. A sum of gaps of common weak sign commutes with the positive part and vanishes only when every term vanishes. Induction over the physical graph, with each use reading the same result, proves the union claim. A small generic move within $N$ can keep all those strict choices. In particular disjoint groups of new strict gates must be tested **also** for opposing signs at earlier common controls.

Write $U$ for the union over the list. For each $`i\in U`$ choose one witness price strict at $i$ with the fewest strict contested comparisons, say $`b_i`$. Then one actual price in $N$ gives at least

```math
                       \sum_{i\in U} 2^{-b_i}                     \qquad (18)
```

simultaneous deletions. Assign one independent fair sign to each contested comparison. Retain the witnesses whose strict contested signs match. A retained witness for $i$ has probability $`2^{-b_i}`$. Count each $i$ only once, even for repeated witnesses. All retained witnesses are compatible, so a choice attaining at least the average gives the asserted price. The auxiliary random signs do not enter the circuit. One may take one representative per actual ternary record, a finite list. The maximum union over compatible sublists of this full list equals the maximum strict count on $N$ by the sum argument and the singleton sublists. No feasibility of an arbitrary formal mask is assumed.

Pass one winning derivative at each strict gate at that price and keep the maximum of derivatives at ties. Feed $`P_0^\top u`$ and add $`b\cdot u`$ at the output. Directional differentiation gives the support of $`P(F)`$ on **every** $u$, including ties. No new maximum is required. In the [record test](../../../../SPRINT.md#the-test-at-a-hard-length) the sufficient condition is that (18) divided by $M$ be at least $`1-f(m-k)/f(m)`$.

For example, suppose at least $`\gamma M`$ labels have $`b_i\le B`$ for a fixed $`\gamma\gt 0`$ on one such face at each putative record. The saving fraction is at least $`\gamma 2^{-B}`$. For each fixed integer $`A\ge4`$ the condition $`\gamma 2^{-B}\ge Ak/m`$ suffices for $`f(m)=m^A`$. It suffices to have $`B\le(1-\epsilon)\log_2 m`$ for any fixed $`\epsilon\gt 0`$ and $`k=O(\log m)`$, uniformly at those records, for arbitrary fixed $A$. A bounded $B$ at every sufficiently large minimum gives a fixed fractional deletion. For cubic use $`3k/m`$, and for near cubic use the exact ratio in (2). These are implications with a missing exposure premise. The first example forces at most $`O(2^B m)`$ labels with such witnesses for **any** list on its cone. Even $`B=\log_2 m+\tfrac12\log_2\log_2 m`$ then covers a vanishing fraction.

## A second rule when signs conflict

There is also a direct way to test a joint deletion with paid repairs. Use finitely many derivative graphs at prices on the **same** $N$ with the **same** map. Write the original graph in positive-part form with a linear output. For price $j$ denote by $`y_i^j(u)`$ the derivative of the positive-part reading at gate $i$, keeping the linear or zero reading after strict substitution. All these graphs compute the same scalar. Choose fixed real weights $`\lambda_j`$ summing to one. The desired internal readings are

```math
 \bar y_i(u)=\sum_j\lambda_j y_i^j(u).
```

Their output with the original linear coefficients is correct by linearity, regardless of nonlinear interactions. Here is a sufficient test for removing a proposed union $U$.

1. In topological order, declare any index free when its desired reading is a linear combination of raw directions and earlier desired readings, identically in $u$. Let $L$ be those indices.
2. For any remaining $i$ outside $U$, one can spend one maximum if its original gap computed on earlier desired readings has positive part exactly $`\bar y_i`$. Let $H$ be the indices paid this way.
3. For every remaining failure $i$ in $R$, build $`\bar y_i`$ directly by taking the required ancestral subgraphs of the individual derivative computations and combining linearly. Let $C$ count the actual physical maxima in that auxiliary graph. Within each copy take the union of needed ancestors, omit strict substitutions and reuse any genuinely identical readings. Keep copies separate wherever sharing is unjustified.

All identities can be tested on a finite common polyhedral refinement of the child price space, since the readings are continuous piecewise linear. Equality on every full-dimensional open piece suffices. This is an existence test with no efficiency claim. The auxiliary graph reads only raw child prices, so adding it creates no cycle. Induction yields one graph with all desired readings. Its cost and guaranteed net saving are

```math
 M'=|H|+C,\qquad M-M'=|L|+|R|-C\ \ge\ |U|-C.                     \qquad (19)
```

Compare the actual net fraction with (2). This never adds savings from incomparable children. It works with the same hypotheses if a different exact auxiliary calculation of the failure readings is exhibited and paid for.

**Adverse test.** On [the first example](cone.md) take $B=m$ in that construction and cover all $2g$ distinguished labels, where $`g=G(m-1)`$. Any proposed child charging at most $M-2g$ surviving original maxima must pay at least $`g-(M-2g)=g-o(g)`$ additional maxima, since the exact child costs at least $g$. Thus even allowing arbitrary repairs cannot turn the whole union into a net deletion at small cost. Conversely at a positive leaf of the construction one strict root comparison disconnects a whole branch. Keeping just the unaffected copy costs $g$ with no repairs, well beyond what the strict count alone detects. This is why the refuted step does not refute elimination after redesign.

## Comparison and reopening test

[Golovnev, Hirsch, Knop and Kulikov, ECCC TR16-119, Definitions 1–2 and Theorems 1–2, pp. 7–9](https://eccc.weizmann.ac.il/report/2016/119/download/#page=7) use a Boolean composition on disjoint input blocks. For a bounded number $r$ of arbitrary substitutions, weak stability allows the remaining variables of each touched block to force either output independently of substituted positions. Rebuilding one local gadget per touched block bounds the loss for a subadditive measure. The stronger condition isolates any chosen input in a set of up to $r+1$ by fixing the others outside the set, up to complementation. This also controls the input count in the weighted measure of Theorem 2. See the [conference version](https://doi.org/10.4230/LIPIcs.MFCS.2016.46) and [journal version](https://doi.org/10.1016/j.jcss.2018.04.005). Theorem numbers refer to the ECCC version.

Here labels belong to optimizing words. The actual inputs are freely varying real prices. A derivative and projection do not supply a disjoint Boolean block encoding with a two-value repair. Dependence of a substituted bit on all retained bits is not by itself the distinction, since their substitutions already permit arbitrary functions. The missing premise is a bounded-cost recovery of the original shared scalar after any legal descent. A fixed substitution budget also gives no uniform gadget cost for $r$ growing as $`\log m`$. The transferable test is to charge repairs after changing representation. There is no transferred ceiling on $G$.

The local [strict count and surplus](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/full-reading/result.md), [strict sources](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/shared-sources/receiver.md), [pruning example](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/shared-sources/pruned.md) and [baseline review](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) are read at `81a9c69df9ff40ecefe28213ffb707354b12f65e`. Their contributions include strict differentiation, two incompatible hinges, sign-subcube counts across orders, and the distinction between fixed ties and strict suppliers. Equations (18)–(19) test simultaneous deletion in a single cone. The [cut-rank](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-cut-sum/review.md) and [winner](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-winner-count/review.md) bounds constrain architecture and surviving ties without giving the required concentration. The [triangular representation](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-triangular/review.md) gives $`V(m)\le4(G(m)+1)`$. This does not turn the supplied examples into lower bounds on arbitrary lifts.

**First missing implication.** At a minimum, one must force enough compatible signs, a cheaper realization of the shared directional readings, or an alternative costed child. In particular a record argument that allows any $`G(m)+O(m^2)`$ graph and relies solely on strict counts for one-label affine descents fails by (15). For $`k\ge2`$ the half-winner premise can already fail on two ordinary fixings. A concrete test for further work is whether global minimality forces low repair cost in (19) when most strict witnesses require many opposite sign decisions, or whether a two-label price with fewer winners escapes (15). A new test must compare the net cost along one legal path.

**Checks.** [Compatible.lean](Compatible.lean) verifies the same-sign positive-part addition and zero test, and the finite double-count inequality given the witness counts. Both axiom reports contain `propext`, `Classical.choice` and `Quot.sound`. All full circuit and rate deductions are hand arguments. Each linked local proof describes its own tests. Replay this additional file as follows.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-eliminate
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Compatible.lean"
)
```

**Priority open.** The searches used the programs index, the older local index (stale snapshot warning), public lexical and semantic retrieval and academic references and citations. Queries included strict comparisons, gate elimination, mutually exclusive supports, ReLU hat functions, persistency and spin reductions. Coverage reported arXiv 316 with selected updates through December 29, 2026, S2AG CS through November 10 and Crossref links through July. I checked the Boolean statements in the ECCC text, compared the conference version and located the journal publication. The other comparisons use the primary statements cited in the proofs. Local citation lookups resolved the conference but missed the journal DOI of the Boolean paper. The spin paper had metadata but no resolved S2AG links. The decomposition preprint had links but its journal DOI did not resolve locally. These are material gaps for priority. No historical or external theorem establishes the new full implications by these checks.
