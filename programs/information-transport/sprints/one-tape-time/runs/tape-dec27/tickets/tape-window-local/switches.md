# How far may a reference move?

The [positive theorem](proof.md) allows a fresh reference at every batch, fresh choices at every iteration, and either common-reference rule by itself. There are two distinct limitations. The first tests the one-coordinate guard. The second applies to every machine with the stated bounds.

## Alternating just two references defeats the one-coordinate guard

Consider the version omitting the last residue update when there is no decision to compute. The proof is unchanged since the last pair already certifies the word. Use width five and modulus eleven with $`N=4`$. These parameters satisfy the storage and separation inequalities of the proof. Its larger uniform bound on the width is unnecessary here. The four supplied words $`D_j`$ have a single one at position $`j=0,1,2,3`$ in reading order. Every live prefix value is at most eight. Assemble $`0000`$.

Allow one reference on collection and then one throughout each entire coordinate round, including setup, measurement and flag shift. At a horizontal switch require the active reference to match both ports. For a change of donor between consecutive visits to a cell, require a cut in the gap when the **then active** reference has the transferred bit. A cut immediately before a step uses that step's active reference.

In [the executable trace](replay.py) collection uses reference $`D_3`$. Take the first bit from $`D_3`$, then switch to $`D_0`$ when the second bit is exposed. Number the ten subsequent rounds from zero, testing the five old residue positions and then the five block positions. Alternate $`D_2`$ on even rounds and $`D_3`$ on odd rounds. Neither reference differs from the desired word at the position it is asked to tag.

In round $g$ at physical positions belonging to logical cell $c$, take the first $`D_j`$ in index order with $`j\ne c`$ and $`j\ne g-5`$. This includes the steps crossing a cell during return motions. The donor therefore agrees both at the scanned cell and at the tagged position. During a round a fixed cell keeps one donor, and at a boundary at least one of the two references agrees there. The control forgets unselected data after rewriting each cell. Explicit replay checks the exact cuts including entry, exit and turns. The trace has 8,263 physical steps, 69 switches and 99 changes of donor on consecutive cell visits. It satisfies both moving rules. For each fixed reference it fails even with either rule used alone.

This example shows a failure of that *implementation* if the reference changes between scans. Testing ordered pairs of coordinates as in [the tuple argument](proof.md) restores the general guarantee for two freely interleaved references.

## A different failure with a fixed reference

Use width three, $`N=5`$ and donors $`00000`$ and $`10001`$. Modulo two, the distinct first batches $`000`$ and $`100`$ both give zero. The entire 9,046-step history on $`00001`$ is supplied by the first donor up to cut 4,577 and the second thereafter, with the first as common reference. The cut is chosen during a pause, before the last bit is exposed. The audit checks the horizontal switch and all 27 vertical changes. Modulo three, every pair of distinct live prefixes of equal length here has different residues, and this splice fails. It is unsafe to infer prefix separation from separation of final words.

## If a new reference is allowed at every cut

This time keep both rules, with an arbitrarily selected supplied reference at **each** cut of one assembly. It governs both horizontal agreement there and any vertical transfers witnessed at that cut. Suppose one deterministic machine with a fixed state bound can serve every catalogue of size $M$ at length $N$, with at most $a$ common advice bits and time at most $T$.

For a given supply list the support of the single-step records. Include the absolute time, both **pre and post** public ports with exposed symbols, work read, write, movements and answer, using a terminal flag for the last transition. With unit moves, fixed alphabet and state bound, there are at most $`C(T+1)^2(N+1)`$ possible records. Once time, work position and cursor are specified the remaining fields have a constant number of choices. A bit vector gives the support. Include the preparation and duration.

In two supplies with identical descriptions, every path of the first is a legal assembly from the second. For each step pick a donor realizing its record. Replay is legal since the initial tape and entire observed history agree with the first path. Immediately after each step take that step's donor as the reference. Both public ports agree at switches, including the newly exposed symbol. Each written cell bit agrees with that reference immediately after the visit, which suffices for its transfer to the next visit, even on successive steps. This uses a single cut-indexed sequence of references. Closure implies inclusion of the first catalogue in the second, hence equality.

The counting consequence, using the product formula for the binomial coefficient, is

```math
(N-h)M\le\log_2\binom{2^N}{M}
 \le a+O\big((T+1)^2(N+1)\big),\qquad h=\log_2 M.
```

Thus for $`h=\lfloor\sqrt N\rfloor`$ and $`a=O(1+h+\log N)`$, universal closure under this stronger assembly rule requires $`T=\Omega(2^{h/2})`$. In particular the polynomial in the [prepared time bound](proof.md) cannot suffice. This adapts the support count in [the earlier scope discussion](../tape-window-joint/scope.md) at `6664ab29de339cc2a8061b7331df8d4054eb9156`. A single common reference anywhere in the proof that cannot be replaced at those cuts invalidates this simulation. The count addresses a universal relaxation. It gives no exponential lower bound for an individual language.
