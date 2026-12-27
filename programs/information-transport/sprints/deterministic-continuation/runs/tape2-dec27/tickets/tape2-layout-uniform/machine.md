# One charged run from blank on the paired law

**Uniform upper bound · [reuse](../../../../../../OBLIGATIONS.md) · candidate.** For every fixed rational $`0\lt\mu\lt1/8`$ there is **one** deterministic exact decider on all inputs with the following costs for all sufficiently large lengths. Use [these parameters and models](recovery.md#a-family-of-possible-descriptions). In particular $`N=2^n`$, $B=N/2$, $`F=0^B`$, $`S=\lfloor N^\mu\rfloor`$, $`D=S\lceil\log_2 S\rceil`$ and $`Q=\Theta(\sqrt D)`$ with the precise rounding there. The pairing is the one in [trade.md](https://github.com/amcnamara/research-complexity/blob/527111a8c28c08518b68944a2e1e7aeed3f5824b/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/trade.md), for **any** allowed trade parameter.

| Input | Through the advance off $F$ | From there to the permanent marker | At the marker |
|---|---|---|---|
| Every planted YES with nonzero suffix | $O(N)$ steps | $`\Theta(BQ)`$ steps and work moves | Accept in $O(1)$ steps |
| All zero | $O(N)$ steps | $O(B)$ steps | Accept in $O(1)$ steps |
| Every paired NO | $O(N)$ steps | $`\Theta(BQ)`$ steps and work moves | Enter unrestricted exact fallback |

The YES time bound through halt has **no exceptional seeds**. Through the displayed fast work the head visits $O(D)$ cells in total, and edits and moves separately cost at most the steps shown. The negative row includes recovery of the planted word and its exact changes in a compressed record. There is **no fast rejection bound**. The construction even reaches a lossless record in the same time with $O(nD)$ cells for arbitrary changes in at most $33D$ suffix positions.

Use the [sprint model](../../../../SPRINT.md). Fixed finite control and alphabet, blank integer line, one local work head, separate one-way pausable input, increasing binary order, no observations apart from the two scanned symbols. No clock, length, advice, reset or feedback. A constant number of tracks means one product alphabet. Threshold and basis are those in [recovery.md](recovery.md), with either price for constants. Give one verdict. Reject malformed lengths.

## Before the first one

Keep the number $r$ of leading zeros in binary with its low bit at a marked home cell. Update on each zero before advancing. Flip the low ones, set the following bit, extend the high mark if necessary and return home. The number of visited digits on the outgoing legs of $p$ increments is at most $`p+\sum_{i\ge1}\lfloor p/2^i\rfloor\le2p`$, plus constant overhead per increment. Retain in control whether the last increment first reached a new digit, counting the first digit on reaching one. This tests for a power of two. A finite small-length flag handles the initial cases, including the empty input. At the marker on an all-zero word the length and constant test thus suffice. All preprocessing through the cut took $O(B)$ steps and $O(n)$ cells, with the **same full configuration** for every continuation. No test even inspected the first suffix symbol before that cut.

Hold the first one. On the promised prefix with a nonzero suffix necessarily

```math
B\le r\lt 2B,\qquad B=2^{\lfloor\log_2 r\rfloor},\qquad n=1+\lfloor\log_2 r\rfloor.
```

Use these guesses whenever $r$ is large enough. On arbitrary input this is the only dyadic length compatible with a zero first half followed by a nonzero second half. At every smaller candidate endpoint only zeros have been counted. There were **no earlier preparations**. More input than predicted cannot have a longer compatible zero half. A failed guess will enter exact fallback. For small $r$, including zero, one may use fallback immediately. If $`\mu=a/b`$, compute $S$ by binary search for the largest integer $s$ with $`s^b\le 2^{an}`$. Bit lengths, logs rounded by integer comparisons, offsets and the division of $r-B$ by $`T=Q^2`$ cost $`\mathrm{poly}_\mu(n)`$ steps.

Process the first $r-B$ suffix zeros as virtual letters, because they too impose constraints. Use ordinary batches with no input advances for the complete virtual ones. Mark the single transition to real input in the next batch by its row and slot, during initialization. A local batch counter and a flag at the beginning of the slot array suffice to enable this mark on just that batch. Until the mark, the first one stays under the input head. At the mark start using the actual letters, including that one exactly once. Thus even a first one on the last position has a charged implementation.

## Ordinary batches

Use one consecutive record per field argument $x$ in increasing order. Each has width $`C_\mu Q`$ with a fixed sufficiently large integer multiplier. Give it its own batch counter, slot name, affine matrix, current demands, raw batch row indexed by $w$, and scratch tracks. Write the high word $`u=(v,w)`$ with $w$ the low $j$ bits. Within batch $v$ the lookup is

```math
(x,A_x w+c_x(v)).
```

Neither a permutation nor a translation is required. The first batch need not see the whole seed. Each slot needs only $`\mathrm{poly}_\mu(n)=o(Q)`$ cells and steps for its arithmetic outside the arrays. Even moving a small local counter across the whole record takes only $`O(Q\,\mathrm{poly}_\mu(n))=O(Q^2)`$ steps.

For each successive $w$, sweep the array forward. Take one observation per slot at its current mark, store it and move the mark to the next entry. Return across the array between rows without advancing input. End flags identify the last slot and row. Thus $Q$ rows each take $`\Theta(Q^2)`$ moves. Do all of the following batch work while holding the last real letter of the batch, if any, before advancing off it.

* Transfer each slot's list of $Q$ demands to the corresponding seed cells by the [reverse fold](https://github.com/amcnamara/research-complexity/blob/d039e72cc56489a162e496f167801fe140780bdb/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout/fold.md#propagating-observations-back-to-the-seed). Union sets on collisions and give empty demands to unused indices. Keep the raw observations and old demands on separate tracks until committing.
* For the local cost, [two-sided elimination](https://github.com/amcnamara/research-complexity/blob/d039e72cc56489a162e496f167801fe140780bdb/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout/batch.md#local-rearrangement) factors the binary affine index map using at most $`10(i+1)`$ adjacent operations at depth $i$ from the high end. This includes resetting bits of a rank-deficient map. In reverse, a copied half collects the union of its two images. Swaps and XORs just permute quarters. Shuttle each symbol within its own block, paying at most a constant times $`\sum_{i=0}^{j-1}10(i+1)2^i(Q/2^i)^2\le40Q^2`$ per slot plus $`Q\,\mathrm{poly}_\mu(n)`$ for marks and instructions.
* Combine with the current demands. In the consistent case commit by a sweep, updating local counters. A conflict triggers the repair below. Counters for the end of the predicted suffix are local. No ordinary row visits the stored exclusions.

This is $`O(Q^3)`$ transitions per ordinary batch of $T$ letters. The full sweeps themselves supply the matching move count. A coherent but wrong candidate can persist arbitrarily long without extra trials.

## Pricing a repair

Keep the immutable pre-batch record and raw batch in the [matching procedure](recovery.md#one-record-even-after-changing-the-model). At most a constant number of records are live. Use $a$ for the old model and $b$ for the one now being tested. Recompute demands on all observed positions except the proposed excluded units. To find a contradictory pair, it suffices to loop over **one target cell at a time**, keeping a witness position for each letter there in scratch.

1. Add all relevant old literals and fresh batch bits directly.
2. For fixed $x$ and old and new second indices $y,z$, use the simultaneous conditions $`L_{a,x}(u)=y`$ and $`L_{b,x}(u)=z`$. The old high words range over an initial interval. Delete the high words excluded at this slot by **either** the old or new list. This leaves $`O(Q^2)`$ intervals at most, using sorted unit indices. For a chunk list, use just its chunk indices. For a point list, skip other slots. For mixed lists merge the two sorted streams. No per-position address array is needed for literal chunks.
3. Split each remaining interval into $O(n)$ binary prefix intervals by its two end paths. On each test consistency of the two affine equations and prefix constraints by binary elimination. Recover one solution if present. The old demand at this cell then exists and is a singleton. Add it with the recovered witness. The method is the existence version of the [earlier intersection count](https://github.com/amcnamara/research-complexity/blob/d039e72cc56489a162e496f167801fe140780bdb/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout/layout.md#checking-a-possible-end-without-unpacking). All positions represented by this test demand the same letter.
4. On conflict use the two witness units as the next edge. Otherwise write the new demands and regenerate the excluded literals from the immutable description. Keep the matching exclusions for the next batch. On changing model or list restart the matching with no exclusions, still using exactly those immutable data.

Here is a conservative count in which every remote access is paid. One recomputation visits $`Q^3`$ triples with $`O(Q^2)`$ gaps or index checks per triple and $`\mathrm{poly}_\mu(n)`$ elementary operations per check. This also covers sorting the at most $`O(Q^2)`$ indices by elementary comparisons once per recomputation, scanning $`O(Q^2)`$ literals per target cell, regenerating raw chunks, initializing the records and setting new local counters. At most $`O(Q^5\,\mathrm{poly}_\mu(n))`$ elementary operations suffice. Charge a traversal of the entire storage with traveling binary counters and return per operation, at most $`O(Q^2\,\mathrm{poly}_\mu(n))`$ steps. The counters, elimination scratch and one target's witnesses use only polynomial space in $n$. Arrays, exclusions and literals need $O(D)$ cells in the first list and $O(nD)$ in the second.

Each interrupted batch starts with a conflict on the current model outside all its exclusions. Consequently it selects an edge or exhausts a trial. Across both lists there are $`O_\mu(Q\,\mathrm{poly}(n))`$ models counted with repetitions, each with $`O(Q^2)`$ edge selections. One successful recomputation per interruption and the switches add at most the same order. Total steps outside ordinary batches and the initial zero count, including array placement, final exception comparison, the positive mask test and all repairs, fit

```math
O_\mu(Q^{10}\,\mathrm{poly}(n))=o(B),
```

since $`Q^{10}=O(D^5)`$ and $`5\mu\lt1`$. The batches cost $`\Theta((B/T)Q^3)=\Theta(BQ)`$. Nothing in this bound charges an input scan separately for each trial.

## Ending and escapes

Before the last predicted advance compare the completed prediction to every excluded literal. Store the difference mask, keeping the ability to reconstruct the entire prefix. On a surviving chunk record also allow the [positive mask test](masks.md#a-flag-carried-through-the-final-advance), with its extra computation completed before that advance. The calculated flag suffices at the next inspection **only if the marker is there**. Complete agreement at the right length verifies the positive circuit in [recovery.md](recovery.md). Every planted YES achieves this, by full-word separation. On a paired NO a surviving record must disagree, and the actual word remains available for exact decision.

An unexpected marker in a batch leaves the preceding record and the marked raw part of that batch. Exhausting the models leaves the same record and an entire raw batch. Extra data beyond the predicted end leave the full record. In each case preserve the zero prefix and any not yet processed input. The input cursor convention distinguishes an already entered but still held last letter from an unentered letter. Advance past the former once, append any remaining stream literally and reconstruct using the actual length. Marker mismatch, exhaustion, or a failed comparison never suffices for a negative verdict. A finite exhaustive circuit check at the actual threshold supplies full-domain totality, with $`2^{O(D)}\mathrm{poly}(N)`$ steps sufficient on the paired NOs including reconstruction. No upper bound at the fast positive scale is inferred for this stage.

## Replay

[replay.py](replay.py) tested 32,428 first-one offsets, 13 all-zero lengths, 11,520 affine interval queries and 19,135 nonempty old/new intersections in record updates. It compared 3,840 complete prefixes with literal replay including 612 interruptions, 666 switches, 45 changes of unit size and 320 trial exhaustions over the tests. The 512 exhaustive tiny cases include instances below the separation regime. All 72 larger recovery tests returned the original predicted word and the exact changes. The finite test uses direct union as the specification of the local fold. I reran the earlier batch and fold tests, including 45,731 singular linear parts and 37,904 reverse unions. Their Lean checks cover the geometric sum and demand logic. [Cover.lean](Cover.lean) covers the abstract matching and reconstruction lemmas. The experiments do not simulate the physical transitions or decide MCSP.

```sh
d=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-layout-uniform
python3 -B "$d/replay.py"
python3 -B "$d/../tape2-layout/batch.py"
python3 -B "$d/../tape2-layout/fold.py"
node graph/github_math.cjs "$d/machine.md"
```
