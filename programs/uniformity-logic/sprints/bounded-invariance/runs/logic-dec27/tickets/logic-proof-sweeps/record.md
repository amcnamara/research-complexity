# How much do local turns buy?

**PROOF · candidate for the [proof obligation](../../../../../../OBLIGATIONS.md).** Direct polynomial-length compilation fails, even if a writer may reorganize the entire proof and has unlimited computation. With an unrestricted final verifier the implication **remains open**. A checked release can bypass the direct obstruction and a stronger obstruction for local assignment projections. We can isolate the unresolved permission as consuming concatenation of two growing strings in a write-only register model.

Use $`L=L(m)=\lceil\log_2(m+2)\rceil`$. The [exact model](direct.md#model) keeps the immutable proof, binary length, polynomial clock, squared work and name retreat, final moves, host discard and common truth-table branch. In $C$ count at most $bL$ crossings in total per proof cut. In $W$ count at most $bL$ alternating sweeps with stays, starting left, turning only at a marker, including both directions and a final partial sweep. Write $Q$ for the two forward heads on one word at cubic-log gap. The parents are the [walk test](../logic-proof-onesided/guards.md) at `90abfb181bc76e009188dbe6e6b5b4f8da8e0b75` and the [cubic compiler](../logic-proof-cubic/compiler.md) at `0680d819f24d71937e4f461a48c2f61a5ae88648`.

## Direct cost

The worst-case order of the base-two logarithm of the full proof length for exact simulation of $C$ by $W$ is

```math
 \Theta\!\left(((m+2)L)^{1/4}\right).
```

The upper bound is effective per source with writing time polynomial in the **expanded** length. The lower bound has one sound source against every fixed sound target in $W$, with the constant depending on the target. It holds for a fraction tending to one of the input words at every sufficiently large length, by the all-length construction in [the radius calculation](retreat.md#lower-bound-at-every-sufficiently-large-length) with $R(m)=m+1$.

- [Direct proof](direct.md). Print independent labels forward and backward in many disjoint intervals, testing consistency by a single negated CNF. Even length-scheduled local turns suffice for hardness. Data-dependent silent turns can be added. Too few global sweeps leave a monotone pair of groups. Its middle cell, the charged crossing states there and the output monitor use cubic logarithmic bits. If two selected labels differ at the same record, splicing releases a false formula, including through a pause at the middle. A growing tail charges the common branch. In the other direction check the spatial lists, compare repeated reads with one word in slices and replay **block visits in chronological order** before printing.
- [Radius bound](retreat.md). In $O(L)$ signed stretches of maximum retreat $R$ from the running extremum, the sharp order becomes $`\max\{L,\min\{((m+2)L)^{1/4},R^{1/3}\}\}`$ under the stated effective radius convention. Polynomial direct simulation holds through $`O(L^3)`$. An unbounded factor above this fails already with one stretch. At the upper bound a moving center uses three physical blocks, and each internal cut is charged by repeated simulation on the same block. Short local turns can be numerous.

## Which implications survive a change of target?

Here $P$ asks for one unrestricted total polynomial-time surjection onto TAUT and an exact polynomial-time writer for each globally sound source. The writer must work on **all** full proofs. $S$ is deterministic finite soundness through a unary bound on **all** candidates, polynomial per description. $`H_j`$ is the corresponding unary test for eligible first acceptance on blank input with $`cL(t)^j`$ cells per tape at actual time $t$. The [separate comparisons](writers.md#the-separate-comparisons) give

```math
 \begin{aligned}
 S(C)&\Longleftrightarrow S(W)\Longleftrightarrow S(Q)\Longleftrightarrow H_3,\\[0pt]
 H_3&\Longrightarrow P(C)\Longrightarrow P(W)\Longrightarrow P(Q)\Longrightarrow H_2.
 \end{aligned}
```

The cubic-gap compiler uses only full validation sweeps, returns and a final output scan, with doubled custom length. Those sweeps compare two monotone projections. The full walk can visit one interval many times before starting the next. Spatial validation can still certify a computation, but emission in that order changes the requested string. The two-sweep example already costs exponentially many bits in a cube root against $Q$. Equal inspection tests imply neither of these direct simulations.

| Test of the missing arrow | Result |
|---|---|
| [Semantic release](writers.md#a-larger-class-covered-by-the-writer-hypothesis) | Partition one supplied run into $O(L)$ time intervals. If each has just $`O(L^2)`$ distinct live names over all its crossings at any one proof cut, $P(W)$ suffices. A cubic checked path builds one ordered stream per interval. Copy the truth data at temporal endpoints and spatial cuts. Compare the resulting auxiliary tautology before releasing the original. |
| [Ignoring short turns](retreat.md#a-wider-semantic-transfer) | It suffices to impose that test only at shifts of a center with a cubic-log neighborhood. A polynomial interval search finds the partition. There are legal sound runs outside this condition. |
| [Projection obstruction](projection.md) | With designated local readouts, preserving all satisfying assignments can require $`\Omega(mL)`$ traversals at squared name width. Even distributing the relation over many formulas at polynomial padding can require $`2^{(m/2)L^2-O(L^3)}`$ formulas. A verifier can discard this very gadget on a variable sound prefix. |
| [Exact register reformulation](joins.md) | On a polynomial cubic-space path with logarithmically many write-only strings, no joins gives $W$. Consuming joins give $C$. With the same final forward decoder, $W$ absorbs $O(L)$ joins of two long strings plus arbitrary joins with a side of length $`O(L^2)`$. Increasing either allowance by an unbounded factor breaks direct polynomial simulation. |
| [Changing consumption](reuse.md) | Bounded multiplicity of each insertion can be eliminated. Under the pinned shared-oracle argument, a growing allowance for retained copies defeats **unrestricted writers** even with $O(L)$ total joins. The very same oracle grants both original requirements. This is a control on the method, conditional on those oracle lemmas. |

**The remaining logical constraint.** On every frame on which the target releases a string, acceptance must imply its truth, even for an unsound description. In a reduction by comparison with an auxiliary proof this can be ensured by lifting a refutation to the compared formula on that checked representation. Other representations can be rejected by the release test. There is no requirement that a mixed input pass the link check, that the sweeping producer itself print the desired string, that assignments be recoverable in spatial order or that one family cover every refuting assignment.

There is a separate universal constraint on **invoking the premise**. The auxiliary sweeping competitor for which a writer is invoked must be globally sound. The [one-sided history construction](../logic-proof-onesided/history.md#what-an-unrestricted-verifier-can-and-cannot-supply) can even use a single forward scan. Its selectable true history coexists with false outputs on other proofs. A final equality check alone gives no writer for it. Conversely, when the phase condition holds, the checked-path construction is sound on every path of the auxiliary producer for a sound source, and the final link is safe even on unsound descriptions. No selector of writers or effective degree bound is used.

The obstruction from [binary weights versus signed units](../logic-proof/mass.md) at `a8762de23283556440c06c8e494b37c1d7a7a2e0` charges exponential mass for a particular target including its padded branch. Here the direct quantifier covers every sound sweeping target. In both cases the restricted resource can disappear in a different complete system. For example a polynomial-time decision procedure for the [padded narrow language](../logic-proof-rereads/rereads.md#a-single-padded-language-suffices) at `0586ba6aa2219ad8ef1d533ebe930dd4ecc35860` would already give exact unrestricted writers even for arbitrary rereads. Check the supplied padded string before removing its padding. An ordinary nonexistence result here would in particular rule out $`\mathrm P=\mathrm{NP}`$.

**Decision.** The direct route and the local assignment-preserving route are blocked by the quantitative bounds above. The unrestricted comparison is exactly whether removing the limit on joins of two longer strings in [the register model](joins.md#the-exact-missing-implication) preserves the writer requirement. A useful next test is a consuming join whose two operands each carry many different possible boundary assignments. A reduction must supply the writer for a sound intermediate producer and authenticate the link on arbitrary frames. A negative test must survive the loss of local readouts. Any proof using repeated free reuse should first confront the relative control.

## Primary comparisons and coverage

- [Guillon, Theorems 4.7 and 5.3](https://www.numdam.org/item/10.1051/ita/2016028.pdf#page=19) separates sweeping and two-way finite transducers for relations, including a unary side. [Baschenis, Gauwin, Muscholl and Puppis, Proposition 3 and Theorem 9](https://drops.dagstuhl.de/storage/00lipics/lipics-vol055-icalp2016/LIPIcs.ICALP.2016.114/LIPIcs.ICALP.2016.114.pdf#page=6) compare passes with concatenation-free registers and characterize bounded-pass definability. See also [their Theorem 3.3 on one-way definability](https://arxiv.org/pdf/1706.01668#page=7) and [Bose, Krishna, Muscholl and Puppis, Theorem 1](https://arxiv.org/pdf/2101.08011#page=8) on changing origins. Here a writer may replace the input, and a sound target need only include the produced strings in its range. The splice proof accounts for that freedom.
- [Alur and Černý, Theorems 1–3](https://drops.dagstuhl.de/storage/00lipics/lipics-vol008-fsttcs2010/LIPIcs.FSTTCS.2010.1/LIPIcs.FSTTCS.2010.1.pdf#page=8) give finite-state transformations through heap and streaming models. [Filiot and Reynier, Theorem 5.2](https://pageperso.lis-lab.fr/~pierre-alain.reynier/publis/fi20.pdf#page=13) compare bounded copying, copylessness and linear growth. Our quantity is the cost of identical outputs on supplied polynomial histories with logarithmically many registers, charged verification, one joint path and a forward decoder.
- [Grohe, Koch and Schweikardt, Lemma 4.1 and Appendix D](https://arxiv.org/pdf/cs/0505002#page=15) pass information across a data split under reversal and work bounds. [Glaister and Shallit, Theorem 1](https://cs.uwaterloo.ca/~shallit/Papers/nfa.pdf#page=2) use incompatible joined words. Our split is chosen after the proof layout is known. It must preserve the streaming output monitor as well as the final charges.
- [Mengel and Wallon, Theorem 9](https://arxiv.org/pdf/1905.05290#page=11) give a width lower bound via communication with a balanced partition and structural hypotheses on representations. Here order fixes multiple cuts, and conditioning simultaneously on all pass interfaces makes each remaining family a product across passes.
- [Chen and Flum, Theorems 3 and 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5) address full p-optimality, listings and bounded invariance. [Chen, Flum and Müller, pp. 5–7](https://basics.sjtu.edu.cn/~chen/papers/EATCS.pdf#page=5) give the soundness comparison. Our competitor restrictions and the additional release check on a supplied word leave the full equivalences unchanged.

I checked the scoped history and semantic index, followed the cited local proofs, and searched the offline academic graph and external sources for sweeping, one-way definability, reversal complexity, copyless registers and widths with auxiliary variables. Semantic history reported stale data. The partial local sources include S2AG CS dated 2026-11-10 with citing years from 2020 and abstracts from 2018, arXiv release 316 through 2026-12-25 and Crossref links to arXiv dated 2026-07. I checked citing and reference lists by preprint and published identifiers where available. Both records for `2101.08011` found 22 S2AG references. The ICALP 2016 and Guillon DOIs found four and two citing records respectively but no references. The FSTTCS 2010 and copyful transducer DOIs found 39 and 17 citing records with no references. The graph-width preprint and its arXiv DOI gave different citation totals. Editions and missing references have incomplete coverage. **Priority is open.**

## Reproduction

Run each Python file here with `python3 -B`. The finite tests isolate individual invariants. They neither search for proofs in an arbitrary target nor simulate the recursive oracle.

| Control | Observed |
|---|---|
| [direct.py](direct.py) | 256 template instances, 5,152 replays, 1,904 terminal overruns and 93,240 damaged certificates. Simple spatial sorting changed 766 orders. |
| [phases.py](phases.py) | 1,536 signed sweep traces and 14,912 wire tests. The interval optimum used multiple phases in 462 cases. |
| [retreat.py](retreat.py) | 52,238 legal signs including 4,856 with center shifts. 51,584 scale checks. |
| [projection.py](projection.py) | 576 opposite hub pair tests, 32,640 candidate subsets with 1,812 admissible products, 53,655 pass counts. |
| [joins.py](joins.py) | 67,392 paths at four short-string thresholds, 120,160 rejected changes of ranks. |
| [reuse.py](reuse.py) | 97,281 histories and 175 repeated-list layouts. |

From the repository's `lean` directory invoke the pinned Lean 4.19.0 with `-t0 -DwarningAsError=true -j1` and the relative path of each file. They import `Std`. The following reports the union of dependencies from `#print axioms` per file.

| File | Checked coverage | Axioms |
|---|---|---|
| [Splice.lean](Splice.lean) | Mixed steps with matched crossings and continuation across a shared endpoint | `propext`, `Classical.choice`, `Quot.sound` |
| [Phases.lean](Phases.lean) | Hereditary test, greedy endpoints and chronological composition of three kinds of connections | `propext`, `Quot.sound` |
| [Center.lean](Center.lean) | Neighborhood bound, physical edges that can trigger shifts, signed monotonicity | `propext`, `Classical.choice`, `Quot.sound` |
| [Projection.lean](Projection.lean) | Product constraints on varying terminals and clipped increment bound | `propext`, `Classical.choice`, `Quot.sound` |
| [Joins.lean](Joins.lean) | Changes of side from occupied intervals, piece conservation and the two ends of a string | `propext`, `Quot.sound` |

The machine constructions, cardinality estimates, asymptotic bounds, release implications and oracle transfer are hand arguments. No independent review is claimed.
