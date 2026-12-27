# What does disjointness buy at the turns?

The [first oracle](weights.md) already separates $Q$ from sweeping with **complete** literals and disjoint names in different streams. There is a further distinction. Keeping whole literals matters if disjointness is used to argue that essentially no assignment information crosses a **turn**. This test concerns successive sweeps in output order. The earlier sum concerns simultaneous interfaces **inside** the different sweeps.

Use the [same conventions](order.md#common-conventions). At each change of sweep charge the live names and the already supplied variable slots of a pending atom, as in [the definition](weights.md), after the old sweep's bits and before any of the next. A silent intervening sweep leaves the same charge. Use initial and final charge zero. Write $U$ for the subclass of $W$ with charge $O(L)$ per turn on all successful custom runs, with the coefficient fixed per producer. Every sweeping producer with disjoint names between sweeps and no split literal belongs to $U$.

**Additional candidate.** Fix an integer budget $`0\le h(m)\le a^2`$ with $`a=L(m)`$, obtainable in the same resources as [the lists](weights.md). For $`h(m)/a`$ unbounded there is a second recursive oracle $V$ such that $`P^V(U)`$ holds but $`E^V`$ fails for each of the following subclasses of $W$.

- Every turn costs at most $h(m)$, and every literal is wholly within an emitting sweep.
- Every turn costs at most $h(m)$, and distinct sweeps use disjoint variable names. A single literal can straddle the turn.

The two negative examples give **identical output strings on identical proofs**. At a turn between emitting sweeps one implementation pays solely in names and the other solely in pending slots. For $h=O(a)$ both transfers from $U$ hold by inclusion. The oracle statement is about the charged extension. In the ordinary language a split variable token can be charged at completion and the partial syntax is fixed for evaluation.

## One path instead of a forest

Use the [same direct source](weights.md#direct-sweeping-source) with $g=t=a$ lanes and rounds, all lanes present. Keep the bank order and key weights $`v=a^2`$. Place the $R$ triples in lane order exactly as before, **identifying the end vertex of each lane with the start vertex of the next**. This gives one path. Use weight $`s=\lfloor h(m)/8\rfloor`$ at these shared vertices and $v$ at all others. Each value has eight times its weight in bits, and $u=s$ is the minimum. Require $`a\ge 2`$, $`s\ge 1`$ and enough room, otherwise discard. Take scales with $`s/a\to\infty`$. All raw addresses keep the index framing from before. Within an $R$ entry put the left value **before** the key value and the right value afterwards. Word lengths obey the same bounds. Use a fresh oracle construction.

Print the whole literal on its own forward sweep in the first implementation, repeating the previous end row of $8s$ names as the next left row. In the second print the first part of the next lane's opening literal on the previous sweep, through all its left arguments and their delimiter. Its index is known from $m$ and the lane number. The next sweep supplies the key value and the right row. Thus all occurrences of the shared row are on the earlier sweep, with exactly $8s$ variable slots pending. Every other row is confined to one sweep as well. Silent returns preserve the charge. In either implementation the maximum retreat fits two adjacent rows and the arity fits a squared coefficient. The same anchor scans check $G$ before any printing. Truth on safe tables and falsity of the planted text follow verbatim from the common path.

## Grants and the first sample

In [the stages](gap.md) enumerate pairs of a $W$ description and a proposed integer turn coefficient. Use these pairs in the flag header and still make flags record **actual truth**. At elimination search over safe pairs of tables for either a false output or a successful output violating the proposed turn cap at an active new flag. A turn violation can be checked on the full supplied trace after constructing it. Freezing this safe completion permanently excludes the pair from the promise. A sound member of $U$ has a sufficiently large coefficient and at least that one pair survives from its introduction. This gives the required writer without a coefficient selector. All bounds on lengths and nested queries are unchanged because $W$ production and atom queries are squared.

If elimination fails then for every eligible proof on **every** safe completion both conditions hold. The unmarked table is safe. On a trace avoiding all planted triples during production, its output and turns are unchanged under planting. The first sampling runs on precisely this fixed chronological text and production.

Use the [first sample](layers.md#first-sample-conditional-on-one-bad-key-vector) with the individual vertex weights just defined. Throughout, the proof of the joint estimate uses the sum of weights and $`u/a\to\infty`$. All layers can use $`w_1=O(a^2)`$ bits, and each surviving first trajectory has intervals of total weight at most $`C=(w_1+2u)/4`$ across any cut. There is a better bound at the turns.

In this fixed production program use an assignment bit for a name only between its first and last uses. All positions and argument templates are hardwired. Keep pending variable values and the two flags. Newly used names receive fresh bits, and at the last use their values need only enter the indicated Boolean operation or pending slot. End the local operation before changing sweep. Thus at a turn the state takes only $`w_0=O(a)`$ bits, using the finite set of proposed coefficients and proof lengths at most $`2^{Da}`$. Even a header of constants of squared length in an unfinished atom is fixed here. The answer to a production call is also fixed. Use the actual local state bound $w_0$ at those cuts in the remainder threshold of the first extraction. Fixed weight there is at most

```math
 (w_0+2u)/4\lt u .
```

It follows by propagation that **no interval crosses any turn** of a first mixture. Interior cuts still satisfy the earlier bound. The joint probability estimate and avoidance of production probes are unchanged.

## Second sample in spatial order

The new issue is that $W$ need not produce in the spatial order used for checking a single word. Return to the [interval verification method](../logic-proof-accumulator/mixing.md#connecting-the-two-orders) at `c6199e54a1d92f896cb050d51f967f54c1562ad3`, with **weighted** lists and an extra empty-list check at turns. Here are the details needed for this change of order.

1. Use fixed chronological substeps per original transition for production, parsing and refutation including any charged calls. Give these substeps absolute numbers by transition time and substep index. Include pauses and the final move. Flush on the last printed bit by declaring the total number of bits, comparing the count at halt and checking every parser step. A proof returning fallback cannot refute. The turn rule for stays and reversals is that of [the spatial simulation](order.md#applying-this-to-actual-sweeps). Incorporate a turn check just before the first substep of the move in the new direction.
2. Give each vertex in a positive $R$ probe an interval $[l,r]$ containing the chronological substep $i$ of that probe. Carry live entries across the cut after $i$ exactly while $`l\le i\lt r`$, requiring continuation with the same label and timestamps. At the step require the entry on each incident cut where the interval extends. Start entries only at their announced starts and end them only at their ends. Point intervals need no cut entry. Require empty lists at both exterior ends and **at each turn**. Bound the list by total weight $C$, increasing to a fixed integer upper bound if necessary. By the preceding paragraph each first mixture admits all these certificates. Local checks need not by themselves prevent a label from being used later under a different interval.
3. Check a single $W$ trace in order of increasing physical cell using the two incident crossing lists and one common symbol for all visits. Guess and enforce the actual clocks, endpoints, turn rules, host, refutation and interval transitions. Make the actual signed probes. Within a rightward visit process the substeps forwards. Within a leftward visit process them backwards, guessing the predecessor and checking the actual forward transition and required answer. Split off a turning step from preceding stays where necessary, with the same intermediate state at the split. Guessed time ranks and adjacent states have to join. Include marker visits and silent suffixes. Consequently the restriction of this spatial order to one sweep is chronological or exactly reverse chronological, even for many probes during a stay. This is a nondeterministic finite layered test of the actual filtered output on some eligible proof.
4. One augmented record fits $`O(a^2)`$ bits. Each vertex and its two timestamps need a constant times its weight, since the timestamp and coordinate fields have $O(a)$ bits, $`u/a\to\infty`$ and the full labels have eight times their own weight in bits. Require total weight $C$ even on bad guesses. The parser can maintain the ordinary full squared window in this second program. Across $O(a)$ crossings the state size is $`w_2=O(a^3)`$. Both orders fit a common upper time $`T=2^d`$ with $d=O(a)$, including guessing lists and checking all ranks. Silent padding to a common horizon does not change any positive order.

Take the [second sample](layers.md#second-sample-with-all-producer-choices) in spatial order. Start with the corresponding complete annotated traces of first survivors. The intersecting-interval estimate uses **chronological** time within each such trace. It still pays for every potentially nonzero truth bit, since neighboring vertex positions still specify a unique key coordinate. The same support law, restrictions, overhead $`2d+C/u+2\le u`$ and consistency argument apply. Fewer than a fixed multiple of $a$ keys can have positive mentions on both sides of a **spatial** cut. The output of a survivor is still a real refutation. A positive $R$ probe can occur only in evaluation.

For any vertex mentioned by two positive triples the two timestamps agree by second-sample propagation in spatial order. This forces one common interval in the reconstructed chronological trace between the probes by the continuation check. It cannot cross a turn. We use here exactly the distinction between propagation of the field and verification of a contiguous interval. The earlier [same-clock argument](layers.md#what-survives) by itself would not suffice for $W$.

## Why one sweep is forced

By safety the surviving table pair has a joint witness. Choose one positive probe for each triple and edge of this witness. Consecutive triples in path order share a vertex, hence their chosen probes belong to the same sweep by the empty-list test. Induct along the single path. **All selected triple probes lie in one sweep.** They may have arbitrary order inside it.

Cut spatial verification just after half the bank medians. The [bank argument](layers.md#the-contradiction-on-a-single-cut) only uses the fixed-key bound at spatial cuts. Therefore some whole round is early and another late. The selected probes on the early side form a prefix or suffix of the chosen sweep's chronological order restricted to these probes. So one chronological cut separates the two colors, also for a reverse visit. Each lane contains probes of both colors. Adjacent triples **internal to that lane** then require a vertex of weight $v$ spanning this cut. Distinct lanes force total weight

```math
 gv=a^3\gt C .
```

This contradiction proves the same bad-fraction estimate for the new active tests. In particular a choice of proofs across all the allowed sweeping producers cannot invalidate the estimate.

The [length diagonal](gap.md#if-there-is-no-elimination) now applies with the modified elimination rule, $`u=s`$ and the two identical source texts. A missing proof works for both sources at the same length. A planted halt is false for both. Thus every sound unrestricted polynomial-time target fails to simulate either corresponding source with any polynomial length bound. This proves the two failures with one oracle.

## Implication for the ticket

Write $D$ for sweeping with disjoint names and whole literals, and $J$ for disjoint names allowing split literals (token completion determines the stream of an occurrence). There are two separate charged examples.

```math
 P^O(Q)\land\neg E^O(D),\qquad
 P^V(U)\land\neg E^V(J),\qquad D\subseteq U\subseteq W .
```

The first uses [the full squared list](weights.md) with logarithmically many sweeps. The second uses $`h(m)=a^2`$ here. It also separates $U$ from whole-literal $W$ with shared names. Thus even proving the ordinary transfer for whole disjoint components would leave a separate step to the full model. A proof of that step which survives this charged extension cannot follow from the smaller writer premise alone. These examples concern **different** oracles, and neither gives an ordinary lower bound.

## Checks

[Turns.lean](Turns.lean) verifies the single-sweep consequence of local continuation for a common interval on each successive pair, and the passage from either orientation of a spatial cut to one chronological cut. It assumes the verified adjacency intervals and the within-sweep order. [turns.py](turns.py) compares 8,880 token trace pairs with varying row sizes and placement, checking identical text and both charge vectors. It tests 68,812 directed cuts with arbitrary witness order through seven triples. Neither check proves the probability estimates, the spatial verification mechanism or the unbounded diagonal.
