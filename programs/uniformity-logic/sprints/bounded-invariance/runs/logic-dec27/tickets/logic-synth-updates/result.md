# Cyclic updates through the fourth power of the logarithm

**SYNTH · [proof obligation](../../../../../../OBLIGATIONS.md) · candidate for independent review.** The exact criterion is absence on **an ordered sequence of overlapping pairs of freely supplied pages**. One cubic-logarithmic word suffices for several restricted tests of the answer. Extending that transfer to all the tests, or going from these updates to unrestricted matching, faces a common-oracle obstruction.

## The exact statement

Set $`L(t)=\lceil\log_2(t+2)\rceil`$, $`w=\max(1,\lfloor L(t)^3/8\rfloor)`$ and $`b=\min(t,L(t)^4)`$. In $Y$ a stream of length $2tw$ has $t$ blocks, each interleaving two rows of width $w$ in old and new order. The next old row equals the preceding new row. Only column $`i\bmod w`$ in block $i$ may change, and only for $`0\le i\lt b`$. The guard covers the entire stream. Write $D$ for the same matching without the restriction on changes.

At scale $n$ let $`k=L(n)`$, $`p=k^3`$. Supply any $k+1$ pages of $p$ bits each. Read the following view once in order, allowing stays, with $I$ denoting interleaving.

```math
 I(x_0,x_1)^p\, I(x_1,x_2)^p\cdots I(x_{k-1},x_k)^p\, x_k^n .
```

The forward error tester has binary scale, a polynomial clock and squared-logarithmic visited work per tape, including origins and final moves. A stream tester has binary length instead. The pointwise assertion requires **one** nondeterministic recognizer correct for absence of a legal accepting run on each supplied input, even where other inputs fail. Its shortest accepting time must be polynomial per fixed tester uniformly at clean bounds, where every admitted input through the bound is good. Joint recognition asks whether the bound itself is clean, timed on all true instances including clean prefixes of unsound descriptions. Bounds are unary and inclusive. The degree may depend on the description without being computable.

Use the [proof rules and notation](https://github.com/amcnamara/research-complexity/blob/059e13679a7c665d92981544080eea34e317d7cb/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-cubic/interface.md#quantifiers). For $O$ one unrestricted deterministic polynomial-time surjection onto TAUT must give a polynomial proof-length bound **per globally sound competitor**, covering its exact output on every full proof. $`F[G]`$ uses the forward producers with external guard $G$. $`S_N`$ is joint finite soundness with the shortest-time convention. For ordinary machines the entries within each cell are equivalent.

| Data or guard | Pointwise | Joint |
|---|---|---|
| One immutable cubic-logarithmic word, or its static copies $`B_3`$ | $`A_3\iff O(F[B_3])`$ | $`J_3\iff S_N(F[B_3])`$ |
| Ordered pairs above, or $Y$ | $`A_{\rm pair}\iff\mathcal A_Y\iff O(F[Y])\iff\mathcal U_Y`$ | $`J_{\rm pair}\iff\mathcal J_Y\iff S_N(F[Y])`$ |
| Unrestricted matching $D$ | $`\mathcal A_D\iff O(F[D])\iff O(Q)`$ | $`\mathcal J_D\iff S_N(F[D])\iff N_3`$ |

Read **upward** in either column for implications, and from joint to pointwise in each row. In addition a freely reread quartic-logarithmic word gives $`A_4\Rightarrow\mathcal A_Y`$ and $`J_4\Rightarrow\mathcal J_Y`$. For the raw criteria the tested machine gets the word and no horizon, with squared work charged at its actual accepting time. $`N_3`$ uses blank input and cubic-logarithmic work. $Q$ has two forward proof heads with cubic-logarithmic gap. $`\mathcal U_Y`$ uses one system on the values of globally valid logarithmic-work forward generators for the [same padded language](https://github.com/amcnamara/research-complexity/blob/059e13679a7c665d92981544080eea34e317d7cb/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-cubic/interface.md). See the [matching equivalences](https://github.com/amcnamara/research-complexity/blob/059e13679a7c665d92981544080eea34e317d7cb/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-cubic/comparison.md) and [proof of the comparisons](transfer.md). Deterministic pointwise time instead corresponds to deterministic writers. A bound on shortest proofs supplies no method of finding one.

## What preserves the tested answer?

* [Encode every opportunity](pages.md). Use the initial row and one replacement bit per opportunity, even when unchanged. There are exactly $`2^{w+b}`$ streams at this length. Strict-change values alone lose the positions. Full and partial sweeps are determined by their endpoints. Conversely two interleaved banks, alternately held fixed and replaced, realize the page view. Both maps preserve each answer at mixed bounds and exclude extra errors between image lengths.
* [Compress the predicate](transfer.md#an-ordinary-positive-result-with-a-cubic-word). When it factors through the terminal row and a cubic-logarithmic summary computed by a single bounded scan of the independent bits, check feasibility by guessing those bits once. This gives the exact answer even for a test using weighted contributions from every expanded position. Omitting feasibility can create errors at a clean bound.
* [Allow nondeterministic summaries](passes.md). For joint absence, the raw error machine can guess a feasible cubic-logarithmic summary and test it. Pointwise recognition can use a polynomial-time list covering all possible such summaries. Alternatively simulate several ordered readings of a single, possibly longer output with all live configurations and boundaries together in squared-logarithmic work. Query the terminal group and retain exhaustive individual testing at mixed bounds. The individual shortcut alone can miss a good input in a bad group.
* [Charge the exact output](transfer.md#why-supplying-the-output-separately-matters). One sound producer can distinguish every log by its exact tautology. Even with the common padded branch, a direct cover by static cubic competitors under a common polynomial input-length cap requires at least $`2^{w+b-O(L(t)^3)}`$ competitors. The length guarantee need not be uniform over a growing list. An unrestricted verifier can instead carry the original proof and release its exact output on a certified link. The count leaves this possibility open.

## Where the implications stop under charged oracle access

With the [same charged oracle in every role](oracles.md#model-and-implications-used), separate recursive oracles give the following counterexamples. They impose **no ordinary separation**.

1. [Four constructions](oracles.md) give deterministic joint inspection for the static cubic test while even common short proofs fail for $Y$, then inspection for $Y$ while short proofs fail for both static quartic data and unrestricted matching. The other two constructions distinguish those upper comparisons in either direction. The [recombination argument](recombination.md) charges a fixed choice of the entire immutable input just once across all graphs. The construction selects one existing short proof before changing an independent mark, so even an inefficient choice of proof is covered.
2. [A fifth construction](joint.md) gives deterministic pointwise decisions fast at clean bounds for every fixed ordinary polynomial-time guard. Even nondeterministic joint recognition and joint finite soundness fail already for the cubic static test, hence for $Y$ and $D$. The stage first preserves an actual error or enables individual answers for each affected description. It then protects one complete accepting path of the purported joint recognizer.
3. [Sharp growth conditions](thresholds.md) hold for implications valid at **every** such oracle. Let $Y[h]$ use a nondecreasing polynomial-time logarithmic-work cap $`0\le h(t)\le t`$ on unary $t$. For pointwise recognition, joint recognition, common length and joint finite soundness separately, the four rows below are exact. Sufficiency also holds for ordinary machines.

| From | To | Condition |
|---|---|---|
| $`B_3`$ | $Y[h]$ | $`h=O(L^3)`$ |
| $Y$ | $Y[h]$ | $`h=O(L^4)`$ |
| $Y[h]$ | $Y$ | $`h=\Omega(L^4)`$ |
| $Y[h]$ | $D$ | $`h(t)=\Omega(t^\delta)`$ for some $`\delta\gt0`$ |

[Decision for PROOF](receiver.md). These examples reach the cubic gap, whole sweeps and logarithmic crossings via the specified proof maps. They leave the implication from writers for whole sweeps to writers for logarithmic crossings open. Receiver uptake is pending. [Sources and search limits](sources.md) distinguish the deductions here from the unrestricted length criterion and prior path arguments. Priority remains open.

## Replay and next test

From this directory run each of [pages.py](pages.py), [fold.py](fold.py), [parallel.py](parallel.py), [deficit.py](deficit.py), [stages.py](stages.py), [gate.py](gate.py) and [scales.py](scales.py) with `python3 -B`. They passed, including 283,140 stream candidates, 16,384 terminal predicates, 262,144 two-pass cases, 4,096 signed probe histories, 2,077 mark trials, 15,360 reservation cases and 29,997 stretch inequalities. The respective notes state the toy parameters and adverse controls.

From the repository's `lean` directory run Lean 4.19.0 with `--trust=0 -DwarningAsError=true -j1` and each path. All passed. In the table the three standard axioms are `propext`, `Classical.choice` and `Quot.sound`.

| File | Checked claims | Axiom report |
|---|---|---|
| [Pages.lean](Pages.lean) | Recovery from endpoints, legal sweeps, bank carry and layout | All three for layout, the other lemmas omit choice |
| [Deficit.lean](Deficit.lean) | Global and local charges, residual and final sum | `propext` alone for residual, also `Quot.sound` for the others |
| [Gate.lean](Gate.lean) | Enabled replies, preservation and finite avoidance | None for preservation, all three otherwise |
| [Pinned Mixing.lean rerun](https://github.com/amcnamara/research-complexity/blob/8627d01fc3c12ba8393d468b09c9858f52a77487/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-logcross/Mixing.lean) | Sign consistency and latest appearance | All three |

The machine simulations, clock and release arguments, restrictions, conditional walk probabilities, oracle stages and asymptotic estimates remain hand proofs. Independent review should test the common choice charge, the order of proof selection and marking, and the enable decisions before the joint path search.

A distinct next test is the case of a polynomial **number** of reachable cubic summaries per input with no supplied enumeration. Can short absence certificates cover all reachable summaries without trusting a purported complete list? A positive answer must protect against omissions on malicious proofs and preserve the single per-description polynomial. The general [proof obligation](../../../../../../OBLIGATIONS.md) remains open.
