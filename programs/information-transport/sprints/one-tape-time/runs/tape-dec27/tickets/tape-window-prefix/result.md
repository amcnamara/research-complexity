# What does prefix causality cost?

**WINDOW · windows obligation · candidate.** Agreement on the entire past before each unseen input symbol preserves the universal time ceiling. For every positive length $N$ and every nonempty catalogue $Y$ of log size $`h=\log_2|Y|`$, one fixed finite local nondeterministic relation admits a prefix-consistent supply of time

```math
O\left(\frac{N(1+h)}{\log_2(2+h)}\right)
```

closed under iterated timed splices against a single common reference. Every legal assembly returns the selected history of the assembled word. This includes prefix agreement **after** splicing. There is one blank binary work tape, one pausable one-way input, one final decision and no required resets. The ceiling concerns a proof method. In the constructions, paths outside the required closure can accept false words.

| What has to agree | Domain of the supply | Evidence |
|---|---|---|
| Prefix histories and actions at equal whole configurations, with no clock for selection | Every word, either decision, at a fixed length | [A frame binds an entire label update](prefix.md) with $`O(1+h)`$ cells, even when distinct prefixes merge |
| The entire input phase uses the same deterministic local copy, even across lengths | Every word, either decision | [Overlapping frames after the marker](deferred.md) use $O(N)$ cells and the same time order |
| Equal actions at equal time, head positions, state and scanned symbols, also at equal whole configurations without a clock | Accepting words only | [Changing prefix codes](carry.md) retain the time order. With positions but no clock even in the local comparison, $`O(N(1+h))`$ steps suffice |
| Soundness only on the original required splices, after a common prefix | An explicit sparse family | [Matching lower bound](sharpness.md) on remaining time. It even prices moves unless the elapsed time is already large |

The location of the choice matters. A global selector can write a label using the previous label and the just collected bits. A crossing timed by a chunk of the resulting frame then tests all its contents against the same donor whenever that chunk changes. The copy-first variant makes every such choice after first arrival on the end marker. In the positive-only variant, the same role is played by changes of code bits preserved across successive visits. None of these tests forces one action on the **same local observations at unrelated occurrences**. The [explicit write conflict](replay.md) survives equality of positions and time in the first construction and is visible arbitrarily far from the distinguishing bit.

## Why the domain of the supply matters even with local consistency

Here is a second separation. It uses a short-description *family of catalogues*. It does not identify an individually hard language.

Take even $`m\ge2`$, $`N=m^2+2m+1`$ and

```math
Z_m=\{1^m0\,u\,0^{m^2}:u\in\{0,1\}^m\},\qquad h=m/2.
```

Choose any subset $`Y\subseteq Z_m`$ of size $`2^h`$. A **single ordinary deterministic machine**, even independent of $Y$, supplies accepting paths on $Y$ in linear time with all the required closure properties. It also accepts the rest of $`Z_m`$.

Use the unary header to mark out $m$ work cells, copy the next $m$ bits there, then consume the tail with no data-dependent delay. At the marker, for each stored position in turn, read that bit and carry it in control during a full measured scan of the $m$ data cells. Give the two values disjoint control states for the entire scan, including entry and exit. The measured scan always goes left to right. Preparation and return sweeps move a single index flag to the next position. For example, start each round at the left, read the flagged bit on a complete preparatory sweep, return with the bit, make the measured sweep, then move the flag right by one in a further scan and return. Stop after the last flag, detected by an endpoint mark, and accept once. All scan lengths and directions on these words are independent of their payloads. A constant number of tracks can be implemented with fixed-size binary blocks. Use the same number of microsteps for either bit and retain the selected bit in the control on every measured microstep. This uses $`O(m^2+N)=O(N)`$ steps on the supplied words. Behavior on other shapes is immaterial here.

A legal assembly of these deterministic runs must be the actual run on its input. At each input position it reads a symbol from the same position on a supplied word. Thus it preserves the header and tail. If the assembled data differ at a position from the reference, its corresponding measured scan has disjoint state from the reference throughout. No internal donor change is permitted. All the stored data read on this scan therefore belong to a single supplied word. The assembly returns that word, proving closure for every subset and every iteration. The machine does not have to know the subset. This shows why adding equality of ordinary local actions **on positive examples alone** still leaves global soundness to be proved.

Now require correct decision paths on **all** words. Grant agreement of actions only when time, both positions, control, input symbol and the work tape within radius $r$ all coincide. These are weaker equality requirements than ordinary local determinism. With a fixed bound on the state count, a table describing the selected actions through time $T$ has at most

```math
O\big((T+1)^2(N+1)2^{2r+1}\big)
```

bits. The time and work position each have at most $`T+1`$ choices, the cursor has at most $`N+1`$ and the neighborhood at most $`2^{2r+1}`$, with fixed padding at the left end. States, symbols and actions have constant size. Include halt and answer and fill unobserved entries arbitrarily. From the blank tape this table determines every run on the supplied domain by induction. When every word is supplied, it therefore determines $Y$. A consistent table on positive examples alone does not.

For any fixed polynomial time bound and fixed $`0\lt\epsilon\lt1/2`$, taking $`r\le(1/2-\epsilon)h`$ makes the bit count $`o((m-h)2^h)`$. There are at least $`2^{(m-h)2^h}`$ subsets, by the product formula for $`\binom{2^m}{2^h}`$. Thus a uniformly chosen subset fails to admit the all-input supply with probability tending to one. This counting comparison allows nonuniform action tables and needs no splicing premise for the lower bound. Conversely the first construction fits in radius $O(h)$ here since its whole visited work region does. The radius order for this specific consistency comparison is sharp. No conclusion for a particular low-description target follows from the count.

## Implication and controls

* The [sprint](../../../../SPRINT.md) asks for a cost that survives arbitrarily small threshold exponents. At the [matched gate and machine conventions](../tape-window/comparison.md) of `be8904f75b59f21cf2090cd195ea8581ce76433e` the catalogue bound gives $`O_\mu(NS)`$ for fixed rational $`0\lt\mu\lt1`$, $`S=\lfloor N^\mu\rfloor`$. Prefix causality gives no escape from that order. There is no new MCSP lower or upper bound here.
* An unrestricted trie of live prefixes plus a dead state uses one transition per symbol and returns one answer on the marker. Its growing control hides the state update. The frame experiment keeps finite local control and physical movement, while leaving the choice among locally available actions free under specified consistency tests. The next missing implication is a cost of implementing such a choice by **one fixed table on the control state and two scanned symbols**, with soundness on inputs outside the accepting examples.
* [Thistlethwaite's research note, exclusion 2](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/RESEARCH_NOTE.md#L55-L65) already copies before guessing a circuit and pays verification time. Hence a whole-word guess before the first input fork is unnecessary even for that control. Merely deferring the guess gives no guarantee of identical histories after arbitrary splices. Here that additional guarantee is proved for designated paths. The relation need not enforce it on other branches.
* The [previous joint result](../tape-window-joint/scope.md) at `6664ab29de339cc2a8061b7331df8d4054eb9156` distinguishes a common reference from unrestricted compatible fragments. The [new parity test](replay.md) keeps the causal schedules but drops the common reference, and the [early transfer test](carry.md) keeps the reference but removes protection of the changing code. They fail for different reasons.

## Prior statements and verification status

[Thistlethwaite v1, §§3–4](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L97-L175) and [Khanukov v1.0.2, §§2–4](https://github.com/khanukov/mcsp-adaptive-splicing/blob/c98b0f6e4bee36ea14909ed381137e19aa0bcef6/paper.tex#L58-L128) give the earlier local timed replay arguments. I checked the source versions and the port, mark and guessed-path conventions. The [earlier comparison](../tape-window/comparison.md) records the pins and the adaptive author's own comparison. These are external preprints. No formal build of either source is claimed. The current lower calibration adapts the [bounded lookup argument](../tape-update-transition/transition.md) at `f0be7082f1a583bf48c6f7a52fee42722be68365` to timed, selected paths. Its actual lookup machine and the present path selector have different resources.

The distinction between whole-configuration choice and a finite local transition is known in automata theory. Guha, Jecker, Lehtinen and Zimmermann, [LMCS 20(1), 2024](https://lmcs.episciences.org/12860), [§10, Lemma 10.1 and following discussion](https://arxiv.org/pdf/2105.02611#page=31), obtain positional resolvers for history-deterministic pushdown automata and distinguish them from a choice depending only on the top symbol and state. Here only specified paths and their common-reference assemblies must be sound. We make no claim that the entire relation recognizes the desired language as a history-deterministic automaton. The timed constructions and bounds are separate arguments.

I searched the shared program and historical index for causal accepting paths, prefix agreement and splicing, using semantic search with stale historical vectors, and the academic index under history determinism. I checked the primary statements and searched current public sources. The S2AG CS snapshot of 10 November 2026, Crossref links from July 2026 and arXiv metadata through 25 December gave 18 citing and 37 referenced S2AG items and two citing Crossref items for the pushdown article under its preprint and published identifiers. The December deposit DOIs in the program comparison returned no matches. Forward citation coverage for the preprints is incomplete. No priority claim or independent verdict follows.

[Prefix.lean](Prefix.lean) and [Carry.lean](Carry.lean) check the pass and label arguments and the conditional ownership induction. The hand proofs identify their remaining hypotheses. The [replay note](replay.md), [price test](sharpness.md) and [changing-code checks](carry.md) give the executable coverage and counterexamples. The resource and counting arguments are by hand.

**Next decision.** Require a consequence of the same local action being used at unrelated occurrences, together with a soundness obligation outside the selected paths. Test any such argument on the padded subsets above before applying it to a short-description language. A bound on the quantity of common past alone or a demand that the first choice wait until the marker would miss both constructions.
